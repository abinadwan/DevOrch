#!/usr/bin/env python3
"""Private, bounded task artifacts; host authorization/isolation remain mandatory."""
import hashlib
import json
import os
from pathlib import Path
import re
import selectors
import shutil
import signal
import stat
import subprocess
import sys
import time
try:
    import fcntl
except ImportError:
    fcntl = None

MAX_ARTIFACT = 8_000_000
MAX_PLAN = 2_000_000
MAX_FILES = 20_000
MAX_WORKTREE = 128_000_000
ID = r"[A-Za-z0-9]+(?:[.-][A-Za-z0-9]+)*"
SHA = r"[0-9a-f]{40}|[0-9a-f]{64}"
ENV = {"PATH": os.defpath, "HOME": "/nonexistent", "LANG": "C", "LC_ALL": "C",
       "GIT_CONFIG_NOSYSTEM": "1", "GIT_CONFIG_GLOBAL": os.devnull,
       "GIT_TERMINAL_PROMPT": "0", "GIT_OPTIONAL_LOCKS": "0", "GIT_NO_LAZY_FETCH": "1"}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def limit(name, default, maximum):
    value = os.environ.get(name, str(default))
    require(re.fullmatch(r"[0-9]{1,3}", value) and 1 <= int(value) <= maximum,
            "invalid timeout")
    return int(value)


class ExecutionError(RuntimeError):
    pass


def terminate(proc):
    # A process that leaves this group is the host's responsibility.
    try:
        os.killpg(proc.pid, signal.SIGKILL)
    except ProcessLookupError:
        pass
    proc.wait(timeout=5)


def run(argv, timeout, capture=False, workspace=None):
    env = dict(ENV)
    if workspace is not None:
        env["TASK_WORKSPACE"] = str(workspace)
    deadline = time.monotonic() + timeout
    with subprocess.Popen(argv, stdin=subprocess.DEVNULL,
                          stdout=subprocess.PIPE if capture else subprocess.DEVNULL,
                          stderr=subprocess.DEVNULL, env=env, start_new_session=True) as proc:
        try:
            data = bytearray()
            if capture:
                with selectors.DefaultSelector() as sel:
                    sel.register(proc.stdout, selectors.EVENT_READ)
                    while True:
                        remaining = deadline - time.monotonic()
                        if remaining <= 0 or not sel.select(remaining):
                            raise subprocess.TimeoutExpired(argv[:1], timeout)
                        chunk = os.read(proc.stdout.fileno(), 65536)
                        if not chunk:
                            break
                        require(len(data) + len(chunk) <= MAX_ARTIFACT, "output limit")
                        data.extend(chunk)
            remaining = deadline - time.monotonic()
            if remaining <= 0:
                raise subprocess.TimeoutExpired(argv[:1], timeout)
            code = proc.wait(timeout=remaining)
            try:
                os.killpg(proc.pid, 0)
            except ProcessLookupError:
                pass
            else:
                raise ExecutionError("command left a live process group")
            return code, bytes(data)
        except BaseException:
            terminate(proc)
            raise


def executable(value):
    require(value and "\0" not in value, "invalid executable")
    if os.path.isabs(value):
        return value  # Explicit absolute executable must be verified by the host.
    require("/" not in value and "\\" not in value, "absolute executable required for paths")
    path = shutil.which(value, path=os.defpath)
    require(path is not None, "executable unavailable in trusted system path")
    return path


def git(*args, ok=(0,)):
    # Validate environment before any Git invocation, including repo discovery.
    require(not any(k.startswith("GIT_") for k in os.environ), "ambiguous Git environment")
    argv = [executable("git"), "--no-pager", "--literal-pathspecs", "-c", "core.fsmonitor=false",
            "-c", "core.untrackedCache=false", "-c", "core.hooksPath=/dev/null",
            "-c", "protocol.allow=never", *args]
    code, data = run(argv, limit("TASK_GIT_TIMEOUT_SECONDS", 15, 60), capture=True)
    require(code in ok, "Git operation failed")
    return data


