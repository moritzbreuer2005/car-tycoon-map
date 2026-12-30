# Kartenrand: Stand 30.12.2026, fertig am Rechner, noch nicht in UEFN
Osten Hafen (Kai, 4 Kraene, 3 Containerschiffe, Leuchtturm, Segelboote, Meer), Norden Stadt in zwei Ebenen mit Fernsehturm, Westen Rennpark (3 Tribuenen, Riesenrad, Huegel mit Windraedern), Sueden Hochstrasse mit Verkehr, Haine, Huegel.
Naeher dran: Ringstrasse mit Hecke, Leitplanke, Reifen, Laternen, Fahnen (Osten, Sueden, Westen); 2 Tribuenen an der Rennstrecke; 6 Werbetuerme (Turbo Toast, Banana Oil, Wobble Wheels: erfunden, nicht auf bestehende Marken geprueft); 7 Ballons.

## Zahlen
14 Modelle, 96 Teile (davon 9 mal vorhandenes SM_Tree), 69.179 Dreiecke (Grenze 70.000). Groesstes Modell EdgeWheel 2.160.
Freie Flaechen (Plaetze, Mitte, Lobby, Strecke, Geschaefte, Wege): nichts ragt hinein, kleinster Abstand 117 cm.
Ebenen mit weniger als 2 cm Abstand: 0. Die 2 gemeldeten Paare (Schaum/Wasser am Nordufer) sind Fehlalarm, dort sind es 10 cm.

## Dateien
models/edge.py (Modelle, Anordnung `place()`, Pruefung, Vorschau), models/out_edge/ (14 OBJ, edge_layout.json, geo_base.py = eingefrorene Kopie von geo.py, wird gebraucht), models/view_edge_*.png (17 Ansichten, view_edge_teile = Einzelteile), scripts/17_edge_import.py, scripts/24_edge.py.
Aendern: in edge.py, dann `py -3.12 edge.py bau`, `edge.py ebenen`, `edge.py bild plot1 plot5 ...`. Nur Orte geaendert: danach reicht 24_edge.py.

## Einbau (10a.py muss vorher gelaufen sein: Palette, M_Pal, MI_Paint_*)
1. `run.sh 17_edge_import.py`, dann `run.sh 17_edge_import.py "TEIL=1"`: jede Zeile muss "Masse stimmen" melden.
2. `run.sh 18_lods.py 'ONLY="Edge"'`, wiederholen bis "offen: 0".
3. `run.sh 24_edge.py`: loescht Edge_* und W_Tree_* (die 44 Zufallspalmen) und stellt alles in Ordner "Rand". Nach jedem 20_world.py wiederholen, sonst kommen die alten Palmen zurueck.
4. Speichern, validieren, Bilder ansehen.
Wird SM_Tree durch die neuen Modelle groesser, laesst 24_edge.py so viele Palmen weg, dass 70.000 nicht ueberschritten werden.

## Technik
Weiche Normalen stehen in den OBJ (Kanten unter 42 Grad). Ferne Teile ohne Kollision und Schatten; Wasser mit Kollision, ohne Schatten. Farbwechsel (Kraene, Schiffe, Ballons, Hochhaus, Lkw) ueber MI_Paint_* am Platz "Paint". is_spatially_loaded wird ausgeschaltet.

## Ungeprueft
- Alles in UEFN: 17 ist nur auf Schreibfehler geprueft, 24 lief gegen einen nachgestellten Editor. Import der Normalen, Licht, Bildrate, Speicherbedarf und Validierung offen.
- Performance-Modus und Handy: Flimmern ferner Fenster (Abstand 18 bis 30 cm), Sichtweite der Stadt und des Meeres.
- Man kann ueber den Rand laufen, auch auf dem Wasser; es gibt keine Sperre nach aussen.
- Vorschau nutzt models/out vom 30.12. 00:23, also noch ohne neuen Parkplatz und rundere Modelle. Geprueft wurde gegen den ganzen Streifen x 2000 bis 10300 je Seite; ragt der neue Platz darueber hinaus, `frei()` in edge.py anpassen.

## Ideen fuer Bewegung (nicht gebaut)
Riesenrad und Windraeder drehen, Ballons langsam auf und ab, Laufkatze eines Krans, Leuchtturmlicht. Riesenrad und Windrad muessten dafuer in feste und drehende Teile getrennt werden.
