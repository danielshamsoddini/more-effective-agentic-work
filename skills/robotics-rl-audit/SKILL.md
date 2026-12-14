---
name: robotics-rl-audit
description: Audit a robotics, simulation or reinforcement-learning implementation for silent correctness errors, leakage and misleading evaluation. Use to verify a specific mechanism or claim.
---

# Trace a claim through the actual system

Select the checks relevant to the claim. Establish the active config, runtime version and code paths. Trace one transition from state through observation, action, physics, reward, termination and storage. Then trace the same data through evaluation. Record units, frames, shapes, ownership and timestamps at boundaries.

## Physics and control

- Distinguish integration step, substeps, control period, policy period, sensor rate and delay. Check how gains, filtering, reward accumulation, discount and episode length scale when a rate changes. Verify actual elapsed simulation time.
- Trace frames and conventions. Check axis order, quaternion ordering, composition direction, radians versus degrees, force versus impulse, gearing, torque saturation and action scaling. Test a known pose, sign or simple analytic limit.
- Check initialization and randomization after reset. Verify sampled parameters reach the solver, including derived quantities. Distinguish plausible uncertainty from impossible combinations.
- For sim-to-real claims, trace the deployable observation and control path, including normalization, history, latency, quantization, saturation and missing sensors. Separate model assumptions from measurements.

## Learning

- Map information available to actor, critic, teacher, student, reward and evaluator. Look for privileged inputs reaching deployment through preprocessing, shared state, history or mode flags.
- Check termination versus truncation, the final pre-reset observation, bootstrap masks, padding and recurrent-state resets. Trace one true terminal and one time limit using explicit values.
- Verify loss signs, reductions, importance ratios, action transforms, clipping and gradient isolation where applicable. Inspect what is detached, what is optimized and when snapshots update.
- Check data provenance and reuse. Are train and evaluation separated by the variable the generalization claim names? Do selections, normalization statistics or curricula depend on evaluation outcomes?

## Cheap probes

Pick the most discriminating probes. For a batched simulator, reset one environment and verify unrelated states and histories remain intact. Under controlled randomness, permute batch order and undo the permutation. Compare one transition against a scalar reference. Freeze actor inputs and vary a critic-only signal. Verify action parity through the actual deployment preprocessing path.

For every finding, provide a file or equation, mechanism, consequence, smallest reproducer and confidence. Separate observed failures from untested risks and unverified hardware claims. Do not change the task definition during an audit.
