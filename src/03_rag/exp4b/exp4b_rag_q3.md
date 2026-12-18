# Experiment 4b: RAG Question 3

---

**Experiment:** 4b (RAG v2: person IDs, state secretary and presiding President added to the context; RAG: protocol context retrieved from the full protocol, Claude Project "Capstone RAG", no project files)

**Model:** Claude Sonnet 5.5, Medium Setting

**Settings:** new chat per run

**Date:** 18.12.2026

**Instructions:** You analyse excerpts from the stenographic protocols of the Austrian National Council. On request, please annotate forms of address towards the speaker, interjections ("Zwischenrufe") and calls to order ("Ordnungsrufe").

Rules:
1. Annotate and count only the excerpt. A CONTEXT block taken from the full protocol may be provided. Use it only to look up facts (name, party, gender, title, who spoke before) and always give the ID in square brackets when you rely on it: [T004] for a protocol turn, [P-Wurm] for a person record. Cite the ID that appears in the context, never another one. Anything marked OUTSIDE THE EXCERPT is never counted as part of the excerpt.
2. First quote the passage verbatim (in quotation marks), then give your interpretation.
3. For each passage, state: who speaks or calls out (name, gender, party if provided), who is addressed, and the type (address / interjection / call to order / reaction).
4. If something is unclear (e.g. a missing name or party), write "unclear" and do not guess. If the CONTEXT states the missing fact, use it and name the source; say whether the gender comes from a title in the protocol or is only inferred.
5. If the text is not sufficient to answer the question, say so explicitly.
6. Describe language only. Do not evaluate persons or parties.
7. When needed, also consider whether an interjection / reaction is genuine or implicitly sarcastic.
8. Keep to the length the question asks for.

**Retrieved context:**

