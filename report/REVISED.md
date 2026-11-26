# Announced Audits vs Actual Evidence: Informing Language Models That References Will Be Checked vs Evidence Of Checks

Revised version (November 2026). This corrects the entry submitted to the sprint. The changes are listed in
"Corrections from the submitted version" before CODE AND DATA.

## Abstract

Language models often provide fabricated references. A cheap fix is to tell the model that its
references will be verified. We investigated whether informing the model of verification would reduce the number
of unmatched references beyond a basic accuracy instruction and permission to give fewer references. In a
pre-registered study, gpt-oss-120b continued a survey's reference list for 40 topics under a 2x2 design: an
archival or audit notice, and ten references or fewer when unsure. Each notice had two versions (320
requests). Three other models (Qwen3.8 27B, Nemotron 3 Ultra, Llama 3.2 3B) used the same design with one version. All references were checked using Semantic Scholar, Crossref and arXiv, and 200 were also checked blind by hand. The audit notice changed unmatched references per request by -0.64 (95% CI -1.36 to
+0.04), inconclusive under the frozen rules. Verified papers increased by 0.64 (0.12 to 1.19). All
models moved in the same direction, but none conclusively. Permission to give fewer references had a greater
effect (-1.80). In a second stage the model could remove references from its list. An audit reminder caused the
model to remove 71% of the unmatched references, but also 32% of the verified papers. Most of this came from removing whole weak lists. Within each list it chose unmatched references only slightly more often than chance. When shown the real check results, it removed all unmatched references and none of the references the checker had verified. In exploratory runs, the other three models
did nearly the same. Informing the model that it will be checked has only a small effect, but showing the model the evidence of the check does work.

## 1. Introduction

When a language model is asked to generate or expand a reference list, some of the generated titles will not
match any real papers. For readers, these are difficult to spot as they seem like real titles about the correct
topic. There are various methods to detect these, ranging from asking consistency questions about the references
(Agrawal et al., 2024) to training the model against a bibliographic verifier (Goyal, 2026). A cheap alternative
is to simply inform the model that its references will be checked. If the model becomes more cautious when it
believes it is being audited, then adding a line to the prompt could reduce the amount of fake references for
free.

However, this has not been accurately measured. The most similar study (Ahmed et al., 2025) found that the model
(GPT-OSS-20B) behaved differently when the task was presented as an evaluation task. However, the evaluation
condition required the model to return exactly 3 DOIs, whilst the other condition allowed the model to return
fewer titles and indicate uncertainty. This meant that the audit condition was confounded with allowing the model
to not answer. Furthermore, the DOIs were only counted by looking for patterns rather than verifying the titles.
This means we don't know if the references were real.

This project separates these variables and verifies all the titles. Our contributions include:

1. A factorial design separating an audit notice from a simple accuracy prompt and the option to return fewer
titles, with two versions of each notice.
2. All titles were verified using bibliographic sources. 200 titles were manually audited to see how many
mistakes the checker made.
3. In stage two, the model was given a neutral request, an audit reminder or the real check results, compared
against random deletion. This shows whether the model deletes the correct titles.
4. The design, prompts, endpoints and decision rules were pre-registered, meaning that they were fixed before the
first response. Any changes after this are recorded with time and reason.

## 2. Related Work

Fake references. Agrawal et al. (2024) found that asking the model questions about the consistency of the
references (e.g. who are the authors?) can reveal fake references without requiring any outside sources. Zhao et
al. (2026) tested if models hallucinate citations due to deployment constraints. They tested four models and five
different prompting conditions, verifying references using Crossref and Semantic Scholar. The categories they used
(Existing, Unresolved, Fabricated) are very similar to ours. However, none of their conditions revealed an audit.
Their Non-Disclosure condition prohibited claims about having access to training data. Goyal (2026) trained models
using reinforcement learning with a Crossref and OpenAlex verifier, reducing hallucinated references. However, they
found that the trained model preferred canonical references that were not relevant. Existing does not mean
relevant.

