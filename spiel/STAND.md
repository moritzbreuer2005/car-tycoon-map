# AKTUELL 30.12.2026, 19:11: Stand aus dem Projekt uebernommen (nach Sync des Besitzers), im Projekt gebaut (SUCCESS)
- Neu aus dem Projekt: car_boards.verse (Bildtafeln als eigene Modelle SM_Look_*, statt SetMaterial), Boost-Zeilen, neue Autokarten, Parkhuellen (ParkHulls), Zurueck-Taste im Handy, Blatt fuer den letzten Wagen. Vorheriger Stand: sicherung_verse/vor_sync_1911.
- gen_tables.py/car_data.json: OfflineMinutes = 10.0 statt OfflineHours, GarageRebirths {0,0,0,0,3,4} (Ansage des Besitzers). OFFEN: im Projekt steht {0,0,0,3,4,5}. verse/car_tables.verse erst nach Content kopieren, wenn geklaert ist, welche Zahlen gelten. Sonst ist die erzeugte Datei gleich der im Projekt.
- check.py meldet jetzt 433 (213 MI_look, 220 aus car_boards), alles nur fehlende Platzhalter.

# Vorher 30.12.2026, abends: neue Designs und drehende Reifen in UEFN gebaut (SUCCESS) und gespeichert, IM SPIEL NICHT GETESTET
- Alle Autos, Sonderautos, Mini-Autos, Container, Laeden, PlotDetail_1-6, Lobby, Stadt, Schiff, Tafeln und runde Baeume (EdgeGrove) sind eingelesen, Stufen "offen: 0". SM_PlotBuild und SM_Plaza unberuehrt. SM_Plaza aus out_fx NICHT einlesen.
- Reifen: eigener Platz "Wheel" (CarMeshes 2, FxMeshes 4; immer der letzte). Lage jeder Ecke zur Radmitte steckt in den UV. Material M_Wheel (68_wheel_mat.py, Wert Turns): M_Pal = steht, MI_WheelRoll = Strecke, MI_WheelRace = Rennen und letzter Wagen. Verse: wheel_kind, DressCar(..., Wheels), SpinWheels. T_Palette hat seitdem keine Mip-Stufen.
- NACHTRAG nach Test des Besitzers (30.12., 18:45): fluessig im Performance-Modus, aber die Reifen drehten dort nicht (WPO wird nicht gezeigt) und der Leuchtring schwebte neben dem Reifen. Jetzt: M_Wheel malt die drehenden Speichen auf eine Scheibe vor der Felge (nur Farbe, keine verschobenen Punkte; UV um 1-3 versetzt = Speichenzahl), MI_WheelStill blendet sie bei stehenden Autos aus. Ring und Leuchtstreifen liegen am Reifen bzw. auf der Karosserie (fx.py: wy, reach, side). Gebaut und gespeichert, im Performance-Modus noch nicht getestet. Zurueck: sicherung_modelle/vor_ring.
- Bekannt, Besitzer will es NICHT behoben: Schild am Ausstellauto zeigte auf einem Screenshot ein anderes Auto als der Name.
- Pruefung auf Verdecken, Flackern und Durchdringen: 85_export.py (in UEFN), 85_prep.py, 85_runde.py (Autos fahren rechnerisch die Runde), 85_pruefen.ps1 paare|schilder. Ergebnis in pruef/. Auf der Runde beruehren auch die breitesten Autos nichts. Uebrig sind nur unsichtbare Unterseiten, gleichfarbige Deck-Saeulen und Platzhalter, die im Spiel ausgeblendet sind.
- Dabei behoben: Tafeln hinter VS PLAYER und VS BOT, RACE CONTROL (Buchstabenabstand), Parkschild mit grosser zweiter Zeile, Lampen ueber den Garagen hoeher, Laster ohne Schrift (wurde von Schildern zerschnitten), Werbetafeln 2,5 m hoeher.
- Dreiecke: Autos 3900-4600, letzter Wagen 4930, Laeden 3100-6000, Container 1876, PlotDetail 18732 je Platz (ab 160 m ausgeblendet). Bildrate im Performance-Modus mit vollem Server ist nicht gemessen.
- Zurueck: sicherung_modelle/vor_design_v4 (uasset), sicherung_verse/vor_reifen, models/out_v4, out_edge_v3, out_fx_v3, out_mini_v3, src_v3, src_v4.
- Spielstand: car_save.verse seit 06:27 unveraendert, Auto-Schluessel gleich. Update als neue Version derselben Insel, nie zurueckrollen.

