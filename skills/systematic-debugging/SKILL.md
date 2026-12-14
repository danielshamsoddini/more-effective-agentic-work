---
name: systematic-debugging
description: Diagnose surprising outputs, intermittent failures, regressions or repeated unsuccessful fixes. Use to isolate a cause before changing code or scientific assumptions.
---

# Locate the first divergence

Respect the request. For diagnosis only, report the evidence and next discriminating check without patching anything. For a delegated fix, carry the diagnosis through verification.

## Preserve the failure

- Capture expected and observed behavior, smallest realistic input, exact invocation, revision, loaded artifact, resolved settings and relevant state. State the source of the expectation. Confirm that the supposed good case is comparable.
- Reproduce before simplifying. For intermittent failures, retain run counts, order, timing and environment. Record what could not be reproduced. Check whether observation itself changes timing.
- Trace from input to output. At each informative boundary compare actual values, shapes, units, identities or timestamps with a trusted reference. Find the last agreement and first disagreement. Inspect the test or measurement path too.

## Make competing causes predict different things

List plausible causes in priority order. For each, predict an observation that would favor it and one that would weaken it. Choose the cheapest authorized check with different predictions. Hold other variables fixed. Record result and update the ranking before the next intervention.

Example — a new setting has no effect. Check the resolved value, the value received by the consumer and the identity of the running build. An override changes the first value. A dropped argument creates a mismatch at the boundary. A stale build may never reach the instrumented code. These imply different fixes.

Bisect a reliable regression in an isolated checkout when useful. If a probe fails to separate the candidates, change the probe. If attempts keep failing, return to the last confirmed fact, question the expectation and summarize what has been ruled out. Bound retries and preserve evidence.

## Close the loop

Fix the narrowest confirmed cause within scope. Run the original failure and a neighboring valid case through the real interface. Show that the regression check fails on the old behavior when feasible. For rare failures, compare exposure under similar conditions. A clean rerun alone gives weak evidence.

Report the symptom, first divergence, cause or remaining alternatives, supporting observation and verification limits. Label workarounds explicitly. Use `implement-verify` for substantial changes.
