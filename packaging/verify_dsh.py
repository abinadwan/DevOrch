#!/usr/bin/env python3
"""Verify the DSH distribution against its inventory without extracting it."""

import argparse
import hashlib
import json
from pathlib import Path
import re
import struct
from subprocess import CalledProcessError
import tarfile
import unicodedata
import zlib

import yaml

from build_candidate import git, is_candidate_version


ICON = "assets/composer-icon.png"
PATCH = "cordis.patch.yml"
ADAPTER = "dsh/adapter.mjs"
INTEGRITY = "dsh/skills-integrity.json"
MANIFEST = "package.json"
TRIAGE = "skills/triage/SKILL.md"
HEX_DIGEST = re.compile(r"[0-9a-f]{64}")
DEVICE = re.compile(r"con|prn|aux|nul|conin\$|conout\$|(?:com|lpt)[1-9¹²³]")


def require(ok, message):
    if not ok:
        raise ValueError(message)


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def digest(value):
    return isinstance(value, str) and HEX_DIGEST.fullmatch(value) is not None


def unique_object(pairs):
    obj = {}
    for key, value in pairs:
        require(key not in obj, f"duplicate JSON key: {key!r}")
        obj[key] = value
    return obj


def invalid_constant(value):
    raise ValueError(f"invalid JSON constant: {value}")


def load_object(data, label):
    obj = json.loads(data.decode("utf-8"), object_pairs_hook=unique_object,
                     parse_constant=invalid_constant)
    require(isinstance(obj, dict), f"{label} must be a JSON object")
    return obj


def path_parts(path):
    require(isinstance(path, str) and not path.startswith("package/"),
            f"inventory path must be relative to package/: {path!r}")
    parts = path.split("/")
    for part in parts:
        require(part and part not in (".", "..") and not part.endswith((" ", "."))
                and not any(c in '\\<>:"|?*' or unicodedata.category(c) in ("Cc", "Cs")
                            for c in part)
                and DEVICE.fullmatch(part.split(".", 1)[0].rstrip().casefold()) is None,
                f"unsafe inventory path: {path!r}")
    return parts


def validate_inventory(data):
    obj = load_object(data, "inventory")
    entries = obj.get("entries")
    require(isinstance(entries, list) and entries, "inventory entries must be a nonempty list")
    require(digest(obj.get("archiveSha256")), "invalid inventory archiveSha256")
    require(type(obj.get("archiveSize")) is int and obj["archiveSize"] >= 18,
            "invalid inventory archiveSize")
    seen = {}
    for entry in entries:
        require(isinstance(entry, dict), "invalid inventory entry")
        path = entry.get("path")
        parts = path_parts(path)
        require(type(entry.get("mode")) is int and 0 <= entry["mode"] <= 0o777,
                f"invalid inventory mode: {path}")
        require(type(entry.get("size")) is int and entry["size"] >= 0,
                f"invalid inventory size: {path}")
        require(digest(entry.get("sha256")), f"invalid inventory sha256: {path}")
        for i in range(1, len(parts) + 1):
            spelling = "/".join(parts[:i])
            key = unicodedata.normalize("NFC", spelling.casefold())
            is_file = i == len(parts)
            if key in seen:
                require(not is_file and seen[key] == (spelling, False),
                        f"duplicate or colliding inventory path: {path}")
            else:
                seen[key] = spelling, is_file
    names = [entry["path"] for entry in entries]
    require(names == sorted(names), "inventory entries must be sorted by path")
    return obj


def gunzip(data, limit):
    require(data[:3] == b"\x1f\x8b\x08", "invalid gzip header")
    require(not (data[3] & 0x08), "gzip header must not contain a filename")
    require(data[4:8] == b"\x00" * 4, "gzip mtime must be zero")
    decoder = zlib.decompressobj(zlib.MAX_WBITS | 16)
    tar = decoder.decompress(data, limit + 1)
    require(len(tar) <= limit, "gzip expands beyond expected tar size")
    require(decoder.eof and not decoder.unused_data and not decoder.unconsumed_tail,
            "gzip must contain exactly one complete member without trailing data")
    return tar


def inspect_tar(tar, entries):
    # Check physical headers so that extensions, sparse records, or concatenated
    # tar streams cannot be hidden by the higher-level tarfile iterator.
    block = tarfile.BLOCKSIZE
    offset = 0
    files = {}
    for entry in entries:
        path = entry["path"]
        header = tar[offset:offset + block]
        require(len(header) == block and header[156:157] in (tarfile.REGTYPE, tarfile.AREGTYPE),
                f"expected a regular tar header: {path}")
        member = tarfile.TarInfo.frombuf(header, "utf-8", "strict")
        require(member.name == "package/" + path, f"tar member order/name mismatch: {path}")
        require(not member.linkname and member.mtime == member.uid == member.gid == 0,
                f"noncanonical tar metadata: {path}")
        require(member.mode == entry["mode"], f"tar mode mismatch: {path}")
        require(member.size == entry["size"], f"tar size mismatch: {path}")
        start = offset + block
        end = start + member.size
        offset = end + (-member.size % block)
        content = tar[start:end]
        require(len(content) == member.size and sha256(content) == entry["sha256"],
                f"tar content mismatch: {path}")
        require(offset <= len(tar) and not any(tar[end:offset]), f"invalid tar padding: {path}")
        files[path] = content
    tail = tar[offset:]
    require(len(tail) >= 2 * block and len(tail) % block == 0 and not any(tail),
            "invalid tar end markers or unexpected extra members")
    return files


