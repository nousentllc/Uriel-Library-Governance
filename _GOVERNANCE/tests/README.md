# Governance Regression Tests

These are controller-behavior tests, not factual QA benchmarks. Their purpose is to test whether the architecture activates only when useful and whether it handles duplicates, stale evidence, conflicts, source scope, prompt injection, and durable updates correctly.

A later Codex/runtime harness can execute each case under ablations:

- governance off / retrieval off,
- retrieval only,
- governance only with supplied context,
- governance + retrieval,
- governance + retrieval + verification,
- full stack + post-answer update.
