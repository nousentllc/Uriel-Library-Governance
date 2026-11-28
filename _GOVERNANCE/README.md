# Uriel Library Governance v0.1.1 - Public Template

A file-native control plane for turning a persistent LLM Library into a governed evidence substrate rather than an undifferentiated retrieval pool.

## Core thesis

**Availability is not activation, and activation is not admissibility.** A document may exist, be retrieved, and still fail as evidence because it is stale, superseded, derivative, duplicated, outside scope, low-authority for the claim, or in unresolved conflict.

The lifecycle is:

`Corpus -> Route -> Requirements -> Retrieve -> Canonicalize -> Extract Evidence -> Adjudicate -> Admit -> Generate -> Verify -> Update`

## Minimal deployment

1. Copy `_GOVERNANCE` to the root of a persistent file Library.
2. Preserve the internal subdirectories.
3. Adapt `config/routing.yaml` and `state/folder_registry.json` to your corpus.
4. Put the paragraph from `prompts/MINIMAL_INSTRUCTION_HOOK.md` in the highest practical persistent instruction layer.
5. Run `scripts/validate_package.py` locally, then run `scripts/post_install_validate.py --installed-tree <materialized-tree>` after deployment where possible.
6. Treat manifests as snapshots, not permanent truth.

## Public-template status

This release contains generic examples and no account-specific file IDs. It is not a record of the author's live Library. The immutable v0.1.0 study artifact is distributed separately with the accompanying report.

## Key files

- `prompts/START_HERE.md`: conditional bootstrap.
- `config/governance.yaml`: global invariants and controller behavior.
- `config/routing.yaml`: domain routes (adapt before use).
- `config/authority.yaml`: claim-relative source authority.
- `config/freshness.yaml`: temporal validity.
- `config/risk.yaml`: risk thresholds.
- `config/sensitivity.yaml`: sensitivity and disclosure policy.
- `config/deployment.yaml`: namespace aliases and post-install requirements.
- `state/corpus_manifest.json`: sanitized example registry.
- `state/ledger_state.json`: explicit empty-ledger semantics.
- `scripts/validate_package.py`: package integrity validator.
- `scripts/post_install_validate.py`: source-to-installed-state comparison.

## Non-claims

The host does not execute YAML merely because it is stored. ULG is an inspectable decision scaffold unless a programmable runtime enforces it. It does not guarantee truth, prompt-injection resistance, access control, verified forgetting, or autonomous ledger mutation.

## Licensing

Code, schemas, and executable configuration are MIT licensed. Original explanatory documentation and example prose are CC BY 4.0. See the license files for boundaries.