def validate_manifest(files, expected_version):
    for path in (MANIFEST, PATCH, ICON, TRIAGE, ADAPTER, INTEGRITY):
        require(path in files, f"missing required archive member: {path}")
    manifest = load_object(files[MANIFEST], MANIFEST)
    require(manifest.get("name") == "devorch" and manifest.get("private") is True,
            "invalid DSH package identity")
    require(manifest.get("version") == expected_version,
            f"archive version does not match the approved source version {expected_version}")
    engines = manifest.get("engines")
    require(isinstance(engines, dict) and engines.get("dsh") == "0.2.2-rc.5",
            "engines.dsh must be exactly 0.2.2-rc.5")
    dsh = manifest.get("dsh")
    bundle = dsh.get("bundle") if isinstance(dsh, dict) else None
    require(isinstance(bundle, dict) and bundle.get("patch") == "./" + PATCH,
            "invalid DSH bundle patch path")
    require(manifest.get("icon") == "./" + ICON, "invalid manifest icon path")
    exports = manifest.get("exports")
    expected_exports = {"./icon": "./" + ICON}
    require(exports == expected_exports or
            exports == {**expected_exports, "./locale/*.json": "./locale/*.json"},
            "unexpected package exports")
    require(not ({"dependencies", "devDependencies", "optionalDependencies", "peerDependencies",
                  "bundleDependencies", "bundledDependencies", "scripts"} & manifest.keys()),
            "dependencies and scripts must be absent")
    listed = manifest.get("files")
    expected_files = files.keys() - {MANIFEST}
    require(listed == sorted(expected_files),
            "manifest files must exactly list all archive members except package.json in path order")
    require(files[PATCH] == b"- insert:\n    - id: devorch-skill-filesystem\n"
                            b"      name: ./dsh/adapter.mjs\n      config: {}\n",
            "unexpected DSH patch content")
    skills = {match[1] for path in files
              if (match := re.fullmatch(r"skills/([a-z0-9]+(?:-[a-z0-9]+)*)/SKILL\.md", path))}
    require(len(skills) == 26, "expected exactly 26 skill entrypoints")
    skill_files = {path.removeprefix("skills/"): sha256(data)
                   for path, data in files.items() if path.startswith("skills/")}
    require(all("/" in path and path.split("/", 1)[0] in skills for path in skill_files),
            "unexpected file outside the 26 skill directories")
    require(load_object(files[INTEGRITY], INTEGRITY) == skill_files,
            "adapter skill integrity map does not match the archive")
    validate_triage(files[TRIAGE])
    validate_icon(files[ICON])


def validate_triage(data):
    match = re.match(r"\A---\r?\n(.*?)\r?\n---(?:\r?\n|$)", data.decode("utf-8"), re.S)
    require(match is not None, "missing triage frontmatter")
    node = yaml.compose(match[1], Loader=yaml.SafeLoader)
    require(isinstance(node, yaml.MappingNode), "triage frontmatter must be a mapping")
    keys = {}
    for key, value in node.value:
        require(isinstance(key, yaml.ScalarNode) and key.tag == "tag:yaml.org,2002:str"
                and key.value not in keys, "invalid or duplicate triage frontmatter key")
        keys[key.value] = value
    for field, tag, expected in (("name", "str", "triage"),
                                 ("disable-model-invocation", "bool", "true")):
        value = keys.get(field)
        require(isinstance(value, yaml.ScalarNode) and value.tag == "tag:yaml.org,2002:" + tag
                and value.value == expected, f"invalid triage frontmatter: expected {field}: {expected}")


def paeth(left, above, corner):
    target = left + above - corner
    return min((left, above, corner), key=lambda value: abs(target - value))


