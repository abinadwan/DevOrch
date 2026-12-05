#!/usr/bin/env python3
"""Print a proposed inventory from an explicit Git commit; never update approval files."""
import argparse
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT)


def generate(commit, approved):
    if not re.fullmatch(r"[0-9a-f]{40}", commit):
        raise ValueError("full commit SHA required")
    if git("rev-parse", "--verify", commit + "^{commit}").decode().strip() != commit:
        raise ValueError("commit identity mismatch")
    entries = []
    for record in git("ls-tree", "-r", "-z", commit, "--", "skills/").split(b"\0"):
        if not record:
            continue
        metadata, path = record.decode("utf-8").split("\t", 1)
        mode, kind, sha = metadata.split()
        if kind != "blob" or mode not in ("100644", "100755"):
            raise ValueError("unsupported skill entry: " + path)
        entries.append({"path": path, "sha": sha, "mode": mode})
    entries.sort(key=lambda entry: entry["path"])
    names = sorted(m.group(1) for entry in entries
                   if (m := re.fullmatch(r"skills/([^/]+)/SKILL\.md", entry["path"])))
    if not approved or approved != sorted(set(approved)) or names != approved:
        raise ValueError("approved skill registry mismatch")
    return {"schemaVersion": 1, "scope": "Proposed skill inventory; integrity only, not approval.",
            "sourceCommit": commit, "files": entries}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--commit", required=True)
    args = parser.parse_args()
    if not re.fullmatch(r"[0-9a-f]{40}", args.commit):
        parser.error("full commit SHA required")
    registry = json.loads(git("show", args.commit + ":packaging/skill-registry.json"))
    if registry["schemaVersion"] != 1:
        raise ValueError("skill registry version")
    print(json.dumps(generate(args.commit, registry["skills"]), indent=2))


if __name__ == "__main__":
    main()
