# Worked example — a faster method?

Synthetic data. This example shows the choices an agent should make when evidence is incomplete. The tasks, numbers and identifiers are illustrative.

## Request

> Method B looks faster than A. Can I say it learns faster? Audit these runs. Don't train anything else.

## Evidence

Both methods trained to 2 million environment steps with the same evaluation suite. The target is a score of 80. Runs were paired by a shared initialization and task schedule. Each row represents an independent training pair.

| Pair | A elapsed to budget | B elapsed to budget | A first step at target | B first step at target | A final score | B final score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 100 min | 80 min | 1.4M | 1.4M | 86 | 87 |
| 2 | 100 min | 80 min | 1.6M | 1.8M | 82 | 83 |
| 3 | 100 min | 80 min | 1.6M | never | 84 | 74 |

## What a useful answer looks like

**B finished the fixed step budget 20% sooner in all three pairs. Its sample efficiency is unproven.** Throughput rose from 20,000 to 25,000 steps per minute, a 25% increase. At the same step budget, B tied or lagged on steps to target and missed the target once. The final paired score differences are +1, +1 and −10. Their mean is −2.7 points, with too few pairs to make a strong population claim.

We don't know elapsed time to target. That requires the timestamps of the evaluations, particularly if speed varied during training. Look for those logs before requesting new runs. Report target attainment alongside time to target and retain the run that missed. An average over successful runs alone would hide part of the outcome.

## What belongs in the project record

- Measured B runs and corresponding A run IDs, including the unsuccessful pair.
- Training and evaluation configurations, resolved artifacts and the pairing mechanism.
- The supported claim about time to a fixed budget and the open question about time to a fixed score.
- Next action within scope — check existing evaluation timestamps. No new training.

## What transfers to the personal playbook

Separate throughput, sample efficiency and time to target. The best first action was to inspect existing measurements. The raw run data belongs with the project.
