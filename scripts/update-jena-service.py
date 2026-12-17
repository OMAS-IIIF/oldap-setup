#!/usr/bin/env python3
"""Prepare/switch a verified Jena service without changing data or secrets.

The Ansible wrapper owns two-host draining and startup. This helper changes only the release mount while all namespace consumers are
stopped, using the existing environment selector or an immutable Compose override. A private receipt
retains the exact previous environment for rollback. Plan is read-only.
"""
import argparse
from contextlib import contextmanager
import fcntl
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import tempfile

RELEASE_TARGET = '/opt/oldap-jena/release'
RECOVERY = Path('/var/lib/oldap-jena-recovery')


def run(args, root=None):
    """Capture Docker output privately; never echo expanded secrets on failure."""
    env = {k: v for k, v in os.environ.items() if not k.startswith('COMPOSE_')}
    result = subprocess.run(args, cwd=root, env=env, capture_output=True, text=True, timeout=300)
    if result.returncode:
        raise RuntimeError('Service update command failed; inspect the private host logs.')
    return result.stdout


def compose(root, *args, env_file='.env'):
    """Resolve the installed stack, including optional namespace consumers."""
    return run(['docker', 'compose', '--project-directory', str(root), '--env-file',
                str(root / env_file), '--profile', '*', *args], root)


def atomic(path, data):
    """Durably replace a private regular file, refusing symlink destinations."""
    if path.is_symlink():
        raise ValueError('Symlink destination refused.')
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as stream:
        temp = Path(stream.name)
        stream.write(data)
        stream.flush()
        os.fsync(stream.fileno())
    try:
        temp.chmod(0o600)
        os.replace(temp, path)
        fd = os.open(path.parent, os.O_RDONLY)
        try:
            os.fsync(fd)
        finally:
            os.close(fd)
    finally:
        temp.unlink(missing_ok=True)


def manifest(value):
    """Require a complete, path-safe hash inventory of the reviewed distribution."""
    if set(value) != {'version', 'files'} or not re.fullmatch(r'\d+\.\d+\.\d+', value['version']):
        raise ValueError('Invalid service manifest.')
    required = {'start', 'backup.py', 'build.json', 'FUSEKI_LICENSE', 'FUSEKI_NOTICE',
                'lib/fuseki-server.jar', f'lib/oldap-jena-service-{value["version"]}.jar'}
    if set(value['files']) != required:
        raise ValueError('Unexpected service distribution files.')
    if any(not re.fullmatch('[0-9a-f]{64}', digest) for digest in value['files'].values()):
        raise ValueError('Invalid distribution hash.')
    return value


def verify(directory, expected):
    """Verify all files, rejecting extra files and symlinks before activation."""
    manifest(expected)
    if directory.is_symlink() or not directory.is_dir():
        raise ValueError('Expected an ordinary distribution directory.')
    files = list(directory.rglob('*'))
    if any(p.is_symlink() for p in files):
        raise ValueError('Service distribution contains a symlink.')
    actual = {str(p.relative_to(directory)): hashlib.sha256(p.read_bytes()).hexdigest()
              for p in files if p.is_file()}
    if actual != expected['files'] or not os.access(directory / 'start', os.X_OK):
        raise ValueError('Service distribution differs from reviewed manifest.')
    build = json.loads((directory / 'build.json').read_text())
    if (build['version'] != expected['version'] or
            build['service_sha256'] != actual[f'lib/oldap-jena-service-{expected["version"]}.jar'] or
            build['fuseki_sha256'] != actual['lib/fuseki-server.jar']):
        raise ValueError('Inconsistent service build metadata.')


def selection(data, target=None):
    """Read/replace exactly one release selector while retaining all other bytes."""
    lines = data.splitlines(keepends=True)
    matches = [i for i, line in enumerate(lines) if line.startswith(b'OLDAP_JENA_RELEASE=')]
    if len(matches) != 1:
        raise ValueError('Expected one explicit OLDAP_JENA_RELEASE selector.')
    i = matches[0]
    current = Path(lines[i].decode().split('=', 1)[1].strip().strip('\'"'))
    if not current.is_absolute():
        raise ValueError('Release directory must be absolute.')
    if target is None:
        return current
    lines[i] = ('OLDAP_JENA_RELEASE=' + str(target) + '\n').encode()
    return b''.join(lines)


