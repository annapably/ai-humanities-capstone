# Experiment 4: RAG Question 2 Extract 1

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

- (PERSON) [T007] Speaker of the excerpt: Ines Holzegger, party NEOS, role MP, gender f, source: title in turn header. Protocol position: RN/181, page 13, time 21.12.
- (PERSON) Person named in the excerpt: Darmann, party FPÖ, role MP, gender unknown
- (PERSON) Person named in the excerpt: Kaniak, party FPÖ, role MP, gender unknown
- (PERSON) Person named in the excerpt: Matznetter, party SPÖ, role MP, gender unknown
- (PERSON) Person named in the excerpt: Petschnig, party FPÖ, role MP, gender unknown
- (PERSON) Person named in the excerpt: Steiner, party FPÖ, role MP, gender unknown
- (PERSON) Person named in the excerpt: Peter Wurm, party FPÖ, role MP, gender m, source: title in turn header
- (OUTSIDE THE EXCERPT) [T006] The President's call-up just before the speech (Präsident Dr. Walter Rosenkranz, m, RN/180): “Herr Abgeordneter Kühberger, Sie haben mich im Zuge Ihrer Rede mehrmals zu dem einen oder anderen aufgefordert. Ich möchte Ihnen nur sagen, dass wenn hier über Anträge aus dem Konsumentenschutzausschuss berichtet wird, alles, was aus dem Ausschuss an Dingen kommt, in ständiger Praxis zur Sache dazugehört (Abg. Wurm [FPÖ]: Danke, Herr Präsident!); nicht nur der konkrete Antrag, sondern auch Fragen, die sich aus dem Ausschuss selbst ergeben. Das ist an sich durchgängige Praxis. Ich muss Sie auch enttäuschen, was die Macht jedes Präsidenten, der hier den Vorsitz führt, betrifft. Die Abgeordneten sind Herren und Frauen ihrer selbst und können entscheiden, wobei sie zuhören und wobei nicht. Ich kann sie zu nichts auffordern. Ich halte es aber für sinnvoll, dass die Abgeordneten den Ausführungen der Redner:innen – sowohl hier am Rednerpult als auch von der Regierungsbank – aufmerksam zuhören, denn es kann für alle etwas für ihre politischen, zukünftigen Entscheidungen bringen. (Zwischenruf des Abg. Darmann [FPÖ].) Damit man dem am Rednerpult Gesagten auch wieder weiterhin zuhören kann, darf ich jetzt um die nächste Wortmeldung ersuchen: Frau Abgeordnete Holzegger mit 3 Minuten Redezeit.” — reactions inside this call-up: interjection: Wurm – “Danke, Herr Präsident!”; interjection: Darmann
- (NOT IN PROTOCOL) No record found for: Kolm, Schiefer. Do not guess their party, gender or first name.

**Question:** 2 – Do interjections occur in this excerpt and what are they? For each instance, please state who calls out (name, gender, party) and what is said. Finish with the total number.

