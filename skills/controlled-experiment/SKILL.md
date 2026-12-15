---
name: controlled-experiment
description: Design, run and interpret controlled experiments, performance measurements or ablations. Use when the deliverable is a defensible comparison or a decision based on measurements.
---

# Run a comparison someone else can challenge

## Before spending compute

Write down the question, intervention, comparator, primary metric and direction, unit of replication, smallest useful effect and decision rule. Identify what could give a convincing but false result. Choose a budget, stop conditions and treatment of failures before looking at outcomes. Honor the user's scope. A request for a design alone authorizes no runs.

For consequential predictions, use `research-predictions` before seeing outcomes. Reopen the matching private entry at review and append the evidence, including null or inconclusive results. Keep the experimental record separate.

Fix the evaluation protocol and inputs. Keep exploratory tuning separate from confirmation. If approaches require different tuning, name the comparison being made and account for the resources each received.

## Make the work reproducible

- Freeze a known-good state and isolate mutable outputs. Start alternatives from shared preparation. A clean worktree helps isolate source but may still share caches, editable installs and data. Check the paths actually loaded inside the running process.
- Record the measured revision and the baseline run ID separately. A Git parent identifies implementation ancestry. A comparison may use a different branch, checkpoint or budget. If dirty, preserve the relevant patch and untracked inputs privately or explain what cannot be reproduced.
- Save the resolved config, command, environment, input versions or digests, hardware, seeds, outputs and failures. Keep sensitive data and large artifacts in approved project storage. Never print a full environment or credentials into a run record.
- Start with a short sanity run. Check units, output ranges and the intervention's actual effect. Use a known positive or negative control where useful. A flag can parse without affecting execution.

## Measure the right thing

**Benchmarks.** Define the timed boundary. Account for compilation, synchronization, data movement, warm-up and cache state. Measure cold starts separately when relevant. Interleave or randomize blocks on comparable hardware. For a small effect, repeat the baseline around the candidate. If baseline drift is comparable to the reported gain, label it unresolved. Report raw units, relative change and variability. Check output equivalence.

**Learning.** Match the budget relevant to the claim. Environment steps, optimizer updates, compute, tuning cost and wall time answer different questions. Freeze evaluation tasks, checkpoint selection and termination criteria. Pair conditions where the pairing is meaningful. Treat independent training runs as replicates for claims about training. More episodes from one checkpoint improve its evaluation precision but do not estimate training variability. Show per-run outcomes, failures and uncertainty appropriate to the design. A single seed can establish feasibility.

**Physical systems.** Record calibration, initial conditions, units, wear, temperature, battery state or other relevant drift. Balance order when possible. Separate simulator results from hardware evidence. Preserve the established operating limits and scope.

## Follow through

Monitor authorized jobs to a terminal outcome when the environment allows. Check useful progress and artifacts, not just process existence. Diagnose recoverable failures before retrying. Preserve the original failed attempt and bound retries. Stop when the agreed budget or invalidation criterion is reached. If disconnected, record the job ID and last observed state without claiming ongoing monitoring.

Append a short result with the comparison, raw values, uncertainty, exceptions and decision. Link the evidence. Preserve null results, reversals and abandoned alternatives. Mark corrections with a new entry pointing to the old one. Report an observed mechanism as causal only when the design supports that inference.

## Minimal record

```text
Run ID / measured revision / patch:
Compared with run ID / baseline revision:
Question / metric / useful threshold:
Fixed inputs / changed variable / unit of replication:
Command / resolved config / environment / resource budget:
Observed values / failures / spread / cost:
Evidence paths / limitations / decision / next check:
```
