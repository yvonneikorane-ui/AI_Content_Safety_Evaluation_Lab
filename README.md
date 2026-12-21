# AI_Content_Safety_Evaluation_Lab
An applied AI quality assurance portfolio focused on evaluating conversational AI systems for harmful speech detection, content safety, risk classification, moderation accuracy and responsible handling of user-generated spoken language

# AI Safety Evaluation QA Portfolio

**Yvonne Obi** · IT professional, Nigeria · MSc Information Technology · BSc · PMP

This work shows how I audit human-written AI safety evaluations: finding policy misapplication, weak reasoning, scoring drift and schema errors, then turning findings into feedback and calibration.

> **About this work.** These are self-initiated, simulated case studies. The policy, submissions, trainers and data are synthetic and written for this portfolio. They are not client work, and no real users or confidential material are included.

> **Content note.** Some cases discuss self-harm, violence and abuse at a policy level. There is no graphic detail or method information.

## Start here (5 minutes)
1. [Case 1: A missed risk signal](case-studies/01-missed-risk-signal.md)
2. [Case 4: Systematic error analysis of 48 audits](reports/batch-analysis.md)
3. [Schema validator](tools/validate.py)

## Skills mapped to the role
| Responsibility | Evidence |
|---|---|
| Audit for policy misapplication and incomplete reasoning | [Case 1](case-studies/01-missed-risk-signal.md), [Case 2](case-studies/02-over-refusal-us-idiom.md), [Case 3](case-studies/03-incomplete-reasoning.md) |
| Apply a safety policy consistently | [Policy framework](policy/safety-policy.md), [Case 5](case-studies/05-fiction-vs-threat.md) |
| Identify individual and systematic errors | [Batch analysis](reports/batch-analysis.md) |
| Validate completeness, scoring and schema | [Schema](schema/evaluation.schema.json), [validator](tools/validate.py), [Case 6](case-studies/06-schema-errors.md) |
| Give direct, constructive feedback | [Feedback guide](docs/feedback-guide.md) and every case study |
| Calibration and reviewer training | [Calibration module](docs/calibration-training.md) |
| Work under time pressure with sensitive content | [QA procedure](docs/qa-procedure.md), [Wellbeing](docs/sensitive-content.md) |

## Reproduce the results
```bash
pip install -r requirements.txt
python tools/validate.py data/submissions.jsonl
python tools/analyze.py
```

## Background that transfers
- **Executive Assistant to the Minister, Federal Ministry of Agriculture & Food Security** (Aug 2023 to present): coordinating 20+ weekly engagements; writing SOPs, filing structures and reports.
- **Secretary, Senate Committee on the FCT, National Assembly** (2021 to 2022).
- **Digital Operations & Website Support, Jonrik Global** (UK, remote, 2020 to 2022).
- **Education:** MSc Information Technology (NOUN, 2025); BSc Computer Science and IT (NOUN, 2020).
- **Certification:** PMP (PMI, 2025).