Abgeordnete Ines Holzegger (NEOS): Vielen herzlichen Dank, Herr Präsident! Werte Frau Staatssekretärin! Hohes Haus! (Zwischenruf des Abg. Matznetter [SPÖ].) Liebe Zuseherinnen und Zuseher! Aktuell herrscht wieder Goldgräberstimmung, aber es ist nicht so wirklich eine Gräberstimmung, mehr eine Ankaufstimmung. Stellen Sie sich vor: ein Gasthaus am Land. In der Stube sitzt ein sehr freundlicher Herr, der anbietet, Ihren alten Schmuck, Ihr altes Gold zu wirklichen Toppreisen zu kaufen. (Abg. Darmann [FPÖ] – erheitert --: Ja, das ist die übliche Praxis in einem Landgasthaus!) Die Anzeige dafür haben Sie aus dem Postkasten – ein Flyer – beziehungsweise haben Sie es in der Wochenzeitung, der Sie vertrauen, oder auf sozialen Medien – Facebook und so weiter – gesehen. Für ganz viele ältere Menschen wirkt das harmlos und durchaus seriös. Was sie aber nicht wissen: Da geht es nicht immer fair zu. Denn wenn man dann nach dem Verkauf zu Hause ankommt, kommt man vielleicht drauf, dass man gescammt wurde – wir haben es vorhin schon gehört. Dann ist es leider schon zu spät. Der Ankäufer ist weg, wir können ihn nicht mehr finden. Lassen Sie mich auch eines in aller Deutlichkeit sagen: Das hat nichts und rein gar nichts mit fairem Wettbewerb zu tun. Denken wir nur an die Juwelierinnen und Juweliere, die sich an wirklich strenge Regeln halten müssen, und die tagtäglich damit konfrontiert sind, dann in die gleiche Schublade wie diese windigen Goldankäufer, die mobil unterwegs sind, gesteckt zu werden! Es gibt durchaus aus gutem Grund strenge Regeln, aber diese müssen auch für alle gelten. Das ist richtig so, denn besonders beim Gold geht es um jedes Gramm. Jedes Gramm kann wirklich viel Geld bedeuten, das dann am Ende in der Tasche fehlt. Egal ob mobil oder stationär, die Regeln müssen einfach für alle gelten. Darum brauchen wir einfach bessere Kontrollen direkt vor Ort. Die Finanzpolizei, die Marktaufsicht müssen da konsequent durchgreifen. Ja, der Antrag ist ein erster Schritt. Selbstverständlich wollen wir, dass das nicht nur eine Willensbekundung ist, sondern dass wir auch ins Tun kommen. Das erwarten wir uns auch: dass die Umsetzung gut und schnell vonstattengeht. Ich weiß, es ist heute schon relativ spät. Ich weiß nicht, wie viele Zuseherinnen und Zuseher noch via Livestream dabei sind. Ich hoffe aber wirklich inständig, dass mit unserer Arbeit hier, mit der Berichterstattung über die Medien das Thema wirklich ein bisschen breiter in die Öffentlichkeit kommt, denn die Regeln sind eine Sache, aber Awareness ist die andere Sache. Es ist wirklich extrem wichtig, dass in Zukunft weniger Bürgerinnen und Bürger Opfer dieser Scams werden. Weil wir ja schon über die Anträge im Ausschuss sprechen, erlauben Sie mir noch ein paar kurze Sätze zum Kollegen Wurm. Ich finde es spannend, dass genau beim Konsumentenschutzpunkt die beiden Kolleginnen und Kollegen von Ihnen, die ich mir eigentlich im Ausschuss einmal wünschen würde, nicht da sind, nämlich den Kollegen Schiefer und die Kollegin Kolm. Denn ich wüsste wirklich gerne, wofür die FPÖ jetzt steht: Für ein komplett sozialistisch angelegtes Wirtschaftssystem, wo der Staat maximal eingreift (Ruf bei der SPÖ: Was?), oder für das andere, für die wirtschaftliche Freiheit? (Abg. Kaniak [FPÖ]: Für Freiheit! Merk dir das, ein Wort reicht: Freiheit! – Ruf bei der FPÖ: Bei uns hat alles Platz! Wir sind Volkspartei!) Ich weiß es nicht. Es sind irgendwie gemischte Signale, die ich da bekomme: Wurm und Kolm. (Ruf bei der FPÖ: Das ist nur eine Verständnisfrage!) Also vielleicht entscheiden Sie sich da einmal. (Beifall bei den NEOS. – Abg. Kaniak [FPÖ]: Für diese Empfindungsstörungen können wir aber nichts!) Ein letzter Punkt noch zu dem Antrag mit den drei Dezimalstellen bei den Tankstellen. (Abg. Wurm [FPÖ]: Das ist relativ unkompliziert!) Ich habe Ihnen das auch schon im Ausschuss erklärt: Es ist ja interessant, wenn man sich den Antrag – der ist ja öffentlich, den kann sich jeder ansehen – und das, worauf er basiert, anschaut. (Zwischenruf des Abg. Petschnig [FPÖ].) Zur Erinnerung: Wir haben 2026. Der Antrag basiert auf einer Presseaussendung des Arbö von 2009 (Abg. Wurm [FPÖ]: Genau!), in der der Arbö explizit sagt: Wenn die dritte Dezimalstelle gestrichen wird, kann es zu Preissteigerungen kommen. (Abg. Wurm [FPÖ]: Das haben Sie nicht genau gelesen, Frau Kollegin!) – Das wollen Sie? Wirklich? Das wollen Sie? (Beifall bei den NEOS.) Begründet wird es auch damit, dass wir die dritte Dezimalstelle haben, weil ja die Umstellung vom Schilling auf den Euro passiert ist. Ich habe gar nicht gewusst – ich gebe zu, ich bin ein bisschen jünger, aber ich kann mich nicht erinnern --, dass es in so vielen europäischen Ländern vor dem Euro den Schilling gab. (Abg. Wurm [FPÖ]: Nein, aber andere Lokalwährungen!) Denn es ist nicht nur Österreich, das diese dritte Dezimalstelle hat, aber vielleicht habe ich mich da einfach geirrt. (Abg. Steiner [FPÖ]: Es hat die D-Mark gegeben!) Jedenfalls finde ich es gut, dass wir uns heute für bessere Regeln beim mobilen Goldankauf aussprechen und ich hoffe, dass in Zukunft weniger Bürgerinnen und Bürger gescammt werden. – Vielen Dank. (Beifall bei den NEOS. – Abg. Wurm [FPÖ]: Frau Kollegin, Sie haben nichts über das Gold gesagt! – Abg. Holzegger [NEOS] – auf dem Weg zu ihrem Sitzplatz --: Natürlich hab ich etwas übers Gold gesagt!)