# Vorher 30.12.2026, 06:35: sechster Stand in UEFN, gebaut (SUCCESS), gespeichert, 392 Teile gueltig, IM SPIEL NICHT GETESTET
- Testcodes sind seit 06:55 AUS (CheatsOn false in gen_tables.py). Zum Testen von Schluss und Rebirth voruebergehend auf true: 1234 = 1T Geld, 12345 = letzter Wagen.
- Nach 28_fill.py, 26_ads.py, 26b_adinfo.py, 47b_end_cams.py, 57b_party.py oder 40b_convoy2.py muss neu verbunden werden: 51_wire_hulls.py, 51b_wire_end.py, 51c_wire_party.py. Diese Felder fehlen noch in 50_wire_map.py.
- Neue Materialien/Texturen: erst nach Speichern und Kopieren des Codes kommen sie beim Bauen in die Liste fuer Verse.
- Nach JEDEM Modellimport 18_lods.py, bis "offen: 0". Das fehlte beim Platz (graue Bloecke, kaputte Palmen).
- Infoschild je Ausstellauto: Modell CarSign, P#_AdFace_i (MI_look_nnn ueber LookPaint), P#_AdInfo_i (ShowAdInfo). Im Editor steht dort ein Platzhalterbild.
- Party: Snd_Party (sounds/make_party.py, Lautstaerke 1.7), 4 Discokugeln, 8 Konfettigeraete. Cash Bomb (car_boost.Bomb, BombUntil): Geld x2 fuer alle, 3 min, multipliziert mit Cash Rush.
- Konvoi: Convoy_Btn2 gegenueber. Ziel ab Rebirth 5: GoalLine/GoalShare, HUD ShowGoal, Rebirth-Seite im Handy.
- Schlusstrailer: PlayEnding, Abspann mit KEEP PLAYING (30 s, dann von selbst). X-Logo ist raus, nur die Namen mit @.
- Slots (07:10, Wunsch des Besitzers): Fortnites normale Leiste, nur Faeuste und Handy, Reihenfolge egal, keine eigene Anzeige, keine Spitzhacke (bDisableHarvestSlot True). HoldPhone ergaenzt nur Fehlendes und leert die Leiste NIE: beide Fassungen mit unsichtbarem Handy hatten sie geleert UND das Feld abgeschaltet, welches von beiden schuld ist, ist offen. Fehlt es wieder: bDisableHarvestSlot False (dann ein leeres Feld mehr). Protokoll: 'Leiste ergaenzt: ...'. Test 07:09: Handy in der Hand zu sehen, aber Fortnites Leiste fehlte ganz (Protokoll: 2 Plaetze, 2 Teile). Seit 07:11 blendet ShowBar sie ausdruecklich ein, weil die Fassung davor sie ausgeblendet hatte; vom Besitzer im Spiel bestaetigt (30.12.2026). So lassen.
- Server-Perks: CallOut zeigt allen gross den Namen des Spielers (Party, Cash Bomb, letzter Wagen).
- Bilder der echten Autos: look_build.py, scripts/90_look.py, 19b_look_tex.py, 11b_look_mat.py.

# Vorher 30.12.2026, 06:00: fuenfter Stand in UEFN, gebaut (SUCCESS), gespeichert, 341 Teile gueltig, IM SPIEL NICHT GETESTET
Grundlage: Fassung von vex 05:40 (sicherung_verse/uebernommen_0540), per git merge-file mit den Sonderautos zusammengefuehrt. Vor dem Kopieren nach Content IMMER mit der letzten uebernommenen Fassung vergleichen.
- Testcodes sind seit 06:55 AUS (CheatsOn false in gen_tables.py). Zum Testen von Schluss und Rebirth voruebergehend auf true: 1234 = 1T Geld, 12345 = letzter Wagen.
- SM_PlotBuild lebt nur in UEFN (vex und 63_schild_drehen.py haben es dort geaendert). NIE aus models/out neu importieren. Sicherung vor dem Drehen: sicherung_modelle/SM_PlotBuild_vex_0540.uasset.
- 50_wire_map.py kennt die 8 Felder von vex nicht (ParkBuyButton ...) und will ParkedCars auf 12 setzen: nur mit --dry laufen lassen, bis die Tabelle ergaenzt ist.
- Better Seats steht 45 Grad zu Rebirth (alle sechs Plaetze), um den Knopf gedreht.
- Vorne ausstellen: nur noch selbst gewaehlt (MY CARS, Auto anklicken, FRONT 1/2) und nur Autos, die gerade fahren. Sonst leer, NextHint erinnert alle 45 s fuer 8 s. Schild heisst YOUR SHOW CAR.
- Strecke: freie Plaetze fuellt das beste geparkte Auto; schlechtere Autos tauscht nur BEST CARS. Ausnahme: Auto Pull ab Rebirth 1 nimmt nach jeder Garage die besten.
- Zwei Slots: 1 leere Haende = Epics Gegenstand Unarmed_Creative_V1_Common (GiveHands), 2 Handy. Spitzhacke wird entfernt. Offen: ob Unarmed locker dasteht oder die Faeuste hebt, und ob man damit andere schubsen kann.
- Rennen: car_input.verse liest PreferredInputMethod. PC "PRESS SPACE OR CLICK", Controller "A (XBOX) / X (PS)", Touch "TAP HERE", wechselt mitten im Rennen. E, RB und R1 schalten auch. Xbox und PlayStation kann Verse nicht unterscheiden.
- Handy reagiert manchmal nicht: nicht nachgestellt. Vermutung: wieder eingeblendete Seiten reichen Klicks auf freie Stellen ans Spiel weiter. Seiten entstehen jetzt bei jedem Wechsel neu, die Auswahl wird 0,25 s nach dem Oeffnen und mit Maus alle 3 s zurueckgeholt (LateFocus, Wake), Odds hat einen eigenen Knopf.
- Ferraris Final_1 bis 4 stehen, Helm, Kiosk, Reifen an den Strassenenden, Bilder angesehen.