def commit(value):
    require(isinstance(value, str) and re.fullmatch(SHA, value), "full commit hash required")
    require(git("cat-file", "-t", value).strip() == b"commit", "not a commit")
    return value


def head():
    return commit(git("rev-parse", "HEAD").decode().strip())


def branch_identity():
    return git("symbolic-ref", "-q", "HEAD", ok=(0, 1)).decode().strip() or "DETACHED"


def ancestor(base, candidate):
    git("merge-base", "--is-ancestor", base, candidate)


def task_id(value):
    require(re.fullmatch(ID, value) and re.search(r"[0-9]", value) and len(value) <= 64,
            "invalid task ID")
    return value


def canonical(path):
    path = Path(path)
    if not path.is_absolute():
        path = Path.cwd() / path
    require(".." not in path.parts and path == path.resolve(strict=True), "canonical path required")
    return path


def open_dir(path):
    fd = os.open("/", os.O_RDONLY | os.O_DIRECTORY)
    try:
        for part in path.parts[1:]:
            child = os.open(part, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW, dir_fd=fd)
            os.close(fd)
            fd = child
        return fd
    except BaseException:
        os.close(fd)
        raise


def identity(st):
    return (st.st_dev, st.st_ino, st.st_mode, st.st_size, st.st_mtime_ns, st.st_ctime_ns)


def bounded_read(fd, name, maximum, private=False):
    f = os.open(name, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK, dir_fd=fd)
    with os.fdopen(f, "rb") as stream:
        st = os.fstat(stream.fileno())
        require(stat.S_ISREG(st.st_mode) and st.st_nlink == 1 and st.st_size <= maximum,
                "unsafe or oversized input")
        if private:
            require(st.st_uid == os.getuid() and not st.st_mode & 0o077, "unsafe private artifact")
        data = stream.read(maximum + 1)
        require(len(data) <= maximum and identity(st) == identity(os.fstat(stream.fileno())),
                "input changed or exceeded limit")
        return data


def plan_bytes(path):
    fd = open_dir(path.parent)
    try:
        return bounded_read(fd, path.name, MAX_PLAN)
    finally:
        os.close(fd)


def brief(data, ident):
    lines = data.decode("utf-8").splitlines(keepends=True)
    fence = None
    comment = False
    sections = []
    seen = set()
    for i, line in enumerate(lines):
        if comment:
            require(not re.match(r"^ {0,3}#{1,6}[ \t]+", line), "ambiguous heading in HTML comment")
            if "-->" in line:
                comment = False
            continue
        if fence is None and "<!--" in line:
            line, suffix = line.split("<!--", 1)
            comment = "-->" not in suffix
            require(not re.search(r"(?:<pre|<script|<style|<textarea)\b", line, re.I), "unsupported HTML layout")
            if not line.strip():
                continue
        if fence is None:
            require(not re.match(r"^ {0,3}<(?:pre|script|style|textarea|div|details|table|section)\b", line, re.I), "unsupported HTML layout")
        f = re.match(r"^ {0,3}(\x60{3,}|~{3,})(.*)$", line)
        if f:
            marker, suffix = f.groups()
            if fence is None and (marker[0] != "`" or "`" not in suffix):
                fence = marker
            elif fence is not None and marker[0] == fence[0] and len(marker) >= len(fence) and not suffix.strip():
                fence = None
            continue
        if fence is not None:
            continue
        h = re.match(r"^ {0,3}(#{1,6})[ \t]+(.+)$", line)
        if h:
            title = h[2].strip()
            m = re.match(r"^Task[ \t]+([^:\s]+)(?=[:\s]|$)", title)
            task = task_id(m[1]) if m else None
            if task:
                require(task.casefold() not in seen, "duplicate or case-colliding task ID")
                seen.add(task.casefold())
            sections.append((i, len(h[1]), task))
        elif i and re.match(r"^ {0,3}(?:=+|-+)[ \t]*$", line.strip("\n\r")):
            # Setext sections are outside the supported task grammar. Refuse
            # ambiguous nonblank preceding text rather than include private sections.
            require(not lines[i-1].strip(), "ambiguous Setext heading")
    require(fence is None and not comment, "unclosed code fence or comment")
    matches = [(i, level) for i, level, task in sections if task == ident]
    require(len(matches) == 1, "task missing or ambiguous")
    start, level = matches[0]
    end = len(lines)
    for i, depth, task in sections:
        if i <= start:
            continue
        child = task and task.startswith(ident) and re.fullmatch(r"(?:[.-].+|[A-Za-z][A-Za-z0-9]*)", task[len(ident):])
        if depth <= level or (task and not child):
            end = i
            break
    return "".join(lines[start:end]).encode()