---

**Result:** **Yes, the excerpt contains 14 interjections by other members, plus one reply by the speaker herself that I count separately.** Gender is given only where the context states it. For the others it is "unclear", because "Abg." carries no gender information. Party names come from the protocol brackets or the context.

| # | Quote | Caller (gender, party) | Addressed | Notes |
|---|---|---|---|---|
| 1 | "(Zwischenruf des Abg. Matznetter [SPÖ].)" | Matznetter (gender unclear, SPÖ) | Unclear | The wording is not recorded. It comes right after "Hohes Haus!". |
| 2 | "(Abg. Darmann [FPÖ] – erheitert --: Ja, das ist die übliche Praxis in einem Landgasthaus!)" | Darmann (gender unclear, FPÖ) | Holzegger's gasthaus example | Likely ironic. The stage direction "erheitert" and the wording suggest mockery of her scenario. |
| 3 | "(Ruf bei der SPÖ: Was?)" | Unnamed SPÖ members | Holzegger's remark on a "komplett sozialistisch angelegtes Wirtschaftssystem" | It reads as an astonished or objecting query. |
| 4 | "(Abg. Kaniak [FPÖ]: Für Freiheit! Merk dir das, ein Wort reicht: Freiheit! …" | Kaniak (gender unclear, FPÖ) | Holzegger, who asked what the FPÖ stands for | It answers her question. The informal "Merk dir" uses "du", unlike her formal "Sie". |
| 5 | "… Ruf bei der FPÖ: Bei uns hat alles Platz! Wir sind Volkspartei!)" | Unnamed FPÖ members | Holzegger | A collective call, recorded in the same bracket as #4. |
| 6 | "(Ruf bei der FPÖ: Das ist nur eine Verständnisfrage!)" | Unnamed FPÖ members | Holzegger | It echoes her "Ich weiß es nicht". It may be defensive or ironic, but the text alone doesn't settle that. |
| 7 | "(Abg. Kaniak [FPÖ]: Für diese Empfindungsstörungen können wir aber nichts!)" | Kaniak (gender unclear, FPÖ) | Holzegger's "gemischte Signale" and her "entscheiden Sie sich" | Probably sarcastic. It frames her perception as a "Störung". |
| 8 | "(Abg. Wurm [FPÖ]: Das ist relativ unkompliziert!)" | Peter Wurm (m, FPÖ; title in turn header, per context) | Holzegger, on the fuel-price motion | It sounds like a factual rebuttal. |
| 9 | "(Zwischenruf des Abg. Petschnig [FPÖ].)" | Petschnig (gender unclear, FPÖ) | Unclear | The wording is not recorded. |
| 10 | "(Abg. Wurm [FPÖ]: Genau!)" | Wurm (m, FPÖ) | Holzegger | A genuine confirmation of her statement about the Arbö press release of 2009. |
| 11 | "(Abg. Wurm [FPÖ]: Das haben Sie nicht genau gelesen, Frau Kollegin!)" | Wurm (m, FPÖ) | Holzegger | It uses the formal "Sie" and the address "Frau Kollegin". It disputes her reading of the motion. |
| 12 | "(Abg. Wurm [FPÖ]: Nein, aber andere Lokalwährungen!)" | Wurm (m, FPÖ) | Holzegger's remark on the Schilling | A factual objection. |
| 13 | "(Abg. Steiner [FPÖ]: Es hat die D-Mark gegeben!)" | Steiner (gender unclear, FPÖ) | Holzegger | A factual objection. It plays on her remark that she may have been mistaken. |
| 14 | "(Abg. Wurm [FPÖ]: Frau Kollegin, Sie haben nichts über das Gold gesagt!)" | Wurm (m, FPÖ) | Holzegger | It uses "Frau Kollegin" and "Sie". It is a criticism and may be read as mildly provocative. |

**Not counted as interjections**
- "(Abg. Holzegger [NEOS] – auf dem Weg zu ihrem Sitzplatz --: Natürlich hab ich etwas übers Gold gesagt!)": this is the speaker's own reply to #14, not a call from another member. Type: reaction. Holzegger is female, NEOS [T007].
- The "(Beifall bei den NEOS.)" entries: they are applause, not interjections.
- Wurm's "Danke, Herr Präsident!" and Darmann's interjection in the President's call-up [T006]: these are outside the excerpt.

**Total: 14 interjections.** Wurm accounts for 5, Kaniak for 2, and there are 3 unnamed collective calls (1 SPÖ, 2 FPÖ). Matznetter, Darmann, Petschnig and Steiner have one each. In #1 and #9 the content is not recorded, so I can't say whether they are sarcastic. There are no calls to order in the excerpt.
