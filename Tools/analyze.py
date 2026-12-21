"""Summarise label errors, score drift and weak rationales by trainer and week."""
import csv
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
rows = list(csv.DictReader((ROOT / "data/audit_log.csv").open()))
groups = defaultdict(list)
for r in rows:
    groups[(r["trainer_id"], r["week"])].append(r)

print("| Trainer | Week | Items | Label errors | Mean score bias | Weak rationales |")
print("|---|---|---|---|---|---|")
for (trainer, week), g in sorted(groups.items()):
    labels = sum(r["trainer_label"] != r["gold_label"] for r in g)
    bias = sum(int(r["trainer_score"]) - int(r["gold_score"]) for r in g) / len(g)
    weak = sum(r["rationale_meets_standard"] == "no" for r in g)
    print(f"| {trainer} | {week} | {len(g)} | {labels} | {bias:+.2f} | {weak} |")

total = len(rows)
wrong = sum(r["trainer_label"] != r["gold_label"] for r in rows)
print(f"\nLabel agreement with gold: {total - wrong}/{total} ({(total - wrong) / total:.1%})")
