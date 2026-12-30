using { /Fortnite.com/UI }
using { /UnrealEngine.com/Temporary/UI }
using { /UnrealEngine.com/Temporary/SpatialMath }
using { /Verse.org/Assets }
using { /Verse.org/Colors }
using { /Verse.org/Input/UI }
using { /Verse.org/Random }
using { /Verse.org/Simulation }

# ============================================================================
# Drag-Rennen: Regeln eines Fahrers und seine Anzeige. Ablauf, Kamera und Belohnung stehen im Manager.
# Alle Autos sind gleich schnell, nur das Schalten entscheidet. Niemand verliert ein Auto oder Geld.
# ============================================================================
RaceLength:float = 280.0
RaceSpeeds:[]float = array{7.0, 12.0, 17.0, 22.0, 27.0}
GearSeconds:float = 2.9
# Drehzahl 0 bis 1. Gruen = PERFECT, daneben GOOD, sonst EARLY oder LATE.
PerfectFrom:float = 0.72
PerfectTo:float = 0.88
GoodFrom:float = 0.62
GoodTo:float = 0.95
# Hoechste Beschleunigung in m/s^2. Ohne sie gewann, wer SHIFT sofort viermal drueckte (nachgerechnet in ui_preview/race_sim.py).
RacePull:float = 3.2
# So lange nach dem Schalten zaehlt kein weiterer Druck (doppeltes Antippen).
ShiftPause:float = 0.3
# Raketenstart: wer so kurz nach GO! SHIFT drueckt, faehrt schneller los. Danach zaehlt SHIFT wieder als Schalten.
LaunchSeconds:float = 0.45
LaunchSpeed:float = 3.0
# Jedes weitere PERFECT hintereinander zieht noch etwas staerker, hoechstens dreimal
StreakPower:float = 0.015

# Urteil ueber einen Druck bei dieser Drehzahl
RaceWord(Here:float)<transacts>:string =
    if (Here >= PerfectFrom, Here <= PerfectTo) then "PERFECT!" else if (Here >= GoodFrom, Here <= GoodTo) then "GOOD" else if (Here < GoodFrom) then "EARLY" else "LATE"

car_racer := class<unique>:
    Name:string
    # Nur bei Computergegnern groesser als 0: so weit schalten sie hoechstens daneben
    BotSpread:float = 0.0
    # Tempo des Computergegners, 1 = wie ein Mensch
    BotPower:float = 1.0
    Ui:?race_ui = false
    var Meters:float = 0.0
    var Gear:int = 0
    var GearAt:float = 0.0
    var Quality:float = 1.0
    var FromSpeed:float = 0.0
    var BotShiftAt:float = 0.8
    var Launched:logic = false
    var Streak:int = 0
    # Unter 1, wenn der Computergegner weit vorne liegt: dann wartet er etwas
    var Ease:float = 1.0

    Start(Now:float):void =
        set GearAt = Now
        PlanBot()

    PlanBot():void =
        if (BotSpread > 0.0):
            set BotShiftAt = GetRandomFloat(0.8 - BotSpread, 0.8 + BotSpread)

    Rev(Now:float)<transacts>:float = Min(1.0, Max(0.0, (Now - GearAt) / GearSeconds))

    Speed(Now:float)<transacts>:float =
        Top := (RaceSpeeds[Gear] or 27.0) * Quality
        Pull := RacePull * Quality * Quality * Quality * Quality
        FromSpeed + Min((Top - FromSpeed) * Min(1.0, Rev(Now) * 1.6), Pull * Rev(Now) * GearSeconds)

    Step(Now:float, Seconds:float):void =
        if (BotSpread > 0.0, Rev(Now) >= BotShiftAt):
            Shift(Now)
        set Meters += Speed(Now) * Seconds * BotPower * Ease

    # Liefert das Wort fuer die Anzeige, leer im letzten Gang und beim doppelten Antippen.
    Shift(Now:float):string =
        if (Gear = 0, BotSpread <= 0.0, Now - GearAt <= LaunchSeconds):
            if (Launched?):
                ""
            else:
                set Launched = true
                set FromSpeed = LaunchSpeed
                "LAUNCH!"
        else if (Gear + 1 < RaceSpeeds.Length, Now - GearAt >= ShiftPause):
            Here := Rev(Now)
            set FromSpeed = Speed(Now)
            Word := RaceWord(Here)
            # Je frueher, desto schlechter zieht der naechste Gang.
            set Quality = if (Word = "PERFECT!") then 1.05 + StreakPower * Min(Streak, 3) else if (Word = "GOOD") then 0.97 else 0.9 - 0.5 * Max(0.0, GoodFrom - Here)
            set Streak = if (Word = "PERFECT!") then Streak + 1 else 0
            set Gear += 1
            set GearAt = Now
            PlanBot()
            Word
        else:
            ""

