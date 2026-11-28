# Uriel Library Governance

Uriel Library Governance (ULG) is a file-native template for evaluating provenance, source authority, freshness, conflicts, and answer admissibility in persistent LLM workspaces. The accompanying File-Native Epistemic Governance (FNEG) technical report describes the specification and an exploratory deployment study.

| Release | Contents |
| --- | --- |
| [ULG v0.1.1](https://github.com/nousentllc/Uriel-Library-Governance/releases/tag/ulg-v0.1.1) | Sanitized template, schemas, validation scripts, examples, and deployment guidance |
| [FNEG v1.0.1](https://github.com/nousentllc/Uriel-Library-Governance/releases/tag/fneg-v1.0.1) | Archival PDF, LaTeX source bundle, public reproducibility supplement, public ULG template, release validation, and checksums |

FNEG specification 1.0 is documented in technical report v1.0.1. The study used the retained private ULG v0.1.0 artifact. The installable release is the sanitized ULG v0.1.1 template. The study and literature horizon is August 31, 2026. The November 28, 2026 editorial release preserves the historical evidence and reports a prospective controlled protocol. The exploratory pilot supports deployment feasibility and preliminary behavioral conformance.

## Install ULG v0.1.1

1. Download the ZIP and `SHA256SUMS.txt` from the ULG release. Verify the checksum and extract the archive into a staging directory.
2. From the directory containing `_GOVERNANCE`, install the validator dependencies and check the pristine template.

   ```sh
   python3 -m venv .venv
   . .venv/bin/activate
   python -m pip install -r _GOVERNANCE/requirements.txt
   python _GOVERNANCE/scripts/validate_package.py
   ```

3. Copy `_GOVERNANCE` to the root of the target Library. Preserve its subdirectories. Adapt the route and folder registry to the local corpus, then add the text of `prompts/MINIMAL_INSTRUCTION_HOOK.md` to the appropriate persistent instruction layer.
4. Materialize the installed tree and run the structural validator from the original template.

   ```sh
   python _GOVERNANCE/scripts/post_install_validate.py --installed-tree /path/to/installed/_GOVERNANCE
   ```

See the [implementation guide](_GOVERNANCE/docs/IMPLEMENTATION_GUIDE.md), [reproducibility instructions](REPRODUCIBILITY.md), and [security disclosures](SECURITY.md).

## Citation and rights

Cite the [published FNEG technical report](https://doi.org/10.5281/zenodo.24575397) for the specification or study. The [FNEG GitHub release](https://github.com/nousentllc/Uriel-Library-Governance/releases/tag/fneg-v1.0.1) holds the expanded six-file archival package. Use the [ULG v0.1.1 tag](https://github.com/nousentllc/Uriel-Library-Governance/releases/tag/ulg-v0.1.1) to identify the software template. See the [citation metadata](CITATION.cff).

ULG code, schemas, and executable configuration are MIT licensed. The manuscript, original figures, and author-owned explanatory material are CC BY 4.0. The release archives carry the applicable data and third-party notices. See [license scope](LICENSE.md).
