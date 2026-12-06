# Four checks for the qualification-rate guard

These fictional records share a complete baseline of 1 qualified session out of 20 eligible sessions, or 5.00%. Each row checks a separate current window.

| Case | Current qualified / eligible | Current rate | Change from baseline |
| --- | --- | --- | --- |
| [Incomplete qualification](gate-1-incomplete-qualification.json) | Unknown / 150 | Unavailable | Unavailable |
| [Verified zero count](gate-2-verified-zero.json) | 0 / 120 | 0.00% | −5.00 percentage points |
| [Zero denominator with a reported outcome](gate-3-zero-denominator.json) | 1 / 0 | Unavailable | Unavailable |
| [Complete positive cohort](gate-4-positive-cohort.json) | 9 / 150 | 6.00% | +1.00 percentage point |

The zero-denominator record retains both reported counts, sets the rate and difference to JSON null, and uses `needs-input` to flag the discrepancy. The verified zero count is a usable measurement because the window is complete and the denominator is positive.

Use these examples to see how different input quality changes the conclusion. Check your own data for the same issues before choosing a next step.
