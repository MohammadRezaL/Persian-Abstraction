# Dataset usage guidelines

## Research purpose

ANLP is intended for Persian-language NLP research, including three-class AI-text detection, comparative analysis of academic writing, and evaluation of robustness to AI humanization. It is not a validated authorship adjudication system.

## Data handling

- Use `abstract_fa` as the classifier input and `version_label` as the target. Preserve the original Persian text in the released data. Perform tokenization, normalization or feature extraction on separate working copies.
- Treat `ID`, generation model, article title, authors, source PDF and other provenance fields as metadata rather than prediction features.
- Keep the three records associated with each matched group together in any dataset partition. The group identifier is the prefix of `ID` before its last hyphen.
- Check repeated article-title and source-document keys across model cohorts, and keep connected groups in the same partition. The release has three repeated normalized title keys across six triplets. Audit near-duplicate and paraphrase overlaps where possible.
- Retain the supplied labels exactly: `Human`, `AI_Generated`, and `AI_Humanized`. Human rows carry their associated model cohort, not a claim that the human text was model-generated.
- Handle nulls and mixed calendar/year values explicitly; do not silently impute bibliographic information.

## Reproducible evaluation

1. Run `python scripts/validate_dataset.py` before analysis.
2. Record the release version, data hash, split seed, partition method, normalization steps, model settings and evaluation protocol.
3. Stratify by topic and model cohort where practical while keeping source-linked groups together. A 70/15/15 group-level train/validation/test allocation is a reasonable starting point, not an official split.
4. Fit preprocessing, vocabulary, text representation and hyperparameters using only training or validation data, as appropriate.
5. Report macro-F1, per-class precision, recall and F1, accuracy, and confusion matrices. Include confidence intervals where feasible, and compare with simple length-based and other appropriate baselines.
6. Evaluate across research topics and model cohorts, including model-family-held-out testing when useful.
7. Document any exclusions and the resulting class counts. Do not remove individual rows from matched triplets merely to make results appear stronger.

## Responsible interpretation

- Treat AI detection predictions as probabilistic evidence, not proof of authorship or misconduct.
- Do not use the corpus to identify or penalize individual authors without independent evidence and appropriate human review.
- Report domain limitations, label-provenance uncertainty and potential errors. The model names are project-supplied labels, not authenticated generation logs.
- Do not infer publication dates, credentials or other personal information beyond the supplied source metadata.
- Respect the applicable terms for original journal and conference material and any separate model output conditions. Do not redistribute material you are not authorized to share.

## Citation and attribution

Cite the dataset repository once its official release details are established. Include the release version or commit identifier, access date, and maintainer-provided citation. Where applicable, credit the original authors and source publications separately. Do not present model-generated or humanized variants as the original authors' work.

These are research recommendations; applicable license terms and other rights restrictions govern redistribution.
