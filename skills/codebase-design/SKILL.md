---
name: codebase-design
description: "Design a selected module interface or its test boundary; not architecture-wide discovery."
---

# codebase-design

Use existing architecture findings where available. Do not restart architecture discovery or invoke its workflow for the same deliverable. Identify callers, invariants, failures and actual variation points. Favor small interfaces hiding substantial behavior: depth gives callers leverage and maintainers locality. A seam allows behavior to vary; an adapter implements its interface. Apply the deletion test: does removing a module eliminate accidental complexity or spread it among callers? Avoid speculative abstractions. Compare distinct interface options where material. Test through the public contract. Record the selected interface, dependencies and affected tests; no refactoring beyond approved scope.
