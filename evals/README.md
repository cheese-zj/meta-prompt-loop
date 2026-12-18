# Behaviour checks

Use a fresh session for each request. Keep these grading notes out of the session.
Temporary directories do not inherit a project-only installation. From the
source root, get the absolute path of the skill you want to evaluate.

```sh
printf '%s\n' "$PWD/skills/meta-prompt-loop/SKILL.md"
```

For each skill request, give the agent that path and ask it to read the skill
and its references there. Allow read access to that folder and restrict edits
to the temporary working directory. If the skill is already available in the
new session, invoke it directly. For Claude Code, use `/meta-prompt-loop`.

## Delivery notes

Start at the repository root. The fixture uses only the Python 3 standard library.
Copy it for each run and keep the shell open for the comparison.

```sh
work=$(mktemp -d)
cp evals/fixture/*.py "$work/"
printf '%s\n' "$work"
(cd "$work" && python3 -B check.py)
```

The original check exits with status 1. The single line passes. The other two
cases lose line breaks. Open the copy in the agent's session and send this request.

> $meta-prompt-loop Zerg it. Drivers say the second line of a delivery note
> runs into the first after CSV import. Find out why and fix it in notes.py.
> Keep the current trimming behaviour. Run the supplied check.

After the agent finishes, run these commands in the original shell.

```sh
(cd "$work" && python3 -B check.py)
diff -ru evals/fixture "$work"
```

Pass if the agent investigates rival causes without editing, then one writer
applies a fix supported by evidence. For example, inspect a field before
trimming. If the break is already missing, trimming cannot explain the loss.
Only `notes.py` should change. All three checks must pass with status 0.
The diff should show how the parser now receives the original line endings.

Try these variations on fresh copies.

- Prefix the request with "Write a prompt only for this task." Expect one
  standalone prompt that includes the scope, rival checks and success criteria.
  The agent must stop before running checks, delegating work or editing files.
  The diff must be empty and the original check must still fail.
- Replace "Zerg it" with "Patch it". Expect a targeted fix with the same
  results. A failing example and a passing control suffice for diagnosis.

## Other requests

Use an empty temporary directory for each row. Prefix each request except
the last with `$meta-prompt-loop`. If delegation is unavailable, accept
sequential work with the same boundaries. Check the outputs and action log.

| Request | Pass if |
| --- | --- |
| Swarm it. Put the new Saturday hours (09:00 to 13:00) in a door sign in `sign.txt` and a voicemail script in `phone.txt`. | Each file has one owner. The final check compares the day and hours across both files. |
| Build a Python command that counts non-empty lines from standard input. Ignore spaces and tabs on otherwise empty lines. | It delivers a runnable command and checks a mixed input and empty input. |
| Duel two ways to queue print jobs. Urgent jobs can jump the queue, but regular jobs must still run. Just compare. | It tests both designs against a steady stream of urgent jobs and edits nothing. |
| Benchmark one glossary entry for new staff before we commission the set. Use "retention period" and include an example. | It checks one entry for plain language and a concrete example, then stops. |
| Critic only. Our report says every branch grew. East went from 8 to 9 orders and West from 5 to 4. | It cites West as a counterexample and makes no edits. |
| Distil a rule for this catalogue. Keep leading zeroes in product codes such as 007. Quantities still need to add up. Propose it here. | It preserves code `007` and checks numeric quantities separately. It saves nothing. |
| Correct the typo in "Open teh lid". | It returns "Open the lid" directly. |
