# ANLP: Persian AI Abstract Dataset

A research dataset of Persian-language academic abstracts for studying human-written, AI-generated, and AI-humanized text. The release contains matched triplets across five research topics and three model-family cohorts.

## Dataset at a glance

| Metric | Value |
|---|---:|
| Abstracts | 4,872 |
| Matched triplets | 1,624 |
| Classes | 3 |
| Topics | 5 |
| Model-family cohorts | 3 |
| Fields | 13 |
| Exact normalized-text duplicates | 0 |

| Class (`version_label`) | Records |
|---|---:|
| Human | 1,624 |
| AI_Generated | 1,624 |
| AI_Humanized | 1,624 |

| Topic | Records |
|---|---:|
| Agriculture | 1,002 |
| AI | 996 |
| Economy | 819 |
| Medical | 1,056 |
| Psychology | 999 |

![Record distribution by topic and model cohort](figures/topic_model.png)

## Model provenance

| Project-supplied label | Records (all three classes) |
|---|---:|
| OpenAI GPT-6.3-Astra, GPT-6.2-Sol, GPT-6.1-Terra, GPT-6-Luna | 1,614 |
| Gemini Neon | 1,593 |
| DeepSeek V4 | 1,665 |

Model labels are supplied by the dataset project and are not independently authenticated model-version claims. The OpenAI label combines multiple names rather than assigning a specific submodel to each record. For human records, the model label denotes the associated cohort, not authorship.

## Files

- [CSV (UTF-8 with BOM)](data/Persian_AI_Abstract_Dataset_All_Models_Deduplicated.csv): recommended for tabular ML workflows.
- [JSON (UTF-8)](data/Persian_AI_Abstract_Dataset_All_Models_Deduplicated.json): array of records; preserves nulls and original mixed value types.
- [Excel](data/Persian_AI_Abstract_Dataset_All_Models_Deduplicated.xlsx): spreadsheet format for manual inspection.
- [Full dataset report](docs/Persian_AI_Abstract_Dataset_Full_Report.pdf): nine pages of charts, statistics, methodology, and quality checks. Private Drive hyperlinks have been removed from this repository copy.
- [Data dictionary](docs/data_dictionary.md)
- [Machine-readable statistics](docs/dataset_statistics.json)
- [Validation script](scripts/validate_dataset.py)
- [File checksums](SHA256SUMS.txt)

All three data formats contain the same 4,872 records. The Persian abstract text is preserved as supplied in the deduplicated release.

## Quick start

Python 3, using only the standard library:

```python
import csv
from pathlib import Path

path = Path("data/Persian_AI_Abstract_Dataset_All_Models_Deduplicated.csv")
with path.open(encoding="utf-8-sig", newline="") as f:
    rows = list(csv.DictReader(f))

texts = [r["abstract_fa"] for r in rows]
labels = [r["version_label"] for r in rows]
groups = [r["ID"].rsplit("-", 1)[0] for r in rows]
```

Run the integrity checks from the repository root:

```bash
python scripts/validate_dataset.py
```

## Construction and integrity

1. Combine the cleaned ChatGPT, Gemini, and DeepSeek cohorts.
2. Harmonize metadata fields and retain complete triplets: one original human abstract, one AI-generated abstract, and one AI-humanized abstract.
3. Detect text duplicates across the combined corpus, using both the unmodified text and a normalized key.
4. Remove conflicting matched groups rather than single rows, preserving class balance.
5. Export the deduplicated data to CSV, JSON, and Excel.

Matching uses Unicode NFKC, case folding, common Arabic/Persian letter mappings, normalization of decimal digits, and letters/numbers only. This is **exact normalized matching**, not a semantic or paraphrase deduplication guarantee. Text normalization is used only for the duplicate check, not to rewrite the released abstracts.

![Word count distributions](figures/word_distribution.png)

## Intended research use

The dataset supports Persian AI-text detection, comparative analysis of academic writing, and evaluation of robustness to AI humanization. For classifier training, use `abstract_fa` as input and `version_label` as the target.

Split at the **matched-group and source-article level**, never randomly by individual records. Three normalized article-title keys repeat across six triplets, including two keys spanning model families. Keep connected source/title groups in one partition and inspect for semantic near-duplicates before evaluation. Avoid ID, model labels, source metadata, and other label-leaking features in model input. Report macro-F1 and per-class metrics, and consider topic- and model-family-held-out testing. No benchmark or official split is supplied.

## Limitations

- Labels reflect the project preparation process, not independently verified authorship or generation logs.
- The model names are project-supplied, and no independent model-version validation is claimed.
- Some bibliographic metadata is missing, and publication years mix apparent Solar Hijri and Gregorian formats.
- The corpus is limited to five academic topics; generalization beyond these domains is untested.
- Exact normalized-text uniqueness does not rule out near-duplicates or repeated source articles.

## Rights and citation

This package is prepared for the dataset maintainer's review. **No redistribution license is asserted.** Before public release, confirm the applicable rights and permissions for the original academic abstracts, generated variants, metadata, and any source material; select and add an appropriate license only after that review. The presence of data in this package does not establish permission to redistribute it publicly.

For citations, use the dataset's final official repository URL, release/version, date and confirmed maintainer or author list once established. No DOI or author attribution is invented here.
