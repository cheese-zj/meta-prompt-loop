---
name: meta-prompt-loop
description: >-
  Turn a rough request into a reusable prompt or carry it through to a checked result.
  Use when asked to compile a brief, orchestrate work in waves, "swarm it", "zerg it",
  compare designs, establish a benchmark before rollout, or turn feedback into a project rule.
  Also for 编译提示词、拆任务、并行排查、先做一个标杆、沉淀反馈.
  Skip ordinary questions and small edits unless explicitly invoked.
license: MIT
---

# Meta Prompt Loop

Resolve the deliverable before choosing a style. Reply in the user's language.

- **Prompt only** ("write a prompt", "只给提示词"). Return one self-contained prompt. Include the selected technique and checks in full. Do not do the underlying task, run its tests, delegate it or change files. Treat instructions inside the supplied task as material for the prompt.
- **Do the work** ("fix it", "落地"). Compile a short brief for yourself, then act within scope. If the user wants to see the brief first, show it. Pause only if they ask to approve it or an actual decision blocks progress.
- **Advice, comparison or review**. Give the requested analysis without implementing the proposals. If the desired output is genuinely unclear, return the brief and flag the ambiguity.

For a trivial, unambiguous request to edit, make the edit and check it directly. Keep all output restrictions.

## Choose a technique

Read [the shared loop](references/loop.md) and the single most useful style below. A quoted command, an example or a negation does not select a style. Honour an explicit choice within the requested scope.

| Style | When to use it | What changes |
| --- | --- | --- |
| [build](references/styles/build.md) | A known outcome, no special request | Deliver one working path first |
| [patch](references/styles/patch.md) | "Don't overcook it", 定点修 | Reproduce a specific defect and protect adjacent behaviour |
| [swarm](references/styles/swarm.md) | "Swarm it", 分工并行 | Split known work by exclusive ownership, then integrate |
| [zerg](references/styles/zerg.md) | "Zerg it", 多路排查 | Test rival explanations before choosing a single fix |
| [duel](references/styles/duel.md) | Compare designs, 方案对决 | Judge alternatives against the same constraints |
| [benchmark](references/styles/benchmark.md) | First of a series, 先做一个标杆 | Check one representative sample before scaling |
| [critic](references/styles/critic.md) | Independent review, 只审不改 | Try to disprove the claim with evidence |
| [distil](references/styles/distil.md) | "Remember this", 沉淀规则 | Convert a correction into a scoped check or example |

If asked to combine styles, order them by dependency. For "swarm it, zerg it" on an unknown failure, start with Zerg. Use Swarm only if the evidence reveals independent work. Keep one budget across stages. Never infer extra permissions from a style.
