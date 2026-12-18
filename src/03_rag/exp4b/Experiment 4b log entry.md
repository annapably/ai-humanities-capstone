### Experiment 4.2 — Claude Project "Capstone RAG": Same 5 Questions, Retrieval v2 (person IDs, state secretary, presiding President)
Date: 2026-12-18

Model: Claude Sonnet 5.5 Medium

Prompt version: v3 rules (rule 1 now asks for the ID of every fact: [T…] for a protocol turn, [P-…] for a person record) plus a CONTEXT block from the full protocol (session 101, 14.10.2026). Changes to the context compared with Experiment 4.1: every person line has an ID and says where its facts come from; the state secretary and the presiding President are added when the excerpt addresses them. No language guides or example protocols as project files.

Layer: RAG (structured lookup from the parsed protocol)

**Question 1/Excerpt 1 & Output:**
[exp4b_rag_q1_e1](experiments/experiment_4b/exp4b_rag_q1_e1.md)

**Question 1/Excerpt 2 & Output:**
[exp4b_rag_q1_e2](experiments/experiment_4b/exp4b_rag_q1_e2.md)

**Question 2/Excerpt 1 & Output:**
[exp4b_rag_q2_e1](experiments/experiment_4b/exp4b_rag_q2_e1.md)

**Question 2/Excerpt 2 & Output:**
[exp4b_rag_q2_e2](experiments/experiment_4b/exp4b_rag_q2_e2.md)

**Question 3 & Output:**
[exp4b_rag_q3](experiments/experiment_4b/exp4b_rag_q3.md)

**Question 4/Excerpt 1 & Output:**
[exp4b_rag_q4_e1](experiments/experiment_4b/exp4b_rag_q4_e1.md)

**Question 4/Excerpt 2 & Output:**
[exp4b_rag_q4_e2](experiments/experiment_4b/exp4b_rag_q4_e2.md)

**Question 5/Excerpt 1 & Output:**
[exp4b_rag_q5_e1](experiments/experiment_4b/exp4b_rag_q5_e1.md)

**Question 5/Excerpt 2 & Output:**
[exp4b_rag_q5_e2](experiments/experiment_4b/exp4b_rag_q5_e2.md)

**What I noticed:**
- Counts: Q2 gives 14 (Excerpt 1) and 10 (Excerpt 2), Q5 gives 12 (Excerpt 1) and 9 (Excerpt 2). All four match the gold standard. Q5 Excerpt 2 was 8 in Experiment 4.1: Wurm's closing "Bravo!" is now counted, and no rule about it was changed, so this may be due to the better context or to chance (one run only).
- Citations: every person fact now carries an ID ([P-Wurm], [P-Hafenecker] etc.) and turns are cited with [T…]. Wurm's gender is cited as [T001]/[T021]; the wrong [T007] citation of Experiment 4.1 (Q4 Excerpt 1) is gone. I checked the Q3 quotes ([T000], [T002], [T006], [T010], [T014]) against the protocol and they are accurate.
- State secretary and President: "Frau Staatssekretärin" is now named as Ulrike Königsberger-Ludwig [T000] in both Q1 answers, and "Herr Präsident" as Walter Rosenkranz via the call-up ([T006] for Excerpt 1, [T002] for Excerpt 2).
- Q1 consistency: both excerpts now list the addresses inside interjections (Kaniak's "Merk dir das", Wurm's "Frau Kollegin" in Excerpt 1; Wurm's "NEOS, was ist denn los mit euch?" in Excerpt 2).
- Gender: Wurm is "male, from the title in the turn header" everywhere; people without a title (Kaniak, Darmann, Petschnig, Steiner, Hafenecker, Hofer) stay "unclear". Q1 Excerpt 2 still says Wurm's gender is "inferred from the first name Peter" and only then confirms it from [P-Wurm], which goes against the rule of not guessing from first names.
- Q2 Excerpt 1: the total of 14 is right, but the answer starts with "13 in total" and corrects itself later, and the summary says "10 named, 4 unnamed (1 SPÖ, 3 FPÖ)". The listed items give 11 named and 3 unnamed (1 SPÖ, 2 FPÖ), which matches the gold standard. The breakdown does not add up to its own list.
- Q2 Excerpt 2: 10 is right, but the answer adds "if you count 'Ruf bei NEOS: Bravo!' as applause, the total is 9". The gold standard counts it, so the hedge is not needed.
- Q3: still opens with "your file contains no excerpt", which is harmless but unnecessary, since Q3 has no excerpt by design. Only grammatical gender differences were found; Bures has one turn, so no comparison of a female and a male President is possible.
- Q4: both answers are still one long block with many quotations, and still use evaluative wording ("teasing", "mocking", "argumentative"), which conflicts with rule 6.

**What I will change next (Experiment 4.3):**
- Rule 9: short spoken calls such as "Bravo!" or "Genau!" count as interjections.
- Rule 10: every total must equal the number of listed items.
- Rule 8: for two to three sentences, at most three sentences of at most 30 words, at most two short quotations, no evaluative words.
- Run only Q2, Q4 and Q5 on both excerpts, since Q1 and Q3 are not affected by these rules.

---

## Model comparison notes (new rows)

| Model           | Strength observed                                                                                                        | Weakness observed                                                                                                  |
|-----------------|--------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------|
| Claude (RAG v2) | Exp. 4b: All four counts match the gold standard, every person fact has an ID, state secretary and President are named  | Q2 E1 breakdown (named/unnamed) does not add up, Q1 E2 uses the first name for gender, Q4 as run-on sentences     |