def read_at(fd, name, maximum=MAX_ARTIFACT):
    return bounded_read(fd, name, maximum, private=True)


def json_bytes(value):
    return json.dumps(value, sort_keys=True).encode() + b"\n"


def strict_json(data):
    def pairs(items):
        result = {}
        for k, v in items:
            require(k not in result, "duplicate JSON key")
            result[k] = v
        return result
    return json.loads(data, object_pairs_hook=pairs)


def save(fd, name, data):
    """Publish complete bytes without replacement; directory lock is cooperative."""
    require(len(data) <= MAX_ARTIFACT, "artifact too large")
    try:
        require(read_at(fd, name) == data, "artifact already exists with different content")
        return
    except FileNotFoundError:
        pass
    temp = ".pending-" + os.urandom(16).hex()
    f = os.open(temp, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o600, dir_fd=fd)
    try:
        with os.fdopen(f, "wb") as stream:
            stream.write(data)
            stream.flush()
            os.fsync(stream.fileno())
        try:
            os.link(temp, name, src_dir_fd=fd, dst_dir_fd=fd, follow_symlinks=False)
        except FileExistsError:
            require(read_at(fd, name) == data, "artifact already exists with different content")
    finally:
        os.unlink(temp, dir_fd=fd)
        os.fsync(fd)
    require(read_at(fd, name) == data, "artifact readback mismatch")


def digest(data):
    return hashlib.sha256(data).hexdigest()


def names(data):
    return [p for p in data.split(b"\0") if p]


def relative_parts(value):
    parts = value.split(b"/")
    require(all(p not in (b"", b".", b"..", b".git") for p in parts), "unsafe relative path")
    return parts


def inside(name, prefix):
    return name == prefix or name.startswith(prefix + b"/")


def hash_file(rootfd, path, budget):
    parts = relative_parts(path)
    fd = os.dup(rootfd)
    try:
        try:
            for part in parts[:-1]:
                child = os.open(part, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW, dir_fd=fd)
                os.close(fd)
                fd = child
            st = os.stat(parts[-1], dir_fd=fd, follow_symlinks=False)
        except FileNotFoundError:
            return b"missing", 0
        if stat.S_ISLNK(st.st_mode):
            data = os.readlink(parts[-1], dir_fd=fd)
            data = os.fsencode(data)
            kind = b"link"
        else:
            data = bounded_read(fd, parts[-1], budget)
            kind = b"file"
        require(identity(st) == identity(os.stat(parts[-1], dir_fd=fd, follow_symlinks=False)),
                "worktree changed during fingerprint")
        require(len(data) <= budget, "worktree byte limit")
        return kind + b":" + str(st.st_mode).encode() + b":" + hashlib.sha256(data).digest(), len(data)
    finally:
        os.close(fd)


