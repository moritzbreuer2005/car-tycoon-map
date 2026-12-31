# Regeln fuer alle Code-Pakete des grossen Updates (31.12.2026)
Zuerst lesen: UPDATE2_PLAN.md, dann car_progress.verse, car_events.verse, car_museum.verse (Grundgeruest mit festen Namen), dann die Stellen in car_manager.verse, die du brauchst.

## Arbeitsweise
- Jedes Paket hat einen eigenen Ordner `code_<paket>/` als volle Kopie von verse/. NUR dort schreiben. verse/, das UEFN-Projekt und die Ordner der anderen sind tabu. Nichts in UEFN bauen oder importieren, nichts committen, keine weiteren Agents starten.
- Die Kopien werden per 3-Wege-Vergleich gegen `code_basis/` zusammengefuehrt. Deshalb: neue Sachen in EIGENE Dateien, in gemeinsamen Dateien nur kleine, gezielte Einfuegungen (nichts umsortieren oder umformatieren, Zeilenenden behalten).
- Namen und Typen aus dem Grundgeruest nicht aendern. Fehlt eine Schnittstelle, im Bericht nennen.
- Pruefen: `python check.py chk_<paket> code_<paket>` (etwa 15 s). "Echte Fehler/Warnungen: 433" sind nur fehlende Platzhalter (MI_look_, SM_Look, _asset). Jede andere Zeile ist deine. Neue Bilder als CarArt.Textures.T_... benutzen; neue Modelle und Materialien im Bericht auflisten und in einer Kopie von check.py im eigenen Ordner als Platzhalter ergaenzen.
- Jeden API-Namen in den Digests nachschlagen (%LOCALAPPDATA%/UnrealEditorFortnite/Saved/VerseProject/Car_Tycoon/Digests/BuiltIn). Nichts mit @experimental.
- Neue Geraete, Requisiten, Schilder als @editable mit Standardwert, im Bericht als Tabelle: Feld, Geraet, Lage, Einstellungen. Bestehende @editable nie umbenennen (verdrahtete Werte gehen verloren). Ist eine Liste leer oder ein Geraet nicht gesetzt, darf nichts kaputtgehen.
- car_tables.verse ist erzeugt: gen_tables.py und car_data.json in den eigenen Ordner kopieren und dort aendern, Aenderungen im Bericht nennen.

## Fehler, die es in diesem Projekt schon gab. Nicht wiederholen
1. Fehlgeschlagene Bedingungen nehmen Aenderungen zurueck: Zaehler nie in einer <decides>-Funktion erhoehen, die scheitern kann.
2. UI: Bilder auf derselben Ebene werden zusammengefasst und verdecken sich. Immer UiArea 0, UiTile 1, UiImage 2, UiBadge 3, UiFree 4, UiText 5, UiPress 6 benutzen; nie zwei Bilder uebereinander auf einer Ebene.
3. UI: Texte und Bilder nur schreiben, wenn sie sich geaendert haben. Text muss mit dem laengsten Wert passen (16 Zeichen Name, $999.9Qa) und auch bei 4:3.
4. Schilder: billboard nur mit .Write() und nur bei Aenderung.
5. Der Performance-Modus zeigt keine Verschiebung im Material (WPO), keine lokalen Lichter, kein Lumen. Bewegung nur mit MoveTo oder ueber die Farbe.
6. Spieler koennen nach jedem Sleep oder Await weg sein: Me.Active? pruefen, Kameras, UI und Requisiten beim Gehen aufraeumen. Dauerlaeufe eines Spielers haengen an PlayerWork, das beim Gehen abgebrochen wird. spawn nur fuer kurze Sachen.
7. Knoepfe des Handys feuerten doppelt oder hingen: Eingaben laufen ueber Pressed -> PhoneLoop, dazwischen Sleep(0.0). Nichts direkt im Klick-Ereignis bauen oder schliessen.
8. Zerstoerte Requisiten halten beim naechsten Zugriff alles an: Protect() rufen, IsValid pruefen, wo etwas verschwinden kann.
9. Schleifen nie ohne Sleep. Nicht je Takt ueber alle Autos aller Spieler rechnen, nur bei Aenderung. Beim Start hoechstens ein Platz je Takt.
10. Speicher: nur die Felder des Grundgeruests; nichts umbenennen, keine Schluessel umnummerieren. Bezahltes sofort sichern (Save), damit nichts verloren geht oder doppelt kommt.
11. Automatik greift dem Spieler nie in die Hand; keine besten Autos von selbst auf die Strecke stellen.
12. Zwei Meldungen gleichzeitig verdeckten sich: grosse Feiern nacheinander, nie im Rennen oder ueber dem offenen Handy.
13. Teleport und Kamera erst, wenn die Figur da ist; danach kurz warten, bevor man Positionen prueft. Getragenes Auto beim Teleport beachten.
14. MoveTo-Schleifen: ein neues Ziel loest das alte ab, nicht darauf warten.
15. Eine freie Erweiterungsfunktion darf nicht so heissen wie eine lokale Variable (Count war mehrdeutig, daher AddStat).

## Bedienung: Tastatur, Maus UND Controller gleichwertig
- Alles geht ohne Maus: jeder Knopf mit Steuerkreuz oder Stick erreichbar, sinnvolle Reihenfolge, beim Oeffnen ist ein Knopf ausgewaehlt und deutlich umrandet, B oder Esc schliesst, danach laeuft die Figur normal weiter.
- Nichts nur ueber Ziehen, Schweben oder Scrollen; Blaettern ueber Knoepfe.
- Texte nennen keine feste Taste; car_input.verse zeigt, wie das Projekt das Geraet erkennt.
- In der Welt nur button_device (Fortnite zeigt selbst die richtige Taste) oder Hineinlaufen.

## Uebersicht fuer neue Spieler
- Jede neue Sache hat ein passendes Symbol (models/ui2/out, boost_out, phone_out, design_repo/car-map-design/png/icons). Nie nur Text.
- Englische, kurze, einfache Texte. Hoechstens eine Sache auf einmal erklaeren.
- Neue Knoepfe und Schilder erst zeigen, wenn man sie braucht.

## Bericht am Ende
BERICHT.md im eigenen Ordner: geaenderte Dateien, neue Geraete und Modelle als Tabelle, was nicht geht oder ungetestet ist, 5 bis 10 Punkte zum Testen im Spiel.