def validate_icon(data):
    # Decode the approved icon profile using the standard library, including
    # integrity of chunks/zlib and unfiltering the rows to check decoded alpha.
    require(len(data) == 10085, "unexpected PNG icon size")
    require(data.startswith(b"\x89PNG\r\n\x1a\n"), "invalid PNG icon")
    offset = 8
    pixels = bytearray()
    saw_header = saw_data = closed_data = saw_end = False
    while offset < len(data):
        require(offset + 12 <= len(data), "truncated PNG chunk")
        length, kind = struct.unpack_from(">I4s", data, offset)
        start = offset + 8
        end = start + length
        require(end + 4 <= len(data), "truncated PNG chunk data")
        chunk = data[start:end]
        crc = struct.unpack_from(">I", data, end)[0]
        require(zlib.crc32(kind + chunk) == crc, "bad PNG chunk CRC")
        offset = end + 4
        if kind == b"IHDR":
            require(not saw_header and start == 16 and length == 13
                    and struct.unpack(">IIBBBBB", chunk) == (128, 128, 8, 6, 0, 0, 0),
                    "PNG icon must be noninterlaced 128x128 8-bit RGBA")
            saw_header = True
        else:
            require(saw_header, "PNG must start with IHDR")
            if kind == b"IDAT":
                require(not closed_data, "nonconsecutive PNG IDAT chunks")
                pixels.extend(chunk)
                saw_data = True
            elif kind == b"IEND":
                require(saw_data and not length and offset == len(data), "invalid PNG IEND")
                saw_end = True
                break
            else:
                require(re.fullmatch(rb"[a-zA-Z]{2}[A-Z][a-zA-Z]", kind) and kind[:1].islower(),
                        "unexpected critical or invalid PNG chunk")
                closed_data = saw_data
    require(saw_end, "missing PNG IEND")
    stride = 128 * 4
    expected = 128 * (stride + 1)
    decoder = zlib.decompressobj()
    rows = decoder.decompress(pixels, expected + 1)
    require(len(rows) == expected and decoder.eof and not decoder.unused_data,
            "invalid PNG image data")
    above = bytes(stride)
    min_alpha, max_alpha = 255, 0
    for offset in range(0, expected, stride + 1):
        filter_type = rows[offset]
        require(filter_type <= 4, "invalid PNG scanline filter")
        row = bytearray(rows[offset + 1:offset + 1 + stride])
        for i in range(stride):
            left = row[i - 4] if i >= 4 else 0
            corner = above[i - 4] if i >= 4 else 0
            predictor = (0, left, above[i], (left + above[i]) // 2)
            row[i] = (row[i] + (predictor[filter_type] if filter_type < 4
                                else paeth(left, above[i], corner))) & 255
        above = row
        min_alpha = min(min_alpha, min(row[3::4]))
        max_alpha = max(max_alpha, max(row[3::4]))
    require(min_alpha < 255 and max_alpha > 0, "PNG icon lacks transparency or visible pixels")


def approved_source_version(requested_source):
    pin = load_object(git("--no-replace-objects", "show", "HEAD:packaging/p9-source-inventory.json"),
                      "approved source inventory")
    source = pin.get("sourceCommit")
    schema = pin.get("schemaVersion")
    require(type(schema) is int and schema == 1, "invalid approved source inventory schema")
    require(isinstance(source, str) and re.fullmatch(r"[0-9a-f]{40}", source), "invalid approved source SHA")
    require(requested_source is None or requested_source == source,
            "explicit source does not match the approved source pinned in HEAD")
    resolved = git("--no-replace-objects", "rev-parse", "--verify", source + "^{commit}").decode("ascii").strip()
    require(resolved == source, "source SHA must identify a commit directly")
    manifest = load_object(git("--no-replace-objects", "show", f"{source}:plugin.json"), "canonical plugin.json")
    version = manifest.get("version")
    require(is_candidate_version(version), "invalid canonical version")
    return source, version


def verify(archive, inventory, source=None):
    source, expected_version = approved_source_version(source)
    obj = validate_inventory(inventory.read_bytes())
    require(obj.get("sourceCommit") == source, "inventory source does not match the approved source")
    require(obj.get("version") == expected_version,
            f"inventory version does not match the approved source version {expected_version}")
    data = archive.read_bytes()
    require(len(data) == obj["archiveSize"], "archive size mismatch")
    require(sha256(data) == obj["archiveSha256"], "archive sha256 mismatch")
    entries = obj["entries"]
    block = tarfile.BLOCKSIZE
    payload = sum(block + entry["size"] + (-entry["size"] % block) for entry in entries)
    # Allow conventional record padding after the two required zero blocks.
    tar = gunzip(data, payload + 2 * block + tarfile.RECORDSIZE - block)
    files = inspect_tar(tar, entries)
    validate_manifest(files, expected_version)
    return len(files)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("inventory", type=Path)
    parser.add_argument("--source", help="full Git commit SHA that must match the approved source pinned in HEAD")
    args = parser.parse_args()
    try:
        count = verify(args.archive, args.inventory, args.source)
    except (OSError, ValueError, OverflowError, CalledProcessError, tarfile.TarError, yaml.YAMLError, zlib.error) as exc:
        parser.exit(1, f"DSH archive verification failed: {exc}\n")
    print(f"DSH archive verified: {count} files, 26 skills")


if __name__ == "__main__":
    main()
