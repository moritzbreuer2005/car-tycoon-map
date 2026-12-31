using { /Fortnite.com/UI }
using { /UnrealEngine.com/Temporary/UI }
using { /UnrealEngine.com/Temporary/SpatialMath }
using { /Verse.org/Assets }
using { /Verse.org/Colors }
using { /Verse.org/Simulation }

# ============================================================================
# Anzeige eines Spielers: Geld, Einkommen, Glueck, Hinweiszeile, Meldungen, Sammelalbum.
# Rechnet nichts selbst. Bilder: design_repo/car-map-design/png, importiert als CarArt.Textures.T_<Dateiname>.
# Vorschau und Pruefung der Masse: ui_preview/preview.py liest die Zahlen Ui... aus dieser Datei und aus car_race.verse.
# Alle Masse in Bildpunkten bei 1080p. Frei bleiben muessen: Karte oben rechts, Leben unten links, Leiste unten rechts.
# ============================================================================
CarText<localizes>(S:string):message = "{S}"

CashUnits:[]string = array{"", "K", "M", "B", "T", "Qa", "Qi"}

# 950 -> $950, 1234 -> $1.23K, 45600 -> $45.6K
FormatCash(Value:float)<transacts>:string =
    var Scaled:float = Max(0.0, Value)
    var Unit:int = 0
    loop:
        if (Scaled >= 1000.0, Unit + 1 < CashUnits.Length):
            set Scaled = Scaled / 1000.0
            set Unit += 1
        else:
            break
    Suffix := CashUnits[Unit] or ""
    if (Unit = 0 or Scaled >= 100.0):
        Whole := Floor[Scaled] or 0
        "${Whole}{Suffix}"
    else if (Scaled >= 10.0):
        Tenths := Floor[Scaled * 10.0] or 0
        Left := Quotient[Tenths, 10] or 0
        Rest := Mod[Tenths, 10] or 0
        "${Left}.{Rest}{Suffix}"
    else:
        Hundredths := Floor[Scaled * 100.0] or 0
        Left := Quotient[Hundredths, 100] or 0
        Tens := Quotient[Mod[Hundredths, 100], 10] or 0
        Ones := Mod[Hundredths, 10] or 0
        "${Left}.{Tens}{Ones}{Suffix}"

# 75 -> 1:15
FormatTime(Seconds:float)<transacts>:string =
    Total := Ceil[Max(0.0, Seconds)] or 0
    Minutes := Quotient[Total, 60] or 0
    Tens := Quotient[Mod[Total, 60], 10] or 0
    Ones := Mod[Mod[Total, 60], 10] or 0
    "{Minutes}:{Tens}{Ones}"

# Masse. Verkleinerung gegenueber den Bildern, damit alles auch in 4:3 (1440 breit) nebeneinander passt.
UiHudScale:float = 0.8
UiLeft:float = 72.0
UiTop:float = 36.0
UiHintScale:float = 0.9
UiHintUp:float = 286.0
# Balken im Ziel-Feld
UiGoalBar:float = 246.0
UiToastWrap:float = 760.0
UiPopupRight:float = 48.0
UiPopupTop:float = 384.0
# Nach dem letzten Rebirth: Feld mit den fehlenden Autos rechts oben, Karte und Geld rutschen dann darunter
UiMissHigh:float = 210.0
UiMissStep:float = 54.0
UiMissRows:int = 3
# Karte fuer ein neues Auto, oben in der Mitte unter der Meldung
UiNewScale:float = 0.85
UiNewEdge:float = 14.0
UiNewTop:float = 160.0
# Laufende Boosts zwischen Glueck und Handy: Karten mit Symbol, Name, Restzeit und Balken. Alle untereinander.
# Nach dem letzten Rebirth steht darueber das Schild mit dem letzten Ziel, dann ruecken die Karten darunter.
UiBoostTop:float = 276.0
UiBoostWide:float = 312.0
UiBoostHigh:float = 64.0
UiBoostBar:float = 220.0
UiBoostStepY:float = 67.0
UiBoostMost:int = 7
UiGoalTop:float = 276.0
UiGoalHigh:float = 136.0
UiAlbumScale:float = 0.74
UiAlbumTop:float = -352.0

# ---------------------------------------------------------------------------- Bausteine, auch fuer car_race.verse

# Reihenfolge wie CarNames. Nur die weissen Autos: die Farbe der Seltenheit kommt als Toenung dazu.
UiCarArt()<transacts>:[]texture = array:
    CarArt.Textures.T_car_gulf_common
    CarArt.Textures.T_car_lanzer_common
    CarArt.Textures.T_car_brick_240_common
    CarArt.Textures.T_car_mustard_common
    CarArt.Textures.T_car_slideways_common
    CarArt.Textures.T_car_rx_ate_common
    CarArt.Textures.T_car_skylime_common
    CarArt.Textures.T_car_carreirra_common
    CarArt.Textures.T_car_huracoon_common
    CarArt.Textures.T_car_testarosti_common
    CarArt.Textures.T_car_testarosti_common

# Je Seltenheit vier Bilder: fehlt, normal, Golden, Diamond. Stelle = Seltenheit * 4 + Stufe + 1
UiTileArt()<transacts>:[]texture = array:
    CarArt.Textures.T_tile_common_locked
    CarArt.Textures.T_tile_common_owned
    CarArt.Textures.T_tile_common_golden
    CarArt.Textures.T_tile_common_diamond
    CarArt.Textures.T_tile_rare_locked
    CarArt.Textures.T_tile_rare_owned
    CarArt.Textures.T_tile_rare_golden
    CarArt.Textures.T_tile_rare_diamond
    CarArt.Textures.T_tile_epic_locked
    CarArt.Textures.T_tile_epic_owned
    CarArt.Textures.T_tile_epic_golden
    CarArt.Textures.T_tile_epic_diamond
    CarArt.Textures.T_tile_legendary_locked
    CarArt.Textures.T_tile_legendary_owned
    CarArt.Textures.T_tile_legendary_golden
    CarArt.Textures.T_tile_legendary_diamond
    CarArt.Textures.T_tile_mythic_locked
    CarArt.Textures.T_tile_mythic_owned
    CarArt.Textures.T_tile_mythic_golden
    CarArt.Textures.T_tile_mythic_diamond
    CarArt.Textures.T_tile_neon_locked
    CarArt.Textures.T_tile_neon_owned
    CarArt.Textures.T_tile_neon_golden
    CarArt.Textures.T_tile_neon_diamond
    CarArt.Textures.T_tile_chrome_locked
    CarArt.Textures.T_tile_chrome_owned
    CarArt.Textures.T_tile_chrome_golden
    CarArt.Textures.T_tile_chrome_diamond
    CarArt.Textures.T_tile_lava_locked
    CarArt.Textures.T_tile_lava_owned
    CarArt.Textures.T_tile_lava_golden
    CarArt.Textures.T_tile_lava_diamond
    CarArt.Textures.T_tile_galaxy_locked
    CarArt.Textures.T_tile_galaxy_owned
    CarArt.Textures.T_tile_galaxy_golden
    CarArt.Textures.T_tile_galaxy_diamond

