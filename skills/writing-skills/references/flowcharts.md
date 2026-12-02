# Textual decision flows

Use textual diagrams only when they clarify non-obvious decision branches, state transitions or loops. Prefer prose for linear steps, tables for comparisons, and code blocks for implementation examples. Label decisions with observable conditions, outcomes and explicit stop or recovery paths. A text flow must remain understandable without a viewer.

Example:

    Requirement and authority known?
    |-- No: clarify or mark affected work blocked
    |-- Yes: evaluate scoped baseline
              |-- Evidence unavailable: record limitation
              |-- Evidence available: revise and verify

Keep diagrams synchronized with normative guidance; do not introduce additional authority or bypass a gate through a diagram. No rendering tool, external asset, dependency installation, generated file, network access or script execution is required by this guidance.
