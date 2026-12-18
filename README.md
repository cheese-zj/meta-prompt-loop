# Meta Prompt Loop

[简体中文](README.zh-CN.md)

**Swarm it** when you know how to split the work. **Zerg it** when you still don't know what's wrong.

> Zerg it. Drivers say the second line of a delivery note runs into the first after CSV import. Keep trimming spaces.

A useful first step is to inspect one field before trimming. If the line break has already gone, changing the trim function won't help. [Try this bug locally](evals/README.md) with a small importer and three checks.

Meta Prompt Loop is an [Agent Skill](https://agentskills.io/specification). It turns a rough request into instructions another agent can follow. Ask for a prompt only, or let the agent do the work and check the result.

## Try it without installing

Run from the source directory with Python 3.9 or later.

```sh
python3 prompt.py --list
python3 prompt.py zerg 'Find and fix the missing line breaks in imported notes.'
python3 prompt.py --brief swarm 'Add JSON export and update the tutorial. Preserve CSV output.'
```

Paste the output into your agent. The script assembles Markdown locally. It never calls a model or runs the task. With `--brief`, the receiving agent should return a tailored prompt and stop. Use `-` instead of the task to read standard input.

## Install the skill

Copy [`skills/meta-prompt-loop`](skills/meta-prompt-loop) into one of the folders below. If you have the skill ZIP, extract it there instead. Keep the folder name and check for an existing copy first.

| Client | Current project | All projects | Invoke |
| --- | --- | --- | --- |
| [Codex](https://learn.chatgpt.com/docs/build-skills) | `.agents/skills/` | `~/.agents/skills/` | `$meta-prompt-loop` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills/` | `~/.claude/skills/` | `/meta-prompt-loop` |

For example, a project install for Codex puts the entry point at `.agents/skills/meta-prompt-loop/SKILL.md`. The skill needs no Python.

Use a normal session for Claude Code. In a local check with version 2.1.332, `--bare` passed the slash command through as plain text.

Try one of these requests in a fresh session.

```text
$meta-prompt-loop Swarm it. Add JSON export and update the tutorial.
Use the v1 example. The old CSV must stay byte-for-byte identical.
```

```text
/meta-prompt-loop Zerg it. Write a prompt only.
The weekly report gets slower on Mondays. We have query logs and saved reports.
```

## Pick a style

| Style | Example request | What the agent does |
| --- | --- | --- |
| [Swarm](skills/meta-prompt-loop/references/styles/swarm.md) | Add the reader and writer. | Assigns separate owners, then checks a round trip. |
| [Zerg](skills/meta-prompt-loop/references/styles/zerg.md) | Find why imports lose line breaks. | Tests rival causes before one writer makes the fix. |
| [Duel](skills/meta-prompt-loop/references/styles/duel.md) | Compare two queue designs. | Uses the same outage to test both designs. |
| [Benchmark](skills/meta-prompt-loop/references/styles/benchmark.md) | Migrate one help page first. | Checks a difficult sample in context before rollout. |
| [Build](skills/meta-prompt-loop/references/styles/build.md) | Add an empty-state view. | Delivers a working path and checks a boundary case. |
| [Patch](skills/meta-prompt-loop/references/styles/patch.md) | Fix paste. Keep typing intact. | Checks the failure and a working control. |
| [Critic](skills/meta-prompt-loop/references/styles/critic.md) | Check the report's growth claim. | Looks for counterexamples without editing. |
| [Distil](skills/meta-prompt-loop/references/styles/distil.md) | Keep leading zeroes on postcodes. | Suggests a regression check that still allows numeric quantities. |

The names Swarm and Zerg come from [xQc's stream](https://www.youtube.com/watch?v=9Ua34HrWjXc&t=149s). The rules here are our own. Swarm starts with two jobs and defaults to at most three active workers. Zerg tries up to three explanations. Both work sequentially when delegation is unavailable or disallowed. These are instructions for the agent. Your client controls tools, permissions and spending.

## How the loop works

The [shared instructions](skills/meta-prompt-loop/references/loop.md) turn a request into a brief, guide delivery, check the actual output and turn recurring feedback into a local test or example. For large changes the brief covers behaviour, interfaces, state, limits and proof. The agent uses the project in front of it for commands and examples.

To add a style, write a Markdown file under [`references/styles`](skills/meta-prompt-loop/references/styles). Start with a heading and a one-line summary separated by a blank line. Explain what to do differently and when to stop. Link it in [SKILL.md](skills/meta-prompt-loop/SKILL.md) and add a case to [the evaluations](evals/README.md). The command discovers styles from the same files.

Run `make check` for the automated checks. The [behaviour checks](evals/README.md) exercise an agent separately. From a clean Git checkout, `make package` writes the skill and source ZIPs to `dist/`.

[MIT licence](LICENSE)
