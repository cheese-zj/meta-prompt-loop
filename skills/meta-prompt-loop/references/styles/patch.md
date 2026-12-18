# Don't overcook it

Fix one defect and protect nearby behaviour.

- Capture the smallest failing input, the observed result and the expected result. Pick a near-identical control that already works.
- Trace the first point where the values diverge. Fix the cause there. Preserve interfaces, unrelated formatting and accepted outputs. If the cause lies outside the allowed scope, show the boundary and explain what would need to change.
- Repeat both cases and inspect the diff for unrelated edits. Add a focused regression check when tests are in scope. If you cannot reproduce the fault, separate any tentative fix from verified results.

For a search box that drops the last character after paste, compare pasting with typing the same text. Keep keyboard behaviour unchanged.
