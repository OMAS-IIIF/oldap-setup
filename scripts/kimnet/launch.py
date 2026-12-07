#!/usr/bin/env python3
"""Run explicit KIMnet cohorts using the installed Jena stack and shared locks."""
import argparse
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import subprocess
import stat
import sys
import uuid


MAINTENANCE = Path("/srv/storage/oldap-data/job-locks/maintenance.lock")
COMPOSE = Path("/opt/oldap/compose")
PRIVATE = Path("/srv/storage/oldap-data/oldap-harvesters/kimnet")

def main():
    """Resolve the literal batch selector privately; default to metadata preview."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('cohort', choices=('pilot', 'full'))
    parser.add_argument('--write-oldap', action='store_true', help='Explicitly import the reviewed cohort')
    parser.add_argument('--no-mail', action='store_true', help='Home only: retain private log without email')
    args = parser.parse_args()
    folder = COMPOSE
    private = PRIVATE
    settings = dict(line.split('=', 1) for line in (folder / '.env').read_text().splitlines()
                    if '=' in line and not line.lstrip().startswith('#'))
    selection = settings['OLDAP_EUROPEANA_COMPOSE_FILE'].strip().strip('\"\'')
    files = [str(Path(p) if Path(p).is_absolute() else folder / p) for p in selection.split(':')]
    if not files or not all(Path(p).is_file() for p in files):
        raise ValueError('Missing installed batch Compose input')
    files.append(str(private / 'kimnet-compose.yml'))
    os.environ['COMPOSE_FILE'] = ':'.join(files)
    base = ['docker', 'compose', '--project-directory', str(folder), '--env-file', str(folder / '.env')]
    resolved = subprocess.run(base + ['--profile', '*', 'config', '--format', 'json'], capture_output=True, text=True)
    if resolved.returncode:
        raise SystemExit('Cannot resolve KIMnet configuration; no job started')
    service = json.loads(resolved.stdout)['services']['oldap-harvesters']
    environment = service['environment']
    if environment.get('OLDAP_BACKEND') != 'jena' or not all(
            environment.get(key) for key in ('OLDAP_STAGING_LOCK_REDIS_URL', 'OLDAP_ARCHIVE_POLICY_FILE')):
        raise ValueError('KIMnet requires the installed Jena policy and writer gate')
    if args.write_oldap:
        lock = MAINTENANCE
        try:
            ready = stat.S_ISREG(lock.lstat().st_mode)
        except FileNotFoundError:
            ready = False
        mounted = any(v.get('target') == '/run/oldap-batch/locks' and
                      v.get('source') == str(lock.parent) for v in service.get('volumes', []))
        if not ready or not mounted:
            raise ValueError('Writes require an existing regular shared maintenance lock and mount')
    stamp = datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ') + '-' + uuid.uuid4().hex[:12]
    name = args.cohort + '-' + stamp
    command = base + ['run', '--rm', '--no-deps', '-T', '--name', 'oldap-batch-kimnet-' + stamp,
                      '--entrypoint', 'python /run/kimnet/kimnet-lock.py', 'oldap-harvesters',
                      '--config', '/run/kimnet/' + args.cohort + '.toml',
                      '--report-dir', '/reports/' + args.cohort]
    mode = 'write-oldap' if args.write_oldap else 'dry-run'
    command += ['--write-oldap'] if args.write_oldap else [
        '--dry-run-fasnacht-output', '/evidence/' + name + '.jsonl']
    if args.no_mail:
        # Explicit Home policy; preserve diagnostics and validate summary without mail.
        sys.path.insert(0, str(private))
        from run_kimnet import read_summary
        log = private / 'evidence' / (name + '.log')
        with log.open('x+b') as stream:
            log.chmod(0o600)
            result = subprocess.run(command, stdout=stream, stderr=subprocess.STDOUT)
            stream.flush()
            summary = read_summary(stream, mode)
        if summary is not None:
            print(json.dumps(summary))
        raise SystemExit(result.returncode or (0 if summary is not None else 1))
    os.execv(sys.executable, [sys.executable, str(private / 'run_kimnet.py'),
                             '--log', str(private / 'evidence' / (name + '.log')),
                             '--expected-mode', mode, '--', *command])


if __name__ == '__main__':
    main()
