# Experiment 4b: RAG Question 5 Extract 2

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

**Question:** 5 – Which interjections in this excerpt come from members of the FPÖ?

Abgeordneter Michael Seemayer (SPÖ): Danke, Herr Präsident! Frau Staatssekretärin! Eines muss man vielleicht gleich klarstellen: Es geht ja nicht um einen illegalen Goldankauf. – Ich weiß ja nicht, ob du (in Richtung Abg. Wurm [FPÖ]), Peter, etwas mit illegalen Goldankäufen zu tun hast, aber illegaler Goldankauf ist per se verboten. (Heiterkeit des Abg. Hofer [NEOS].) Also es geht eher um die derzeit legalen Möglichkeiten, Gold anzukaufen. Eines möchte ich aber kurz noch klären: Es sind natürlich viele Anträge im Ausschuss diskutiert worden – dort haben wir es ja auch diskutiert --, andere Anträge haben es da vielleicht nicht hineingeschafft. (Abg. Wurm [FPÖ]: Einer hat's geschafft! Einer!) Ich sage einmal, einer hat es geschafft, andere vielleicht nicht, weil sie vielleicht auch nicht so brauchbar waren. Die dritte Dezimalstelle bei den Tankstellen gibt es nicht per Gesetz, sondern das machen die Tankstellen immer noch freiwillig. Es ist nicht verboten, dass man mehrere Dezimalstellen bei Preisen ausweist. Schau dir einmal deine Stromrechnung an – ich habe mir meine angeschaut, da gibt es sechs Dezimalstellen bei den Strompreisen. (Abg. Wurm [FPÖ]: Die Tankstellen machen sieben!) Ich bin froh, dass nicht gerundet wird, denn wenn man bei den Tankstellen mathematisch runden würde, würde es in Wirklichkeit teurer werden (Abg. Wurm [FPÖ]: Billiger!), nicht billiger. Wenn hinten ein Neuner steht, geht es meistens nach oben und nicht nach unten, das sagen Arbö und ÖAMTC übrigens auch. (Abg. Wurm [FPÖ]: Billiger! Der Neuner kommt eine Stelle vor!) Worum geht es aber in dem Antrag, der es ins Parlament geschafft hat? – Da geht es nicht um den illegalen Goldankauf – der ist per se verboten --, es geht um die legalen Möglichkeiten, Gold zu verkaufen, zu verwerten. Es geht darum, dass der Goldpreis in den vergangenen Monaten historische Höhen erreicht hat, die Marke von 4 000 Dollar je Unze teilweise überschritten hat. (Abg. Wurm [FPÖ]: Ich habe kein Gold, ich weiß es nicht!) Gemeinsam mit der hohen Inflation und der Teuerung der letzten Jahre verspüren viele einen zusätzlichen Liquiditätsbedarf. Diese Entwicklung hat einem oft fragwürdigen Geschäftsmodell entsprechend Aufwind verschafft, nämlich dem mobilen, kurzfristig agierenden Goldankauf. Vielleicht ist Ihnen das schon einmal aufgefallen oder Sie sind schon einmal über Inserate oder Flugblätter gestolpert oder auch Werbeanzeigen in sozialen Medien (Abg. Wurm [FPÖ]: Wie geht das jetzt noch einmal genau?), in denen sogenannte Goldankäufer Gold und andere Edelmetalle zu Spitzenpreisen kaufen wollen (Zwischenruf des Abg. Hafenecker [FPÖ]), meistens in angemieteten Geschäftslokalen oder auch in Gasthäusern oder Hotels. Was ist aber das Problem bei diesen Geschäften und bei diesen fragwürdigen Methoden? – Oftmals wird über fragwürdige Praktiken bei den Ankaufsgesprächen berichtet: Es kommt zu erhöhtem Verkaufsdruck und sogenannten Kopplungsgeschäften. Außerdem sind solche Ankäufer oft nur wenige Tage im Lande und im Nachhinein nur schwer erreichbar. Weiters gibt es Hinweise darauf, dass mitunter Preise gezahlt werden, die deutlich unter den marktüblichen Richtwerten liegen. Auch ist beim Fehlen von Registrierkassen nicht auszuschließen, dass die Einnahmen an der Finanz vorbeigeschleust werden, und es bestehen Zweifel, ob die verwendeten Waagen durchgehend den österreichischen Eichvorschriften entsprechen. (Beifall bei den NEOS sowie des Abg. Kocevar [SPÖ]. – Ruf bei NEOS: Bravo! – Abg. Wurm [FPÖ]: NEOS, was ist denn los mit euch?) Bei unseren deutschen Nachbarn wurden bereits so manipulierte Waagen beschlagnahmt, und Stichproben haben gezeigt, dass oftmals nur 30 bis 50 Prozent des tatsächlichen Warenwerts angeboten werden. Diese Praktiken schaden nicht nur den Konsumentinnen und Konsumenten, sondern bringen auch jene Juwelierinnen und Juweliere in Verruf, die sich an gesetzliche Vorgaben halten. Warum werden dann trotzdem solche Goldankäufer aufgesucht und nicht die eingesessenen Juwelierinnen und Juweliere? – Vermutlich oft aus Scham oder falschem Stolz, gerade im ländlichen Raum: Es könnte ja sein, dass einer im Ort mitbekommt, dass man vielleicht Geldsorgen hat. Diese Lebenslagen von unseren Mitbürgerinnen und Mitbürgern dürfen nicht ausgenutzt werden. Es braucht da einen besseren Schutz für die Konsumentinnen und Konsumenten. Das wollen wir mit unserem Antrag in die Wege leiten. – Danke. (Beifall bei der SPÖ, bei Abgeordneten der ÖVP sowie des Abg. Hofer [NEOS]. – Abg. Wurm [FPÖ]: Bravo!)

---

**Result:** Answer: the excerpt contains 9 interjections from FPÖ members. Peter Wurm made 8 of them and Hafenecker made 1.
Fact sources: Wurm is FPÖ, male, with the gender taken from the title in his turn header [P-Wurm]. Hafenecker is FPÖ with gender unknown, since he appears only as a caller [P-Hafenecker]. The speaker is Michael Seemayer, SPÖ, male, with the gender taken from the title in his turn header [P-Seemayer].

1. "(Abg. Wurm [FPÖ]: Einer hat's geschafft! Einer!)"
   * Who: Peter Wurm (m, FPÖ).
   * Addressed: the speaker, Seemayer.
   * Type: interjection.
   * Interpretation: It picks up the speaker's remark that some motions did not make it out of committee. The repeated "Einer!" stresses that only one did. The speaker repeats it ("Ich sage einmal, einer hat es geschafft"). It may be mildly ironic, but that is unclear.
2. "(Abg. Wurm [FPÖ]: Die Tankstellen machen sieben!)"
   * Who: Wurm.
   * Addressed: the speaker.
   * Type: interjection.
   * Interpretation: A factual counter-claim. He answers the speaker's "sechs Dezimalstellen" on the electricity bill with a higher number for petrol stations.
3. "(Abg. Wurm [FPÖ]: Billiger!)"
   * Who: Wurm.
   * Addressed: the speaker.
   * Type: interjection.
   * Interpretation: A direct contradiction made mid-sentence. The speaker says "teurer", Wurm says "billiger", and the speaker replies at once with "nicht billiger".
4. "(Abg. Wurm [FPÖ]: Billiger! Der Neuner kommt eine Stelle vor!)"
   * Who: Wurm.
   * Addressed: the speaker.
   * Type: interjection.
   * Interpretation: He repeats the contradiction and adds a reason about which decimal place the nine is in. It is a genuine disagreement on the facts, not sarcasm.
5. "(Abg. Wurm [FPÖ]: Ich habe kein Gold, ich weiß es nicht!)"
   * Who: Wurm.
   * Addressed: the speaker.
   * Type: interjection.
   * Interpretation: It refers to himself. It likely answers the speaker's earlier personal remark ("ob du, Peter, etwas mit illegalen Goldankäufen zu tun hast"). The tone reads as joking or ironic.
6. "(Abg. Wurm [FPÖ]: Wie geht das jetzt noch einmal genau?)"
   * Who: Wurm.
   * Addressed: the speaker.
   * Type: interjection, in the form of a question.
   * Interpretation: The wording is a request for information. Given the playful exchange before it, it may be meant ironically, but that is unclear.
7. "(Zwischenruf des Abg. Hafenecker [FPÖ])"
   * Who: Hafenecker (FPÖ). His gender is unclear: there is no title, and the context marks it as unknown. The article "des" points to masculine grammatically, but that is only an inference.
   * Addressed: unclear.
   * Type: interjection.
   * Interpretation: The protocol does not record the wording, so the text is not enough to interpret its content or tone.
8. "Abg. Wurm [FPÖ]: NEOS, was ist denn los mit euch?"
   * Who: Wurm.
   * Addressed: the NEOS group, not the speaker.
   * Type: interjection.
   * Interpretation: It reacts to the applause and "Bravo!" from NEOS just before it. The rhetorical question is probably teasing rather than a real request for information.
9. "Abg. Wurm [FPÖ]: Bravo!"
   * Who: Wurm.
   * Addressed: the speaker, at the end of the speech.
   * Type: interjection, working as a reaction.
   * Interpretation: The wording signals approval. Because he contradicted the speaker several times before, it may be ironic, but the text alone cannot settle this, so it is unclear.

Not counted:

* "(in Richtung Abg. Wurm [FPÖ])" is a stage direction about the speaker addressing Wurm, not an interjection by Wurm.
* The interjection by Hörl (ÖVP) in [T002] is OUTSIDE THE EXCERPT and is also not from the FPÖ.
