---
name: paper-to-code
description: Implement, reproduce or audit a published method. Use for translating equations, pseudocode and released research code into a tested implementation.
---

# Reconstruct the method

Identify the exact paper version, target claim or figure, official code revision and reproduction budget. Clarify whether the goal is equation fidelity, matching the authors' implementation, reproducing a number, or adapting the idea. Those goals can require different decisions.

## Build a correspondence

For each consequential operation, map the equation or algorithm step to a code location, inputs and shapes, units, reduction axes, update order, gradient paths and test. Include preprocessing, evaluation and selection rules. Resolve symbol collisions and conventions explicitly.

Inspect the supplement, configs and original code for undocumented details. Track disagreements in a small table with columns for paper, released code, chosen behavior and expected effect. Cite precise locations. Where information is absent, label the assumption and test sensitivity when it matters. Honor license and data restrictions. Do not invent a missing detail and call it faithful reproduction.

## Validate in increasing order of cost

1. Work a tiny deterministic example independently. Predict values by hand or with a simple reference implementation. Include a limiting case.
2. Compare intermediate tensors, losses and one update using shared inputs. Check numerical precision and intentional differences. Test gradient routes with finite differences where smooth, or an analytically tractable special case.
3. Check whether a small instance behaves as expected and whether the intended signal actually reaches each parameter group. Trace the first divergence before changing hyperparameters.
4. Run the authorized comparison using the same data split, training budget, evaluation measure and selection rule. Keep deliberate adaptations separate. Include a simple baseline.

Report the highest level of evidence actually reached. Matching an equation, reproducing a small behavior and reproducing the reported result are distinct achievements. State discrepancies that remain and the cheapest experiment that would resolve them.
