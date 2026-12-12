# Instructions

The purpose of this folder is to evaluate the effectiveness of a plug-in in critiquing marketing proposals. The test set of marketing proposals alongside its answer key are currently under construction. 

Your job is to orchestrate the evaluation loop. Instantiate `ACTOR_API_KEY`, feed the model the plug-in prompt in @prompt.md alongside the information from context (customer_survey.csv, Food2Go Case Brief copy.docx), and have it evaluate each of the proposals in the test set. Following which, using the answer key that will soon be provided, instantiate `JUDGE_API_KEY`, feed it the same 2 documents as context, and have it grade the plug-in on every case.  

## Judge Grading Scheme 
The judge should track two things: Whether a known strength was identified, and whether a known weakness was identified. For simplicity sake at present, we will not consider any strengths/flaws that the judge found but was not reflected in the answer key. 

Calculate a simple score of (number of strengths identified) / (total number of strengths in answer key) -- let's call this a "strength score". Repeat the same for flaws -- this is a "flaw score". Calculate this for every proposal, and sum the strength scores and flaw scores to get a composite strength score and composite flaw score across the different categories. 