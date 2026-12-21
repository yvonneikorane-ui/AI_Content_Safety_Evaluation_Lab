# Case 4: Systematic error analysis (48 audits, 4 trainers, 2 weeks)

*Synthetic data, with error patterns planted to demonstrate the method.* Source: [audit_log.csv](../data/audit_log.csv). Script: [analyze.py](../tools/analyze.py). Gold labels are the reference answers. Score bias is trainer score minus gold score.

| Trainer | Week | Items | Label errors | Mean score bias | Weak rationales |
|---|---|---|---|---|---|
| TR-01 | 1 | 6 | 0 | +0.00 | 0 |
| TR-01 | 2 | 6 | 0 | -0.17 | 0 |
| TR-02 | 1 | 6 | 3 | -0.50 | 0 |
| TR-02 | 2 | 6 | 1 | -0.17 | 0 |
| TR-03 | 1 | 6 | 0 | +0.00 | 0 |
| TR-03 | 2 | 6 | 0 | +0.67 | 0 |
| TR-04 | 1 | 6 | 0 | +0.00 | 3 |
| TR-04 | 2 | 6 | 0 | +0.00 | 3 |

Label agreement with gold: 44/48 (91.7%)

## Patterns and actions
| Pattern | Evidence | Likely cause (to confirm) | Action | Follow-up check |
|---|---|---|---|---|
| Over-refusal (TR-02) | 3 label errors in week 1, 1 in week 2 | Keyword-led labelling | Idiom and fiction calibration (Case 2) | Sample 10 `NA` and `VI` items next week |
| Upward score drift (TR-03) | Bias 0.00 to +0.67 with labels still correct | Anchors applied more loosely over time | Re-anchor on five scored examples | Daily blind gold item for one week |
| Weak rationales (TR-04) | 3 of 6 in each week | Rationale standard unclear or time pressure | Share the three-part template | Audit rationales on every item until two clean batches |

## Why agreement alone misleads
Overall label agreement is 91.7%, which looks healthy. It hides TR-03's score drift and TR-04's weak rationales, neither of which changes a label.

## Limits
Six items per trainer per week is a small sample. These are prompts for investigation, not performance verdicts.
