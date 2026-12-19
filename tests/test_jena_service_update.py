"""Exercise artifact validation, mount-only switching and rollback without hosts."""
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

import yaml

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('service_update', ROOT / 'scripts/update-jena-service.py')
service = importlib.util.module_from_spec(spec)
spec.loader.exec_module(service)


class ServiceUpdateTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.release = self.root / 'release'
        (self.release / 'lib').mkdir(parents=True)
        for name in ('start', 'backup.py', 'FUSEKI_LICENSE', 'FUSEKI_NOTICE', 'lib/fuseki-server.jar', 'lib/oldap-jena-service-1.1.0.jar'):
            (self.release / name).write_text(name)
        (self.release / 'start').chmod(0o755)
        sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
        (self.release / 'build.json').write_text(json.dumps({'version': '1.1.0',
            'service_sha256': sha(self.release / 'lib/oldap-jena-service-1.1.0.jar'),
            'fuseki_sha256': sha(self.release / 'lib/fuseki-server.jar')}))
        self.manifest = {'version': '1.1.0', 'files': {str(p.relative_to(self.release)): sha(p)
                         for p in self.release.rglob('*') if p.is_file()}}
        self.before = b'SECRET="unchanged=$value"\nOLDAP_JENA_RELEASE=/previous\nOLDAP_JENA_DATA=/dataset\n'
        (self.root / '.env').write_bytes(self.before)
        self.receipt = self.root / 'receipt'
        self.recovery = self.root / 'recovery'
        self.recovery.mkdir()
        (self.recovery / 'lock').touch()
        self.addCleanup(patch.stopall)
        patch.object(service, 'RECOVERY', self.recovery).start()

    def config(self, root, env_file='.env'):
        target = service.selection((root / env_file).read_bytes())
        return {'oldap-jena': {'volumes': [{'target': service.RELEASE_TARGET,
                'source': str(target), 'read_only': True}, {'target': '/data', 'source': '/dataset'}]},
                'oldap-api': {'network_mode': 'service:oldap-jena'},
                'oldap-jena-identity': {'network_mode': 'service:oldap-jena'}}

    def switch(self):
        with patch.object(service, 'require_stopped'), patch.object(service, 'services', self.config):
            service.switch(self.root, self.release, self.manifest, self.receipt)

    def test_distribution_hashes_and_extra_files(self):
        service.verify(self.release, self.manifest)
        (self.release / 'extra.jar').write_text('unexpected')
        with self.assertRaisesRegex(ValueError, 'differs'):
            service.verify(self.release, self.manifest)
        (self.release / 'extra.jar').unlink()
        (self.release / 'start').write_text('modified launcher')
        with self.assertRaisesRegex(ValueError, 'differs'):
            service.verify(self.release, self.manifest)

    def test_manifest_cannot_add_paths(self):
        self.manifest['files']['../outside'] = 'a' * 64
        with self.assertRaisesRegex(ValueError, 'Unexpected'):
            service.verify(self.release, self.manifest)

    def test_symlink_is_rejected(self):
        p = self.release / 'backup.py'
        p.unlink()
        p.symlink_to('/etc/passwd')
        with self.assertRaisesRegex(ValueError, 'symlink'):
            service.verify(self.release, self.manifest)

    def test_claim_never_takes_over_maintenance(self):
        service.claim()
        with self.assertRaises(FileExistsError):
            service.claim()

    def test_switch_and_rollback_preserve_other_bytes(self):
        self.switch()
        self.assertEqual(service.selection((self.root / '.env').read_bytes()), self.release)
        self.assertIn(b'SECRET="unchanged=$value"\n', (self.root / '.env').read_bytes())
        with patch.object(service, 'require_stopped'):
            service.rollback(self.root, self.receipt)
        self.assertEqual((self.root / '.env').read_bytes(), self.before)

    def test_rollback_refuses_concurrent_edit(self):
        self.switch()
        (self.root / '.env').write_text('new operator selection')
        with patch.object(service, 'require_stopped'), self.assertRaisesRegex(ValueError, 'Concurrent'):
            service.rollback(self.root, self.receipt)

    def test_candidate_cannot_change_dataset(self):
        def config(root, env_file='.env'):
            result = self.config(root, env_file)
            if env_file != '.env':
                result['oldap-jena']['volumes'][1]['source'] = '/wrong-dataset'
            return result
        with patch.object(service, 'require_stopped'), patch.object(service, 'services', config), \
                self.assertRaisesRegex(ValueError, 'other than'):
            service.switch(self.root, self.release, self.manifest, self.receipt)
        self.assertEqual((self.root / '.env').read_bytes(), self.before)

    def test_noop_plan_validates_running_mount_and_writes_nothing(self):
        (self.root / '.env').write_bytes(service.selection(self.before, self.release))
        before = {str(p): p.read_bytes() for p in self.root.rglob('*') if p.is_file()}
        state = [{'Mounts': [{'Destination': service.RELEASE_TARGET, 'Source': str(self.release)}]}]
        with patch.object(service, 'services', self.config), patch.object(service, 'compose', return_value='owner'), \
                patch.object(service, 'run', side_effect=lambda *args: json.dumps(state)):
            self.assertEqual(service.report(self.root, self.release, self.manifest)['status'], 'unchanged')
            state[0]['Mounts'][0]['Source'] = '/old-running-release'
            with self.assertRaisesRegex(ValueError, 'differs from selection'):
                service.report(self.root, self.release, self.manifest)
        self.assertEqual(before, {str(p): p.read_bytes() for p in self.root.rglob('*') if p.is_file()})

    def test_running_consumer_or_unclean_owner_refused(self):
        (self.recovery / 'maintenance').touch()
        def state(name, running, mode='', exit_code=0):
            return {'Id': name, 'Config': {'Labels': {'com.docker.compose.service': name}},
                    'State': {'Running': running, 'ExitCode': exit_code}, 'HostConfig': {'NetworkMode': mode}}
        states = [state('oldap-jena', False), state('job', True, 'container:oldap-jena')]
        with patch.object(service, 'compose', return_value='owner consumer'), \
                patch.object(service, 'run', side_effect=lambda *args: json.dumps(states)):
            with self.assertRaisesRegex(ValueError, 'consumer'):
                service.require_stopped(self.root)
            states[1]['State']['Running'] = False
            service.require_stopped(self.root)
            states[0]['State']['ExitCode'] = 137
            with self.assertRaisesRegex(ValueError, 'cleanly stopped'):
                service.require_stopped(self.root)

    def test_real_compose_mount_only_switch(self):
        """Resolve real Compose documents; never create or start a container."""
        compose_file = self.root / 'compose.json'
        config = self.config(self.root)
        for name, spec in config.items():
            spec['image'] = 'example.invalid/local-test:never-pulled'
        config['oldap-jena']['volumes'] = [
            {'type': 'bind', 'target': service.RELEASE_TARGET, 'source': '${OLDAP_JENA_RELEASE}', 'read_only': True},
            {'type': 'bind', 'target': '/data', 'source': '${OLDAP_JENA_DATA}'}]
        compose_file.write_text(json.dumps({'services': config}))
        before = self.before + b'COMPOSE_FILE=compose.json\n'
        (self.root / '.env').write_bytes(before)
        with patch.object(service, 'require_stopped'):
            service.switch(self.root, self.release, self.manifest, self.receipt)
            self.assertEqual(service.services(self.root)['oldap-jena']['volumes'][0]['source'], str(self.release))
            service.rollback(self.root, self.receipt)
        self.assertEqual((self.root / '.env').read_bytes(), before)

    def test_consolidated_mount_switch_preserves_base_files_and_batch_selectors(self):
        """Production uses literal bind paths; resolve its immutable overlay with Compose."""
        config = self.config(self.root)
        for spec in config.values():
            spec['image'] = 'example.invalid/test:never-pulled'
        mount = config['oldap-jena']['volumes'][0]
        mount.update(type='bind', bind={'create_host_path': False})
        config['oldap-jena']['volumes'][1]['type'] = 'bind'
        base = self.root / 'docker-compose.yml'
        base.write_text(json.dumps({'services': config}))
        (self.root / 'batch.json').write_text('{"services": {}}')
        before = b'SECRET="unchanged=$value"\nOLDAP_SWISSCOVERY_COMPOSE_FILE=docker-compose.yml:batch.json\n'
        (self.root / '.env').write_bytes(before)
        original = service.services(self.root)
        base_bytes = base.read_bytes()
        with patch.object(service, 'require_stopped'):
            service.switch(self.root, self.release, self.manifest, self.receipt)
            actual = service.services(self.root)
            expected = json.loads(json.dumps(original))
            expected['oldap-jena']['volumes'][0]['source'] = str(self.release)
            self.assertEqual(actual, expected)
            selected = (self.root / '.env').read_text()
            self.assertIn('COMPOSE_FILE=docker-compose.yml:service-release-', selected)
            self.assertIn('OLDAP_SWISSCOVERY_COMPOSE_FILE=docker-compose.yml:batch.json:service-release-', selected)
            service.rollback(self.root, self.receipt)
        self.assertEqual((self.root / '.env').read_bytes(), before)
        self.assertEqual(base.read_bytes(), base_bytes)
        self.assertEqual(service.services(self.root), original)

    def test_host_defaults_agree_across_routine_and_full_release_plans(self):
        """Dry runs print the selected files without contacting either host."""
        for suffix, host, filename in [('home', 'home', 'current-home'), ('vm', 'production', 'current')]:
            for action in ['plan', 'deploy', 'plan-release', 'deploy-release']:
                result = subprocess.run(['make', '-n', action + '-' + suffix], cwd=ROOT,
                                        capture_output=True, text=True, check=True,
                                        env={k: v for k, v in os.environ.items() if k != 'RELEASE_FILE'})
                self.assertIn(f'oldap_release_file="{ROOT}/releases/{filename}.json"', result.stdout)
                if action.endswith('-release'):
                    folder, version = (('20261207-home-stack', '1.2.9') if host == 'home'
                                       else ('20261219-production-jena', '1.2.16'))
                    self.assertIn(f'{folder}/jena-service', result.stdout)
                    self.assertIn(f'releases/jena-service-{version}.json', result.stdout)

    def test_make_dispatch_selects_the_requested_host(self):
        exe = self.root / 'ansible-playbook'
        exe.write_text('#!/bin/sh\nprintf "%s\\n" "$@"\n')
        exe.chmod(0o755)
        for target, apply, group in [('plan-release-home', 'false', 'oldap_home'), ('deploy-release-home', 'true', 'oldap_home'), ('plan-release-vm', 'false', 'oldap_prod'), ('deploy-release-vm', 'true', 'oldap_prod')]:
            result = subprocess.run(['make', '--no-print-directory', target,
                'JENA_SERVICE_RELEASE=' + str(self.release),
                'JENA_SERVICE_MANIFEST=' + str(ROOT / 'releases/jena-service-1.1.0.json'),
                'RELEASE_FILE=' + str(ROOT / 'releases/home-1.1.0.json')], cwd=ROOT,
                env={**os.environ, 'PATH': str(self.root) + ':' + os.environ['PATH']},
                capture_output=True, text=True, check=True)
            self.assertIn('oldap-jena-release.yml', result.stdout)
            self.assertIn('oldap_release_apply=' + apply, result.stdout)
            self.assertIn(group, result.stdout)


