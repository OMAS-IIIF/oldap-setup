#!/usr/bin/env python3
"""Fetch a published snapshot and prepare a portable, verified database reset.

Ordinary fetch is read-only; fresh explicitly requests a new producer backup.
This is a one-way replacement, not a merge. Only stopped development targets
can be replaced; previous dataset and Redis state remain available for rollback.
The reset-local command coordinates service stop/start; apply alone does not.
"""
import argparse
from contextlib import contextmanager, ExitStack
from datetime import datetime, timezone
import fcntl
import hashlib
import json
import os
import plistlib
from pathlib import Path, PurePosixPath
import re
import shutil
import socket
import subprocess
import sys
import tarfile
import tempfile
from uuid import uuid4

DEFAULT_SOURCES = Path(__file__).resolve().parents[1] / 'config/database-sync-sources.json'


def sha256(path):
    """Stream large archives rather than loading them into memory."""
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def private_json(path, data):
    """Write a private operator receipt; never include source credentials."""
    with tempfile.NamedTemporaryFile(mode='w', dir=path.parent, delete=False) as stream:
        temporary = Path(stream.name)
        json.dump(data, stream, indent=2); stream.write('\n'); stream.flush(); os.fsync(stream.fileno())
    temporary.chmod(0o600)
    temporary.replace(path)
    descriptor = os.open(path.parent, os.O_RDONLY)
    try: os.fsync(descriptor)
    finally: os.close(descriptor)


def ordinary(path):
    """Reject symlinked paths, including symlinked parent directories."""
    path = path.absolute()
    if path.resolve() != path or not path.exists():
        raise ValueError('Expected an existing ordinary path: ' + str(path))
    return path


def manifest(data, source):
    """Validate a completed producer marker against locally trusted source policy."""
    sid = data.get('snapshot_id', '')
    if not re.fullmatch(r'[A-Za-z0-9_-]+', sid) or data.get('status') != 'offline-compared':
        raise ValueError('Source snapshot is not a completed offline-compared backup')
    entry = data['api']
    if entry.get('path') != source['snapshot_root'] + '/oldap-jena-snapshot-' + sid + '/api.tar':
        raise ValueError('Unexpected source archive path')
    if type(entry.get('bytes')) is not int or entry['bytes'] <= 0:
        raise ValueError('Invalid source archive length')
    if not re.fullmatch(r'[0-9a-f]{64}', entry.get('sha256', '')):
        raise ValueError('Invalid source digest')
    completed = datetime.fromisoformat(data['completed_at'].replace('Z', '+00:00'))
    if completed.tzinfo is None or completed > datetime.now(timezone.utc):
        raise ValueError('Invalid source completion time')
    return data


def verify_archive(path, data):
    """Require the exact producer-published API tar before extraction."""
    ordinary(path)
    if not path.is_file() or path.stat().st_size != data['api']['bytes'] or sha256(path) != data['api']['sha256']:
        raise ValueError('Source archive size/checksum mismatch')


def fetch(source, output):
    """Download one immutable API snapshot; never invoke a source backup or writer."""
    output = output.absolute()
    output.mkdir(mode=0o700, parents=True, exist_ok=False)
    ordinary(output)
    if not re.fullmatch(r'[A-Za-z0-9_.-]+@[A-Za-z0-9.-]+', source['ssh']):
        raise ValueError('Expected an explicit SSH user@host')
    ssh = ['ssh', '-o', 'BatchMode=yes', '-o', 'StrictHostKeyChecking=yes', source['ssh']]
    def read(remote):
        if not re.fullmatch(r'/[A-Za-z0-9_./-]+', remote):
            raise ValueError('Unsafe source path')
        return json.loads(subprocess.check_output([*ssh, 'cat', remote]))
    data = manifest(read(source['latest']), source)
    marker = source['snapshot_root'] + '/oldap-jena-snapshot-' + data['snapshot_id'] + '/ready.json'
    if manifest(read(marker), source) != data:
        raise ValueError('Latest and immutable snapshot markers disagree')
    if shutil.disk_usage(output).free < data['api']['bytes'] + 1024**3:
        raise ValueError('Insufficient space for download plus 1 GiB reserve')
    part = output / 'api.tar.partial'
    with part.open('xb') as stream:
        subprocess.run([*ssh, 'cat', data['api']['path']], stdout=stream, check=True)
    verify_archive(part, data)
    if read(marker) != data:
        raise ValueError('Source marker changed during transfer')
    part.rename(output / 'api.tar')
    private_json(output / 'manifest.json', data)
    print('Downloaded snapshot:', data['snapshot_id'], 'completed:', data['completed_at'])


