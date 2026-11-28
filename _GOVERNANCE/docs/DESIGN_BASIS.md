# Design Basis

This package consolidates several existing Uriel/Nous architectural commitments into one Library-facing controller.

## Evidence–Gap Memory Controller (EGMC)

Operational concepts adopted here:

- requirements before answering;
- evidence, gaps, conflicts, belief state, uncertainty, and action state;
- distinction between retrieval sufficiency and answer admissibility;
- write-time structuring, read-time admissibility control, and post-answer update governance;
- provenance-bearing evidence units;
- stale/supersession tracking;
- answer/validator separation;
- calibrated caveat/abstention behavior.

Public template: register the canonical source identifier during installation.

## Scaffolded Intelligence preregistration

Operational concepts adopted here:

- availability → activation → admissibility diagnostic chain;
- governance as task decomposition, evidence hierarchy, conflict resolution, uncertainty handling, and stopping rules;
- persistent-memory metadata including provenance, timestamp, scope, and mutability;
- negative controls for irrelevant retrieval, stale memory, governance conflicts, and unnecessary verification;
- corpus versioning for reproducible retrieval experiments.

Public template: register the canonical source identifier during installation.

## SymMem / integrity architecture

Operational concepts adopted here:

- separation of retention, retrieval/attention, validation, and update;
- memory as a governed state process rather than an undifferentiated context buffer;
- update-budget/drift thinking.

## Longitudinal human–AI dyad / LSCP

Operational concepts adopted here:

- explicit separation among human state, artificial-system state, persistent scaffold, environment, and interaction history;
- longitudinal version anchoring;
- predictive rather than merely narrative validation.

Public template: register the canonical source identifier during installation.

## Longitudinal telemetry

The package also exposes metrics compatible with Resolution Linkage Quality (RLQ), Belief Revision Rate (BRR), Overconfidence Mass (OM), and Time-To-First-Correction (TTFC), while adding retrieval/governance-specific diagnostics.
