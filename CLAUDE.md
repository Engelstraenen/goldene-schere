# PROJEKT-MASTERFILE – HAARSCHARF
Gilt zusätzlich zur globalen Masterfile (~/.claude/CLAUDE.md).

## 1. Ziel und Endprodukt
Musterwebseite (Demo für Kaltakquise) für Friseursalons / Barbershops. Fiktive Marke HAARSCHARF.
Modern, cool, praxisbezogen, löst echte Friseur-Probleme:
- Telefon klingelt beim Schneiden → Online-Termin 24/7, Stylist wählen
- No-Shows / Lücken → Erinnerung, Warteliste, Last-Minute-Lücken
- Beratung / Preis vorher unklar → Look-Finder / Haarfoto schicken
- Fachkräfte- und Azubimangel → eigenes Recruiting-Kapitel (Film + 60-s-Bewerbung)
- Bewertungen (Beispiel-Karten, markiert), Gutscheine

## 2. Qualitätsanspruch & Referenzen
Wie FARBKANTE, WARMHERZ, LICHTBOGEN, Aufbau wie FLUTLICHT27 (Film-Kapitel ↔ Motion Design).
Handwerks-Demo-Regeln der globalen Masterfile gelten (Leitmotiv Profi-Werkzeug: Schere, Folien, Clipper; Filme Vorher → Arbeit → Ergebnis).

## 3. Regeln
Gratis zuerst (sjinn Unlimited). Bezahlte Endrender nur nach OK. Demo → GitHub Pages (Engelstraenen), öffentlich.

## 6. Workflow
1. 3 Design-Varianten als Storyboard-Bild (konzepte/) → Eugen wählt
2. First Frames 4K, Film-Drafts, Bau, Handy-Prüfung, Pages