def inventory(root):
    """Inventory regular files and directories without following links."""
    files, directories = {}, []
    for path in sorted(root.rglob('*')):
        ordinary(path)
        relative = path.relative_to(root).as_posix()
        if path.is_dir(): directories.append(relative)
        elif path.is_file(): files[relative] = {'bytes': path.stat().st_size, 'sha256': sha256(path)}
        else: raise ValueError('Dataset contains a special file')
    return {'files': files, 'directories': directories}


def active_build(tar, source):
    """Resolve the read-only Jena mount from the snapshot's own Compose selection."""
    compose = 'opt/oldap/compose/'

    def read_unique(name):
        members = [m for m in tar if m.name == name]
        if len(members) != 1 or not members[0].isfile():
            raise ValueError('Missing or ambiguous active release evidence')
        return tar.extractfile(members[0]).read()

    env = read_unique(compose + '.env').decode().splitlines()
    selections = [line.split('=', 1)[1] for line in env if line.startswith('COMPOSE_FILE=')]
    if len(selections) != 1:
        raise ValueError('Ambiguous Compose selection')
    overrides = [name for name in selections[0].split(':') if name.startswith('service-release-')]
    if not overrides:
        return None
    if len(overrides) != 1 or not re.fullmatch(r'service-release-[a-f0-9]{64}\.json', overrides[0]):
        raise ValueError('Missing or ambiguous active service override')
    override = json.loads(read_unique(compose + overrides[0]))
    volumes = override['services']['oldap-jena']['volumes']
    mounts = [v for v in volumes if v['target'] == '/opt/oldap-jena/release']
    if len(mounts) != 1 or mounts[0]['type'] != 'bind' or mounts[0]['read_only'] is not True:
        raise ValueError('Invalid Jena release mount')
    path = mounts[0]['source']
    prefix = '/' + source['runtime_prefix'] + '/releases/service-'
    if not path.startswith(prefix) or not re.fullmatch('[a-f0-9]{64}', path[len(prefix):]):
        raise ValueError('Unexpected Jena release directory')
    raw = read_unique(path[1:] + '/build.json')
    if hashlib.sha256(raw).hexdigest() != path[len(prefix):]:
        raise ValueError('Active build digest mismatch')
    return json.loads(raw)


