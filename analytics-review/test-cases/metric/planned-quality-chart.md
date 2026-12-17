# Comparing reported product quality across months

I want to see whether perceived product quality weakened enough during 2024 to justify a closer look. I will calculate mean `QualityRating` by `SurveyDate` month and put the valid response count next to each month. If the ratings show a sustained decline, I will recommend a follow-up. If they remain steady or rebound quickly, I will recommend monitoring. I will keep the conclusion descriptive because the respondents can differ from month to month.

My proposed Tableau sketch is a vertical bar chart with the mean printed above each bar. I will set the bottom of the vertical scale just below the lowest monthly mean so that the bars make even small differences look pronounced. The chart will be titled “Product quality is collapsing” regardless of the result, since that is the concern I want managers to focus on.