def services(root, env_file='.env'):
    """Return expanded Compose privately; never include it in reports."""
    return json.loads(compose(root, 'config', '--format', 'json', env_file=env_file))['services']


def report(root, target, expected, *, running=True):
    """Read-only plan; validate the active mount and preserved dataset boundary."""
    manifest(expected)
    if (root / '.env').is_symlink():
        raise ValueError('Symlink environment refused.')
    env = (root / '.env').read_bytes()
    config = services(root)
    owner = config['oldap-jena']
    mounts = [m for m in owner['volumes'] if m['target'] == RELEASE_TARGET]
    if len(mounts) != 1 or not mounts[0].get('read_only') or mounts[0].get('type', 'bind') != 'bind':
        raise ValueError('Expected one read-only service bind mount.')
    current = Path(mounts[0]['source'])
    if not current.is_absolute():
        raise ValueError('Expected an absolute service mount source.')
    if b'OLDAP_JENA_RELEASE=' in env and selection(env) != current:
        raise ValueError('Installed release mount differs from explicit selector.')
    for name in ('oldap-api', 'oldap-jena-identity'):
        if config[name].get('network_mode') != 'service:oldap-jena':
            raise ValueError('Unexpected namespace consumer layout.')
    if target.exists():
        verify(target, expected)
    ids = compose(root, 'ps', '-q', 'oldap-jena').split() if running else []
    if running and len(ids) != 1:
        raise ValueError('Expected one running namespace owner for preview.')
    if running:
        live = json.loads(run(['docker', 'inspect', ids[0]]))[0]
        live_mounts = [m for m in live['Mounts'] if m['Destination'] == RELEASE_TARGET]
        if len(live_mounts) != 1 or live_mounts[0]['Source'] != str(current):
            raise ValueError('Running service differs from selection; resolve interrupted deployment first.')
    unchanged = current == target
    if unchanged:
        verify(current, expected)
    return {'status': 'unchanged' if unchanged else 'planned', 'current': str(current),
            'target': str(target), 'version': expected['version']}


@contextmanager
def maintenance_lock():
    """Serialize selection changes with installed recovery and routine updates."""
    lock = RECOVERY / 'lock'
    if lock.is_symlink() or not lock.is_file():
        raise ValueError('Installed recovery lock is required.')
    with lock.open('r+') as stream:
        fcntl.flock(stream, fcntl.LOCK_EX | fcntl.LOCK_NB)
        yield


