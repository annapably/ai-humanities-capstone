# Experiment 4: RAG Question 3

---

**Experiment:** 4 (RAG: protocol context retrieved from the full protocol, Claude Project "Capstone RAG", no project files)

**Model:** Claude Sonnet 5.5, Medium Setting

**Settings:** new chat per run

**Date:** 18.12.2026

**Instructions:** You analyse excerpts from the stenographic protocols of the Austrian National Council. On request, please annotate forms of address towards the speaker, interjections ("Zwischenrufe") and calls to order ("Ordnungsrufe").

Rules:
1. Annotate and count only the excerpt. A CONTEXT block taken from the full protocol may be provided. Use it only to look up facts (name, party, gender, title, who spoke before) and always give the ID in square brackets, e.g. [T004], when you rely on it. Anything marked OUTSIDE THE EXCERPT is never counted as part of the excerpt.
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

**Result:** Short answer: In this excerpt the President uses one consistent formula: "Herr/Frau Abgeordneter/Abgeordnete" plus the surname, with the title "Dr." and first names left out. The only gender difference is grammatical (Herr/Frau, -er/-e). The same wording is used for both groups.
Note on scope: The excerpt contains only the President's turns from the CONTEXT block, so I can describe only what appears there. Every President turn below is cited by ID.
1. Men (Herr Abgeordneter + surname)

* "Als Nächster zu Wort gemeldet: Herr Abgeordneter Seemayer. Eingemeldete Redezeit: 4 Minuten. – Bitte, Herr Abgeordneter." [T002]. Rosenkranz (m) addresses Michael Seemayer (SPÖ, m).
* "Nächster Redner: Herr Abgeordneter Kühberger." [T004]. Addressed: Andreas Kühberger (ÖVP, m).
* "Als Nächster zu Wort gemeldet: Herr Abgeordneter Kocevar. [...] Sie sind am Wort." [T012]. Addressed: Wolfgang Kocevar (SPÖ, m).
* "Herr Abgeordneter Wurm, Sie sind am Rednerpult und gelangen zu Wort. – Bitte." [T000]. Here President Bures (f) addresses Peter Wurm (FPÖ, m) in the same way.

2. Women (Frau Abgeordnete + surname)

* "Als Nächste zu Wort gemeldet: Frau Abgeordnete Heiß. [...] – Bitte, Frau Abgeordnete." [T010]. Addressed: Elisabeth Heiß (FPÖ, f).
* "Nächste Rednerin: Frau Abgeordnete Tina Angela Berger, 3 Minuten eingemeldete Redezeit. – Bitte schön." [T014]. This is the one case where the full name appears.
* "Frau Abgeordnete Holzegger mit 3 Minuten Redezeit." [T006]. Addressed: Ines Holzegger (NEOS, f).

3. Observations

* Gender marking: The introduction changes with the speaker's gender: "Als Nächster" / "Nächster Redner" for men, "Als Nächste" / "Nächste Rednerin" for women. "Herr … Abgeordneter" becomes "Frau … Abgeordnete". The structure (title, surname, time allotted, "Bitte") is otherwise identical.
* Academic titles: The excerpt gives Alma Zadić as "Dr. Alma Zadić, LL.M." [T008] and Michael Oberlechner as "MA" [T018], and gives Thomas Elian as "Ing." [T022]. In the President's address they are left out: "Frau Abgeordnete Zadić" [T008], "Herr Abgeordneter Oberlechner" [T018], "Herr Abgeordneter Elian" [T022]. This applies to both genders in the cases shown.
* Party names: The President does not name the party when addressing a speaker in these turns.
* Formal register: The "Sie" form is used throughout, and the President says "Bitte" (in two cases "Bitte schön", [T014]) as the invitation to speak.
* Collective address: In the vote, the President says "Ich bitte jene Damen und Herren, die hiefür eintreten [...]" [T027]. This is a gendered pair, women and men named separately.
* Other form of address: In [T006], the President says "Ich muss Sie auch enttäuschen [...]. Die Abgeordneten sind Herren und Frauen ihrer selbst" and speaks of "Redner:innen". This is not an address to a single speaker. It shows that the President also uses gendered collective terms, here in the form of a gender-inclusive "Redner:innen".
* "Rednerinnen- und Rednerpult": This phrase appears in the stage direction of [T008], so it comes from the protocol's recording and not from the President's speech.

4. Limits of the evidence

* Only about 15 President turns are available, so I cannot say how common these formulas are in other sessions or with other Presidents beyond the two shown here (Bures and Rosenkranz).
* Whether the omission of titles is a fixed rule or only a pattern in these turns cannot be decided from this excerpt.
* The gender of all speakers comes from the CONTEXT block (f/m labels) and, in the President's turns, from the forms "Herr"/"Frau" themselves. It is not guessed.