def prepare(source, source_name, archive, marker, output):
    """Extract only RDF storage/index state; never restore server secrets/configuration."""
    data = manifest(json.loads(ordinary(marker).read_text()), source)
    verify_archive(archive, data)
    output = output.absolute()
    if output.exists(): raise FileExistsError(output)
    prefix = PurePosixPath(source['dataset_prefix'])
    if prefix.is_absolute() or '..' in prefix.parts: raise ValueError('Invalid dataset prefix')
    with tarfile.open(archive) as tar:
        selected, names, releases = [], set(), []
        for member in tar:
            path = PurePosixPath(member.name)
            if path.is_relative_to(prefix):
                relative = path.relative_to(prefix)
                if '..' in relative.parts or str(path) != member.name.rstrip('/') or not (member.isfile() or member.isdir()):
                    raise ValueError('Unsafe dataset archive member')
                if str(relative) in names: raise ValueError('Duplicate dataset member')
                names.add(str(relative))
                selected.append((member, relative))
            elif path.is_relative_to(source['runtime_prefix']) and path.name == 'build.json' and member.isfile():
                releases.append(json.load(tar.extractfile(member)))
        # Legacy snapshots without a Compose override must agree across all builds.
        if any(m.name == 'opt/oldap/compose/.env' for m in tar):
            active = active_build(tar, source)
            if active is not None:
                releases = [active]
        if not selected or not releases or any(r.get('fuseki_sha256') != source['fuseki_sha256'] for r in releases):
            raise ValueError('Missing dataset or incompatible Fuseki release evidence')
        output.mkdir(mode=0o700, parents=True)
        dataset = output / 'dataset'; dataset.mkdir(mode=0o700)
        for member, relative in selected:
            path = dataset / relative
            if member.isdir(): path.mkdir(mode=0o700, parents=True, exist_ok=True)
            else:
                path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
                with tar.extractfile(member) as incoming, path.open('xb') as target:
                    shutil.copyfileobj(incoming, target, 1024 * 1024)
                path.chmod(0o600)
        validate_dataset(dataset)
        private_json(output / 'bundle.json', {'format': 1, 'source': source_name,
            'snapshot_id': data['snapshot_id'], 'completed_at': data['completed_at'],
            'source_archive_sha256': data['api']['sha256'], 'fuseki_sha256': source['fuseki_sha256'],
            'dataset': inventory(dataset)})
    print('Prepared database only:', output)


def validate_dataset(path):
    """Require a complete OLDAP storage marker and no interrupted maintenance."""
    if (path / 'oldap-service-format').read_text() != 'oldap-jena-service-1\n':
        raise ValueError('Unsupported OLDAP dataset format')
    if (path / 'compaction.pending').exists(): raise ValueError('Interrupted source compaction')
    if not any(p.is_dir() for p in path.glob('Data-*')):
        raise ValueError('Missing TDB generation')


def verify_bundle(bundle):
    """Verify all prepared database bytes before a target can be stopped/replaced."""
    ordinary(bundle)
    ordinary(bundle / 'dataset')
    data = json.loads(ordinary(bundle / 'bundle.json').read_text())
    if data.get('format') != 1 or inventory(bundle / 'dataset') != data['dataset']:
        raise ValueError('Prepared bundle integrity mismatch')
    validate_dataset(bundle / 'dataset')
    return data


def target_paths(target):
    """Allow only the installed native development Mac or the fixed home API VM."""
    if target == 'local':
        if sys.platform != 'darwin': raise ValueError('Local target requires the development Mac')
        root = Path.home() / 'Library/Application Support/OLDAP/local-jena'
        # Older distributions may remain installed alongside the configured one.
        agent = ordinary(Path.home() / 'Library/LaunchAgents/org.oldap.jena.plist')
        settings = plistlib.loads(agent.read_bytes())
        args = settings.get('ProgramArguments')
        if (settings.get('Label') != 'org.oldap.jena' or not isinstance(args, list)
                or not args or not isinstance(args[0], str)
                or settings.get('Program', args[0]) != args[0]):
            raise ValueError('Cannot establish configured local Jena launcher')
        launcher = ordinary(Path(args[0]))
        if not launcher.is_relative_to(root) or launcher.name != 'start' or not launcher.is_file():
            raise ValueError('Unexpected local Jena launcher')
        return root / 'dataset', root / 'redis', launcher.parent / 'lib/fuseki-server.jar'
    if target == 'home':
        if socket.gethostname().split('.')[0] != 'api' or os.geteuid() != 0:
            raise ValueError('Home replacement requires root on api.home.org')
        # Resolve installed mounts, not guessed historical release directories.
        rows = json.loads(subprocess.check_output(['docker', 'inspect', 'compose-oldap-jena-1', 'redis']))
        maps = [{m['Destination']: m['Source'] for m in row['Mounts'] if m['Type'] == 'bind'} for row in rows]
        root = Path(maps[0]['/var/lib/oldap-jena'])
        if not str(root).startswith('/srv/storage/oldap-jena-home-'):
            raise ValueError('Refusing non-home dataset root')
        if Path(maps[1]['/data']) != root / 'redis':
            raise ValueError('Refusing Redis outside the home Jena state root')
        return root / 'dataset', Path(maps[1]['/data']), Path(maps[0]['/opt/oldap-jena/release']) / 'lib/fuseki-server.jar'
    raise ValueError('Production is never a supported reset target')


