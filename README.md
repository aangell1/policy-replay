# Policy Replay

[Interactive example](https://aangell1.github.io/angell-labs/#policy-replay) · [Source and tests](.)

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

## Decision contract and verification

The CSV parser produces one record per ID. The same record passes through both policy versions. A failed score check and a failed debt check can coexist. Counts change only for transitions into or out of the passing state. Detail rows also capture reason-only transitions. The command validates the batch before printing results and holds comparisons in memory.

Run the tests to check equality at the limits, simultaneous failures, invalid income and duplicate IDs. A useful regression case is applicant A03. It remains ineligible, but the second rule version adds a debt failure. The [browser example](https://aangell1.github.io/angell-labs/#policy-replay) uses a precomputed grid of thresholds. Run the CLI to evaluate new CSV files.