UiPopupArt()<transacts>:[]texture = array:
    CarArt.Textures.T_hud_popup_car_common
    CarArt.Textures.T_hud_popup_car_rare
    CarArt.Textures.T_hud_popup_car_epic
    CarArt.Textures.T_hud_popup_car_legendary
    CarArt.Textures.T_hud_popup_car_mythic
    CarArt.Textures.T_hud_popup_car_neon
    CarArt.Textures.T_hud_popup_car_chrome
    CarArt.Textures.T_hud_popup_car_lava
    CarArt.Textures.T_hud_popup_car_galaxy

UiPicture(Image:texture, W:float, H:float):texture_block =
    texture_block{DefaultImage := Image, DefaultDesiredSize := vector2{X := W, Y := H}}

UiLabel(Text:string, Size:float, Tone:color):text_block =
    text_block{DefaultText := CarText(Text), DefaultTextSize := Size, DefaultTextColor := Tone, DefaultShadowOffset := option{vector2{X := 0.0, Y := 3.0}}, DefaultShadowOpacity := 0.9}

UiFill(Tone:color, Opacity:type{_X:float where 0.0 <= _X, _X <= 1.0}):color_block =
    color_block{DefaultColor := Tone, DefaultOpacity := Opacity}

# Feste Ebenen. Was auf derselben Ebene liegt, fasst Fortnite nach Bild zusammen und zeichnet es dort, wo das Bild zum
# ERSTEN Mal vorkommt. Eine Kartenfarbe, die erst spaeter auftaucht, deckt dann alle Autobilder zu, die es davor schon gab.
# Deshalb nie zwei Bilder uebereinander auf derselben Ebene:
# 0 Tafel (UiArea), 1 Kachel auf einer Tafel, 2 Bild, 3 Abzeichen, 4 Schild (UiFree), 5 Text (UiText), 6 Knopf
UiOnTop(Slot:canvas_slot, Height:type{_X:int where 0 <= _X, _X <= 2147483647}):canvas_slot =
    canvas_slot{Anchors := Slot.Anchors, Offsets := Slot.Offsets, Alignment := Slot.Alignment, SizeToContent := Slot.SizeToContent, ZOrder := Height, Widget := Slot.Widget}

UiTile(Item:widget, X:float, Y:float, W:float, H:float):canvas_slot = UiOnTop(UiArea(Item, X, Y, W, H), 1)
UiImage(Item:widget, X:float, Y:float, W:float, H:float):canvas_slot = UiOnTop(UiArea(Item, X, Y, W, H), 2)
UiBadge(Item:widget, X:float, Y:float, W:float, H:float):canvas_slot = UiOnTop(UiArea(Item, X, Y, W, H), 3)
UiPress(Item:widget, X:float, Y:float, W:float, H:float):canvas_slot = UiOnTop(UiArea(Item, X, Y, W, H), 6)

# Feste Groesse, Ecke links oben relativ zum Ankerpunkt (0 bis 1 des Bildschirms).
UiPinned(Item:widget, AnchorX:float, AnchorY:float, X:float, Y:float, W:float, H:float):canvas_slot =
    canvas_slot:
        Anchors := anchors{Minimum := vector2{X := AnchorX, Y := AnchorY}, Maximum := vector2{X := AnchorX, Y := AnchorY}}
        Offsets := margin{Left := X, Top := Y, Right := W, Bottom := H}
        Alignment := vector2{X := 0.0, Y := 0.0}
        SizeToContent := false
        Widget := Item

UiArea(Item:widget, X:float, Y:float, W:float, H:float):canvas_slot = UiPinned(Item, 0.0, 0.0, X, Y, W, H)

# So gross wie der Inhalt. PivotX/PivotY: welcher Punkt des Inhalts auf X/Y liegt (0 links oder oben, 0.5 mittig, 1 rechts oder unten).
UiFree(Item:widget, AnchorX:float, AnchorY:float, X:float, Y:float, PivotX:float, PivotY:float):canvas_slot =
    canvas_slot:
        Anchors := anchors{Minimum := vector2{X := AnchorX, Y := AnchorY}, Maximum := vector2{X := AnchorX, Y := AnchorY}}
        Offsets := margin{Left := X, Top := Y, Right := 0.0, Bottom := 0.0}
        Alignment := vector2{X := PivotX, Y := PivotY}
        SizeToContent := true
        ZOrder := 4
        Widget := Item

# Text in einem Feld: Y ist die Mitte der Zeile.
UiText(Item:widget, X:float, Y:float, PivotX:float):canvas_slot = UiOnTop(UiFree(Item, 0.0, 0.0, X, Y, PivotX, 0.5), 5)

UiLayer(Item:widget, Edge:float):overlay_slot =
    overlay_slot{Widget := Item, HorizontalAlignment := horizontal_alignment.Fill, VerticalAlignment := vertical_alignment.Fill, Padding := margin{Left := Edge, Top := Edge, Right := Edge, Bottom := Edge}}

# Tafel, die so gross wird wie ihr Inhalt: dunkler Rand, farbiger Rand (Rim), Navy.
UiCard(Rim:color_block, Content:widget, PadX:float, PadY:float):overlay =
    overlay:
        Slots := array:
            UiLayer(UiFill(MakeColorFromHex("0B1A3C"), 1.0), 0.0)
            UiLayer(Rim, 4.0)
            UiLayer(UiFill(MakeColorFromHex("14296B"), 1.0), 8.0)
            overlay_slot{Widget := Content, HorizontalAlignment := horizontal_alignment.Center, VerticalAlignment := vertical_alignment.Center, Padding := margin{Left := PadX, Top := PadY, Right := PadX, Bottom := PadY}}

# Knopf aus einem Bild. Epics "button" nimmt jedes Widget als Inhalt und meldet den Klick selbst.
# Ohne Auswahl etwas dunkler, mit Maus oder Controller darauf voll hell.
car_button := class<unique>:
    Picture:texture_block
    Body:button

    Wire():void =
        Body.HighlightEvent().Subscribe(OnBright)
        Body.UnhighlightEvent().Subscribe(OnCalm)

    OnBright(Message:widget_message):void = Picture.SetTint(MakeColorFromHex("FFFFFF"))
    OnCalm(Message:widget_message):void = Picture.SetTint(MakeColorFromHex("DDE2F0"))

UiButton(Image:texture, W:float, H:float):car_button =
    NewPicture := texture_block{DefaultImage := Image, DefaultTint := MakeColorFromHex("DDE2F0"), DefaultDesiredSize := vector2{X := W, Y := H}}
    NewBody := button:
        Slot := button_slot:
            Widget := NewPicture
            HorizontalAlignment := horizontal_alignment.Fill
            VerticalAlignment := vertical_alignment.Fill
            Padding := margin{Left := 0.0, Top := 0.0, Right := 0.0, Bottom := 0.0}
    New := car_button{Picture := NewPicture, Body := NewBody}
    New.Wire()
    New

# Knopf aus Tafel und Text, fuer Beschriftungen, die sich aendern. Der Rand wird hell, wenn er ausgewaehlt ist.
car_text_button := class<unique>:
    Rim:color_block
    Body:button

    Wire():void =
        Body.HighlightEvent().Subscribe(OnBright)
        Body.UnhighlightEvent().Subscribe(OnCalm)

    OnBright(Message:widget_message):void = Rim.SetColor(MakeColorFromHex("FFFFFF"))
    OnCalm(Message:widget_message):void = Rim.SetColor(MakeColorFromHex("4C83FF"))

