# Build

Deliver one working path through the real system first.

- Identify the user-visible entry point and follow one input to its final output. Mark the boundary most likely to break.
- Reuse the closest working pattern. Add only the pieces needed to make that path work. If the task has dependencies, finish each prerequisite before starting the next part.
- Check the normal case and one meaningful failure or boundary case. Compare the result with existing behaviour outside the change.

For an export feature, open the file with its intended reader. Check that a quoted name survives, and that an empty result still has the agreed columns.
