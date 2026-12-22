"""Replay two fictional eligibility policies against the same cohort."""
import argparse
import csv
import json
from collections import Counter
from pathlib import Path


def policy(path):
    rules = json.loads(Path(path).read_text())
    if set(rules) != {"min_score", "max_debt_pct"} or any(
        type(v) is not int for v in rules.values()
    ) or not (300 <= rules["min_score"] <= 850 and 0 <= rules["max_debt_pct"] <= 100):
        raise ValueError("Expected a score of 300–850 and debt limit of 0–100")
    return rules


def decide(row, rules):
    score, income, debt = (int(row[k]) for k in ("score", "income", "debt"))
    if income <= 0 or debt < 0 or not 300 <= score <= 850:
        raise ValueError(f"Invalid application {row['id']}")
    reasons = []
    if score < rules["min_score"]:
        reasons.append("score")
    if debt * 100 > income * rules["max_debt_pct"]:
        reasons.append("debt")
    return "+".join(reasons) or "pass"


def replay(rows, old, new):
    seen = set()
    for row in rows:
        key = row["id"].strip()
        if not key or key in seen:
            raise ValueError(f"Missing or duplicate ID {key}")
        seen.add(key)
        before, after = decide(row, old), decide(row, new)
        yield key, before, after


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--candidate", default="candidate.json")
    parser.add_argument("--input", default="applications.csv")
    args = parser.parse_args()
    with open(args.input) as source:
        results = list(replay(csv.DictReader(source), policy("current.json"), policy(args.candidate)))
    counts = Counter((a == "pass", b == "pass") for _, a, b in results)
    print(f"{len(results)} applications | gained {counts[False, True]} | lost {counts[True, False]}")
    for key, a, b in results:
        if a != b:
            print(f"{key}: {a} -> {b}")
