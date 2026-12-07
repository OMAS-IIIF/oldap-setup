#!/usr/bin/env python3
"""Derive private KIMnet configs from installed OLDAP settings; never connect."""
import json
from pathlib import Path
import sys
import tomllib


def main():
    """Read existing config, approved references and template; create fresh files."""
    installed, refs, template, target = map(Path, sys.argv[1:])
    data = tomllib.loads(installed.read_text())
    refs = json.loads(refs.read_text())
    body = template.read_text()
    oldap = data['oldap']
    if oldap['project'] != 'fasnacht':
        raise ValueError('Expected fasnacht project')
    if not (oldap.get('credentials_file') or oldap.get('token_file')):
        raise ValueError('Mounted credentials are required')
    if oldap.get('password'):
        raise ValueError('Use mounted credentials, not inline passwords')
    permissions = data['fasnacht']['permissions']
    if not permissions:
        raise ValueError('Explicit resource permissions required')
    def section(name, values):
        lines = ['[' + name + ']']
        for key, value in values.items():
            if not isinstance(value, (str, int, float, bool)):
                raise ValueError('Expected scalar setting')
            lines.append(json.dumps(key) + ' = ' + json.dumps(value, ensure_ascii=False))
        return '\n'.join(lines) + '\n'
    body = body.replace('[kimnet]\n', '[kimnet]\nexternal_source = ' + json.dumps(refs['external_source']) + '\n', 1)
    body += '\n' + section('kimnet.media_agents', refs['media_agents'])
    body += '\n' + section('oldap', oldap)
    body += '\n' + section('fasnacht.permissions', permissions)
    if set(refs['media_agents']) != set(tomllib.loads(body)['kimnet']['institutions']):
        raise ValueError('Exact approved institution references required')
    pilot = body.replace('terms = "_fulltext_:(fasnacht* OR fastnacht* OR fasnet* OR karneval*)"', 'terms = \'uuid:("6bbdc39b-f8d2-4917-8a50-3799a8e6853b" OR "1c2812ec-0085-427c-8009-a50c323ed1ac")\'\nrows = 10')
    for name, text in [('full.toml', body), ('pilot.toml', pilot)]:
        tomllib.loads(text)
        with (target / name).open('x') as stream:
            stream.write(text)
        (target / name).chmod(0o600)


if __name__ == '__main__':
    main()
