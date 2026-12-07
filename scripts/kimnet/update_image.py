"""Change only the private KIMnet image pin under existing coordination locks.

Plan prints only hashes/image references. Apply requires the reviewed old file
hashes, saves private durable backups, compares effective Compose in memory,
and rolls back both files on any activation verification failure. No jobs start.
"""
import argparse
from contextlib import ExitStack
import copy
import fcntl
import hashlib
import json
import os
from pathlib import Path
import re
import stat
import subprocess
import tempfile

ROOT = Path('/opt/oldap/compose')
PRIVATE = Path('/srv/storage/oldap-data/oldap-harvesters/kimnet')
NAMES = ('kimnet-compose.yml', 'installation.json')
LOCKS = (PRIVATE / 'reports/kimnet.lock', Path('/srv/storage/oldap-data/job-locks/maintenance.lock'),
         Path('/var/lib/oldap-jena-recovery/lock'))


def run(args, env=None):
    """Capture command output privately and suppress diagnostics on failure."""
    result = subprocess.run(args, capture_output=True, text=True, env=env, timeout=90)
    if result.returncode:
        raise RuntimeError('Command failed; no command output exposed')
    return result.stdout


def regular(path):
    """Require an existing regular file without accepting a symbolic link."""
    if not stat.S_ISREG(path.lstat().st_mode):
        raise ValueError('Expected an existing regular file')


def atomic(path, data):
    """Durably replace one file with mode 0600, then fsync its directory."""
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as stream:
        tmp = Path(stream.name)
        stream.write(data)
        stream.flush()
        os.fsync(stream.fileno())
    try:
        tmp.chmod(0o600)
        os.replace(tmp, path)
        fd = os.open(path.parent, os.O_RDONLY)
        try:
            os.fsync(fd)
        finally:
            os.close(fd)
    finally:
        tmp.unlink(missing_ok=True)


def effective(overlay):
    """Resolve installed batch inputs plus an overlay, retaining secrets in memory."""
    settings = dict(line.split('=', 1) for line in (ROOT / '.env').read_text().splitlines()
                    if '=' in line and not line.lstrip().startswith('#'))
    selected = settings['OLDAP_EUROPEANA_COMPOSE_FILE'].strip().strip('\"\'')
    files = [str(Path(p) if Path(p).is_absolute() else ROOT / p) for p in selected.split(':')]
    if not all(Path(p).is_file() for p in files):
        raise ValueError('Missing installed Compose input')
    env = {k: v for k, v in os.environ.items() if not k.startswith('COMPOSE_')}
    env['COMPOSE_FILE'] = ':'.join(files + [str(overlay)])
    return json.loads(run(['docker', 'compose', '--project-directory', str(ROOT), '--env-file',
                          str(ROOT / '.env'), '--profile', '*', 'config', '--format', 'json'], env))


def main():
    """Plan or apply an image-only pin while holding existing coordination locks.

    Apply requires reviewed input hashes, preserves private rollback evidence,
    and verifies the full effective Compose configuration before and after each
    guarded file transaction. No import, timer or service is started.
    """
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--image', required=True)
    parser.add_argument('--apply', action='store_true')
    parser.add_argument('--expected-overlay-sha256')
    parser.add_argument('--expected-installation-sha256')
    args = parser.parse_args()
    if not re.fullmatch(r'lrosenth/oldap-harvesters@sha256:[0-9a-f]{64}', args.image):
        raise ValueError('Immutable harvester image required')
    os.umask(0o077)
    with ExitStack() as stack:
        for path in LOCKS:
            regular(path)
            stream = stack.enter_context(path.open('r+'))
            fcntl.flock(stream, fcntl.LOCK_EX | fcntl.LOCK_NB)
        if Path('/var/lib/oldap-jena-recovery/maintenance').exists():
            raise ValueError('Recovery maintenance active')
        timer = run(['systemctl', 'show', 'oldap-kimnet.timer', '--property=ActiveState', '--value']).strip()
        if timer != 'inactive':
            raise ValueError('KIMnet timer must remain stopped')
        running = run(['docker', 'ps', '--format', '{{.Names}}']).splitlines()
        if any('harvest' in n or 'oldap-batch-' in n for n in running):
            raise ValueError('An existing batch container is still running')
        for name in NAMES:
            regular(PRIVATE / name)
        before = {name: (PRIVATE / name).read_bytes() for name in NAMES}
        hashes = {name: hashlib.sha256(data).hexdigest() for name, data in before.items()}
        documents = {name: json.loads(data) for name, data in before.items()}
        old = documents[NAMES[0]]['services']['oldap-harvesters']['image']
        if documents[NAMES[1]]['image'] != old:
            raise ValueError('Installed image metadata differs from overlay')
        documents[NAMES[0]]['services']['oldap-harvesters']['image'] = args.image
        documents[NAMES[1]]['image'] = args.image
        after = {name: (json.dumps(value, indent=2) + '\n').encode() for name, value in documents.items()}
        current = effective(PRIVATE / NAMES[0])
        expected = copy.deepcopy(current)
        expected['services']['oldap-harvesters']['image'] = args.image
        with tempfile.TemporaryDirectory(prefix='.kimnet-pin-check-', dir=PRIVATE) as temp:
            candidate = Path(temp) / NAMES[0]
            candidate.write_bytes(after[NAMES[0]])
            if effective(candidate) != expected:
                raise ValueError('Effective Compose changed beyond the requested image')
        report = {'status': 'planned', 'old_image': old, 'new_image': args.image,
                  'before_sha256': hashes, 'timer': timer, 'effective_change': 'image-only'}
        if args.apply:
            if (hashes[NAMES[0]], hashes[NAMES[1]]) != (args.expected_overlay_sha256, args.expected_installation_sha256):
                raise ValueError('Installed files differ from reviewed plan')
            backup = Path(tempfile.mkdtemp(prefix='kimnet-pin-update-', dir=ROOT))
            for name, data in before.items():
                atomic(backup / name, data)
            try:
                for name, data in after.items():
                    if (PRIVATE / name).read_bytes() != before[name]:
                        raise ValueError('Concurrent file modification detected')
                    atomic(PRIVATE / name, data)
                if effective(PRIVATE / NAMES[0]) != expected:
                    raise ValueError('Activated Compose does not match reviewed image-only change')
            except BaseException:
                for name, data in before.items():
                    if (PRIVATE / name).read_bytes() not in (before[name], after[name]):
                        raise RuntimeError('Concurrent update blocks rollback; inspect private backup')
                    atomic(PRIVATE / name, data)
                raise
            report.update(status='updated', backup=str(backup), after_sha256={name: hashlib.sha256(data).hexdigest() for name, data in after.items()})
            atomic(backup / 'receipt.json', (json.dumps(report, indent=2) + '\n').encode())
        print(json.dumps(report, indent=2))


if __name__ == '__main__':
    main()