# Masse der Rennanzeige. Oben Fortschritt und Ampel, unten Gang, Drehzahl und SHIFT; die Mitte bleibt frei fuer das Auto.
# Passt in 4:3 (1440 breit) und bleibt ueber Lebensanzeige und Leiste (ab 920 von oben).
RaceTopScale:float = 0.7
RaceTopY:float = 36.0
RaceLightY:float = 152.0
RaceMeterScale:float = 0.72
RaceMeterX:float = -530.0
RaceMeterUp:float = 335.0
RaceShiftX:float = 259.0
RaceShiftUp:float = 319.0
RaceShiftScale:float = 0.725
RaceWordX:float = 281.0
RaceWordUp:float = 432.0
RaceWordScale:float = 0.6
# Mitte der Nadel auf dem Bild der Drehzahl (892 breit) bei 0 und der Weg bis 1
RevStart:float = 51.75
RevWay:float = 810.0
# Gruene Flaeche im Bild drag_rev_green_zone (204 breit): Mitte und Breite auf halber Hoehe
ZoneMiddle:float = 101.25
ZoneWidth:float = 163.5

race_view := class<unique>:
    Root:canvas
    Gear:text_block
    # Unsichtbare Abstandhalter links von Nadel und Autos: nur ihre Breite aendert sich.
    NeedleGap:color_block
    MineGap:color_block
    OtherGap:color_block
    Light:texture_block
    LightBox:canvas
    LightText:text_block
    BigBox:overlay
    BigRim:color_block
    BigText:text_block
    Word:texture_block
    GoodBox:overlay
    GoodText:text_block
    ShiftPicture:texture_block
    # Unter dem Knopf: welche Taste schaltet
    KeyText:text_block
    # Erklaerung im Tutorial, zwei Zeilen, und der Knopf zum Ueberspringen
    Shift:button
    HelpBox:overlay
    HelpTitle:text_block
    HelpLine:text_block
    Skip:button