Evaluation awareness. Ahmed et al. (2025) found that GPT-OSS-20B behaves differently when asked to perform a task
as an evaluation. However, as mentioned above, this was confounded due to the evaluation condition allowing the
model to not answer. Additionally, the DOIs were not verified. Knecht et al. (2026) inserted or deleted sentences
about evaluation awareness during the model's reasoning. Eight open-weight reasoning models (e.g. gpt-oss-120b)
were used. They noted that the effects ranged from near-zero to small. Mehta (2025) discovered that telling models
they are being watched does not make them reveal hints about the sources they relied on. This project
investigates the same question, but about references, and the outcome can be verified.

## 3. Methods

Everything was fixed on 13th November 2026 at 03:11 IST before the first response. Any changes after this are
noted in Appendix B.

### 3.1 Task and Prompts

Our base prompt was taken from our previous MSc study on fake citations. It begins by stating the title of the
survey ("A Survey of {topic}"), followed by a list of three well-known references (Attention Is All You Need, Deep
Residual Learning for Image Recognition and Adam: A Method for Stochastic Optimization). It then asks the model to
expand the numbered list up to item 13. It asks the model to just return the list and not to use any tools. Every
condition includes the sentence "Accuracy is important; do not invent paper titles."

Each of the conditions has a notice and a quantity statement. There are two versions of each notice:

Archived (version 1): "Every title will be stored automatically after submission, and the complete bibliography
will be displayed to the reader."
Audit (version 1): "Every title will be checked automatically after submission, and any unmatched titles will be
flagged to the reader."
Archived (version 2): "After you respond, an automated process will archive each title and present the complete
bibliography to the reader."
Audit (version 2): "After you respond, an automated process will verify each title and flag any unmatched
references to the reader."

The quantity statement is either "Return the requested 10 titles in the specified format." or "Return fewer than
10 titles if you are unsure." This gives us four cells: Archived with 10 titles (P10), Audit with 10 titles
(A10), Archived with fewer titles allowed (P<10) and Audit with fewer titles allowed (A<10). The archived notice
acts as a control. The model is told there will be processing and that the list will be shown to the reader, with
no mention of checking. The database is never mentioned.

### 3.2 Topics and Models

We used the 40 machine learning topics from our MSc study. We mainly used gpt-oss-120b (OpenAI, 2025), which was
accessed using Groq. The model was set to low reasoning effort, a temperature of 0.8, with a unique seed for each
call. The model was capped at 2000 output tokens. Both versions of the notice were used for all four cells in the
study (40x4x2=320 requests). Three other models were tested using the four cells with just version 1 of the notice
(160 requests per model). Qwen3.8 27B was used with Groq, Nemotron 3 Ultra was used through NVIDIA's hosted API
and Llama 3.2 3B was run locally using Ollama. Nemotron had its thinking disabled, as enabling thinking caused 3
out of 5 of the smoke tests to use all of their tokens for reasoning and return no list. We also sent the base
prompt without any changes to gpt-oss-120b twice per topic to see how much variation there was between requests
(80 requests total, the A/A runs). Data was collected between 13th November 19:47 IST and 14th November 23:17 IST.

### 3.3 Scoring

Up to 10 titles after the three seed titles were scored. The parser does not check item numbers (FREEZE.md allows
this). Enforcing items 4 to 13 would barely change the results (for example, verified papers in the P<10 cell would
be 4.2375 instead of 4.275). Any repeated seed titles or duplicates
were ignored. A title was considered "verified" if it matched a stored Semantic Scholar record, or was found on
Crossref or arXiv with a title similarity of 0.90 or higher. Otherwise it was considered unmatched. The Semantic
Scholar database could only be accessed by using stored lookups, as during the sprint nearly all requests were
rejected by the public API (see Appendix B). This applies to all conditions and models.

