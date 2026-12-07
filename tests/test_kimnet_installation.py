"""Offline KIMnet deployment invariants; no Docker, mail or live endpoints."""
import argparse
import fcntl
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import tomllib
import types
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1] / 'scripts' / 'kimnet'


def module(name):
    spec = importlib.util.spec_from_file_location('kimnet_' + name, ROOT / (name + '.py'))
    value = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(value)
    return value


class KimnetInstallationTests(unittest.TestCase):
    def test_only_immutable_images_and_noncreating_mounts(self):
        installer = module('install')
        with self.assertRaises(argparse.ArgumentTypeError):
            installer.image_reference('lrosenth/oldap-harvesters:latest')
        service = installer.overlay('lrosenth/oldap-harvesters@sha256:' + 'a' * 64, Path('/private'))['services']['oldap-harvesters']
        self.assertTrue(all(not v['bind']['create_host_path'] for v in service['volumes']))
        self.assertEqual(service['volumes'][0]['read_only'], True)
        self.assertNotIn('environment', service)

    def test_configs_preserve_connection_and_scope_without_overwrite(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            config = root / 'existing.toml'
            config.write_text('[oldap]\nproject="fasnacht"\nserver="http://api"\nrepo="oldap"\nuser_id="batch"\ncredentials_file="/run/secrets/password"\n[fasnacht.permissions]\n"fasnacht:ArchiveMediaEditor"="DATA_UPDATE"\n')
            template = ROOT / 'config.example.toml'
            names = tomllib.loads(template.read_text())['kimnet']['institutions']
            refs = root / 'references.json'
            refs.write_text(json.dumps({'external_source': 'urn:uuid:source', 'media_agents': dict.fromkeys(names, 'urn:uuid:agent')}))
            command = [sys.executable, str(ROOT / 'prepare_config.py'), str(config), str(refs), str(template), str(root)]
            subprocess.run(command, check=True, capture_output=True)
            full = tomllib.loads((root / 'full.toml').read_text())
            pilot = tomllib.loads((root / 'pilot.toml').read_text())
            self.assertEqual(full['oldap'], tomllib.loads(config.read_text())['oldap'])
            self.assertEqual(set(full['kimnet']['media_agents']), set(names))
            self.assertNotIn('Historisches Dokumentenarchiv Pratteln', names)
            self.assertEqual(pilot['queries'][0]['rows'], 10)
            self.assertTrue(pilot['queries'][0]['terms'].startswith('uuid:('))
            self.assertNotEqual(pilot['queries'], full['queries'])
            self.assertNotEqual(subprocess.run(command, capture_output=True).returncode, 0)

    def test_overlap_rejected_and_lock_descriptor_survives_exec(self):
        locking = module('lock')
        real_open = os.open
        with tempfile.TemporaryDirectory() as directory:
            filename = str(Path(directory) / 'lock')
            holder = real_open(filename, os.O_CREAT | os.O_RDWR, 0o600)
            fcntl.flock(holder, fcntl.LOCK_EX | fcntl.LOCK_NB)
            opened = []
            def redirected(*args):
                fd = real_open(filename, *args[1:]); opened.append(fd); return fd
            try:
                with patch.object(sys, 'argv', ['lock.py']), patch.object(locking.os, 'open', side_effect=redirected), patch.object(locking.os, 'execvp') as execute:
                    with self.assertRaises(SystemExit) as error:
                        locking.main()
                    self.assertEqual(error.exception.code, 75)
                    execute.assert_not_called()
                os.close(holder); holder = None
                with patch.object(sys, 'argv', ['lock.py']), patch.object(locking.os, 'open', side_effect=redirected), patch.object(locking.os, 'execvp') as execute:
                    locking.main()
                    self.assertTrue(os.get_inheritable(opened[-1]))
                    self.assertEqual(execute.call_args.args[0], 'oldap-harvest-kimnet')
            finally:
                if holder is not None: os.close(holder)
                for fd in opened: os.close(fd)

    def test_lock_rejects_abbreviated_or_unknown_write_options(self):
        locking = module('lock')
        for option in ['--write', '--write-old', '--write-oldap=true', 'write-oldap', '--reset-baseline']:
            with self.subTest(option=option), patch.object(sys, 'argv', ['lock.py', option]), patch.object(locking.os, 'open') as opened, patch.object(locking.os, 'execvp') as execute:
                with self.assertRaises(SystemExit) as error:
                    locking.main()
                self.assertEqual(error.exception.code, 2)
                opened.assert_not_called()
                execute.assert_not_called()

    def test_write_refuses_absent_or_symlink_maintenance_before_exec(self):
        locking = module('lock')
        real_open = os.open
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            shared = root / 'maintenance.lock'
            for symlink in [False, True]:
                if symlink:
                    (root / 'real').touch()
                    shared.symlink_to(root / 'real')
                fd = real_open(str(root / 'own'), os.O_CREAT | os.O_RDWR, 0o600)
                try:
                    with patch.object(locking, 'MAINTENANCE', shared), patch.object(locking.os, 'open', return_value=fd), patch.object(locking.os, 'execvp') as execute, patch.object(sys, 'argv', ['lock.py', '--write-oldap']):
                        with self.assertRaises(SystemExit):
                            locking.main()
                        execute.assert_not_called()
                finally:
                    os.close(fd)
            shared.unlink()
            shared.touch()
            fd = real_open(str(root / 'own'), os.O_RDWR)
            try:
                with patch.object(locking, 'MAINTENANCE', shared), patch.object(locking.os, 'open', return_value=fd), patch.object(locking.os, 'execvp') as execute, patch.object(sys, 'argv', ['lock.py', '--write-oldap']):
                    locking.main()
                    self.assertIn(str(shared), execute.call_args.args[1])
                    self.assertEqual(execute.call_args.args[0], 'python')
            finally:
                os.close(fd)

    def test_home_no_mail_retains_binary_log_and_invalid_summary_fails(self):
        launcher = module('launch')
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / 'evidence').mkdir()
            (root / '.env').write_text('OLDAP_EUROPEANA_COMPOSE_FILE=base.yml\n')
            (root / 'base.yml').write_text('services: {}')
            config = {'services': {'oldap-harvesters': {'environment': {'OLDAP_BACKEND': 'jena', 'OLDAP_STAGING_LOCK_REDIS_URL': 'redis://fixture', 'OLDAP_ARCHIVE_POLICY_FILE': '/policy'}}}}
            def run(command, **kwargs):
                if 'stdout' not in kwargs:
                    return subprocess.CompletedProcess(command, 0, json.dumps(config))
                kwargs['stdout'].write(b'x' * 70000 + b'\n')
                return subprocess.CompletedProcess(command, 0)
            def summary(stream, mode):
                stream.seek(0)
                self.assertIsInstance(stream.read(1), bytes)
                return None
            reader = types.SimpleNamespace(read_summary=summary)
            original_path = sys.path[:]
            try:
                with patch.object(launcher, 'COMPOSE', root), patch.object(launcher, 'PRIVATE', root), patch.object(sys, 'argv', ['launch.py', 'pilot', '--no-mail']), patch.object(launcher.subprocess, 'run', side_effect=run), patch.dict(sys.modules, {'run_kimnet': reader}), patch.dict(os.environ):
                    with self.assertRaises(SystemExit) as error:
                        launcher.main()
                    self.assertEqual(error.exception.code, 1)
                self.assertEqual(len(list((root / 'evidence').glob('*.log'))), 1)
            finally:
                sys.path[:] = original_path

    def test_default_preview_and_explicit_write_share_entrypoint(self):
        launcher = module('launch')
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / '.env').write_text('OLDAP_EUROPEANA_COMPOSE_FILE=base.yml\n')
            (root / 'base.yml').write_text('services: {}')
            maintenance = root / 'maintenance.lock'
            maintenance.touch()
            resolved = subprocess.CompletedProcess([], 0, json.dumps({'services': {'oldap-harvesters': {'volumes': [{'target': '/run/oldap-batch/locks', 'source': str(root)}], 'environment': {'OLDAP_BACKEND': 'jena', 'OLDAP_STAGING_LOCK_REDIS_URL': 'redis://fixture', 'OLDAP_ARCHIVE_POLICY_FILE': '/policy'}}}}))
            for write in [False, True]:
                with self.subTest(write=write), patch.object(launcher, 'MAINTENANCE', maintenance), patch.object(launcher, 'COMPOSE', root), patch.object(launcher, 'PRIVATE', root), patch.object(sys, 'argv', ['launch.py', 'pilot'] + (['--write-oldap'] if write else [])), patch.object(launcher.subprocess, 'run', return_value=resolved), patch.object(launcher.os, 'execv') as execute, patch.dict(os.environ):
                    launcher.main()
                    args = execute.call_args.args[1]
                    self.assertIn('python /run/kimnet/kimnet-lock.py', args)
                    self.assertEqual('--write-oldap' in args, write)
                    self.assertEqual('--dry-run-fasnacht-output' in args, not write)
                    self.assertIn('--expected-mode', args)
                    self.assertNotIn('sendmail', args)


if __name__ == '__main__':
    unittest.main()
