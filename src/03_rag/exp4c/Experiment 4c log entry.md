### Experiment 4.3 — Claude Project "Capstone RAG": Rules v4 (interjection wording, consistent totals, shorter Q4), Q2, Q4 and Q5 on 2 Excerpts
Date: 2026-12-18

Model: Claude Sonnet 5.5 Medium

Prompt version: v4 - same CONTEXT block as Experiment 4.2, rules changed: rule 8 (for two to three sentences: at most three sentences of at most 30 words, at most two short quotations, no evaluative words), new rule 9 (short spoken calls such as "Bravo!" or "Genau!" count as interjections, only Beifall, Heiterkeit and Unruhe are reactions), new rule 10 (every total must equal the number of listed items, breakdowns must add up). Q1 and Q3 were not run again because these rules do not affect them.

Layer: RAG (structured lookup from the parsed protocol)

**Question 2/Excerpt 1 & Output:**
[exp4c_rag_q2_e1](experiments/experiment_4c/exp4c_rag_q2_e1.md)

**Question 2/Excerpt 2 & Output:**
[exp4c_rag_q2_e2](experiments/experiment_4c/exp4c_rag_q2_e2.md)

**Question 4/Excerpt 1 & Output:**
[exp4c_rag_q4_e1](experiments/experiment_4c/exp4c_rag_q4_e1.md)

**Question 4/Excerpt 2 & Output:**
[exp4c_rag_q4_e2](experiments/experiment_4c/exp4c_rag_q4_e2.md)

**Question 5/Excerpt 1 & Output:**
[exp4c_rag_q5_e1](experiments/experiment_4c/exp4c_rag_q5_e1.md)

**Question 5/Excerpt 2 & Output:**
[exp4c_rag_q5_e2](experiments/experiment_4c/exp4c_rag_q5_e2.md)

**What I noticed:**
- Q5: 12 (Excerpt 1) and 9 (Excerpt 2), both match the gold standard. Q5 Excerpt 2 now names rule 9 as the reason for counting Wurm's closing "Bravo!", and the breakdown of Q5 Excerpt 1 (10 named, 2 unnamed) adds up.
- Q2 Excerpt 2: 10, matches the gold standard. The hedge "if you count 'Ruf bei NEOS: Bravo!' as applause, the total is 9" from Experiment 4.2 is gone, because the call is now counted as an interjection under rule 9.
- Q2 Excerpt 1: 15 instead of 14. The answer counts Holzegger's own call on the way back to her seat ("Natürlich hab ich etwas übers Gold gesagt!") as an interjection and calls it "borderline". The gold standard treats it as the speaker's reply, not as an interjection (Experiments 4 and 4.2 also left it out of the count). The breakdown now adds up (12 named, 3 unnamed, FPÖ 12 + SPÖ 2 + NEOS 1 = 15), so rule 10 worked, and the "13 in total" slip is gone. The wrong total is most likely caused by rule 9, which says that only non-verbal reactions are not interjections.
- Q4: the length rule works. Excerpt 1 has three sentences of 23, 29 and 29 words and two quotations; Excerpt 2 has three sentences of 28, 28 and 26 words but three quotations (limit: two). The evaluative words ("teasing", "mocking") are gone. The price is less description of tone: both answers mostly list who interrupts. Excerpt 1 has no [P-…] IDs any more, Excerpt 2 has two.
- No new gender or name problems. Wurm "male, from the title in the turn header" with [T001], [T021] everywhere; Hafenecker, Hofer, Darmann, Petschnig, Steiner and Kaniak stay "unclear".

**What I will change next (Experiment 4.4):**
- Rule 9: the speaker's own reply (a block that starts with the speaker's own name) is not an interjection and stays out of every total.
- Run Q2 Excerpt 1 (should be 14 again), Q2 Excerpt 2 and Q5 Excerpt 2 (control: should stay at 10 and 9).

---

## Model comparison notes (new rows)

| Model           | Strength observed                                                                                        | Weakness observed                                                                                     |
|-----------------|----------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------|
| Claude (RAG v4) | Exp. 4c: Q2 E2, Q5 E1, Q5 E2 correct, totals and breakdowns add up, Q4 short and neutral                 | Q2 E1 counts the speaker's own reply (15 instead of 14), Q4 E2 has three quotations, less tone detail |
