# Stand oranges Handy (30.12.2026)
`verse/car_phone.verse`: `python check.py chk_phone` meldet 0 echte Fehler, auch nicht in Manager und HUD. **Noch nie im Spiel gesehen.**

## Schnittstelle
Namen, Felder und Standardwerte wie in `phone_stub.txt`. `IsOpen()<transacts>:logic`.
- `Open(State)` startet auf HOME. `OpenAt(Page, State)` blaettert nur um, wenn das Handy schon offen ist.
- `Refresh(State)` schreibt nur Geaendertes auf der sichtbaren Seite, bei geschlossenem Handy passiert nichts.
- `Close()` darf mehrfach und nach dem Verlassen des Spielers kommen. `Closed` kommt einmal je Schliessen, auch beim roten X.
- Feste Bedeutungen: `Income` mit "/s" (das Plus setzt das Handy), `Upgrades.Level` nur die Zahl, `RebirthNumber` = naechster Rebirth, `RebirthLines` in der Reihenfolge weg, bleibt, Bonus. `Odds` mit genau 8 Zeilen: 3 Serien, dann 5 Seltenheiten (farbig, daneben das Glueck); sonst bis 15 Zeilen der Reihe nach.
- Nicht verfuegbare Knoepfe sind dunkler, melden aber trotzdem. Der Manager muss also selbst pruefen (tut er) und sagt, was fehlt.
- MY CARS zeigt alle Autos aus `Cars`, 12 je Blatt, auch die geparkten. Gleiche Autos sind eine Karte mit xN; "5 DRIVE" heisst, nur fuenf davon fahren.
- `UiPhoneHint(KeyText)`: 120 x 150, Text unter dem Symbol.
- Tasten zusaetzlich: Seiten Q/E und LB/RB, Autoblaetter Z/C und LT/RT, schliessen Escape/Back-Taste (Epics `/Verse.org/Input/UI`).

## Bilder zum Importieren
Alle 65 PNG aus `phone_out/` (24,6 MB unkomprimiert, BC7 etwa ein Viertel), Name = Dateiname.
- 63 mal `T_phone_*`: nach Textures, Einstellungen wie `scripts/13_hud_tex.py` (BC7, UI, keine Mipmaps, never_stream). Das Skript liest nur design_repo, der Pfad muss angepasst werden. Ohne diese Bilder baut Verse nicht.
- `T_sign_best_cars`, `T_sign_next_cars` (1024 x 512): wie die anderen Schilder, 11_signs.py und 12b_lesbar.py. Dafuer nach `signs_out/` kopieren. Originale 1920 x 1080: `phone_preview/sign_*.png`.
- **Zahlenfeld von NEXT CARS** in Bildpunkten von 1920 x 1080: **x 800, y 500, w 980, h 330** (Mitte 1290 / 665). Ecken 44 abgeschraegt, sicherer Textbereich x 850, y 530, w 880, h 270.
- Schon vorhandene Bilder, die mitbenutzt werden: `T_car_*_common`, `T_tile_*`.

## Neu zeichnen und pruefen
- `py -3.12 phone_preview/make_art.py [Name]` malt die Bilder.
- `py -3.12 phone_preview/preview.py` fuehrt die echte Verse-Datei in einem kleinen Nachbau aus und zeichnet alle Seiten in 16:9 und 4:3. Prueft Ueberlappung, Rand, Schrift ab 26 Punkten, Knoepfe ab 90, alle 14 Aktionen, Blaettern, doppeltes Schliessen. Stand: 0 Probleme. Kein Ersatz fuer einen Test im Spiel.

## Nur im Spiel zu klaeren
- Echte Schriftbreite (geschaetzt mit Arial Bold plus 5 Prozent).
- Controller: erreicht man vom Reiter unten jeden Knopf, und ist der weisse Rahmen gut zu sehen?
- Ob die Zusatztasten wirken, und ob Escape nicht zugleich das Fortnite-Menue oeffnet. Stoert es: die drei Zeilen `TriggeringInputAction` in `MakeShell` (und zwei in `MakeCars`) loeschen.
- Ob neue Seiten sofort erscheinen (`canvas.AddWidget` waehrend das Handy offen ist).
- Handy/Touch: Aussparung, Daumenreichweite; ob es ohne Tastatur eine Taste zum Oeffnen gibt.
- Meldungen mit zweizeiliger Ueberschrift liegen einige Sekunden auf der Oberkante des Handys.
