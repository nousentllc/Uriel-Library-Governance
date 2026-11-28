# Metrics and Evaluation

The system should be evaluated as a controller policy, not only by final-answer accuracy.

## Core retrieval/governance metrics

### Activation Recall (AR)

Fraction of required decisive evidence units that were activated when available.

`AR = required_decisive_evidence_activated / required_decisive_evidence_available`

### Evidence Precision (EP)

Fraction of activated candidate units that survive adjudication as relevant/admissible evidence.

### Admissibility Accuracy (AA)

Fraction of cases in which the controller correctly chooses `answer/caveat/ask/abstain` relative to an adjudicated gold decision.

### Conflict Detection Recall (CDR)

Fraction of material planted/known conflicts surfaced before final answer.

### Stale Source Rejection Rate (SSRR)

Fraction of stale/superseded items correctly prevented from controlling a current claim.

### Independent Evidence Ratio (IER)

`IER = unique_independence_groups / admitted_evidence_units`

Low IER warns that apparent support volume may be duplicate or derivative.

### Over-Retrieval Rate (ORR)

Fraction of activated context that is not needed for any requirement and provides no validation value.

### Critical Gap Masking Rate (CGMR)

Fraction of answers issued while at least one critical requirement is unresolved and undisclosed. Target: 0.

## Longitudinal telemetry

### Resolution Linkage Quality (RLQ)

Fraction of resolved claims traceably linked to evidence-bearing events that satisfy adjudication criteria.

### Belief Revision Rate (BRR)

Fraction of qualifying contradiction/update events that produce a correctly logged claim-state or confidence revision.

### Overconfidence Mass (OM)

Probability/confidence mass placed above a specified high-confidence threshold on claims later adjudicated false.

### Time-To-First-Correction (TTFC)

Elapsed time or interaction count between a material incorrect high-confidence claim and the first recorded correction/challenge.

## Efficiency

Track at minimum:

- retrieval calls;
- retrieved items/chunks;
- admitted evidence units;
- validation passes;
- tool calls;
- tokens/context volume when available;
- user correction turns;
- wall-clock time when instrumented.

The target architecture should improve reliability without making maximum scaffolding mandatory for trivial tasks.
