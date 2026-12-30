# Stand Anzeige und Rennanzeige (30.12.2026)
Pruefung `python check.py chk_b`: 0 echte Fehler. Nie im Spiel gesehen; Textbreiten sind geschaetzt.

## Fertig
- `verse/car_hud.verse`, `verse/car_race.verse` mit den Bildern aus design_repo. Importliste: `ui_preview/textures.json` (60 Bilder).
- Meldungen liegen auf eigener Ebene (ZOrder 30, InputMode None) und stehen auch raeumlich ueber dem Album.
- Album: beim Zusammenlegen/Verkaufen aendern sich nur betroffene Felder, der gewaehlte Knopf bleibt gewaehlt. Musikknopf mit `MusicPressed` und `ShowMusic`.
- Knoepfe: Epics `button` (nicht experimentell) mit dem Bild als Inhalt, `OnClick` kommt vom Knopf selbst.
- Rennregel berichtigt: wer SHIFT sofort viermal drueckte, gewann (12,5 s gegen 15,1 s bei viermal PERFECT). Jetzt 15,2 s PERFECT, 15,3 s GOOD, Dauerdruecken verliert. Nachrechnen: `ui_preview/race_sim.py`.
- Vorschau: `py -3.12 ui_preview/preview.py` liest die Masse aus dem Code.

## Offen: Aufrufe in car_manager.verse (ohne sie laeuft alles, aber die Karten rechts erscheinen nie)
1. `Reveal`, statt der Zeilen Title/Toast: `Me.Hud.ShowCar(Car, Rarity, IsNew, "{ValueText}/s")`
2. Tagesbelohnung: `Me.Hud.ShowReward("+{RewardText}", "DAY {Me.DailyStreak}")`
3. Geschenk erhalten: `Me.Hud.ShowReward("+{RewardText}", "")`
4. `RewardRace`: `Me.Hud.ShowReward("+{RewardText}", if (Won?) then "WON" else "")`
5. `SetRaceCamera`, erste Zeile in der for-Schleife: `Racer.Hud.RaceMode(On)`. Blendet Geld, Hinweis und Meldungen im Rennen aus. Ohne das liegt eine Meldung im Rennen auf dem Fortschritt und in 4:3 beruehrt das Geld ihn.

## Nur im Spiel zu klaeren
- Schriftgroesse und Breite, Lesbarkeit auf dem Handy, Ueberdeckung mit Touch-Knoepfen und Aussparung.
- Klick, Controller-Auswahl und Leertaste/Enter auf den Bildknoepfen; ob SHIFT nach einem Mausklick daneben ausgewaehlt bleibt.
- Steuerung wieder frei nach Album und Rennen.
- Nadel und Autos gleiten ueber unsichtbare Abstandhalter (SetDesiredSize): fluessig genug?
- Verdeckt die Anzeige das Auto je nach Kamera?
- In 4:3 liegen Hinweis und Gang auf dem Platz der Eliminierungsmeldungen; in dieser Map gibt es keine Kaempfe.
