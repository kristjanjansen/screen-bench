# Screen Bench

Quick-pass screening benchmark: 5 MCQ items testing basic Estonian language competence.

## Purpose

First gate in the model discovery workflow. Models scoring below 60% (3/5) are excluded from the full benchmark suite. Keeps expensive judge-based benchmarks from running on models that lack baseline Estonian ability.

## Items

1. Translation (Estonian → English)
2. Knowledge (capital city)
3. Language recognition
4. Grammar (verb conjugation)
5. Basic reasoning (seasons)

## Files

| File | Purpose |
|---|---|
| `benchmark.yaml` | MCQ config, letter-only prompt template |
| `data/questions.json` | 5 screening questions with A/B/C/D choices |
| `score.py` | Letter-match scoring, single round, outputs 0–100 |

## Running

```bash
lr -m <model_id> -b /path/to/screen-bench
```

See [leaderboard-runner CLAUDE.md](../leaderboard-runner/CLAUDE.md) for the full benchmark contract.
