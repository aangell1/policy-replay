# Policy Replay

Can a policy change leave approval volume unchanged while affecting individual applicants? Replay two fictional rules against six synthetic applications to find out.

## Run with Python 3.10+

```sh
python3 replay.py
python3 -m unittest -v
```

The candidate lowers the score floor from 680 to 660 and tightens the debt ceiling from 40% to 35%. Both versions accept two applications. A01 loses eligibility and A02 gains it. A06 stays ineligible but the reason changes from score to debt. A simple comparison of totals misses all three changes.

## Experiment

Change max_debt_pct in candidate.json to 40 and rerun. A01 should keep its approval. Use `--candidate file.json` or `--input file.csv` to supply other fixtures. Each row needs a unique ID, integer score (300–850), positive monthly income and nonnegative monthly debt payments in the same integer units. Equality passes both thresholds. Cross multiplication avoids rounding a borderline ratio.

This is a rule regression exercise with invented thresholds. It cannot estimate defaults or validate real lending decisions.
