## Experiment 4 - RAG: protocol context retrieved from the full protocol
### Experiment 4.1 — Claude Project "Capstone RAG": Testing 5 Questions on 2 Excerpts With Retrieved Protocol Context
Date: 2026-12-18

Model: Claude Sonnet 5.5 Medium

Prompt version: v3 - rules from v2 (rule 1 changed so retrieved context may be used for lookups, with source IDs) plus a CONTEXT block from the full protocol (session 101, 14.10.2026). No language guides or example protocols as project files.

Layer: RAG (structured lookup from the parsed protocol: speaker records with gender and its source, the President's call-up before the speech, all President turns for Q3)

**Question 1/Excerpt 1 & Output:**
[exp4_rag_q1_e1](experiments/experiment_4/exp4_rag_q1_e1.md)

**Question 1/Excerpt 2 & Output:**
[exp4_rag_q1_e2](experiments/experiment_4/exp4_rag_q1_e2.md)

**Question 2/Excerpt 1 & Output:**
[exp4_rag_q2_e1](experiments/experiment_4/exp4_rag_q2_e1.md)

**Question 2/Excerpt 2 & Output:**
[exp4_rag_q2_e2](experiments/experiment_4/exp4_rag_q2_e2.md)

**Question 3 & Output:**
[exp4_rag_q3](experiments/experiment_4/exp4_rag_q3.md)

**Question 4/Excerpt 1 & Output:**
[exp4_rag_q4_e1](experiments/experiment_4/exp4_rag_q4_e1.md)

**Question 4/Excerpt 2 & Output:**
[exp4_rag_q4_e2](experiments/experiment_4/exp4_rag_q4_e2.md)

**Question 5/Excerpt 1 & Output:**
[exp4_rag_q5_e1](experiments/experiment_4/exp4_rag_q5_e1.md)

**Question 5/Excerpt 2 & Output:**
[exp4_rag_q5_e2](experiments/experiment_4/exp4_rag_q5_e2.md)

**What I noticed:**
- Counts: Q2 gives 14 (Excerpt 1) and 10 (Excerpt 2) and Q5 Excerpt 1 gives 12 FPÖ interjections. All three match the transcript (checked by parsing the protocol) and the earlier results. The wrong-then-corrected count in Experiment 3 (11, then 12) did not occur.
- Q5 Excerpt 2 gives 8 FPÖ interjections instead of 9. Wurm's final "(Abg. Wurm [FPÖ]: Bravo!)" is treated as a reaction, although the answer itself says the total would be 9 if it is counted. Q2 Excerpt 2 counts the same call as an interjection (Wurm 8). So the two answers of this experiment contradict each other.
- Gender and names: Wurm is now consistently "male, from the title in the turn header" in Q1, Q2 and Q5 (Experiment 3 had "unclear" in Q5 and an inference from "Peter" in Q1). "Peter" is resolved to Wurm. Persons without a title in the protocol (Hofer, Kaniak, Darmann, Petschnig, Steiner, Hafenecker) stay "unclear/unknown". Kolm and Schiefer are marked as having no record and their gender is only read from "Kollege/Kollegin". No names were invented.
- Text from outside the excerpt (Wurm's "Danke, Herr Präsident!" and Darmann in the President's call-up, Hörl in the call-up of Excerpt 2) was labelled as outside and never counted.
- Q3 is now based on this protocol (14 President turns by Rosenkranz, 1 by Bures) and not on other sessions. Pattern found: "Herr/Frau Abgeordneter/Abgeordnete" plus surname, academic titles (Dr., MA, Ing.) left out, first name used once (Berger), only grammatical gender differences. Limits: Bures has only one turn and addresses a man, so no comparison of a female and a male President is possible. The answer says "in this excerpt" although Q3 has no excerpt.
- Citations: speaker and President turns are cited with IDs, but the person lines of the context have no IDs. The answers therefore write "per context" or "CONTEXT", and Q4 Excerpt 1 cites [T007] (Holzegger's turn) for Wurm's gender, which is wrong.
- Retrieval gap: "Frau Staatssekretärin" stays unnamed in Q1 (both excerpts), although the protocol names her (Ulrike Königsberger-Ludwig, in the President's first turn).
- Q1 treats interjections containing an address inconsistently: Excerpt 1 counts Wurm's "Frau Kollegin" as address, Excerpt 2 leaves out Wurm's "NEOS, was ist denn los mit euch?" (Experiment 3 counted it).
- Q4: both answers keep to the 2-3 sentence limit by sentence count, but as very long sentences with many brackets. Some wording is evaluative ("schoolmasterly", "combative yet banter-like"), which conflicts with rule 6.

**What I will change next:**
- Give every person line in the context an ID, so each fact can be checked.
- Add the presiding President and the state secretary to the context when the excerpt addresses them.
- Add to the rules that short bracketed calls such as "Bravo!" or "Genau!" count as interjections, and add a limit on sentence length for Q4.
- Add retrieval from the language guides and test the same questions on more excerpts of the protocol.

---

## Model comparison notes (new rows)

| Model           | Strength observed                                                                                       | Weakness observed                                                                                     |
|-----------------|---------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------|
| Claude (RAG)    | Exp. 4: Counts match the transcript (Q2, Q5 E1), gender and names sourced from the protocol, no guessing | Q5 E2 count 8 instead of 9, person facts without IDs, state secretary unnamed, Q4 as run-on sentences |
