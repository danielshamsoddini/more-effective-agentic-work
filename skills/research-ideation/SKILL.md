---
name: research-ideation
description: Generate and discriminate original scientific directions, investigate surprising observations or turn a field assumption into a testable paper idea. Use for open research exploration.
---

# Find a question worth answering

Start with a capability, unexplained observation or disagreement. Identify what an expert currently expects, why, and what finding would force a change of mind. Preserve the user's level of generality. Use supplied examples as constraints only when the user makes them constraints.

## Generate genuinely different explanations

Explore several mechanisms before ranking. Vary the underlying assumption, information available or cause of the effect. Spend little time on variants that make the same prediction.

- **Remove an assumption.** Which restriction is essential to the problem, and which survived from older benchmarks, sensors, theory or compute budgets? Predict what fails first if it is relaxed.
- **Follow an anomaly.** Inspect outliers, failed runs and reversals across regimes. Check leakage, measurement and selection first. Ask what else would be true if the surprising effect were real.
- **Transfer a mechanism.** Find a field that solves a structurally similar problem under different names. Map the variables, feedback and constraints. State exactly where the analogy could break.
- **Revisit an old negative result.** Identify what became possible, estimate how much the relevant constraint moved and explain why that might cross a threshold.
- **Change the explanation.** Could a simpler mechanism account for the apparent advance? A convincing boundary or counterexample can change practice even if it yields no new algorithm.

## Select for insight

For the strongest ideas, give a causal hypothesis, closest rival, distinct observable predictions, cheapest separating test and a result that would kill or substantially narrow the idea. Include a fair simple baseline. With sources available, use `literature-map` to find the closest precedent before claiming a gap. Label unverified novelty, transfers and speculation.

Example — a method wins only when feedback is delayed. It might infer hidden state, or its output might simply be smoother. Compare with a matched smoothing baseline and independently vary predictability at fixed delay. A gain that vanishes with matched smoothing weakens the inference story. Explain what the other outcomes would imply.

## Recommend a direction

Rank by how much an answer would change understanding, strength of the evidence obtainable, cost and fit to available resources. State the best plausible paper claim, the incremental version if the bold claim fails, and what remains just engineering. Say which question to investigate first and why. Preserve a high-upside alternative if it rests on a different bet. Do not start experiments from a brainstorming request.
