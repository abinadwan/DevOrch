#!/usr/bin/env python3
"""Build and inspect an unpublished candidate; no install, publish or network."""
import argparse
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import stat
import struct
import subprocess
import zipfile
import yaml

ROOT = Path(__file__).resolve().parents[1]
POLICY = json.loads((ROOT / "packaging/distribution-policy.json").read_text())
def require(ok, message):
    if not ok:
        raise ValueError(message)

def read_source(name):
    p = ROOT / name
    require(p.resolve().is_relative_to(ROOT), "source escapes repository: " + name)
    require(p.is_file() and not p.is_symlink(), "invalid source: " + name)
    return p.read_bytes()

def blob_hash(data):
    return hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()

def validate_third_party_notices(files):
    """Require both complete original MIT texts in the consolidated notice."""
    text = files["THIRD_PARTY_NOTICES.md"].decode("utf-8")
    blocks = re.findall(r"(?ms)^```text\n(MIT License\n.*?)^```[ \t]*$", text)
    expected = [
        "abf0390320aa14406af7a520b9b0739fdda9bf08",
        "f1dd2c09108dde1a5f56097cee8461b3ea834499",
    ]
    require(sorted(blob_hash(block.encode("utf-8")) for block in blocks) == sorted(expected),
            "upstream MIT license text mismatch")


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT)

def git_skill_entries(*args):
    entries = {}
    for record in git(*args, "-z", "--", "skills/").split(b"\0")[:-1]:
        metadata, name = record.decode("utf-8").split("\t", 1)
        require(name not in entries, "ambiguous Git entry: " + name)
        entries[name] = metadata.split()
    return entries

def safe_name(name):
    p = PurePosixPath(name)
    return bool(name and "\\" not in name and not p.is_absolute()
                and all(x not in ("", ".", "..") for x in name.split("/")))

def is_candidate_version(version):
    # DevOrch candidate naming policy: a restricted SemVer 2.0.0 profile.
    # Syntax eligibility is not publication or distribution authorization.
    return isinstance(version, str) and re.fullmatch(
        r"(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)"
        r"(?:-(?:alpha|beta|rc)\.[1-9][0-9]*)?", version
    ) is not None


def validate_skill_registry(names, data):
    registry = json.loads(data)
    require(registry["schemaVersion"] == 1, "skill registry version")
    approved = registry["skills"]
    require(isinstance(approved, list) and bool(approved)
            and all(isinstance(x, str) and re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", x)
                    for x in approved), "invalid skill registry")
    require(approved == sorted(set(approved)), "registry must be sorted and unique")
    require(len(names) == len(set(names)) and sorted(names) == approved,
            "approved skill registry mismatch")


def validate_manifest(files):
    m = json.loads(files["plugin.json"])
    require(m["$schema"] == "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json", "schema")
    require(m["name"] == "devorch" and is_candidate_version(m["version"]), "candidate identity")
    require(m["repository"] == "https://github.com/abinadwan/DevOrch", "repository identity")
    require(not ({"skills", "mcpServers", "apps", "interface"} & m.keys()), "nonportable root fields")
    it = m["extensions"]["com.openai"]["interface"]
    require(it["displayName"] == "DevOrch" and it["category"] == "Developer Tools", "listing identity")
    require(0 < len(it["shortDescription"]) <= 30, "subtitle length")
    require("apps" not in m["extensions"]["com.openai"] and "mcp.json" not in files, "unexpected connection")
    for key, path, size in PLUGIN_ICONS:
        require(it[key] == "./" + path, "invalid icon path: " + key)
        validate_png(files[path], (size, size), 5 * 1024 * 1024)
    validate_png(files["assets/banner.png"], (1600, 600), 5 * 1024 * 1024)
    names = []
    for name,data in files.items():
        if re.fullmatch(r"skills/[^/]+/SKILL\.md", name):
            require(len(data) <= 1024 * 1024, "skill too large")
            s = data.decode("utf-8")
            match = re.match(r"\A---\r?\n(.*?)\r?\n---(?:\r?\n|$)", s, flags=re.S)
            require(match is not None, "frontmatter: " + name)
            meta = yaml.safe_load(match[1])
            require(isinstance(meta, dict) and meta.get("name") == name.split("/")[1], "skill name: " + name)
            require(isinstance(meta.get("description"), str) and meta["description"].strip(), "skill description: " + name)
            skill_dir = PurePosixPath(name).parent
            agent = yaml.safe_load(files[str(skill_dir / "agents/openai.yaml")])
            interface = agent["interface"]
            for key, extension in (("icon_small", "svg"), ("icon_large", "png")):
                asset = "assets/icon." + extension
                require(interface[key] == "./" + asset, "invalid skill icon path: " + name)
                icon = files[str(skill_dir / asset)]
                if extension == "png":
                    validate_png(icon, (128, 128), 5 * 1024 * 1024)
            names.append(meta["name"])
    validate_skill_registry(names, files["packaging/skill-registry.json"])
    require("development-orchestration" in names and "superddeveloper" not in names, "coordinator identity")
    return m, sorted(names)


