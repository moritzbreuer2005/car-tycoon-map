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
    # Logo der Map gross ueber dem Bild
    Logo:logic = false

IntroShots()<transacts>:[]intro_shot = array:
    intro_shot{Title := "UNCLE GUS IS RETIRING", Line := "He leaves you his race yard, one old car and $1,000", Seconds := 5.5, Logo := true}
    intro_shot{Title := "1. PULL THE LEVER", Line := "A truck brings a container. Like it? Buy it!", Seconds := 4.5}
    intro_shot{Title := "2. CARRY IT TO YOUR GARAGE", Line := "Wait for the timer, then open it: there is a car inside", Seconds := 5.0}
    intro_shot{Title := "3. BRING THE CAR TO YOUR TRACK", Line := "Drop it on the green field. It earns cash every lap", Seconds := 5.0}
    intro_shot{Title := "4. COLLECT YOUR CASH", Line := "Step on the green pad, then buy better stuff", Seconds := 4.5}
    intro_shot{Title := "BEAT UNCLE GUS", Line := "His record: 50 different cars. Your orange phone shows them all", Seconds := 5.5}

# Schluss, wenn der letzte Wagen auf der eigenen Strecke steht. Kameras: 1+2 am letzten Wagen, 3 eigener Platz, 4 eigene Strecke, 5 Hauptstrasse.
EndingShots()<transacts>:[]intro_shot = array:
    intro_shot{Title := "THE LAST CAR", Line := "Uncle Gus built it 20 years ago. Then it was gone", Seconds := 5.5}
    intro_shot{Title := "HE HID IT HIMSELF", Line := "In a container only a true yard boss would ever open", Seconds := 5.5}
    intro_shot{Title := "A LETTER FROM GUS", Line := "\"You beat my record, kid. Look what you made of this yard\"", Seconds := 6.0}
    intro_shot{Title := "\"THE CAR WAS NEVER THE PRIZE\"", Line := "\"You were. Keep the keys\"", Seconds := 5.5}
    intro_shot{Title := "", Line := "One last ride...", Seconds := 6.5}

# Abspann: Zeile mit X davor = Name bei X. CreditIcon false: nur die Namen (Epic-Regel 1.7 verlangt Rechte an fremden Marken).
CreditIcon:logic = true
credit_page := struct:
    Head:string
    Names:[]string = array{}
    Foot:string = ""
    # Logo der Map statt der Ueberschrift
    Logo:logic = false

CreditPages()<transacts>:[]credit_page = array:
    credit_page{Head := "", Logo := true, Foot := "FROM ONE RUSTY CAR TO THE GREATEST OF ALL"}
    credit_page{Head := "MADE BY", Names := array{"@mzsty_", "@FnbrVeX"}}
    credit_page{Head := "THANKS FOR PLAYING", Foot := "YOUR YARD STAYS OPEN. FIND THEM ALL!"}