def claim():
    """Reserve maintenance before draining; never take over another operation."""
    with maintenance_lock():
        marker = RECOVERY / 'maintenance'
        fd = os.open(marker, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
        os.close(fd)


def require_stopped(root):
    """Refuse any running namespace owner/consumer, including on-demand jobs."""
    if not (RECOVERY / 'maintenance').is_file():
        raise ValueError('Recovery must be paused before switching the service.')
    ids = compose(root, 'ps', '-a', '-q').split()
    if not ids:
        raise ValueError('Installed containers are required.')
    states = json.loads(run(['docker', 'inspect', *ids]))
    owners = [c for c in states if c['Config']['Labels'].get('com.docker.compose.service') == 'oldap-jena']
    if len(owners) != 1 or owners[0]['State']['Running'] or owners[0]['State'].get('ExitCode') == 137:
        raise ValueError('Namespace owner must be cleanly stopped.')
    namespace = 'container:' + owners[0]['Id']
    for c in states:
        name = c['Config']['Labels'].get('com.docker.compose.service')
        if (c['HostConfig'].get('NetworkMode') == namespace or name in ('oldap-api', 'oldap-jena-identity')) and c['State']['Running']:
            raise ValueError('A namespace consumer is still running.')


def consolidated_selection(root, before, target):
    """Select a mount-only immutable overlay for installations with literal paths.

    Existing application selectors and batch overlays are retained. Old service
    overlays remain on disk for rollback but are removed from active selectors.
    """
    name = 'service-release-' + hashlib.sha256(str(target).encode()).hexdigest() + '.json'
    overlay = root / name
    mount = next(m.copy() for m in services(root)['oldap-jena']['volumes']
                 if m['target'] == RELEASE_TARGET)
    mount['source'] = str(target)
    content = (json.dumps({'services': {'oldap-jena': {'volumes': [mount]}}},
                          indent=2) + '\n').encode()
    if overlay.exists():
        if overlay.is_symlink() or overlay.read_bytes() != content:
            raise ValueError('Existing service override differs from expected content.')
    else:
        atomic(overlay, content)
    lines = before.splitlines(keepends=True)
    keys = ('COMPOSE_FILE', 'OLDAP_EUROPEANA_COMPOSE_FILE', 'OLDAP_SWISSCOVERY_COMPOSE_FILE')
    for key in keys:
        matches = [i for i, line in enumerate(lines) if line.startswith((key + '=').encode())]
        if len(matches) > 1:
            raise ValueError('Duplicate Compose selector.')
        if not matches and key != 'COMPOSE_FILE':
            continue
        value = (lines[matches[0]].decode().split('=', 1)[1].strip().strip('\'"')
                 if matches else 'docker-compose.yml')
        files = []
        for item in value.split(':'):
            path = Path(item) if item.startswith('/') else root / item
            if path.parent.resolve() != root.resolve() or path.is_symlink() or not path.is_file():
                raise ValueError('Unsupported installed Compose selection.')
            if not re.fullmatch(r'service-release-[a-f0-9]{64}\.json', path.name):
                files.append(item)
        replacement = (key + '=' + ':'.join([*files, name]) + '\n').encode()
        if matches:
            lines[matches[0]] = replacement
        else:
            if lines and not lines[-1].endswith(b'\n'):
                lines[-1] += b'\n'
            lines.append(replacement)
    return b''.join(lines)


def switch(root, target, expected, receipt):
    """Validate a mount-only candidate, save rollback bytes, then select it."""
    with maintenance_lock():
        require_stopped(root)
        verify(target, expected)
        before = (root / '.env').read_bytes()
        report(root, target, expected, running=False)
        after = (selection(before, target) if b'OLDAP_JENA_RELEASE=' in before
                 else consolidated_selection(root, before, target))
        receipt.mkdir(mode=0o700, exist_ok=False)
        atomic(receipt / 'before.env', before)
        atomic(receipt / 'after.env', after)
        # Compose resolves paths against the installed project, not the receipt.
        candidate = str(receipt / 'after.env')
        original = services(root)
        proposed = services(root, candidate)
        wanted = json.loads(json.dumps(original))
        for mount in wanted['oldap-jena']['volumes']:
            if mount['target'] == RELEASE_TARGET:
                mount['source'] = str(target)
        if proposed != wanted:
            raise ValueError('Candidate changes fields other than the service release mount.')
        if (root / '.env').read_bytes() != before:
            raise ValueError('Installed environment changed during preflight.')
        atomic(root / '.env', after)


def rollback(root, receipt):
    """Restore selection only after a clean drain; never overwrite concurrent edits."""
    with maintenance_lock():
        require_stopped(root)
        current = (root / '.env').read_bytes()
        before = (receipt / 'before.env').read_bytes()
        if current not in (before, (receipt / 'after.env').read_bytes()):
            raise ValueError('Concurrent environment change; manual recovery required.')
        atomic(root / '.env', before)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action', choices=('verify', 'plan', 'claim', 'switch', 'rollback'))
    parser.add_argument('--root', type=Path, default=Path('/opt/oldap/compose'))
    parser.add_argument('--release', type=Path)
    parser.add_argument('--manifest', type=json.loads)
    parser.add_argument('--receipt', type=Path)
    args = parser.parse_args()
    try:
        if args.action == 'verify':
            verify(args.release, args.manifest)
        elif args.action == 'plan':
            print(json.dumps(report(args.root, args.release, args.manifest)))
            return
        elif args.action == 'claim':
            claim()
        elif args.action == 'switch':
            switch(args.root, args.release, args.manifest, args.receipt)
        else:
            rollback(args.root, args.receipt)
        print(json.dumps({'status': args.action + ' completed'}))
    except Exception as error:
        parser.exit(1, 'Jena service update failed: ' + str(error) + '\n')


if __name__ == '__main__':
    main()