PLUGIN_ICONS = (
    ("logo", "assets/logo.png", 512),
    ("logoDark", "assets/logo-dark.png", 512),
    ("composerIcon", "assets/composer-icon.png", 128),
    ("composerIconDark", "assets/composer-icon-dark.png", 128),
)


def validate_png(data, dimensions, max_bytes):
    require(24 <= len(data) <= max_bytes and data[:8] == b"\x89PNG\r\n\x1a\n"
            and data[12:16] == b"IHDR", "invalid PNG")
    require(struct.unpack(">II", data[16:24]) == dimensions, "image dimensions")

def check_links(files):
    import posixpath
    from urllib.parse import unquote, urlsplit
    missing = []
    # Only Markdown link targets outside code examples, not arbitrary prose.
    for name,data in files.items():
        if not name.endswith(".md"):
            continue
        s = data.decode("utf-8")
        s = re.sub(r"(?ms)^[ \t]*(?:\x60{3,}|~{3,}).*?^[ \t]*(?:\x60{3,}|~{3,})[^\n]*", "", s)
        s = re.sub(r"\x60[^\x60\n]*\x60", "", s)
        for match in re.finditer(r"\]\(([^)\s]+)(?:\s+[^)]*)?\)", s):
            target = match[1].strip("<>")
            u = urlsplit(target)
            if u.scheme or target.startswith(("#", "//")) or not u.path:
                continue
            p = posixpath.normpath(posixpath.join(posixpath.dirname(name), unquote(u.path)))
            if p not in files and not any(x.startswith(p.rstrip("/") + "/") for x in files):
                missing.append((name,target))
    require(not missing, "unresolved Markdown links: " + repr(missing))

