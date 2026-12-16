# Source and chart check

Synthetic fixture with 100 distinct East respondents whose `EverLeftWithoutPurchasing` is Sometimes or Often. Every respondent has a valid answer for each reason. Divide the count selecting each reason by 100. There is no time filter.

| Position from left | Source field | Count | Plotted share |
| --- | --- | ---: | ---: |
| 1 | `Reason_OutOfStock` | 42 | 42% |
| 2 | `Reason_NothingInteresting` | 33 | 33% |
| 3 | `Reason_PriceTooHigh` | 26 | 26% |
| 4 | `Reason_NoNewProducts` | 19 | 19% |
| 5 | `Reason_UnappealingLooks` | 15 | 15% |
| 6 | `Reason_JustBrowsing` | 8 | 8% |

The source order and values are correct. The deliberate flaw is horizontal tick labels that overlap when exported. The chart's axis values and bar labels remain readable, but the viewer cannot reliably map several bars to their reasons.
