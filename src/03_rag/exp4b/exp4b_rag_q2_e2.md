# Experiment 4b: RAG Question 2 Extract 2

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

- (PERSON) Speaker of the excerpt: [P-Seemayer] Michael Seemayer, party SPÖ, role MP, gender m, gender source: title in turn header; turn header in [T003]. Protocol position: turn [T003], RN/178, page 5, time 21.02.
- (PERSON) Person named in the excerpt: [P-Hafenecker] Hafenecker, party FPÖ, role MP, gender unknown; appears in the protocol only as a caller (no turn header, no title)
- (PERSON) Person named in the excerpt: [P-Hofer] Hofer, party NEOS, role MP, gender unknown; appears in the protocol only as a caller (no turn header, no title)
- (PERSON) Person named in the excerpt: [P-Kocevar] Wolfgang Kocevar, party SPÖ, role MP, gender m, gender source: title in turn header; turn header in [T013]
- (PERSON) Person named in the excerpt: [P-Wurm] Peter Wurm, party FPÖ, role MP, gender m, gender source: title in turn header; turn header in [T001], [T021]
- (PERSON) State secretary named in this debate (the excerpt addresses the office without a name): [P-Königsberger-Ludwig] Ulrike Königsberger-Ludwig, party —, role State secretary, gender f, gender source: “Frau Staatssekretärin Ulrike Königsberger-Ludwig”; named in [T000]
- (PERSON) Presiding President at this point of the debate (the excerpt addresses the chair without a name; last President turn before the speech is [T002]): [P-Rosenkranz] Walter Rosenkranz, party —, role President, gender m, gender source: title in turn header; turn header in [T002], [T004], [T006]
- (OUTSIDE THE EXCERPT) [T002] The President's call-up just before the speech (Präsident Dr. Walter Rosenkranz, m, RN/177): “Als Nächster zu Wort gemeldet: Herr Abgeordneter Seemayer. Eingemeldete Redezeit: 4 Minuten. – Bitte, Herr Abgeordneter. (Zwischenruf des Abg. Hörl [ÖVP].)” — reactions inside this call-up: interjection: Hörl

**Question:** 2 – Do interjections occur in this excerpt and what are they? For each instance, please state who calls out (name, gender, party) and what is said. Finish with the total number.

