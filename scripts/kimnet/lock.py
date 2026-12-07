#!/usr/bin/env python3
"""Hold the KIMnet overlap lock across the common maintenance lock and CLI."""
import fcntl
import argparse
import os
import sys
import stat
from pathlib import Path


MAINTENANCE = Path("/run/oldap-batch/locks/maintenance.lock")

def main():
    """Fail on concurrent KIMnet, then execute the existing maintenance wrapper."""
    parser = argparse.ArgumentParser(allow_abbrev=False)
    parser.add_argument('--config')
    parser.add_argument('--report-dir')
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--write-oldap', action='store_true')
    mode.add_argument('--dry-run-fasnacht-output')
    args = parser.parse_args()
    fd = os.open('/reports/kimnet.lock', os.O_CREAT | os.O_RDWR, 0o600)
    try:
        fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except BlockingIOError:
        raise SystemExit(75)
    os.set_inheritable(fd, True)
    path = MAINTENANCE
    try:
        shared = stat.S_ISREG(path.lstat().st_mode)
    except FileNotFoundError:
        shared = False
    if not shared:
        if args.write_oldap:
            raise SystemExit('Writes require an existing regular shared maintenance lock')
        os.execvp('oldap-harvest-kimnet', ['oldap-harvest-kimnet', *sys.argv[1:]])
    else:
        os.execvp('python', ['python', '/run/kimnet/run-locked.py',
                             str(path), 'oldap-harvest-kimnet', *sys.argv[1:]])


if __name__ == '__main__':
    main()
