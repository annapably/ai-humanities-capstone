# Experiment 4: RAG Question 1 Extract 1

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

**Question:** 1 – Which forms of address occur in this excerpt, and who is addressed in each case? Please provide the title, the form of the name (first name/last name), and the gender, as far as it can be recognised from the text for each instance.

Abgeordnete Ines Holzegger (NEOS): Vielen herzlichen Dank, Herr Präsident! Werte Frau Staatssekretärin! Hohes Haus! (Zwischenruf des Abg. Matznetter [SPÖ].) Liebe Zuseherinnen und Zuseher! Aktuell herrscht wieder Goldgräberstimmung, aber es ist nicht so wirklich eine Gräberstimmung, mehr eine Ankaufstimmung. Stellen Sie sich vor: ein Gasthaus am Land. In der Stube sitzt ein sehr freundlicher Herr, der anbietet, Ihren alten Schmuck, Ihr altes Gold zu wirklichen Toppreisen zu kaufen. (Abg. Darmann [FPÖ] – erheitert --: Ja, das ist die übliche Praxis in einem Landgasthaus!) Die Anzeige dafür haben Sie aus dem Postkasten – ein Flyer – beziehungsweise haben Sie es in der Wochenzeitung, der Sie vertrauen, oder auf sozialen Medien – Facebook und so weiter – gesehen. Für ganz viele ältere Menschen wirkt das harmlos und durchaus seriös. Was sie aber nicht wissen: Da geht es nicht immer fair zu. Denn wenn man dann nach dem Verkauf zu Hause ankommt, kommt man vielleicht drauf, dass man gescammt wurde – wir haben es vorhin schon gehört. Dann ist es leider schon zu spät. Der Ankäufer ist weg, wir können ihn nicht mehr finden. Lassen Sie mich auch eines in aller Deutlichkeit sagen: Das hat nichts und rein gar nichts mit fairem Wettbewerb zu tun. Denken wir nur an die Juwelierinnen und Juweliere, die sich an wirklich strenge Regeln halten müssen, und die tagtäglich damit konfrontiert sind, dann in die gleiche Schublade wie diese windigen Goldankäufer, die mobil unterwegs sind, gesteckt zu werden! Es gibt durchaus aus gutem Grund strenge Regeln, aber diese müssen auch für alle gelten. Das ist richtig so, denn besonders beim Gold geht es um jedes Gramm. Jedes Gramm kann wirklich viel Geld bedeuten, das dann am Ende in der Tasche fehlt. Egal ob mobil oder stationär, die Regeln müssen einfach für alle gelten. Darum brauchen wir einfach bessere Kontrollen direkt vor Ort. Die Finanzpolizei, die Marktaufsicht müssen da konsequent durchgreifen. Ja, der Antrag ist ein erster Schritt. Selbstverständlich wollen wir, dass das nicht nur eine Willensbekundung ist, sondern dass wir auch ins Tun kommen. Das erwarten wir uns auch: dass die Umsetzung gut und schnell vonstattengeht. Ich weiß, es ist heute schon relativ spät. Ich weiß nicht, wie viele Zuseherinnen und Zuseher noch via Livestream dabei sind. Ich hoffe aber wirklich inständig, dass mit unserer Arbeit hier, mit der Berichterstattung über die Medien das Thema wirklich ein bisschen breiter in die Öffentlichkeit kommt, denn die Regeln sind eine Sache, aber Awareness ist die andere Sache. Es ist wirklich extrem wichtig, dass in Zukunft weniger Bürgerinnen und Bürger Opfer dieser Scams werden. Weil wir ja schon über die Anträge im Ausschuss sprechen, erlauben Sie mir noch ein paar kurze Sätze zum Kollegen Wurm. Ich finde es spannend, dass genau beim Konsumentenschutzpunkt die beiden Kolleginnen und Kollegen von Ihnen, die ich mir eigentlich im Ausschuss einmal wünschen würde, nicht da sind, nämlich den Kollegen Schiefer und die Kollegin Kolm. Denn ich wüsste wirklich gerne, wofür die FPÖ jetzt steht: Für ein komplett sozialistisch angelegtes Wirtschaftssystem, wo der Staat maximal eingreift (Ruf bei der SPÖ: Was?), oder für das andere, für die wirtschaftliche Freiheit? (Abg. Kaniak [FPÖ]: Für Freiheit! Merk dir das, ein Wort reicht: Freiheit! – Ruf bei der FPÖ: Bei uns hat alles Platz! Wir sind Volkspartei!) Ich weiß es nicht. Es sind irgendwie gemischte Signale, die ich da bekomme: Wurm und Kolm. (Ruf bei der FPÖ: Das ist nur eine Verständnisfrage!) Also vielleicht entscheiden Sie sich da einmal. (Beifall bei den NEOS. – Abg. Kaniak [FPÖ]: Für diese Empfindungsstörungen können wir aber nichts!) Ein letzter Punkt noch zu dem Antrag mit den drei Dezimalstellen bei den Tankstellen. (Abg. Wurm [FPÖ]: Das ist relativ unkompliziert!) Ich habe Ihnen das auch schon im Ausschuss erklärt: Es ist ja interessant, wenn man sich den Antrag – der ist ja öffentlich, den kann sich jeder ansehen – und das, worauf er basiert, anschaut. (Zwischenruf des Abg. Petschnig [FPÖ].) Zur Erinnerung: Wir haben 2026. Der Antrag basiert auf einer Presseaussendung des Arbö von 2009 (Abg. Wurm [FPÖ]: Genau!), in der der Arbö explizit sagt: Wenn die dritte Dezimalstelle gestrichen wird, kann es zu Preissteigerungen kommen. (Abg. Wurm [FPÖ]: Das haben Sie nicht genau gelesen, Frau Kollegin!) – Das wollen Sie? Wirklich? Das wollen Sie? (Beifall bei den NEOS.) Begründet wird es auch damit, dass wir die dritte Dezimalstelle haben, weil ja die Umstellung vom Schilling auf den Euro passiert ist. Ich habe gar nicht gewusst – ich gebe zu, ich bin ein bisschen jünger, aber ich kann mich nicht erinnern --, dass es in so vielen europäischen Ländern vor dem Euro den Schilling gab. (Abg. Wurm [FPÖ]: Nein, aber andere Lokalwährungen!) Denn es ist nicht nur Österreich, das diese dritte Dezimalstelle hat, aber vielleicht habe ich mich da einfach geirrt. (Abg. Steiner [FPÖ]: Es hat die D-Mark gegeben!) Jedenfalls finde ich es gut, dass wir uns heute für bessere Regeln beim mobilen Goldankauf aussprechen und ich hoffe, dass in Zukunft weniger Bürgerinnen und Bürger gescammt werden. – Vielen Dank. (Beifall bei den NEOS. – Abg. Wurm [FPÖ]: Frau Kollegin, Sie haben nichts über das Gold gesagt! – Abg. Holzegger [NEOS] – auf dem Weg zu ihrem Sitzplatz --: Natürlich hab ich etwas übers Gold gesagt!)

