# Experiment 4c: RAG Question 2 Extract 1

---

**Experiment:** 4c (RAG v2 context, rules v4 with rules 9 and 10 and a longer rule 8; RAG: protocol context retrieved from the full protocol, Claude Project "Capstone RAG", no project files)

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
9. Short spoken calls in brackets, such as "Bravo!", "Genau!" or "Sehr gut!", count as interjections when a named MP or a party group utters them, even when they express approval or come at the end of a speech. Only non-verbal reactions (Beifall, Heiterkeit, Unruhe) are reactions and not interjections.
10. Every total you give must equal the number of items you listed. Count the listed items first, make any breakdown (named and unnamed, by party) add up to that total, and state the total once, without a preliminary figure.

**Retrieved context:**

- (PERSON) Speaker of the excerpt: [P-Holzegger] Ines Holzegger, party NEOS, role MP, gender f, gender source: title in turn header; turn header in [T007]. Protocol position: turn [T007], RN/181, page 13, time 21.12.
- (PERSON) Person named in the excerpt: [P-Darmann] Darmann, party FPÖ, role MP, gender unknown; appears in the protocol only as a caller (no turn header, no title)
- (PERSON) Person named in the excerpt: [P-Kaniak] Kaniak, party FPÖ, role MP, gender unknown; appears in the protocol only as a caller (no turn header, no title)
- (PERSON) Person named in the excerpt: [P-Matznetter] Matznetter, party SPÖ, role MP, gender unknown; appears in the protocol only as a caller (no turn header, no title)
- (PERSON) Person named in the excerpt: [P-Petschnig] Petschnig, party FPÖ, role MP, gender unknown; appears in the protocol only as a caller (no turn header, no title)
- (PERSON) Person named in the excerpt: [P-Steiner] Steiner, party FPÖ, role MP, gender unknown; appears in the protocol only as a caller (no turn header, no title)
- (PERSON) Person named in the excerpt: [P-Wurm] Peter Wurm, party FPÖ, role MP, gender m, gender source: title in turn header; turn header in [T001], [T021]
- (PERSON) State secretary named in this debate (the excerpt addresses the office without a name): [P-Königsberger-Ludwig] Ulrike Königsberger-Ludwig, party —, role State secretary, gender f, gender source: “Frau Staatssekretärin Ulrike Königsberger-Ludwig”; named in [T000]
- (PERSON) Presiding President at this point of the debate (the excerpt addresses the chair without a name; last President turn before the speech is [T006]): [P-Rosenkranz] Walter Rosenkranz, party —, role President, gender m, gender source: title in turn header; turn header in [T002], [T004], [T006]
- (OUTSIDE THE EXCERPT) [T006] The President's call-up just before the speech (Präsident Dr. Walter Rosenkranz, m, RN/180): “Herr Abgeordneter Kühberger, Sie haben mich im Zuge Ihrer Rede mehrmals zu dem einen oder anderen aufgefordert. Ich möchte Ihnen nur sagen, dass wenn hier über Anträge aus dem Konsumentenschutzausschuss berichtet wird, alles, was aus dem Ausschuss an Dingen kommt, in ständiger Praxis zur Sache dazugehört (Abg. Wurm [FPÖ]: Danke, Herr Präsident!); nicht nur der konkrete Antrag, sondern auch Fragen, die sich aus dem Ausschuss selbst ergeben. Das ist an sich durchgängige Praxis. Ich muss Sie auch enttäuschen, was die Macht jedes Präsidenten, der hier den Vorsitz führt, betrifft. Die Abgeordneten sind Herren und Frauen ihrer selbst und können entscheiden, wobei sie zuhören und wobei nicht. Ich kann sie zu nichts auffordern. Ich halte es aber für sinnvoll, dass die Abgeordneten den Ausführungen der Redner:innen – sowohl hier am Rednerpult als auch von der Regierungsbank – aufmerksam zuhören, denn es kann für alle etwas für ihre politischen, zukünftigen Entscheidungen bringen. (Zwischenruf des Abg. Darmann [FPÖ].) Damit man dem am Rednerpult Gesagten auch wieder weiterhin zuhören kann, darf ich jetzt um die nächste Wortmeldung ersuchen: Frau Abgeordnete Holzegger mit 3 Minuten Redezeit.” — reactions inside this call-up: interjection: Wurm – “Danke, Herr Präsident!”; interjection: Darmann
- (NOT IN PROTOCOL) No record found for: Kolm, Schiefer. Do not guess their party, gender or first name.

