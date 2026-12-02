#!/usr/bin/env bash
# Authorized isolated Node test fixture only; no automatic search or npm scripts.
set -euo pipefail
exec python3 - "$@" <<'PY'
import os
from pathlib import Path
import subprocess
import sys

def require(ok, text):
    if not ok:
        raise ValueError(text)

def within(root, value):
    p = Path(value)
    require(not p.is_absolute() and ".." not in p.parts and ".git" not in p.parts
            and bool(p.parts) and not value.startswith("-"), "unsafe relative path")
    result = root / p
    require(result.resolve() == result and result.is_relative_to(root), "unsafe path or link")
    return result

def exists(path):
    return path.exists() or path.is_symlink()

try:
    args = sys.argv[1:]
    require(len(args) >= 4 and args[0] == "--fixture", "usage: --fixture ROOT TARGET TEST [TEST...]")
    root = Path(args[1])
    require(root.is_absolute() and root.resolve(strict=True) == root and root.is_dir()
            and root != root.parent, "canonical fixture required")
    require(not any(exists(p / ".git") for p in (root, *root.parents)), "use an isolated non-repository fixture")
    require(within(root, "package.json").is_file(), "fixture package.json required")
    target = within(root, args[2])
    tests = [within(root, value) for value in args[3:]]
    require(all(p.is_file() and p.suffix in (".js", ".cjs", ".mjs") for p in tests)
            and len(set(tests)) == len(tests), "explicit unique Node JavaScript test files required")
    require(not exists(target), "target already exists; no deletion performed")
    env = os.environ.copy()
    # A nested Node test runner otherwise skips all supplied files with exit 0.
    env.pop("NODE_TEST_CONTEXT", None)
    for index, test in enumerate(tests, 1):
        require(within(root, str(test.relative_to(root))).is_file(), "test path changed")
        require(not exists(within(root, args[2])), "target changed before test")
        # This executes fixture code, not a sandbox. Caller verifies isolation and authorization.
        rc = subprocess.run(["node", "--test", "--", str(test)], cwd=root, env=env,
                            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                            timeout=120).returncode
        if rc:
            print("Test failed; result inconclusive:", index, "exit", rc,
                  "target observed:", exists(target))
            sys.exit(2)
        if exists(target):
            print("Target appeared after test", index, "exit", rc)
            sys.exit(1)
    print("Target not created in", len(tests), "successful scoped tests")
except (ValueError, OSError, subprocess.SubprocessError) as exc:
    print("Pollution check refused or incomplete:", type(exc).__name__, file=sys.stderr)
    sys.exit(2)
PY
