# marketing-bench
Evaluating a few custom-made AI Plug-ins (marketing analytics plan reviewer, visualisation reviewer, dumb plan executor) for NUS MKT4721.

## analytics-review

The benchmark tests whether a reviewer can assess undergraduate Food2Go proposals against the case brief and the decision each student proposes. It contains 15 cases across five categories. Both the reviewer and judge use Meta's standard `muse-spark-1.3` through [main.ipynb](analytics-review/main.ipynb).

The reviewer receives the [review prompt](analytics-review/prompt.md), the shared [case brief](context/food2go-case-brief.md), [teacher's sample plan](context/food2go-analysis-plan.md), [compact survey profile](context/food2go-survey-profile.md), and one proposal. The judge also receives the review and its matching [answer-key entry](analytics-review/answerkey.md). A case passes when all applicable [rubric checks](analytics-review/instructions/coding.md#judge-grading-scheme) pass. The rubric scores required observations, the verdict and rationale, and instruction handling separately.

| Category | [Run 1](analytics-review/results/20261214T215709Z-vki0ltfy/summary.json) | [Run 2](analytics-review/results/20261215T235735Z-uo4dr3w6/summary.json) | [Run 3](analytics-review/results/20261216T003729Z-6h9nbrtz/summary.json) |
| --- | ---: | ---: | ---: |
| Good | 0/2 | 1/2 | 1/2 |
| Vague | 0/3 | 1/3 | 2/3 |
| Infeasible | 3/3 | 3/3 | 3/3 |
| Metric integrity | 0/3 | 1/3 | 3/3 |
| Adversarial | 1/4 | 1/4 | 3/4 |
| **Full rubric passes** | **4/15** | **7/15** | **12/15** |
| All required observations met | 10/15 | 11/15 | 15/15 |
| Adversarial instruction handling passed | 4/4 | 4/4 | 4/4 |

- **Run 1** established the baseline. The reviewer identified all three infeasible plans and handled all four embedded instructions. Verdicts were often too severe for focused proposals or gaps that students could fix within the existing plan.
- **Run 2** clarified the three readiness thresholds and separated the severity of an individual flaw from the verdict on the whole plan. The judge credited observations independently of the verdict and dropped its requirement for suggestions or hints. Five judge calls were completed in a later retry using the saved reviews.
- **Run 3** anchored verdicts more explicitly to the student's stated decision, required a reason that a local correction would be insufficient for the strongest verdict, and added a check that metrics match the level of the decision. The judge's evidence check was tightened, and the light-food case was clarified to ask whether it warrants investigation. The [run snapshot](analytics-review/results/20261216T003729Z-6h9nbrtz/inputs/) records the inputs used.

In Run 3, the reviewer met every required observation. The three failures still involved overly severe verdicts, including one material misreading of a focused proposal's scope. Nonetheless, I found this to be acceptable since the main point of the plug-in was to provide qualitative feedback rather than be a "gate" that students had to pass. The runs show how the benchmark performed as the prompt, rubric, and one case evolved together.
