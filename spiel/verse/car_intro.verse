using { /Fortnite.com/UI }
using { /UnrealEngine.com/Temporary/SpatialMath }
using { /UnrealEngine.com/Temporary/UI }
using { /Verse.org/Colors }
using { /Verse.org/Simulation }

# ============================================================================
# Vorspann fuer neue Spieler: kurze Geschichte, dann die vier Schritte, dann das Ziel.
# Reihenfolge = Reihenfolge der Kameras IntroCams am Platz (P1_Intro_1 bis _6).
# ============================================================================
intro_shot := struct:
    Title:string
    Line:string
    Seconds:float

IntroShots()<transacts>:[]intro_shot = array:
    intro_shot{Title := "UNCLE GUS IS RETIRING", Line := "He leaves you his race yard, one old car and $1,000", Seconds := 5.5}
    intro_shot{Title := "1. PULL THE LEVER", Line := "A truck brings a container. Like it? Buy it!", Seconds := 4.5}
    intro_shot{Title := "2. CARRY IT TO YOUR GARAGE", Line := "Wait for the timer, then open it: there is a car inside", Seconds := 5.0}
    intro_shot{Title := "3. BRING THE CAR TO YOUR TRACK", Line := "Drop it on the green field. It earns cash every lap", Seconds := 5.0}
    intro_shot{Title := "4. COLLECT YOUR CASH", Line := "Step on the green pad, then buy better stuff", Seconds := 4.5}
    intro_shot{Title := "BEAT UNCLE GUS", Line := "His record: 50 different cars. Your orange phone shows them all", Seconds := 5.5}

intro_ui := class<unique>:
    Player:player
    SkipPressed:event() = event(){}

    var Root:?canvas = false
    var Title:?text_block = false
    var Line:?text_block = false

    Open():void =
        if (not Root?, UI := GetPlayerUI[Player]):
            NewTitle := UiLabel("", 64.0, MakeColorFromHex("FFCF4A"))
            NewLine := UiLabel("", 38.0, MakeColorFromHex("FFFFFF"))
            Skip := UiTextButton(UiLabel("SKIP", 34.0, MakeColorFromHex("FFFFFF")))
            New := canvas:
                Slots := array:
                    # Kinobalken oben und unten ueber die ganze Breite
                    IntroBar(0.0, 90.0)
                    IntroBar(1.0, 230.0)
                    UiFree(NewTitle, 0.5, 1.0, 0.0, -150.0, 0.5, 0.5)
                    UiFree(NewLine, 0.5, 1.0, 0.0, -78.0, 0.5, 0.5)
                    UiFree(Skip.Body, 1.0, 0.0, -60.0, 120.0, 1.0, 0.0)
            Skip.Body.OnClick().Subscribe(OnSkip)
            set Root = option{New}
            set Title = option{NewTitle}
            set Line = option{NewLine}
            UI.AddWidget(New, player_ui_slot{ZOrder := 25, InputMode := ui_input_mode.All})
            UI.SetFocus(Skip.Body)

    # Edge: 0 oben, 1 unten
    IntroBar(Edge:float, Height:float):canvas_slot =
        canvas_slot:
            Anchors := anchors{Minimum := vector2{X := 0.0, Y := Edge}, Maximum := vector2{X := 1.0, Y := Edge}}
            Offsets := margin{Left := 0.0, Top := 0.0, Right := 0.0, Bottom := Height}
            Alignment := vector2{X := 0.0, Y := Edge}
            SizeToContent := false
            Widget := UiFill(MakeColorFromHex("0B1A3C"), 0.92)

    Show(Shot:intro_shot):void =
        if (Words := Title?, Below := Line?):
            Words.SetText(CarText(Shot.Title))
            Below.SetText(CarText(Shot.Line))

    Close():void =
        if (Old := Root?):
            set Root = false
            set Title = false
            set Line = false
            if (UI := GetPlayerUI[Player]):
                UI.RemoveWidget(Old)

    OnSkip(Message:widget_message):void = SkipPressed.Signal()
