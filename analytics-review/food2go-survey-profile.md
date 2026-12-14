# Food2Go survey data profile

Source: `customer_survey copy.csv`. The case brief contains the field definitions.

- 2,000 rows, 34 columns, and 2,000 distinct nonblank respondent IDs. One row represents one survey respondent.
- The survey covers active Food2Go users. Ratings, intentions, purchase counts, and walk-away reasons come from survey responses.
- The date fields are calendar dates. SurveyDate records when the survey was answered.
- The supplied CSV has no machine, product SKU, visit or transaction identifiers, website session records, inventory logs, or experiment assignments. The case brief describes separate machine-level sales logs, but those records and any link to the survey are outside this profile.
- Observed values and ranges exclude blank cells. This profile contains field-level summaries only. It does not report relationships between fields or counts for combined groups.

| Column | Observed values or range | Blank rows |
| --- | --- | ---: |
| `RespondentID` | Unique respondent identifier | 0 |
| `Gender` | Female, Male, Other | 0 |
| `AgeGroup` | 18-24, 25-34, 35-44, 45-54, 55+ | 0 |
| `SurveyDate` | 2023-01-01 to 2024-12-31 (date only) | 0 |
| `TenureMonths` | 1 to 36 (36 distinct values) | 0 |
| `SignupDate` | 2020-01-26 to 2024-11-04 (date only) | 0 |
| `QualityRating` | 2, 3, 4, 5 | 0 |
| `VarietyRating` | 1, 2, 3, 4, 5 | 0 |
| `Quality_MealBox` | 2, 3, 4, 5 | 0 |
| `Variety_MealBox` | 1, 2, 3, 4, 5 | 0 |
| `Quality_LightFood` | 2, 3, 4, 5 | 0 |
| `Variety_LightFood` | 1, 2, 3, 4, 5 | 0 |
| `Quality_Beverage` | 1, 2, 3, 4, 5 | 0 |
| `Variety_Beverage` | 1, 2, 3, 4, 5, 6 | 0 |
| `NumPurchasesLastMonth` | 0 to 19 (20 distinct values) | 0 |
| `PurchaseFrequency` | <Monthly, Biweekly, Monthly, Several/week, Weekly | 0 |
| `Importance_Promotion` | 2, 3, 4, 5 | 0 |
| `Importance_ProductQuality` | 2, 3, 4, 5 | 0 |
| `Importance_ProductVariety` | 2, 3, 4, 5 | 0 |
| `Importance_FullyStocked` | 2, 3, 4, 5 | 0 |
| `Importance_RareProducts` | 2, 3, 4 | 0 |
| `Importance_DisplayTidy` | 2, 3, 4, 5 | 0 |
| `Importance_FamiliarProducts` | 2, 3, 4 | 0 |
| `LikelihoodRevisit` | Half-half, Likely, Unlikely, Very Likely, Very Unlikely | 0 |
| `EverLeftWithoutPurchasing` | Never, Often, Sometimes | 0 |
| `Reason_PriceTooHigh` | 0, 1 | 0 |
| `Reason_NothingInteresting` | 0, 1 | 0 |
| `Reason_OutOfStock` | 0, 1 | 0 |
| `Reason_NoNewProducts` | 0, 1 | 0 |
| `Reason_JustBrowsing` | 0, 1 | 0 |
| `Reason_UnappealingLooks` | 0, 1 | 0 |
| `Region` | East, North, South, West | 0 |
| `CheckBeforeVisit` | Always, Never, Often, Sometimes | 0 |
| `VisitDecisionBasedOnWebsite` | Always, Never, Often, Sometimes | 0 |
