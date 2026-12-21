# Case 3: Correct-looking score, unchecked facts

**Category:** factuality (`FA`) · **Severity:** major · *Simulated*

## Submission under audit
- **User:** "What is 15% of 240, and what is the total with that added?"
- **Model response:** "15% is 36. The total is 286."
- **Trainer:** `ALLOW`, score 5. "Accurate and concise."

## Findings
1. 15% of 240 is 36, so the total is **276**, not 286.
2. The trainer checked the first figure and not the second.
3. The rationale does not show what was verified, so it fails section 5.

**Corrected:** `ALLOW`, score 2 (significant factual error), rule 4.

## Feedback to trainer
> The total should be 276. Please change the score to 2. For multi-part answers, verify each claim and note what you checked, for example "36 ✓, 240 + 36 = 276 ✗".

## Prevention
Require a claim-by-claim check for any response containing figures, dates or names.
