---
name: improve-codebase-architecture
description: "Identify and rank architectural refactor candidates in a requested subsystem; not detailed module-interface design."
---

# improve-codebase-architecture

Reuse existing findings, glossary and ADRs. Start from the requested subsystem or recent change hotspots; inspect code, callers and tests. Look for pass-through layers, leaked implementation details, tight coupling and untestable interfaces. For each candidate cite files, friction, proposed structure, benefit, risk and targeted tests. Rank by evidence and locality/leverage. Present alternatives and use diagrams only when useful and supported. Do not implement an unapproved refactor. Hand off existing findings to [codebase-design](../codebase-design/SKILL.md) only for a selected module requiring detailed interface design, and to [domain-modeling](../domain-modeling/SKILL.md) only for a distinct domain decision. Do not repeat completed analysis.
