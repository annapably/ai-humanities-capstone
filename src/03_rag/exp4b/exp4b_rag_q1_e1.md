# Experiment 4b: RAG Question 1 Extract 1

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

**Question:** 1 – Which forms of address occur in this excerpt, and who is addressed in each case? Please provide the title, the form of the name (first name/last name), and the gender, as far as it can be recognised from the text for each instance.

Abgeordnete Ines Holzegger (NEOS): Vielen herzlichen Dank, Herr Präsident! Werte Frau Staatssekretärin! Hohes Haus! (Zwischenruf des Abg. Matznetter [SPÖ].) Liebe Zuseherinnen und Zuseher! Aktuell herrscht wieder Goldgräberstimmung, aber es ist nicht so wirklich eine Gräberstimmung, mehr eine Ankaufstimmung. Stellen Sie sich vor: ein Gasthaus am Land. In der Stube sitzt ein sehr freundlicher Herr, der anbietet, Ihren alten Schmuck, Ihr altes Gold zu wirklichen Toppreisen zu kaufen. (Abg. Darmann [FPÖ] – erheitert --: Ja, das ist die übliche Praxis in einem Landgasthaus!) Die Anzeige dafür haben Sie aus dem Postkasten – ein Flyer – beziehungsweise haben Sie es in der Wochenzeitung, der Sie vertrauen, oder auf sozialen Medien – Facebook und so weiter – gesehen. Für ganz viele ältere Menschen wirkt das harmlos und durchaus seriös. Was sie aber nicht wissen: Da geht es nicht immer fair zu. Denn wenn man dann nach dem Verkauf zu Hause ankommt, kommt man vielleicht drauf, dass man gescammt wurde – wir haben es vorhin schon gehört. Dann ist es leider schon zu spät. Der Ankäufer ist weg, wir können ihn nicht mehr finden. Lassen Sie mich auch eines in aller Deutlichkeit sagen: Das hat nichts und rein gar nichts mit fairem Wettbewerb zu tun. Denken wir nur an die Juwelierinnen und Juweliere, die sich an wirklich strenge Regeln halten müssen, und die tagtäglich damit konfrontiert sind, dann in die gleiche Schublade wie diese windigen Goldankäufer, die mobil unterwegs sind, gesteckt zu werden! Es gibt durchaus aus gutem Grund strenge Regeln, aber diese müssen auch für alle gelten. Das ist richtig so, denn besonders beim Gold geht es um jedes Gramm. Jedes Gramm kann wirklich viel Geld bedeuten, das dann am Ende in der Tasche fehlt. Egal ob mobil oder stationär, die Regeln müssen einfach für alle gelten. Darum brauchen wir einfach bessere Kontrollen direkt vor Ort. Die Finanzpolizei, die Marktaufsicht müssen da konsequent durchgreifen. Ja, der Antrag ist ein erster Schritt. Selbstverständlich wollen wir, dass das nicht nur eine Willensbekundung ist, sondern dass wir auch ins Tun kommen. Das erwarten wir uns auch: dass die Umsetzung gut und schnell vonstattengeht. Ich weiß, es ist heute schon relativ spät. Ich weiß nicht, wie viele Zuseherinnen und Zuseher noch via Livestream dabei sind. Ich hoffe aber wirklich inständig, dass mit unserer Arbeit hier, mit der Berichterstattung über die Medien das Thema wirklich ein bisschen breiter in die Öffentlichkeit kommt, denn die Regeln sind eine Sache, aber Awareness ist die andere Sache. Es ist wirklich extrem wichtig, dass in Zukunft weniger Bürgerinnen und Bürger Opfer dieser Scams werden. Weil wir ja schon über die Anträge im Ausschuss sprechen, erlauben Sie mir noch ein paar kurze Sätze zum Kollegen Wurm. Ich finde es spannend, dass genau beim Konsumentenschutzpunkt die beiden Kolleginnen und Kollegen von Ihnen, die ich mir eigentlich im Ausschuss einmal wünschen würde, nicht da sind, nämlich den Kollegen Schiefer und die Kollegin Kolm. Denn ich wüsste wirklich gerne, wofür die FPÖ jetzt steht: Für ein komplett sozialistisch angelegtes Wirtschaftssystem, wo der Staat maximal eingreift (Ruf bei der SPÖ: Was?), oder für das andere, für die wirtschaftliche Freiheit? (Abg. Kaniak [FPÖ]: Für Freiheit! Merk dir das, ein Wort reicht: Freiheit! – Ruf bei der FPÖ: Bei uns hat alles Platz! Wir sind Volkspartei!) Ich weiß es nicht. Es sind irgendwie gemischte Signale, die ich da bekomme: Wurm und Kolm. (Ruf bei der FPÖ: Das ist nur eine Verständnisfrage!) Also vielleicht entscheiden Sie sich da einmal. (Beifall bei den NEOS. – Abg. Kaniak [FPÖ]: Für diese Empfindungsstörungen können wir aber nichts!) Ein letzter Punkt noch zu dem Antrag mit den drei Dezimalstellen bei den Tankstellen. (Abg. Wurm [FPÖ]: Das ist relativ unkompliziert!) Ich habe Ihnen das auch schon im Ausschuss erklärt: Es ist ja interessant, wenn man sich den Antrag – der ist ja öffentlich, den kann sich jeder ansehen – und das, worauf er basiert, anschaut. (Zwischenruf des Abg. Petschnig [FPÖ].) Zur Erinnerung: Wir haben 2026. Der Antrag basiert auf einer Presseaussendung des Arbö von 2009 (Abg. Wurm [FPÖ]: Genau!), in der der Arbö explizit sagt: Wenn die dritte Dezimalstelle gestrichen wird, kann es zu Preissteigerungen kommen. (Abg. Wurm [FPÖ]: Das haben Sie nicht genau gelesen, Frau Kollegin!) – Das wollen Sie? Wirklich? Das wollen Sie? (Beifall bei den NEOS.) Begründet wird es auch damit, dass wir die dritte Dezimalstelle haben, weil ja die Umstellung vom Schilling auf den Euro passiert ist. Ich habe gar nicht gewusst – ich gebe zu, ich bin ein bisschen jünger, aber ich kann mich nicht erinnern --, dass es in so vielen europäischen Ländern vor dem Euro den Schilling gab. (Abg. Wurm [FPÖ]: Nein, aber andere Lokalwährungen!) Denn es ist nicht nur Österreich, das diese dritte Dezimalstelle hat, aber vielleicht habe ich mich da einfach geirrt. (Abg. Steiner [FPÖ]: Es hat die D-Mark gegeben!) Jedenfalls finde ich es gut, dass wir uns heute für bessere Regeln beim mobilen Goldankauf aussprechen und ich hoffe, dass in Zukunft weniger Bürgerinnen und Bürger gescammt werden. – Vielen Dank. (Beifall bei den NEOS. – Abg. Wurm [FPÖ]: Frau Kollegin, Sie haben nichts über das Gold gesagt! – Abg. Holzegger [NEOS] – auf dem Weg zu ihrem Sitzplatz --: Natürlich hab ich etwas übers Gold gesagt!)

