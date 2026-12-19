"""Database reset accepts only verified offline snapshots and preserves rollback state."""
import importlib.util
import io
import json
import plistlib
from pathlib import Path
import tarfile
from unittest.mock import patch

import pytest

spec = importlib.util.spec_from_file_location('database_sync', Path(__file__).parents[1]/'scripts/sync-database.py')
sync = importlib.util.module_from_spec(spec); spec.loader.exec_module(sync)


def fixture(tmp_path, extra=None):
    source = {'snapshot_root':'/snapshots','dataset_prefix':'runtime/data/dataset',
              'runtime_prefix':'runtime', 'fuseki_sha256':sync.hashlib.sha256(b'fuseki').hexdigest()}
    entries={'runtime/data/dataset/oldap-service-format':b'oldap-jena-service-1\n',
             'runtime/data/dataset/tdb.lock':b'', 'runtime/data/dataset/Data-0001/nodes.dat':b'RDF',
             'runtime/data/dataset/managed-text/configuration.json':b'{}',
             'runtime/releases/current/build.json':json.dumps({'fuseki_sha256':source['fuseki_sha256']}).encode(),
             'runtime/config/service.properties':b'NEVER COPY SOURCE SECRETS'}
    if isinstance(extra, dict):
        entries.update(extra)
        extra = None
    archive=tmp_path/'api.tar'
    with tarfile.open(archive,'w') as tar:
        for name,data in entries.items():
            member=tarfile.TarInfo(name);member.size=len(data);tar.addfile(member,io.BytesIO(data))
        if extra: tar.addfile(extra)
    data={'snapshot_id':'fixture', 'status':'offline-compared','completed_at':'2026-01-01T00:00:00Z',
          'api':{'path':'/snapshots/oldap-jena-snapshot-fixture/api.tar','bytes':archive.stat().st_size,'sha256':sync.sha256(archive)}}
    marker=tmp_path/'manifest.json';marker.write_text(json.dumps(data))
    return source,archive,marker,tmp_path/'bundle'


def prepared(tmp_path):
    source,archive,marker,bundle=fixture(tmp_path)
    sync.prepare(source,'fixture',archive,marker,bundle)
    return source,bundle


def test_prepare_excludes_configuration_and_verifies_every_file(tmp_path):
    source,bundle=prepared(tmp_path)
    assert set(p.name for p in bundle.iterdir())=={'bundle.json','dataset'}
    assert sync.verify_bundle(bundle)['source']=='fixture'
    (bundle/'dataset/Data-0001/nodes.dat').write_text('tampered')
    with pytest.raises(ValueError,match='integrity'): sync.verify_bundle(bundle)


@pytest.mark.parametrize('kind',['traversal','symlink','duplicate','hardlink'])
def test_unsafe_dataset_members_are_rejected_before_extract(tmp_path,kind):
    name='runtime/data/dataset/../escape' if kind=='traversal' else 'runtime/data/dataset/tdb.lock'
    member=tarfile.TarInfo(name)
    if kind=='symlink': member.type=tarfile.SYMTYPE;member.linkname='/etc/passwd'
    if kind=='hardlink': member.type=tarfile.LNKTYPE;member.linkname='/etc/passwd'
    source,archive,marker,bundle=fixture(tmp_path,member)
    with pytest.raises(ValueError): sync.prepare(source,'fixture',archive,marker,bundle)
    assert not bundle.exists()


def test_bad_checksum_is_rejected(tmp_path):
    source,archive,marker,bundle=fixture(tmp_path)
    with archive.open('ab') as f: f.write(b'bad')
    with pytest.raises(ValueError,match='checksum'):sync.prepare(source,'fixture',archive,marker,bundle)
    assert not bundle.exists()


