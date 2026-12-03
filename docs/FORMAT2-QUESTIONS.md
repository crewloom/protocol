# Format 2: open design questions

These are decisions the draft makes by default and the owner should confirm or change.

1. **Is `intake` required when phases exist?** The draft says yes: the first phase MUST be `intake`, because the point is to stop work starting before the request is understood. Alternative: allow phases without intake and only warn.
2. **Are phases required at all?** The draft makes them optional so a small protocol stays small. Alternative: require phases for any protocol that includes other protocols.
3. **How does a request choose a protocol?** The draft ships keyword routing only (`match`, `exclude`, `priority`) and refuses to pick on a tie. It does not understand intent. Decide whether a model-based router is allowed to override declared routing, or only to rank candidates.
4. **What does an included protocol do to its parent?** The draft says it runs to its own exit as part of the referencing step. Not decided: does the child's failure fail the parent, or does the parent's `on_failure` decide?
5. **Where do skills, tools and plugins come from?** `includes` is names only. `validate_composition` can check names against lists the caller provides, but there is no registry format yet. Decide whether Crewloom's skill and tool catalogs should be that source.
6. **Per-phase exit checks.** `checks` are protocol-wide. Should each phase be able to declare its own gate (intake confirmed, sources listed)? It would match the "every step passes a gate" idea in Crewloom's CPS-1 description, but adds fields.
7. **Naming.** `plugins` is included because the owner listed it, but Crewloom's taxonomy does not define a plugin type. Keep, rename, or drop?
8. **Relation to CPS-1.** Unchanged from section 7 of the spec; the question of how CPS-1's extra fields map to format 2 is still open.
9. **Format 2 stays draft until** a real Crewloom protocol (not a sample) is written in it and routed by it.
