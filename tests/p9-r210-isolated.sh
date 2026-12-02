#!/usr/bin/env bash
# Optional Linux synthetic test harness. No installed host/plugin activation or general sandbox certification.
set -euo pipefail
umask 077
repo=$(cd -- "$(dirname -- "$0")/.." && pwd -P)
run=$(mktemp -d /tmp/p9-r210.XXXXXX)
root="$run/root"
source="$run/source"
mkdir -p "$source" "$root"/{usr/bin,usr/lib,usr/share/git-core,lib,lib64,etc,run,tmp,dev,source}
chmod 1777 "$root/tmp"
mkdir "$root/run/home"
ln -s usr/bin "$root/bin"
for device in null random urandom; do touch "$root/dev/$device"; done
paths=(
  skills/subagent-driven-development/scripts/workspace.py
  skills/subagent-driven-development/scripts/review-package
  skills/subagent-driven-development/scripts/sdd-repo
  skills/subagent-driven-development/scripts/sdd-workspace
  skills/subagent-driven-development/scripts/task-brief
  skills/executing-plans/scripts/task-start
  skills/executing-plans/scripts/task-done
  tests/p9-r210.test.py
  tests/p9-runtime.test.py
)
for path in "${paths[@]}"; do
  src="$repo/$path"
  [[ -f "$src" && ! -L "$src" && "$(realpath -- "$src")" == "$src" ]] || { echo 'BLOCKED: unexpected source path'; exit 2; }
  mkdir -p "$source/$(dirname -- "$path")"
  cp -- "$src" "$source/$path"
  cmp -s -- "$src" "$source/$path"
  if [[ -x "$src" ]]; then chmod 0555 "$source/$path"; else chmod 0444 "$source/$path"; fi
  printf '%s  %s\n' "$(git hash-object --no-filters "$source/$path")" "$path"
done
printf 'synthetic outside marker\n' > "$run/host-sentinel"
export root source run
# Bind only a controlled local listener, not an external destination.
/usr/bin/python3 - "$run" <<'PY' &
import pathlib, socket, sys, time
root = pathlib.Path(sys.argv[1])
with socket.socket() as sock:
    sock.bind(('127.0.0.1', 0)); sock.listen(); sock.settimeout(.1)
    (root/'port').write_text(str(sock.getsockname()[1]))
    count = 0
    deadline = time.monotonic()+110
    while time.monotonic()<deadline and not (root/'stop-listener').exists():
        try:
            conn, _ = sock.accept(); conn.close(); count += 1
        except TimeoutError:
            pass
    (root/'connections').write_text(str(count))
PY
listener=$!
finish() { touch "$run/stop-listener"; wait "$listener"; }
trap finish EXIT
for _ in {1..100}; do [[ -s "$run/port" ]] && break; sleep .05; done
[[ -s "$run/port" && -f "$run/host-sentinel" ]] || { echo 'BLOCKED: local probes unavailable'; exit 2; }
port=$(cat "$run/port"); export port
set +e
timeout --signal=TERM .15s /usr/bin/sleep 3
probe_rc=$?
set -e
[[ "$probe_rc" == 124 ]] || { echo 'BLOCKED: host timeout unavailable'; exit 2; }
echo 'Host timeout preflight: exit 124'
# PID namespace init and all descendants are killed if the bounded unshare parent is terminated.
set +e
timeout --signal=TERM --kill-after=5s 90s unshare --user --map-root-user --mount --net --pid --fork --kill-child=KILL bash -c '
set -euo pipefail
mount --make-rprivate /
for path in usr/bin usr/lib usr/share/git-core lib lib64; do
  mount --bind "/$path" "$root/$path"
  mount -o remount,bind,ro "$root/$path"
done
for device in null random urandom; do mount --bind "/dev/$device" "$root/dev/$device"; done
mount --bind "$source" "$root/source"
mount -o remount,bind,ro "$root/source"
execute() {
  chroot "$root" /usr/bin/env -i PATH=/usr/bin:/bin HOME=/run/home LANG=C.UTF-8 TMPDIR=/run \
    P9_HOST_SENTINEL="$run/host-sentinel" P9_HOST_PORT="$port" \
    /usr/bin/setpriv --bounding-set=-all --inh-caps=-all --ambient-caps=-all --no-new-privs /usr/bin/python3 "$@"
}
execute -c '\''import ctypes, errno, os, socket
assert not os.path.exists(os.environ["P9_HOST_SENTINEL"])
assert not os.path.exists("/mnt/data") and not os.path.exists("/home") and not os.path.exists("/root")
assert [n for _,n in socket.if_nameindex()] == ["lo"]
s=socket.socket(); s.settimeout(1); assert s.connect_ex(("127.0.0.1",int(os.environ["P9_HOST_PORT"]))) != 0; s.close()
try: open("/source/.write-probe","w")
except OSError as exc: assert exc.errno == errno.EROFS
else: raise AssertionError("source writable")
class Header(ctypes.Structure): _fields_=[("version",ctypes.c_uint32),("pid",ctypes.c_int)]
class Caps(ctypes.Structure): _fields_=[("effective",ctypes.c_uint32),("permitted",ctypes.c_uint32),("inheritable",ctypes.c_uint32)]
libc=ctypes.CDLL(None); hdr=Header(0x20080522,0); caps=(Caps*2)()
assert libc.capget(ctypes.byref(hdr),ctypes.byref(caps)) == 0
assert all(c.effective==c.permitted==c.inheritable==0 for c in caps)
assert libc.prctl(39,0,0,0,0)==1
open("/run/allowed-probe","w").write("ok")
print("Isolation preflight: host sentinel absent, source EROFS, only lo, local listener unreachable, capabilities zero, no_new_privs=1")
'\'' || { echo "BLOCKED: isolation preflight failed"; exit 2; }
execute /source/tests/p9-r210.test.py
execute /source/tests/p9-runtime.test.py P9Tests.test_task_id_rejected_before_write P9Tests.test_private_artifacts_and_subtask P9Tests.test_project_local_private_workspace P9Tests.test_missing_workspace_refused P9Tests.test_unsafe_workspace_and_unowned_state P9Tests.test_output_and_symlink_refusal P9Tests.test_existing_artifact_conflict_and_plan_owner P9Tests.test_unclosed_fence_no_write P9Tests.test_review_scoped_range P9Tests.test_no_raw_log_or_false_completion
'
rc=$?
set -e
finish; trap - EXIT
[[ -s "$run/connections" && "$(cat "$run/connections")" == 0 ]] || { echo 'FAIL: unexpected host listener connection or missing evidence'; exit 2; }
echo 'Controlled host listener: 0 connections'
for path in "${paths[@]}"; do cmp -s -- "$repo/$path" "$source/$path" || { echo 'FAIL: source changed during test'; exit 2; }; done
echo "Synthetic evidence directory (preserved): $run"
exit "$rc"
