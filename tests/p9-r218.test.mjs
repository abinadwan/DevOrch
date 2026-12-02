// Structural text-presence checks ONLY; not evidence of instruction compliance or native activation.
// Independent behavioral, semantic, negative-control and real Git fixture evidence are separate.
// Same harness can be run against baseline without a reference file.
import test from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync, existsSync} from 'node:fs';
const skill = readFileSync(new URL('../skills/using-git-worktrees/SKILL.md', import.meta.url), 'utf8');
const referencePath = new URL('../skills/using-git-worktrees/references/workspace-preflight.md', import.meta.url);
const reference = existsSync(referencePath) ? readFileSync(referencePath, 'utf8') : '';
const checks = [
  [
    "S01",
    "technical ID",
    "^name: using-git-worktrees$",
    "m"
  ],
  [
    "S02",
    "professional heading",
    "^# Git Workspace Isolation$",
    "m"
  ],
  [
    "S03",
    "proportional trigger",
    "genuinely requires workspace separation"
  ],
  [
    "S04",
    "read-only exclusion",
    "Do not create a workspace for read-only analysis"
  ],
  [
    "S05",
    "identity",
    "canonical workspace root, Git directory and common directory, HEAD commit"
  ],
  [
    "S06",
    "submodule guard",
    "submodule.*own registered worktrees",
    "s"
  ],
  [
    "S07",
    "detached state",
    "detached workspace does not authorize branch creation"
  ],
  [
    "S08",
    "reuse suitability",
    "repository, task, ownership, intended branch or detached mode"
  ],
  [
    "S09",
    "security",
    "NOT security isolation or a sandbox"
  ],
  [
    "S10",
    "in-place scope",
    "proceed in place only when that path and its current state are independently safe and authorized"
  ],
  [
    "S11",
    "native preference",
    "actually available, suitable and authorized host-native"
  ],
  [
    "S12",
    "no bypass",
    "Never bypass a host denial"
  ],
  [
    "S13",
    "neutral path",
    "neutral task-scoped external/temporary path"
  ],
  [
    "S14",
    "no ignore writes",
    "never add or commit ignore rules"
  ],
  [
    "S15",
    "canonical safety",
    "symlinks/junctions and existing ancestors"
  ],
  [
    "S16",
    "exact base",
    "immutable approved base commit"
  ],
  [
    "S17",
    "no guessed remote",
    "No implicit remote branch guessing"
  ],
  [
    "S18",
    "checkout effects",
    "checkout hooks/filters"
  ],
  [
    "S19",
    "post-create identity",
    "actual worktree registration, canonical root, common directory, HEAD"
  ],
  [
    "S20",
    "unknown reconciliation",
    "reconcile both workspace and ref state before retry"
  ],
  [
    "S21",
    "setup authorization",
    "no automatic package install, build, download"
  ],
  [
    "S22",
    "targeted baseline",
    "rerun affected or missing checks only"
  ],
  [
    "S23",
    "failure gate",
    "do not fix unrelated failures automatically",
    "i"
  ],
  [
    "S24",
    "ownership record",
    "owner/lifecycle, approved base and actual HEAD"
  ],
  [
    "S25",
    "cleanup boundary",
    "Do not delete worktrees/branches"
  ],
  [
    "S26",
    "registry",
    "git worktree list --porcelain -z"
  ],
  [
    "S27",
    "exact exclusion",
    "verify the chosen directory and applicable descendants"
  ],
  [
    "S28",
    "pinned argv",
    "git worktree add --no-guess-remote -b <new-branch> -- <absolute-path> <base-commit>"
  ],
  [
    "S29",
    "dirty source",
    "dirty source checkout is not transferred"
  ],
  [
    "S30",
    "unknown retry",
    "UNKNOWN for outcome and BLOCKED for retry"
  ]
];
for (const [id,label,pattern,flags] of checks) {
  test(id + ' structural: ' + label, () => {
    assert.match(Number(id.slice(1)) >= 26 ? reference : skill, new RegExp(pattern,flags || ''), 'Missing structural contract: ' + label);
  });
}