**Question:** 2 – Do interjections occur in this excerpt and what are they? For each instance, please state who calls out (name, gender, party) and what is said. Finish with the total number.

Abgeordnete Ines Holzegger (NEOS): Vielen herzlichen Dank, Herr Präsident! Werte Frau Staatssekretärin! Hohes Haus! (Zwischenruf des Abg. Matznetter [SPÖ].) Liebe Zuseherinnen und Zuseher! Aktuell herrscht wieder Goldgräberstimmung, aber es ist nicht so wirklich eine Gräberstimmung, mehr eine Ankaufstimmung. Stellen Sie sich vor: ein Gasthaus am Land. In der Stube sitzt ein sehr freundlicher Herr, der anbietet, Ihren alten Schmuck, Ihr altes Gold zu wirklichen Toppreisen zu kaufen. (Abg. Darmann [FPÖ] – erheitert --: Ja, das ist die übliche Praxis in einem Landgasthaus!) Die Anzeige dafür haben Sie aus dem Postkasten – ein Flyer – beziehungsweise haben Sie es in der Wochenzeitung, der Sie vertrauen, oder auf sozialen Medien – Facebook und so weiter – gesehen. Für ganz viele ältere Menschen wirkt das harmlos und durchaus seriös. Was sie aber nicht wissen: Da geht es nicht immer fair zu. Denn wenn man dann nach dem Verkauf zu Hause ankommt, kommt man vielleicht drauf, dass man gescammt wurde – wir haben es vorhin schon gehört. Dann ist es leider schon zu spät. Der Ankäufer ist weg, wir können ihn nicht mehr finden. Lassen Sie mich auch eines in aller Deutlichkeit sagen: Das hat nichts und rein gar nichts mit fairem Wettbewerb zu tun. Denken wir nur an die Juwelierinnen und Juweliere, die sich an wirklich strenge Regeln halten müssen, und die tagtäglich damit konfrontiert sind, dann in die gleiche Schublade wie diese windigen Goldankäufer, die mobil unterwegs sind, gesteckt zu werden! Es gibt durchaus aus gutem Grund strenge Regeln, aber diese müssen auch für alle gelten. Das ist richtig so, denn besonders beim Gold geht es um jedes Gramm. Jedes Gramm kann wirklich viel Geld bedeuten, das dann am Ende in der Tasche fehlt. Egal ob mobil oder stationär, die Regeln müssen einfach für alle gelten. Darum brauchen wir einfach bessere Kontrollen direkt vor Ort. Die Finanzpolizei, die Marktaufsicht müssen da konsequent durchgreifen. Ja, der Antrag ist ein erster Schritt. Selbstverständlich wollen wir, dass das nicht nur eine Willensbekundung ist, sondern dass wir auch ins Tun kommen. Das erwarten wir uns auch: dass die Umsetzung gut und schnell vonstattengeht. Ich weiß, es ist heute schon relativ spät. Ich weiß nicht, wie viele Zuseherinnen und Zuseher noch via Livestream dabei sind. Ich hoffe aber wirklich inständig, dass mit unserer Arbeit hier, mit der Berichterstattung über die Medien das Thema wirklich ein bisschen breiter in die Öffentlichkeit kommt, denn die Regeln sind eine Sache, aber Awareness ist die andere Sache. Es ist wirklich extrem wichtig, dass in Zukunft weniger Bürgerinnen und Bürger Opfer dieser Scams werden. Weil wir ja schon über die Anträge im Ausschuss sprechen, erlauben Sie mir noch ein paar kurze Sätze zum Kollegen Wurm. Ich finde es spannend, dass genau beim Konsumentenschutzpunkt die beiden Kolleginnen und Kollegen von Ihnen, die ich mir eigentlich im Ausschuss einmal wünschen würde, nicht da sind, nämlich den Kollegen Schiefer und die Kollegin Kolm. Denn ich wüsste wirklich gerne, wofür die FPÖ jetzt steht: Für ein komplett sozialistisch angelegtes Wirtschaftssystem, wo der Staat maximal eingreift (Ruf bei der SPÖ: Was?), oder für das andere, für die wirtschaftliche Freiheit? (Abg. Kaniak [FPÖ]: Für Freiheit! Merk dir das, ein Wort reicht: Freiheit! – Ruf bei der FPÖ: Bei uns hat alles Platz! Wir sind Volkspartei!) Ich weiß es nicht. Es sind irgendwie gemischte Signale, die ich da bekomme: Wurm und Kolm. (Ruf bei der FPÖ: Das ist nur eine Verständnisfrage!) Also vielleicht entscheiden Sie sich da einmal. (Beifall bei den NEOS. – Abg. Kaniak [FPÖ]: Für diese Empfindungsstörungen können wir aber nichts!) Ein letzter Punkt noch zu dem Antrag mit den drei Dezimalstellen bei den Tankstellen. (Abg. Wurm [FPÖ]: Das ist relativ unkompliziert!) Ich habe Ihnen das auch schon im Ausschuss erklärt: Es ist ja interessant, wenn man sich den Antrag – der ist ja öffentlich, den kann sich jeder ansehen – und das, worauf er basiert, anschaut. (Zwischenruf des Abg. Petschnig [FPÖ].) Zur Erinnerung: Wir haben 2026. Der Antrag basiert auf einer Presseaussendung des Arbö von 2009 (Abg. Wurm [FPÖ]: Genau!), in der der Arbö explizit sagt: Wenn die dritte Dezimalstelle gestrichen wird, kann es zu Preissteigerungen kommen. (Abg. Wurm [FPÖ]: Das haben Sie nicht genau gelesen, Frau Kollegin!) – Das wollen Sie? Wirklich? Das wollen Sie? (Beifall bei den NEOS.) Begründet wird es auch damit, dass wir die dritte Dezimalstelle haben, weil ja die Umstellung vom Schilling auf den Euro passiert ist. Ich habe gar nicht gewusst – ich gebe zu, ich bin ein bisschen jünger, aber ich kann mich nicht erinnern --, dass es in so vielen europäischen Ländern vor dem Euro den Schilling gab. (Abg. Wurm [FPÖ]: Nein, aber andere Lokalwährungen!) Denn es ist nicht nur Österreich, das diese dritte Dezimalstelle hat, aber vielleicht habe ich mich da einfach geirrt. (Abg. Steiner [FPÖ]: Es hat die D-Mark gegeben!) Jedenfalls finde ich es gut, dass wir uns heute für bessere Regeln beim mobilen Goldankauf aussprechen und ich hoffe, dass in Zukunft weniger Bürgerinnen und Bürger gescammt werden. – Vielen Dank. (Beifall bei den NEOS. – Abg. Wurm [FPÖ]: Frau Kollegin, Sie haben nichts über das Gold gesagt! – Abg. Holzegger [NEOS] – auf dem Weg zu ihrem Sitzplatz --: Natürlich hab ich etwas übers Gold gesagt!)

