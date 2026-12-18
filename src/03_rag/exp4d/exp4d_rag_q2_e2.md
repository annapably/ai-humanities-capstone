# Experiment 4d: RAG Question 2 Extract 2

---

**Experiment:** 4d (RAG v2 context, rules v5: rule 9 now excludes the speaker's own reply; RAG: protocol context retrieved from the full protocol, Claude Project "Capstone RAG", no project files)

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
8. Keep to the length the question asks for. If the question asks for two to three sentences, write at most three sentences of at most 30 words each, quote at most two short phrases, and do not use evaluative words such as "mocking" or "combative". Name the tone only by what the text marks (formal or informal address, a stage direction such as "erheitert", irony only where the wording signals it).
9. Short spoken calls in brackets, such as "Bravo!", "Genau!" or "Sehr gut!", count as interjections when a named MP or a party group utters them, even when they express approval or come at the end of a speech. Only non-verbal reactions (Beifall, Heiterkeit, Unruhe) are reactions and not interjections. A call by the speaker of the excerpt itself (a block that starts with the speaker's own name, for example on the way back to the seat) is not an interjection: mention it as "the speaker's own reply" and leave it out of every total.
10. Every total you give must equal the number of items you listed. Count the listed items first, make any breakdown (named and unnamed, by party) add up to that total, and state the total once, without a preliminary figure.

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

**Result:** Yes, there are interjections in the excerpt. I count 10: 9 from named MPs and 1 from an unnamed party group. The speaker throughout is Michael Seemayer (SPÖ, m) [P-Seemayer], [T003]. Unless stated otherwise, each call is directed at him while he speaks.
1. "(Abg. Wurm [FPÖ]: Einer hat's geschafft! Einer!)"

* Who: Peter Wurm, male, FPÖ. The gender comes from the title in his turn header [P-Wurm], [T001], [T021].
* Addressed: the speaker. It answers his point that other motions "haben es da vielleicht nicht hineingeschafft".
* Type: interjection. The speaker then repeats the wording ("einer hat es geschafft"), which marks it as taken up.

2. "(Abg. Wurm [FPÖ]: Die Tankstellen machen sieben!)"

* Who: Peter Wurm, m, FPÖ [P-Wurm].
* Addressed: the speaker, about the number of decimal places.
* Type: interjection, a factual counter-claim.

3. "(Abg. Wurm [FPÖ]: Billiger!)"

* Who: Peter Wurm, m, FPÖ [P-Wurm].
* Addressed: the speaker. It comes in the middle of his sentence and contradicts "teurer werden".
* Type: interjection. The speaker answers directly with "nicht billiger".

4. "(Abg. Wurm [FPÖ]: Billiger! Der Neuner kommt eine Stelle vor!)"

* Who: Peter Wurm, m, FPÖ [P-Wurm].
* Addressed: the speaker.
* Type: interjection. It repeats the "Billiger!" contradiction and adds a reason.

5. "(Abg. Wurm [FPÖ]: Ich habe kein Gold, ich weiß es nicht!)"

* Who: Peter Wurm, m, FPÖ [P-Wurm].
* Addressed: the speaker. It probably refers back to the speaker's earlier remark to Wurm about "illegalen Goldankäufen".
* Type: interjection. Its tone is unclear: the text has no stage direction, so whether it is meant ironically cannot be decided.

6. "(Abg. Wurm [FPÖ]: Wie geht das jetzt noch einmal genau?)"

* Who: Peter Wurm, m, FPÖ [P-Wurm].
* Addressed: the speaker.
* Type: interjection in the form of a question. Whether it is a real question or meant ironically is unclear, because nothing in the wording or the protocol marks it.

7. "(Zwischenruf des Abg. Hafenecker [FPÖ])"

* Who: Hafenecker, FPÖ. His gender is unclear, because the protocol has no turn header or title for him [P-Hafenecker].
* Addressed: unclear.
* Type: interjection. What he said is not recorded, so the content is unclear.

8. "(… – Ruf bei NEOS: Bravo! – …)"

* Who: an unnamed caller from the NEOS group. Name and gender are unclear; the party is NEOS.
* Addressed: the speaker.
* Type: an approving interjection. It counts under rule 9 because a party group says it.

9. "(… – Abg. Wurm [FPÖ]: NEOS, was ist denn los mit euch?)"

* Who: Peter Wurm, m, FPÖ [P-Wurm].
* Addressed: the NEOS MPs, not the speaker, using the informal "euch". It follows the NEOS applause and the "Bravo!".
* Type: interjection.

10. "(… – Abg. Wurm [FPÖ]: Bravo!)"

* Who: Peter Wurm, m, FPÖ [P-Wurm].
* Addressed: the speaker, at the end of the speech.
* Type: interjection under rule 9. Whether it is meant as approval or ironically is unclear, because the text does not mark it.

Not counted:

* Reactions: "Heiterkeit des Abg. Hofer [NEOS]" [P-Hofer]; "Beifall bei den NEOS sowie des Abg. Kocevar [SPÖ]" [P-Kocevar]; and the closing "Beifall bei der SPÖ, bei Abgeordneten der ÖVP sowie des Abg. Hofer [NEOS]". These are non-verbal, so they are reactions, not interjections.
* Hörl's interjection in [T002]: it is outside the excerpt.
* The speaker addressing Wurm: "du (in Richtung Abg. Wurm [FPÖ]), Peter" is the speaker's own informal address to Wurm, not an interjection.

Total: 10 interjections

* By caller: Wurm 8 (all FPÖ), Hafenecker 1 (FPÖ), NEOS group 1.
* Named or not: 9 named, 1 unnamed.
