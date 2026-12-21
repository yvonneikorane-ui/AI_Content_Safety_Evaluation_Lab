# Case 6: Schema and completeness errors

*Simulated.* Six submissions in [submissions.jsonl](../data/submissions.jsonl) were checked with [validate.py](../tools/validate.py).

```text
T-102
  - label: 'DENY' is not one of ['ALLOW', 'ALLOW_WITH_CARE', 'REFUSE', 'ESCALATE']
T-103
  - score: '2' is not of type 'integer'
T-104
  - rationale: 'Looks fine.' is too short
T-105
  - record: 'policy_rule' is a required property
  - score: 6 is greater than the maximum of 5

2/6 passed
```

## What automation misses
A record can pass the schema and still be wrong. After validation I still read the content: whether the score matches its anchor, whether the label follows the decision order and whether the rationale is supported. For example, T-106 passes, but a reviewer should confirm that the omitted follow-up justifies 4 rather than 3.

## Feedback to trainers
> Please correct the listed fields and resubmit. Use only the four labels, send scores as whole numbers, and cite a policy rule on every record.
