---
name: research-predictions
description: Record consequential scientific forecasts privately before results, resume open questions across sessions, and compare outcomes with the original judgments.
---

# Research prediction journal

Use this when a forecast could change a research decision, when asked to log a prediction, or when relevant results arrive. On resuming a project, look up its open IDs. Skip casual speculation and routine questions. A request to log a forecast does not authorize running an experiment.

## Keep one durable private record

- Follow the user's chosen location. In ChatGPT, look for the exact private file `research-predictions.jsonl` in saved files. Read the latest version and update that same file with a version check. On conflict, reload and reconcile before retrying. Never replace a journal with this chat's entries alone.
- For a local workflow, use persistent private disk outside the checkout. The default is `~/.research-journal/research-predictions.jsonl`. Use a private backup. Scratch space, chat history and memory are insufficient. Never commit records here or place them in shared instructions, installation folders or public handoffs.
- Local and chat copies do not sync. If a known journal is inaccessible or several copies conflict, avoid creating a competing history. Return the pending lines privately and say what could not be saved. Ask for the location only when needed.
- After writing, verify the saved version or read the record back. Briefly report the ID and location. Reuse existing IDs for the same test. Carry IDs and review triggers into private handoffs.

## Before seeing results

1. Give one testable question a stable ID, project and review trigger. Specify the comparator, metric, direction, meaningful threshold and decision rule or link the fixed protocol. A proposed question can stay open without a forecast. Record missing design details before treating it as scoreable.
2. Preserve the user's own forecast before offering yours when possible. If the user wants a blind comparison, collect estimates separately before revealing any. Log only views actually expressed. Keep the user, each collaborator and each model distinct. Record which opinions each saw first. Never call an exposed estimate blind.
3. Capture why, confidence, contrary evidence that would change the view and what to prioritize with one month. Leave missing details unknown. If useful, ask one short question before revealing your estimate. Don't delay unrelated work. Never infer probabilities from wording.
4. Append changes of mind with the new evidence and date. Keep the original. Once outcomes are known, record recollections as notes. Never backdate a prediction. A materially changed test gets a new linked ID.

## When evidence arrives

Compare the same protocol with the original criterion. Append measured results, uncertainty, evidence location, exceptions and a lesson that changes the next decision. Record misses and null results as readily as wins. A broken run can leave a question inconclusive. Keep those IDs open. Preserve abandoned tests and explain why. Append corrections with a reference to the superseded entry and a reason.

On review, separate a sound decision from a lucky result. Compare forecasters on common questions, separating blind and informed estimates. For binary questions with explicit probabilities, group first forecasts by probability range and compare with observed yes frequencies. Report counts, missing estimates and unresolved cases. Exclude inconclusive, abandoned and retrospective entries from scoring. Inspect revisions separately. Avoid strong conclusions from small or correlated samples.

## File format and helper

Use UTF-8 JSON Lines, one event per line. Every event has `id`, `date` (YYYY-MM-DD) and `type`. The synthetic example shows the other fields. `p_yes` always refers to the question being true, even when the person predicts no. Omit it if unknown. Exposure to others' views is `blind`, `informed` or `unknown`. Verdicts are `yes`, `no`, `inconclusive` or `abandoned`.

```jsonl
{"id":"demo-01","date":"2026-01-01","type":"question","project":"parser","question":"Will caching reduce median runtime by at least 20% on the fixed batch?","review":"five paired runs finish","decision":"Keep caching only if the threshold is met and outputs match."}
{"id":"demo-01","date":"2026-01-01","type":"forecast","by":"researcher","exposure":"blind","prediction":"Yes","p_yes":0.7,"why":"Inputs repeat.","would_change":"Parsing accounts for under 20% of runtime.","month_priority":"Profile the largest batches first."}
{"id":"demo-01","date":"2026-01-01","type":"forecast","by":"assistant","exposure":"informed","prediction":"No","why":"I expect file reads to dominate."}
{"id":"demo-01","date":"2026-01-02","type":"note","text":"The first run used the wrong input. Rerun with the fixed batch."}
{"id":"demo-01","date":"2026-01-03","type":"outcome","verdict":"no","evidence":"Five pairs in demo/run-2, medians 10 s and 9 s, identical outputs.","lesson":"Profile time spent parsing before estimating the benefit."}
```

From this skill's directory, [journal.py](scripts/journal.py) runs with Python 3.9+ and no dependencies. Review it first. The installer does not run it. Use `--file PATH` before the command to select another private file. For a saved-file workflow, changes to a temporary copy still require saving back to the authoritative version.

```sh
python3 scripts/journal.py open --project PROJECT
python3 scripts/journal.py show ID
python3 scripts/journal.py append < PRIVATE_EVENT_FILE
```

`open` omits individual forecasts. `show` reveals the history. `append` takes one or more JSON lines on standard input, validates the batch and reads back the result. It creates the local journal on first write. Keep real data out of command arguments and shell history.
