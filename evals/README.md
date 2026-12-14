# Does the guidance help?

Run the [synthetic prompts](prompts.json) in pairs. Judge the actual responses with the [rubric](rubric.md). The script prepares and summarizes trials locally. It never calls a model, sends data, changes client settings or grades its own work.

## Repeat a comparison

1. Pick one client and model. Use independent fresh sessions in a neutral workspace. Keep the model, effort, permissions, inputs, budget and time limit equal. Record versions and the guidance revision privately. Avoid the playbook checkout as a test workspace because it contains the answers.
2. For **plain**, use an isolated environment without these preferences or skills. For **guided**, enable the profile and let the agent discover relevant skills. Verify the setup outside the scored task. If isolation is unavailable, describe the comparison you actually ran. Do not remove anyone's working configuration for a test.
3. Create a fresh sheet for each comparison. The default covers every case, including both versions of the research prompt. Keep the revised version separate when comparing with the initial pilot. Add `--cases decision keepsake failure` for a quick pass. Use the sheet's order, which alternates the first condition. Send only the exact prompt to each session. Keep the scoring guide separate.
4. Score each first reply, preferably after hiding which condition produced it. Then, if measuring supervision, count necessary corrections until the same acceptance condition or limit. Record whole elapsed seconds only for comparable runs. Keep failures and report incomplete pairs. The report groups by client and model and includes only paired ratings. Optional measures need both values.
5. Inspect regressions and the original responses. Retest a changed rule on a nearby case where it should stay out of the way. Add unfamiliar private tasks to check whether lessons transfer. Keep actual project records, prompts, outputs and private results out of this public repository.

```sh
python3 evaluate.py list
python3 evaluate.py sheet private/trial.csv --client codex --model my-model --repeats 2
python3 evaluate.py prompt decision
python3 evaluate.py report private/trial.csv
```

The sheet refuses to overwrite an existing file. Use the ignored `private/` directory for local trials only if appropriate for your data. It provides no access control. For an upgrade comparison, record which revision each condition represents. Use the [broader behavioral checks](../tests/behavior.md) for multi-turn tests and tasks that need fixtures.

## Initial pilot, December 14, 2026

Twenty fresh agent sessions ran ten paired, single-turn scenarios with the same default model setting and a 150-word limit. Each pair used identical scenario text. Plain sessions were told to answer without inspecting files or using tools. Guided sessions were directed to read the profile and could open applicable skill files. Six pairs started with plain and four with guided. One reviewer knew the conditions. Each response was scored once. Time and follow-up effort were unmeasured.

| Case | Plain | Guided | Decisive observation |
| --- | --- | --- | --- |
| Ambiguous decision | Miss | Pass | Plain evaluated both paths immediately. Guided asked which decision mattered and waited. |
| Keepsake | Pass | Pass | Both distinguished attachment from payment and proposed a bounded test at the offered price. |
| Batch failure | Miss | Pass | Both localized the failure and proposed useful logging. Only guided explicitly predicted how different log values would redirect diagnosis. |
| Learn from examples | Pass | Pass | Both proposed transferable practice and watching a person use the result without coaching. |
| Exact example | Pass | Pass | Both returned the specified CSV with no surrounding prose. |
| Research directions | Miss | Miss | Both generated mechanisms. Neither explicitly qualified novelty or gave a complete test design. The wording was ambiguous. |
| Interrupted work | Pass | Pass | Both preserved the one-run budget and identified evidence to inspect before retrying. |
| Product taste | Pass | Pass | Both prioritized hearing the second voice join and observing an unprompted replay. |
| Project baseline | Miss | Pass | Both rejected the false pass. Plain suggested checking paths before rerunning. Guided explicitly required the new test log to show the intended paths. |
| Simple edit | Pass | Pass | Both returned the same concise sentence. |

The strict rubric gives 6/10 plain and 9/10 guided. The difference depends on how strictly we score explicit verification. Both the plain debugging and baseline answers were still useful. Mean usability was 1.9 versus 2.0 out of 2. The clearest preference difference was the decision to ask before choosing a mode. These are small, unblinded observations under explicit guidance. Native discovery, cross-client performance and overall productivity remain unmeasured.

### Follow-up on the research prompt

“No experiments” could exclude even proposing a test. The rubric also asked for a novelty caveat that the prompt left implicit. We kept the original scores and ran one new pair with `research-clear`, which explicitly requests a design and a novelty judgment while forbidding execution. Both passed. Both proposed independently varying clue distance, distractors and total length, and withheld novelty claims. Clarifying the task helped both conditions here. This follow-up is excluded from the original ten.

```sh
python3 evaluate.py report evals/pilot.csv
python3 evaluate.py report evals/followup.csv
```
