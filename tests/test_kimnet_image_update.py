"""Offline coverage of KIMnet image-only selection and guarded rollback."""
import contextlib
import fcntl
import hashlib
import importlib.util
import io
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

SPEC = importlib.util.spec_from_file_location('kimnet_image_update', Path(__file__).parents[1] / 'scripts/kimnet/update_image.py')
updater = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(updater)
OLD = 'lrosenth/oldap-harvesters@sha256:' + 'a' * 64
NEW = 'lrosenth/oldap-harvesters@sha256:' + 'b' * 64


class ImageUpdateTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.private = self.root / 'kimnet'
        self.private.mkdir()
        self.overlay = self.private / 'kimnet-compose.yml'
        self.installation = self.private / 'installation.json'
        self.overlay.write_text(json.dumps({'services': {'oldap-harvesters': {'image': OLD, 'environment': {'PRIVATE': 'never-display'}}}}))
        self.installation.write_text(json.dumps({'image': OLD, 'writes_ready': True}))
        self.original = {p: p.read_bytes() for p in (self.overlay, self.installation)}
        self.locks = [self.root / ('lock-' + str(i)) for i in range(3)]
        for p in self.locks:
            p.touch()
        for name, value in [('ROOT', self.root), ('PRIVATE', self.private), ('LOCKS', self.locks)]:
            self.enterContext(patch.object(updater, name, value))
        self.enterContext(patch.object(updater, 'run', side_effect=lambda args: 'inactive\n' if args[0] == 'systemctl' else 'oldap-api\n'))
        self.effective = self.enterContext(patch.object(updater, 'effective', side_effect=lambda p: json.loads(p.read_text())))
        self.output = io.StringIO()
        self.enterContext(contextlib.redirect_stdout(self.output))

    def invoke(self, apply=False, hashes=None):
        args = ['update_image.py', '--image', NEW]
        if apply:
            hashes = hashes or [hashlib.sha256(self.original[p]).hexdigest() for p in (self.overlay, self.installation)]
            args += ['--apply', '--expected-overlay-sha256', hashes[0], '--expected-installation-sha256', hashes[1]]
        with patch.object(sys, 'argv', args):
            updater.main()

    def test_plan_preserves_files_and_hides_configuration(self):
        self.invoke()
        self.assertEqual({p: p.read_bytes() for p in self.original}, self.original)
        self.assertNotIn('never-display', self.output.getvalue())

    def test_apply_only_changes_image_and_keeps_private_backup(self):
        self.invoke(True)
        before = json.loads(self.original[self.overlay])
        after = json.loads(self.overlay.read_text())
        before['services']['oldap-harvesters']['image'] = NEW
        self.assertEqual(after, before)
        self.assertEqual(json.loads(self.installation.read_text()), {'image': NEW, 'writes_ready': True})
        receipt = json.loads(self.output.getvalue())
        backup = Path(receipt['backup'])
        self.assertEqual((backup / self.overlay.name).read_bytes(), self.original[self.overlay])
        self.assertEqual(backup.stat().st_mode & 0o777, 0o700)

    def test_refuses_effective_nonimage_drift(self):
        def effective(p):
            data = json.loads(p.read_text())
            if p != self.overlay:
                data['services']['oldap-harvesters']['environment']['PRIVATE'] = 'changed'
            return data
        self.effective.side_effect = effective
        with self.assertRaisesRegex(ValueError, 'beyond'):
            self.invoke(True)
        self.assertEqual(self.overlay.read_bytes(), self.original[self.overlay])

    def test_refuses_unreviewed_current_file(self):
        with self.assertRaisesRegex(ValueError, 'reviewed plan'):
            self.invoke(True, ['0' * 64, '0' * 64])
        self.assertEqual(self.overlay.read_bytes(), self.original[self.overlay])

    def test_refuses_existing_held_lock(self):
        with self.locks[0].open('r+') as stream:
            fcntl.flock(stream, fcntl.LOCK_EX | fcntl.LOCK_NB)
            with self.assertRaises(BlockingIOError):
                self.invoke(True)
        self.assertEqual(self.overlay.read_bytes(), self.original[self.overlay])

    def test_rolls_back_when_activated_compose_differs(self):
        calls = []
        def effective(p):
            calls.append(p)
            data = json.loads(p.read_text())
            if len(calls) == 3:
                data['unexpected'] = True
            return data
        self.effective.side_effect = effective
        with self.assertRaisesRegex(ValueError, 'Activated Compose'):
            self.invoke(True)
        self.assertEqual({p: p.read_bytes() for p in self.original}, self.original)

    def test_refuses_to_overwrite_concurrent_edit(self):
        original_atomic = updater.atomic
        concurrent = b'{"concurrent": true}\n'
        def atomic(p, data):
            original_atomic(p, data)
            if p.name == self.installation.name and p.parent != self.private:
                self.overlay.write_bytes(concurrent)
        with patch.object(updater, 'atomic', side_effect=atomic):
            with self.assertRaisesRegex(RuntimeError, 'Concurrent update blocks rollback'):
                self.invoke(True)
        self.assertEqual(self.overlay.read_bytes(), concurrent)
        self.assertEqual(self.installation.read_bytes(), self.original[self.installation])


if __name__ == '__main__':
    unittest.main()
