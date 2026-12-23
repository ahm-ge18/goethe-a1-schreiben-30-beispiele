# -*- coding: utf-8 -*-
"""Builds the A1 Schreiben practice set: Markdown + self-contained HTML."""
import base64, html, os, re, textwrap

TASKS = [
    # ---------------- 1-5: Einladungen & Feste ----------------
    dict(theme="Einladung zum Geburtstag", to="eine Freundin (du)",
         situation="Sie möchten Ihren Geburtstag feiern und Ihre Freundin Anna einladen. Schreiben Sie Anna eine E-Mail:",
         points=["Warum schreiben Sie?", "Sagen Sie: Wann und wo feiern Sie?", "Fragen Sie: Kommt sie?"],
         answer="""Liebe Anna,
am Samstag habe ich Geburtstag und möchte dich einladen.
Wir feiern um 19 Uhr bei mir zu Hause.
Kommst du auch? Bitte antworte mir bald.
Ich freue mich auf dich!
Viele Grüße
Marina""",
         note="Point 1 = sentence 1 (Geburtstag + einladen). Point 2 has both facts: time (19 Uhr) and place (bei mir zu Hause). Point 3 is a real question with a question mark, followed by a friendly closing. Greeting + name make it a proper e-mail.",
         phrase="Ich möchte dich zu meiner Party einladen."),

    dict(theme="Einweihungsparty", to="eine Nachbarin (Sie)",
         situation="Sie sind in eine neue Wohnung gezogen. Schreiben Sie Ihrer Nachbarin, Frau Berger:",
         points=["Warum schreiben Sie?", "Sagen Sie: Wann und wo ist die Party?", "Fragen Sie: Kommt sie?"],
         answer="""Liebe Frau Berger,
ich bin in die Wilhelmstraße 12 umgezogen und möchte Sie einladen.
Am Freitag um 18 Uhr feiern wir im dritten Stock.
Kommen Sie auch? Bitte antworten Sie mir kurz.
Herzliche Grüße
Sara Nowak""",
         note="Same task type as No. 1, but with Sie. Consistent Sie throughout (Sie einladen, Kommen Sie, antworten Sie) plus a formal-ish but warm greeting — exactly what the 'Kommunikative Gestaltung' point rewards.",
         phrase="Kommen Sie auch?"),

    dict(theme="Grillfest", to="einen Freund (du)",
         situation="Sie machen am Sonntag ein Grillfest im Garten. Schreiben Sie Ihrem Freund Jonas:",
         points=["Warum schreiben Sie?", "Sagen Sie: Wann und wo feiern Sie?", "Bitten Sie: Etwas mitbringen"],
         answer="""Lieber Jonas,
am Sonntag machen wir ein Grillfest, und ich möchte dich einladen.
Wir beginnen um 16 Uhr bei meinen Eltern im Garten.
Kannst du bitte einen Salat mitbringen?
Ich freue mich auf dich!
Viele Grüße
Tim""",
         note="Point 3 is a request, so it must be a request — 'Kannst du bitte ... mitbringen?' plus 'bitte'. Turning it into a statement ('Du bringst einen Salat mit') would risk 1,5 instead of 3 points.",
         phrase="Kannst du bitte … mitbringen?"),

    dict(theme="Einladung annehmen", to="eine Kollegin (Sie)",
         situation="Ihre Kollegin, Frau Berg, hat Sie am Samstag zum Abendessen eingeladen. Schreiben Sie Frau Berg:",
         points=["Danken Sie für die Einladung.", "Sagen Sie: Sie kommen gern.", "Fragen Sie: Was soll ich mitbringen?"],
         answer="""Liebe Frau Berg,
vielen Dank für Ihre Einladung zum Abendessen.
Ich komme sehr gern am Samstag zu Ihnen.
Was soll ich mitbringen? Ich kann einen Kuchen backen.
Bis Samstag und herzliche Grüße
Nina Roth""",
         note="A 'thank you' letter: one clear sentence per point, and the extra sentence ('Ich kann einen Kuchen backen') answers the question before she asks. Note 'zu Ihnen' — correct dative after 'zu'.",
         phrase="Vielen Dank für Ihre Einladung."),

    dict(theme="Einladung absagen", to="eine Freundin (du)",
         situation="Ihre Freundin Lena hat Sie zu ihrer Geburtstagsfeier am Samstag eingeladen. Sie können nicht kommen. Schreiben Sie Lena:",
         points=["Danken Sie für die Einladung und sagen Sie ab.", "Sagen Sie: Warum können Sie nicht kommen?", "Machen Sie einen neuen Vorschlag und gratulieren Sie."],
         answer="""Liebe Lena,
vielen Dank für die Einladung zu deiner Geburtstagsfeier.
Leider kann ich am Samstag nicht kommen, denn ich muss arbeiten.
Können wir uns am Sonntag treffen?
Alles Gute zum Geburtstag!
Viele Grüße
Emma""",
         note="'Leider' softens the refusal; 'denn' keeps the reason in one main clause, which is safer at A1 than a subordinate clause. The new date and the congratulation each get their own sentence.",
         phrase="Leider kann ich nicht kommen, denn ich muss arbeiten."),

    # ---------------- 6-10: Krankheit, Absage, Entschuldigung ----------------
    dict(theme="Krank im Deutschkurs", to="eine Lehrerin (Sie)",
         situation="Sie sind krank und können morgen nicht in den Deutschkurs kommen. Schreiben Sie Ihrer Lehrerin, Frau Winter:",
         points=["Warum schreiben Sie?", "Entschuldigen Sie sich.", "Fragen Sie: Hausaufgaben?"],
         answer="""Liebe Frau Winter,
ich bin krank und kann morgen nicht in den Kurs kommen.
Das tut mir leid. Ich habe Fieber.
Was sind die Hausaufgaben? Am Montag bin ich wieder da.
Viele Grüße
Ali Demir""",
         note="Illness letter = three fixed blocks: (1) krank + nicht kommen, (2) 'Das tut mir leid', (3) a question about homework. Adding when you return is a free, natural extra detail.",
         phrase="Das tut mir leid."),

    dict(theme="Mein Kind ist krank", to="eine Klassenlehrerin (Sie)",
         situation="Ihr Sohn ist krank und kann morgen nicht in die Schule kommen. Schreiben Sie der Klassenlehrerin, Frau Sommer:",
         points=["Warum schreiben Sie?", "Sagen Sie: Wie lange ist Ihr Sohn krank?", "Bitten Sie: Hausaufgaben schicken"],
         answer="""Liebe Frau Sommer,
mein Sohn Paul ist krank und kann morgen nicht in die Schule kommen.
Er hat Fieber und bleibt drei Tage zu Hause.
Können Sie uns bitte die Hausaufgaben schicken?
Viele Grüße
Ayla Yildiz""",
         note="A classic A1 task (a note from a parent). Watch the two accusatives: 'in die Schule' and 'die Hausaufgaben'. Sign with your own name, not the child's.",
         phrase="Können Sie uns bitte … schicken?"),

    dict(theme="Krank bei der Arbeit", to="den Chef (Sie)",
         situation="Sie sind krank und können heute nicht ins Büro kommen. Schreiben Sie Ihrem Chef, Herrn Krause:",
         points=["Warum schreiben Sie?", "Sagen Sie: Sie kommen morgen wieder.", "Fragen Sie: Was ist heute wichtig?"],
         answer="""Sehr geehrter Herr Krause,
ich bin krank und kann heute nicht ins Büro kommen.
Morgen bin ich wieder da.
Was ist heute wichtig? Bitte schreiben Sie mir eine E-Mail.
Mit freundlichen Grüßen
Olga Petrow""",
         note="Formal variant: 'Sehr geehrter Herr ...' + 'Mit freundlichen Grüßen'. Never mix 'Hallo Herr Krause' with 'Mit freundlichen Grüßen' — formal pairs with formal.",
         phrase="Ich bin krank und kann heute nicht … kommen."),

    dict(theme="Arzttermin verschieben", to="eine Arztpraxis (Sie)",
         situation="Sie haben am Dienstag einen Termin bei Dr. Weber, können aber nicht kommen. Schreiben Sie an die Praxis:",
         points=["Warum schreiben Sie?", "Sagen Sie: Warum können Sie nicht kommen?", "Fragen Sie: neuer Termin"],
         answer="""Sehr geehrte Damen und Herren,
ich habe am Dienstag einen Termin bei Dr. Weber.
Leider muss ich nach Hamburg fahren.
Kann ich am Donnerstag um 15 Uhr kommen?
Mit freundlichen Grüßen
Ivan Horvath""",
         note="When you write to an office you do not know, use 'Sehr geehrte Damen und Herren'. Mention the existing appointment first (so they can find you), then ask for a new one.",
         phrase="Kann ich einen neuen Termin bekommen?"),

    dict(theme="Zu spät zum Treffen", to="einen Freund (du)",
         situation="Sie wollten sich um 18 Uhr mit Ihrem Freund Max treffen, aber Sie kommen später. Schreiben Sie Max:",
         points=["Warum schreiben Sie?", "Sagen Sie: Warum kommen Sie später?", "Fragen Sie: Wo wartet er?"],
         answer="""Hallo Max,
es tut mir leid, ich komme später.
Mein Bus hatte 20 Minuten Verspätung.
Wo können wir uns treffen? Bitte warte im Café am Marktplatz.
Bis gleich!
Liebe Grüße
Sami""",
         note="Informal, so 'Hallo Max' is fine. The apology comes first — that is the real purpose of the message. The question is direct and the answer ('im Café') is given in the same breath.",
         phrase="Es tut mir leid, ich komme später."),

    # ---------------- 11-14: Verabredungen & Besuch ----------------
    dict(theme="Ins Kino verabreden", to="eine Freundin (du)",
         situation="Sie möchten am Freitag ins Kino gehen. Schreiben Sie Ihrer Freundin Lea:",
         points=["Warum schreiben Sie?", "Sagen Sie: Wann und welcher Film?", "Fragen Sie: Kommt sie mit?"],
         answer="""Liebe Lea,
am Freitag läuft ein neuer Film im Kino „Lux“.
Ich möchte ihn gern sehen. Er beginnt um 20 Uhr.
Kommst du mit? Wir können uns um 19.30 Uhr am Eingang treffen.
Liebe Grüße
Jonas""",
         note="'Kommst du mit?' is the standard A1 way to invite. Adding the meeting point answers the question you did not ask — examiners like a complete arrangement.",
         phrase="Kommst du mit?"),

    dict(theme="Zusammen lernen", to="einen Freund (du)",
         situation="Nächste Woche schreiben Sie einen Test im Deutschkurs. Schreiben Sie Ihrem Freund Samir:",
         points=["Warum schreiben Sie?", "Schlagen Sie vor: Wann und wo lernen?", "Bitten Sie: Grammatikbuch mitbringen"],
         answer="""Lieber Samir,
nächste Woche schreiben wir einen Test im Deutschkurs.
Wollen wir am Mittwoch zusammen lernen? Wir können bei mir lernen.
Kannst du bitte dein Grammatikbuch mitbringen?
Viele Grüße
Hana""",
         note="A suggestion plus a request in one short text: 'Wollen wir ...?' (proposal) and 'Kannst du bitte ...?' (request). Do not turn the request into a question about the future ('Bringst du ...?') — it weakens it.",
         phrase="Wollen wir zusammen lernen?"),

    dict(theme="Vom Bahnhof abholen", to="eine Freundin (du)",
         situation="Ihre Freundin Eva kommt am Samstag mit dem Zug. Schreiben Sie Eva:",
         points=["Warum schreiben Sie?", "Fragen Sie: Wann kommt der Zug an?", "Sagen Sie: Wo warten Sie?"],
         answer="""Liebe Eva,
ich möchte dich am Samstag vom Bahnhof abholen.
Wann kommt dein Zug an? Und auf welchem Gleis?
Ich warte vor der Information und halte ein Schild mit deinem Namen.
Bis Samstag!
Viele Grüße
Karim""",
         note="Two questions are allowed, but they must answer Point 2 and Point 3 separately. 'abholen' is separable: 'Ich hole dich ab' / 'Ich möchte dich abholen'.",
         phrase="Kannst du mich vom Bahnhof abholen?"),

    dict(theme="Zugverspätung", to="einen Freund (du)",
         situation="Ihr Zug hat Verspätung und Ihr Freund Jan wartet am Bahnhof. Schreiben Sie Jan:",
         points=["Warum schreiben Sie?", "Sagen Sie: Wann kommen Sie an?", "Sagen Sie: Wo soll er warten?"],
         answer="""Lieber Jan,
mein Zug hat 40 Minuten Verspätung.
Ich komme erst um 18.40 Uhr in Hamburg an.
Bitte warte nicht am Gleis, sondern im Café neben dem Bahnhof.
Es tut mir leid!
Viele Grüße
Lisa""",
         note="Information + instruction + apology. 'nicht ..., sondern ...' is an A1 connector worth learning by heart; times are written exactly (18.40 Uhr).",
         phrase="Mein Zug hat … Minuten Verspätung."),

    # ---------------- 15-19: Wohnen & Nachbarschaft ----------------
    dict(theme="Urlaub: Blumen gießen", to="eine Nachbarin (Sie)",
         situation="Sie fahren für zwei Wochen in Urlaub. Ihre Nachbarin, Frau Hansen, hat einen Schlüssel für Ihre Wohnung. Schreiben Sie Frau Hansen:",
         points=["Warum schreiben Sie?", "Bitten Sie: Blumen gießen", "Sagen Sie: Wann kommen Sie zurück?"],
         answer="""Liebe Frau Hansen,
am Montag fahre ich für zwei Wochen in Urlaub.
Können Sie bitte meine Blumen gießen? Der Schlüssel liegt bei Ihnen.
Am 20. Juli bin ich wieder da. Vielen Dank!
Herzliche Grüße
Marta Klein""",
         note="The neighbour task from the Goethe practice material. Point 2 must be a polite request ('Können Sie bitte ...?'), Point 3 a date — 'am 20. Juli', not 'der 20. Juli'.",
         phrase="Können Sie bitte meine Blumen gießen?"),

    dict(theme="Wohnungssuche", to="eine Hausverwaltung (Sie)",
         situation="Sie suchen ab September eine Wohnung in Leipzig. Schreiben Sie an die Hausverwaltung Meyer:",
         points=["Warum schreiben Sie?", "Sagen Sie: Was für eine Wohnung brauchen Sie?", "Fragen Sie: Wie hoch ist die Miete?"],
         answer="""Sehr geehrte Damen und Herren,
ich suche ab September eine Wohnung in Leipzig.
Wir sind drei Personen und brauchen drei Zimmer mit Balkon.
Wie hoch ist die Miete? Bitte schicken Sie mir Fotos.
Mit freundlichen Grüßen
Dana Ilic""",
         note="Numbers carry the content here: persons, rooms, month. 'Wie hoch ist die Miete?' is the fixed A1 question for rent — do not translate 'how much' literally.",
         phrase="Ich suche eine Wohnung für drei Monate."),

    dict(theme="Hilfe beim Umzug", to="einen Freund (du)",
         situation="Sie ziehen am Samstag in eine neue Wohnung um. Schreiben Sie Ihrem Freund Paul:",
         points=["Warum schreiben Sie?", "Bitten Sie: helfen", "Sagen Sie: Was machen Sie danach zusammen?"],
         answer="""Lieber Paul,
am Samstag ziehe ich in meine neue Wohnung um.
Kannst du mir bitte beim Umzug helfen? Wir haben viele Kartons.
Danach essen wir zusammen Pizza, ich lade dich ein.
Viele Grüße
Alex""",
         note="'beim Umzug helfen' (bei + Dativ) is the chunk to memorise. Offering food is the standard sweetener in German A1 texts — and it makes Point 3 concrete.",
         phrase="Kannst du mir bitte beim Umzug helfen?"),

    dict(theme="Paket beim Nachbarn", to="einen Nachbarn (Sie)",
         situation="Ihr Nachbar, Herr Weber, hat ein Paket für Sie angenommen. Sie sind erst am Abend zu Hause. Schreiben Sie Herrn Weber:",
         points=["Warum schreiben Sie?", "Sagen Sie: Wann sind Sie zu Hause?", "Fragen Sie: Wann können Sie das Paket holen?"],
         answer="""Lieber Herr Weber,
vielen Dank, dass Sie mein Paket angenommen haben.
Ich arbeite bis 18 Uhr und bin erst um 19 Uhr zu Hause.
Kann ich das Paket dann bei Ihnen abholen?
Herzliche Grüße
Nora Fischer""",
         note="The subclause 'dass Sie ... angenommen haben' is one of the few subordinate clauses worth having ready at A1. If you are unsure, write: 'Danke für mein Paket.' — still 3 points.",
         phrase="Vielen Dank, dass Sie … angenommen haben."),

    dict(theme="Entschuldigung für Lärm", to="die Nachbarn (Sie)",
         situation="Sie hatten am Samstag eine laute Party. Schreiben Sie Ihrer Nachbarfamilie, Familie Ritter:",
         points=["Warum schreiben Sie?", "Entschuldigen Sie sich.", "Machen Sie einen Vorschlag."],
         answer="""Liebe Familie Ritter,
ich möchte mich für die laute Party am Samstag entschuldigen.
Es tut mir leid, dass Sie nicht schlafen konnten.
Ich lade Sie zum Kaffee ein. Passt es Ihnen am Sonntag?
Viele Grüße
Boris Keller""",
         note="Complaint/apology texts need one clear apology formula. 'sich entschuldigen für' + accusative is fixed. Ending with a concrete invitation turns a complaint into good neighbourliness — and fills Point 3.",
         phrase="Ich möchte mich für … entschuldigen."),

    # ---------------- 20-24: Reisen, Hotel, Restaurant, Dienstleistung ----------------
    dict(theme="Anfrage an die Touristeninformation", to="ein Amt (Sie)",
         situation="Sie möchten im August für eine Woche nach Dresden fahren. Schreiben Sie an die Touristeninformation:",
         points=["Warum schreiben Sie?", "Bitten Sie: Informationen über das Kulturprogramm", "Fragen Sie: Hoteladressen?"],
         answer="""Sehr geehrte Damen und Herren,
im August möchte ich für eine Woche nach Dresden fahren.
Bitte schicken Sie mir Informationen über das Kulturprogramm.
Können Sie mir auch drei Hoteladressen schicken? Vielen Dank!
Mit freundlichen Grüßen
Ana Lopez""",
         note="This is the official Goethe model task. 'Bitten Sie' means a request ('Bitte schicken Sie mir ...'), 'Fragen Sie' means a question ('Können Sie ...?'). Two different verbs for two different points — do not use the same sentence twice.",
         phrase="Bitte schicken Sie mir Informationen über …"),

    dict(theme="Hotelzimmer reservieren", to="ein Hotel (Sie)",
         situation="Sie möchten im August mit Ihrer Partnerin nach München fahren. Schreiben Sie an das Hotel Sonne:",
         points=["Warum schreiben Sie?", "Sagen Sie: Welches Zimmer und wann?", "Fragen Sie: Preis mit Frühstück"],
         answer="""Sehr geehrte Damen und Herren,
ich möchte für zwei Nächte ein Doppelzimmer reservieren.
Wir kommen am 12. August und fahren am 14. August.
Was kostet das Zimmer mit Frühstück?
Mit freundlichen Grüßen
Marek Nowak""",
         note="Hotel requests are pure formula: Doppelzimmer/Einzelzimmer, 'für zwei Nächte', from–to dates, price, confirmation. Learn the four chunks and you can write any variant.",
         phrase="Ich möchte ein Zimmer reservieren."),

    dict(theme="Tisch im Restaurant", to="ein Restaurant (Sie)",
         situation="Sie möchten am Samstag mit Freunden essen gehen. Schreiben Sie an das Restaurant „Krone“:",
         points=["Warum schreiben Sie?", "Sagen Sie: Wann und wie viele Personen?", "Fragen Sie: Tisch draußen?"],
         answer="""Sehr geehrte Damen und Herren,
ich möchte für Samstag, den 5. Mai, einen Tisch reservieren.
Wir sind sechs Personen und kommen um 19 Uhr.
Haben Sie noch einen Tisch im Garten?
Vielen Dank und freundliche Grüße
Clara Beck""",
         note="Date with ordinal: 'Samstag, den 5. Mai'. 'Wir sind sechs Personen' is the safe pattern (not 'wir sind sechs Leute' — also fine, but keep it simple and consistent).",
         phrase="Ich möchte einen Tisch für vier Personen reservieren."),

    dict(theme="Gruß aus dem Urlaub", to="eine Freundin (du)",
         situation="Sie sind im Urlaub in Italien. Schreiben Sie Ihrer Freundin Sophie eine Karte:",
         points=["Warum schreiben Sie?", "Sagen Sie: Wie gefällt es Ihnen?", "Sagen Sie: Wann kommen Sie zurück?"],
         answer="""Liebe Sophie,
viele Grüße aus Italien! Das Wetter ist super und das Meer ist warm.
Wir essen jeden Tag Fisch und ich schwimme viel.
Am Sonntag bin ich wieder in Wien. Bis bald!
Liebe Grüße
Anna""",
         note="A postcard: greeting from the place, two positive details, return date. Keep the tense simple — present tense plus one time expression is enough at A1.",
         phrase="Viele Grüße aus …"),

    dict(theme="Etwas vergessen (Fundsache)", to="ein Fitnessstudio (Sie)",
         situation="Sie haben Ihre Tasche im Fitnessstudio vergessen. Schreiben Sie an das Studio:",
         points=["Warum schreiben Sie?", "Beschreiben Sie: die Tasche", "Fragen Sie: Wann können Sie sie abholen?"],
         answer="""Sehr geehrte Damen und Herren,
ich habe meine Sporttasche bei Ihnen vergessen.
Sie ist schwarz und darin sind Sportschuhe und ein Handtuch.
Kann ich die Tasche morgen abholen? Wann ist die Rezeption offen?
Mit freundlichen Grüßen
Elif Kaya""",
         note="Description with 'Sie ist schwarz' + 'darin sind ...' covers colour and contents in one line. Perfect tense 'habe ... vergessen' is the natural choice for something that already happened.",
         phrase="Ich habe … vergessen."),

    # ---------------- 25-28: Kurse, Arbeit, Freizeit ----------------
    dict(theme="Anfrage: Deutschkurs", to="eine Sprachschule (Sie)",
         situation="Sie möchten einen Deutschkurs machen. Schreiben Sie an die Sprachschule Lingua:",
         points=["Warum schreiben Sie?", "Sagen Sie: Welchen Kurs brauchen Sie?", "Fragen Sie: Preis und Kursbeginn"],
         answer="""Sehr geehrte Damen und Herren,
ich möchte einen Deutschkurs auf Niveau A1 machen.
Ich arbeite am Vormittag, deshalb brauche ich einen Kurs am Abend.
Was kostet der Kurs und wann beginnt er?
Mit freundlichen Grüßen
Yusuf Demir""",
         note="Course enquiries follow the same three moves every time: level, when you can come (with reason), price/start. 'deshalb' is a useful A1 connector for exactly this.",
         phrase="Was kostet der Kurs und wann beginnt er?"),

    dict(theme="Schwimmkurs / Sportverein", to="einen Verein (Sie)",
         situation="Sie möchten einen Schwimmkurs für Erwachsene machen. Schreiben Sie an das Sportzentrum:",
         points=["Warum schreiben Sie?", "Fragen Sie: Wann ist der Kurs?", "Fragen Sie: Was kostet er?"],
         answer="""Sehr geehrte Damen und Herren,
ich möchte einen Schwimmkurs für Erwachsene machen.
Ich kann nur am Wochenende kommen. Gibt es einen Kurs am Samstag?
Was kostet der Kurs? Vielen Dank!
Mit freundlichen Grüßen
Tomas Novak""",
         note="Two questions are fine — but each must be a full question with a question mark. 'Gibt es ...?' is the easiest yes/no question pattern at A1.",
         phrase="Gibt es einen Kurs am Samstag?"),

    dict(theme="Antwort auf eine Anzeige (Job)", to="ein Café (Sie)",
         situation="Sie haben eine Anzeige gelesen: Ein Café sucht Hilfe am Wochenende. Schreiben Sie an das Café:",
         points=["Warum schreiben Sie?", "Sagen Sie: Was können Sie?", "Fragen Sie: Wann können Sie anfangen?"],
         answer="""Sehr geehrte Damen und Herren,
ich habe Ihre Anzeige gelesen und möchte am Wochenende bei Ihnen arbeiten.
Ich habe zwei Jahre Erfahrung und spreche gut Deutsch.
Wann kann ich anfangen?
Mit freundlichen Grüßen
Omar Haddad""",
         note="Job texts: react to the ad ('Ich habe Ihre Anzeige gelesen'), name the time you are available, add one qualification. Keep it formal — this is a stranger, not a friend.",
         phrase="Ich habe Ihre Anzeige gelesen."),

    dict(theme="Hilfe mit dem Computer", to="einen Freund (du)",
         situation="Ihr Computer ist kaputt. Ihr Freund Michael kennt sich mit Computern aus. Schreiben Sie Michael:",
         points=["Warum schreiben Sie?", "Bitten Sie: helfen", "Fragen Sie: Wann hat er Zeit?"],
         answer="""Lieber Michael,
mein Computer ist kaputt und ich kann nicht mehr arbeiten.
Kannst du mir bitte helfen? Du kennst dich mit Computern gut aus.
Hast du am Dienstagabend Zeit?
Viele Grüße
Nina""",
         note="The compliment ('Du kennst dich ... aus') justifies the request and adds words that carry meaning — but the request itself must still be explicit.",
         phrase="Kannst du mir bitte helfen?"),

    # ---------------- 29-30: Danken & Gratulieren ----------------
    dict(theme="Glückwunsch zur Prüfung", to="einen Freund (du)",
         situation="Ihr Freund Karim hat die Deutschprüfung bestanden. Schreiben Sie ihm:",
         points=["Warum schreiben Sie?", "Gratulieren Sie.", "Schlagen Sie vor: zusammen feiern"],
         answer="""Lieber Karim,
ich habe gehört, dass du die Deutschprüfung bestanden hast.
Herzlichen Glückwunsch! Das ist eine tolle Leistung.
Wollen wir am Freitag zusammen feiern? Ich lade dich zum Essen ein.
Liebe Grüße
Sarah""",
         note="Congratulation texts are short by nature: news + 'Herzlichen Glückwunsch!' + one concrete proposal. 'Glückwunsch zum Geburtstag' vs. 'Glückwunsch zur Prüfung' — note zum/zur.",
         phrase="Herzlichen Glückwunsch!"),

    dict(theme="Dank für ein Geschenk", to="eine Freundin (du)",
         situation="Sie haben von Ihrer Freundin Lisa einen Pullover bekommen. Schreiben Sie Lisa:",
         points=["Warum schreiben Sie?", "Sagen Sie: Das Geschenk gefällt Ihnen.", "Sagen Sie: Was machen Sie damit?"],
         answer="""Liebe Lisa,
vielen Dank für das schöne Geschenk!
Der rote Pullover gefällt mir sehr gut und er passt perfekt.
Ich trage ihn morgen zum Kurs. Das war wirklich nett von dir.
Liebe Grüße
Marta""",
         note="'gefallen' takes the dative: 'Der Pullover gefällt mir'. Add a concrete detail (colour, size, first occasion) so Point 2 is not just one flat sentence.",
         phrase="Vielen Dank für das schöne Geschenk!"),
]

