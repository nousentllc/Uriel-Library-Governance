# Implementation Guide

## Minimal non-API deployment

The lightest viable deployment has only three moving parts:

1. A persistent one-paragraph instruction hook.
2. The `_GOVERNANCE` folder in the Library.
3. Existing domain folders containing evidence.

The hook tells the assistant to retrieve `START_HERE.md` before doing Library-dependent research. `START_HERE.md` then points to the route and governance configuration.

## Why Markdown + YAML + JSON/JSONL

- **Markdown** carries constitutional rules, rationale, and procedures that benefit from natural-language nuance.
- **YAML** carries human-editable operational policy.
- **JSON** carries structured snapshots and registries.
- **JSONL** carries append-only longitudinal events and ledgers, minimizing destructive rewrites and preserving state transitions.
- **JSON Schema** makes those structures testable and portable to later code.

## Maintenance cadence

### On file addition

- assign/source a `source_id`;
- classify domain, source type, sensitivity, provenance, and status;
- identify canonical identity and duplicate/derivative lineage where possible;
- add to `corpus_manifest.json`.

### On revision

- keep the old file;
- mark it `superseded`;
- add `superseded_by` and an event record;
- update current routing/authority only if the replacement changes the canonical source.

### On contradiction

- create a conflict record;
- do not overwrite either side;
- adjudicate using authority, directness, freshness, independence, and scope;
- log the resolution or keep it open.

### On belief change

- append an event before or alongside the state change;
- preserve old confidence/status in the event;
- identify the update trigger and admitted evidence.

## What to automate later

A Codex/custom-runtime version can automate:

- manifest crawling;
- checksum/canonical-ID generation;
- duplicate detection;
- paper DOI/arXiv normalization;
- source lineage graphs;
- ledger validation;
- conflict detection;
- freshness audits;
- metric dashboards;
- regression tests against the negative-control suite.

The current package intentionally makes those semantics explicit first so automation does not encode undefined policy.
