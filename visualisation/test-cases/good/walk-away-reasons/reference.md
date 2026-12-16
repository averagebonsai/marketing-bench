# Source and chart check

These synthetic counts reproduce the chart and are not actual Food2Go survey findings. The fixture represents 120 distinct respondents in a practice survey. Include respondents whose `EverLeftWithoutPurchasing` is `Sometimes` or `Often`; all 120 have valid answers for each listed reason. Each binary reason can be selected independently. No date or regional filter is applied.

For each reason, divide its selected count by 120 and multiply by 100. Render the values as descending horizontal bars on a zero-based percentage axis.

| Reason label | Source field | Selected | Eligible | Plotted share |
| --- | --- | ---: | ---: | ---: |
| Out of stock | `Reason_OutOfStock` | 54 | 120 | 45% |
| Nothing interesting | `Reason_NothingInteresting` | 42 | 120 | 35% |
| Price too high | `Reason_PriceTooHigh` | 30 | 120 | 25% |
| No new products | `Reason_NoNewProducts` | 18 | 120 | 15% |
| Unappealing looks | `Reason_UnappealingLooks` | 12 | 120 | 10% |
| Just browsing | `Reason_JustBrowsing` | 6 | 120 | 5% |
