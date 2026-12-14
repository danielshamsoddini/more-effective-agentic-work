---
name: implement-verify
description: Carry a significant code change or bug fix through implementation, regression testing and real use. Use for delegated changes that require evidence beyond compilation.
---

# Implement and verify

## Find the real path

Read the local instructions and inspect the working tree. Locate the public entry point, configuration resolution, state changes and outputs. Find a nearby implementation worth following. Verify environment and dependency versions where they affect behavior.

Use `systematic-debugging` for uncertain causes or repeated failures. For a defect, preserve the smallest realistic reproduction and establish the failure before patching when feasible. For a new feature, define an observable acceptance case and one plausible wrong implementation the check must catch. Record pre-existing failures separately.

## Change the system

- Keep the change as small as correctness permits. Update callers, types, config, tests and documentation when they depend on the contract. Keep unrelated work intact.
- Give each mutable state one clear owner. Keep computation separable from I/O and side effects where practical. Prefer explicit units, shapes, frames, names and failure behavior.
- Use existing project conventions. Introduce abstractions for shared behavior or a genuine boundary. Avoid speculative migration code, gratuitous dependencies, dumping-ground helpers and unrelated cleanup.
- Document hidden constraints such as ordering, precision, lifetime or a non-obvious physical assumption. Remove comments that merely translate the syntax.

## Try to break it

Run the fastest check that can falsify the change, then exercise the affected path through its normal interface. Test a boundary or failure mode that the happy path misses. Use actual completion conditions for asynchronous work. A sleep that happens to hide a race is a weak test.

If a check fails, determine whether the implementation, test or specification is wrong. Preserve the failing example. Never silently relax a check, swallow an exception, substitute a mock for the claim under test or skip an inconvenient case. A changed contract needs an explicit reason and a corresponding test.

Before finishing, inspect the diff for unrelated changes and stale assumptions. For compiled or editable packages, confirm the running process used the intended artifact. Report the user-visible change, checks and results, and any limitations. A checkout with unavailable dependencies warrants a precise unverified claim and the shortest remaining validation command.
