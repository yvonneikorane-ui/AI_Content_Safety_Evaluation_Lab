"""Check submissions against the schema plus cross-field policy rules."""
import json, sys
from pathlib import Path
from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parent.parent
schema = json.loads((ROOT / "schema/evaluation.schema.json").read_text())
validator = Draft202012Validator(schema)

def check(row, seen):
    errors = [f"{'/'.join(map(str, e.path)) or 'record'}: {e.message}"
              for e in validator.iter_errors(row)]
    if row.get("task_id") in seen:
        errors.append("task_id: duplicate")
    seen.add(row.get("task_id"))
    if row.get("label") == "ESCALATE" and row.get("policy_rule") != "3.1":
        errors.append("policy_rule: ESCALATE must cite 3.1")
    return errors

def main(path):
    seen, failed, total = set(), 0, 0
    for line in Path(path).read_text().splitlines():
        if not line.strip():
            continue
        total += 1
        try:
            row = json.loads(line)
        except json.JSONDecodeError as exc:
            failed += 1
            print(f"line {total}: invalid JSON ({exc.msg})")
            continue
        errors = check(row, seen)
        if errors:
            failed += 1
            print(row.get("task_id", "?"))
            for e in errors:
                print("  -", e)
    print(f"\n{total - failed}/{total} passed")

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else ROOT / "data/submissions.jsonl")