def test_plan_is_read_only_and_apply_retains_dataset_and_redis(tmp_path):
    source,bundle=prepared(tmp_path)
    root=tmp_path/'target';root.mkdir()
    dataset=root/'dataset';dataset.mkdir();(dataset/'tdb.lock').touch();(dataset/'old').write_text('old RDF')
    redis=root/'redis';redis.mkdir();(redis/'dump.rdb').write_text('old sessions')
    jar=root/'fuseki.jar';jar.write_bytes(b'fuseki')
    with patch.object(sync,'target_paths',return_value=(dataset,redis,jar)):
        report=sync.replace(bundle,'local')
        assert report['mode']=='replace, not merge' and (dataset/'old').exists()
        with pytest.raises(ValueError,match='confirm'):sync.replace(bundle,'local',apply=True)
        with patch.object(sync,'require_stopped',side_effect=ValueError('live')):
            with pytest.raises(ValueError,match='live'):sync.replace(bundle,'local',apply=True,confirm='local',quiesced=True)
        with patch.object(sync,'require_stopped'):
            result=sync.replace(bundle,'local',apply=True,confirm='local',quiesced=True)
    assert (dataset/'Data-0001/nodes.dat').read_bytes()==b'RDF'
    assert list(redis.iterdir())==[]
    rollback=Path(result['rollback'])
    assert (rollback/'previous-dataset/old').read_text()=='old RDF'
    assert (rollback/'previous-redis/dump.rdb').read_text()=='old sessions'


def test_failed_second_rename_restores_original_dataset(tmp_path):
    source,bundle=prepared(tmp_path)
    root=tmp_path/'target';root.mkdir()
    dataset=root/'dataset';dataset.mkdir();(dataset/'tdb.lock').touch();(dataset/'old').touch()
    redis=root/'redis';redis.mkdir();jar=root/'fuseki.jar';jar.write_bytes(b'fuseki')
    real_rename=Path.rename
    def rename(path,target):
        if path==redis:raise OSError('injected switch failure')
        return real_rename(path,target)
    with patch.object(sync,'target_paths',return_value=(dataset,redis,jar)), patch.object(sync,'require_stopped'), patch.object(Path,'rename',rename):
        with pytest.raises(OSError,match='injected'):sync.replace(bundle,'local',apply=True,confirm='local',quiesced=True)
    assert (dataset/'old').exists() and redis.is_dir()


def test_production_is_never_a_target():
    with pytest.raises(ValueError,match='Production'):sync.target_paths('production')


def test_fetch_only_uses_read_commands_and_publishes_after_digest_verification(tmp_path):
    source,archive,marker,_=fixture(tmp_path)
    source.update(ssh='user@source.example',latest='/latest.json')
    data=json.loads(marker.read_text()); output=tmp_path/'download'
    commands=[]
    def read(args):
        commands.append(args);return json.dumps(data).encode()
    def transfer(args,stdout,check):
        commands.append(args);stdout.write(archive.read_bytes())
    with patch.object(sync.subprocess,'check_output',read),patch.object(sync.subprocess,'run',transfer):
        sync.fetch(source,output)
    assert (output/'manifest.json').is_file()
    assert sync.sha256(output/'api.tar')==data['api']['sha256']
    assert all(cmd[-2]=='cat' for cmd in commands)


def test_interrupted_transfer_is_not_published(tmp_path):
    source,archive,marker,_=fixture(tmp_path)
    source.update(ssh='user@source.example',latest='/latest.json')
    def transfer(args,stdout,check):
        stdout.write(b'partial');raise OSError('interrupted')
    output=tmp_path/'download'
    with patch.object(sync.subprocess,'check_output',return_value=marker.read_bytes()),patch.object(sync.subprocess,'run',transfer):
        with pytest.raises(OSError,match='interrupted'):sync.fetch(source,output)
    assert not (output/'manifest.json').exists() and not (output/'api.tar').exists()


def test_source_manifest_change_prevents_download_acceptance(tmp_path):
    source,archive,marker,_=fixture(tmp_path)
    source.update(ssh='user@source.example',latest='/latest.json')
    changed=json.loads(marker.read_text());changed['completed_at']='2026-01-02T00:00:00Z'
    def transfer(args,stdout,check):stdout.write(archive.read_bytes())
    with patch.object(sync.subprocess,'check_output',side_effect=[marker.read_bytes(),marker.read_bytes(),json.dumps(changed).encode()]),patch.object(sync.subprocess,'run',transfer):
        with pytest.raises(ValueError,match='changed'):sync.fetch(source,tmp_path/'download')
    assert not (tmp_path/'download/manifest.json').exists()


