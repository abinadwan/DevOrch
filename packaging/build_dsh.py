#!/usr/bin/env python3
"""Build an unpublished DSH development TGZ; no install or network."""
import argparse
import gzip
import hashlib
import io
import json
from pathlib import Path
import platform
import re
import subprocess
import tarfile
import zlib

from build_candidate import check_links, validate_third_party_notices

ROOT = Path(__file__).resolve().parents[1]
LOCAL = {"cordis.patch.yml", "dsh/adapter.mjs"}
GENERATED = {"package.json", "dsh/skills-integrity.json"}


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def json_bytes(value):
    return (json.dumps(value, sort_keys=True, indent=2) + "\n").encode()


def local(path):
    p = ROOT / path
    require(p.resolve() == p and p.is_file(), f"invalid local file {path}")
    return p.read_bytes()


def safe(path):
    return all(re.fullmatch(r"[A-Za-z0-9_][A-Za-z0-9_.-]*", x) and not x.endswith('.') for x in path.split('/'))


def manifest(data, expected_version, paths):
    icon = './assets/composer-icon.png'
    require(set(data) == {"name", "version", "private", "type", "description", "license", "engines", "dsh", "icon", "exports", "files"}, 'unexpected manifest fields')
    require(data['name'] == 'devorch' and data['version'] == expected_version and data['private'] is True and data['type'] == 'module', 'bundle identity/version')
    require(data['engines'] == {'dsh': '0.2.2-rc.5'} and data['dsh'] == {'bundle': {'patch': './cordis.patch.yml'}}, 'host/patch contract')
    require(data['icon'] == icon and data['exports'] == {'./icon': icon} and icon[2:] in paths, 'icon/export contract')
    expanded = []
    for item in data['files']:
        require(safe(item.rstrip('/')), 'unsafe allowlist path')
        matches = [p for p in paths if p.startswith(item)] if item.endswith('/') else [item]
        require(matches and all(x in paths for x in matches), 'allowlist mismatch')
        expanded.extend(matches)
    require(len(expanded) == len(set(expanded)) and set(expanded) == paths, 'allowlist incomplete or duplicate')
    return dict(data, files=sorted(paths))


def collect(source):
    require(re.fullmatch('[0-9a-f]{40}', source) and git('rev-parse', source + '^{commit}').decode().strip() == source, 'full source SHA required')
    inventory = json.loads(local('packaging/p9-source-inventory.json'))
    require(inventory['sourceCommit'] == source and inventory['schemaVersion'] == 1, 'source not approved by inventory')
    approved = {}
    for e in inventory['files']:
        path = e['path']
        require(path.startswith('skills/') and safe(path) and path not in approved and e['mode'] in ('100644', '100755'), 'invalid skill entry')
        approved[path] = (e['mode'], 'blob', e['sha'])
    tree = {}
    for item in git('ls-tree', '-r', '-z', source).decode().split('\0')[:-1]:
        meta, path = item.split('\t', 1)
        tree[path] = tuple(meta.split())
    require({p: m for p, m in tree.items() if p.startswith('skills/')} == approved and len(approved) == 164, 'canonical skill inventory mismatch')
    version = json.loads(git('show', f'{source}:plugin.json'))['version']
    from build_candidate import is_candidate_version, validate_skill_registry
    require(is_candidate_version(version), 'invalid canonical version')
    config = json.loads(local('package.json'))
    support = {"assets/composer-icon.png", "assets/avatar.png", "LICENSE", "THIRD_PARTY_NOTICES.md", "docs/APPROVED_SKILLS_INVENTORY.json", "docs/SUPERPOWERS_INVENTORY.json", "packaging/distribution-policy.json"}
    paths = set(approved) | support | LOCAL | (GENERATED - {'package.json'})
    files, modes = {}, {}
    for p in sorted(set(approved) | support):
        mode, kind, sha = tree[p]
        require(kind == 'blob' and mode in ('100644', '100755'), 'non-regular source: ' + p)
        files[p] = git('cat-file', 'blob', sha)
        modes[p] = int(mode[-3:], 8)
    for p in LOCAL:
        files[p] = local(p)
    ids = [p.split('/')[1] for p in approved if re.fullmatch(r'skills/[^/]+/SKILL\.md', p)]
    require(len(ids) == 26, 'skill count')
    validate_skill_registry(ids, git('show', f'{source}:packaging/skill-registry.json'))
    validate_third_party_notices(files)
    check_links(files)
    files['dsh/skills-integrity.json'] = json_bytes({p[7:]: digest(files[p]) for p in approved})
    files['package.json'] = json_bytes(manifest(config, version, paths))
    require(set(files) == paths | {'package.json'}, 'archive scope')
    return files, modes, version


def build(source, output):
    files, modes, version = collect(source)
    output = output.resolve()
    require(not output.is_relative_to(ROOT), 'output must be outside checkout')
    output.mkdir(parents=True, exist_ok=False)
    name = f'devorch-{version}-dsh-development-{source[:12]}.tgz'
    archive = output / name
    with archive.open('xb') as raw, gzip.GzipFile(filename='', fileobj=raw, mode='wb', mtime=0, compresslevel=9) as gz:
        with tarfile.open(fileobj=gz, mode='w|', format=tarfile.USTAR_FORMAT) as tar:
            for p in sorted(files):
                info = tarfile.TarInfo('package/' + p)
                info.size, info.mode = len(files[p]), modes.get(p, 0o644)
                tar.addfile(info, io.BytesIO(files[p]))
    record = {'sourceCommit': source, 'packageName': 'devorch', 'version': version,
              'qualification': 'development-only; not stable release, not installed or publication-authorized',
              'archive': name, 'archiveSha256': digest(archive.read_bytes()), 'archiveSize': archive.stat().st_size,
              'toolchain': {'python': platform.python_version(), 'zlib': zlib.ZLIB_RUNTIME_VERSION, 'platform': platform.system(), 'git': git('--version').decode().strip(), 'builderSha256': digest(local('packaging/build_dsh.py'))},
              'runtimeDependency': {'name': '@deepseek-ai/dsh-skill-filesystem', 'export': '.', 'version': '0.2.2-rc.5', 'source': '9c2670d3bce5275e0d1610272958121af87787bb', 'owner': 'DSH host', 'license': 'MIT'},
              'provenance': ['LICENSE', 'THIRD_PARTY_NOTICES.md', 'docs/APPROVED_SKILLS_INVENTORY.json', 'docs/SUPERPOWERS_INVENTORY.json', 'docs/DEVORCH_BRANDING.md (source record)'],
              'entries': [{'path': p, 'size': len(files[p]), 'mode': modes.get(p, 0o644), 'sha256': digest(files[p])} for p in sorted(files)]}
    (output / 'inventory.json').write_bytes(json_bytes(record))
    print(name, record['archiveSize'], record['archiveSha256'], len(files))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source', required=True)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    build(args.source, args.output)