## Sonderautos, End-Ferrari, Kalender (seit 06:00 in UEFN)
Grundlage ist die Fassung im Projekt von 04:55 (jemand anderes: Haende, Tempo, Ausstell-Auswahl, Parkhaus, Boosts). Nie mehr alte Dateien aus verse/ darueberkopieren, vorher vergleichen. Sicherung: sicherung_verse/uebernommen_0455.
- Modelle: models/fx.py -> out_fx (50 SM_Fx<Auto>_<3,5,6,7,8>, SM_Fx10_8 letzter Wagen, SM_Mini10). 3 = leichte Fassung fuer Strecke und Parkplatz. Import 10g_fx.py, alles zusammen fx_all.sh.
- Bewegung steckt in den Materialien M_Fx, M_Aura, M_CarFx (55_fx.py), kein Niagara. Im Performance-Modus nicht getestet.
- Seltenheit 5 Neon ab R2, 6 Chrome ab R3, 7 Lava ab R4, 8 Galaxy ab R5. Letzter Wagen "Ferrooni Finale" Schluessel 1080, 100K/s, ab R5, 0,2 % je gekauftem Container, spaetestens nach 900, einmal je Spieler, unverkaeuflich, danach Schlussmeldung.
- Tabellen von Hand gibt es nicht mehr, alles steht in car_data.json (gen_tables.py).
- Handy: Collection mit zweitem Blatt SPECIAL, Odds mit 13 Zeilen, Rewards = Kalender 5 x 2 Tage (abholen statt automatisch; Tag 5 Epic-Auto, Tag 10 Mythic-Auto, danach von vorn).
- Platz: world.py plaza() hat vier Sockel (+-1500, +-3250); Helm und Kiosk stehen jetzt bei y -8950, Reifen bei (-1420, 9000). Ferraris: 56_ferrari.py.

# Vorher 30.12.2026, vierter Stand in UEFN, gespeichert, IM SPIEL NICHT GETESTET
- Handy in der Hand = Epics Signalfernsteuerung legendaer (52_remote.py: PhoneRemote, PhoneGranter; Code HoldPhone, Klick -> OnPhoneKey). Kein held_item_template noetig. Taste (Harvesting Tool) schaltet jetzt Handy / blosse Haende um (OnHandKey), das Menue geht per Klick auf; nur ohne Handy im Slot oeffnet die Taste das Menue.
- Lebens- und Schildanzeige aus, Waffenleiste hat 2 Slots, Handy und leer = blosse Haende (CleanHud, TwoSlots in car_manager.verse). Nicht im Spiel getestet.
- Tragen schneller: Geraet CarryBoost x1.25 (47_phone_boost.py "CARRY=..."). Wunsch = Mitte zwischen Tragetempo und normal; die Bremse ist nicht auslesbar, 1.25 ist geschaetzt.
- Auto Pull: Hebel und Kaufen von Hand haben 8 s Vorrang (TakeOver, AutoHold). Vorher sperrte die Automatik den Hebel und die Toene waren stumm.
- Musik 1.15 statt 0.87 (53_music.py).
- Skin ohne Plattform und ohne Rahmen, Fuesse auf 20 m, Name darueber (SkySigns), Verdienst darunter (SkyCash). Den grauen Sockel zeigt nur der Editor (hidden_in_game).
- Konvoi-Kegel (models/extra.py cone, 26_ads.py) ueber der Mitte, 6 Schilder zweizeilig, zeigt auch die Zeit bis zum naechsten Konvoi. Turm und Bildschilder weg.
- Zeilenabstand der Billboards = 1.71 x Buchstabenhoehe (vorher 1.25 angenommen), in common.py board/settle. Nur Textschilder neu: 40_devices.py "ONLYBOARDS=True".
- Werbeschild 2048 x 1024, wie die anderen ohne Nachladen.
- Trailer bei JEDEM Beitritt (IntroAlways bleibt True, Wunsch des Besitzers). Beitritt in laufendes Spiel: wartet, bis die Figur 1 s bleibt, HoldShot setzt die Kamera bei neuer Figur neu. Ursache nur vermutet, nicht nachgestellt.

