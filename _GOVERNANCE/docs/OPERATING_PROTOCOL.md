# Operating Protocol

## Phase A — Classify

1. Determine whether the task materially depends on persistent Library state.
2. Identify domain(s), requested output, temporal sensitivity, and risk tier.
3. Load only the governance files necessary for that route.

## Phase B — Decompose

4. Convert the user request into a requirement ledger.
5. Mark requirements `critical`, `supporting`, or `optional`.
6. Record any source-type or freshness constraints before retrieval.

## Phase C — Retrieve

7. Search the narrowest relevant Library folder(s).
8. Expand retrieval only when a critical gap remains.
9. If the route requires current verification, retrieve fresh external/official information rather than treating the Library snapshot as current by default.

## Phase D — Normalize

10. Canonicalize duplicate papers, copied files, derivative summaries, and compiled-volume appearances.
11. Assign source type, provenance, sensitivity, status, lineage, and independence group.
12. Extract claim-bearing evidence units with exact source references/spans where available.

## Phase E — Adjudicate

13. Apply claim-relative authority.
14. Apply freshness and supersession rules.
15. Detect conflicts and derivative circularity.
16. Update requirement statuses and gap state.
17. Decide whether the evidence state meets the applicable risk threshold.

## Phase F — Generate and verify

18. Draft from admitted evidence, not from raw retrieval volume.
19. Verify factual claims against admitted sources and disclose material unresolved conflicts.
20. Ensure citations support the actual claims they accompany.
21. Avoid inflating confidence because many retrieved chunks originate from one underlying source.

## Phase G — Update

22. Separate the answer from the persistent update decision.
23. If new evidence changes a durable claim, append an event and update/supersede the claim record.
24. If a newer source replaces an older version, preserve the older artifact and add a supersession edge.
25. Do not persist transient guesses, temporary states, or low-confidence inferences as durable fact.

## Stopping rule

Stop retrieval when either:

- all critical requirements are satisfied above threshold and marginal expected value of more retrieval is low; or
- additional accessible retrieval is unlikely to resolve the remaining critical gap, in which case caveat/ask/abstain as appropriate.

The default is **not** “retrieve everything.”