- (PRESIDENT TURN) [T000] Präsidentin Doris Bures, f, RN/176 → next speaker: Peter Wurm (FPÖ, m): “Damit kommen wir zum 18. Punkt unserer heutigen Tagesordnung. Auf eine mündliche Berichterstattung wurde verzichtet. Ich begrüße Frau Staatssekretärin Ulrike Königsberger-Ludwig im Hohen Haus. Herr Abgeordneter Wurm, Sie sind am Rednerpult und gelangen zu Wort. – Bitte.”
- (PRESIDENT TURN) [T002] Präsident Dr. Walter Rosenkranz, m, RN/177 → next speaker: Michael Seemayer (SPÖ, m): “Als Nächster zu Wort gemeldet: Herr Abgeordneter Seemayer. Eingemeldete Redezeit: 4 Minuten. – Bitte, Herr Abgeordneter. (Zwischenruf des Abg. Hörl [ÖVP].)”
- (PRESIDENT TURN) [T004] Präsident Dr. Walter Rosenkranz, m, RN/178 → next speaker: Andreas Kühberger (ÖVP, m): “Nächster Redner: Herr Abgeordneter Kühberger. Eingemeldete Redezeit: 5 Minuten. (Abg. Wurm [FPÖ]: Jetzt erzähl es einmal! Wie geht das mit dem Gold?)”
- (PRESIDENT TURN) [T006] Präsident Dr. Walter Rosenkranz, m, RN/180 → next speaker: Ines Holzegger (NEOS, f): “Herr Abgeordneter Kühberger, Sie haben mich im Zuge Ihrer Rede mehrmals zu dem einen oder anderen aufgefordert. Ich möchte Ihnen nur sagen, dass wenn hier über Anträge aus dem Konsumentenschutzausschuss berichtet wird, alles, was aus dem Ausschuss an Dingen kommt, in ständiger Praxis zur Sache dazugehört (Abg. Wurm [FPÖ]: Danke, Herr Präsident!); nicht nur der konkrete Antrag, sondern auch Fragen, die sich aus dem Ausschuss selbst ergeben. Das ist an sich durchgängige Praxis. Ich muss Sie auch enttäuschen, was die Macht jedes Präsidenten, der hier den Vorsitz führt, betrifft. Die Abgeordneten sind Herren und Frauen ihrer selbst und können entscheiden, wobei sie zuhören und wobei nicht. Ich kann sie zu nichts auffordern. Ich halte es aber für sinnvoll, dass die Abgeordneten den Ausführungen der Redner:innen – sowohl hier am Rednerpult als auch von der Regierungsbank – aufmerksam zuhören, denn es kann für alle etwas für ihre politischen, zukünftigen Entscheidungen bringen. (Zwischenruf des Abg. Darmann [FPÖ].) Damit man dem am Rednerpult Gesagten auch wieder weiterhin zuhören kann, darf ich jetzt um die nächste Wortmeldung ersuchen: Frau Abgeordnete Holzegger mit 3 Minuten Redezeit.”
- (PRESIDENT TURN) [T008] Präsident Dr. Walter Rosenkranz, m, RN/181 → next speaker: Dr. Alma Zadić, LL.M. (Grüne, f): “Nächste Rednerin: Frau Abgeordnete Zadić. Eingemeldete Redezeit: 3 Minuten. (Abg. Wurm [FPÖ]: Alma, sprich übers Gold! Alma! – Abg. Zadić [Grüne] – auf dem Weg zum Rednerinnen- und Rednerpult –: Ja, das hätte ich auch vorbereitet!)”
- (PRESIDENT TURN) [T010] Präsident Dr. Walter Rosenkranz, m, RN/182.2 → next speaker: Elisabeth Heiß (FPÖ, f): “Der Entschließungsantrag ist ausreichend unterstützt. Er wurde in seinen Grundzügen erläutert und aufgrund seines Umfanges auch bereits an die Abgeordneten verteilt. Er steht damit auch mit in Verhandlung. Als Nächste zu Wort gemeldet: Frau Abgeordnete Heiß. Eingemeldete Redezeit: 3 Minuten. – Bitte, Frau Abgeordnete.”
- (PRESIDENT TURN) [T012] Präsident Dr. Walter Rosenkranz, m, RN/183 → next speaker: Wolfgang Kocevar (SPÖ, m): “Als Nächster zu Wort gemeldet: Herr Abgeordneter Kocevar. Eingemeldete Redezeit: 3 Minuten. – Bitte, Herr Abgeordneter. Sie sind am Wort.”
- (PRESIDENT TURN) [T014] Präsident Dr. Walter Rosenkranz, m, RN/184 → next speaker: Tina Angela Berger (FPÖ, f): “Nächste Rednerin: Frau Abgeordnete Tina Angela Berger, 3 Minuten eingemeldete Redezeit. – Bitte schön.”
- (PRESIDENT TURN) [T016] Präsident Dr. Walter Rosenkranz, m, RN/185 → next speaker: Bernhard Herzog (SPÖ, m): “Nächster Redner: Herr Abgeordneter Herzog. Eingemeldete Redezeit: 3 Minuten. – Bitte.”
- (PRESIDENT TURN) [T018] Präsident Dr. Walter Rosenkranz, m, RN/186 → next speaker: Michael Oberlechner, MA (FPÖ, m): “Als Nächster zu Wort gemeldet: Herr Abgeordneter Oberlechner. 3 Minuten eingemeldete Redezeit.”
- (PRESIDENT TURN) [T020] Präsident Dr. Walter Rosenkranz, m, RN/187 → next speaker: Peter Wurm (FPÖ, m): “Nächster Redner: Herr Abgeordneter Wurm, zweite Wortmeldung, 1 Minute eingestellte Redezeit. – Bitte, Herr Abgeordneter. (Abg. Stögmüller [Grüne]: Enzian! – Zwischenrufe der Abgeordneten Koza [Grüne] und Schallmeiner [Grüne].)”
- (PRESIDENT TURN) [T022] Präsident Dr. Walter Rosenkranz, m, RN/188 → next speaker: Ing. Thomas Elian (ÖVP, m): “Als Nächster zu Wort gemeldet: Herr Abgeordneter Elian. Eingemeldete Redezeit: 4 Minuten.”
- (PRESIDENT TURN) [T024] Präsident Dr. Walter Rosenkranz, m, RN/189 → next speaker: Franz Hörl (ÖVP, m): “Nächste Wortmeldung: Herr Abgeordneter Hörl, 1 Minute eingemeldete Redezeit.”
- (PRESIDENT TURN) [T026] Präsident Dr. Walter Rosenkranz, m, RN/190: “Zu Wort ist nun niemand mehr gemeldet. Die Debatte ist geschlossen. Wünscht der Herr Berichterstatter ein Schlusswort? – Das ist nicht der Fall. Abstimmung”
- (PRESIDENT TURN) [T027] Präsident Dr. Walter Rosenkranz, m, RN/191: “Wir sind im Abstimmungsvorgang. Wir kommen jetzt zur Abstimmung über die dem Ausschussbericht 629 der Beilagen angeschlossene Entschließung betreffend „besseren Schutz von Konsumentinnen und Konsumenten vor unseriösen Praktiken beim mobilen Goldankauf“. Ich bitte jene Damen und Herren, die hiefür eintreten, um ein Zeichen der Zustimmung. – Das ist mit Mehrheit angenommen. (xx/E) Wir gelangen nunmehr zur Abstimmung über den Entschließungsantrag der Abgeordneten Dr. Alma Zadić, Kolleginnen und Kollegen betreffend „besseren Schutz von Konsumentinnen und Konsumenten vor unseriösen Praktiken beim mobilen Goldankauf“. Ich bitte jene Damen und Herren, die für den Entschließungsantrag sind, um ein Zeichen der Zustimmung. – Das ist die Minderheit, abgelehnt.”