GROUPS = [
    ("Einladungen und Feste", 0, 5),
    ("Krankheit, Absage, Entschuldigung", 5, 10),
    ("Verabredungen und Besuch", 10, 14),
    ("Wohnen und Nachbarschaft", 14, 19),
    ("Reisen, Hotel, Restaurant, Dienstleistungen", 19, 24),
    ("Kurse, Arbeit und Freizeit", 24, 28),
    ("Danken und gratulieren", 28, 30),
]

REDEMITTEL = [
    ("Anreden (du)", ["Liebe Anna,", "Lieber Jonas,", "Hallo Max,", "Hallo Frau Berger,"]),
    ("Anreden (Sie)", ["Liebe Frau Winter,", "Lieber Herr Weber,", "Sehr geehrte Frau Sommer,",
                       "Sehr geehrter Herr Krause,", "Sehr geehrte Damen und Herren,"]),
    ("Grußformeln", ["Viele Grüße", "Liebe Grüße", "Herzliche Grüße",
                     "Mit freundlichen Grüßen", "Bis bald!", "Bis Samstag!"]),
    ("Einladen", ["Ich möchte dich zu meiner Party einladen.",
                  "Ich möchte Sie zu meiner Einweihungsparty einladen.",
                  "Kommst du mit?", "Kommen Sie auch?", "Ich lade dich zum Essen ein."]),
    ("Absagen", ["Leider kann ich am Samstag nicht kommen.",
                 "Das tut mir leid.", "Leider muss ich arbeiten.",
                 "Können wir uns am Sonntag treffen?", "Ich habe leider keine Zeit."]),
    ("Bitten", ["Kannst du mir bitte helfen?", "Können Sie mir bitte helfen?",
                "Kannst du bitte einen Salat mitbringen?",
                "Bitte schicken Sie mir Informationen.",
                "Bitte antworte mir bald.", "Bitte rufen Sie mich an."]),
    ("Fragen", ["Wann beginnt der Kurs?", "Was kostet das Zimmer?",
                "Wie hoch ist die Miete?", "Gibt es einen Kurs am Abend?",
                "Hast du am Samstag Zeit?", "Haben Sie am Montag Zeit?",
                "Wann kommt dein Zug an?", "Wo können wir uns treffen?"]),
    ("Termine und Ort", ["am Samstag um 19 Uhr", "am 12. August", "von 9 bis 12 Uhr",
                         "bei mir zu Hause", "im dritten Stock", "in der Gartenstraße 8",
                         "vor der Information", "im Café am Marktplatz"]),
    ("Entschuldigen", ["Es tut mir leid.", "Entschuldigen Sie bitte!",
                       "Ich möchte mich für die Party entschuldigen.",
                       "Das war wirklich nett von dir."]),
    ("Danken und gratulieren", ["Vielen Dank für Ihre Hilfe!", "Danke für die Einladung!",
                                "Herzlichen Glückwunsch!", "Alles Gute zum Geburtstag!",
                                "Ich freue mich auf dich!", "Ich freue mich auf Ihre Antwort."]),
]