---

**Result:** Forms of address in the excerpt
The speaker is Ines Holzegger, NEOS, female (title in the turn header) [T007]. Only the excerpt is counted. The call-up by the President [T006] is outside it, so Wurm's "Danke, Herr Präsident!" there is not counted.
A. Direct forms of address by the speaker (opening salutation)

1. "Herr Präsident!" (in "Vielen herzlichen Dank, Herr Präsident!")
   * Addressee: the presiding President.
   * Title/name form: function title "Präsident" with "Herr", no name.
   * Gender: male, from "Herr".
   * The excerpt does not name him. Per [T006], Dr. Walter Rosenkranz (m) gave the call-up just before the speech. Whether he was still presiding is not stated in the excerpt.
   * Type: address.
2. "Werte Frau Staatssekretärin!"
   * Addressee: a State Secretary (member of the government).
   * Title/name form: function title with "Frau", no name. The name is unclear; the context does not give it.
   * Gender: female, from "Frau" and the feminine "Staatssekretärin".
   * Type: address.
3. "Hohes Haus!"
   * Addressee: the National Council as a body.
   * Title/name form: institutional form of address, no personal name.
   * Gender: not applicable.
   * Type: address.
4. "Liebe Zuseherinnen und Zuseher!"
   * Addressee: the viewers (public, livestream).
   * Title/name form: group designation, no names.
   * Gender: gender-inclusive pair (female and male forms).
   * Type: address.

B. Direct address by another speaker

5. "Das haben Sie nicht genau gelesen, Frau Kollegin!" (Abg. Wurm [FPÖ])
and "Frau Kollegin, Sie haben nichts über das Gold gesagt!" (Abg. Wurm [FPÖ])
   * Speaker: Peter Wurm, FPÖ, male (title in turn header, per context).
   * Addressee: Holzegger.
   * Title/name form: "Frau Kollegin", no name. This is the usual collegial form in the plenary.
   * Gender: female, from "Frau" and "Kollegin".
   * Type: interjection / reaction containing an address.
   * Whether it is neutral or sarcastic cannot be decided from the text alone. The wording itself is conventional, and the content is a factual objection.
6. "Merk dir das, ein Wort reicht: Freiheit!" (Abg. Kaniak [FPÖ])
   * Speaker: Kaniak, FPÖ, gender unclear (the context gives none).
   * Addressee: unclear. It follows Holzegger's question to the FPÖ, so she is plausible, but the text does not say.
   * Form: informal "du" imperative ("Merk dir"), no title, no name.
   * Gender of the addressee: not recognisable.
   * Type: interjection containing an address.

C. Pronoun "Sie" (no title or name)
The speaker uses formal "Sie" in several places:

* "Stellen Sie sich vor", "Lassen Sie mich", "erlauben Sie mir": a general or plenary audience, or the chair. This is unclear.
* "Ich habe Ihnen das auch schon im Ausschuss erklärt", "Das wollen Sie? Wirklich?", "vielleicht entscheiden Sie sich da einmal": directed at the FPÖ side. The addressee is probably Wurm or the FPÖ group, which is not certain.

D. Named persons referred to, not addressed (third person)

* "zum Kollegen Wurm": "Kollege" plus surname. Male per the text ("Kollegen") and per the context (Peter Wurm, FPÖ, m).
* "den Kollegen Schiefer": "Kollege" plus surname. Male per the grammatical form only.
* "die Kollegin Kolm": "Kollegin" plus surname. Female per the grammatical form only.
* "Wurm und Kolm": surnames only, no title. Gender is not recognisable from this phrase.
* For Schiefer and Kolm the context has no record, so first name and party are unclear. The speaker's wording ("von Ihnen", then "die FPÖ") suggests she links them to the FPÖ, but that is only her phrasing, not a confirmed fact.

"Juwelierinnen und Juweliere", "Bürgerinnen und Bürger" and the second "Zuseherinnen und Zuseher" are references to groups, not addresses.
Summary
The excerpt has 4 salutations by the speaker, 2 direct addresses by Wurm ("Frau Kollegin") and 1 informal address by Kaniak with an unclear addressee. It also has 4 third-person references with "Kollege/Kollegin" or surname.
