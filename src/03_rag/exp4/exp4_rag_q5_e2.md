# Experiment 4: RAG Question 5 Extract 2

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

- (PERSON) [T003] Speaker of the excerpt: Michael Seemayer, party SPÖ, role MP, gender m, source: title in turn header. Protocol position: RN/178, page 5, time 21.02.
- (PERSON) Person named in the excerpt: Hafenecker, party FPÖ, role MP, gender unknown
- (PERSON) Person named in the excerpt: Hofer, party NEOS, role MP, gender unknown
- (PERSON) Person named in the excerpt: Wolfgang Kocevar, party SPÖ, role MP, gender m, source: title in turn header
- (PERSON) Person named in the excerpt: Peter Wurm, party FPÖ, role MP, gender m, source: title in turn header
- (OUTSIDE THE EXCERPT) [T002] The President's call-up just before the speech (Präsident Dr. Walter Rosenkranz, m, RN/177): “Als Nächster zu Wort gemeldet: Herr Abgeordneter Seemayer. Eingemeldete Redezeit: 4 Minuten. – Bitte, Herr Abgeordneter. (Zwischenruf des Abg. Hörl [ÖVP].)” — reactions inside this call-up: interjection: Hörl

**Question:** 5 – Which interjections in this excerpt come from members of the FPÖ?