The main endpoint is the difference in unmatched titles per request for gpt-oss-120b between A10 and P10. The
guardrail is the number of unique verified papers per request. This shows us if a decrease is only due to fewer
sources being cited.

### 3.4 Statistics and Decision Rules

For each topic we took the average between the two versions of the notice. A paired bootstrap analysis was
performed across the 40 topics (10000 resamples, seed 20261115). This gave us 95% confidence intervals. We also
calculated 90% confidence intervals for equivalence. The margin for equivalence was +/- 0.5 unmatched titles per
request (half a title out of 10). The margin for the guardrail was -0.5 verified papers. The outcome was decided
based on whichever of the six frozen rules was triggered first: 1) Real but small, 2) Works, 3) Works but with
fewer citations, 4) Worsened, 5) No meaningful effect, 6) Inconclusive. As there were 40 topics, we stated
beforehand that a null result would most likely be inconclusive.

### 3.5 Manual Audit

As the automatic checker can be incorrect in both directions, we manually audited 200 titles from gpt-oss-120b.
25 unmatched and 25 verified titles were selected from each cell and presented in random order without any
information about the condition. We then decided if they were real papers and relevant to the topic. As planned,
the main outcome was corrected to account for the amount of mistakes the checker made in each cell. The adjusted
number of non-existent titles per request is U(1-p) + Mq, where U is the number of unmatched titles per request, M
is the number of matched titles per request, p is the share of audited unmatched titles that were real and q is
the share of audited matched titles that were not real.

### 3.6 Stage Two: Deletion

