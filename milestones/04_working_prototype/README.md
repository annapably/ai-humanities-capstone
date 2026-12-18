# Milestone 4 — Working Prototype
**Due: 18.12.2026**

Share your working system with peers for testing and critique.

---

## What to include here

1. **How to run your system** — copy your quick-start instructions from the root README and adapt them.
2. **What it does** — one paragraph describing what a user can do with it.
3. **Which layer(s) you built** — baseline LLM / prompted LLM / RAG / agents.
4. **Known issues** — anything you know is broken or incomplete before the peer review.

---

## How to run

Option A: statistics page (no installation)

```bash
Open the attached HTML site (Nationalrat excerpt statistics.html) in a browser.
1. Choose one of the two excerpts. Excerpt 1 is a speech by Ines Holzegger (NEOS). Excerpt 2 is a speech by Michael Seemayer (SPÖ).
2. The page then shows statistics for the five questions: forms of address (Q1), interjections (Q2), how the President addresses speakers (Q3), the tone of address and interruption (Q4) and the interjections from the FPÖ (Q5).
3. You can see who interjects and how often, which party they belong to, where in the speech the calls fall, and how the tone is distributed.
```

Option B: RAG scripts (Layer 3)
```bash

1. pip install -r requirements.txt
2. Put the protocol PDF (…20_55_23_01033634) in data/raw/stenographic_protocols/
3. python src/03_rag/ingest.py   (builds the index and the parsed protocol)
4. Add ANTHROPIC_API_KEY=... to .env, then:
   python src/03_rag/query.py "Which interjections come from FPÖ members?" --excerpt data/raw/milestone3_excerpt1.txt
   (requires own API key, still working on that)
5. Open "Nationalrat excerpt statistics.html" in a browser for the statistics page.
```

## What the system does

Our capstone project, "For the Record: Address and Gender in the Parliament", asks how an AI annotates forms of address and interruptions in the stenographic protocols of the Austrian Nationalrat. We tested several AI systems with the same five questions on two short excerpts. Their answers are long texts that are hard to compare. This page turns the answers into numbers and charts, so patterns can be seen at a glance and checked against the original.

- The numbers come from the AI's answers, not from our own annotation. The AI's output is in experiments_output.docx.
- The counts of interjections were also checked against the transcript text of the protocol.
- The tone categories are our grouping of the AI's own wording for each interjection. "Uncertain" means that the AI itself said the text can be read in more than one way.
- Gender and tone are given only as far as they can be recognised from the text.


## Layers implemented

- [x] Baseline LLM (`src/01_baseline_llm/`) -> part of 03_first_experiments
- [x] Prompt engineering (`src/02_prompt_engineering/`) -> part of 03_first_experiments
- [x] RAG (`src/03_rag/`) -> new: part of 04_working_prototype
- [ ] Agents (`src/04_agents/`)

## Known issues / limitations

- The page covers two excerpts from one protocol. It shows how one AI answered, not what is true for parliament in general. Results will only be representative once the method is applied to many protocols.

### Disclaimer:
- Source documents can already be found in data/raw from previous milestone (3).
- RAG base done, ingest-pipeline works (tested: 596 chunks, size 1200, overlap 200), query-pipeline TBC since we do not have an API key yet, was not run end-to-end yet. The RAG results come from Experiments 4 to 4d, run manually in a Claude Project.
