#!/usr/bin/env python3
"""Install an inactive KIMnet configuration atomically; never run jobs or timers.

Requires Python 3.11, existing batch credentials and reviewed Home references.
The caller provides the accepted harvester image and source-owned mail runner.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import stat
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent
TARGET = Path('/srv/storage/oldap-data/oldap-harvesters/kimnet')


def image_reference(value):
    """Accept only immutable standard harvester registry references."""
    if not re.fullmatch(r'lrosenth/oldap-harvesters@sha256:[0-9a-f]{64}', value):
        raise argparse.ArgumentTypeError('An immutable harvester digest is required')
    return value


def maintenance_ready():
    """Check the existing shared lock without creating or following a symlink."""
    path = Path("/srv/storage/oldap-data/job-locks/maintenance.lock")
    try:
        return stat.S_ISREG(path.lstat().st_mode)
    except FileNotFoundError:
        return False


def overlay(image, target, shared_lock=False):
    """Extend existing backend/secrets/policy selection with private KIMnet mounts."""
    volumes = []
    for source, dest, readonly in [(target, '/run/kimnet', True),
                                  (target / 'reports', '/reports', False),
                                  (target / 'evidence', '/evidence', False)]:
        volumes.append(dict(type='bind', source=str(source), target=dest, read_only=readonly,
                            bind={'create_host_path': False}))
    if shared_lock:
        volumes.append(dict(type='bind', source='/srv/storage/oldap-data/job-locks',
                            target='/run/oldap-batch/locks', read_only=False,
                            bind={'create_host_path': False}))
    return {'services': {'oldap-harvesters': {'image': image_reference(image), 'volumes': volumes}}}


def main():
    """Validate supplied artifacts and stage a first installation without overwrite."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--image', required=True, type=image_reference)
    parser.add_argument('--existing-config', required=True, type=Path)
    parser.add_argument('--references', required=True, type=Path)
    parser.add_argument('--mail-runner', required=True, type=Path)
    parser.add_argument('--mail-runner-sha256', required=True)
    parser.add_argument('--maintenance-runner', required=True, type=Path)
    args = parser.parse_args()
    if hashlib.sha256(args.mail_runner.read_bytes()).hexdigest() != args.mail_runner_sha256:
        raise ValueError('Mail runner checksum mismatch')
    if TARGET.exists():
        raise FileExistsError('Refusing to overwrite an existing KIMnet installation')
    writes_ready = maintenance_ready()
    os.umask(0o077)
    stage = Path(tempfile.mkdtemp(prefix='.kimnet-install-', dir=TARGET.parent))
    try:
        for name in ['launch.py', 'lock.py']:
            shutil.copy2(ROOT / name, stage / ('kimnet-lock.py' if name == 'lock.py' else name))
        shutil.copy2(args.mail_runner, stage / 'run_kimnet.py')
        shutil.copy2(args.maintenance_runner, stage / 'run-locked.py')
        subprocess.run([sys.executable, str(ROOT / 'prepare_config.py'), str(args.existing_config),
                        str(args.references), str(ROOT / 'config.example.toml'), str(stage)], check=True)
        (stage / 'reports').mkdir(mode=0o700)
        (stage / 'evidence').mkdir(mode=0o700)
        (stage / 'kimnet-compose.yml').write_text(json.dumps(overlay(args.image, TARGET, writes_ready), indent=2) + '\n')
        (stage / 'installation.json').write_text(json.dumps({'writes_ready': writes_ready,
            'image': args.image}, indent=2) + '\n')
        for path in stage.iterdir():
            path.chmod(0o700 if path.is_dir() else 0o600)
        stage.rename(TARGET)
    except BaseException:
        shutil.rmtree(stage)
        raise
    print('Installed inactive KIMnet files; no import or timer started.')


if __name__ == '__main__':
    main()