intro_ui := class<unique>:
    Player:player
    SkipPressed:event() = event(){}

    var Root:?canvas = false
    var Title:?text_block = false
    var Line:?text_block = false
    var LogoPicture:?texture_block = false

    Open():void =
        if (not Root?, UI := GetPlayerUI[Player]):
            NewTitle := UiLabel("", 64.0, MakeColorFromHex("FFCF4A"))
            NewLine := UiLabel("", 38.0, MakeColorFromHex("FFFFFF"))
            NewLogo := UiPicture(CarArt.Textures.T_logo_yard, 960.0, 480.0)
            UiShow(NewLogo, false)
            Skip := UiTextButton(UiLabel("SKIP", 34.0, MakeColorFromHex("FFFFFF")))
            New := canvas:
                Slots := array:
                    # Kinobalken oben und unten ueber die ganze Breite
                    IntroBar(0.0, 90.0)
                    IntroBar(1.0, 230.0)
                    UiFree(NewLogo, 0.5, 0.0, 0.0, 130.0, 0.5, 0.0)
                    UiFree(NewTitle, 0.5, 1.0, 0.0, -150.0, 0.5, 0.5)
                    UiFree(NewLine, 0.5, 1.0, 0.0, -78.0, 0.5, 0.5)
                    canvas_slot{Anchors := anchors{Minimum := vector2{X := 1.0, Y := 0.0}, Maximum := vector2{X := 1.0, Y := 0.0}}, Offsets := margin{Left := -60.0, Top := 120.0, Right := 0.0, Bottom := 0.0}, Alignment := vector2{X := 1.0, Y := 0.0}, SizeToContent := true, ZOrder := 9, Widget := Skip.Body}
            Skip.Body.OnClick().Subscribe(OnSkip)
            set Root = option{New}
            set Title = option{NewTitle}
            set Line = option{NewLine}
            set LogoPicture = option{NewLogo}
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
        if (Picture := LogoPicture?):
            UiShow(Picture, Shot.Logo)

    Close():void =
        if (Old := Root?):
            set Root = false
            set Title = false
            set Line = false
            set LogoPicture = false
            if (UI := GetPlayerUI[Player]):
                UI.RemoveWidget(Old)

    # Weisses Licht ueber dem ganzen Bild, wird in Seconds heller
    FadeToLight(Seconds:float)<suspends>:void =
        if (Page := Root?):
            for (Step := 1..12):
                Sleep(Seconds / 12.0)
                Page.AddWidget(FullSlot(if (Step < 12) then UiFill(MakeColorFromHex("FFF6DC"), 0.2) else UiFill(MakeColorFromHex("FFF6DC"), 1.0)))

    FullSlot(Item:widget):canvas_slot =
        canvas_slot{Anchors := anchors{Minimum := vector2{X := 0.0, Y := 0.0}, Maximum := vector2{X := 1.0, Y := 1.0}}, Offsets := margin{Left := 0.0, Top := 0.0, Right := 0.0, Bottom := 0.0}, SizeToContent := false, ZOrder := 5, Widget := Item}

    Credits()<suspends>:void =
        if (Page := Root?):
            Page.AddWidget(FullSlot(UiFill(MakeColorFromHex("0B1A3C"), 1.0)))
            Pages := CreditPages()
            for (Number -> Part : Pages):
                Rows := stack_box{Orientation := orientation.Vertical}
                Rows.AddWidget(CreditRow(if (Part.Logo?) then UiPicture(CarArt.Textures.T_logo_yard, 1100.0, 550.0) else UiLabel(Part.Head, 96.0, MakeColorFromHex("FFCF4A"))))
                for (Name : Part.Names):
                    Pair := stack_box{Orientation := orientation.Horizontal}
                    if (CreditIcon?):
                        Pair.AddWidget(stack_box_slot{VerticalAlignment := vertical_alignment.Center, Padding := margin{Left := 0.0, Top := 0.0, Right := 26.0, Bottom := 0.0}, Widget := UiPicture(CarArt.Textures.T_credit_x, 72.0, 72.0)})
                    Pair.AddWidget(stack_box_slot{VerticalAlignment := vertical_alignment.Center, Widget := UiLabel(Name, 68.0, MakeColorFromHex("FFFFFF"))})
                    Rows.AddWidget(CreditRow(Pair))
                if (Part.Foot <> ""):
                    Rows.AddWidget(CreditRow(UiLabel(Part.Foot, 44.0, MakeColorFromHex("FFFFFF"))))
                Place := UiFree(Rows, 0.5, 0.5, 0.0, 0.0, 0.5, 0.5)
                Page.AddWidget(canvas_slot{Anchors := Place.Anchors, Offsets := Place.Offsets, Alignment := Place.Alignment, SizeToContent := true, ZOrder := 6, Widget := Rows})
                if (Number = Pages.Length - 1):
                    # Letzte Seite: der Spieler entscheidet, wann es weitergeht. Nach 30 s geht es von selbst weiter.
                    Again := UiTextButton(UiLabel("KEEP PLAYING", 54.0, MakeColorFromHex("FFFFFF")))
                    Again.Body.OnClick().Subscribe(OnSkip)
                    Rows.AddWidget(stack_box_slot{HorizontalAlignment := horizontal_alignment.Center, Padding := margin{Left := 0.0, Top := 60.0, Right := 0.0, Bottom := 0.0}, Widget := Again.Body})
                    if (UI := GetPlayerUI[Player]):
                        UI.SetFocus(Again.Body)
                    Sleep(30.0)
                else:
                    Sleep(4.5)
                Page.RemoveWidget(Rows)

    CreditRow(Item:widget):stack_box_slot =
        stack_box_slot{HorizontalAlignment := horizontal_alignment.Center, Padding := margin{Left := 0.0, Top := 16.0, Right := 0.0, Bottom := 16.0}, Widget := Item}

    OnSkip(Message:widget_message):void = SkipPressed.Signal()