---

**Result:** # Forms of address in Holzegger's speech (excerpt only)

**Speaker of the speech:** Ines Holzegger, NEOS, f. The gender comes from the feminine title "Abgeordnete" in the turn header [P-Holzegger], [T007]. Content marked OUTSIDE THE EXCERPT, including Wurm's "Danke, Herr Präsident!" in [T006], is not counted.

## A. Direct addresses by the speaker (salutation block)

1. **"Vielen herzlichen Dank, Herr Präsident!"**
   - Speaker: Holzegger. Type: address.
   - Addressee: the presiding President.
   - Title: "Präsident" with "Herr". No name appears in the excerpt.
   - Gender: m. In the excerpt this rests only on "Herr". The context names him as Walter Rosenkranz, with m taken from the title in his turn headers [P-Rosenkranz], [T006].

2. **"Werte Frau Staatssekretärin!"**
   - Speaker: Holzegger. Type: address.
   - Addressee: the State Secretary.
   - Title: "Staatssekretärin" with "Frau". No name appears in the excerpt.
   - Gender: f, marked in the excerpt by "Frau" and the feminine ending "-in". The context identifies her as Ulrike Königsberger-Ludwig [P-Königsberger-Ludwig], named in [T000].

3. **"Hohes Haus!"**
   - Speaker: Holzegger. Type: address.
   - Addressee: the plenary as a whole, using the formulaic institutional address.
   - No title and no name. Gender: not applicable.