**Question:** 3 – How does the President of the Austrian National Council usually address speakers? Give examples and say whether the form of address differs for women and men.

---

**Result:** **Note first:** your file has only the CONTEXT block and the question. It contains no excerpt to annotate. So nothing below is counted as "excerpt" material. Every observation comes from the president turns in the CONTEXT, and I give the turn ID for each one. If you meant to include an excerpt, send it and I'll annotate it separately.

**The usual pattern: "Herr/Frau Abgeordnete(r)" + surname**

All examples below are **addresses**. The speaker is the President: Dr. Walter Rosenkranz (m) in all turns except T000, where it is Doris Bures (f). The person addressed is the next speaker.

| Addressed (gender, party) | Verbatim | ID |
|---|---|---|
| Peter Wurm (m, FPÖ) | "Herr Abgeordneter Wurm, Sie sind am Rednerpult und gelangen zu Wort." | [T000] |
| Michael Seemayer (m, SPÖ) | "Herr Abgeordneter Seemayer. […] – Bitte, Herr Abgeordneter." | [T002] |
| Wolfgang Kocevar (m, SPÖ) | "Herr Abgeordneter Kocevar. […] – Bitte, Herr Abgeordneter. Sie sind am Wort." | [T012] |
| Ines Holzegger (f, NEOS) | "Frau Abgeordnete Holzegger mit 3 Minuten Redezeit." | [T006] |
| Elisabeth Heiß (f, FPÖ) | "Frau Abgeordnete Heiß. […] – Bitte, Frau Abgeordnete." | [T010] |
| Tina Angela Berger (f, FPÖ) | "Frau Abgeordnete Tina Angela Berger, […] – Bitte schön." | [T014] |

The same form appears for Kühberger [T004], Zadić [T008], Herzog [T016], Oberlechner [T018], Wurm [T020], Elian [T022] and Hörl [T024].

**Recurring features**
- **The name always comes with the function title.** The usual form is surname only. The one exception is "Tina Angela Berger" [T014], where the full name is used; the context gives no reason for this.
- **Academic titles are dropped.** "Dr. Alma Zadić, LL.M." is called "Frau Abgeordnete Zadić" [T008]. "Ing. Thomas Elian" is called "Herr Abgeordneter Elian" [T022].
- **Short follow-ups:** "– Bitte." [T000, T016], "– Bitte schön." [T014], or "Bitte, Herr/Frau Abgeordnete(r)" [T002, T010, T012, T020].
- **Formal "Sie"** when speaking to someone directly: "Sie sind am Wort" [T012]. In [T006] the President speaks to the previous speaker: "Herr Abgeordneter Kühberger, Sie haben mich im Zuge Ihrer Rede mehrmals …".

**Does it differ for women and men?**
Only in grammatical gender. The structure of the address is the same for both:
- "Herr Abgeordneter" vs. "Frau Abgeordnete"
- "Als Nächster zu Wort gemeldet" [T002, T012] vs. "Als Nächste zu Wort gemeldet" [T010]
- "Nächster Redner" [T004, T016, T020] vs. "Nächste Rednerin" [T008, T014]
- Some formulas are gender-neutral: "Nächste Wortmeldung" [T024], and the plural "Redner:innen" [T006].

The gender of each speaker comes from the protocol's own title (Herr/Frau) and matches the f/m tags in the CONTEXT. None of it is inferred. Female presidents can't be compared, because there is only one Bures turn [T000], and her form matches Rosenkranz's.