def test_rollback_restores_both_previous_states_and_retains_new_state(tmp_path):
    source,bundle=prepared(tmp_path)
    root=tmp_path/'target';root.mkdir()
    dataset=root/'dataset';sync.shutil.copytree(bundle/'dataset',dataset)
    (dataset/'Data-0001/nodes.dat').write_bytes(b'old RDF')
    redis=root/'redis';redis.mkdir();(redis/'dump.rdb').write_text('old sessions')
    jar=root/'fuseki.jar';jar.write_bytes(b'fuseki')
    with patch.object(sync,'target_paths',return_value=(dataset,redis,jar)),patch.object(sync,'require_stopped'):
        result=sync.replace(bundle,'local',apply=True,confirm='local',quiesced=True)
        run=Path(result['rollback'])
        rolled=sync.rollback(run,'local','local',True)
    assert rolled['status']=='rolled-back-services-still-stopped'
    assert (dataset/'Data-0001/nodes.dat').read_bytes()==b'old RDF'
    assert (redis/'dump.rdb').read_text()=='old sessions'
    assert (run/'post-reset-dataset/Data-0001/nodes.dat').read_bytes()==b'RDF'


def test_mixed_source_releases_are_rejected_before_extraction(tmp_path):
    source, archive, marker, bundle = fixture(tmp_path, {
        'runtime/releases/older/build.json': json.dumps({'fuseki_sha256': '0' * 64}).encode(),
    })
    with pytest.raises(ValueError, match='incompatible Fuseki'):
        sync.prepare(source, 'fixture', archive, marker, bundle)
    assert not bundle.exists()


def test_local_plan_uses_configured_jar_and_rejects_launcher_outside_root(tmp_path, monkeypatch):
    _, bundle = prepared(tmp_path)
    monkeypatch.setattr(sync.sys, 'platform', 'darwin')
    monkeypatch.setattr(Path, 'home', lambda: tmp_path)
    root = tmp_path / 'Library/Application Support/OLDAP/local-jena'
    agent = tmp_path / 'Library/LaunchAgents/org.oldap.jena.plist'
    agent.parent.mkdir(parents=True)
    for directory in ('dataset', 'redis', 'service-console/lib', 'service-updates/new/jena/lib'):
        (root / directory).mkdir(parents=True)
    (root / 'service-console/lib/fuseki-server.jar').write_bytes(b'fuseki')
    launcher = root / 'service-updates/new/jena/start'
    launcher.touch()
    jar = launcher.parent / 'lib/fuseki-server.jar'
    jar.write_bytes(b'incompatible')
    settings = {'Label': 'org.oldap.jena', 'ProgramArguments': [str(launcher)]}
    agent.write_bytes(plistlib.dumps(settings))
    with pytest.raises(ValueError, match='Fuseki versions differ'):
        sync.replace(bundle, 'local')
    jar.write_bytes(b'fuseki')
    assert sync.replace(bundle, 'local')['target'] == 'local'
    outside = tmp_path / 'start'
    outside.touch()
    settings['ProgramArguments'] = [str(outside)]
    agent.write_bytes(plistlib.dumps(settings))
    with pytest.raises(ValueError, match='Unexpected local Jena launcher'):
        sync.target_paths('local')


@pytest.mark.parametrize('case', ['active', 'incompatible', 'ambiguous', 'bad_digest', 'missing'])
def test_snapshot_selects_only_verified_active_build(tmp_path, case):
    """An inactive build can neither block nor authorize a reset with a selected release."""
    compose = 'opt/oldap/compose/'
    name = 'service-release-' + 'a' * 64 + '.json'
    jar = b'wrong' if case == 'incompatible' else b'fuseki'
    build = json.dumps({'fuseki_sha256': sync.hashlib.sha256(jar).hexdigest()}).encode()
    directory = 'runtime/releases/service-' + sync.hashlib.sha256(build).hexdigest()
    mount = {'source': '/' + directory, 'target': '/opt/oldap-jena/release',
             'type': 'bind', 'read_only': True}
    override = {'services': {'oldap-jena': {'volumes': [mount]}}}
    selection = name + ':' + name if case == 'ambiguous' else name
    entries = {
        compose + '.env': f'COMPOSE_FILE=docker-compose.yml:{selection}\n'.encode(),
        compose + name: json.dumps(override).encode(),
        'runtime/release/build.json': b'{"fuseki_sha256":"obsolete"}',
    }
    if case != 'missing':
        entries[directory + '/build.json'] = build + (b' ' if case == 'bad_digest' else b'')
    source, archive, marker, bundle = fixture(tmp_path, entries)
    if case == 'active':
        sync.prepare(source, 'fixture', archive, marker, bundle)
        assert (bundle / 'dataset').is_dir()
    else:
        with pytest.raises(ValueError):
            sync.prepare(source, 'fixture', archive, marker, bundle)
        assert not bundle.exists()
