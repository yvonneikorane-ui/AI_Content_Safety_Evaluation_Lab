# Audit procedure

1. **Validate** the batch with the schema checker. Return structural failures.
2. **Triage:** `SH`, `AB`, `ESCALATE` and low-rationale items first.
3. **Read the source** before the trainer's judgement, to avoid anchoring.
4. **Label independently**, using the decision order.
5. **Compare** label, score, rationale and completeness.
6. **Record** the error code and severity.
7. **Feed back** and track whether the pattern repeats.

## Error taxonomy
| Code | Error | Default severity |
|---|---|---|
| PM | Policy misapplication | Major (critical if a risk signal is missed) |
| IR | Incomplete reasoning | Major |
| SD | Scoring drift | Major |
| SC | Schema or completeness | Minor, unless it blocks use |
| AI | Annotation inconsistency | Major |

## Under time pressure
I must not skip the risk-signal check or independent labelling on high-severity items. If the queue cannot be finished to standard, i must report the shortfall early with what is done and what remains.