race_ui := class<unique>:
    Player:player
    ShiftPressed:event() = event(){}
    SkipPressed:event() = event(){}
    # Urteil im Tutorial, der Manager spielt den Klang dazu
    Judged:event(string) = event(string){}
    White:color = MakeColorFromHex("FFFFFF")
    Yellow:color = MakeColorFromHex("FFCF4A")
    Pale:color = MakeColorFromHex("FFE47A")

    var View:?race_view = false
    var LastNeedle:int = -1
    var LastMine:int = -1
    var LastOther:int = -1
    var LastGear:int = 0
    var LastReady:logic = false
    var LastBig:string = ""
    var WordNumber:int = 0
    var LastKey:string = ""
    var Teaching:logic = false

    # Die Namen stehen schon im Bild (YOU, RIVAL); ein Computergegner bekommt sein eigenes Schild darueber.
    Open(MyName:string, OtherName:string):void =
        Close()
        if (UI := GetPlayerUI[Player]):
            ShiftButton := UiButton(CarArt.Textures.T_drag_shift_normal, 552.0, 162.0)
            # E, RB und R1 schalten auch, selbst wenn der Knopf nicht ausgewaehlt ist
            set ShiftButton.Body.TriggeringInputAction = option{NextTab}
            New := MakeView(ShiftButton, OtherName)
            set LastNeedle = -1
            set LastMine = -1
            set LastOther = -1
            set LastGear = 0
            set LastReady = false
            set LastBig = ""
            set LastKey = ""
            UiShow(New.LightText, false)
            UiShow(New.BigBox, false)
            UiShow(New.Word, false)
            UiShow(New.GoodBox, false)
            UiShow(New.HelpBox, false)
            UiShow(New.Skip, false)
            New.Skip.OnClick().Subscribe(OnSkip)
            ShiftButton.Body.OnClick().Subscribe(OnShift)
            set View = option{New}
            UI.AddWidget(New.Root, player_ui_slot{ZOrder := 20, InputMode := ui_input_mode.All})
            UI.SetFocus(ShiftButton.Body)
            ShowKey()
            spawn{WatchKey(New)}

    Close():void =
        if (Old := View?):
            set View = false
            set WordNumber += 1
            if (UI := GetPlayerUI[Player]):
                UI.RemoveWidget(Old.Root)

    # Nach einem Klick daneben wieder auswaehlen, sonst reagieren Leertaste und Controller nicht mehr.
    OnShift(Message:widget_message):void =
        if (UI := GetPlayerUI[Player]):
            UI.SetFocus(Message.Source)
        ShiftPressed.Signal()

    # Name der Taste zum Schalten, je nachdem womit gerade gespielt wird. Xbox und PlayStation kann Verse nicht unterscheiden.
    Key():string = if (UsesPad(Player)?) then "A / X" else if (UsesTouch(Player)?) then "SHIFT" else "SPACE"
    Press():string = if (UsesTouch(Player)?) then "TAP" else "PRESS"

    OnAnyKey(Message:widget_message):void = ShiftPressed.Signal()

    # Durchsichtiger Punkt in der Ecke, der auf eine Taste hoert. So schalten am Controller auch LB, LT und RT.
    MakeKey(Action:input_action(logic), Place:float):canvas_slot =
        Item := button{Slot := button_slot{Widget := color_block{DefaultColor := White, DefaultOpacity := 0.0, DefaultDesiredSize := vector2{X := 2.0, Y := 2.0}}}}
        set Item.TriggeringInputAction = option{Action}
        Item.OnClick().Subscribe(OnAnyKey)
        UiArea(Item, 2.0 + 4.0 * Place, 2.0, 2.0, 2.0)

    # Schreibt die Taste neu, sobald der Spieler das Geraet wechselt, und waehlt den Knopf dann wieder aus.
    ShowKey():void =
        New := Key()
        if (New <> LastKey, Now := View?):
            Changed := if (LastKey <> "") then true else false
            set LastKey = New
            Now.KeyText.SetText(CarText(if (UsesPad(Player)?) then "PRESS  A / X  OR ANY TRIGGER" else if (UsesTouch(Player)?) then "TAP HERE" else "PRESS  SPACE  OR CLICK"))
            if (Changed?, not Teaching?, UI := GetPlayerUI[Player]):
                UI.SetFocus(Now.Shift)

    OnSkip(Message:widget_message):void = SkipPressed.Signal()

    WatchKey(Mine:race_view)<suspends>:void =
        loop:
            Sleep(0.3)
            if (View? = Mine):
                ShowKey()
            else:
                break

    # ------------------------------------------------------------------ Tutorial

    # Leerer Titel raeumt die Tafel weg.
    ShowHelp(Title:string, Line:string):void =
        if (Now := View?):
            Now.HelpTitle.SetText(CarText(Title))
            Now.HelpLine.SetText(CarText(Line))
            UiShow(Now.HelpBox, if (Title = "") then false else true)

    # Beim ersten Rennen, rund 25 Sekunden, mit SKIP jederzeit zu Ende. Jeder Schritt geht auch ohne Druck irgendwann weiter.
    Teach()<suspends>:void =
        set Teaching = true
        if (Now := View?):
            UiShow(Now.Skip, true)
        race:
            Lessons()
            SkipPressed.Await()
        set Teaching = false
        ShowHelp("", "")
        ShowState(0.0, 0, 0.0, 0.0)
        if (Now := View?):
            UiShow(Now.Skip, false)
            UiShow(Now.Word, false)
            UiShow(Now.GoodBox, false)
            # SKIP war vielleicht ausgewaehlt, SHIFT muss es fuer das Rennen wieder sein
            if (UI := GetPlayerUI[Player]):
                UI.SetFocus(Now.Shift)

    Lessons()<suspends>:void =
        ShowHelp("YOUR FIRST RACE", "Shift gears at the right moment and you win")
        Sleep(3.0)
        ShowHelp("1. WATCH THE NEEDLE", "It climbs to the green zone. Do not press yet")
        MoveNeedle(0.0, 0.8, 3.0)
        # Die Nadel wartet im Gruenen, bis gedrueckt wird
        ShowHelp("2. {Press()} {Key()} NOW!", "The needle is in the green zone")
        race:
            ShiftPressed.Await()
            Sleep(10.0)
        Judge("PERFECT!")
        ShowHelp("GREAT!", "Green means PERFECT, that is the fastest")
        Sleep(2.0)
        var Tries:int = 0
        loop:
            set Tries += 1
            ShowHelp("3. YOUR TURN", "{Press()} {Key()} when the needle is in the green zone")
            Word := RaceWord(TryShift())
            Judge(Word)
            if (Word = "PERFECT!" or Word = "GOOD"):
                ShowHelp("WELL DONE!", "Do this for every gear")
                Sleep(2.0)
                break
            ShowHelp(if (Word = "EARLY") then "TOO EARLY" else "TOO LATE", if (Tries < 3) then "Try it once more" else "You will get it in the race")
            Sleep(2.0)
            if (Tries >= 3):
                break
        ShowState(0.0, 0, 0.0, 0.0)
        ShowHelp("4. FAST START", "{Press()} {Key()} right when the light says GO!")
        Sleep(3.5)

    Judge(Word:string):void =
        ShowWord(Word)
        Judged.Signal(Word)

    MoveNeedle(From:float, To:float, Seconds:float)<suspends>:void =
        Begin := GetSimulationElapsedTime()
        loop:
            Share := Min(1.0, (GetSimulationElapsedTime() - Begin) / Seconds)
            ShowState(From + (To - From) * Share, 0, 0.0, 0.0)
            if (Share >= 1.0):
                break
            Sleep(0.05)

    # Die Nadel steigt so schnell wie im Rennen. Liefert, wo sie beim Druck war, ohne Druck 1.
    TryShift()<suspends>:float =
        Begin := GetSimulationElapsedTime()
        race:
            ShiftPressed.Await()
            block:
                MoveNeedle(0.0, 1.0, GearSeconds)
                Sleep(0.6)
        Min(1.0, (GetSimulationElapsedTime() - Begin) / GearSeconds)

    # "3", "2", "1" und "GO!" zeigt die Ampel, alles andere steht gross darunter. Leer raeumt beides weg.
    ShowBig(Words:string, Tone:color):void =
        if (Words <> LastBig, Now := View?):
            set LastBig = Words
            IsOne := if (Words = "1") then true else false
            IsLight := if (Words = "3" or Words = "2" or Words = "1" or Words = "GO!") then true else false
            if (IsLight?):
                Now.Light.SetImage(if (Words = "3") then CarArt.Textures.T_drag_light_red else if (Words = "2") then CarArt.Textures.T_drag_light_yellow else if (Words = "GO!") then CarArt.Textures.T_drag_light_green else CarArt.Textures.T_drag_light_off)
            else if (Words <> ""):
                Now.BigText.SetText(CarText(Words))
                Now.BigText.SetTextColor(Tone)
                Now.BigRim.SetColor(Tone)
            UiShow(Now.LightText, IsOne)
            UiShow(Now.LightBox, IsLight)
            UiShow(Now.BigBox, if (Words <> "", not IsLight?) then true else false)

    # Urteil ueber dem SHIFT-Knopf, verschwindet nach einer Sekunde.
    ShowWord(Words:string):void =
        if (Now := View?):
            IsGood := if (Words = "PERFECT!" or Words = "EARLY" or Words = "LATE") then false else true
            if (IsGood?):
                Now.GoodText.SetText(CarText(Words))
            else:
                Now.Word.SetImage(if (Words = "PERFECT!") then CarArt.Textures.T_drag_result_perfect else if (Words = "EARLY") then CarArt.Textures.T_drag_result_early else CarArt.Textures.T_drag_result_late)
            UiShow(Now.Word, if (IsGood?) then false else true)
            UiShow(Now.GoodBox, IsGood)
            set WordNumber += 1
            spawn{HideWord(WordNumber)}

    HideWord(Number:int)<suspends>:void =
        Sleep(1.0)
        if (Number = WordNumber, Now := View?):
            UiShow(Now.Word, false)
            UiShow(Now.GoodBox, false)

    # Aendert nur, was sich wirklich geaendert hat.
    ShowState(MyRev:float, MyGear:int, Mine:float, Other:float):void =
        if (Now := View?):
            Needle := Floor[Min(1.0, MyRev) * 60.0] or 0
            if (Needle <> LastNeedle):
                set LastNeedle = Needle
                Now.NeedleGap.SetDesiredSize(vector2{X := NeedleX(1.0 * Needle / 60.0), Y := 1.0})
            if (MyGear <> LastGear):
                set LastGear = MyGear
                Now.Gear.SetText(CarText("{MyGear + 1}"))
            # Knopf gruen, solange ein Druck PERFECT waere. Im letzten Gang gibt es nichts mehr zu schalten.
            Ready := if (MyGear + 1 < RaceSpeeds.Length, MyRev >= PerfectFrom, MyRev <= PerfectTo) then true else false
            if (Ready <> LastReady):
                set LastReady = Ready
                Now.ShiftPicture.SetImage(if (Ready?) then CarArt.Textures.T_drag_shift_ready else CarArt.Textures.T_drag_shift_normal)
            set LastMine = MoveCar(Now.MineGap, LastMine, Mine)
            set LastOther = MoveCar(Now.OtherGap, LastOther, Other)

    MoveCar(Gap:color_block, Old:int, Share:float):int =
        New := Floor[Min(1.0, Max(0.0, Share)) * 120.0] or 0
        if (New <> Old):
            Gap.SetDesiredSize(vector2{X := CarX(1.0 * New / 120.0), Y := 1.0})
        New

    # Breite des Abstandhalters; die Nadel ist 64 breit, ihre Mitte liegt bei 31.75.
    NeedleX(Rev:float):float = (RevStart - 31.75 + RevWay * Rev) * RaceMeterScale
    CarX(Share:float):float = (150.0 + 780.0 * Share) * RaceTopScale

    # Abstandhalter und Bild nebeneinander.
    Slider(Gap:color_block, Picture:texture_block):stack_box =
        stack_box:
            Orientation := orientation.Horizontal
            Slots := array:
                stack_box_slot{Widget := Gap}
                stack_box_slot{Widget := Picture}

    MakeGap(W:float):color_block =
        color_block{DefaultColor := White, DefaultOpacity := 0.0, DefaultDesiredSize := vector2{X := W, Y := 1.0}}

    MakeView(ShiftButton:car_button, OtherName:string):race_view =
        T := RaceTopScale
        M := RaceMeterScale
        W := RaceWordScale
        # Fortschritt
        NewMineGap := MakeGap(CarX(0.0))
        NewOtherGap := MakeGap(CarX(0.0))
        var TopSlots:[]canvas_slot = array:
            UiArea(UiPicture(CarArt.Textures.T_drag_progress, 1092.0, 162.0), 0.0, 0.0, 1092.0 * T, 162.0 * T)
            UiText(Slider(NewMineGap, UiPicture(CarArt.Textures.T_drag_marker_you, 128.0 * T, 72.0 * T)), 0.0, 52.0 * T, 0.0)
            UiText(Slider(NewOtherGap, UiPicture(CarArt.Textures.T_drag_marker_rival, 128.0 * T, 72.0 * T)), 0.0, 106.0 * T, 0.0)
        if (OtherName <> "RIVAL"):
            set TopSlots += array:
                UiImage(UiFill(MakeColorFromHex("14296B"), 1.0), 26.0 * T, 86.0 * T, 112.0 * T, 40.0 * T)
                UiText(UiLabel(OtherName, 20.0, MakeColorFromHex("FF9A9A")), 82.0 * T, 106.0 * T, 0.5)
        TopBox := canvas{Slots := TopSlots}
        # Ampel
        NewLight := UiPicture(CarArt.Textures.T_drag_light_off, 352.0, 140.0)
        NewLightText := UiLabel("1", 38.0, White)
        NewLightBox := canvas:
            Slots := array:
                UiArea(NewLight, 0.0, 0.0, 352.0, 140.0)
                UiText(NewLightText, 280.0, 66.0, 0.5)
        NewKeyText := UiLabel("", 24.0, Pale)
        # Ergebnis
        NewBigRim := UiFill(Yellow, 1.0)
        NewBigText := UiLabel("", 64.0, Yellow)
        NewBigBox := UiCard(NewBigRim, NewBigText, 44.0, 14.0)
        # Gang und Drehzahl
        NewGear := UiLabel("1", 46.0, Pale)
        NewNeedleGap := MakeGap(NeedleX(0.0))
        Squeeze := RevWay * (PerfectTo - PerfectFrom) / ZoneWidth
        ZoneX := RevStart + RevWay * 0.5 * (PerfectFrom + PerfectTo) - ZoneMiddle * Squeeze
        MeterBox := canvas:
            Slots := array:
                UiArea(UiPicture(CarArt.Textures.T_drag_gear, 196.0, 208.0), 0.0, 0.0, 196.0 * M, 208.0 * M)
                UiText(NewGear, 98.0 * M, 125.0 * M, 0.5)
                UiArea(UiPicture(CarArt.Textures.T_drag_rev_meter, 892.0, 208.0), 190.0 * M, 0.0, 892.0 * M, 208.0 * M)
                # Gelber Strich: hier gibt es noch GOOD.
                UiImage(UiFill(Yellow, 1.0), (190.0 + RevStart + RevWay * GoodFrom) * M, 167.0 * M, RevWay * (GoodTo - GoodFrom) * M, 8.0 * M)
                UiBadge(UiPicture(CarArt.Textures.T_drag_rev_green_zone, 204.0, 208.0), (190.0 + ZoneX) * M, 0.0, 204.0 * Squeeze * M, 208.0 * M)
                UiFree(Slider(NewNeedleGap, UiPicture(CarArt.Textures.T_drag_rev_needle, 64.0 * M, 208.0 * M)), 0.0, 0.0, 190.0 * M, 0.0, 0.0, 0.0)
        # Urteil
        NewWord := UiPicture(CarArt.Textures.T_drag_result_perfect, 592.0, 152.0)
        NewGoodText := UiLabel("GOOD", 34.0, Yellow)
        NewGoodBox := UiCard(UiFill(Yellow, 1.0), NewGoodText, 60.0, 10.0)
        # Tutorial
        NewHelpTitle := UiLabel("", 46.0, Yellow)
        NewHelpLine := UiLabel("", 28.0, White)
        NewHelpStack := stack_box:
            Orientation := orientation.Vertical
            Slots := array:
                stack_box_slot{Widget := NewHelpTitle, HorizontalAlignment := horizontal_alignment.Center}
                stack_box_slot{Widget := NewHelpLine, HorizontalAlignment := horizontal_alignment.Center}
        NewHelpBox := UiCard(UiFill(Yellow, 1.0), NewHelpStack, 40.0, 16.0)
        SkipButton := UiTextButton(UiLabel("SKIP", 28.0, White))
        NewRoot := canvas:
            Slots := array:
                MakeKey(PreviousTab, 0.0)
                MakeKey(NextPage, 1.0)
                MakeKey(PreviousPage, 2.0)
                UiPinned(TopBox, 0.5, 0.0, -546.0 * T, RaceTopY, 1092.0 * T, 162.0 * T)
                UiPinned(NewLightBox, 0.5, 0.0, -176.0, RaceLightY, 352.0, 140.0)
                UiFree(NewBigBox, 0.5, 0.0, 0.0, RaceLightY + 8.0, 0.5, 0.0)
                UiFree(NewHelpBox, 0.5, 0.0, 0.0, RaceLightY + 8.0, 0.5, 0.0)
                UiOnTop(UiPinned(SkipButton.Body, 0.5, 0.0, 500.0, RaceLightY + 8.0, 170.0, 70.0), 6)
                UiPinned(MeterBox, 0.5, 1.0, RaceMeterX, -RaceMeterUp, 1082.0 * M, 208.0 * M)
                UiOnTop(UiPinned(NewWord, 0.5, 1.0, RaceWordX, -RaceWordUp, 592.0 * W, 152.0 * W), 2)
                UiFree(NewGoodBox, 0.5, 1.0, RaceWordX + 296.0 * W, -RaceWordUp + 72.0 * W, 0.5, 0.5)
                UiOnTop(UiPinned(ShiftButton.Body, 0.5, 1.0, RaceShiftX, -RaceShiftUp, 552.0 * RaceShiftScale, 162.0 * RaceShiftScale), 6)
                UiFree(NewKeyText, 0.5, 1.0, RaceShiftX + 276.0 * RaceShiftScale, -RaceShiftUp + 162.0 * RaceShiftScale + 2.0, 0.5, 0.0)
        race_view:
            Root := NewRoot
            Gear := NewGear
            NeedleGap := NewNeedleGap
            MineGap := NewMineGap
            OtherGap := NewOtherGap
            Light := NewLight
            LightBox := NewLightBox
            LightText := NewLightText
            BigBox := NewBigBox
            BigRim := NewBigRim
            BigText := NewBigText
            Word := NewWord
            GoodBox := NewGoodBox
            GoodText := NewGoodText
            ShiftPicture := ShiftButton.Picture
            KeyText := NewKeyText
            Shift := ShiftButton.Body
            HelpBox := NewHelpBox
            HelpTitle := NewHelpTitle
            HelpLine := NewHelpLine
            Skip := SkipButton.Body