THEMES = [
    ("Feste und Einladungen", "1, 2, 3, 4, 5"),
    ("Krankheit und Entschuldigung", "6, 7, 8, 9, 10"),
    ("Personen, Freunde, Verabredungen", "4, 5, 11, 12, 13, 14, 29, 30"),
    ("Wohnen, Umzug, Nachbarschaft", "2, 15, 16, 17, 18, 19"),
    ("Reisen, Verkehr, Unterkunft", "13, 14, 20, 21, 23"),
    ("Essen, Trinken, Lokale", "3, 22"),
    ("Dienstleistungen, Einkaufen, Fundsachen", "18, 24"),
    ("Kurse, Schule, Lernen", "6, 7, 12, 25, 26"),
    ("Arbeit und Beruf", "8, 27"),
    ("Freizeit, Sport, Unterhaltung", "11, 26, 28"),
]

SOURCES = ("Format, task wording and rating criteria follow the Goethe-Institut materials for "
           "Start Deutsch 1: Modellsatz (8. Auflage 2024), Übungssatz 01 and 02, and "
           "Prüfungsziele · Testbeschreibung A1 (2022). The tasks here are original practice tasks "
           "written in that format, not real exam tasks.")

CHECK = [
    "All three bullet points answered — one or two sentences each, in the order of the task.",
    "One sentence that says why you are writing (Point 1 is never optional: 3 points).",
    "A greeting (Anrede) — without it the text type score drops to 0.5.",
    "A closing (Gruß) and your name below it.",
    "du and Sie used consistently and matching the greeting.",
    "Requests written as requests (bitte / Können Sie …?), questions as questions (with ?).",
    "25–35 words: short sentences, verb in position 2, no nested clauses.",
    "Small spelling mistakes are not fatal — unclear content is.",
]