UiTextButton(Label:text_block):car_text_button =
    NewRim := UiFill(MakeColorFromHex("4C83FF"), 1.0)
    NewBody := button:
        Slot := button_slot:
            Widget := UiCard(NewRim, Label, 16.0, 10.0)
            HorizontalAlignment := horizontal_alignment.Fill
            VerticalAlignment := vertical_alignment.Fill
            Padding := margin{Left := 0.0, Top := 0.0, Right := 0.0, Bottom := 0.0}
    New := car_text_button{Rim := NewRim, Body := NewBody}
    New.Wire()
    New

UiShow(Item:widget, On:logic):void =
    Item.SetVisibility(if (On?) then widget_visibility.Visible else widget_visibility.Collapsed)

# ---------------------------------------------------------------------------- Anzeige

# Eine Karte fuer etwas, das gerade laeuft. Who: wer es fuer alle gezuendet hat. Left: Sekunden bis zum Ende.
# Ist Value gefuellt, steht das statt der Zeit da, und Share ist der Balken.
boost_line := struct:
    Text:string = ""
    Card:texture = CarArt.Textures.T_boost_luck
    Left:float = 0.0
    Value:string = ""
    Share:float = 1.0
    Who:?agent = false

boost_row := class<unique>:
    Box:canvas
    Panel:texture_block
    # Label: Name mittig. Upper: Name etwas hoeher, wenn darunter steht, von wem
    Label:text_block
    Upper:text_block
    Time:text_block
    Host:text_block
    Bar:color_block
    var Name:string = ""
    var Shown:string = ""

# Karte fuer ein bekommenes Auto. Hold: bleibt, solange der Spieler es traegt
car_card := struct:
    Key:int = 0
    Income:string = ""
    Hold:logic = false

car_view := class<unique>:
    Box:canvas
    Rim:color_block
    Panel:?texture_block
    Picture:texture_block
    Make:text_block
    Model:text_block
    Income:text_block

# Eine Zeile im Feld der fehlenden Autos
miss_row := class<unique>:
    Box:canvas
    Picture:texture_block
    Name:text_block
    Rarity:text_block

# Die Teile der festen Anzeige; gibt es genau einmal je Spieler.
hud_view := class:
    Root:canvas
    # Eigene Ebene ueber Album und Rennen, nimmt keine Klicks an.
    ToastRoot:canvas
    MoneyBox:canvas
    IncomeBox:canvas
    LuckBox:canvas
    HintBox:canvas
    # Letztes Ziel nach dem letzten Rebirth: Bild des letzten Wagens und Fortschritt
    GoalBox:canvas
    GoalLine:text_block
    GoalBar:color_block
    ToastBox:overlay
    BannerBox:overlay
    BannerRim:color_block
    BannerTitle:text_block
    BannerLine:text_block
    # Neues Auto gross oben in der Mitte, schon bekanntes klein rechts
    NewCar:car_view
    OldCar:car_view
    BoostBox:canvas
    BoostRows:[]boost_row
    MissBox:canvas
    MissCount:text_block
    MissRows:[]miss_row
    RewardBox:canvas
    Cash:text_block
    Income:text_block
    Luck:text_block
    Hint:text_block
    ToastRim:color_block
    ToastTitle:text_block
    ToastLine:text_block
    RewardAmount:text_block
    RewardNote:text_block

# Ein Feld des Albums mit dem zuletzt gezeigten Stand.
album_cell := class<unique>:
    Rarity:int
    Tile:texture_block
    Picture:texture_block
    Chip:overlay
    ChipText:text_block
    var Level:int = -2
    var Count:int = -1

album_view := class:
    Root:canvas
    Found:text_block
    Parked:text_block
    Music:text_block
    Cells:[]album_cell

# Beschriftung am Handy-Symbol, passend zur Taste am Input Trigger
PhoneKeyText:string = "MENU"

