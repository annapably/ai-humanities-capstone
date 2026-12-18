### Experiment 4.4 — Claude Project "Capstone RAG": Rules v5 (the speaker's own reply is not an interjection), Q2 and Q5
Date: 2026-12-18

Model: Claude Sonnet 5.5 Medium

Prompt version: v5 - same CONTEXT block as Experiments 4.2 and 4.3, rules as in v4 with one addition in rule 9: a call by the speaker of the excerpt itself (a block that starts with the speaker's own name) is not an interjection, is mentioned as "the speaker's own reply" and stays out of every total.

Layer: RAG (structured lookup from the parsed protocol)

**Question 2/Excerpt 1 & Output:**
[exp4d_rag_q2_e1](experiments/experiment_4d/exp4d_rag_q2_e1.md)

**Question 2/Excerpt 2 & Output:**
[exp4d_rag_q2_e2](experiments/experiment_4d/exp4d_rag_q2_e2.md)

**Question 5/Excerpt 2 & Output:**
[exp4d_rag_q5_e2](experiments/experiment_4d/exp4d_rag_q5_e2.md)

**What I noticed:**
- Q2 Excerpt 1: 14 again, matching the gold standard. Holzegger's own call ("Natürlich hab ich etwas übers Gold gesagt!") is listed under "Not counted" as the speaker's own reply. Breakdown: 11 named (Wurm 5, Kaniak 2, Matznetter, Darmann, Petschnig, Steiner 1 each), 3 unnamed (SPÖ 1, FPÖ 2), by party FPÖ 12 and SPÖ 2. Everything adds up and matches the transcript. This fixes the 15 of Experiment 4.3 and the wrong named/unnamed split (10/4) of Experiment 4.2.
- Q2 Excerpt 2: 10 (Wurm 8, Hafenecker 1, NEOS group 1; 9 named, 1 unnamed), matching the gold standard. "Ruf bei NEOS: Bravo!" and Wurm's closing "Bravo!" are both counted.
- Q5 Excerpt 2: 9 (Wurm 8, Hafenecker 1), matching the gold standard, with the "Bravo!" counted under rule 9. This is the third run in a row (4.2, 4.3, 4.4) in which this count is right.
- IDs: every person fact has a [P-…] ID and every turn a [T…] ID, as in Experiments 4.2 and 4.3. Wurm's gender is cited as [T001], [T021].
- Remaining small points: Q5 Excerpt 2 describes Wurm's "Billiger!" as a reaction to "rounding would make fuel more expensive", which is slightly more than the excerpt says; the tone of Wurm's calls is, as before, marked "unclear" where the text gives no stage direction.

**Summary of the experiments 4 to 4.4 (counts against the gold standard):**

| Answer | 4 | 4.2 | 4.3 | 4.4 | Gold |
|---|---|---|---|---|---|
| Q2 Excerpt 1 | 14 | 14 (breakdown wrong) | 15 | 14 | 14 |
| Q2 Excerpt 2 | 10 | 10 (hedge "or 9") | 10 | 10 | 10 |
| Q5 Excerpt 1 | 12 | 12 | 12 | not run | 12 |
| Q5 Excerpt 2 | 8 | 9 | 9 | 9 | 9 |

**What I will change next:**
- Test the same method on excerpts from other protocols (sessions 96, 99, 103) with counts checked by hand.
- Add retrieval from the language guides (guide 1 needs OCR first).
