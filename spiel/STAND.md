## Fortschritt 30.12., 01:46
IN UEFN: Verse mit Handy/Trailer/Parkplatz/Tempo gebaut (SUCCESS), 65 Handybilder, 36 Vorspann-Kameras, PhoneKey (Harvesting Tool, "{input} PHONE"), Boost (x1.5, unbegrenzt), Namen immer, Sprint kostet 0 (LocomotionPreset Custom), alle alten Modelle mit 3 vollen Stufen ohne Nanite (18_lods.py, NACH JEDEM Import!).
Testvideo-Befund: Performance-Modus zeigte Stufe 2 mit 25 % der Punkte -> Schilder von Balken verdeckt, Sockel Pyramiden, Zonen Zacken. Getragenes Auto verdeckte den Bildschirm -> 0.5 gross, 175 hoch.
OFFEN: Modelle v2 + Parkplatz (Agent), Kartenrand (Agent), danach 10a/b/c, 17, 18, 20, 16, 24, 30, 40 (PS=[0..5]), 50 wire, IntroAlways=true, save, validate, Bilder.

# AKTUELL 30.12.2026: erster Test war da, zweite Runde in Arbeit
Rueckmeldung: Handy-Menue, Parkplatz + BEST CARS, bessere Zonen, runder, Zaehler, Rennen, Namen, Speedboost, unendlich Sprint, Trailer, Konvoi-Meldung groesser.
Code fertig (check.py 0 Fehler), NICHT im Projekt: Me.Driving (wer faehrt; EquipBest), ParkedCars/BestButton am Platz, PhoneKey/Boost am Manager, Banner in car_hud, Zaehler setzt nur noch nach der Garantie zurueck, Rennautos mit ueberlappenden Zielen + Ausrollen, Vorspann erneut ansehbar.
Vorher-Fassungen: car_manager_vor_feedback.txt, car_hud_vor_feedback.txt.
Dazu: Parkplatz blaettern (ParkButton/ParkSign, NEXT CARS), Kartenrand beleben (Agent: models/edge.py, 17_edge_import.py, 24_edge.py, STATUS_edge.md).
Agenten: Handy (verse/car_phone.verse, phone_out/, STATUS_phone.md), Modelle + Parkplatz (models/, STATUS_models.md, layout.json Stalls/BestButton/BestSign).
Einbau, wenn Fortnite zu ist: Modelle + Handybilder importieren, Verse kopieren und bauen, 20_world, 16_parking, 30_moving (P{n}_Park_i), 40_devices (Best-Knopf/Schild), 46_intro_cams, 47_phone_boost (erst SHOW=True), 50_wire_map, IntroAlways=true zum Testen, speichern, validieren, Bilder.

# Stand 30.12.2026: Map steht in UEFN, wartet auf den ersten Test
Projekt Car_Tycoon: alles gebaut, verbunden (296 Felder, uefn.py wire "all fine"), kompiliert, gespeichert, Epics Pruefung 209 Geraete ohne Fehler. NOCH NIE GESPIELT.
Naechster Schritt: Rueckmeldung zu TESTLISTE.md (ein Freund des Besitzers testet mit), Fehler beheben, dann Name/Logo waehlen und publishing_kit.
Unbewiesen bis zum Test: Runden der Autos, Rennkamera, Knopf-Oberflaeche, Klang, zweizeilige Texte (Banner, Containertafel), Lesbarkeit im Performance-Modus, Bildrate, Speichern.
Neu bauen: scripts/run.sh SKRIPT.py ["PS=[0];PROBE=True"] (nur EIN Zusatz). Schilder: 40_devices.py (PROBE=True zeigt Beispieltexte), danach immer 50_wire_map.py verbinden und speichern. 12b_lesbar.py = Schilder leuchten selbst, volle Schaerfe. 23_sky.py = Himmel.
Editor-Eigenheiten: Schildtexte erscheinen in Bildern nur manchmal (Flaeche wird im Hintergrund nicht gezeichnet); bewegliche Bildschilder springen beim Speichern auf GARAGE EMPTY, der Code setzt sie beim Start richtig.
Regeln: Ordner CarArt, nie Car. Kleine Schritte, oft speichern.

## Vorspann (Wunsch 30.12.: Trailer am Anfang mit etwas Story, damit man weiss, was man machen muss)
Code fertig, check.py 0 Fehler: `verse/car_intro.verse` + PlayIntro/RunIntro in car_manager (IntroCams je Platz, IntroAlways am Manager). NOCH NICHT im Projekt: lief gerade eine Test-Session, Speicher 99 %.
Wenn Session zu und Fortnite geschlossen: 1. car_intro.verse + car_manager.verse nach Content kopieren, bauen. 2. run.sh 46_intro_cams.py, Bilder der 6 Kameras von Platz 1 ansehen. 3. uefn.py wire 50_wire_map.py, zum Testen IntroAlways = true (vor Veroeffentlichung wieder false). 4. speichern, validieren. Alter Manager: car_manager_vor_trailer.txt
Pruefung 30.12.: alle 6 Plaetze haben dieselben 101 Teile an denselben Stellen (scripts/80_check.py). Bilder von Platz 2-6, Mitte und Rennstrecke stehen noch aus.
