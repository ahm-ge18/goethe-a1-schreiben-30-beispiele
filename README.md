# Goethe-Zertifikat A1 — Schreiben (Teil 2) · 30 Musteraufgaben

**Live version:** https://ahm-ge18.github.io/goethe-a1-schreiben-30-beispiele/

A self-contained practice pack for the writing part of **Goethe-Zertifikat A1: Start Deutsch 1**, built on the official task format and the official rating criteria. 30 short-message tasks (*kurze Mitteilung*) with model answers, plus the rubric, a sentence bank, and a proofreading checklist.

Every model answer is 30–38 words and is written to reach the full **10 / 10** points of Teil 2.

---

## What's in here

| File | What it is |
| --- | --- |
| [`index.html`](index.html) | **Start here.** Single self-contained HTML file — no internet, no dependencies. Monochrome, Alice typeface (embedded as base64 woff2), print-friendly (A4 / PDF). Served as the GitHub Pages entry point. |
| [`goethe-a1-schreiben-30-beispiele.md`](goethe-a1-schreiben-30-beispiele.md) | The same content as Markdown, for reading, diffing, or pasting into a notes app. |
| `build_a1.py` | Generator: task data lives here as Python dicts and renders both files, so MD and HTML can never drift apart. |
| `alice-latin.woff2` | Font source embedded into the HTML build. |

---

## The exam, in one table

| | Teil 1 | Teil 2 |
| --- | --- | --- |
| Task | Fill in a form (5 gaps) | Write a short message (e-mail / note) |
| Time | about 20 minutes for both parts | |
| Length | 5 items | about 30 words |
| Raw points | 5 × 1 = **5** | **10** |

Writing is worth 25 of the 100 points of the whole exam. There is no separate pass mark for writing — you pass the exam with 60 points overall.

## The rating criteria (Teil 2)

| Criterion | Points | Meaning |
| --- | --- | --- |
| Erfüllung der Aufgabenstellung — per content point (3 points) | **3** | task fully dealt with and understandable |
| | **1,5** | only partly dealt with (language or content problems) |
| | **0** | not dealt with and/or not understandable |
| Kommunikative Gestaltung des Textes — once | **1** | appropriate for the text type (greeting, closing, name) |
| | **0,5** | untypical or missing phrases, e.g. no greeting |
| | **0** | no text-type-specific phrases at all |
| **Total** | **10** | 3 + 3 + 3 + 1 |

Three consequences worth internalising:

1. **Content beats grammar.** Grammar and vocabulary are not scored separately.
2. **A missing content point costs 3 of 10 points.** One unclear point still costs 1.5.
3. **Spelling only matters if it blocks understanding.** The official Goethe model answer with 33 words and several errors still scored 10/10, because every point was unambiguous.

## The 5-line recipe

```
1  Anrede          Liebe Frau Winter,  /  Sehr geehrte Damen und Herren,
2  Punkt 1         Warum schreibe ich?  (1 Satz)
3  Punkt 2         1–2 Sätze
4  Punkt 3         1–2 Sätze
5  Gruß + Name     Viele Grüße  /  Mit freundlichen Grüßen  +  Name
```

**du or Sie?** The task decides. Friends, family, well-known neighbours, classmates → *du*. Offices, hotels, schools, doctors, a new colleague, a landlord → *Sie*. Greeting and closing must match.

**Timing inside the 20 minutes:** 2 min read the three points and note keywords → 1 min greeting → 5 min three short blocks → 1 min closing and du/Sie check → 1 min count words and tick off the three points.

---

## Coverage — 30 tasks in 7 blocks

| Block | Aufgaben | Themes |
| --- | --- | --- |
| A | 1–5 | Geburtstag, Einweihungsparty, Grillfest, Einladung annehmen, Einladung absagen |
| B | 6–10 | krank im Kurs, Kind krank, krank bei der Arbeit, Arzttermin verschieben, zu spät |
| C | 11–14 | Kino, zusammen lernen, vom Bahnhof abholen, Zugverspätung |
| D | 15–19 | Urlaub/Blumen gießen, Wohnungssuche, Umzugshilfe, Paket, Lärm-Entschuldigung |
| E | 20–24 | Touristeninformation, Hotel, Restaurant, Postkarte, Fundsache |
| F | 25–28 | Deutschkurs, Schwimmkurs, Job-Anzeige, Computer-Hilfe |
| G | 29–30 | Glückwunsch, Dank für ein Geschenk |

The selection walks through the A1 topic areas named in the Goethe *Testbeschreibung*: person and personal relations, living, travel and transport, food and drink, shopping and services, education and learning, work, and leisure. Each task is tagged with the `du`/`Sie` register, so you practise both.

## How to use it

1. Read the task, cover the model answer, write your own version on paper in 10 minutes.
2. Compare against the model: tick each of the three content points, then Anrede/Gruß/Name.
3. Score yourself with the rubric above (3 / 1,5 / 0 per point, 1 / 0,5 / 0 for the text type). Anything under 8 means a content point was unclear — rewrite it, don't just correct the grammar.
4. Drill the "Wendung zum Merken" lines from the sentence bank until they come without thinking.

## Rebuilding

```bash
python3 build_a1.py     # writes index.html and the .md from the data in the script
```

Edit the `TASKS` list in `build_a1.py` to add or change tasks; word counts and both output files are regenerated automatically.

## Sources

Format, task wording and rating criteria follow the Goethe-Institut materials for *Start Deutsch 1*: Modellsatz (8. Auflage 2024), Übungssatz 01 and 02, and *Prüfungsziele · Testbeschreibung A1* (2022).

The tasks and answers here are **original practice material** written in that format — not real exam tasks. This repository is not affiliated with, endorsed by, or published by the Goethe-Institut.

## License

Personal study use. Text: [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). The Alice typeface is licensed under the SIL Open Font License 1.1.
