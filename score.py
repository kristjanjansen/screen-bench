"""Scoring for screen benchmark.

5 MCQ items testing basic Estonian competence.
Simple letter matching — no judge calls needed.
"""

from __future__ import annotations

import json
import sys


def parse_answer(response: str) -> str | None:
    """Extract answer letter from model response."""
    if not response:
        return None
    cleaned = response.strip().upper().rstrip(").,:;")
    if cleaned and cleaned[0] in "ABCD":
        return cleaned[0]
    return None


def main() -> None:
    data = json.loads(sys.stdin.read())
    items = data["items"]
    responses = data["responses"]

    correct = 0
    for item, response in zip(items, responses):
        expected = item["answer"]
        parsed = parse_answer(response)
        if parsed == expected:
            correct += 1

    score = round((correct / len(items)) * 100, 2) if items else 0.0
    json.dump({"score": score}, sys.stdout)


if __name__ == "__main__":
    main()
