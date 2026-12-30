# Eigene Datei, weil das Modul Input selbst einen Namen UI mitbringt.
using { /Verse.org/Input }
using { /Verse.org/Simulation }

# Womit der Spieler gerade steuert. Aendert sich mitten im Spiel, wenn er wechselt.
UsesPad(Player:player)<transacts>:logic =
    if (Input := GetPlayerInput[Player], Input.PreferredInputMethod = input_method.Gamepad) then true else false
UsesTouch(Player:player)<transacts>:logic =
    if (Input := GetPlayerInput[Player], Input.PreferredInputMethod = input_method.Touch) then true else false
