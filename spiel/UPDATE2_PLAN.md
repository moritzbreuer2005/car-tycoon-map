# Grosses Update 2 (Wunsch des Besitzers, 31.12.2026). Design laeuft seit 31.12.2026, im Projekt noch nichts gebaut
Prompt: C:/Users/mbreu/race-yard-update/Fable-Prompt.md. Design macht Fable 5.2 (Agent model "fable"), mehrere Agents erlaubt, Fable schaut danach auch ueber alles Vorhandene.
1. Auftraege: immer 3, Trophaeen bei 10/25/50/100/250/500 (500 = Ende vorerst), ausstellbar, letzte mit Effekten. Viel Feier-Feedback.
2. Wochenauto: wirklich neues Auto je Woche, selten aber nicht zu selten, Container wird schwarz-gold (Farbvorlage im Ordner race-yard-update), wenn das Wochenauto drin ist. Auto des Tages. Automatisch nach Datum (GetSecondsSinceEpoch), Autos vorab eingebaut.
3. Power Hour: samstags 19 Uhr, 2x Geld oder 2x Glueck.
4. Saisons mit Deko und limitierten Autos: (Mondneujahr vorerst NICHT), Spring Break, Ostern 28.3.2027, Sommer, Halloween, Weihnachten, Neujahr.
5. Sterne nach Rebirth 5, sichtbar zum Angeben. Merge-Stufen Void (3), Celestial (4) = letzte Ziffer des Auto-Schluessels. Sammelbuch: Bonus und vor allem Trophaeen.
6. Museum: weisser Quarztempel, eigener Ort, Teleport von jedem Platz, 6 Saele, man sieht die der anderen. Bestes Auto (Finale), Saisonautos, Trophaeen, Infokarte beim Naeherkommen, eigene Musik.
7. Stuendliches Schatzauto durch die Mitte, der Schnellste sammelt es ein.
8. Zuschauer am Rand weg: person() in models/world.py strip() Zeile 602 und models/fill.py rim() Zeile 59.
9. 20 Titel vor dem Namen. Krone fuer den mit dem meisten Geld pro Sekunde, NUR auf der grossen Figur am Platz, nicht am Spieler.
10. Letzter Wagen: frueh. nach 500 Containern auf Rebirth 5, dann zufaellig bis 900 (jetzt 0,2 % je Container ab dem ersten, sicher bei 900). SinceFinal ist schon gespeichert.
11. Rennkamera dicht hinter dem eigenen Auto bis durchs Ziel (jetzt RaceStartCamera/RaceEndCamera fest). Wege: Szenengraph-Kamera fort_attach_to_entity_camera_modifier (seit 43.00) oder Kamerageraet mitbewegen.
12. Mehr Toene (eigene Strecke usw.). 13. Blaue Telefonzelle (changing_booth_device) neben dem Konvoi, nicht wie die von Doctor Who.
14. Preise: Seats 8 = 80 Mio, Rebirth 5 = 600 Mio (Simulation Stufe 4: 54 -> 37 min).
Speicher laut Messung 30.12.: 66 MB von 314 MB.
