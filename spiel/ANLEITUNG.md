# Uncle Gus's Race Yard Tycoon: Anleitung für alle, die mitarbeiten

Fortnite-Map (UEFN) für 1 bis 6 Spieler. Hebel ziehen, Container kaufen, in der Garage öffnen, das Auto auf die eigene Strecke bringen, Geld verdienen.

## Zuerst lesen
1. `STAND.md`: was fertig ist und was fehlt
2. `TESTLISTE.md`: was im Spiel geprüft werden soll
3. `SPEC.md`: Regeln und Zahlen des Spiels

## Ordner
| Ordner | Inhalt |
|---|---|
| `verse/` | der ganze Spielcode, gleich wie im UEFN-Projekt |
| `car_data.json`, `gen_tables.py` | Namen, Preise, Zahlen. `car_tables.verse` wird daraus erzeugt, nie von Hand ändern |
| `economy.py` | rechnet durch, wie lange ein Spieler bis zu jedem Rebirth braucht |
| `models/`, `phone_out/`, `signs_out/`, `sounds/` | Modelle, Handybilder, Schilder, Klänge |
| `scripts/` | baut die Map im offenen UEFN auf, läuft nur auf Moritz' PC |
| `antigravity/` | Name, Texte und Bilder für die Veröffentlichung |
| `../car-map-design/` | Vorlagen für das Design |

Das UEFN-Projekt selbst liegt nicht hier. Eingebaut wird nur auf Moritz' PC, von einer Person zur Zeit.

## Branches
- `main`: der gemeinsame Stand. Nie direkt hineinschreiben.
- `claude/spiel`: Code, Einbau in UEFN, Modelle.
- `freund/<thema>`: eigene Arbeit, zum Beispiel `freund/balance` oder `freund/thumbnail`.

```
git clone -b main https://github.com/moritzbreuer2005/car-tycoon-map.git   # nur beim ersten Mal
cd car-tycoon-map
git switch main
git pull
git switch -c freund/thema
git add .
git commit -m "kurz, was geändert wurde"
git push -u origin freund/thema
```
Danach auf GitHub einen Pull Request nach `main` öffnen.

## Damit sich nichts in die Quere kommt
| Wer | Dateien |
|---|---|
| Claude | `verse/`, `scripts/`, `models/`, `phone_out/`, `STAND.md` |
| Freund | `car_data.json` (Balance), `antigravity/`, `TESTLISTE.md` (Ergebnisse), neue Ideen in `IDEEN.md` |

Soll etwas am Code geändert werden: vorher absprechen, welche Datei. Zwei Leute nie gleichzeitig an `car_manager.verse`.

## Regeln
- Keine echten Automarken in Titel, Bildern oder Tags. Keine V-Bucks, kein Glücksspiel, niemand verliert Autos.
- Gespeicherte Felder in `car_save.verse` nie umbenennen oder löschen, sonst ist der Fortschritt aller Spieler weg.