Abgeordneter Michael Seemayer (SPÖ): Danke, Herr Präsident! Frau Staatssekretärin! Eines muss man vielleicht gleich klarstellen: Es geht ja nicht um einen illegalen Goldankauf. – Ich weiß ja nicht, ob du (in Richtung Abg. Wurm [FPÖ]), Peter, etwas mit illegalen Goldankäufen zu tun hast, aber illegaler Goldankauf ist per se verboten. (Heiterkeit des Abg. Hofer [NEOS].) Also es geht eher um die derzeit legalen Möglichkeiten, Gold anzukaufen. Eines möchte ich aber kurz noch klären: Es sind natürlich viele Anträge im Ausschuss diskutiert worden – dort haben wir es ja auch diskutiert --, andere Anträge haben es da vielleicht nicht hineingeschafft. (Abg. Wurm [FPÖ]: Einer hat's geschafft! Einer!) Ich sage einmal, einer hat es geschafft, andere vielleicht nicht, weil sie vielleicht auch nicht so brauchbar waren. Die dritte Dezimalstelle bei den Tankstellen gibt es nicht per Gesetz, sondern das machen die Tankstellen immer noch freiwillig. Es ist nicht verboten, dass man mehrere Dezimalstellen bei Preisen ausweist. Schau dir einmal deine Stromrechnung an – ich habe mir meine angeschaut, da gibt es sechs Dezimalstellen bei den Strompreisen. (Abg. Wurm [FPÖ]: Die Tankstellen machen sieben!) Ich bin froh, dass nicht gerundet wird, denn wenn man bei den Tankstellen mathematisch runden würde, würde es in Wirklichkeit teurer werden (Abg. Wurm [FPÖ]: Billiger!), nicht billiger. Wenn hinten ein Neuner steht, geht es meistens nach oben und nicht nach unten, das sagen Arbö und ÖAMTC übrigens auch. (Abg. Wurm [FPÖ]: Billiger! Der Neuner kommt eine Stelle vor!) Worum geht es aber in dem Antrag, der es ins Parlament geschafft hat? – Da geht es nicht um den illegalen Goldankauf – der ist per se verboten --, es geht um die legalen Möglichkeiten, Gold zu verkaufen, zu verwerten. Es geht darum, dass der Goldpreis in den vergangenen Monaten historische Höhen erreicht hat, die Marke von 4 000 Dollar je Unze teilweise überschritten hat. (Abg. Wurm [FPÖ]: Ich habe kein Gold, ich weiß es nicht!) Gemeinsam mit der hohen Inflation und der Teuerung der letzten Jahre verspüren viele einen zusätzlichen Liquiditätsbedarf. Diese Entwicklung hat einem oft fragwürdigen Geschäftsmodell entsprechend Aufwind verschafft, nämlich dem mobilen, kurzfristig agierenden Goldankauf. Vielleicht ist Ihnen das schon einmal aufgefallen oder Sie sind schon einmal über Inserate oder Flugblätter gestolpert oder auch Werbeanzeigen in sozialen Medien (Abg. Wurm [FPÖ]: Wie geht das jetzt noch einmal genau?), in denen sogenannte Goldankäufer Gold und andere Edelmetalle zu Spitzenpreisen kaufen wollen (Zwischenruf des Abg. Hafenecker [FPÖ]), meistens in angemieteten Geschäftslokalen oder auch in Gasthäusern oder Hotels. Was ist aber das Problem bei diesen Geschäften und bei diesen fragwürdigen Methoden? – Oftmals wird über fragwürdige Praktiken bei den Ankaufsgesprächen berichtet: Es kommt zu erhöhtem Verkaufsdruck und sogenannten Kopplungsgeschäften. Außerdem sind solche Ankäufer oft nur wenige Tage im Lande und im Nachhinein nur schwer erreichbar. Weiters gibt es Hinweise darauf, dass mitunter Preise gezahlt werden, die deutlich unter den marktüblichen Richtwerten liegen. Auch ist beim Fehlen von Registrierkassen nicht auszuschließen, dass die Einnahmen an der Finanz vorbeigeschleust werden, und es bestehen Zweifel, ob die verwendeten Waagen durchgehend den österreichischen Eichvorschriften entsprechen. (Beifall bei den NEOS sowie des Abg. Kocevar [SPÖ]. – Ruf bei NEOS: Bravo! – Abg. Wurm [FPÖ]: NEOS, was ist denn los mit euch?) Bei unseren deutschen Nachbarn wurden bereits so manipulierte Waagen beschlagnahmt, und Stichproben haben gezeigt, dass oftmals nur 30 bis 50 Prozent des tatsächlichen Warenwerts angeboten werden. Diese Praktiken schaden nicht nur den Konsumentinnen und Konsumenten, sondern bringen auch jene Juwelierinnen und Juweliere in Verruf, die sich an gesetzliche Vorgaben halten. Warum werden dann trotzdem solche Goldankäufer aufgesucht und nicht die eingesessenen Juwelierinnen und Juweliere? – Vermutlich oft aus Scham oder falschem Stolz, gerade im ländlichen Raum: Es könnte ja sein, dass einer im Ort mitbekommt, dass man vielleicht Geldsorgen hat. Diese Lebenslagen von unseren Mitbürgerinnen und Mitbürgern dürfen nicht ausgenutzt werden. Es braucht da einen besseren Schutz für die Konsumentinnen und Konsumenten. Das wollen wir mit unserem Antrag in die Wege leiten. – Danke. (Beifall bei der SPÖ, bei Abgeordneten der ÖVP sowie des Abg. Hofer [NEOS]. – Abg. Wurm [FPÖ]: Bravo!)

---

**Result:** Result: The excerpt contains 8 FPÖ interjections: 7 by Peter Wurm and 1 by Hafenecker. Wurm is identified in the excerpt as "Abg. Wurm [FPÖ]". The CONTEXT lists him as FPÖ, MP, male, with the gender coming from a title in the turn header [Person entry: Wurm]. Hafenecker is identified as "Zwischenruf des Abg. Hafenecker [FPÖ]". The CONTEXT lists him as FPÖ, MP, gender unknown [Person entry: Hafenecker]. "Abg." does not give his gender, so I do not state it.

All interjections are addressed to the speaker, Michael Seemayer (SPÖ, m, title in turn header [T003]), except where noted.
Interjections by Peter Wurm (FPÖ)

1. "(Abg. Wurm [FPÖ]: Einer hat's geschafft! Einer!)"
   * Reaction to Seemayer's remark that other motions did not make it out of committee.
   * Wurm claims one FPÖ motion was successful. Type: interjection.
   * Tone: corrective, with the emphasis in "Einer!" Not sarcastic.
2. "(Abg. Wurm [FPÖ]: Die Tankstellen machen sieben!)"
   * Corrects Seemayer's statement about the number of decimal places in prices.
   * Type: interjection, factual.
3. "(Abg. Wurm [FPÖ]: Billiger!)"
   * Contradicts Seemayer's claim that mathematical rounding would make fuel more expensive.
   * Type: interjection, contradiction.
4. "(Abg. Wurm [FPÖ]: Billiger! Der Neuner kommt eine Stelle vor!)"
   * Repeats the contradiction and adds a reason, namely where the nine is positioned.
   * Type: interjection, contradiction.
5. "(Abg. Wurm [FPÖ]: Ich habe kein Gold, ich weiß es nicht!)"
   * Picks up Seemayer's earlier aside, "Ich weiß ja nicht, ob du (in Richtung Abg. Wurm [FPÖ]), Peter, etwas mit illegalen Goldankäufen zu tun hast".
   * It is placed after Seemayer's remark that the gold price had exceeded 4,000 dollars per ounce.
   * Probably humorous or ironic, since he claims not to own gold. That is an interpretation, because the text does not say so.
   * Type: interjection, reaction to an earlier remark.
6. "(Abg. Wurm [FPÖ]: Wie geht das jetzt noch einmal genau?)"
   * Placed after Seemayer's mention of advertisements and flyers for gold buying.
   * Likely implicitly sarcastic: it plays on the earlier suggestion that Wurm has dealings with gold buyers by asking how such sales work. A literal request for information is less plausible, but the text alone cannot settle it.
   * Type: interjection, probably sarcastic.
7. "(Abg. Wurm [FPÖ]: NEOS, was ist denn los mit euch?)"
   * Reaction to the applause from the NEOS for Seemayer.
   * Addressed to the NEOS as a group, not to the speaker.
   * Type: interjection, addressed to another party. It could be a rhetorical question expressing surprise at the NEOS applauding an SPÖ speaker. This is an interpretation.

Interjection by Hafenecker (FPÖ)

8. "(Zwischenruf des Abg. Hafenecker [FPÖ])"
   * Placed after "(...) in denen sogenannte Goldankäufer Gold und andere Edelmetalle zu Spitzenpreisen kaufen wollen".
   * The protocol records no wording, so content and tone are unclear.
   * Type: interjection, content not recorded.

Not counted as interjections

* "(Abg. Wurm [FPÖ]: Bravo!)" at the end of the speech is a reaction, not an interjection. It follows "(Beifall bei der SPÖ, bei Abgeordneten der ÖVP sowie des Abg. Hofer [NEOS]. – Abg. Wurm [FPÖ]: Bravo!)". It is formally a call, and it may be ironic given Wurm's earlier interjections, but the text does not allow a firm judgment. If you count it as an FPÖ interjection, the total is 9 (8 by Wurm, 1 by Hafenecker).
* The Hörl interjection [T002] is OUTSIDE THE EXCERPT, and Hörl is ÖVP anyway.
