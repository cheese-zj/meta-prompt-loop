# Zerg it

Test rival explanations before choosing a single fix.

1. Pin down the symptom, a baseline and a control case. Identify what is still unknown.
2. Choose two or three plausible causes that would produce different observations. For each, write a prediction, the cheapest check that could refute it and a stopping condition. Combine duplicate ideas.
3. Run one read-only investigation per cause, concurrently when allowed. Default to three investigations total, no recursive delegation. Use a smaller budget if required. Keep probes isolated from the working state. Stop redundant probes once evidence settles the question.
4. Compare results against the same baseline. Reject contradicted guesses, even if popular. If evidence ties, try one discriminating check within budget. If still inconclusive, report the missing observation and avoid speculative edits.
5. When a fix is requested and supported, give one writer the winning explanation. Reproduce the failure, apply the narrowest fix and run both the failing case and the control. For diagnosis only, stop at the evidence.

For a slow report, separate input growth, database time and rendering time. Replay a fixed input, inspect query timings and time rendering from saved rows. A faster second run alone cannot identify the cause.
