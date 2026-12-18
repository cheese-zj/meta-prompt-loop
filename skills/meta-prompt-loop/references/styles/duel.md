# Duel

Compare two designs against the same constraints.

Keep the comparison read-only unless the user separately asks for implementation.

1. Set the decision criteria before presenting options. Separate hard constraints from preferences. Include the cost of keeping the current approach when it is viable.
2. Give each candidate its strongest case. Trace the same concrete input through both, including a failure and recovery. Say which claims are measured and which are estimates.
3. Reject any option that breaks a hard constraint. Name the deciding trade-off and the observation that would reverse the recommendation. If neither works, state why. If they tie, propose the cheapest experiment that would settle it.

For a job queue, compare inline retries and delayed redelivery against the same outage duration and duplicate-delivery constraint. A diagram of the happy path cannot settle that choice.
