# Swarm it

Split independent jobs between owners, then test them together.

1. Freeze the smallest shared example first. For an exporter, agree on the field names, order, escaping and one expected row.
2. Split by independently testable outputs. For each worker, name the input, exclusive write set, forbidden changes, expected result and check. Include generated files, fixtures and shared state in the conflict check.
3. Start with two independent jobs. Use at most three active workers by default, fewer if the user or host sets a lower limit. The coordinator alone assigns work. No nested delegation. If writes overlap, reserve that part for the coordinator or run it later.
4. Ask workers to preserve others' work and return evidence plus unresolved assumptions. Stop affected jobs if the contract changes. Reconcile the shared example before resuming.
5. One owner integrates shared files and checks the combined result. If a part fails, isolate it and report what still works. Never count a set of passing component checks as proof of integration.

If only one safe work unit exists, keep one writer. Without parallel tools, run the same jobs in order. In a brief, give actual assignments or a rule for deriving them from the project.

Example split for a stable export format

| Owner | Owns | Must prove |
| --- | --- | --- |
| A | Writer and writer tests | One row matches the agreed bytes |
| B | Reader and reader tests | The agreed bytes decode to the original values |
| Coordinator | Shared fixture and integration | Writer output survives a round trip through the reader |