## 9. Entschieden
- 23.11.2026: Projekt angelegt, Name HAARSCHARF (Demo-Marke).
- 23.11.2026: Eugen wählt Variante 3 „Der Fade“. Erste echte Seite damit: **Goldene Schere Ratingen-Mitte** (Kumpel von Eugen), alte Seite goldeneschere-herrenfriseur-ratingen.de, alle Inhalte übernehmen.
- 23.11.2026: Akzentfarbe Gold (#d7b24a, aus dem echten Logo) statt Signalrot, Layout/Typo (Anton, Beton-Schwarz) aus Fade-Storyboard. Echtes Logo als PNG.
- 23.11.2026: Laden nimmt KEINE Termine („Keine Terminvereinbarung möglich“) → statt Online-Buchung: Live-Öffnungsstatus (echt, berechnet), Wartezeit-Anzeige + Warteschlange als markiertes Beispiel.
- 23.11.2026: Startbild = GS-HA (echter Barber vor dem Laden, s/w, 4K), Eugen bestätigt. Clipper-Fahrt bleibt.
- 23.11.2026: Fremde Fotos nur als Referenz/Edit (alt/ in .gitignore); Bewertungen Google 4,8 / 281 (Stand 23.11.2026), kein Tripadvisor-/Trustpilot-Profil gefunden. Kundenstimmen = die 4 Zitate von der alten Seite des Inhabers (Quelle genannt).

- 24.11.2026: Eugen: Seite ist für **Goldene Schere Ratingen-Lintorf** (nicht Mitte). Adresse/Tel./Zeiten/Google auf Lintorf umgestellt; Bilder mit Mitte-Ladenfront (Fassade, Innenraum, Team vor dem Laden) werden durch Lintorf-Edits ersetzt (GSL-1/2/3, Referenz alt/lintorf/ = Google-Fotos, nur lokal). 
- 24.11.2026: Eugen: Impressum = Impressum der verlinkten Seite goldeneschere-herrenfriseur-ratingen.de (Markus Stein, Poststr. 2, USt-ID DE815626621) + Filiale Lintorf ergänzt. Kundenzitate, E-Mail, Facebook von seiner Seite bleiben. Nicht nach Inhaberdaten fragen, sondern auf der verlinkten Seite nachsehen.
- 24.11.2026: Eugen: altes Startbild GS-HA war Mitte (Poststraße) → neues Startbild LH-3 „Feierabend“ (Lintorf innen, Backsteinwand + goldener Schriftzug, Barber am Stuhl, fast s/w + Gold), Dreamina Sunburst 2K (2560×1440), Datei heroL3. LH-2 (Clipper-Fade innen) als Reserve heroL2. Keine KI-Personen in Außenszenen (wirken reinkopiert).

- 27.11.2026: NEUBAU V4 (Banger-Seiten, Ablauf V2.71). 4 Storyboards (konzepte/v4, vorschau/v4). Eugen wählt ZWEI Seiten: Storyboard 2 „Eine Umdrehung“ = Friseur für alle Frisuren (HAARSCHARF, Studio-Grau #d8d5ce + Lackrot #c8102e, Archivo + Inter) und Storyboard 4 „Reinlaufen“ (nach seinem Reel KONKRETE) = Barbershop, Männer schneiden Männer (Arbeitsname KANTE, Beton #cbc7c0 + Schwarz + Acid-Lime #d4ff3a, Anton + Space Grotesk). Goldene Schere (Repo goldene-schere) bleibt unverändert.
- 27.11.2026: Code je Seite in sites/haarscharf und sites/barber (eigene Git-Repos, im Haupt-Repo ignoriert). Bilder: konzepte/v4/bild_jobs.py → sjinn GPT Image 2 (Skript tools/sjinn_v4.js + sjinn_set.js, Format/Auflösung je Auftrag), holen tools/hol.py, Web-Fassung + Nachschärfen tools/web4.py, Personen-Masken (Riesenschrift hinter dem Kopf) tools/masken.py (rembg, ~/.venvs/rembg). Filme: konzepte/v4/film-prompts.md (Dreamina, Platz über Koordination).

- 27.11.2026: Barbershop ohne Reel neu als KANTE „Wisch drüber“ (SB1 auf Männer umgebaut, Aubergine #24121f + Mint #9fe3c6, Syne + Inter), Film V5b EIN Zug 15 s im Spiegel.
- 27.11.2026: Eugen lehnt Barbershop-Film ab (zwei Clips sichtbar, Halle wie 100 m). Neu: EIN Clip 15 s, nur Startbild (kompakter Laden), Tempo wie Reel KONKRETE (Tür 1 s, drin 1,5 s, Stuhl 3 s), Rest Handlung am Stuhl. Barber-Seite enger an die Reel-Vorlage (inkl. Preisliste). Zwei Repos: haarscharf-site (Friseur), barbershop-site (Barbershop).

- 27.11.2026: HAARSCHARF (Friseur, haarscharf-site) von Eugen ABGENOMMEN (Look-Finder Männer/Frauen, Team ohne Ellipse, Film geschärft v27j).
- 27.11.2026: Barbershop KANTE NICHT abgenommen, PAUSIERT (Eugen: Platz für ASTREIN + Dachdecker, kein neues Projekt). Feedback: „sieht nicht nach Barbershop-Design aus“, Personal nicht wie typische Barber gekleidet (Look/Outfits der Szene treffen), Idee „Wisch drüber“ an sich cool, Umsetzung noch „sehr low“. Beim Wiederaufnehmen: echte Barbershop-Bildsprache recherchieren, dann neue Storyboards. Keine Medienjobs bis dahin.

## 12. Filiale Lintorf – Fakten (Stand 24.11.2026, Google Maps)
- Goldene Schere Ratingen-Lintorf, Lintorfer Markt 4, 40885 Ratingen, Tel. 01575 9455704, keine eigene Website.
- Mo–Fr 9–18, Sa 9–15, So zu. Google 4,7 (301), Themen: Termin, Bart, Jungs, Team. Link maps.google.com/?cid=263689196648639723.
- Fotos bei Google: Innenraum mit Backsteinwand + goldenem Schriftzug, Team, keine Fassade.

## 11. Goldene Schere – Fakten Mitte (Stand 23.11.2026)
- Poststraße 2, 40878 Ratingen (Google + Impressum; Fußzeile alte Seite sagt „3“), Tel. 02102 8897878 (Kontaktseite zusätzlich 0176 63263808), E-Mail goldeneschere.no1@gmail.com (Impressum: goldeneschereratingenmitte@gmail.com). Inhaber Markus Stein, USt-ID DE815626621.
- Mo–Fr 9–18, Sa 9–16. Preise: Haarschnitt ab 19 €, Haare & Bart ab 29 €, Kinder ab 12 €.
- Google: 4,8 (281), Themen: Arbeit, zufrieden, Jungs, Team. Link maps.google.com/?cid=9956827690718121775. Zweite Filiale Ratingen-Lintorf (Lintorfer Markt 4, 4,7 / 301) – nicht auf der alten Seite.
- sjinn-Referenzen (Upload 23.11.): fassade f9315ab2…, innen 68c30892…, rasur 8274df15…, werkzeug 6ab55925…, bart c12d1be0…

## 7. Befehle
- V4 Vorschau: `python3 tools/serve.py 4440 sites/haarscharf` → http://localhost:4440 (HAARSCHARF) · `python3 tools/serve.py 4441 sites/barber` → http://localhost:4441 (Barbershop)
- V4 bauen: `cd sites/haarscharf && python3 build.py` bzw. `sites/barber`
- V4 prüfen: `python3 tools/shot4.py URL AUSGABE 1440x900,390x844 ".spin:0,#looks:0"`
- Vorschau: `python3 tools/serve.py 4390` → http://localhost:4390
- Prüfen: `python3 tools/shots.py http://localhost:4390/ /tmp/claude-501/gs 1440x900,390x844`


## 10. Ablage
Projekte/HAARSCHARF (Code, konzepte/, verlauf/)
