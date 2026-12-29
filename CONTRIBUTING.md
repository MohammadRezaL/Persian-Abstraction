# Contributing to ANLP

Contributions to documentation, validation tools, dataset quality, and reproducible research examples are welcome.

## Reporting issues

Open a repository issue with the release version, affected record ID(s), issue type, and sufficient evidence to reproduce it. Avoid copying full abstracts or personal details into public issues unnecessarily. For rights or privacy concerns, use the maintainer's designated private contact when available.

## Data corrections or additions

- Explain the provenance and proposed correction. Do not alter source abstract text silently.
- Provide evidence of permission for any newly contributed source text, metadata, or generated variants.
- Use the existing schema, topic labels, and class labels. Keep unique IDs and complete matched triplets.
- Check exact and normalized duplicate abstracts across all model cohorts. Preserve class balance and document changes.
- Regenerate CSV, JSON, Excel, summary statistics, and checksums from the same corrected records. Update the report or note why the report is no longer current.
- Avoid introducing personally identifying metadata beyond what is necessary and authorized.

## Code and documentation

Keep changes focused and readable. Prefer reproducible scripts with a clear usage example. Run the validation script; include relevant tests for new functionality and document changes to assumptions or output.

A pull request should describe what changed, why, validation results, and any remaining limitations. The maintainer reviews changes before merging.

Review the repository license notices and dataset usage guidelines before submitting any contribution.
