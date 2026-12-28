# Data dictionary

Each row is one Persian abstract. The matched triplet key is the part of `ID` before the final hyphen.

| Field | Description |
|---|---|
| `ID` | Unique record ID; terminal H/AIG/AIH encodes class. |
| `Topic` | Agriculture, AI, Economy, Medical, or Psychology. |
| `sample_id` | Source sample identifier; not necessarily globally unique. |
| `abstract_fa` | Persian abstract text; use as classifier input. |
| `article_title` | Source article title; metadata only. |
| `authors` | Source author information as supplied. |
| `publication_year` | Source year; calendar conventions and value types vary. |
| `research_field` | Finer-grained research field, as supplied. |
| `source_pdf` | Source PDF filename; provenance aid, not a feature. |
| `generation_model` | Project-supplied model-family cohort identifier; human rows are associated with that cohort. |
| `version_label` | Target class: Human, AI_Generated, AI_Humanized. |
| `Journal Name` | Journal name when available. |
| `Conference or University Name` | Conference or university name when available. |

Missing metadata values may be null or conventional missing-value markers; CSV empty cells represent JSON nulls or empty strings. Do not normalize the released text in place.
