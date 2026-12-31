# Grosses Update 2 (Wunsch des Besitzers, 31.12.2026). Design laeuft seit 31.12.2026, im Projekt noch nichts gebaut
Prompt: C:/Users/mbreu/race-yard-update/Fable-Prompt.md. Design macht Fable 5.2 (Agent model "fable"), mehrere Agents erlaubt, Fable schaut danach auch ueber alles Vorhandene.
1. Auftraege: immer 3, Trophaeen bei 10/25/50/100/250/500 (500 = Ende vorerst), ausstellbar, letzte mit Effekten. Viel Feier-Feedback.
2. Wochenauto: wirklich neues Auto je Woche, selten aber nicht zu selten, Container wird schwarz-gold (Farbvorlage im Ordner race-yard-update), wenn das Wochenauto drin ist. Auto des Tages. Automatisch nach Datum (GetSecondsSinceEpoch), Autos vorab eingebaut.
3. Power Hour: samstags 19 Uhr, 2x Geld oder 2x Glueck.
4. GESTRICHEN am 31.12.2026 vom Besitzer (Entwuerfe liegen in models/deco und Season-Autos in models/season, nicht einbauen): Saisons mit Deko und limitierten Autos: (Mondneujahr vorerst NICHT), Spring Break, Ostern 28.3.2027, Sommer, Halloween, Weihnachten, Neujahr.
5. Sterne nach Rebirth 5, sichtbar zum Angeben. Merge-Stufen Void (3), Celestial (4) = letzte Ziffer des Auto-Schluessels. Sammelbuch: Bonus und vor allem Trophaeen.
6. Museum: weisser Quarztempel, eigener Ort, Teleport von jedem Platz, 6 Saele, man sieht die der anderen. Bestes Auto (Finale), Wochenautos, Trophaeen, Infokarte beim Naeherkommen, eigene Musik.
7. Stuendliches Schatzauto durch die Mitte, der Schnellste sammelt es ein.
8. Zuschauer am Rand weg: person() in models/world.py strip() Zeile 602 und models/fill.py rim() Zeile 59.
9. 20 Titel vor dem Namen. Krone fuer den mit dem meisten Geld pro Sekunde, NUR auf der grossen Figur am Platz, nicht am Spieler.
10. Letzter Wagen: frueh. nach 500 Containern auf Rebirth 5, dann zufaellig bis 900 (jetzt 0,2 % je Container ab dem ersten, sicher bei 900). SinceFinal ist schon gespeichert.
11. Rennkamera dicht hinter dem eigenen Auto bis durchs Ziel (jetzt RaceStartCamera/RaceEndCamera fest). Wege: Szenengraph-Kamera fort_attach_to_entity_camera_modifier (seit 43.00) oder Kamerageraet mitbewegen.
12. Mehr Toene (eigene Strecke usw.). 13. Blaue Telefonzelle neben dem Konvoi: das fertige Geraet Changing Booth (/CRD_PhoneBooth/BP_Creative_PhoneBooth), nichts Eigenes.
14. Preise: Seats 8 = 80 Mio, Rebirth 5 = 600 Mio (Simulation Stufe 4: 54 -> 37 min).
Speicher laut Messung 30.12.: 66 MB von 314 MB.

## Stand und neue Wuensche vom 31.12.2026 (gilt vor dem Text oben)
- Saisons GESTRICHEN. Stattdessen grosse Werbetafeln in der Kartenmitte (COMING NEXT, Countdown): Wochenauto, Tagesauto, Power Hour, Schatzauto.
- Telefonzelle: fertiges Geraet Changing Booth (/CRD_PhoneBooth/BP_Creative_PhoneBooth), nichts Eigenes.
- Anzeige: Boost-Karten rund mit neuen Symbolen, alle UNTEREINANDER; ab Rebirth 5 darueber das alte Schild FINAL GOAL: LAST CAR; Handy-Symbol am Rand entfernt (alles im Projekt, gebaut).
- Rechts oben ab Rebirth 5 das Feld MISSING CARS, die Karte fuer vorhandene Autos nur dann darunter (Code in verse/, noch NICHT im Projekt).
- Alle Autos bekommen richtige, verschiedene Felgen; die zehn alten Autos werden an den Stil der neuen angepasst.
- Bedienung ueberall gleichwertig mit Controller und Tastatur; ueberall Symbole; bekannte Fehler nicht wiederholen (CODE_REGELN.md); die Karte ist noch zu unuebersichtlich, Verbesserung ist Pflicht.
- Code: Grundgeruest car_progress/car_events/car_museum in verse/, Pakete in code_fortschritt, code_ereignisse, code_handy, code_museum, zusammenfuehren gegen code_basis (git merge-file).