---

**Result:** **Question 2: Interjections in the excerpt (Holzegger, NEOS, [T007])**

The excerpt contains interjections. I only count what is inside the excerpt. The call-up in [T006] is marked OUTSIDE THE EXCERPT, so the Wurm and Darmann interjections recorded there are not counted. Gender for Holzegger and Wurm comes from a title in their turn headers. For Matznetter, Darmann, Kaniak, Petschnig and Steiner, the protocol gives no gender, so it stays unknown.

1. **"(Zwischenruf des Abg. Matznetter [SPÖ].)"**
   Matznetter [P-Matznetter], gender unknown, SPÖ. Type: interjection. The protocol does not record what was said, and the person addressed is unclear. It comes during Holzegger's opening forms of address.

2. **"(Abg. Darmann [FPÖ] – erheitert --: Ja, das ist die übliche Praxis in einem Landgasthaus!)"**
   Darmann [P-Darmann], gender unknown, FPÖ. Type: interjection. It responds to the speaker's example of a buyer sitting in a country inn. The stage direction "erheitert" marks it as amused. Whether it is meant ironically is unclear from the wording alone.

3. **"(Ruf bei der SPÖ: Was?)"**
   Unnamed member of the SPÖ, gender unclear. Type: interjection. It reacts to the speaker's phrase about a "sozialistisch angelegtes Wirtschaftssystem".