def collect(candidate):
    require(POLICY["schemaVersion"] == 1, "policy version")
    inventory = json.loads(read_source("packaging/p9-source-inventory.json"))
    require(inventory["schemaVersion"] == 1, "inventory version")
    entries = inventory["files"]
    names = [x["path"] for x in entries]
    require(len(names) == len(set(names)), "duplicate inventory path")
    actual = set()
    for p in (ROOT / "skills").rglob("*"):
        require(not p.is_symlink(), "symlink in skill tree")
        if p.is_file():
            actual.add(p.relative_to(ROOT).as_posix())
    require(actual == set(names), "source inventory path mismatch")
    if os.name == "nt":
        index = git_skill_entries("ls-files", "--stage")
        tree = git_skill_entries("ls-tree", "-r", candidate)
        require(set(index) == set(tree) == actual, "Git skill path mismatch")
    files = {}
    modes = {}
    for entry in entries:
        name = entry["path"]
        require(safe_name(name) and name.startswith("skills/"), "invalid inventory path")
        require(not any(name == x or (x.endswith("/") and name.startswith(x)) for x in POLICY["exclude"]), "excluded source")
        data = read_source(name)
        require(blob_hash(data) == entry["sha"], "candidate source mismatch: " + name)
        mode = entry["mode"]
        require(mode in ("100644", "100755"), "invalid inventory mode: " + name)
        if os.name == "nt":
            require(index[name] == [mode, entry["sha"], "0"], "candidate Git index mismatch: " + name)
            require(tree[name] == [mode, "blob", entry["sha"]], "candidate Git tree mismatch: " + name)
        else:
            executable = bool((ROOT / name).stat().st_mode & stat.S_IXUSR)
            require(mode == ("100755" if executable else "100644"), "candidate mode mismatch: " + name)
        files[name] = data
        modes[name] = int(mode, 8)
    for name in POLICY["requiredNotices"] + ["plugin.json", "assets/avatar.png", "assets/banner.png", "docs/P2_VERIFICATION.md", "docs/SKILL_SOURCE_SELECTION.md", "packaging/distribution-policy.json", "packaging/p9-source-inventory.json", "packaging/skill-registry.json", "templates/TASK.md", "templates/CHECKPOINT.md", "templates/CHECKPOINT.json"]:
        files[name] = read_source(name)
    for _, path, _ in PLUGIN_ICONS:
        files[path] = read_source(path)
    files["README.md"] = read_source("packaging/README.md")
    validate_third_party_notices(files)
    require(POLICY["replace"] == [], "unexpected replacement policy")
    for forbidden in POLICY["exclude"]:
        require(not any(n == forbidden or (forbidden.endswith("/") and n.startswith(forbidden)) for n in files), "excluded archive path")
    for name in files:
        require(safe_name(name) and not any(x.startswith(".") for x in name.split("/")), "unsafe path: " + name)
    check_links(files)
    m,names = validate_manifest(files)
    return files,m,names,modes

def inspect_archive(path, files, modes):
    with zipfile.ZipFile(path) as z:
        entries = z.infolist()
        require(len(entries) == len(files) == len({x.filename for x in entries}), "archive count/duplicates")
        require(z.testzip() is None, "archive CRC")
        for e in entries:
            require(safe_name(e.filename) and e.filename in files and not e.is_dir(), "unexpected archive entry")
            require(e.external_attr >> 16 == modes.get(e.filename, 0o100644), "archive mode mismatch: " + e.filename)
            require(z.read(e) == files[e.filename], "archive content mismatch")
        validate_manifest({e.filename:z.read(e) for e in entries})

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--output", type=Path, required=True)
    args = ap.parse_args()
    candidate = git("rev-parse", "HEAD").decode("ascii").strip()
    files,m,names,modes = collect(candidate)
    out = args.output.resolve()
    require(not out.is_relative_to(ROOT / "skills") and not out.is_relative_to(ROOT / "packaging"), "output inside source")
    out.mkdir(parents=True, exist_ok=True)
    archive = out / (m["name"] + "-" + m["version"] + ".zip")
    with zipfile.ZipFile(archive, "x", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for name,data in sorted(files.items()):
            entry = zipfile.ZipInfo(name, (1980,1,1,0,0,0))
            entry.create_system = 3
            entry.external_attr = modes.get(name, 0o100644) << 16
            entry.compress_type = zipfile.ZIP_DEFLATED
            z.writestr(entry,data,compress_type=zipfile.ZIP_DEFLATED,compresslevel=9)
    inspect_archive(archive, files, modes)
    evidence = {"candidate": candidate, "archive":archive.name,"sha256":hashlib.sha256(archive.read_bytes()).hexdigest(),"bytes":archive.stat().st_size,"files":len(files),"skills":names,"status":"archive-verified-only","runtimeVerified":False,"distributionAuthorized":False}
    with (out / "candidate-evidence.json").open("x") as stream:
        stream.write(json.dumps(evidence,indent=2)+"\n")
    print(json.dumps(evidence,indent=2))

if __name__ == "__main__":
    main()
