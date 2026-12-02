#!/usr/bin/env python3
"""Read-only version and candidate consistency checks; no release authorization."""
import argparse
import hashlib
import json
from pathlib import Path
import re

import build_candidate as builder

ROOT = Path(__file__).resolve().parents[1]

# Designated current-version fields, not historical versions or examples.
FIELDS = (
    ("README.md", r'^\*\*Current source:\*\* \x60([^\x60]+)\x60'),
    ("README.md", r'img\.shields\.io/badge/Target%20version-v([^?"]+)-[0-9A-Fa-f]{6}\?style=flat-square'),
    ("README.md", r'alt="Target version v([^"]+)"'),
    ("docs/ARCHITECTURE.md", r"^Current source: (\S+)\s"),
    ("docs/DEVELOPMENT.md", r"^Current source: (\S+)\s"),
    ("docs/PROJECT_STATE.md", r"^Current source version: DevOrch (\S+)\s"),
    ("ROADMAP.md", r"^Current source: (\S+)\s"),
    ("SECURITY.md", r"^Current development version (\S+)\s"),
    ("llms.txt", r"Current source (\S+)\s"),
)


def check_documents(root, manifest):
    version = manifest.get("version")
    builder.require(manifest.get("name") == "devorch" and builder.is_candidate_version(version),
                    "invalid canonical manifest version")
    for path, pattern in FIELDS:
        text = (root / path).read_text(encoding="utf-8")
        expected = version.replace("-", "--") if "shields" in pattern else version
        builder.require(re.findall(pattern, text, re.M) == [expected],
                        "version mismatch or missing/duplicate field: " + path + " (" + pattern + ")")
    changelog = (root / "CHANGELOG.md").read_text(encoding="utf-8")
    builder.require(len(re.findall(r"^## Unreleased[ \t]*$", changelog, re.M)) == 1,
                    "expected one Unreleased changelog heading")
    return version


def check_evidence(manifest, candidate, tag, archive, evidence, skill_names, file_count):
    version = manifest.get("version")
    builder.require(manifest.get("name") == "devorch" and builder.is_candidate_version(version),
                    "invalid canonical manifest version")
    builder.require(isinstance(candidate, str) and re.fullmatch(r"[0-9a-f]{40}", candidate),
                    "invalid candidate SHA")
    builder.require(tag == "v" + version, "proposed tag mismatch")
    expected_name = manifest["name"] + "-" + version + ".zip"
    builder.require(archive.is_file() and archive.name == expected_name, "archive filename mismatch")
    data = archive.read_bytes()
    builder.require(evidence.get("candidate") == candidate and evidence.get("archive") == expected_name,
                    "candidate evidence identity mismatch")
    builder.require(evidence.get("sha256") == hashlib.sha256(data).hexdigest()
                    and type(evidence.get("bytes")) is int and evidence["bytes"] == len(data),
                    "archive digest or size mismatch")
    builder.require(evidence.get("skills") == skill_names and type(evidence.get("files")) is int
                    and evidence["files"] == file_count, "archive inventory evidence mismatch")
    builder.require(evidence.get("status") == "archive-verified-only"
                    and evidence.get("runtimeVerified") is False
                    and evidence.get("distributionAuthorized") is False, "unexpected evidence scope")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--candidate")
    parser.add_argument("--tag")
    parser.add_argument("--archive", type=Path)
    parser.add_argument("--evidence", type=Path)
    args = parser.parse_args()
    manifest = json.loads((ROOT / "plugin.json").read_bytes())
    version = check_documents(ROOT, manifest)
    provided = (args.candidate, args.tag, args.archive, args.evidence)
    if any(x is not None for x in provided):
        builder.require(all(x is not None for x in provided), "provide all four candidate arguments")
        head = builder.git("rev-parse", "HEAD").decode("ascii").strip()
        builder.require(head == args.candidate, "candidate does not match HEAD")
        builder.require(not builder.git("status", "--porcelain", "--untracked-files=all"),
                        "candidate checkout is not clean")
        files, collected_manifest, names, modes = builder.collect(head)
        builder.require(manifest == collected_manifest, "manifest changed during collection")
        evidence = json.loads(args.evidence.read_bytes())
        check_evidence(manifest, head, args.tag, args.archive, evidence, names, len(files))
        builder.inspect_archive(args.archive, files, modes)
        print("Candidate archive and proposed tag consistency: PASS (archive only)")
    print("Canonical version synchronization: PASS (" + version + ")")
    print("No release authorization; remote tag availability and operational gates not checked.")


if __name__ == "__main__":
    main()
