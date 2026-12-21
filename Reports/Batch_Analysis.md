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


## 1. Label Agreement with Gold: 44/48 (91.7%)

There were four trainers, two weeks each, and six items per trainer per week.

Therefore:

$$
4 \times 2 \times 6 = 48 \text{ items}
$$

The total label errors were:

$$
0+0+3+1+0+0+0+0=4
$$

Therefore, correct labels:

$$
48-4=44
$$

Label agreement:

$$
\frac{44}{48}\times100=91.67\%
$$

**Result: 91.7% label agreement with the gold-standard labels.**

This means 44 out of 48 trainer classifications agreed with the gold-standard labels, while four did not.

---

## 2. Mean Score Bias Analysis

Mean score bias measures whether a trainer systematically assigns scores above or below the gold-standard scores.

### Formula

$$
\text{Mean Bias}=
\frac{\sum(\text{Trainer Score}-\text{Gold Score})}{N}
$$

Where:

- Trainer Score = score assigned by the trainer.
- Gold Score = correct/reference score.
- N = number of items assessed (6).

### Example: TR-01, Week 2

Suppose the six score differences were:

| Item | Trainer score | Gold score | Difference |
|---|---:|---:|---:|
| 1 | 4 | 4 | 0 |
| 2 | 3 | 4 | -1 |
| 3 | 4 | 4 | 0 |
| 4 | 5 | 5 | 0 |
| 5 | 3 | 3 | 0 |
| 6 | 4 | 4 | 0 |
| **Total** | | | **-1** |

Then:

$$
\frac{-1}{6}=-0.1667\approx-0.17
$$

This means TR-01 scored slightly below the gold standard on average during Week 2.

### Mean Bias Calculations by Trainer and Week

The following calculations show how the reported mean bias translates into the total score difference across six assessed items.

#### TR-01

**Week 1: Mean bias = +0.00**

$$
\frac{0}{6}=0.00
$$

Total score difference:

$$
0.00\times6=0
$$

Interpretation: No average scoring bias.

**Week 2: Mean bias = -0.17**

$$
\frac{-1}{6}=-0.1667\approx-0.17
$$

Total score difference:

$$
-0.17\times6\approx-1.02
$$

The underlying total difference is approximately -1 point, subject to rounding.

Interpretation: Slight under-scoring relative to the gold standard.

#### TR-02

**Week 1: Mean bias = -0.50**

$$
\frac{-3}{6}=-0.50
$$

Total score difference:

$$
-0.50\times6=-3
$$

Interpretation: The trainer scored three points below the combined gold-standard scores across six items, on average.

**Week 2: Mean bias = -0.17**

$$
\frac{-1}{6}=-0.1667\approx-0.17
$$

Total score difference:

$$
-0.17\times6\approx-1.02
$$

Interpretation: Slight under-scoring relative to the gold standard.

#### TR-03

**Week 1: Mean bias = +0.00**

$$
\frac{0}{6}=0.00
$$

Total score difference:

$$
0.00\times6=0
$$

Interpretation: No average scoring bias.

**Week 2: Mean bias = +0.67**

$$
\frac{4}{6}=0.6667\approx+0.67
$$

Total score difference:

$$
0.67\times6\approx4.02
$$

The underlying total difference is approximately +4 points, subject to rounding.

Interpretation: The trainer scored above the gold standard, indicating over-scoring.

#### TR-04

**Week 1: Mean bias = +0.00**

$$
\frac{0}{6}=0.00
$$

Total score difference:

$$
0.00\times6=0
$$

Interpretation: No average scoring bias.

**Week 2: Mean bias = +0.00**

$$
\frac{0}{6}=0.00
$$

Total score difference:

$$
0.00\times6=0
$$

Interpretation: No average scoring bias.

### Summary of Mean Bias Calculations

| Trainer | Week | Mean Bias | Approx. Total Score Difference | Interpretation |
|---|---:|---:|---:|---|
| TR-01 | 1 | +0.00 | 0 | No average bias |
| TR-01 | 2 | -0.17 | -1 | Slight under-scoring |
| TR-02 | 1 | -0.50 | -3 | Under-scoring |
| TR-02 | 2 | -0.17 | -1 | Slight under-scoring |
| TR-03 | 1 | +0.00 | 0 | No average bias |
| TR-03 | 2 | +0.67 | +4 | Over-scoring |
| TR-04 | 1 | +0.00 | 0 | No average bias |
| TR-04 | 2 | +0.00 | 0 | No average bias |

*Note: The total score differences are reconstructed from the reported mean biases and six items per group. The original item-level trainer and gold scores would be required to verify the exact differences.*

### Interpretation of Mean Bias

- **Positive bias (+):** The trainer tends to assign scores higher than the gold standard.
- **Negative bias (-):** The trainer tends to assign scores lower than the gold standard.
- **Zero bias (0):** The average difference between trainer scores and gold-standard scores is zero.

A zero mean bias does not necessarily indicate perfect scoring. Individual over-scoring and under-scoring can cancel each other out.

---

## 3. Overall Quality Assurance Interpretation

The results reveal three distinct dimensions of trainer quality:

1. **Classification accuracy:** Whether trainer labels agree with the gold-standard labels.
2. **Scoring calibration:** Whether trainer scores align with the gold-standard scores.
3. **Rationale quality:** Whether explanations are sufficiently clear, relevant, and evidence-based.

The results suggest:

- **TR-01:** Consistent labelling, with a small downward scoring tendency in Week 2.
- **TR-02:** Requires intervention on classification accuracy, particularly Week 1, which recorded three label errors out of six items.
- **TR-03:** Classification is consistent, but the positive scoring bias in Week 2 warrants calibration.
- **TR-04:** Classification and average scores appear stable, but rationale quality requires attention.

These findings can inform targeted trainer feedback, calibration sessions, and ongoing quality monitoring.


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
