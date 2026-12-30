# Eigene Datei, weil das Modul Input selbst einen Namen UI mitbringt.
using { /Verse.org/Input }
using { /Verse.org/Simulation }

# Womit der Spieler gerade steuert. Aendert sich mitten im Spiel, wenn er wechselt.
UsesPad(Player:player)<transacts>:logic =
    if (Input := GetPlayerInput[Player], Input.PreferredInputMethod = input_method.Gamepad) then true else false
UsesTouch(Player:player)<transacts>:logic =
    if (Input := GetPlayerInput[Player], Input.PreferredInputMethod = input_method.Touch) then true else false

# Tasten fuer Menues (B oder Kreis = zurueck). Ohne diese Anmeldung kommt die Zurueck-Taste im Handy nicht an.
MenuKeys(Player:player, On:logic):void =
    if (Input := GetPlayerInput[Player]):
        if (On?) then Input.AddInputMapping(UI.MenuNavigationMapping) else Input.RemoveInputMapping(UI.MenuNavigationMapping)

BackEvents(Player:player):?input_events(logic) =
    if (Input := GetPlayerInput[Player]):
        Events := Input.GetInputEvents(UI.Back)
        option{Events}
    else:
        false
