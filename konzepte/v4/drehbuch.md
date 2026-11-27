# Übergangs-Drehbuch V4 (27.11.2026)
Eugen 27.11.: Storyboard 2 = Seite für Friseure (HAARSCHARF, alle Frisuren, Frauen + Männer), Storyboard 4 = Seite für Barbershops (Männer schneiden Männer).

## A) HAARSCHARF – „Eine Umdrehung" (Studio-Grau #d8d5ce + Lackrot #c8102e, Archivo + Inter)
Leitidee: Ein Kopf dreht sich mit dem Scrollen einmal um 360°. Die rote Gradscheibe um den Kopf ist die Navigation (0° Start · 90° Schnitt · 180° Nacken · 270° Bart · 360° Look-Finder). Danach dreht die Seite weiter: Looks, Farbe, Stuhl, Team, Handy.
Bausteine: motionsites spin-product (Scroll-Drehung, Bildsequenz), getlayers artefakt (Objekt wandert von Bild zu Bild), getlayers halden (Hover hebt Karte an).

| # | Kapitel (Storyboard-Panel) | Übergang A → B | Verbindung |
|---|---|---|---|
| 0→1 | Laden → Hero (P1) | rote Gradscheibe zeichnet sich als Kreis, Riesen-Schriftzug HAARSCHARF fährt hinter den Kopf (Kopf verdeckt Buchstaben) | Startbild F-HERO im HTML |
| 1→2 | Hero 0° → Schnitt 90° (P2) | Kopf dreht sich per Scroll (Film 360°), Schriftzug schiebt nach links weg, Callouts 0,5/3/9 mm zeichnen sich als rote Linien an den Fade | Film-Bildsequenz |
| 2→3 | 90° → Nacken 180° (P3) | Weiterdrehung, Callouts lösen sich, Linie „Nacken freihand" zeichnet sich | gleicher Film |
| 3→4 | 180° → Bart 270° (P4) | Weiterdrehung, Callout „Bart & Kontur" | gleicher Film |
| 4→5 | 270°/360° → Look-Finder (P5) | Kopf kehrt nach vorn zurück und schrumpft in die Mitte-Kachel des 6er-Rasters, die anderen 5 Looks fliegen von außen ein (artefakt: Objekt wandert in die Karte) | Match-Cut Kopf → Kachel |
| 5→6 | Look-Finder → Farbe (P6) | gewählte Kachel wächst zum Vollbild, wird zur Frau mit Kupferhaar (Kreis-Maske aus der Gradscheibe), Farbchips fahren unten ein | Kreis-Reveal |
| 6→7 | Farbe → Stuhl + Termin (P7) | Farbwelt-Kreis schrumpft zum roten Punkt = Knopf „Termin sichern", Stuhl dreht sich (Scroll-Rotation leicht 3D), Buchungskarte klappt auf | roter Punkt als Brücke |
| 7→8 | Termin → Team auf Drehteller (P8) | Stylisten-Avatare aus der Karte fliegen in die Gruppe, Drehteller-Ellipse zeichnet sich rot | Avatare → Personen |
| 8→9 | Team → Daten + Karriere → Kontakt/Handy (P9) | Kinetik-Wörter Ausbildung/Meisterkurs/4-Tage-Woche fahren rein, rote Balken Branchendaten wachsen, Kreis der Gradscheibe schließt sich zu 360° = Footer | Gradscheibe schließt |
Unterseiten: /beratung, /schnitt (Fade + Übergänge), /nacken, /bart, /looks/<6>, /farbe, /termin, /team, /karriere (Azubi + Fachkraft, 60-s-Bewerbung), /impressum, /datenschutz. Jede mit Zurück an dieselbe Stelle (#hash + scroll).
Interaktion: Gradscheibe klickbar (springt zu Grad), Look-Finder (3 Fragen → Empfehlung), Farbwechsel (5 echte Varianten), Termin mit Stylistenwahl + Slots (Beispiel), Nachschneide-Rechner, Bewertungen als Beispiel-Karten.
„Woran hat noch niemand gedacht?": (1) mm-Lineal: Schieber zeigt, was 0,5/3/6/9/12 mm bedeuten (Kopf-Ausschnitt); (2) „Foto vom Wunschlook schicken" direkt an den Stylisten; (3) Erinnerung „Wann wieder?" je Look als Kalender-Datei (.ics); (4) Kinderbonus? nein → Ruhige Stunde (stilles Termin-Fenster ohne Smalltalk).

## B) Barbershop – „Reinlaufen" (Beton-Hell #cbc7c0 + Schwarz #0b0b0b + Acid-Lime #d4ff3a, Anton + Space Grotesk)
Leitidee: Man läuft beim Scrollen von der nassen Nachtstraße durch die Glastür die Betonhalle entlang bis zum letzten Stuhl. Am Stuhl wird die Seite hell (Editorial), das Menü ist die Halle (Stühle = Kapitel).
Bausteine: Eugens Reel KONKRETE (Ablauf Straße→Stuhl→Editorial), getlayers house (Fahrt Bild für Bild per Scroll, Wörter in den Ecken), motionsites lookbook (Editorial-Raster).

| # | Kapitel | Übergang | Verbindung |
|---|---|---|---|
| 0→1 | Laden → Straße (P1) | Lime-Linie über der Tür zählt 0→100 % (Lader), wird zur Linie über der Tür | Startbild B-STREET im HTML |
| 1→2 | Straße → Halle (P2/P3) | Scroll spult Film A: Kamera geht auf die Tür zu, durch die Tür, die Halle entlang; Ecken-Wörter („Ohne Umweg." / „Stuhl frei.") schieben aus der Unschärfe | Film A |
| 2→3 | Halle → Stuhl (P4) | Film B: Kamera bis über die Schulter am Fade | letztes Bild A = erstes Bild B |
| 3→4 | Stuhl → Editorial hell (P5) | Bild friert ein, wird s/w und schiebt als Foto nach links (Clipper-Hand), Beton-Fläche wischt von unten hoch, „NULL KOMPROMISS." | Match: Clipper |
| 4→5 | Editorial → Menü (P6) | schwarze Fläche fällt wie Rolltor, Riesen-Menü TERMIN/LOOKS/TEAM/AKADEMIE/BESUCH, Hover zeigt Hallenfoto rechts | Rolltor |
| 5→6 | Menü → Looks (P7) | Wort LOOKS fährt nach oben zur Überschrift „WAS WIR KÖNNEN.", 4 Profile schieben ein | Wort → Headline |
| 6→7 | Looks → Stuhl buchen (P8) | gewählter Look wandert in die Buchungskarte (Leistung vorbelegt), Barber-Avatare, Slots | Look → Karte |
| 7→8 | Buchung → Akademie/Team → Handy/Kontakt (P9) | Halle von oben als Plan (Stühle als Punkte), Akademie-Film/Foto, Footer: Tür von innen, Lime-Linie | Halle als Klammer |
Unterseiten: /fade, /bart, /kontur, /looks/<4>, /team, /akademie (Ausbildung + Barber gesucht, 60-s-Bewerbung), /besuch, /buchen, /impressum, /datenschutz.
„Woran hat noch niemand gedacht?": (1) Live-Stuhl-Plan: welcher Stuhl gerade frei (Beispiel); (2) Fade-Höhen-Wähler low/mid/high am Profil; (3) „Wie immer"-Knopf: letzter Schnitt + gleicher Barber in einem Tipp; (4) Walk-in-Zeitfenster vs. Termin klar getrennt.