MISTAKES = [
    ("Forgetting Point 1", "No 'Warum schreiben Sie?' = up to 3 points gone. Write it first, always."),
    ("Mixing du and Sie", "'Liebe Frau Berg' + 'Kannst du mir helfen?' costs the text-type point and looks careless."),
    ("Request turned into a statement", "'Du bringst einen Salat mit.' instead of 'Kannst du bitte einen Salat mitbringen?' = only 1.5 points."),
    ("No greeting or no name", "'Hallo!' alone is accepted in modern e-mail style, but a greeting plus a name is safer and free."),
    ("Writing too much", "A 35-word clear text beats a 70-word text full of errors. Aim for about 30."),
    ("Wrong preposition", "'Ich fahre nach Hamburg' but 'Ich fahre zu meinen Eltern' / 'in die Schule'."),
    ("Guessing the task", "Read the three points twice and tick them off on the answer sheet afterwards."),
]

def wc(text):
    return len([w for w in re.split(r"\s+", text.strip()) if w])

# ---------------------------------------------------------------- Markdown
def md():
    L = []
    A = L.append
    A("# Goethe-Zertifikat A1 — Schreiben, Teil 2")
    A("")
    A("## 30 Musteraufgaben mit Musterlösungen")
    A("")
    A("Practice set for the *kurze Mitteilung* (short message / e-mail) in the writing part of "
      "**Goethe-Zertifikat A1: Start Deutsch 1**, built on the official task format and the official "
      "rating criteria. Every solution is written to score the full **10 / 10** points.")
    A("")
    A("---")
    A("")
    A("## 1. How this part of the exam works")
    A("")
    A("| | Teil 1 | Teil 2 |")
    A("|---|---|---|")
    A("| Task | Fill in a form (5 gaps) | Write a short message (e-mail / note) |")
    A("| Time | about 20 minutes for both parts | |")
    A("| Length | 5 items | about 30 words |")
    A("| Points | 5 × 1 = **5** | **10** |")
    A("")
    A("Writing gives 25 of the 100 points of the whole exam; you pass the exam with 60 points overall. "
      "There is no separate pass mark for writing.")
    A("")
    A("**The task always looks the same:**")
    A("")
    A("```")
    A("Situation (who you are, what happened, who you write to)")
    A("– Warum schreiben Sie?")
    A("– Sagen Sie: ... / Bitten Sie: ... / Fragen Sie: ...")
    A("– Sagen Sie: ... / Fragen Sie: ...")
    A("")
    A("Schreiben Sie zu jedem Punkt ein bis zwei Sätze (circa 30 Wörter).")
    A("Schreiben Sie auch eine Anrede und einen Gruß.")
    A("```")
    A("")
    A("## 2. The official rating criteria")
    A("")
    A("| Criterion | Points | Meaning |")
    A("|---|---|---|")
    A("| **Erfüllung der Aufgabenstellung** — per content point (3 points) | **3** | task fully dealt with and understandable |")
    A("| | **1,5** | only partly dealt with, because of language or content problems |")
    A("| | **0** | not dealt with and/or not understandable |")
    A("| **Kommunikative Gestaltung des Textes** — once | **1** | appropriate for the text type (greeting, closing, name) |")
    A("| | **0,5** | untypical or missing phrases, e.g. no greeting |")
    A("| | **0** | no text-type-specific phrases at all |")
    A("| **Total** | **10** | 3 + 3 + 3 + 1 |")
    A("")
    A("Three things follow directly from this table:")
    A("")
    A("1. **Content beats grammar.** Grammar and vocabulary are not rated separately. Two examiners score "
      "independently, then agree on one value.")
    A("2. **A missing content point is expensive** — 3 of 10 points. One unclear point still costs 1.5.")
    A("3. **Spelling only matters if it blocks understanding.** The Goethe model answer with 33 words and "
      "several errors still got 10/10, because every point was clear.")
    A("")
    A("## 3. The 5-line recipe")
    A("")
    A("```")
    A("1  Anrede            Liebe Frau Winter, / Sehr geehrte Damen und Herren,")
    A("2  Punkt 1           Warum schreibe ich?  (1 Satz)")
    A("3  Punkt 2           1–2 Sätze")
    A("4  Punkt 3           1–2 Sätze")
    A("5  Gruß + Name       Viele Grüße / Mit freundlichen Grüßen + Name")
    A("```")
    A("")
    A("**du or Sie?** The task decides. Friends, family, neighbours you know well, classmates → *du*. "
      "Offices, hotels, schools, doctors, a new colleague, a landlord → *Sie*. The greeting and the "
      "closing must match: `Liebe Frau Berger, …` + `Herzliche Grüße`; "
      "`Sehr geehrte Damen und Herren, …` + `Mit freundlichen Grüßen`.")
    A("")
    A("**A 10-minute plan inside the 20 minutes:** 2 min read the three points and note keywords → "
      "1 min write the greeting → 5 min write three short blocks → 1 min write the closing and check "
      "du/Sie → 1 min count words and tick off the three points.")
    A("")
    A("---")
    A("")
    A("## 4. The 30 tasks")
    A("")
    A("The set covers the A1 topic areas listed in the Goethe test description — private life, "
      "work, education, and public/services — so that no likely exam theme comes as a surprise:")
    A("")
    A("| Themenbereich | Aufgaben |")
    A("|---|---|")
    for th, nums in THEMES:
        A("| {} | {} |".format(th, nums))
    A("")
    for gname, start, end in GROUPS:
        A("### {}. {}".format("ABCDEFG"[GROUPS.index((gname, start, end))], gname))
        A("")
        for i in range(start, end):
            t = TASKS[i]
            n = i + 1
            A("#### Aufgabe {} — {}".format(n, t["theme"]))
            A("")
            A("**An:** {}".format(t["to"]))
            A("")
            A(t["situation"])
            A("")
            for p in t["points"]:
                A("- {}".format(p))
            A("")
            A("**Musterlösung** ({} Wörter)".format(wc(t["answer"])))
            A("")
            A("> " + t["answer"].replace("\n", "  \n> "))
            A("")
            A("*Why this scores 10/10:* {}".format(t["note"]))
            A("")
            A("*Wendung zum Merken:* `{}`".format(t["phrase"]))
            A("")
        A("---")
        A("")
    A("## 5. Redemittel — the sentence bank")
    A("")
    A("Learn these as blocks, not as grammar. They fit almost every A1 task.")
    A("")
    for title, items in REDEMITTEL:
        A("**{}**".format(title))
        A("")
        for it in items:
            A("- {}".format(it))
        A("")
    A("## 6. The seven mistakes that cost points")
    A("")
    A("| Mistake | What it costs |")
    A("|---|---|")
    for m, c in MISTAKES:
        A("| **{}** | {} |".format(m, c))
    A("")
    A("## 7. Final check before you hand in")
    A("")
    for c in CHECK:
        A("- [ ] {}".format(c))
    A("")
    A("---")
    A("")
    A("## 8. A note on the two examples you sent")
    A("")
    A("Both are official *Leistungsbeispiele* from the Goethe practice materials, and both were rated "
      "**10 points** — although the first one contains a number of spelling mistakes:")
    A("")
    A("| as written | correct |")
    A("|---|---|")
    for a, b in [("Libe Anna", "Liebe Anna"), ("Geburtstag Party", "Geburtstagsparty"),
                 ("ein Picknik", "ein Picknick"), ("viele Gemüsesalat", "viel Gemüsesalat"),
                 ("Fahhrad", "Fahrrad"), ("Ich warte deine antwort", "Ich warte auf deine Antwort")]:
        A("| {} | {} |".format(a, b))
    A("")
    A("That is the single most useful thing to understand about this task: **the examiners are looking for "
      "complete, understandable content points plus a correct greeting and closing — not for perfect "
      "German.** Write short sentences you control, make all three points unmistakable, and the points "
      "are yours.")
    A("")
    A("## 9. Sources")
    A("")
    A(SOURCES)
    A("")
    A("*Selbstständig erstellt als Übungsmaterial. Kein offizielles Material des Goethe-Instituts.*")
    A("")
    return "\n".join(L)