def require_stopped(target):
    """Refuse live native/Compose services; peer-media quiescence is an operator assertion."""
    if target == 'local':
        for label in ('org.oldap.api', 'org.oldap.jena', 'org.oldap.jena-identity', 'org.oldap.jena-redis', 'org.oldap.jena-console'):
            if subprocess.run(['launchctl', 'print', f'gui/{os.getuid()}/{label}'], capture_output=True).returncode == 0:
                raise ValueError('Run make services-stop before replacing the local dataset')
    if target == 'home' and not Path('/var/lib/oldap-jena-recovery/maintenance').is_file():
        raise ValueError('Pause home namespace recovery before replacement')
    result = subprocess.run(['docker', 'ps', '-q'], capture_output=True, text=True)
    if result.returncode and target != 'local': raise ValueError('Cannot verify stopped target Docker services')
    if not result.returncode and result.stdout.strip():
        raise ValueError('All target Docker consumers must be stopped before reset')


@contextmanager
def dataset_lock(dataset):
    """Hold TDB's POSIX lock throughout replacement, refusing a running database."""
    with ordinary(dataset / 'tdb.lock').open('r+b') as stream:
        fcntl.lockf(stream, fcntl.LOCK_EX | fcntl.LOCK_NB)
        yield


def replace(bundle, target, *, apply=False, confirm=None, quiesced=False):
    """Stage a copy, retain target RDF/Redis, then switch while all clients are stopped.

    A failed switch restores previous directories. Services remain stopped on
    success or failure. Redis is reset to avoid target caches/sessions/leases from
    the old database. Source Redis and all media/configuration remain untouched.
    """
    data = verify_bundle(bundle)
    dataset, redis, jar = map(ordinary, target_paths(target))
    if sha256(jar) != data['fuseki_sha256']: raise ValueError('Source/target Fuseki versions differ')
    if dataset.is_relative_to(bundle) or bundle.is_relative_to(dataset): raise ValueError('Bundle overlaps live target')
    if dataset.parent.stat().st_dev != redis.parent.stat().st_dev: raise ValueError('Target state must share a filesystem')
    report = {'target': target, 'dataset': str(dataset), 'source': data['source'],
              'snapshot_id': data['snapshot_id'], 'completed_at': data['completed_at'],
              'mode': 'replace, not merge', 'media': 'unchanged', 'configuration': 'unchanged',
              'redis': 'retained for rollback, then initialized empty'}
    if not apply: return report
    if confirm != target or not quiesced:
        raise ValueError('Apply requires --confirm TARGET and --quiesced (no pending media jobs)')
    require_stopped(target)
    if shutil.disk_usage(dataset.parent).free < sum(f['bytes'] for f in data['dataset']['files'].values()) + 1024**3:
        raise ValueError('Insufficient free space for staging plus 1 GiB reserve')
    run = dataset.parent / ('database-reset-' + datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ') + '-' + uuid4().hex[:8])
    run.mkdir(mode=0o700)
    with ExitStack() as locks:
        lock_paths = [dataset.parent / '.database-reset.lock']
        if target == 'local': lock_paths.append(dataset.parent / 'development-control.lock')
        else:
            lock_paths.append(Path('/var/lib/oldap-jena-recovery/lock'))
            batch = Path('/srv/storage/oldap-data/job-locks/maintenance.lock')
            if batch.exists(): lock_paths.append(batch)
        for path in lock_paths:
            control = locks.enter_context(path.open('a'))
            fcntl.flock(control, fcntl.LOCK_EX | fcntl.LOCK_NB)
        shutil.copytree(bundle / 'dataset', run / 'incoming')
        if inventory(run / 'incoming') != data['dataset']: raise ValueError('Staged copy verification failed')
        for path in (run / 'incoming').rglob('*'):
            if path.is_file():
                with path.open('rb') as stream: os.fsync(stream.fileno())
        require_stopped(target)
        if tuple(map(ordinary, target_paths(target))) != (dataset, redis, jar) or sha256(jar) != data['fuseki_sha256']:
            raise ValueError('Target paths or Fuseki changed during preparation')
        owner = dataset.stat(); redis_owner = redis.stat()
        if os.geteuid() == 0:
            for path in [run / 'incoming', *(run / 'incoming').rglob('*')]: os.chown(path, owner.st_uid, owner.st_gid)
        private_json(run / 'receipt.json', {**report, 'status':'prepared', 'previous_dataset':str(run/'previous-dataset'), 'previous_redis':str(run/'previous-redis')})
        with dataset_lock(dataset):
            try:
                dataset.rename(run / 'previous-dataset')
                redis.rename(run / 'previous-redis')
                (run / 'incoming').rename(dataset)
                redis.mkdir(mode=0o700)
                if os.geteuid() == 0: os.chown(redis, redis_owner.st_uid, redis_owner.st_gid)
            except BaseException:
                if (run / 'previous-dataset').exists():
                    if dataset.exists(): dataset.rename(run / 'failed-dataset')
                    (run / 'previous-dataset').rename(dataset)
                if (run / 'previous-redis').exists():
                    if redis.exists(): redis.rename(run / 'failed-redis')
                    (run / 'previous-redis').rename(redis)
                raise
        report.update(status='replaced-services-still-stopped', rollback=str(run),
                      previous_dataset=str(run/'previous-dataset'), previous_redis=str(run/'previous-redis'))
        private_json(run / 'receipt.json', report)
    return report




def rollback(run, target, confirm, quiesced):
    """Restore the retained dataset/Redis pair while preserving post-reset data.

    For completed resets only. Interrupted switches retain a prepared receipt
    and require operator inspection rather than guessing which rename completed.
    """
    if confirm != target or not quiesced: raise ValueError('Rollback requires explicit target and quiescence')
    dataset, redis, jar = map(ordinary, target_paths(target))
    run = ordinary(run)
    if run.parent != dataset.parent or not run.name.startswith('database-reset-'):
        raise ValueError('Rollback directory is outside this target')
    receipt = json.loads(ordinary(run / 'receipt.json').read_text())
    if receipt.get('target') != target or receipt.get('status') != 'replaced-services-still-stopped':
        raise ValueError('Not a completed reset for this target; inspect interrupted state manually')
    previous = ordinary(run / 'previous-dataset'); old_redis = ordinary(run / 'previous-redis')
    validate_dataset(previous)
    require_stopped(target)
    # Use the same maintenance lock as native lifecycle control or home recovery.
    guard = dataset.parent / 'development-control.lock' if target == 'local' else Path('/var/lib/oldap-jena-recovery/lock')
    with guard.open('a') as lock, (dataset.parent / '.database-reset.lock').open('a') as reset_lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        fcntl.flock(reset_lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        require_stopped(target)
        if (run / 'post-reset-dataset').exists() or (run / 'post-reset-redis').exists():
            raise ValueError('Rollback was already attempted; inspect retained state')
        with dataset_lock(dataset):
            dataset.rename(run / 'post-reset-dataset')
            try:
                redis.rename(run / 'post-reset-redis')
                previous.rename(dataset)
                old_redis.rename(redis)
            except BaseException:
                if dataset.exists(): dataset.rename(previous)
                (run / 'post-reset-dataset').rename(dataset)
                if (run / 'post-reset-redis').exists():
                    if redis.exists(): redis.rename(old_redis)
                    (run / 'post-reset-redis').rename(redis)
                raise
        receipt['status'] = 'rolled-back-services-still-stopped'
        private_json(run / 'receipt.json', receipt)
    return receipt

def fresh(source, source_name, confirm, become_file):
    """Explicitly invoke the existing matched producer; never run on ordinary fetch."""
    if confirm != source_name:
        raise ValueError('Fresh backup requires --confirm-source matching the source name')
    if become_file.stat().st_mode & 0o077:
        raise ValueError('Become credential file must be private')
    limit = source['ansible_limit']
    if not re.fullmatch(r'[A-Za-z0-9_-]+', limit): raise ValueError('Invalid source inventory limit')
    subprocess.run(['ansible', '-i', str(DEFAULT_SOURCES.parents[1] / 'inventory.ini'),
                    limit, '-b', '-e', '@' + str(become_file), '-m', 'ansible.builtin.command',
                    '-a', 'systemctl start oldap-jena-backup.service'], check=True)
    print('Fresh producer completed. Fetch verifies its published completion marker.')


def reset_local(bundle, confirm, quiesced):
    """Use the installed lifecycle for an explicitly requested native reset."""
    if confirm != 'local' or not quiesced:
        raise ValueError('Reset requires --confirm local and --quiesced')
    print(json.dumps(replace(bundle, 'local'), indent=2), flush=True)
    api = DEFAULT_SOURCES.parents[2] / 'oldap-api'
    subprocess.run(['make', 'services-stop'], cwd=api, check=True)
    result = replace(bundle, 'local', apply=True, confirm=confirm, quiesced=True)
    print(json.dumps(result, indent=2), flush=True)
    # Keep a failed startup visible; never reopen over an unverified database.
    subprocess.run(['make', 'services-start'], cwd=api, check=True)

def main():
    """Explicit fetch/prepare/plan/apply phases allow switching VPN between networks."""
    os.umask(0o077)
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--sources', type=Path, default=DEFAULT_SOURCES)
    parser.add_argument('--source', default='fasnacht')
    sub = parser.add_subparsers(dest='action', required=True)
    p = sub.add_parser('fresh'); p.add_argument('--confirm-source', required=True); p.add_argument('--become-file', type=Path, required=True)
    p = sub.add_parser('fetch'); p.add_argument('--output', type=Path, required=True)
    p = sub.add_parser('prepare'); p.add_argument('--archive', type=Path, required=True); p.add_argument('--manifest', type=Path, required=True); p.add_argument('--output', type=Path, required=True)
    p = sub.add_parser('rollback'); p.add_argument('--run', type=Path, required=True); p.add_argument('--target', choices=('local','home'), required=True); p.add_argument('--confirm', required=True); p.add_argument('--quiesced', action='store_true')
    p = sub.add_parser('reset-local'); p.add_argument('--bundle', type=Path, required=True); p.add_argument('--confirm', required=True); p.add_argument('--quiesced', action='store_true')
    for mode in ('plan', 'apply'):
        p = sub.add_parser(mode); p.add_argument('--bundle', type=Path, required=True); p.add_argument('--target', choices=('local','home'), required=True)
        if mode == 'apply': p.add_argument('--confirm'); p.add_argument('--quiesced', action='store_true')
    args = parser.parse_args()
    if args.action in ('fetch','prepare','fresh'):
        source = json.loads(args.sources.read_text())[args.source]
        if args.action == 'fresh': fresh(source, args.source, args.confirm_source, args.become_file)
        elif args.action == 'fetch': fetch(source, args.output)
        else: prepare(source, args.source, args.archive, args.manifest, args.output)
    elif args.action == 'rollback': print(json.dumps(rollback(args.run.absolute(), args.target, args.confirm, args.quiesced), indent=2))
    elif args.action == 'reset-local': reset_local(args.bundle.absolute(), args.confirm, args.quiesced)
    else:
        print(json.dumps(replace(args.bundle.absolute(), args.target, apply=args.action=='apply', confirm=getattr(args,'confirm',None), quiesced=getattr(args,'quiesced',False)),indent=2))


if __name__ == '__main__':
    main()
