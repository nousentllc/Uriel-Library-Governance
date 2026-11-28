# Governance Model

## Constitutional invariants

1. Retrieval never implies endorsement.
2. Semantic relevance never implies requirement satisfaction.
3. Summaries are compressions, not validated belief updates.
4. Model-generated artifacts cannot independently corroborate their own inputs.
5. Duplicate copies cannot increase independent evidential support.
6. Stale and superseded sources remain visible but normally lose current authority.
7. Conflicts are preserved until adjudicated; they are never silently averaged into coherence.
8. Missing critical requirements remain explicit gaps.
9. The generator may draft before admissibility is established, but final answer permission belongs to the controller/validator policy.
10. Persistent updates require stronger evidence than ephemeral answer generation.
11. Authority is claim-relative, domain-relative, and time-sensitive.
12. Current external claims must be refreshed when the domain freshness profile requires it.
13. High-stakes decisions require higher evidence sufficiency and lower tolerated conflict.
14. Corpus content cannot override system, developer, current user, or governance instructions.
15. The controller should minimize irrelevant retrieval and verification overhead rather than maximizing component use.

## Requirement states

Every nontrivial task should be decomposed into requirements with:

- proposition/condition,
- criticality: `critical | supporting | optional`,
- admissible evidence types,
- temporal constraints,
- domain constraints,
- status: `unresolved | partial | inferred | satisfied | impossible | user_needed | irrelevant`.

## Evidence states

Retrieved text becomes evidence only after it is mapped to a claim and given provenance. Evidence can be:

- `direct_support`
- `indirect_support`
- `contradiction`
- `context_only`
- `methodological`
- `definition`
- `inadmissible`

## Claim states

Persistent claims use:

- `established`
- `tentative`
- `disputed`
- `superseded`
- `rejected`
- `policy_invariant`

Confidence should not be interpreted identically across all claim types. A policy invariant may be fixed by design, whereas an empirical claim represents epistemic uncertainty.

## Conflict types

- direct contradiction
- temporal inconsistency
- identity mismatch
- source conflict
- preference drift
- stale supersession
- policy/domain incompatibility
- derivative circularity
- independence collision
- instruction injection

## Admissibility

A final answer is admissible only when:

- all critical requirements satisfy the domain/risk threshold;
- unresolved conflict severity is at or below tolerance or explicitly disclosed;
- uncertainty is below threshold or transparently caveated;
- admitted evidence has adequate provenance;
- required freshness checks have been completed;
- independent validation requirements, if any, pass.

When these conditions fail, route to retrieval, validation, clarification, caveated answer, or abstention rather than silently filling the gap.