# ---------------------------------------------------------------- HTML
def esc(s):
    return html.escape(s, quote=False)

def inline(s):
    s = esc(s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<!\*)\*(?!\s)(.+?)(?<!\s)\*(?!\*)", r"<em>\1</em>", s)
    s = re.sub(r"`(.+?)`", r"<code>\1</code>", s)
    return s

def html_doc():
    b64 = base64.b64encode(open("alice-latin.woff2", "rb").read()).decode()

    css = """
@font-face{font-family:'Alice';font-style:normal;font-weight:400;font-display:swap;
src:url(data:font/woff2;base64,%s) format('woff2');}
:root{
  --ink:#111; --ink-2:#3a3a3a; --ink-3:#6a6a6a; --rule:#d8d8d8; --rule-2:#eaeaea;
  --paper:#fff; --wash:#f6f5f3; --wash-2:#efeee9;
}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%%}
body{margin:0;background:var(--paper);color:var(--ink);
  font-family:'Alice',Georgia,'Times New Roman',serif;
  font-size:18px;line-height:1.65;}
.wrap{max-width:47rem;margin:0 auto;padding:4rem 1.5rem 6rem}
header.masthead{border-bottom:2px solid var(--ink);padding-bottom:1.75rem;margin-bottom:2.5rem}
.kicker{font-size:.72rem;letter-spacing:.22em;text-transform:uppercase;color:var(--ink-3);margin:0 0 1rem}
h1{font-size:clamp(1.9rem,4.6vw,2.9rem);line-height:1.15;font-weight:400;margin:0 0 .6rem;letter-spacing:-.01em}
.sub{font-size:1.06rem;color:var(--ink-2);margin:0;max-width:38rem}
.meta{margin-top:1.4rem;display:flex;flex-wrap:wrap;gap:.5rem}
.chip{border:1px solid var(--rule);border-radius:999px;padding:.15rem .7rem;font-size:.78rem;
  letter-spacing:.04em;color:var(--ink-2);background:var(--wash)}
h2{font-size:1.42rem;font-weight:400;margin:3.4rem 0 1rem;padding-top:1.4rem;
  border-top:1px solid var(--rule);letter-spacing:-.005em}
h2:first-of-type{border-top:none;padding-top:0}
h3{font-size:.78rem;font-weight:400;text-transform:uppercase;letter-spacing:.2em;
  color:var(--ink-3);margin:2.8rem 0 1.4rem;padding-bottom:.5rem;border-bottom:1px solid var(--rule-2)}
h4{font-size:1.06rem;font-weight:400;margin:2.2rem 0 .1rem;letter-spacing:-.005em}
h4 .num{color:var(--ink-3);margin-right:.5rem}
p{margin:.75rem 0}
ul{margin:.7rem 0;padding-left:1.15rem}
li{margin:.28rem 0}
strong{font-weight:400;background:linear-gradient(transparent 62%%,var(--wash-2) 62%%)}
em{font-style:italic}
a{color:var(--ink)}
hr{border:none;border-top:1px solid var(--rule);margin:3rem 0}
code{font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:.86em;
  background:var(--wash);padding:.08em .35em;border-radius:2px}
pre{background:var(--wash);border:1px solid var(--rule-2);padding:1rem 1.1rem;overflow-x:auto;
  font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:.82rem;line-height:1.6}
pre code{background:none;padding:0;font-size:1em}
table{width:100%%;border-collapse:collapse;margin:1.2rem 0;font-size:.94rem}
th,td{text-align:left;vertical-align:top;padding:.55rem .7rem;border-bottom:1px solid var(--rule-2)}
th{font-weight:400;font-size:.72rem;letter-spacing:.14em;text-transform:uppercase;
  color:var(--ink-3);border-bottom:1px solid var(--rule)}
tbody tr:nth-child(odd){background:#fbfbfa}
blockquote{margin:.9rem 0 0;padding:1rem 1.25rem;background:var(--wash);
  border-left:2px solid var(--ink);white-space:pre-wrap;font-size:1.02rem}
blockquote p{margin:0}
.note{font-size:.94rem;color:var(--ink-2);margin:.85rem 0 0}
.phrase{font-size:.92rem;color:var(--ink-2);margin:.5rem 0 0}
.phrase code{background:var(--wash-2)}
.to{font-size:.88rem;color:var(--ink-3);margin:.2rem 0 0;letter-spacing:.01em}
.task{border-top:1px solid var(--rule-2);padding-top:1.6rem;margin-top:0}
.checklist{list-style:none;padding:0}
.checklist li{padding-left:1.85rem;position:relative;margin:.6rem 0}
.checklist li:before{content:"";position:absolute;left:0;top:.42em;width:.85rem;height:.85rem;
  border:1px solid var(--ink-3);background:#fff}
.colophon{margin-top:4rem;padding-top:1.2rem;border-top:1px solid var(--rule);
  font-size:.82rem;color:var(--ink-3)}
.toc{columns:2;column-gap:2rem;font-size:.9rem;margin:1rem 0 0;padding:0;list-style:none}
.toc li{margin:.15rem 0;break-inside:avoid;color:var(--ink-2)}
@media (max-width:640px){
  body{font-size:17px}
  .wrap{padding:2.5rem 1.15rem 4rem}
  .toc{columns:1}
  blockquote{padding:.85rem 1rem}
}
@media print{
  body{font-size:10.5pt}
  .wrap{max-width:none;padding:0}
  h2{page-break-after:avoid}
  h4{page-break-after:avoid}
  .task,blockquote,table,pre{page-break-inside:avoid}
  a{text-decoration:none}
}
""" % b64

    H = []
    A = H.append
    A("<!DOCTYPE html>")
    A('<html lang="de">')
    A("<head>")
    A('<meta charset="utf-8">')
    A('<meta name="viewport" content="width=device-width, initial-scale=1">')
    A("<title>Goethe A1 Schreiben — 30 Musteraufgaben mit Lösungen</title>")
    A('<meta name="description" content="30 practice tasks with model answers for the Goethe-Zertifikat A1 (Start Deutsch 1) writing part, built on the official task format and rating criteria.">')
    A("<style>" + css + "</style>")
    A("</head>")
    A("<body>")
    A('<div class="wrap">')

    A('<header class="masthead">')
    A('<p class="kicker">Goethe-Zertifikat A1 · Start Deutsch 1</p>')
    A("<h1>Schreiben, Teil 2 — 30 Musteraufgaben</h1>")
    A('<p class="sub">Short messages and e-mails, built on the official task format and the official '
      'rating criteria. Every model answer is written to reach the full 10 points.</p>')
    A('<div class="meta"><span class="chip">30 Aufgaben</span>'
      '<span class="chip">ca. 30 Wörter pro Text</span>'
      '<span class="chip">10 Punkte pro Aufgabe</span>'
      '<span class="chip">du &amp; Sie</span></div>')
    A("</header>")

    # 1
    A("<h2>1. How this part of the exam works</h2>")
    A("<table><thead><tr><th></th><th>Teil 1</th><th>Teil 2</th></tr></thead><tbody>"
      "<tr><td>Task</td><td>Fill in a form (5 gaps)</td><td>Write a short message (e-mail / note)</td></tr>"
      "<tr><td>Time</td><td colspan=\"2\">about 20 minutes for both parts</td></tr>"
      "<tr><td>Length</td><td>5 items</td><td>about 30 words</td></tr>"
      "<tr><td>Points</td><td>5 × 1 = <strong>5</strong></td><td><strong>10</strong></td></tr>"
      "</tbody></table>")
    A("<p>Writing gives 25 of the 100 points of the whole exam, and you pass the exam with 60 points "
      "overall. There is no separate pass mark for writing.</p>")
    A("<p><strong>The task always looks the same:</strong></p>")
    A("<pre><code>Situation (who you are, what happened, who you write to)\n"
      "– Warum schreiben Sie?\n"
      "– Sagen Sie: … / Bitten Sie: … / Fragen Sie: …\n"
      "– Sagen Sie: … / Fragen Sie: …\n\n"
      "Schreiben Sie zu jedem Punkt ein bis zwei Sätze (circa 30 Wörter).\n"
      "Schreiben Sie auch eine Anrede und einen Gruß.</code></pre>")

    # 2
    A("<h2>2. The official rating criteria</h2>")
    A("<table><thead><tr><th>Criterion</th><th>Points</th><th>Meaning</th></tr></thead><tbody>"
      "<tr><td rowspan=\"3\">Erfüllung der Aufgabenstellung<br><span style=\"color:#6a6a6a\">per content point (3 points each)</span></td>"
      "<td><strong>3</strong></td><td>task fully dealt with and understandable</td></tr>"
      "<tr><td><strong>1,5</strong></td><td>only partly dealt with, because of language or content problems</td></tr>"
      "<tr><td><strong>0</strong></td><td>not dealt with and/or not understandable</td></tr>"
      "<tr><td rowspan=\"3\">Kommunikative Gestaltung des Textes<br><span style=\"color:#6a6a6a\">once</span></td>"
      "<td><strong>1</strong></td><td>appropriate for the text type (greeting, closing, name)</td></tr>"
      "<tr><td><strong>0,5</strong></td><td>untypical or missing phrases, e.g. no greeting</td></tr>"
      "<tr><td><strong>0</strong></td><td>no text-type-specific phrases at all</td></tr>"
      "<tr><td><strong>Total</strong></td><td><strong>10</strong></td><td>3 + 3 + 3 + 1</td></tr>"
      "</tbody></table>")
    A("<p>Three things follow directly from this table:</p>")
    A("<ul>"
      "<li><strong>Content beats grammar.</strong> Grammar and vocabulary are not rated separately. Two "
      "examiners score independently, then agree on one value.</li>"
      "<li><strong>A missing content point is expensive</strong> — 3 of 10 points. One unclear point still costs 1.5.</li>"
      "<li><strong>Spelling only matters if it blocks understanding.</strong> The Goethe model answer of 33 "
      "words with several errors still got 10/10, because every point was clear.</li>"
      "</ul>")

    # 3
    A("<h2>3. The 5-line recipe</h2>")
    A("<pre><code>1  Anrede          Liebe Frau Winter,  /  Sehr geehrte Damen und Herren,\n"
      "2  Punkt 1         Warum schreibe ich?  (1 Satz)\n"
      "3  Punkt 2         1–2 Sätze\n"
      "4  Punkt 3         1–2 Sätze\n"
      "5  Gruß + Name     Viele Grüße  /  Mit freundlichen Grüßen  +  Name</code></pre>")
    A("<p><strong>du or Sie?</strong> The task decides. Friends, family, neighbours you know well, "
      "classmates → <em>du</em>. Offices, hotels, schools, doctors, a new colleague, a landlord → "
      "<em>Sie</em>. Greeting and closing must match: <code>Liebe Frau Berger, …</code> + "
      "<code>Herzliche Grüße</code>; <code>Sehr geehrte Damen und Herren, …</code> + "
      "<code>Mit freundlichen Grüßen</code>.</p>")
    A("<p><strong>A 10-minute plan inside the 20 minutes:</strong> 2 min read the three points and note "
      "keywords → 1 min write the greeting → 5 min write three short blocks → 1 min write the closing and "
      "check du/Sie → 1 min count words and tick off the three points.</p>")

    # 4 tasks
    A("<h2>4. The 30 tasks</h2>")
    A("<p>The set covers the A1 topic areas listed in the Goethe test description — private life, work, "
      "education, and public/services — so that no likely exam theme comes as a surprise:</p>")
    A("<table><thead><tr><th>Themenbereich</th><th>Aufgaben</th></tr></thead><tbody>")
    for th, nums in THEMES:
        A("<tr><td>{}</td><td>{}</td></tr>".format(esc(th), esc(nums)))
    A("</tbody></table>")
    A('<ul class="toc">')
    for i, t in enumerate(TASKS):
        A('<li>{} &nbsp;{}</li>'.format(i + 1, esc(t["theme"])))
    A("</ul>")
    letter = "ABCDEFG"
    for gi, (gname, start, end) in enumerate(GROUPS):
        A("<h3>{} &nbsp;·&nbsp; {}</h3>".format(letter[gi], esc(gname)))
        for i in range(start, end):
            t = TASKS[i]
            n = i + 1
            A('<section class="task">')
            A('<h4><span class="num">{}</span>{}</h4>'.format(n, esc(t["theme"])))
            A('<p class="to">An: {}</p>'.format(esc(t["to"])))
            A("<p>{}</p>".format(esc(t["situation"])))
            A("<ul>")
            for p in t["points"]:
                A("<li>{}</li>".format(esc(p)))
            A("</ul>")
            A('<blockquote><p>{}</p></blockquote>'.format(esc(t["answer"])))
            A('<p class="note"><em>Why this scores 10/10:</em> {}</p>'.format(esc(t["note"])))
            A('<p class="phrase">Wendung zum Merken <span style="color:#6a6a6a">(phrase to remember)</span>: <code>{}</code></p>'.format(esc(t["phrase"])))
            A("</section>")
    A("<hr>")

    # 5
    A("<h2>5. Redemittel — the sentence bank</h2>")
    A("<p>Learn these as blocks, not as grammar. They fit almost every A1 task.</p>")
    for title, items in REDEMITTEL:
        A("<h4>{}</h4>".format(esc(title)))
        A("<ul>")
        for it in items:
            A("<li>{}</li>".format(esc(it)))
        A("</ul>")

    # 6
    A("<h2>6. The seven mistakes that cost points</h2>")
    A("<table><thead><tr><th>Mistake</th><th>What it costs</th></tr></thead><tbody>")
    for m, c in MISTAKES:
        A("<tr><td><strong>{}</strong></td><td>{}</td></tr>".format(esc(m), esc(c)))
    A("</tbody></table>")

    # 7
    A("<h2>7. Final check before you hand in</h2>")
    A('<ul class="checklist">')
    for c in CHECK:
        A("<li>{}</li>".format(esc(c)))
    A("</ul>")

    # 8
    A("<h2>8. A note on the two examples you sent</h2>")
    A("<p>Both are official <em>Leistungsbeispiele</em> from the Goethe practice materials, and both were "
      "rated <strong>10 points</strong> — although the first one contains a number of spelling mistakes:</p>")
    A("<table><thead><tr><th>as written</th><th>correct</th></tr></thead><tbody>")
    for a, b in [("Libe Anna", "Liebe Anna"), ("Geburtstag Party", "Geburtstagsparty"),
                 ("ein Picknik", "ein Picknick"), ("viele Gemüsesalat", "viel Gemüsesalat"),
                 ("Fahhrad", "Fahrrad"), ("Ich warte deine antwort", "Ich warte auf deine Antwort")]:
        A("<tr><td>{}</td><td>{}</td></tr>".format(esc(a), esc(b)))
    A("</tbody></table>")
    A("<p>That is the single most useful thing to understand about this task: <strong>the examiners are "
      "looking for complete, understandable content points plus a correct greeting and closing — not for "
      "perfect German.</strong> Write short sentences you control, make all three points unmistakable, "
      "and the points are yours.</p>")

    A("<h2>9. Sources</h2>")
    A("<p>{}</p>".format(esc(SOURCES)))
    A('<p class="colophon">Selbstständig erstelltes Übungsmaterial. Kein offizielles Material des '
      'Goethe-Instituts.</p>')
    A("</div>")
    A("</body>")
    A("</html>")
    return "\n".join(H)

if __name__ == "__main__":
    open("goethe-a1-schreiben-30-beispiele.md", "w", encoding="utf-8").write(md())
    open("goethe-a1-schreiben-30-beispiele.html", "w", encoding="utf-8").write(html_doc())
    print("tasks:", len(TASKS))
    for i, t in enumerate(TASKS, 1):
        print(i, wc(t["answer"]), t["theme"])