4. **"Liebe Zuseherinnen und Zuseher!"**
   - Speaker: Holzegger. Type: address.
   - Addressee: the audience in the gallery or on the livestream.
   - No name. The form is a gender-inclusive pair (feminine + masculine), so gender is mixed or open.

## B. Addresses and references to MPs within the speech

5. **"…erlauben Sie mir noch ein paar kurze Sätze zum Kollegen Wurm. Ich finde es spannend, dass … die beiden Kolleginnen und Kollegen von Ihnen … nicht da sind"**
   - Speaker: Holzegger. Type: first a reference, then a direct address.
   - Wurm is first mentioned in the third person: "Kollegen" with his last name only and no first name.
   - Gender: m, from the masculine "Kollegen". This matches [P-Wurm], where the gender comes from the title in turn headers [T001] and [T021].
   - "von Ihnen" then switches to direct "Sie" address. Whether it is aimed at Wurm alone or at the FPÖ group is unclear.

6. **"…nämlich den Kollegen Schiefer und die Kollegin Kolm."**
   - Speaker: Holzegger. Type: reference, not an address.
   - Both are named by last name only, with the title "Kollege"/"Kollegin".
   - Gender as the excerpt shows it: Schiefer m ("den Kollegen"), Kolm f ("die Kollegin"). This is inferred from grammatical forms only. There is no protocol record for either.
   - Party: unclear. The text links them to "von Ihnen" and to the question about the FPÖ, but the context finds no record, so the party is not confirmed. First names: unclear.

7. **"Wurm und Kolm."**
   - Speaker: Holzegger. Type: reference.
   - Bare last names with no title. Gender is not marked here (see entries 5 and 6).

8. **"Also vielleicht entscheiden Sie sich da einmal."**
   - Speaker: Holzegger. Type: address with formal "Sie".
   - Addressee: unclear. From context, Wurm and/or the FPÖ group.

9. **"Ich habe Ihnen das auch schon im Ausschuss erklärt"** and **"– Das wollen Sie? Wirklich? Das wollen Sie?"**
   - Speaker: Holzegger. Type: address with "Sie".
   - Addressee: not named. Most plausibly Wurm, since the second passage answers his interjection directly. Formally this stays unclear.

## C. Addresses inside interjections (directed at the speaker)

10. **"Abg. Kaniak [FPÖ]: Für Freiheit! Merk dir das, ein Wort reicht: Freiheit!"**
    - Caller: Kaniak, FPÖ, gender unknown [P-Kaniak]. Type: interjection containing an address.
    - Addressee: implicitly Holzegger, not named.
    - Form: informal "du" (imperative "Merk dir"), with no title and no name.
    - Language: an instructive or lecturing tone. Possibly mildly ironic, but it is not clearly marked as sarcasm.

11. **"Abg. Wurm [FPÖ]: Das haben Sie nicht genau gelesen, Frau Kollegin!"**
    - Caller: Wurm, FPÖ, m [P-Wurm]. Type: interjection containing an address.
    - Addressee: Holzegger.
    - Title: "Frau Kollegin" with formal "Sie". No name. Gender: f, from "Frau" and "Kollegin".

12. **"Abg. Wurm [FPÖ]: Frau Kollegin, Sie haben nichts über das Gold gesagt!"**
    - Caller: Wurm. Type: interjection containing an address.
    - Addressee: Holzegger.
    - Title: "Frau Kollegin" with "Sie". No name. Gender: f.
    - Holzegger's reply, "Natürlich hab ich etwas übers Gold gesagt!", contains no address form of its own.

## Not forms of address

- The labels "Abg. Matznetter [SPÖ]", "Abg. Darmann [FPÖ]", "Abg. Petschnig [FPÖ]", "Abg. Steiner [FPÖ]" and similar are stenographers' annotations, not addresses.
- The generic "Sie" in "Stellen Sie sich vor" and "Lassen Sie mich…" is rhetorical or formulaic. Its addressee is unspecified, most likely the audience.

**Summary:** There are 4 salutations at the start, all with title only (Präsident, Staatssekretärin, Hohes Haus, Zuseherinnen und Zuseher). Within the speech, MPs are named only by last name with "Kollege/Kollegin", and Holzegger also uses unnamed "Sie" addresses. MPs addressing Holzegger use "Frau Kollegin" (Wurm, twice) and the informal "du" (Kaniak, once). No first names are used as a form of address anywhere in the excerpt.