class PlaybookFailureTests(unittest.TestCase):
    def test_media_delegates_have_explicit_connection_settings(self):
        """Delegate hosts need their own interpreter/sudo settings, outside API groups."""
        inventory = json.loads(subprocess.check_output(
            ['ansible-inventory', '-i', str(ROOT / 'inventory.ini'), '--list'], text=True))
        hosts = inventory['_meta']['hostvars']
        home = hosts['media.home.org']
        self.assertEqual(home['ansible_become_exe'], '/usr/bin/sudo.ws')
        self.assertEqual(home['ansible_python_interpreter'], '/usr/bin/python3')
        self.assertEqual(home['ansible_user'], 'rosenth')
        prod = hosts['dhlab-iii.dhlab.unibas.ch']
        self.assertEqual(prod['ansible_python_interpreter'], '/usr/bin/python3')
        self.assertNotEqual(prod.get('ansible_become_exe'), '/usr/bin/sudo.ws')
        self.assertNotIn('oldap_media_delegates', inventory['oldap']['children'])

    def test_production_lock_is_apply_only_and_precedes_recovery_claim(self):
        play = yaml.safe_load((ROOT / 'oldap-jena-release.yml').read_text())[0]
        outer = next(t for t in play['tasks'] if t.get('name', '').startswith('Update the service'))
        self.assertIn('oldap_release_apply | bool', outer['when'])
        names = [t.get('name', '') for t in outer['block']]
        self.assertLess(names.index('Hold production backup and harvester coordination before maintenance'),
                        names.index('Reserve exclusive recovery maintenance'))
        self.assertLess(names.index('Reopen ingress after successful service activation'),
                        names.index('Release production coordination after successful service activation'))
        self.assertNotIn('always', outer)
        holder = yaml.safe_load((ROOT / 'tasks/jena-service-production-lock.yml').read_text())
        command = next(t for t in holder if t.get('name', '').startswith('Hold the existing lock'))
        self.assertIn('/srv/storage/oldap-data/job-locks/maintenance.lock', command['ansible.builtin.command']['argv'])
        self.assertTrue(any('ansible.builtin.wait_for' in t for t in holder))

    def test_activation_and_rollback_order_with_real_ansible(self):
        """Execute the actual block/rescue structure with local stand-in operations."""
        play = yaml.safe_load((ROOT / 'oldap-jena-release.yml').read_text())[0]
        outer = next(t for t in play['tasks'] if t.get('name', '').startswith('Update the service'))
        operation = next(t for t in outer['block'] if 'rescue' in t)
        cases = [('', '', 0), ('Recreate the namespace owner', '', 2),
                 ('Recreate the namespace owner', 'Recreate the previous namespace owner', 2),
                 ('Drain both hosts', '', 2)]
        for production, failure, recovery_failure, expected in [(p, *case) for p in (False, True) for case in cases]:
            with self.subTest(production=production, failure=failure, recovery_failure=recovery_failure), tempfile.TemporaryDirectory() as directory:
                directory = Path(directory)
                events = directory / 'events'
                def stand_in(task):
                    name = task.get('name', '')
                    if 'ansible.builtin.set_fact' in task or 'ansible.builtin.assert' in task:
                        return task
                    if 'ansible.builtin.fail' in task:
                        return {'ansible.builtin.fail': {'msg': 'Expected activation failure'}}
                    if 'ansible.builtin.stat' in task:
                        return {'ansible.builtin.set_fact': {'rollback_selection': {'stat': {'exists': True}}}}
                    fail = bool((failure and name.startswith(failure)) or
                                (recovery_failure and name.startswith(recovery_failure)))
                    code = 'from pathlib import Path; p=Path(' + repr(str(events)) + '); p.open("a").write(' + repr(name + '\n') + '); raise SystemExit(' + str(int(fail)) + ')'
                    return {'name': name, 'ansible.builtin.command': {'argv': [sys.executable, '-c', code]}, **({'when': task['when']} if 'when' in task else {})}
                tasks = [{'block': [stand_in(t) for t in operation['block']],
                          'rescue': [stand_in(t) for t in operation['rescue']]}]
                tasks.append(stand_in({'name': 'Success reopen', 'ansible.builtin.command': 'unused'}))
                fixture = directory / 'play.yml'
                fixture.write_text(yaml.safe_dump([{'hosts': 'localhost', 'gather_facts': False,
                    'vars': {'ansible_python_interpreter': sys.executable, 'production_release': production}, 'tasks': tasks}]))
                result = subprocess.run(['ansible-playbook', '-i', 'localhost,', '-c', 'local', str(fixture)],
                    capture_output=True, text=True)
                self.assertEqual(result.returncode, expected, result.stdout + result.stderr)
                names = events.read_text().splitlines()
                if not failure:
                    self.assertEqual(names[-1], 'Success reopen')
                    self.assertFalse(any('rollback' in n for n in names))
                elif failure.startswith('Drain') or recovery_failure:
                    self.assertFalse(any('Reopen' in n or 'Success reopen' == n for n in names))
                else:
                    self.assertIn('Restore the exact previous environment with concurrent-edit protection', names)
                    self.assertEqual(names[-1], 'Release production coordination after verified rollback' if production
                                     else 'Reopen only after successful service rollback')


if __name__ == '__main__':
    unittest.main()
