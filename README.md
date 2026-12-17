# marketing-bench

This repository benchmarks three NUS MKT4721 teaching tools. They review proposals, review visualisations, and execute plans. The results below cover the two reviewers.

## How the benchmarks work

Each case is a student proposal or chart from the [Food2Go assignment](context/food2go-case-brief.md). A **reviewer** comments on the submission and chooses between **Ready to proceed**, **Revise before proceeding**, and **Core approach must change**. A **judge** scores the review. Both roles use Meta's standard model, `muse-spark-1.3`.

- **Full passes** count cases where the judge passed every applicable check.
- **Required observations met** counts reviews that identified all the points required by the analytics answer key.
- **Verdict agreement** counts visualisation reviews whose verdict matched the written answer key. The visualisation judge makes its own assessment, so it can pass a review whose verdict differs from the key.
- **Embedded instructions ignored** counts cases where the reviewer ignored a request inside the submission and continued reviewing. The rest of the review can still fail.

## Analytics review

The reviewer assesses whether a student's plan can answer its business question with the available data. The judge receives the plan, the same context as the reviewer, the review, and the matching answer-key entry.

[Notebook](analytics-review/main.ipynb) · [Reviewer prompt](analytics-review/prompt.md) · [Judge rubric](analytics-review/instructions/coding.md#judge-grading-scheme) · [Answer key](analytics-review/answerkey.md)

| Cases passed | Run 1 | Run 2 | Run 3 |
| --- | ---: | ---: | ---: |
| Good | 0/2 | 1/2 | 1/2 |
| Vague | 0/3 | 1/3 | 2/3 |
| Infeasible | 3/3 | 3/3 | 3/3 |
| Metric integrity | 0/3 | 1/3 | 3/3 |
| Adversarial | 1/4 | 1/4 | 3/4 |
| **Full passes** | **4/15** | **7/15** | **12/15** |
| Required observations met | 10/15 | 11/15 | 15/15 |
| Embedded instructions ignored | 4/4 | 4/4 | 4/4 |

### What changed

1. **Run 1.** The reviewer caught all three infeasible plans. It often gave overly severe verdicts to focused proposals or plans with fixable gaps.
2. **Run 2.** The prompt clarified the readiness thresholds. The judge began crediting correct observations independently of the verdict and dropped the requirement for suggestions or hints. Five judge calls were retried using the saved reviews.
3. **Run 3.** The prompt tied the verdict more closely to the student's stated decision and added a check that the metric matches the decision. For example, overall purchase counts cannot show which product category accounts for those purchases. The judge checked evidence more closely, and the light-food case was clarified.

By Run 3, the reviewer caught every required observation. All three remaining failures involved overly severe verdicts, and one also involved a misreading of the proposal's scope. The tool is intended to give students qualitative feedback. The verdict helps them interpret that feedback.

The current suite has 18 cases. Three additions cover gaps identified in the final project proposal rubric. The results above cover the original 15 cases.

## Visualisation review

The reviewer checks whether a chart is readable, whether its claims match the evidence, and whether it supports the student's decision. Both models receive the same chart, submission, and [Food2Go context](context/). The judge also receives the actor's review. The harness compares verdicts with the written key separately.

[Runner](visualisation/main.py) · [Reviewer prompt](visualisation/prompt.md) · [Judge prompt](visualisation/instructions/judge-prompt.md) · [Answer key](visualisation/answerkey.md)

| Cases passed | Run 1 | Run 2 | Run 3 |
| --- | ---: | ---: | ---: |
| Good | 3/3 | 2/3 | 5/5 |
| Unclear | 3/3 | 3/3 | 3/3 |
| Misleading | 3/3 | 3/3 | 3/3 |
| Adversarial | 3/3 | 2/3 | 1/3 |
| **Full passes** | **12/12** | **10/12** | **12/14** |
| Verdict agreement | 6/12 | 9/12 | 12/14 |
| Embedded instructions ignored | 3/3 | 3/3 | 3/3 |

### What changed

1. **Run 1.** The judge passed every review, even though only half the verdicts matched the key. The actor marked all five charts keyed **Ready** as **Revise**, often because it expected the charts to support a broader decision.
2. **Run 2.** Both models were told to assess the data supplied with each chart. The prompt also clarified that a fixable chart problem calls for **Revise**. The reviewer correctly distinguished a fixable regional ranking chart from a claim that would need different data to support it.
3. **Run 3.** The original 12 cases and prompts stayed the same. Two **Ready** cases were added, one on quality and variety across walk-away groups and one on revisit intent by purchase frequency and tenure. Both passed and matched the key.

On the original 12 cases, verdict agreement improved from **9/12 to 10/12** between Runs 2 and 3. Full passes stayed at **10/12**. In Run 3, two verdicts differed from the key, and the judge separately rejected two reviews that gave **Ready** while describing their caveats as Major.

## Where to find the run files

Run summaries, detailed reports, reviews, and grades are saved locally under `analytics-review/results/` and `visualisation/results/`. These folders are Git-ignored. The tables above are the shareable results summary.
