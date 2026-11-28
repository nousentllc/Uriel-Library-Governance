# Reproducibility

## Check release files

Download the linked assets from the release you want to verify. In the download directory, run the command against that release's checksum file.

```sh
sha256sum -c SHA256SUMS.txt
```

On macOS use `shasum -a 256 -c SHA256SUMS.txt`. The FNEG checksum file covers the five other assets in its release. The ULG checksum file covers the standalone template ZIP. GitHub's generated source archives are snapshots of the tagged tree.

## Inspect the historical FNEG study

Use the FNEG public reproducibility supplement for the E01–E04 prompts, public normalized outputs, human adjudication, environment record, and prospective protocol. Verify the supplement and source archives against their own `SHA256SUMS.txt` after extraction. Preserve the August 31, 2026 study and literature cutoff when interpreting the pilot. The private v0.1.0 archive is retained separately. The public v0.1.1 template provides the installable implementation.

For an independent LaTeX build, consult the FNEG source archive's README and work in a separate directory. It documents latexmk, pdfLaTeX, and Biber commands for both editions. Cite and verify the supplied archival PDF using its release checksum.

## Validate ULG

Run the pristine-package validator before adapting the template. It checks syntax, schemas, the internal manifest, file hashes, and declared empty-ledger state. Run the post-install validator on a materialized deployment to check its required structure. Its privacy scan can flag the literal detector strings bundled in the template. Inspect any added matches before distribution.

The exploratory pilot records deployment and preliminary behavioral observations. The matched governance-on/off experiment remains prospective.
