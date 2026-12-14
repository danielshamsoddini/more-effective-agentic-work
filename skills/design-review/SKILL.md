---
name: design-review
description: Compare architectures or research designs before an expensive decision. Use for substantial new systems, cross-cutting refactors and choices that would be costly to reverse.
---

# Make the hard decisions visible

Trace a real input through today's system. Identify owners of state, sources of truth, expensive operations, external interfaces and the contract users rely on. Cite actual files or equations. Flag disagreements between documents and implementation.

## Evaluate the design

- Include the simplest credible option, even if it keeps much of the current design. Compare serious alternatives on the same workload, correctness, observability, cost and reversibility.
- Describe the proposed final structure. For each new component, give its responsibility, inputs, outputs, lifetime and owner. Explain any added abstraction with a concrete use.
- Walk one representative case from entry point to observable output. Then trace a relevant difficult case such as simultaneous runs sharing a cache, a partial failure, a process restart, stale state or a change in batch size.
- Identify the riskiest assumption and the cheapest prototype or measurement that could refute it. Estimate dominant memory, compute or latency costs when relevant. Mark assumptions behind estimates.
- For an existing system, state compatibility requirements, migration order, validation and a practical rollback. Keep a working path while the new one is unproven.

## Decision

Lead with the proposed choice, strongest objection and evidence that would reverse it. Include a short list of decisions reserved for the user, each with a recommendation. Draw a diagram only when it clarifies ownership or flow.

For review-only requests, stop at the assessment. When implementation is delegated, resolve routine details and continue. Pause at an unresolved consequential choice if proceeding would commit the user to a different objective, cost or external interface.