def fingerprint(root, workspace):
    # Includes index stages, tracked contents/deletions, all untracked (including
    # ignored) paths. Excludes only the verified project-local private workspace.
    index = git("ls-files", "--stage", "-z")
    tracked = set()
    for row in names(index):
        metadata, path = row.split(b"\t", 1)
        require(not metadata.startswith(b"160000 "), "submodule needs manual evidence")
        tracked.add(path)
    untracked_raw = git("ls-files", "--others", "-z")
    paths = tracked | set(names(untracked_raw))
    if workspace.is_relative_to(root):
        prefix = os.fsencode(workspace.relative_to(root))
        require(not any(inside(p, prefix) for p in tracked), "tracked workspace is unsafe")
        paths = {p for p in paths if not inside(p, prefix)}
    require(len(paths) <= MAX_FILES, "worktree file limit")
    h = hashlib.sha256(b"worktree-v2\0" + hashlib.sha256(index).digest())
    fd = open_dir(root)
    budget = MAX_WORKTREE
    try:
        for path in sorted(paths):
            value, used = hash_file(fd, path, budget)
            budget -= used
            h.update(len(path).to_bytes(8, "big") + path + len(value).to_bytes(8, "big") + value)
    finally:
        os.close(fd)
    require(index == git("ls-files", "--stage", "-z") and untracked_raw == git("ls-files", "--others", "-z"),
            "worktree listing changed during fingerprint")
    return h.hexdigest()


def review_data(base, candidate, paths):
    require(base != candidate and paths, "explicit review scope required")
    ancestor(base, candidate)
    scope = []
    for value in paths:
        p = os.fsencode(value)
        relative_parts(p)
        require(not any(c < 32 or c == 127 for c in p) and b"\\" not in p, "invalid review scope")
        scope.append(p)
    flags = ("--no-ext-diff", "--no-textconv", "--no-renames")
    changed = names(git("diff", *flags, "--name-only", "-z", base, candidate, "--"))
    require(all(any(inside(p, s) for s in scope) for p in changed), "changes outside authorized review scope")
    return git("diff", *flags, "-U10", base, candidate, "--", *paths)


def task_options(args):
    require("--" in args, "expected plan ID base -- command")
    sep = args.index("--")
    require(sep >= 3 and (sep - 3) % 2 == 0 and len(args) > sep+1, "invalid command options")
    options = {}
    for key, value in zip(args[3:sep:2], args[4:sep:2]):
        require(key in ("--test-id", "--summary") and key not in options, "invalid command option")
        options[key] = value
    label = options.get("--test-id", "unspecified")
    require(len(label) <= 64 and re.fullmatch(ID, label), "invalid test label")
    summary = options.get("--summary")
    require(summary is None or re.fullmatch(r"summary-[A-Za-z0-9.-]{1,64}\.json", summary), "invalid summary name")
    return label, summary, args[sep+1:]


def summary_counts(fd, name):
    value = strict_json(read_at(fd, name, 4096))
    require(isinstance(value, dict) and set(value) == {"passed", "failed", "skipped"}
            and all(type(v) is int and 0 <= v <= 10_000_000 for v in value.values()), "invalid summary counts")
    return value


