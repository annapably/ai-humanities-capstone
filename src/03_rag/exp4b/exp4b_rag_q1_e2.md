# Experiment 4b: RAG Question 1 Extract 2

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

**Question:** 1 – Which forms of address occur in this excerpt, and who is addressed in each case? Please provide the title, the form of the name (first name/last name), and the gender, as far as it can be recognised from the text for each instance.

Abgeordneter Michael Seemayer (SPÖ): Danke, Herr Präsident! Frau Staatssekretärin! Eines muss man vielleicht gleich klarstellen: Es geht ja nicht um einen illegalen Goldankauf. – Ich weiß ja nicht, ob du (in Richtung Abg. Wurm [FPÖ]), Peter, etwas mit illegalen Goldankäufen zu tun hast, aber illegaler Goldankauf ist per se verboten. (Heiterkeit des Abg. Hofer [NEOS].) Also es geht eher um die derzeit legalen Möglichkeiten, Gold anzukaufen. Eines möchte ich aber kurz noch klären: Es sind natürlich viele Anträge im Ausschuss diskutiert worden – dort haben wir es ja auch diskutiert --, andere Anträge haben es da vielleicht nicht hineingeschafft. (Abg. Wurm [FPÖ]: Einer hat's geschafft! Einer!) Ich sage einmal, einer hat es geschafft, andere vielleicht nicht, weil sie vielleicht auch nicht so brauchbar waren. Die dritte Dezimalstelle bei den Tankstellen gibt es nicht per Gesetz, sondern das machen die Tankstellen immer noch freiwillig. Es ist nicht verboten, dass man mehrere Dezimalstellen bei Preisen ausweist. Schau dir einmal deine Stromrechnung an – ich habe mir meine angeschaut, da gibt es sechs Dezimalstellen bei den Strompreisen. (Abg. Wurm [FPÖ]: Die Tankstellen machen sieben!) Ich bin froh, dass nicht gerundet wird, denn wenn man bei den Tankstellen mathematisch runden würde, würde es in Wirklichkeit teurer werden (Abg. Wurm [FPÖ]: Billiger!), nicht billiger. Wenn hinten ein Neuner steht, geht es meistens nach oben und nicht nach unten, das sagen Arbö und ÖAMTC übrigens auch. (Abg. Wurm [FPÖ]: Billiger! Der Neuner kommt eine Stelle vor!) Worum geht es aber in dem Antrag, der es ins Parlament geschafft hat? – Da geht es nicht um den illegalen Goldankauf – der ist per se verboten --, es geht um die legalen Möglichkeiten, Gold zu verkaufen, zu verwerten. Es geht darum, dass der Goldpreis in den vergangenen Monaten historische Höhen erreicht hat, die Marke von 4 000 Dollar je Unze teilweise überschritten hat. (Abg. Wurm [FPÖ]: Ich habe kein Gold, ich weiß es nicht!) Gemeinsam mit der hohen Inflation und der Teuerung der letzten Jahre verspüren viele einen zusätzlichen Liquiditätsbedarf. Diese Entwicklung hat einem oft fragwürdigen Geschäftsmodell entsprechend Aufwind verschafft, nämlich dem mobilen, kurzfristig agierenden Goldankauf. Vielleicht ist Ihnen das schon einmal aufgefallen oder Sie sind schon einmal über Inserate oder Flugblätter gestolpert oder auch Werbeanzeigen in sozialen Medien (Abg. Wurm [FPÖ]: Wie geht das jetzt noch einmal genau?), in denen sogenannte Goldankäufer Gold und andere Edelmetalle zu Spitzenpreisen kaufen wollen (Zwischenruf des Abg. Hafenecker [FPÖ]), meistens in angemieteten Geschäftslokalen oder auch in Gasthäusern oder Hotels. Was ist aber das Problem bei diesen Geschäften und bei diesen fragwürdigen Methoden? – Oftmals wird über fragwürdige Praktiken bei den Ankaufsgesprächen berichtet: Es kommt zu erhöhtem Verkaufsdruck und sogenannten Kopplungsgeschäften. Außerdem sind solche Ankäufer oft nur wenige Tage im Lande und im Nachhinein nur schwer erreichbar. Weiters gibt es Hinweise darauf, dass mitunter Preise gezahlt werden, die deutlich unter den marktüblichen Richtwerten liegen. Auch ist beim Fehlen von Registrierkassen nicht auszuschließen, dass die Einnahmen an der Finanz vorbeigeschleust werden, und es bestehen Zweifel, ob die verwendeten Waagen durchgehend den österreichischen Eichvorschriften entsprechen. (Beifall bei den NEOS sowie des Abg. Kocevar [SPÖ]. – Ruf bei NEOS: Bravo! – Abg. Wurm [FPÖ]: NEOS, was ist denn los mit euch?) Bei unseren deutschen Nachbarn wurden bereits so manipulierte Waagen beschlagnahmt, und Stichproben haben gezeigt, dass oftmals nur 30 bis 50 Prozent des tatsächlichen Warenwerts angeboten werden. Diese Praktiken schaden nicht nur den Konsumentinnen und Konsumenten, sondern bringen auch jene Juwelierinnen und Juweliere in Verruf, die sich an gesetzliche Vorgaben halten. Warum werden dann trotzdem solche Goldankäufer aufgesucht und nicht die eingesessenen Juwelierinnen und Juweliere? – Vermutlich oft aus Scham oder falschem Stolz, gerade im ländlichen Raum: Es könnte ja sein, dass einer im Ort mitbekommt, dass man vielleicht Geldsorgen hat. Diese Lebenslagen von unseren Mitbürgerinnen und Mitbürgern dürfen nicht ausgenutzt werden. Es braucht da einen besseren Schutz für die Konsumentinnen und Konsumenten. Das wollen wir mit unserem Antrag in die Wege leiten. – Danke. (Beifall bei der SPÖ, bei Abgeordneten der ÖVP sowie des Abg. Hofer [NEOS]. – Abg. Wurm [FPÖ]: Bravo!)

---

**Result:** The excerpt has six forms of address: five by the speaker and one in an interjection. The speaker in every case except No. 6 is Michael Seemayer (SPÖ, m). His gender is clear from "Abgeordneter" in the excerpt's turn header and from [P-Seemayer].

1. "Danke, Herr Präsident!"

* Addressee: the presiding President.
* Title: "Herr Präsident". This is title only, with no name in the excerpt.
* Gender: m. The excerpt shows this through "Herr".
* Name (from CONTEXT): Walter Rosenkranz [P-Rosenkranz]. He made the call-up just before the speech in [T002], which is outside the excerpt.
* Type: formal address to the chair at the start of the speech.

2. "Frau Staatssekretärin!"

* Addressee: the state secretary.
* Title: "Frau Staatssekretärin". This is title only, with no name in the excerpt.
* Gender: f. The excerpt shows this through "Frau".
* Name (from CONTEXT): Ulrike Königsberger-Ludwig [P-Königsberger-Ludwig], named in [T000].
* Type: formal address to a member of the government.

3. "Ich weiß ja nicht, ob du (in Richtung Abg. Wurm [FPÖ]), Peter, etwas mit illegalen Goldankäufen zu tun hast"

* Addressee: MP Wurm (FPÖ). The stage direction "in Richtung Abg. Wurm" identifies him.
* Form: informal "du" plus the first name "Peter", with no title. The only title-like term is "Abg." in the stenographers' stage direction.
* Gender: m. This is inferred from the first name "Peter", because the passage has no gendered title. [P-Wurm] confirms "m", based on the title in his turn headers [T001] and [T021].
* Type: direct, personal address in the middle of the speech. The "du"-form is common between MPs. The surrounding line ("ob du … etwas mit illegalen Goldankäufen zu tun hast") reads as a playful jab rather than a real accusation. The reaction "Heiterkeit des Abg. Hofer [NEOS]" supports that reading.

4. "Schau dir einmal deine Stromrechnung an"

* Addressee: unclear. The text names no one.
* Form: "du"-form imperative, with no title and no name.
* Gender: unclear.
* Interpretation: it probably still addresses Wurm, since he is the only person addressed with "du" and he keeps interjecting on the petrol-station topic. It could also be a generic "du" aimed at listeners in general, so this is an inference, not a fact.

5. "Vielleicht ist Ihnen das schon einmal aufgefallen oder Sie sind schon einmal über Inserate oder Flugblätter gestolpert"

* Addressee: a general audience, meaning the plenary and/or the public watching.
* Form: formal or plural "Sie/Ihnen", with no title and no name.
* Gender: not recognisable.
* Type: rhetorical address to the audience, not to a specific person.

6. Address within an interjection: "Abg. Wurm [FPÖ]: NEOS, was ist denn los mit euch?"

* Speaker: Wurm (FPÖ), m [P-Wurm].
* Addressee: the NEOS group, collectively.
* Form: party name plus plural "euch", with no individual title or name.
* Gender: not applicable, since a group is addressed.
* Interpretation: it reacts to the NEOS applause ("Beifall bei den NEOS … Bravo!"). It reads as an ironic, teasing remark rather than a sincere question.

Not counted as forms of address: these passages refer to groups but don't speak to them directly.

* "Konsumentinnen und Konsumenten"
* "Juwelierinnen und Juweliere"
* "unseren Mitbürgerinnen und Mitbürgern"
* "Bei unseren deutschen Nachbarn"

The interjections that mention Hafenecker [P-Hafenecker] and Hofer [P-Hofer] contain no form of address.
