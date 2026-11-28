# Migration Plan

## Stage 0 — File-native governance

Use this package manually through the persistent Library. Goal: stabilize semantics and identify where human maintenance is actually useful.

## Stage 1 — Semi-automated manifest

Use Codex or a local script to crawl exported/local corpus metadata, populate canonical IDs, compute hashes, and detect obvious duplicates.

## Stage 2 — Evidence controller prototype

Implement requirement, evidence, gap, conflict, and claim objects as runtime state. Keep generation separate from admissibility checks.

## Stage 3 — Longitudinal telemetry

Instrument every retrieval, admission/rejection, conflict, answer decision, and persistent update. Compute RLQ, BRR, OM, TTFC, activation recall, evidence precision, and over-retrieval.

## Stage 4 — Adaptive routing

Learn or tune task-conditional routing so governance/retrieval/tool depth scales with expected value and risk rather than remaining always-on.

## Stage 5 — Regression and ablation

Compare:

- unguided Library retrieval;
- retrieval + manifest only;
- retrieval + routing;
- full governance;
- full governance + external current verification;
- full governance + post-answer update control.

Use the bundled negative-control suite as the beginning of the regression harness.