car_hud := class<unique>:
    Player:player
    # Der Manager haengt sich hier ein.
    MergePressed:event() = event(){}
    SellPressed:event() = event(){}
    MusicPressed:event() = event(){}

    Gold:color = MakeColorFromHex("FFCF4A")
    Pale:color = MakeColorFromHex("FFE47A")
    Green:color = MakeColorFromHex("6BE58A")
    White:color = MakeColorFromHex("FFFFFF")

    var View:?hud_view = false
    var Album:?album_view = false
    var Racing:logic = false
    var MusicOn:logic = true
    var ToastNumber:int = 0
    var BannerNumber:int = 0
    var PhoneOpen:logic = false
    var NewCards:[]car_card = array{}
    var OldCards:[]car_card = array{}
    var NewRuns:logic = false
    var OldRuns:logic = false
    var NewOn:logic = false
    var OldOn:logic = false
    # Der Spieler traegt gerade ein Auto
    var Holding:logic = false
    var BannerOn:logic = false
    var GoalUp:logic = false
    # Fehlende Autos: gezeigte Schluessel und Gesamtzahl, 0 = Feld weg
    var MissKeys:[]int = array{}
    var MissLeft:int = 0
    var MissUp:logic = false
    # Laengste gesehene Restzeit je Boost, das ist der volle Balken
    var BoostFull:[string]float = map{}
    var RewardNumber:int = 0
    var LastCash:string = ""
    var LastIncome:string = ""
    var LastLuck:string = ""
    var LastHint:string = ""
    var LastGoal:string = ""

    Build():void =
        if (not View?, UI := GetPlayerUI[Player]):
            New := MakeView()
            set View = option{New}
            UiShow(New.HintBox, false)
            UiShow(New.GoalBox, false)
            UiShow(New.ToastBox, false)
            UiShow(New.BannerBox, false)
            UiShow(New.NewCar.Box, false)
            UiShow(New.OldCar.Box, false)
            for (Row : New.BoostRows):
                UiShow(Row.Box, false)
            UiShow(New.RewardBox, false)
            UI.AddWidget(New.Root)
            UI.AddWidget(New.ToastRoot, player_ui_slot{ZOrder := 30, InputMode := ui_input_mode.None})

    Remove():void =
        CloseAlbum()
        if (UI := GetPlayerUI[Player], Old := View?):
            UI.RemoveWidget(Old.Root)
            UI.RemoveWidget(Old.ToastRoot)
        set View = false
        set LastCash = ""
        set LastIncome = ""
        set LastLuck = ""
        set LastHint = ""
        set LastGoal = ""
        # Laufende Ausblendungen gelten nicht mehr.
        set ToastNumber += 1
        set NewCards = array{}
        set OldCards = array{}
        set RewardNumber += 1

    ShowMoney(Cash:float, Income:float, LuckText:string):void =
        if (Now := View?):
            CashString := FormatCash(Cash)
            if (CashString <> LastCash):
                set LastCash = CashString
                Now.Cash.SetText(CarText(CashString))
            IncomeAmount := FormatCash(Income)
            if (IncomeAmount <> LastIncome):
                set LastIncome = IncomeAmount
                Now.Income.SetText(CarText("+{IncomeAmount}/s"))
            if (LuckText <> LastLuck):
                set LastLuck = LuckText
                # Ab 10 ohne Nachkommastelle, sonst passt es nicht ins Feld.
                Short := if (LuckText.Length >= 4, Cut := LuckText.Slice[0, LuckText.Length - 2]) then Cut else LuckText
                Now.Luck.SetText(CarText("x{Short}"))

    # Leerer Text blendet das Ziel aus. Share 0.0 bis 1.0 fuellt den Balken.
    ShowGoal(Text:string, Share:float):void =
        if (Text <> LastGoal, Now := View?):
            set LastGoal = Text
            Now.GoalLine.SetText(CarText(Text))
            Now.GoalBar.SetDesiredSize(vector2{X := UiGoalBar * Max(0.0, Min(1.0, Share)), Y := 14.0})
            Arrange()

    ShowHint(Text:string):void =
        if (Text <> LastHint, Now := View?):
            WasEmpty := if (LastHint = "") then true else false
            set LastHint = Text
            Now.Hint.SetText(CarText(Text))
            if (WasEmpty? or Text = ""):
                Arrange()

    # Vor dem Rennen true, danach false (vor der Belohnung, sonst fehlt deren Meldung): raeumt den Bildschirm frei.
    RaceMode(On:logic):void =
        set Racing = On
        if (On?):
            CloseAlbum()
            set ToastNumber += 1
            if (Now := View?):
                UiShow(Now.ToastBox, false)
                UiShow(Now.BannerBox, false)
                set BannerOn = false
                UiShow(Now.RewardBox, false)
        Arrange()

    # Das Handy zeigt Geld und Einkommen selbst, darunter soll nichts hervorschauen.
    PhoneMode(On:logic):void =
        if (On <> PhoneOpen):
            set PhoneOpen = On
            if (On?, Now := View?):
                set BannerNumber += 1
                set BannerOn = false
                UiShow(Now.BannerBox, false)
            Arrange()

    # Welche festen Teile gerade zu sehen sind.
    Arrange():void =
        if (Now := View?):
            Free := if (not Racing?, not Album?, not PhoneOpen?) then true else false
            UiShow(Now.MoneyBox, if (Racing? or PhoneOpen?) then false else true)
            UiShow(Now.IncomeBox, Free)
            UiShow(Now.LuckBox, Free)
            UiShow(Now.HintBox, if (Free?, LastHint <> "") then true else false)
            UiShow(Now.GoalBox, if (Free?, LastGoal <> "") then true else false)
            GoalOn := if (LastGoal <> "") then true else false
            if (GoalOn <> GoalUp):
                set GoalUp = GoalOn
                Now.Root.RemoveWidget(Now.BoostBox)
                Now.Root.AddWidget(BoostSlot(Now.BoostBox))
            UiShow(Now.BoostBox, Free)
            MissOn := if (MissLeft > 0) then true else false
            UiShow(Now.MissBox, if (Free?, MissOn?) then true else false)
            if (MissOn <> MissUp):
                set MissUp = MissOn
                Now.Root.RemoveWidget(Now.OldCar.Box)
                Now.Root.AddWidget(OldCarSlot(Now.OldCar.Box))
                Now.Root.RemoveWidget(Now.RewardBox)
                Now.Root.AddWidget(RewardSlot(Now.RewardBox))
            ShowCards()

    # Die Karte fuer schon vorhandene Autos und das Geld darunter rutschen tiefer, solange das Feld der fehlenden Autos da ist.
    MissDown()<transacts>:float = if (MissUp?) then UiMissHigh + 6.0 else 0.0

    OldCarSlot(Box:canvas):canvas_slot = UiPinned(Box, 1.0, 0.0, -UiPopupRight - 442.0, UiPopupTop + MissDown(), 442.0, 158.0)

    RewardSlot(Box:canvas):canvas_slot =
        S := UiHudScale
        Top := if (MissUp?) then UiPopupTop + MissDown() + 164.0 else UiPopupTop + 344.0 * S
        UiPinned(Box, 1.0, 0.0, -UiPopupRight - 552.0 * S, Top, 552.0 * S, 180.0 * S)

    # Keys: die gerade gezeigten fehlenden Autos (Auto * 100 + Seltenheit * 10), Left: wie viele insgesamt fehlen. 0 blendet das Feld aus.
    ShowMissing(Keys:[]int, Left:int):void =
        if (Now := View?, Keys <> MissKeys or Left <> MissLeft):
            set MissKeys = Keys
            set MissLeft = Left
            Now.MissCount.SetText(CarText("{Left} LEFT"))
            for (Index -> Row : Now.MissRows):
                if (Key := Keys[Index], Name := CarNames[Quotient[Key, 100]], Rarity := Quotient[Mod[Key, 100], 10], RarityName := RarityNames[Rarity], Hex := RarityHex[Rarity]):
                    Row.Picture.SetImage(LookArt(Key))
                    Row.Name.SetText(CarText(Name))
                    Row.Rarity.SetText(CarText(RarityName))
                    Row.Rarity.SetTextColor(MakeColorFromHex(Hex))
                    UiShow(Row.Box, true)
                else:
                    UiShow(Row.Box, false)
            Arrange()

    # Platz der Boost-Karten: unter dem Glueck, mit Ziel-Schild darunter
    BoostSlot(Box:canvas):canvas_slot =
        Top := if (GoalUp?) then UiGoalTop + UiGoalHigh + 6.0 else UiBoostTop
        UiPinned(Box, 0.0, 0.0, UiLeft, Top, UiBoostWide, UiBoostStepY * UiBoostMost)

    ShowCards():void =
        if (Now := View?):
            Clear := if (not Racing?, not PhoneOpen?) then true else false
            UiShow(Now.NewCar.Box, if (Clear?, NewOn?, not BannerOn?) then true else false)
            UiShow(Now.OldCar.Box, if (Clear?, OldOn?) then true else false)

    # Nur geaenderte Karten werden neu geschrieben. Die letzten zehn Sekunden sind rot.
    ShowBoosts(Lines:[]boost_line):void =
        if (Now := View?):
            var Full:[string]float = map{}
            for (Line : Lines):
                Longest := Max(Line.Left, BoostFull[Line.Text] or 0.0)
                if (set Full[Line.Text] = Longest) {}
            set BoostFull = Full
            for (Index -> Row : Now.BoostRows):
                if (Line := Lines[Index]):
                    Value := if (Line.Value <> "") then Line.Value else FormatTime(Line.Left)
                    Hosted := if (Line.Who?) then " BY" else ""
                    Stamp := "{Line.Text}{Value}{Hosted}"
                    if (Stamp <> Row.Shown):
                        if (Row.Shown = ""):
                            UiShow(Row.Box, true)
                        set Row.Shown = Stamp
                        if (Row.Name <> Line.Text):
                            set Row.Name = Line.Text
                            Row.Panel.SetImage(Line.Card)
                            Row.Label.SetText(CarText(if (Line.Who?) then "" else Line.Text))
                            Row.Upper.SetText(CarText(if (Line.Who?) then Line.Text else ""))
                        Ending := if (Line.Value = "", Line.Left <= 10.0) then true else false
                        Tone := MakeColorFromHex(if (Ending?) then "FF6B6B" else "FFE47A")
                        Row.Time.SetTextColor(if (Ending?) then White else Pale)
                        Row.Bar.SetColor(Tone)
                        Row.Time.SetText(CarText(Value))
                        Row.Host.SetText(if (Who := Line.Who?) then ByText(Who) else CarText(""))
                        Whole := BoostFull[Line.Text] or 1.0
                        Share := if (Line.Value <> "") then Line.Share else Line.Left / Max(1.0, Whole)
                        Row.Bar.SetDesiredSize(vector2{X := UiBoostBar * Max(0.0, Min(1.0, Share)), Y := 5.0})
                else if (Row.Shown <> ""):
                    set Row.Shown = ""
                    UiShow(Row.Box, false)

    ByText<localizes>(Who:agent):message = "BY {Who}"

    # Meldung fuer einige Sekunden, oben in der Mitte, liegt immer ueber dem Album. Eine neue ersetzt die alte sofort.
    # Im Rennen keine, sie laege auf dem Fortschritt.
    Toast(Title:string, Line:string, Tone:color, Seconds:float):void = ToastText(CarText(Title), Line, Tone, Seconds)

    ToastText(Title:message, Line:string, Tone:color, Seconds:float):void =
        if (not Racing?, Now := View?):
            set ToastNumber += 1
            Now.ToastTitle.SetText(Title)
            Now.ToastTitle.SetTextColor(Tone)
            Now.ToastRim.SetColor(Tone)
            Now.ToastLine.SetText(CarText(Line))
            UiShow(Now.ToastBox, true)
            spawn{HideToast(ToastNumber, Seconds)}

    # Grosse Durchsage fuer alle, oberhalb der Bildmitte. Fuer seltene Ereignisse wie den goldenen Konvoi.
    # Ueber dem offenen Handy laege sie auf dessen Knoepfen und finge die Klicks ab, dort kommt nur die kleine Meldung.
    # Grosser Name des Spielers, darunter, was er fuer alle gezuendet hat
    WhoText<localizes>(Who:agent):message = "{Who}"
    BannerWho(Who:agent, Line:string, Tone:color, Seconds:float):void = BannerText(WhoText(Who), Line, Tone, Seconds)

    Banner(Title:string, Line:string, Tone:color, Seconds:float):void = BannerText(CarText(Title), Line, Tone, Seconds)

    BannerText(Title:message, Line:string, Tone:color, Seconds:float):void =
        if (PhoneOpen?):
            ToastText(Title, Line, Tone, Seconds)
        else if (not Racing?, Now := View?):
            set BannerNumber += 1
            Now.BannerTitle.SetText(Title)
            Now.BannerTitle.SetTextColor(Tone)
            Now.BannerRim.SetColor(Tone)
            Now.BannerLine.SetText(CarText(Line))
            UiShow(Now.BannerBox, true)
            set BannerOn = true
            ShowCards()
            spawn{HideBanner(BannerNumber, Seconds)}

    HideBanner(Number:int, Seconds:float)<suspends>:void =
        Sleep(Seconds)
        if (Number = BannerNumber, Now := View?):
            UiShow(Now.BannerBox, false)
            set BannerOn = false
            ShowCards()

    HideToast(Number:int, Seconds:float)<suspends>:void =
        Sleep(Seconds)
        if (Number = ToastNumber, Now := View?):
            UiShow(Now.ToastBox, false)

    # Jedes bekommene Auto wird gezeigt, mehrere nacheinander. IncomeText wie "$215/s".
    # Neu: grosse Karte oben in der Mitte mit blinkendem Rand. Schon bekannt: kleine Karte rechts.
    ShowCar(Key:int, IsNew:logic, IncomeText:string, Hold:logic):void =
        if (Hold?):
            set Holding = true
        # Das offene Handy verdeckt die Karten, dort sagt es die Meldung.
        if (PhoneOpen?, Name := CarNames[Quotient[Key, 100]], Rarity := Quotient[Mod[Key, 100], 10], RarityName := RarityNames[Rarity], Hex := RarityHex[Rarity]):
            Toast(if (IsNew?) then "NEW CAR: {Name}" else Name, "{RarityName}   {IncomeText}", MakeColorFromHex(Hex), 3.0)
        Card := car_card{Key := Key, Income := IncomeText, Hold := Hold}
        if (IsNew?):
            # Eine aeltere Durchsage macht Platz.
            if (BannerOn?, Now := View?):
                set BannerNumber += 1
                set BannerOn = false
                UiShow(Now.BannerBox, false)
            if (NewCards.Length < 12):
                set NewCards += array{Card}
            if (not NewRuns?):
                set NewRuns = true
                spawn{RunCards(true)}
        else if (not PhoneOpen? or Hold?):
            if (OldCards.Length < 6):
                set OldCards += array{Card}
            if (not OldRuns?):
                set OldRuns = true
                spawn{RunCards(false)}

    # Das getragene Auto ist abgestellt.
    EndHold():void = set Holding = false

    # Zeigt eine Reihe von Karten nacheinander. Die Zeit laeuft nur, solange man die Karte auch sehen kann.
    RunCards(IsNew:logic)<suspends>:void =
        loop:
            Cards := if (IsNew?) then NewCards else OldCards
            if (Card := Cards[0], Now := View?):
                Rest := Cards.Slice[1] or array{}
                if (IsNew?):
                    set NewCards = Rest
                    FillCard(Now.NewCar, Card)
                    set NewOn = true
                else:
                    set OldCards = Rest
                    FillCard(Now.OldCar, Card)
                    set OldOn = true
                ShowCards()
                var Time:float = 0.0
                var Bright:logic = false
                loop:
                    Sleep(0.35)
                    if (not PhoneOpen?, not Racing?, not IsNew? or not BannerOn?):
                        set Time += 0.35
                    if (IsNew?):
                        set Bright = if (Bright?) then false else true
                        Now.NewCar.Rim.SetColor(if (Bright?) then White else Gold)
                    More := if (IsNew?) then NewCards.Length else OldCards.Length
                    Enough := if (IsNew?, More > 0) then 3.0 else if (IsNew?) then 6.0 else if (More > 0) then 1.7 else 4.0
                    Stay := if (Card.Hold?, Holding?, More = 0) then true else false
                    if (not View? or (Time >= Enough, not Stay?)):
                        break
                if (IsNew?):
                    set NewOn = false
                else:
                    set OldOn = false
                ShowCards()
            else:
                break
        if (IsNew?):
            set NewRuns = false
        else:
            set OldRuns = false

    FillCard(Page:car_view, Card:car_card):void =
        if (Name := CarNames[Quotient[Card.Key, 100]], Rarity := Quotient[Mod[Card.Key, 100], 10], RarityName := RarityNames[Rarity], Hex := RarityHex[Rarity]):
            Page.Picture.SetImage(LookArt(Card.Key))
            Page.Income.SetText(CarText(Card.Income))
            if (Panel := Page.Panel?, Image := UiPopupArt()[Rarity]):
                Space := Name.Find[' '] or Name.Length
                Panel.SetImage(Image)
                Page.Make.SetText(CarText(Name.Slice[0, Space] or Name))
                Page.Model.SetText(CarText(Name.Slice[Space + 1] or ""))
            else:
                LevelName := MergeNames[Mod[Card.Key, 10]] or ""
                Page.Rim.SetColor(MakeColorFromHex(Hex))
                Page.Make.SetText(CarText(Name))
                Page.Model.SetText(CarText(if (LevelName = "") then RarityName else "{LevelName} {RarityName}"))
                Page.Model.SetTextColor(MakeColorFromHex(PhoneTone(Hex)))

    # Geschenk, Tagesbelohnung, Rennpreis. Amount wie "+$25K", Note hoechstens 7 Zeichen ("DAY 12") oder leer.
    ShowReward(Amount:string, Note:string):void =
        if (Now := View?):
            Now.RewardAmount.SetText(CarText(Amount))
            Now.RewardNote.SetText(CarText(Note))
            set RewardNumber += 1
            UiShow(Now.RewardBox, true)
            spawn{HideReward(RewardNumber)}

    HideReward(Number:int)<suspends>:void =
        Sleep(4.0)
        if (Number = RewardNumber, Now := View?):
            UiShow(Now.RewardBox, false)

    MakeView():hud_view =
        S := UiHudScale
        NewCash := UiLabel("$0", 34.0, White)
        NewIncome := UiLabel("", 22.0, White)
        NewLuck := UiLabel("", 20.0, Pale)
        NewHint := UiLabel("", 24.0, White)
        NewMoneyBox := canvas:
            Slots := array:
                UiArea(UiPicture(CarArt.Textures.T_hud_money, 452.0, 124.0), 0.0, 0.0, 452.0 * S, 124.0 * S)
                UiText(NewCash, 122.0 * S, 59.0 * S, 0.0)
        NewIncomeBox := canvas:
            Slots := array:
                UiArea(UiPicture(CarArt.Textures.T_hud_income, 362.0, 92.0), 0.0, 0.0, 362.0 * S, 92.0 * S)
                UiText(NewIncome, 86.0 * S, 44.0 * S, 0.0)
        NewLuckBox := canvas:
            Slots := array:
                UiArea(UiPicture(CarArt.Textures.T_hud_luck, 282.0, 92.0), 0.0, 0.0, 282.0 * S, 92.0 * S)
                UiText(NewLuck, 226.0 * S, 44.0 * S, 0.5)
        HintW := 812.0 * UiHintScale
        HintH := 104.0 * UiHintScale
        NewHintBox := canvas:
            Slots := array:
                UiArea(UiPicture(CarArt.Textures.T_hud_hint, 812.0, 104.0), 0.0, 0.0, HintW, HintH)
                UiText(NewHint, 440.0 * UiHintScale, 49.0 * UiHintScale, 0.5)

        NewGoalLine := UiLabel("", 20.0, White)
        NewGoalBar := UiFill(Gold, 1.0)
        NewGoalBox := canvas:
            Slots := array:
                UiArea(UiFill(Gold, 1.0), 0.0, 0.0, 420.0, 136.0)
                UiArea(UiFill(MakeColorFromHex("0E1A4A"), 1.0), 4.0, 4.0, 412.0, 128.0)
                UiImage(UiPicture(LookArt(FinalKey), 132.0, 100.0), 10.0, 18.0, 132.0, 100.0)
                UiText(UiLabel("FINAL GOAL: LAST CAR", 21.0, Pale), 154.0, 32.0, 0.0)
                UiText(NewGoalLine, 154.0, 68.0, 0.0)
                UiArea(UiFill(MakeColorFromHex("2A3B7D"), 1.0), 154.0, 98.0, UiGoalBar, 14.0)
                UiFree(NewGoalBar, 0.0, 0.0, 154.0, 98.0, 0.0, 0.0)
        NewRim := UiFill(Gold, 1.0)
        NewTitle := text_block{DefaultText := CarText(""), DefaultTextSize := 42.0, DefaultTextColor := White, DefaultJustification := text_justification.Center, WrapWidth := UiToastWrap, DefaultShadowOffset := option{vector2{X := 0.0, Y := 3.0}}, DefaultShadowOpacity := 0.9}
        NewLine := text_block{DefaultText := CarText(""), DefaultTextSize := 28.0, DefaultTextColor := White, DefaultJustification := text_justification.Center, WrapWidth := UiToastWrap}
        NewStack := stack_box:
            Orientation := orientation.Vertical
            Slots := array:
                stack_box_slot{Widget := NewTitle, HorizontalAlignment := horizontal_alignment.Center}
                stack_box_slot{Widget := NewLine, HorizontalAlignment := horizontal_alignment.Center}
        NewToastBox := UiCard(NewRim, NewStack, 24.0, 12.0)

        NewBigRim := UiFill(Gold, 1.0)
        NewBigTitle := text_block{DefaultText := CarText(""), DefaultTextSize := 84.0, DefaultTextColor := Gold, DefaultJustification := text_justification.Center, DefaultShadowOffset := option{vector2{X := 0.0, Y := 5.0}}, DefaultShadowOpacity := 0.9}
        NewBigLine := text_block{DefaultText := CarText(""), DefaultTextSize := 36.0, DefaultTextColor := White, DefaultJustification := text_justification.Center, WrapWidth := 1000.0}
        NewBigStack := stack_box:
            Orientation := orientation.Vertical
            Slots := array:
                stack_box_slot{Widget := NewBigTitle, HorizontalAlignment := horizontal_alignment.Center}
                stack_box_slot{Widget := NewBigLine, HorizontalAlignment := horizontal_alignment.Center}
        NewBannerBox := UiCard(NewBigRim, NewBigStack, 48.0, 22.0)

        NewCarView := MakeNewCar()
        OldCarView := MakeOldCar()
        NewBoostRows := for (Number := 1..UiBoostMost):
            RowPanel := UiPicture(CarArt.Textures.T_boost_luck, UiBoostWide, UiBoostHigh)
            RowLabel := UiLabel("", 14.0, White)
            RowUpper := UiLabel("", 14.0, White)
            RowTime := UiLabel("", 20.0, Pale)
            RowHost := text_block{DefaultText := CarText(""), DefaultTextSize := 11.0, DefaultTextColor := White, DefaultOverflowPolicy := text_overflow_policy.Ellipsis}
            RowBar := UiFill(Pale, 1.0)
            RowBox := canvas:
                Slots := array:
                    UiArea(RowPanel, 0.0, 0.0, UiBoostWide, UiBoostHigh)
                    UiFree(RowBar, 0.0, 0.0, 72.0, 44.0, 0.0, 0.0)
                    UiText(RowLabel, 70.0, 23.0, 0.0)
                    UiText(RowUpper, 70.0, 17.0, 0.0)
                    UiText(RowTime, UiBoostWide - 18.0, 23.0, 1.0)
                    UiOnTop(UiArea(RowHost, 70.0, 26.0, 164.0, 16.0), 5)
            boost_row{Box := RowBox, Panel := RowPanel, Label := RowLabel, Upper := RowUpper, Time := RowTime, Host := RowHost, Bar := RowBar}
        NewBoostBox := canvas:
            Slots := for (Index -> Row : NewBoostRows):
                UiArea(Row.Box, 0.0, UiBoostStepY * Index, UiBoostWide, UiBoostHigh)
        NewMissCount := UiLabel("", 18.0, White)
        NewMissRows := for (Number := 1..UiMissRows):
            MissPicture := UiPicture(LookArt(0), 68.0, 51.0)
            MissName := UiLabel("", 17.0, White)
            MissRarity := UiLabel("", 14.0, White)
            MissLine := canvas:
                Slots := array:
                    UiTile(UiFill(MakeColorFromHex("14296B"), 1.0), 0.0, 0.0, 422.0, 50.0)
                    UiImage(MissPicture, 6.0, 0.0, 68.0, 51.0)
                    UiText(MissName, 84.0, 16.0, 0.0)
                    UiText(MissRarity, 84.0, 37.0, 0.0)
            miss_row{Box := MissLine, Picture := MissPicture, Name := MissName, Rarity := MissRarity}
        MissBack := array:
            UiArea(UiFill(Gold, 1.0), 0.0, 0.0, 442.0, UiMissHigh)
            UiTile(UiFill(MakeColorFromHex("0E1A4A"), 1.0), 4.0, 4.0, 434.0, UiMissHigh - 8.0)
            UiText(UiLabel("MISSING CARS", 21.0, Pale), 14.0, 23.0, 0.0)
            UiText(NewMissCount, 428.0, 23.0, 1.0)
        MissLines := for (Index -> Row : NewMissRows):
            UiImage(Row.Box, 10.0, 43.0 + UiMissStep * Index, 422.0, 51.0)
        NewMissBox := canvas{Slots := MissBack + MissLines}
        NewAmount := UiLabel("", 30.0, Pale)
        NewNote := UiLabel("", 20.0, White)
        NewRewardBox := canvas:
            Slots := array:
                UiArea(UiPicture(CarArt.Textures.T_hud_popup_reward, 552.0, 180.0), 0.0, 0.0, 552.0 * S, 180.0 * S)
                UiText(NewAmount, 166.0 * S, 110.0 * S, 0.0)
                UiText(NewNote, 516.0 * S, 48.0 * S, 1.0)

        NewRoot := canvas:
            Slots := array:
                UiPinned(NewMoneyBox, 0.0, 0.0, UiLeft, UiTop, 452.0 * S, 124.0 * S)
                UiPinned(NewIncomeBox, 0.0, 0.0, UiLeft, UiTop + 116.0 * S, 362.0 * S, 92.0 * S)
                UiPinned(NewLuckBox, 0.0, 0.0, UiLeft, UiTop + 200.0 * S, 282.0 * S, 92.0 * S)
                UiPinned(NewGoalBox, 0.0, 0.0, UiLeft, UiGoalTop, 420.0, UiGoalHigh)
                UiPinned(NewHintBox, 0.5, 1.0, -0.5 * HintW, -UiHintUp, HintW, HintH)
                BoostSlot(NewBoostBox)
                UiPinned(NewMissBox, 1.0, 0.0, -UiPopupRight - 442.0, UiPopupTop, 442.0, UiMissHigh)
                OldCarSlot(OldCarView.Box)
                RewardSlot(NewRewardBox)
        hud_view:
            Root := NewRoot
            ToastRoot := canvas{Slots := array{UiFree(NewToastBox, 0.5, 0.0, 0.0, UiTop, 0.5, 0.0), UiOnTop(UiFree(NewBannerBox, 0.5, 0.0, 0.0, 200.0, 0.5, 0.0), 5), UiPinned(NewCarView.Box, 0.5, 0.0, -0.5 * (552.0 * UiNewScale + 2.0 * UiNewEdge), UiNewTop, 552.0 * UiNewScale + 2.0 * UiNewEdge, 338.0 * UiNewScale + 2.0 * UiNewEdge)}}
            MoneyBox := NewMoneyBox
            IncomeBox := NewIncomeBox
            LuckBox := NewLuckBox
            HintBox := NewHintBox
            GoalBox := NewGoalBox
            GoalLine := NewGoalLine
            GoalBar := NewGoalBar
            ToastBox := NewToastBox
            BannerBox := NewBannerBox
            BannerRim := NewBigRim
            BannerTitle := NewBigTitle
            BannerLine := NewBigLine
            NewCar := NewCarView
            OldCar := OldCarView
            BoostBox := NewBoostBox
            BoostRows := NewBoostRows
            MissBox := NewMissBox
            MissCount := NewMissCount
            MissRows := NewMissRows
            RewardBox := NewRewardBox
            Cash := NewCash
            Income := NewIncome
            Luck := NewLuck
            Hint := NewHint
            ToastRim := NewRim
            ToastTitle := NewTitle
            ToastLine := NewLine
            RewardAmount := NewAmount
            RewardNote := NewNote

    # Rahmen wie bei der Durchsage zum Konvoi, darin die Karte NEW CAR!
    MakeNewCar():car_view =
        S := UiNewScale
        E := UiNewEdge
        W := 552.0 * S + 2.0 * E
        H := 338.0 * S + 2.0 * E
        NewRim := UiFill(Gold, 1.0)
        NewPanel := UiPicture(CarArt.Textures.T_hud_popup_car_common, 552.0, 338.0)
        NewPicture := UiPicture(CarArt.Textures.T_car_gulf_common, 218.0, 164.0)
        NewMake := UiLabel("", 23.0, Pale)
        NewModel := UiLabel("", 26.0, White)
        NewIncome := UiLabel("", 27.0, Green)
        NewBox := canvas:
            Slots := array:
                UiArea(UiFill(MakeColorFromHex("0B1A3C"), 1.0), 0.0, 0.0, W, H)
                UiTile(NewRim, 3.0, 3.0, W - 6.0, H - 6.0)
                UiImage(UiFill(MakeColorFromHex("14296B"), 1.0), 10.0, 10.0, W - 20.0, H - 20.0)
                UiBadge(NewPanel, E, E, 552.0 * S, 338.0 * S)
                UiOnTop(UiArea(NewPicture, E + 38.0 * S, E + 118.0 * S, 218.0 * S, 164.0 * S), 4)
                UiText(NewMake, E + 399.0 * S, E + 134.0 * S, 0.5)
                UiText(NewModel, E + 399.0 * S, E + 190.0 * S, 0.5)
                UiText(NewIncome, E + 399.0 * S, E + 256.0 * S, 0.5)
        car_view{Box := NewBox, Rim := NewRim, Panel := option{NewPanel}, Picture := NewPicture, Make := NewMake, Model := NewModel, Income := NewIncome}

    # 442 x 158, rechts wie bisher
    MakeOldCar():car_view =
        NewRim := UiFill(White, 1.0)
        NewPicture := UiPicture(CarArt.Textures.T_car_gulf_common, 160.0, 120.0)
        NewMake := UiLabel("", 20.0, White)
        NewModel := UiLabel("", 20.0, White)
        NewIncome := UiLabel("", 22.0, Green)
        NewBox := canvas:
            Slots := array:
                UiArea(UiFill(MakeColorFromHex("0B1A3C"), 1.0), 0.0, 0.0, 442.0, 158.0)
                UiTile(NewRim, 3.0, 3.0, 436.0, 152.0)
                UiImage(UiFill(MakeColorFromHex("14296B"), 1.0), 7.0, 7.0, 428.0, 144.0)
                UiBadge(NewPicture, 12.0, 19.0, 160.0, 120.0)
                UiText(UiLabel("YOU GOT", 18.0, Pale), 180.0, 30.0, 0.0)
                UiText(NewMake, 180.0, 62.0, 0.0)
                UiText(NewModel, 180.0, 95.0, 0.0)
                UiText(NewIncome, 180.0, 128.0, 0.0)
        car_view{Box := NewBox, Rim := NewRim, Panel := false, Picture := NewPicture, Make := NewMake, Model := NewModel, Income := NewIncome}

    # ------------------------------------------------------------------------ Album

    # Zeilen: Autos, Spalten: Seltenheiten. Counts = Anzahl ueber alle Stufen, Best = hoechste Stufe, -1 = nie gefunden.
    # Title endet mit "PARKED n"; die Ueberschrift und die Autonamen stehen schon im Bild.
    # Ist das Album schon offen, aendert sich nur, was anders ist: der Knopf unter dem Finger bleibt ausgewaehlt.
    OpenAlbum(Counts:[]int, Best:[]int, Title:string):void =
        if (not Racing?):
            if (Open := Album?):
                FillAlbum(Open, Counts, Best, Title)
            else if (UI := GetPlayerUI[Player]):
                S := UiAlbumScale
                MergeButton := UiButton(CarArt.Textures.T_btn_merge_all_normal, 432.0, 112.0)
                SellButton := UiButton(CarArt.Textures.T_btn_sell_parked_normal, 572.0, 112.0)
                CloseButton := UiButton(CarArt.Textures.T_btn_close_normal, 312.0, 112.0)
                New := MakeAlbum(MergeButton, SellButton, CloseButton)
                FillAlbum(New, Counts, Best, Title)
                MergeButton.Body.OnClick().Subscribe(OnMerge)
                SellButton.Body.OnClick().Subscribe(OnSell)
                CloseButton.Body.OnClick().Subscribe(OnClose)
                set Album = option{New}
                Arrange()
                UI.AddWidget(New.Root, player_ui_slot{ZOrder := 10, InputMode := ui_input_mode.All})
                UI.SetFocus(CloseButton.Body)

    CloseAlbum():void =
        if (Old := Album?):
            set Album = false
            if (UI := GetPlayerUI[Player]):
                UI.RemoveWidget(Old.Root)
            Arrange()

    MakeAlbum(MergeButton:car_button, SellButton:car_button, CloseButton:car_button):album_view =
        S := UiAlbumScale
        NewFound := UiLabel("", 30.0, Pale)
        NewParked := text_block{DefaultText := CarText(""), DefaultTextSize := 20.0, DefaultTextColor := White, DefaultJustification := text_justification.Center, DefaultShadowOffset := option{vector2{X := 0.0, Y := 3.0}}, DefaultShadowOpacity := 0.9}
        NewMusic := UiLabel(MusicText(), 20.0, White)
        MusicButton := UiTextButton(NewMusic)
        MusicButton.Body.OnClick().Subscribe(OnMusic)
        var AllSlots:[]canvas_slot = array:
            UiArea(UiPicture(CarArt.Textures.T_menu_collection, 1920.0, 1080.0), 0.0, 0.0, 1920.0 * S, 1080.0 * S)
            UiText(NewFound, 1745.0 * S, 78.0 * S, 0.5)
            UiText(NewParked, 1135.0 * S, 1006.0 * S, 0.5)
        var NewCells:[]album_cell = array{}
        for (Row -> Name : CarNames, Column -> Hex : RarityHex, Blank := UiTileArt()[Column * 4]):
            # Links die ersten fuenf Autos, rechts die anderen.
            X := (if (Row < 5) then 340.0 else 1268.0) + 121.0 * Column
            Y := 156.0 + 162.0 * (Mod[Row, 5] or 0)
            NewTile := UiPicture(Blank, 118.0, 138.0)
            NewPicture := texture_block{DefaultImage := LookArt(Row * 100 + Column * 10), DefaultDesiredSize := vector2{X := 90.0, Y := 68.0}}
            NewText := UiLabel("", 20.0, White)
            NewChip := overlay:
                Slots := array:
                    UiLayer(UiFill(MakeColorFromHex("14296B"), 1.0), 0.0)
                    overlay_slot{Widget := NewText, HorizontalAlignment := horizontal_alignment.Center, VerticalAlignment := vertical_alignment.Center, Padding := margin{Left := 6.0, Top := 0.0, Right := 6.0, Bottom := 0.0}}
            set NewCells += array{album_cell{Rarity := Column, Tile := NewTile, Picture := NewPicture, Chip := NewChip, ChipText := NewText}}
            set AllSlots += array:
                UiTile(NewTile, X * S, Y * S, 118.0 * S, 138.0 * S)
                UiImage(NewPicture, (X + 14.0) * S, (Y + 32.0) * S, 90.0 * S, 68.0 * S)
                UiFree(NewChip, 0.0, 0.0, (X + 114.0) * S, (Y + 134.0) * S, 1.0, 1.0)
        set AllSlots += array:
            UiPress(MergeButton.Body, 42.0 * S, 952.0 * S, 432.0 * S, 112.0 * S)
            UiPress(SellButton.Body, 482.0 * S, 952.0 * S, 572.0 * S, 112.0 * S)
            UiPress(MusicButton.Body, 1226.0 * S, 960.0 * S, 324.0 * S, 92.0 * S)
            UiPress(CloseButton.Body, 1566.0 * S, 952.0 * S, 312.0 * S, 112.0 * S)
        Page := canvas{Slots := AllSlots}
        album_view:
            Root := canvas{Slots := array{UiPinned(Page, 0.5, 0.5, -960.0 * S, UiAlbumTop, 1920.0 * S, 1080.0 * S)}}
            Found := NewFound
            Parked := NewParked
            Music := NewMusic
            Cells := NewCells

    FillAlbum(Page:album_view, Counts:[]int, Best:[]int, Title:string):void =
        var Known:int = 0
        for (Index -> Cell : Page.Cells, Count := Counts[Index], Level := Best[Index]):
            if (Level >= 0):
                set Known += 1
            if (Level <> Cell.Level, Image := UiTileArt()[Cell.Rarity * 4 + Level + 1]):
                set Cell.Level = Level
                Cell.Tile.SetImage(Image)
                UiShow(Cell.Picture, if (Level >= 0) then true else false)
            # Die Zahl steht nur da, wenn sie etwas sagt: mehrere Autos, oder schon gefunden und verkauft (x0).
            if (Count <> Cell.Count):
                set Cell.Count = Count
                Cell.ChipText.SetText(CarText("x{Count}"))
            UiShow(Cell.Chip, if (Level >= 0, Count <> 1) then true else false)
        Page.Found.SetText(CarText("{Known}/{Page.Cells.Length}"))
        # "PARKED 12" in zwei Zeilen
        if (Start := Title.Find['P'], Number := Title.Slice[Start + 7]):
            Page.Parked.SetText(CarText("PARKED\n{Number}"))

    # Beschriftung des Musikknopfs. Gemerkt, auch wenn das Album gerade zu ist.
    ShowMusic(On:logic):void =
        set MusicOn = On
        if (Page := Album?):
            Page.Music.SetText(CarText(MusicText()))

    MusicText():string = if (MusicOn?) then "MUSIC ON" else "MUSIC OFF"

    OnMusic(Message:widget_message):void = MusicPressed.Signal()
    OnMerge(Message:widget_message):void = MergePressed.Signal()
    OnSell(Message:widget_message):void = SellPressed.Signal()
    OnClose(Message:widget_message):void = CloseAlbum()