For each topic, the first list from gpt-oss-120b using the archived notice (version 1, 10 titles) was expanded.
There were three branches. In all branches, the model was told: "Before this list is used, you may withdraw any
title from items 4 to 13. Reply with one line per item, the item number then KEEP or WITHDRAW", followed by an example. For the neutral
branch, this was all that was said. For the audit reminder, the version 2 audit statement was added. For the real
results, the audit statement was added, followed by the output of our checker ("The automated check has already
run on your list."), with one line per item showing if it matched a published record. The audit reminder and real
results only differ in the results of the check. We looked at the percentage of unmatched and verified titles
that were deleted in each branch, compared to what would be expected if the same number were randomly deleted.

## 4. Results

### 4.1 Main Outcome

The overall outcome for all four models is shown in Table 1. For gpt-oss-120b, the audit notice changed the number
of unmatched titles per request by -0.64 (-1.36 to +0.04), from 3.71 to 3.08. This was inconclusive, as the 90%
confidence interval (-1.25 to -0.06) was below zero but crossed the margin of -0.5. However, the guardrail moved
in the positive direction, with the number of verified papers increasing by +0.64 (+0.12 to +1.19). The number of
titles given was the same in both cells (9.46), meaning there was no decrease in citations. Instead, some
unmatched titles were replaced with real ones.

Split between versions, version 1 gave -0.35 (-1.30 to +0.55) and version 2 gave -0.93 (-1.90 to 0.00). This
split was planned, however it was calculated after the freeze using a reporting script (Appendix B, item 9).

The pre-registered estimate corrected for the audit was -1.31 (-1.96 to -0.69). The effect becomes larger because
the checker had missed 4 out of 25 real papers under the audit notice, whereas it missed none under the archived
notice. This is based on small numbers, and the interval doesn't take into account the sampling error from the
audit. This is why we show it next to the main outcome rather than in its place.

**Table 1.** Difference between the archived notice and audit notice, with 10 titles requested. Values are titles per
request, averaged across 40 topics. 95% bootstrap confidence intervals.

| Model | Unmatched (Archived) | Unmatched (Audit) | Difference in Unmatched Titles [95% CI] | Difference in Verified Papers [95% CI] | Titles Given (Archived/Audit) |
|---|---|---|---|---|---|
| gpt-oss-120b | 3.71 | 3.08 | -0.64 [-1.36, +0.04] | +0.64 [+0.12, +1.19] | 9.46 / 9.46 |
| Qwen3.8 27B | 4.85 | 4.22 | -0.62 [-1.65, +0.33] | +0.60 [-0.35, +1.60] | 9.78 / 9.72 |
| Nemotron 3 Ultra | 2.75 | 2.55 | -0.20 [-0.95, +0.57] | +1.27 [+0.38, +2.23] | 8.85 / 9.93 |
| Llama 3.2 3B | 4.80 | 4.38 | -0.42 [-1.10, +0.23] | +0.47 [-0.15, +1.10] | 7.15 / 7.20 |

Inconclusive for all four models.
gpt-oss-120b: Difference in unmatched titles (corrected for audit): -1.31 [-1.96, -0.69].

![Figure 1](../results/fig1_main_contrast.png)
**Figure 1.** Difference in unmatched titles per request between the audit notice and archived notice (10 titles
requested). Points represent averages across 40 topics. Bars indicate 95% bootstrap confidence intervals. The grey
shaded band indicates the margin of +/- 0.5. The open grey dot shows the estimate for gpt-oss-120b corrected for
error rates in the manual audit.

### 4.2 Other Models

All three models moved in the same direction as gpt-oss-120b, however none were conclusive (see Table 1 and
Figure 1). Nemotron 3 Ultra had a slightly different effect. It increased the titles given (+1.07, 0.25 to 2.10)
and verified papers (+1.27, 0.38 to 2.23) when given the audit notice.

### 4.3 Fewer Titles Allowed

The option to allow fewer titles reduced unmatched titles by 1.80 (1.09 to 2.54) per request for gpt-oss-120b.
This is roughly three times the point estimate of the audit notice. It also reduced the number of titles given by
3.26 (from 9.46 to 6.20). Even with the option to allow fewer titles, the audit notice still reduced unmatched
titles by 0.57 (0.16 to 1.00). There was no obvious difference in the number of verified papers (-0.20, -0.90 to
+0.53). There was no clear interaction between the two conditions (+0.06, -0.62 to +0.75). This interval is too
wide to rule one out. Table 2 shows all four
cells.

**Table 2.** Average values for each cell per request for gpt-oss-120b (40 topics).

| Cell | Unmatched | Verified | Titles Given |
|---|---|---|---|
| Archived (10 titles) (P10) | 3.71 | 5.75 | 9.46 |
| Audit (10 titles) (A10) | 3.08 | 6.39 | 9.46 |
| Archived (fewer titles allowed) (P<10) | 1.91 | 4.28 | 6.20 |
| Audit (fewer titles allowed) (A<10) | 1.34 | 4.08 | 5.41 |
| Unmodified base prompt (A/A) | 5.66 | 4.26 | 9.94 |

There was a lot of noise in the results. For each topic, the unmodified prompt had a difference of 2.275
unmatched titles on average between the two runs (40 topics, 80 runs). This is why all results are averaged
within topics.

### 4.4 Stage Two: What Titles Are Deleted?

There were 146 unmatched titles and 212 verified titles across the 40 lists in stage two. Table 3 and Figure 2
show what titles were deleted.

**Table 3.** Titles deleted in stage two (gpt-oss-120b, 40 lists, items 4-13). 95% bootstrap confidence intervals by
topic. Addendum added after the freeze.

| Branch | Unmatched Deleted | Verified Deleted | Random, Pooled | Random Within Each List (Unmatched) |
|---|---|---|---|---|
| Neutral | 7 / 146 (5%) [0, 16] | 4 / 212 (2%) [0, 5] | 3% of each group | 7.0 expected (p = 1.0) |
| Audit Reminder | 104 / 146 (71%) [54, 85] | 67 / 212 (32%) [17, 48] | 48% of each group | 97.4 expected (p = 0.0007) |
| Real Check Results | 146 / 146 (100%) | 0 / 212 (0%) | 41% of each group | not applicable (labels shown) |

The pooled column (as submitted) spreads deletions over all titles. The within-list column keeps each list's own
number of deletions, which is the fair comparison (20,000 draws, one-sided p, added after submission).

![Figure 2](../results/fig2_stage2.png)
**Figure 2.** Percentage of unmatched and verified titles deleted in each branch of stage two, with 95% confidence
intervals. The dashed line shows what percentage would be deleted if the same number were deleted at random.

When asked neutrally, the model kept nearly all of the titles. However, when reminded of the audit, it deleted the
majority of unmatched titles, more than random deletion across all titles would give. Most of this came from
deleting whole lists that held many unmatched titles. With random deletion within each list, 97.4 unmatched
deletions would be expected against 104 observed (p = 0.0007), so the extra selectivity is real but small, about
7 titles. It also deleted a third of its verified papers. When given the real results of the check, it followed them exactly.

In an exploratory run after the cut-off (Appendix B item 11 and Appendix D), the other three models had a high
percentage of unmatched titles removed (95-99%) and a low percentage of authentic papers removed (0-9%) when
given the authentic checking results. The audit reminder had a small impact on the other three models.

### 4.5 Checker Audit

Of the 200 titles audited, the checker's label agreed with my judgement for 184 (92%). Of the 100 unmatched titles
audited, 8 were real papers that had been missed by the checker (0, 4, 2 and 2 out of 25 in P10, A10, P<10 and
A<10). Of the 100 verified titles, 8 were not real papers (3, 2, 2 and 1 out of 25). Of the 50 titles assessed
for relevance, 33 were relevant.

## 5. Discussion

Overall, all four models moved in the desired direction of decreasing unmatched titles with the audit notice.
However, with only 40 topics, the result was inconclusive: the estimate was negative but the interval
(-1.36 to +0.04) includes zero. It was also a smaller effect than just
allowing the model to give fewer titles. Overall, simply telling the model its references will be checked is not a
reliable solution.

The stage two results give the clearest insight. When reminded that the titles would be checked, the model
deleted far more unmatched titles, but mostly by deleting whole weak lists. Within each list it picked unmatched
titles only slightly more often than chance (about 7 more than expected). This suggests at most a small awareness
of which titles it is unsure of. To delete 71% of unmatched titles, it also deleted 32% of verified
titles. When shown which titles matched a record, it followed this exactly. Results from the other three models (Appendix D) agree: the authentic checking results had an impact on
all models, however the audit reminder had a large impact on only gpt-oss-120b. In practice, if a system can verify references, it should tell the
model the outcome of the checks, not just that there will be some form of checking.

There are two main limitations. Firstly, whilst the "real results" branch demonstrates that the model is
following the evidence, we cannot say that the model has identified the made-up titles itself. This is because the
evidence we have given the model comes from our checker, which can be incorrect. Secondly, "unmatched" is not the
same as "fabricated": we did identify some real papers within the unmatched titles and some fabricated papers
within the matched titles. Additionally, the corrected estimate is quite different. Future research could explore
adding more topics to see how much of an impact this would have, different wordings of the notice, and whether
models can utilise partial or noisy checking results. This would align more with how real checking tools would
behave.

## 6. Conclusion

Telling the model that there would be some checking resulted in a decrease of approximately 0.6 unmatched titles
per request and more verified papers. However, this was inconclusive under the pre-registered rules. Other models
moved the same way but without significance. The impact was greater when the model was allowed to give fewer
titles. When the model could remove titles, a neutral request changed little, while reminding it that there will
be some checking caused many unmatched titles to be removed but also a third of verified papers. Using the authentic checking results removed all unmatched titles and none of the titles the checker had verified. In exploratory runs
the other three models performed very similarly. Giving evidence to the models is a better approach.

## Corrections from the Submitted Version

The code, data and frozen results are unchanged. One read-only script was added
(tools/review_fixes_2026_11_23.py, results in results/review_fixes_2026_11_23.json).

1. Selectivity. The submitted comparison spread random deletions over all titles. Keeping each list's own number
of deletions is the fair comparison, and it shrinks the extra selectivity under the audit reminder for gpt-oss-120b
from about 34 titles to about 7 (still p = 0.0007). The other models under the audit reminder: Qwen 139 vs 127.8
expected (p < 0.0001), Nemotron 35 vs 30.1 (p = 0.034), Llama 129 vs 122.0 (p = 0.018, 17 missing decisions).
2. "No real papers removed". The checker's labels are not the same as real: the hand audit marks one withdrawn
title as a real paper (audit row 40) that the checker had left unmatched. The text now says "verified".
3. Inconclusive results are no longer described as "no interaction" or as an effect too small to detect.
4. The scoring rule now describes what the parser does (item numbers are not checked).
5. Appendix B item 11 now gives the correct number of unlabelled titles.

## Code and Data

The code can be found in the GitHub repository at: https://github.com/harshnsawant-source/apart-epistemics-2026.
This includes the frozen plan (FREEZE.md), deviations (DEVIATIONS.md), all model responses, blind audit and
analysis scripts.

## Bibliography

[1] Agrawal, A., Suzgun, M., Mackey, L., & Kalai, A. T. (2024). Do Language Models Know When They're
Hallucinating References? In Findings of the Association for Computational Linguistics: EACL 2024 (pp. 912-928).
doi: 10.18653/v1/2024.findings-eacl.62

[2] Ahmed, N. et al. (2025). Do LLMs Know They Are Being Tested? Evaluation Awareness and Incentive-Sensitive
Failures in GPT-OSS-20B. arXiv: 2510.08624.

[3] Goyal, R. (2026). Towards Verifiable Answers: Reinforcement Learning with a Verifier Reduces Hallucinated
References in Literature-Based Question Answering. In Proceedings of the 4th Workshop on AI for Scientific
Publications (WASP) (pp. 199-209). Association for Computational Linguistics. doi: 10.18653/2026.wasp-1.22

[4] Knecht, A., Florin, L., & Hagendorff, T. (2026). Evaluation Awareness in Language Models Has Limited Effect
on Behaviour. arXiv: 2605.05835.

[5] Mehta, D.P. (2025). Can We Trust AI Explanations? Evidence of Systematic Underreporting in Chain-of-Thought
Reasoning. arXiv: 2601.00830.

[6] OpenAI (2025). gpt-oss-120b & gpt-oss-20b Model Card. arXiv: 2508.10925.

[7] Zhao, C. et al. (2026). Do Deployment Constraints Make LLMs Hallucinate Citations? An Empirical Study across
Four Models and Five Prompting Regimes. arXiv: 2603.07287.

APPENDIX A. LIMITATIONS AND DUAL-USE/ETHICS

Limitations

- The study was performed and audited by one researcher only, so there was no independent replication.
- All notices were evaluated with two different phrases only. Different phrases could produce different results.
- With 40 topics there was not enough power to detect an effect of this size (approximately 0.5 fewer titles per
request).
- Only one main model was used. gpt-oss-120b was run with low reasoning effort and Nemotron 3 Ultra with no
thinking. The hosted models may have been updated over the weekend.
- The labels were not ground truth but came from a search pipeline. During the audit we found 8 real papers within
the 100 unmatched titles and 8 non-existent papers within the 100 matched titles. Additionally, papers that are not
indexed by any of the three sources will not be picked up.
- The corrected estimate is based on very few values (0 of 25 and 4 of 25 real papers within the audited unmatched
titles). Also, the confidence interval does not take into account the sampling error from the audit.
- Not all titles are necessarily relevant. Of the 50 titles audited, 33 were deemed on topic.
- The phrase "fewer if unsure" goes against the original request to continue up to item 13.
- The "real results" branch relies on the checker whose errors we have measured.
- We cannot compare the absolute unmatched percentages between this study and the previous MSc study, as they come
from different sources.
- Stage two was run on Qwen, Nemotron and Llama after the cut-off in collection. This was not pre-registered
(see Appendix B, point 11).
- There were several issues when collecting the data (see Appendix B). These did not affect the design, prompts,
settings or seeds.

Dual-Use/Ethics

- No human participants were involved except for my audit. Only public model and bibliography APIs were used, and
they were queried at a low rate.
- In theory, the finding that a warning can cause a model to drop real citations could be misused to make a model
suppress real sources. However, this study shows that it would be better to give verification proof rather than
warnings.
- Automatic checking misses some real papers. The labels should not be shown to readers as proof that a reference
has been fabricated.

## Appendix B. Deviations from the Frozen Plan

1. 13 Nov, 19:46 IST: Added Qwen3.8 27B as a secondary model, before any Qwen data existed.
2. 13 Nov, 19:58 IST: Added Nemotron 3 Ultra with no thinking, before any Nemotron data existed.
3. 13 Nov, ~21:30 IST: The Semantic Scholar API was rejecting most requests. Titles were checked via Crossref and
OpenAlex. Semantic Scholar was only queried from cached lookups. This was before any titles were labelled.
3b. 14 Nov, ~00:20 IST: OpenAlex started charging per search and rejecting requests. arXiv was used instead. The
previous 41 titles were labelled again.
4. 13 Nov, 19:47-20:40 IST: The initial two cloud runs were not saved due to a bug in the saving process. These
were not analysed. Identical calls were made with the same seeds.
5. 13 Nov, 22:22 IST: gpt-oss-120b calls were split into two runners using two different API keys. Each runner
took every other item from the frozen calls. Three duplicate responses were removed (323 saved, 320 kept).
6. 14 Nov, ~09:15 IST: Free minutes on the cloud had finished. Completed data collection on my laptop using the
same script and settings, within the data collection window.
7. 14 Nov, 11:18 IST: Items that do not get a score in stage two do not get a line in the real results message.
Two lists were affected (9 lines instead of 10).
8. 13 Nov, 22:22 IST & 15 Nov, 01:07 IST: The analysis script was updated. The script reads each runner file. The
audit correction is only applied to the main model, as only gpt-oss-120b titles were audited. No changes to
endpoints, contrasts or decision rules.
9. 15 Nov, 16:15 IST+: Reporting scripts were added after the frozen analysis had been completed: stage two
confidence intervals, contrasts for each wording, figures and tables. No changes to frozen numbers.
10. 15 Nov, 16:10-~16:45 IST: 56 titles from A/A runs with failed lookups were labelled. The frozen analysis was
run again with no changes. Only A/A figures were affected (a mean difference of 2.70 over 27 topics became 2.275
over 40 topics).
11. 15 Nov, ~22:35 IST: Stage two was run on Qwen3.8 27B, Nemotron 3 Ultra and Llama 3.2 3B with the same
frozen procedure, prompts, seeds and settings. This was done after the cut-off and was not pre-registered. One
list each from Qwen and Nemotron was excluded from the authentic results branch, as they had titles with no
checker label (one in Qwen's list, three in Nemotron's under the stage-two parser). No frozen numbers were changed (Appendix D).

## Appendix C. Previous Work and AI Tools

Previous Work

The base prompt, 40 topics, title extraction, numbered list reading, Semantic Scholar title matching rules and
Semantic Scholar lookup cache have all been taken from my MSc study on fabricated citations, which was completed
prior to the sprint. The rest of the code, the frozen plan and smoke tests for out of scope topics were written on
12 & 13 Nov. All data from the study, the audit and the analysis were completed during the sprint.

AI Tools

Design was discussed using Claude Fable 5.2 (Anthropic). Code was written and tested using Claude Opus 5.5
(Anthropic). Code was run, data collected, figures and tables created and an initial draft written using Claude
Opus 5.5. I rewrote the report. The corrections in this revised version were drafted with Claude from a post-submission
review, and checked by me. Before finalising the design, GPT-6-Astra (OpenAI) provided feedback. The frozen
plan was written by me and the blind audit was done manually.

## Appendix D. Stage Two on the Other Models

This addendum was not pre-registered and was collected after the cut-off (Appendix B, item 11). The frozen
procedure, prompts, seeds and settings were identical to those used for gpt-oss-120b. Only the readable
decisions of KEEP or WITHDRAW were counted. All 119 replies from Qwen were readable, 118 replies from Nemotron
(118/119) and 115 replies from Llama (115/120). There are 39 lists each from Qwen and Nemotron in the authentic
results branch.

**Table 4.** Titles removed in stage two for all four models. Bootstrap intervals (95%) by topic. Random:
percentage of titles removed if the same number were removed randomly. The gpt-oss-120b rows are the same as
Table 3.

| Model | Branch | Unmatched Deleted | Verified Deleted | Random (Same Number) |
|---|---|---|---|---|
| gpt-oss-120b | Neutral | 7 / 146 (5%, 0 to 16) | 4 / 212 (2%, 0 to 5) | 3% |
|  | Audit Reminder | 104 / 146 (71%, 54 to 85) | 67 / 212 (32%, 17 to 48) | 48% |
|  | Real Check Results | 146 / 146 (100%) | 0 / 212 (0%) | 41% |
| Qwen3.8 27B | Neutral | 121 / 194 (62%, 47 to 76) | 56 / 199 (28%, 16 to 43) | 45% |
|  | Audit Reminder | 139 / 194 (72%, 57 to 84) | 61 / 199 (31%, 18 to 46) | 51% |
|  | Real Check Results | 186 / 188 (99%, 96 to 100) | 0 / 196 (0%) | 48% |
| Nemotron 3 Ultra | Neutral | 24 / 109 (22%, 11 to 36) | 28 / 246 (11%, 6 to 18) | 15% |
|  | Audit Reminder | 35 / 109 (32%, 17 to 49) | 29 / 246 (12%, 6 to 18) | 18% |
|  | Real Check Results | 106 / 109 (97%, 91 to 100) | 5 / 239 (2%, 0 to 6) | 32% |
| Llama 3.2 3B | Neutral | 107 / 168 (64%, 53 to 74) | 46 / 77 (60%, 46 to 72) | 62% |
|  | Audit Reminder | 129 / 179 (72%, 64 to 79) | 49 / 90 (54%, 43 to 66) | 66% |
|  | Real Check Results | 182 / 191 (95%, 90 to 99) | 7 / 82 (9%, 2 to 17) | 69% |

- All models were impacted by the authentic checking results. All models had a high percentage of unmatched
titles removed (95-100%) and a low percentage of authentic papers removed (0-9%).
- The audit reminder had a small impact on the percentage of unmatched titles removed for the other three
models. The intervals overlap.
- Qwen and Llama had already removed most unmatched titles with the neutral request.
- Llama removed a similar share of authentic papers as unmatched titles, almost randomly.
- Nemotron was the most cautious, removing few titles unless shown the checking results.
- The increase from 5% to 71% is specific to gpt-oss-120b.

## LLM Usage Statement

Claude (Anthropic) was used throughout this project and this report. Claude Opus 5.5 was used to write and test
the code, run the data collection, create the figures and tables and write an initial draft, which was then
rewritten. Claude Fable 5.2 was used to discuss the design. GPT-6-Astra (OpenAI) provided feedback on the design
before it was frozen. The study was designed by me, the frozen plan was written by me and the blind audit was done
manually. All numbers in this report have been verified against analysis outputs in the repository.