Abgeordneter Michael Seemayer (SPÖ): Danke, Herr Präsident! Frau Staatssekretärin! Eines muss man vielleicht gleich klarstellen: Es geht ja nicht um einen illegalen Goldankauf. – Ich weiß ja nicht, ob du (in Richtung Abg. Wurm [FPÖ]), Peter, etwas mit illegalen Goldankäufen zu tun hast, aber illegaler Goldankauf ist per se verboten. (Heiterkeit des Abg. Hofer [NEOS].) Also es geht eher um die derzeit legalen Möglichkeiten, Gold anzukaufen. Eines möchte ich aber kurz noch klären: Es sind natürlich viele Anträge im Ausschuss diskutiert worden – dort haben wir es ja auch diskutiert --, andere Anträge haben es da vielleicht nicht hineingeschafft. (Abg. Wurm [FPÖ]: Einer hat's geschafft! Einer!) Ich sage einmal, einer hat es geschafft, andere vielleicht nicht, weil sie vielleicht auch nicht so brauchbar waren. Die dritte Dezimalstelle bei den Tankstellen gibt es nicht per Gesetz, sondern das machen die Tankstellen immer noch freiwillig. Es ist nicht verboten, dass man mehrere Dezimalstellen bei Preisen ausweist. Schau dir einmal deine Stromrechnung an – ich habe mir meine angeschaut, da gibt es sechs Dezimalstellen bei den Strompreisen. (Abg. Wurm [FPÖ]: Die Tankstellen machen sieben!) Ich bin froh, dass nicht gerundet wird, denn wenn man bei den Tankstellen mathematisch runden würde, würde es in Wirklichkeit teurer werden (Abg. Wurm [FPÖ]: Billiger!), nicht billiger. Wenn hinten ein Neuner steht, geht es meistens nach oben und nicht nach unten, das sagen Arbö und ÖAMTC übrigens auch. (Abg. Wurm [FPÖ]: Billiger! Der Neuner kommt eine Stelle vor!) Worum geht es aber in dem Antrag, der es ins Parlament geschafft hat? – Da geht es nicht um den illegalen Goldankauf – der ist per se verboten --, es geht um die legalen Möglichkeiten, Gold zu verkaufen, zu verwerten. Es geht darum, dass der Goldpreis in den vergangenen Monaten historische Höhen erreicht hat, die Marke von 4 000 Dollar je Unze teilweise überschritten hat. (Abg. Wurm [FPÖ]: Ich habe kein Gold, ich weiß es nicht!) Gemeinsam mit der hohen Inflation und der Teuerung der letzten Jahre verspüren viele einen zusätzlichen Liquiditätsbedarf. Diese Entwicklung hat einem oft fragwürdigen Geschäftsmodell entsprechend Aufwind verschafft, nämlich dem mobilen, kurzfristig agierenden Goldankauf. Vielleicht ist Ihnen das schon einmal aufgefallen oder Sie sind schon einmal über Inserate oder Flugblätter gestolpert oder auch Werbeanzeigen in sozialen Medien (Abg. Wurm [FPÖ]: Wie geht das jetzt noch einmal genau?), in denen sogenannte Goldankäufer Gold und andere Edelmetalle zu Spitzenpreisen kaufen wollen (Zwischenruf des Abg. Hafenecker [FPÖ]), meistens in angemieteten Geschäftslokalen oder auch in Gasthäusern oder Hotels. Was ist aber das Problem bei diesen Geschäften und bei diesen fragwürdigen Methoden? – Oftmals wird über fragwürdige Praktiken bei den Ankaufsgesprächen berichtet: Es kommt zu erhöhtem Verkaufsdruck und sogenannten Kopplungsgeschäften. Außerdem sind solche Ankäufer oft nur wenige Tage im Lande und im Nachhinein nur schwer erreichbar. Weiters gibt es Hinweise darauf, dass mitunter Preise gezahlt werden, die deutlich unter den marktüblichen Richtwerten liegen. Auch ist beim Fehlen von Registrierkassen nicht auszuschließen, dass die Einnahmen an der Finanz vorbeigeschleust werden, und es bestehen Zweifel, ob die verwendeten Waagen durchgehend den österreichischen Eichvorschriften entsprechen. (Beifall bei den NEOS sowie des Abg. Kocevar [SPÖ]. – Ruf bei NEOS: Bravo! – Abg. Wurm [FPÖ]: NEOS, was ist denn los mit euch?) Bei unseren deutschen Nachbarn wurden bereits so manipulierte Waagen beschlagnahmt, und Stichproben haben gezeigt, dass oftmals nur 30 bis 50 Prozent des tatsächlichen Warenwerts angeboten werden. Diese Praktiken schaden nicht nur den Konsumentinnen und Konsumenten, sondern bringen auch jene Juwelierinnen und Juweliere in Verruf, die sich an gesetzliche Vorgaben halten. Warum werden dann trotzdem solche Goldankäufer aufgesucht und nicht die eingesessenen Juwelierinnen und Juweliere? – Vermutlich oft aus Scham oder falschem Stolz, gerade im ländlichen Raum: Es könnte ja sein, dass einer im Ort mitbekommt, dass man vielleicht Geldsorgen hat. Diese Lebenslagen von unseren Mitbürgerinnen und Mitbürgern dürfen nicht ausgenutzt werden. Es braucht da einen besseren Schutz für die Konsumentinnen und Konsumenten. Das wollen wir mit unserem Antrag in die Wege leiten. – Danke. (Beifall bei der SPÖ, bei Abgeordneten der ÖVP sowie des Abg. Hofer [NEOS]. – Abg. Wurm [FPÖ]: Bravo!)

---

**Result:** Yes, there are interjections in this excerpt: 10 in total. Peter Wurm (FPÖ) makes 8 of them, Hafenecker (FPÖ) makes 1, and an unnamed member of NEOS makes 1. I'm treating Seemayer [P-Seemayer] as the addressee unless I say otherwise.

Interjections (counted)

1. "(Abg. Wurm [FPÖ]: Einer hat's geschafft! Einer!)"
   * Caller: Peter Wurm, m, FPÖ. The excerpt gives surname and party. The first name comes from the speaker's own "Peter" and from [P-Wurm]. The gender comes from a title in Wurm's turn headers [T001], [T021], not from the excerpt.
   * Addressed to: the speaker.
   * Type: interjection. It picks up the speaker's remark that other motions did not make it, and stresses that one did.
2. "(Abg. Wurm [FPÖ]: Die Tankstellen machen sieben!)"
   * Caller: Wurm (m, FPÖ, as in 1).
   * Addressed to: the speaker.
   * Type: interjection. It corrects the speaker's point about six decimal places on electricity bills by citing petrol stations.
3. "(Abg. Wurm [FPÖ]: Billiger!)"
   * Caller: Wurm (m, FPÖ).
   * Addressed to: the speaker.
   * Type: interjection. It contradicts the speaker in the middle of his sentence ("teurer" / "billiger").
4. "(Abg. Wurm [FPÖ]: Billiger! Der Neuner kommt eine Stelle vor!)"
   * Caller: Wurm (m, FPÖ).
   * Addressed to: the speaker.
   * Type: interjection. It repeats the contradiction and adds a reason.
5. "(Abg. Wurm [FPÖ]: Ich habe kein Gold, ich weiß es nicht!)"
   * Caller: Wurm (m, FPÖ).
   * Addressed to: the speaker.
   * Type: interjection. It answers the speaker's earlier joking remark aimed at Wurm about illegal gold purchases. The tone is jocular rather than a factual objection.
6. "(Abg. Wurm [FPÖ]: Wie geht das jetzt noch einmal genau?)"
   * Caller: Wurm (m, FPÖ).
   * Addressed to: the speaker.
   * Type: interjection, worded as a question. Right after "Ich habe kein Gold", it may be ironic, pretended interest in how the gold business works. The text alone doesn't settle whether it is ironic.
7. "(Zwischenruf des Abg. Hafenecker [FPÖ])"
   * Caller: Hafenecker, FPÖ. Gender: unclear. Neither the excerpt nor [P-Hafenecker] gives a title or gender, and he appears there only as a caller.
   * Addressed to: unclear.
   * Content: not recorded in the protocol, so the wording cannot be given.
8. "(… – Ruf bei NEOS: Bravo! – …)"
   * Caller: unclear. The record gives only the NEOS group, so no name or gender is available.
   * Addressed to: the speaker.
   * Type: interjection. It is a verbal call of approval that goes with the NEOS applause.
9. "(… – Abg. Wurm [FPÖ]: NEOS, was ist denn los mit euch?)"
   * Caller: Wurm (m, FPÖ).
   * Addressed to: the NEOS group, not the speaker.
   * Type: interjection, reacting to the NEOS applause.
10. "(… – Abg. Wurm [FPÖ]: Bravo!)" (at the end of the speech)
   * Caller: Wurm (m, FPÖ).
   * Addressed to: the speaker.
   * Type: interjection. Taken at face value it is approval. Given that Wurm contradicted the speaker repeatedly before this, it may be meant ironically. That cannot be determined from the text.

Not counted as interjections

* "(in Richtung Abg. Wurm [FPÖ])" is a stage direction. It marks the speaker addressing Wurm.
* "(Heiterkeit des Abg. Hofer [NEOS].)" is a non-verbal reaction (laughter) by Hofer, NEOS. His gender is unclear per [P-Hofer].
* "(Beifall bei den NEOS sowie des Abg. Kocevar [SPÖ].)" is applause, a reaction. Kocevar is m, SPÖ, with the gender from a title in [T013].
* "(Beifall bei der SPÖ, bei Abgeordneten der ÖVP sowie des Abg. Hofer [NEOS].)" is applause, a reaction.
* The interjection by Hörl [ÖVP] in the President's call-up [T002] is marked OUTSIDE THE EXCERPT, so it is not counted.

Total: 10 interjections. Wurm (m, FPÖ) made 8, Hafenecker (FPÖ, gender unclear, wording not recorded) made 1, and an unnamed NEOS member made 1. If you count "Ruf bei NEOS: Bravo!" as part of the applause rather than as a separate interjection, the total is 9.
