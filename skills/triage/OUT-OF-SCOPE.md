# Out-of-Scope Knowledge Base

Existing authorized project decision records or tracker records store persistent records of rejected feature requests. Never create a file or folder named for the skill or plugin, or impose a skill-specific storage layout. If no appropriate authorized record exists, provide a portable draft in the conversation and disclose non-persistence. These records serve two purposes:

1. **Institutional memory**: why a feature was rejected, so the reasoning isn't lost when the issue is closed
2. **Deduplication**: when a new issue comes in that matches a prior rejection, the skill can surface the previous decision instead of re-litigating it

## Record structure

One entry per **concept**, not per issue. Multiple issues requesting the same thing are grouped under the same existing project record or tracker entry. Reuse existing project conventions and stable decision references.

## Record format

The record should be written in a relaxed, readable style, like a short design document rather than a database entry. Use paragraphs, code samples, and examples to make the reasoning clear to someone encountering it for the first time. Follow the project's existing format.

```markdown
# Dark Mode

This project does not support dark mode or user-facing theming.

## Why this is out of scope

The rendering pipeline assumes a single color palette defined in
`ThemeConfig`. Supporting multiple themes would require:

- A theme context provider wrapping the entire component tree
- Per-component theme-aware style resolution
- A persistence layer for user theme preferences

This is a significant architectural change that doesn't align with the
project's focus on content authoring. Theming is a concern for downstream
consumers who embed or redistribute the output.

```ts
// The current ThemeConfig interface is not designed for runtime switching:
interface ThemeConfig {
  colors: ColorPalette; // single palette, resolved at build time
  fonts: FontStack;
}
```

## Prior requests

- #42: "Add dark mode support"
- #87: "Night theme for accessibility"
- #134: "Dark theme option"
```

### Identifying the record

Use the existing project identifier or decision reference for the concept. Avoid duplicate entries and do not impose a naming convention.

### Writing the reason

The reason should be substantive: not "we don't want this" but why. Good reasons reference:

- Project scope or philosophy ("This project focuses on X; theming is a downstream concern")
- Technical constraints ("Supporting this would require Y, which conflicts with our Z architecture")
- Strategic decisions ("We chose to use A instead of B because...")

The reason should be durable. Avoid referencing temporary circumstances ("we're too busy right now"); those aren't real rejections, they're deferrals.

## When to check prior decisions

During triage (Step 1: Gather context), consult relevant existing authorized project decision and tracker records.

- Check if the request matches an existing out-of-scope concept
- Matching is by concept similarity, not keyword: "night theme" matches "dark mode"
- If there's a match, surface it to the maintainer with the existing decision reference and reason. Preserve the decision unless requirements or evidence materially change or the maintainer expressly reopens it.

The maintainer may:

- **Confirm**: link the new issue to the existing decision only if authorized; close only if separately authorized
- **Reconsider**: preserve the prior decision and record its supersession in the existing record only if authorized; the issue proceeds through normal triage
- **Disagree**: the issues are related but distinct, proceed with normal triage

## When to update prior decisions

Only when an **enhancement** (not a bug) is *rejected* as `wontfix`. This applies to enhancement PRs exactly as it does to issues: a rejected PR is recorded here so the same request doesn't return as fresh code.

Do **not** record a rejection when something is closed as `wontfix` because it's **already implemented**. That's a built feature, not a rejected one; recording it would poison the dedup checks with false rejections. Instead, the proposed closing comment points to where the feature already lives.

The flow:

1. Maintainer decides a feature request is out of scope
2. Check for a matching existing authorized decision entry
3. If found, link the new request to that entry only when authorized
4. If no entry exists, update an existing appropriate authorized canonical record; if none is available, return a portable draft without creating files or directories
5. Draft a comment explaining the decision and referencing the record; post only if authorized
6. Close the issue with the mapped `wontfix` label only if the particular operations are authorized; verify readback and reconcile uncertain results before retrying

## Updating or superseding prior decisions

If the maintainer changes their mind about a previously rejected concept:

- Preserve the prior decision and link its authorized supersession in the existing record; do not delete historical records automatically
- The skill does not need to reopen old issues; they're historical records
- The new issue that triggered the reconsideration proceeds through normal triage