# Vorher 30.12.2026, 03:20: dritter Stand in UEFN, gespeichert, IM SPIEL NICHT GETESTET
Eingebaut, gebaut (SUCCESS), verbunden (all fine), 338 Teile gueltig, 6 Plaetze gleich:
- Tragen mit den Armen: 48_carry.py (carryable_spawner je Platz, Werfen/Fallenlassen aus), kleine Autos 10e_mini.py, Code CarryLoop/DressMini. Klappt ForcePlayerToCarry 4-mal nicht, schwebt das Auto ueber dem Kopf (FloatCar).
- Container ohne Huelle (15_props), Garagenziffer/Preis mittig, 8 graue Verse-Geraete versteckt (72), Handy schliesst auch per Klick daneben.
- Werbeplaetze: 26_ads.py, 2 je Eingang, ZUSAETZLICH zur Strecke, immer die besten Autos (hoechstens die Haelfte aller), AdBonus 0.05. Bild 12c_werbung.py.
- Konvoi-Turm mit 4 Schildern (ConvoySigns), Riesenfigur + Name + Umsatz ueber jedem Plot (27_skin.py, player_reference_device, 12-fach; SkySigns).
- Klettern + Wandsprung aus (IslandSettings bAllowMantling, bAllowWallKick). Enge unsichtbare Waende (25_walls.py, 14 Stueck).
- Letzte Trailer-Kamera zeigt jetzt die Riesenfigur.
Modelle dazu: models/extra.py -> out_extra, Import 10f_extra.py (ONLYNEW=...).
LEHRE: Nach Verse-Aenderungen im laufenden Testspiel sind alle Live-Texte leer, bis in UEFN "Push Changes" gemacht wird (Log: letzter Push 02:56, Umbau 03:01).
ERLEDIGT (siehe oben): Handy in der Hand (Custom Inventory ist seit 02:56 an, bIsCustomInventoryAllowed true; braucht held_item_template, evtl. Inventar-Stil BR).

# Vorher 30.12.2026, 02:10: bereit fuer den zweiten Test
IN UEFN fertig, verbunden (50_wire "all fine", zweimal), gebaut (SUCCESS), gespeichert: runde Modelle, neue Zonen, begehbarer Parkplatz (12 Buchten), BEST CARS, NEXT CARS, oranges Handy, Trailer (6 Kameras je Platz angesehen), Kartenrand, unsichtbare Waende (25_walls.py), Speedboost, Namen, Sprint.
IM SPIEL NOCH NICHTS DAVON GETESTET. Pruefen: TESTLISTE.md.
IntroAlways=True nur zum Testen (VALUES in 50_wire_map.py), VOR DEM VEROEFFENTLICHEN AUF False.
Reihenfolge nach neuen Modellen: 10a, 10b, 10c, 10d, 15, 18 (bis "offen: 0"), 20, 16, 24, 30, 40 (PS=[0]..[5], ["M"]), 50, speichern.
GitHub: main = gemeinsamer Stand, claude/spiel = Claude, freund/<thema> = Freund. push_stand.sh kopiert den Arbeitsordner nach design_repo/spiel, danach committen und pushen.
Name: UNCLE GUS'S RACE YARD TYCOON (vom Besitzer am 30.12.2026 festgelegt, loest GARAGE TO GLORY ab). Logo: look_out/logo_original.png, im Spiel T_logo_yard (erste Trailerszene und Abspann). Alles Folgende gilt dem alten Namen: Logo: design_repo/car-map-design/png/logo/. Hinweis: PC-Spiel "Hot Rod: Garage to Glory" (2004, ValuSoft) heisst aehnlich; keine Marke gefunden, amtliche Register (USPTO, EUIPO) nicht durchsucht.
Antigravity-Bilder: Idee 1 und 2 zeigen Autos, die echten Vorbildern sehr aehneln; Idee 3 am neutralsten.

# Aeltere Eintraege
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