def main():
    require(fcntl is not None and hasattr(os, "O_NOFOLLOW") and os.open in os.supports_dir_fd
            and os.link in os.supports_dir_fd and os.link in os.supports_follow_symlinks,
            "POSIX private directory operations unavailable")
    action, *args = sys.argv[1:]
    require(not any(k.startswith("GIT_") for k in os.environ), "ambiguous Git environment")
    if args[:1] == ["-C"]:
        require(len(args) >= 2, "missing directory")
        os.chdir(canonical(args[1]))
        args = args[2:]
    root = canonical(os.fsdecode(git("rev-parse", "--show-toplevel")).removesuffix("\n"))
    cwd = canonical(Path.cwd())
    require(cwd.is_relative_to(root), "working directory outside repository")
    if action == "repo":
        require(args in ([], ["--with-commit"]), "invalid arguments")
        if args:
            head()
        print(root)
        return 0
    require(action in ("workspace", "brief", "start", "review", "done") and args, "invalid action or missing plan")
    plan = canonical(args[0])
    raw = plan_bytes(plan)
    plan_hash = digest(raw)
    if action == "workspace":
        require(len(args) == 1, "unexpected arguments")
    elif action in ("brief", "start"):
        require(len(args) == 2, "explicit output paths not supported")
        ident = task_id(args[1])
        data = brief(raw, ident)
    elif action == "review":
        require(len(args) >= 5 and args[3] == "--", "expected plan base head -- paths")
        base, candidate = map(commit, args[1:3])
    else:
        label, summary, command = task_options(args)
        ident, base = task_id(args[1]), commit(args[2])
        data = brief(raw, ident)
        timeout = limit("TASK_TIMEOUT_SECONDS", 120, 600)
    gitdir = canonical(os.fsdecode(git("rev-parse", "--absolute-git-dir")).removesuffix("\n"))
    common = canonical(os.fsdecode(git("rev-parse", "--path-format=absolute", "--git-common-dir")).removesuffix("\n"))
    branch = branch_identity() if action in ("start", "done") else None
    location = os.environ.get("TASK_WORKSPACE")
    require(location and Path(location).is_absolute(), "authorized private TASK_WORKSPACE required")
    path = canonical(location)
    require(str(path) == location and path != root and not root.is_relative_to(path)
            and ".git" not in path.parts and not plan.is_relative_to(path)
            and all(not path.is_relative_to(g) and not g.is_relative_to(path) for g in (gitdir, common)),
            "unsafe workspace location")
    fd = open_dir(path)
    try:
        fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
        st = os.fstat(fd)
        require(st.st_uid == os.getuid() and not st.st_mode & 0o077 and st.st_mode & 0o700 == 0o700,
                "workspace must be private and writable")
        require((st.st_dev, st.st_ino) == (path.stat().st_dev, path.stat().st_ino), "workspace identity changed")
        if path.is_relative_to(root):
            prefix = os.fsencode(path.relative_to(root))
            require(not any(inside(p, prefix) for p in names(git("ls-files", "-z"))), "tracked workspace is unsafe")
        owner = {"schemaVersion": 2, "repository": str(root), "gitDirectory": str(gitdir),
                 "commonDirectory": str(common), "plan": str(plan), "planSha256": plan_hash}
        existing = os.listdir(fd)
        require("owner.json" in existing or not existing, "unowned nonempty workspace")
        require(not any(n.startswith(".pending-") for n in existing), "incomplete artifact; reconcile")
        if action == "done":
            require("owner.json" in existing, "task start required")
        if "owner.json" in existing:
            require(read_at(fd, "owner.json") == json_bytes(owner), "workspace owner mismatch; reconcile")
        if action == "review":
            data = review_data(base, candidate, args[4:])
        save(fd, "owner.json", json_bytes(owner))
        if action == "workspace":
            print(path)
            return 0
        if action == "review":
            name = f"review-{base}..{candidate}.diff"
            save(fd, name, data)
            save(fd, name + ".json", json_bytes({"schemaVersion": 2, "base": base, "head": candidate,
                 "paths": sorted(set(args[4:])), "diffSha256": digest(data), "acceptance": "not-verified"}))
            print("wrote", path / name)
            return 0
        brief_name = f"task-{ident}-brief.md"
        start_name = f"task-{ident}-start.json"
        if action in ("brief", "start"):
            save(fd, brief_name, data)
            if action == "brief":
                print("wrote", path / brief_name)
                return 0
        binding = {"schemaVersion": 2, "task": ident, "planSha256": plan_hash, "branch": branch}
        current = head()
        if action == "start" and start_name not in os.listdir(fd):
            state = dict(binding, base=current, worktree=fingerprint(root, path))
            require(head() == current and branch_identity() == branch and digest(plan_bytes(plan)) == plan_hash,
                    "candidate, branch or plan changed during start")
            save(fd, start_name, json_bytes(state))
        else:
            state = strict_json(read_at(fd, start_name, 4096))
            require(isinstance(state, dict) and all(state.get(k) == v for k,v in binding.items())
                    and re.fullmatch(r"[0-9a-f]{64}", state.get("worktree", "")), "task binding mismatch")
            commit(state["base"])
            ancestor(state["base"], current)
            require(read_at(fd, brief_name) == data, "task brief mismatch")
        if action == "start":
            print("brief:", path / brief_name)
            print("base:", state["base"])
            return 0
        require(state["base"] == base, "task base mismatch")
        prefix = f"task-{ident}-attempt-"
        for item in os.listdir(fd):
            if item.startswith(prefix):
                token = item[len(prefix):].removesuffix(".json")
                require(re.fullmatch(r"[0-9a-f]{32}", token), "ambiguous attempt")
                attempted = strict_json(read_at(fd, item, 4096))
                completed = strict_json(read_at(fd, f"task-{ident}-test-{token}.json", 4096))
                require(isinstance(attempted, dict) and isinstance(completed, dict)
                        and all(attempted.get(k) == v for k,v in binding.items())
                        and attempted.get("attemptId") == token and attempted.get("base") == base
                        and attempted.get("acceptance") == "not-verified"
                        and re.fullmatch(SHA, attempted.get("before", ""))
                        and re.fullmatch(r"[0-9a-f]{64}", attempted.get("worktreeBefore", ""))
                        and all(completed.get(k) == v for k,v in attempted.items())
                        and completed.get("outcome") in ("exited", "start-error")
                        and re.fullmatch(SHA, completed.get("after", ""))
                        and completed.get("candidate") == completed.get("after")
                        and re.fullmatch(r"[0-9a-f]{64}", completed.get("worktreeAfter", "")), "unreconciled attempt")
        require(summary is None or summary not in os.listdir(fd), "summary already exists")
        before = fingerprint(root, path)
        require(head() == current and branch_identity() == branch and digest(plan_bytes(plan)) == plan_hash,
                "candidate, branch or plan changed")
        token = os.urandom(16).hex()
        record = dict(binding, attemptId=token, testId=label, base=base, before=current,
                      worktreeBefore=before, acceptance="not-verified", timeoutSeconds=timeout,
                      workingDirectory=str(cwd.relative_to(root)), environmentPolicy="sanitized-system-path-v1")
        save(fd, prefix + token + ".json", json_bytes(record))
        started = time.monotonic()
        code, timed_out, outcome = None, False, "start-error"
        try:
            command = [executable(command[0]), *command[1:]]
            code, _ = run(command, timeout, workspace=path)
            outcome = "exited" if code >= 0 else "signal"
        except subprocess.TimeoutExpired:
            timed_out, outcome = True, "timeout"
        except ExecutionError:
            outcome = "execution-error"
        except (ValueError, OSError):
            pass
        record.update(exitCode=code, timedOut=timed_out, outcome=outcome,
                      durationMs=round((time.monotonic()-started)*1000), after=None,
                      candidate=None, worktreeAfter=None)
        try:
            after = head()
            record.update(after=after, candidate=after, worktreeAfter=fingerprint(root, path))
            require(head() == after and branch_identity() == branch
                    and digest(plan_bytes(plan)) == plan_hash, "execution identity changed")
            ancestor(base, after)
            if summary is not None:
                record["summary"] = summary_counts(fd, summary)
        except (ValueError, OSError, subprocess.SubprocessError, ExecutionError):
            record["outcome"] = "evidence-incomplete"
        name = f"task-{ident}-test-{token}.json"
        save(fd, name, json_bytes(record))
        print("test exit:", code, "outcome:", record["outcome"], "evidence:", path / name)
        if record["outcome"] == "evidence-incomplete" or outcome in ("start-error", "execution-error"):
            return 2
        if timed_out:
            return 124
        return code if code >= 0 else 128 - code
    finally:
        os.close(fd)


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (ValueError, OSError, subprocess.SubprocessError, ExecutionError, IndexError, KeyError, TypeError, NotImplementedError) as exc:
        # Do not echo command lines, plan contents, raw test output, or private paths.
        print("task helper refused or failed:", type(exc).__name__, file=sys.stderr)
        sys.exit(2)
