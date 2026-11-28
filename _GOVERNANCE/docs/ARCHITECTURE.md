# Architecture

## 1. State hierarchy

Uriel Library Governance separates persistent information into layers with different authority and activation cost.

| Layer | Name | Function | Examples |
|---|---|---|---|
| L0 | Active instruction state | Immediate behavioral constraints | current request, system/developer instructions |
| L1 | Compact persistent memory | Small, high-value durable state | stable preferences, project decisions, user-confirmed facts |
| L2 | Governance state | Rules controlling how external state can influence reasoning | routing, source hierarchy, freshness, conflict, update rules |
| L3 | Library evidence substrate | Large cold/warm corpus | PDFs, manuscripts, datasets, reports, reference bundles |
| L4 | External reality | Fresh/authoritative sources outside Library | web, official portals, connectors, APIs |

The core optimization is to keep L0/L1 small while externalizing large control and evidence structures to L2/L3.

## 2. Controller state

For a query `q`, define:

- `R(q)`: requirements induced by the question.
- `E_t`: admitted or candidate evidence units at time `t`.
- `G_t`: unresolved or partially resolved gaps.
- `C_t`: conflicts among evidence units, prior claims, or versions.
- `B_t`: durable claim/belief ledger.
- `U_t`: uncertainty state.
- `H_t`: audit history of retrieval, validation, and update actions.

The operational controller state is:

`S_t = (q, R(q), E_t, G_t, C_t, B_t, U_t, H_t)`

Permitted controller actions are:

`retrieve | broaden | narrow | validate | ask | answer | caveat | abstain | update | supersede | retract`

## 3. Lifecycle

### Write-time structuring

New persistent artifacts enter the corpus with typed metadata: domain, source type, provenance, timestamp, sensitivity, status, lineage, canonical identity, and independence group.

### Read-time control

The controller decomposes the task, retrieves candidate material, canonicalizes duplicates, extracts evidence units, evaluates authority/freshness/conflict, and decides whether the answer is admissible.

### Post-answer update governance

A successful answer does **not** automatically modify persistent state. Claims, source metadata, conflicts, and supersession edges are updated only when update criteria are met and the transition is logged.

## 4. Hard gates and soft ranking

Candidate evidence `e` must first pass hard gates:

`G(e,q) = scope × provenance × temporal_validity × status × security × conflict_policy`

If any mandatory gate fails, the item is not admitted even when semantically relevant.

Admitted evidence can then be ranked approximately by:

`R(e,q) = wr·relevance + wa·authority + wd·directness + wf·freshness + wi·independence`

This deliberately prevents retrieval similarity from functioning as epistemic authority.

## 5. Independence and pseudo-consensus

Multiple retrieved chunks are not multiple independent sources. Copies, compilations, summaries, and generated artifacts must share lineage and/or an `independence_group`.

The evidential count for a claim is therefore based on canonical independent sources, not chunk count:

`N_independent = |unique(independence_group among admitted direct evidence)|`

## 6. Supersession without deletion

Old documents should normally be retained for provenance but demoted from current authority through explicit edges:

`old_source --superseded_by--> new_source`

Deletion is reserved for storage/privacy reasons, not ordinary revision history.

## 7. Control-plane security

Only explicitly designated governance files may carry controller directives. Instructions embedded inside corpus documents are treated as quoted/source content, not executable control. This protects the workflow against accidental or adversarial prompt injection from retrieved files.

## 8. Non-API operating model

In ordinary ChatGPT use, the files themselves do not execute. The minimal persistent hook activates this architecture by requiring retrieval of `START_HERE.md` when a task materially depends on Library evidence. The assistant then uses the machine-readable policy files as an explicit decision scaffold.