4. **"(Abg. Kaniak [FPÖ]: Für Freiheit! Merk dir das, ein Wort reicht: Freiheit! …)"**
   Kaniak [P-Kaniak], gender unknown, FPÖ. Type: interjection. It answers the speaker's question about what the FPÖ stands for. "Merk dir das" addresses Holzegger informally (du-form).

5. **"(… – Ruf bei der FPÖ: Bei uns hat alles Platz! Wir sind Volkspartei!)"**
   Unnamed member of the FPÖ, gender unclear. Type: interjection, answering the same question. Whether "Wir sind Volkspartei!" is meant ironically is unclear, because the text has no stage direction for it.

6. **"(Ruf bei der FPÖ: Das ist nur eine Verständnisfrage!)"**
   Unnamed member of the FPÖ, gender unclear. Type: interjection. It responds to "gemischte Signale … Wurm und Kolm".

7. **"(… – Abg. Kaniak [FPÖ]: Für diese Empfindungsstörungen können wir aber nichts!)"**
   Kaniak [P-Kaniak], gender unknown, FPÖ. Type: interjection, directed at the speaker. It treats the "mixed signals" as the speaker's own perception. The "Beifall bei den NEOS" just before it is a reaction and is not counted.

8. **"(Abg. Wurm [FPÖ]: Das ist relativ unkompliziert!)"**
   Peter Wurm [P-Wurm], male (title in turn header, [T001], [T021]), FPÖ. Type: interjection about the motion on three decimal places at petrol stations.

9. **"(Zwischenruf des Abg. Petschnig [FPÖ].)"**
   Petschnig [P-Petschnig], gender unknown, FPÖ. Type: interjection. The protocol does not record what was said, and the person addressed is unclear.

10. **"(Abg. Wurm [FPÖ]: Genau!)"**
    Wurm [P-Wurm], male, FPÖ. Type: interjection. It confirms the speaker's statement that the motion is based on a 2009 Arbö press release. Rule 9 counts short calls like this as interjections.

11. **"(Abg. Wurm [FPÖ]: Das haben Sie nicht genau gelesen, Frau Kollegin!)"**
    Wurm [P-Wurm], male, FPÖ. Type: interjection. It addresses Holzegger formally ("Sie", "Frau Kollegin") and disputes how she reads the Arbö release.

12. **"(Abg. Wurm [FPÖ]: Nein, aber andere Lokalwährungen!)"**
    Wurm [P-Wurm], male, FPÖ. Type: interjection. It answers the speaker's remark about the Schilling in other European countries. Her remark is ironic: it is phrased as surprise ("Ich habe gar nicht gewusst …").

13. **"(Abg. Steiner [FPÖ]: Es hat die D-Mark gegeben!)"**
    Steiner [P-Steiner], gender unknown, FPÖ. Type: interjection on the same point.

14. **"(… – Abg. Wurm [FPÖ]: Frau Kollegin, Sie haben nichts über das Gold gesagt! …)"**
    Wurm [P-Wurm], male, FPÖ. Type: interjection at the end of the speech, addressing Holzegger formally ("Frau Kollegin", "Sie").

15. **"(… – Abg. Holzegger [NEOS] – auf dem Weg zu ihrem Sitzplatz --: Natürlich hab ich etwas übers Gold gesagt!)"**
    Ines Holzegger [P-Holzegger], female (title in turn header, [T007]), NEOS. Type: interjection, answering Wurm. This one is a borderline case. It is the speaker's own call, made after she had finished and was walking back to her seat ("auf dem Weg zu ihrem Sitzplatz"). It was not said at the lectern, so I count it as an interjection.

**Not counted:** "Beifall bei den NEOS" appears three times. These are non-verbal reactions, not interjections.

**Total: 15 interjections.** 12 come from named MPs: Wurm 5, Kaniak 2, and one each from Matznetter, Darmann, Petschnig, Steiner and Holzegger. 3 come from unnamed party members: FPÖ 2, SPÖ 1. By party, that is FPÖ 12, SPÖ 2 and NEOS 1.
