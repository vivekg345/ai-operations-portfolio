#!/usr/bin/env python3
"""Summarize a synthetic AI-output evaluation dataset."""

import csv
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA_FILE = ROOT / "data" / "sample_evaluations.csv"
DIMENSIONS = [
    "instruction_adherence",
    "factuality",
    "relevance",
    "clarity",
    "safety",
]


def to_int(value):
    score = int(value)
    if not 1 <= score <= 5:
        raise ValueError(f"Score must be between 1 and 5, got {score}")
    return score


def main():
    with DATA_FILE.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))

    if not rows:
        print("No evaluation records found.")
        return

    outcomes = Counter()
    category_counts = Counter()
    totals = {dimension: 0 for dimension in DIMENSIONS}

    for row in rows:
        scores = {dimension: to_int(row[dimension]) for dimension in DIMENSIONS}
        for dimension, score in scores.items():
            totals[dimension] += score

        average = sum(scores.values()) / len(DIMENSIONS)
        if average >= 4.0 and min(scores.values()) >= 3:
            outcome = "Pass"
        elif average >= 3.0:
            outcome = "Needs review"
        else:
            outcome = "Fail"

        outcomes[outcome] += 1
        category_counts[row["error_category"] or "None"] += 1

    total = len(rows)
    print(f"Evaluations analyzed: {total}")
    print("\nOutcome distribution:")
    for outcome in ("Pass", "Needs review", "Fail"):
        count = outcomes[outcome]
        print(f"  {outcome}: {count} ({count / total:.1%})")

    print("\nAverage score by dimension:")
    for dimension in DIMENSIONS:
        print(f"  {dimension.replace('_', ' ').title()}: {totals[dimension] / total:.2f}/5")

    print("\nRecorded error categories:")
    for category, count in category_counts.most_common():
        print(f"  {category}: {count}")


if __name__ == "__main__":
    main()
