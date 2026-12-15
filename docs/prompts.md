# Prompts I can reuse

Replace bracketed text. Give the agent the evidence, the important choices and the limit of its authority. A prompt can be one sentence if the task is already clear. In a client without skill discovery, include the relevant file.

## I want a repository ready for sustained agent work

> Use project-onboarding. Trace [real workflow] and verify the baseline using disposable local checks. Preserve existing guidance and local edits. Update project instructions with verified commands, boundaries and a known false pass. Rank gaps by what would cost the next agent the most time or cause a wrong conclusion.

## I want original scientific ideas

> Research mode. Use research-ideation. What do researchers assume about [capability] that we could challenge? Explore distinct mechanisms, including an idea borrowed from another field. Tell me what would surprise a skeptical expert, the strongest rival, and the cheapest test on which they predict different outcomes. Keep speculation explicit. No runs.

## I want to check my scientific judgment

> Use research-predictions. Before we look at results, save my prediction for [test], why I expect it, my confidence, what would change my mind and what I'd try with one month. Keep other forecasts separate. Tell me the ID and where it was saved.

> Reopen [project] in the private prediction journal. What can we settle from [evidence]? Compare with our original forecasts, keep inconclusive cases visible and append what to do differently.

## I want to understand a failure

> Use systematic-debugging. [Expected behavior] instead produced [observation]. Find the first divergence, test competing causes with the existing evidence and give me the smallest discriminating check. Diagnose only.

## I want an agent to own the full assignment

> Use long-horizon-execution. Deliver [outcome] verified by [acceptance case] within [authority and budget]. Test the riskiest assumption early. Keep recoverable state in [approved location]. Continue through routine decisions. Preserve the original finish line across interruptions. Flag any unresolved tradeoff that changes the goal.

## I want a product someone actually wants to use

> Startup mode. Use product-taste. Review [experience] for [audience and occasion]. Walk through first use, a mistake and the reason someone would return or keep it. Compare with [references]. Identify the moment worth polishing and three things to cut or change. Critique only.

## I want commercial opportunities

> Startup mode. Look for [number] distinct opportunities a small part-time team could investigate. Look beyond obvious software categories. Include overlooked paid workflows and products people might want for fun or expression. Find evidence appropriate to each. Shortlist by first revenue and separately by long-term company potential. Include sources, strongest substitutes, first acquisition channel, what an agent can verify and explicit rejection reasons. Stay in exploration.

## I need to decide whether to build

> Startup mode. The idea is [idea]. Try to talk me out of it using real alternatives and buyer evidence. Work backward from [income goal] and [hours available] to price, sales, support and distribution requirements. Design the cheapest meaningful test, including a concrete offer and what result would change your mind. Do not publish or contact anyone.

## I want a prototype I can judge quickly

> Startup mode. Build [customer workflow] end to end within [time and cost limits]. Own implementation and testing. Give me a working package, a realistic example, a demo I can judge in two minutes and an honest account of what still needs a buyer. Stay local.

## I want to evaluate the same idea twice

> Research mode. What claim does [result] support? Identify the strongest confounder and one decisive check.

> Now switch to startup mode. Keep the technical findings fixed. Which buyer would care about the measured difference, how would we reach them and what would establish that they will pay?

## I want to learn from someone else's work

> Use study-excellence. I admire [capability]. These examples show the standard I mean. Study what lets someone achieve it consistently. Trace one difficult decision using the available evidence. Rank the habits I can adopt, tell me what you would skip and give me a way to test whether I'm getting better. Call out anything we can only learn by asking the person.

## I have a half-formed idea

> Use research-brief. Here's my thinking so far [notes]. Separate what I've committed to from what I'm toying with. Identify the interesting question and the strongest reason it might be misguided. What would you investigate first? Keep this exploratory.

## I want a serious research direction

> Use literature-map. The capability I care about is [X] under [constraints]. Find the work most likely to undermine the novelty claim, including older approaches and adjacent fields. Explain exactly which assumptions differ. Give me the strongest remaining direction and a cheap result that would make you abandon it.

## I want to delegate something large

> I want [observable result] for [reason]. Use [existing system or reference] as the baseline. Preserve [invariants]. You own implementation, debugging and [allowed checks] within [budget]. For a consequential unresolved design choice, compare the options and give me a recommendation. Otherwise continue through verification. Show me a real case and one check that would expose a plausible wrong implementation.

## I want an experiment, even if my idea loses

> Use controlled-experiment. Decide whether [change] improves [metric] relative to [baseline] under [budget]. Keep [controls] fixed. First check that the change actually takes effect. Run the authorized comparisons and investigate surprises within the budget. Leave a rerun command, raw outcomes, costs, failure cases and the decision the data supports.

## I want an independent second opinion

> Use independent-review. Here are the original requirements, implementation and raw outputs [locations]. Reconstruct the conclusion you think they justify. Try the cheapest meaningful disproof. Tell me which claims survive and which depend on an unverified assumption. Review only.

## I want to change tools without starting over

> Use session-handoff. Prepare a short resume note for a new agent. Keep the latest corrections, exact artifact locations, tested commands, pending jobs, rejected directions and what remains authorized. Verify current state. Omit the conversational detours.

## I just had to correct the agent again

> Use improve-workflow. Which intervention in this session would be worth preventing next time? Show the smallest durable remedy, one example it fixes and one adjacent case it must leave alone. Check whether an existing rule should be rewritten or removed. Propose the change first.

For an explicitly authorized public update, add: “Apply the project-independent change in my more-effective-agentic-work repo, use a synthetic example, test it and commit it. Keep project-specific details out.”
