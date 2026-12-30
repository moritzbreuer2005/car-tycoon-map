using { /Fortnite.com/UI }
using { /UnrealEngine.com/Temporary/UI }
using { /UnrealEngine.com/Temporary/SpatialMath }
using { /Verse.org/Assets }
using { /Verse.org/Colors }
using { /Verse.org/Input/UI }
using { /Verse.org/Simulation }

# ============================================================================
# Oranges Handy: ein Menue mit zehn Seiten. Zeigt nur an und meldet Knoepfe, rechnet nichts.
# Der Rahmen steht einmal, jede Seite entsteht beim ersten Besuch und wird danach nur ein- und ausgeblendet.
# Beim Schliessen verschwindet alles. Knoepfe werden nie ausgeblendet, nur dunkler, sonst verliert der Controller die Auswahl.
# Bilder: phone_out/T_phone_*.png (gemalt von phone_preview/make_art.py). Bausteine Ui... aus car_hud.verse.
# Vorschau: phone_preview/preview.py liest die Masse Ph... und prueft die Textbreiten.
# Alle Masse in Bildpunkten bei 1080p, von der linken oberen Ecke des Handys (1400 x 900). Passt so auch in 4:3.
# ============================================================================
phone_page := enum{Home, Cars, Collection, Upgrades, Rebirth, Rewards, Auto, Race, Odds, Settings}
phone_action := enum{BestCars, MergeAll, SellParked, BuyTruck, BuyTrack, BuySeats, BuyGarage, DoRebirth, ClaimGift, ToggleAuto, RaceBot, RacePlayer, ToggleMusic, ReplayIntro}

# Level: 0 normal, 1 Golden, 2 Diamond. Income fertig geschrieben, zum Beispiel "$215/s".
phone_car := struct:
    Car:int = 0
    Rarity:int = 0
    Level:int = 0
    Count:int = 0
    Driving:int = 0
    Income:string = ""

# Level nur die Zahl. Price: "$1.5K", "REBIRTH 2" oder "MAX".
phone_upgrade := struct:
    Level:string = ""
    Effect:string = ""
    Price:string = ""
    CanBuy:logic = false

phone_state := struct:
    Cash:string = ""
    Income:string = ""
    Luck:string = ""
    Found:int = 0
    ToLegendary:int = 0
    ToMythic:int = 0
    Slots:string = ""
    Parked:int = 0
    # Beste zuerst
    Cars:[]phone_car = array{}
    # Je 50, Auto * 5 + Seltenheit. Best: -1 nie gefunden, sonst hoechste Stufe
    Best:[]int = array{}
    Counts:[]int = array{}
    # Laster, Strecke, Tribuene, Garage
    Upgrades:[]phone_upgrade = array{}
    # Nummer des naechsten Rebirths. RebirthPrice ist leer, wenn alle geschafft sind
    RebirthNumber:int = 0
    RebirthPrice:string = ""
    RebirthShare:float = 0.0
    # Was weg ist, was bleibt, was es bringt
    RebirthLines:[]string = array{}
    Streak:int = 0
    GiftText:string = ""
    GiftReady:logic = false
    Auto:logic = false
    Music:logic = true
    RaceWins:int = 0
    RaceText:string = ""
    # Bei genau acht Zeilen: drei Serien, dann fuenf Seltenheiten
    Odds:[]string = array{}

PhW:float = 1400.0
PhH:float = 900.0
# Oberkante bei 150: darueber bleibt Platz fuer Meldungen
PhTop:float = 150.0
# Schriftgroessen, 20 sind etwa 27 Bildpunkte
PhSmall:float = 20.0
PhText:float = 24.0
PhBig:float = 30.0
PhHuge:float = 48.0
# Seite Autos
PhCarX:float = 72.0
PhCarY:float = 198.0
PhCarStepX:float = 212.0
PhCarStepY:float = 222.0
# Seite Sammlung
PhRowY:float = 200.0
PhRowStep:float = 108.0
PhRowSplit:float = 636.0
PhTileX:float = 210.0
PhTileStep:float = 82.0
# Seite Ausbau und Einstellungen
PhWideStep:float = 146.0
PhBarWidth:float = 1102.0

PhonePages()<transacts>:[]phone_page = array{phone_page.Home, phone_page.Cars, phone_page.Collection, phone_page.Upgrades, phone_page.Rebirth, phone_page.Rewards, phone_page.Auto, phone_page.Race, phone_page.Odds, phone_page.Settings}
PhoneNames:[]string = array{"HOME", "MY CARS", "COLLECTION", "UPGRADES", "REBIRTH", "REWARDS", "AUTO PULL", "RACE", "ODDS", "SETTINGS"}

PhoneApps()<transacts>:[]texture = array:
    CarArt.Textures.T_phone_app_home
    CarArt.Textures.T_phone_app_cars
    CarArt.Textures.T_phone_app_collection
    CarArt.Textures.T_phone_app_upgrades
    CarArt.Textures.T_phone_app_rebirth
    CarArt.Textures.T_phone_app_rewards
    CarArt.Textures.T_phone_app_auto
    CarArt.Textures.T_phone_app_race
    CarArt.Textures.T_phone_app_odds
    CarArt.Textures.T_phone_app_settings

PhoneTitles()<transacts>:[]texture = array:
    CarArt.Textures.T_phone_title_home
    CarArt.Textures.T_phone_title_cars
    CarArt.Textures.T_phone_title_collection
    CarArt.Textures.T_phone_title_upgrades
    CarArt.Textures.T_phone_title_rebirth
    CarArt.Textures.T_phone_title_rewards
    CarArt.Textures.T_phone_title_auto
    CarArt.Textures.T_phone_title_race
    CarArt.Textures.T_phone_title_odds
    CarArt.Textures.T_phone_title_settings

PhoneCards()<transacts>:[]texture = array:
    CarArt.Textures.T_phone_card_common
    CarArt.Textures.T_phone_card_rare
    CarArt.Textures.T_phone_card_epic
    CarArt.Textures.T_phone_card_legendary
    CarArt.Textures.T_phone_card_mythic

# ---------------------------------------------------------------------------- Bausteine

# Text, der nur geschrieben wird, wenn er sich aendert.
phone_text := class<unique>:
    Block:text_block
    var Shown:string = ""

    Write(New:string):void =
        if (New <> Shown):
            set Shown = New
            Block.SetText(CarText(New))

PhoneText(Size:float, Hex:string):phone_text = phone_text{Block := UiLabel("", Size, MakeColorFromHex(Hex))}

PhoneLabel(Text:string, Size:float, Hex:string):text_block = UiLabel(Text, Size, MakeColorFromHex(Hex))

# Bildknopf mit weissem Rahmen, sobald Maus oder Controller darauf ist. SetReady(false) macht ihn dunkler, er bleibt drueckbar.
phone_button := class<unique>:
    Picture:texture_block
    Glow:color_block
    Body:button
    var Ready:logic = true

    Wire():void =
        Body.HighlightEvent().Subscribe(OnBright)
        Body.UnhighlightEvent().Subscribe(OnCalm)

    OnBright(Message:widget_message):void = Glow.SetOpacity(1.0)
    OnCalm(Message:widget_message):void = Glow.SetOpacity(0.0)

    SetReady(On:logic):void =
        if (On <> Ready):
            set Ready = On
            Picture.SetTint(MakeColorFromHex(if (On?) then "FFFFFF" else "7A86A8"))

PhoneButton(Image:texture, W:float, H:float):phone_button =
    NewPicture := UiPicture(Image, W, H)
    NewGlow := UiFill(MakeColorFromHex("FFFFFF"), 0.0)
    NewBody := button:
        Slot := button_slot:
            Widget := overlay{Slots := array{UiLayer(NewGlow, 0.0), UiLayer(NewPicture, 5.0)}}
            HorizontalAlignment := horizontal_alignment.Fill
            VerticalAlignment := vertical_alignment.Fill
            Padding := margin{Left := 0.0, Top := 0.0, Right := 0.0, Bottom := 0.0}
    New := phone_button{Picture := NewPicture, Glow := NewGlow, Body := NewBody}
    New.Wire()
    New

# X, Y, W, H gelten fuer das Bild; der Rahmen steht 5 ueber.
PhoneSpot(Item:phone_button, X:float, Y:float, W:float, H:float):canvas_slot = UiArea(Item.Body, X - 5.0, Y - 5.0, W + 10.0, H + 10.0)

# Kleines farbiges Schild mit Text, so breit wie der Text.
phone_chip := class<unique>:
    Box:overlay
    Fill:color_block
    Label:phone_text

PhoneChip(Hex:string):phone_chip =
    NewFill := UiFill(MakeColorFromHex(Hex), 1.0)
    NewLabel := PhoneText(PhSmall, "FFFFFF")
    NewBox := overlay:
        Slots := array:
            UiLayer(NewFill, 0.0)
            overlay_slot{Widget := NewLabel.Block, HorizontalAlignment := horizontal_alignment.Center, VerticalAlignment := vertical_alignment.Center, Padding := margin{Left := 7.0, Top := 0.0, Right := 7.0, Bottom := 0.0}}
    phone_chip{Box := NewBox, Fill := NewFill, Label := NewLabel}

phone_tap := class:
    Phone:car_phone
    Action:phone_action
    OnPress(Message:widget_message):void = Phone.Pressed.Signal(Action)

phone_go := class:
    Phone:car_phone
    Index:int
    OnPress(Message:widget_message):void = Phone.ShowPage(Index, true)

# ---------------------------------------------------------------------------- Seiten

phone_view := class<abstract>:
    Root:canvas
    # Schreibt nur, was sich geaendert hat.
    Fill(State:phone_state):void

phone_home := class(phone_view):
    # Geld, Einkommen, Glueck, gefunden, Zuege bis Legendary und Mythic
    Values:[]phone_text

    Fill<override>(State:phone_state):void =
        All := CarNames.Length * RarityNames.Length
        Lines := array{State.Cash, State.Income, State.Luck, "{State.Found}/{All}", "{State.ToLegendary} PULLS", "{State.ToMythic} PULLS"}
        for (Index -> Value : Values, Line := Lines[Index]):
            Value.Write(Line)

phone_card := class<unique>:
    Box:canvas
    Panel:texture_block
    Picture:texture_block
    Golden:texture_block
    Diamond:texture_block
    Status:phone_chip
    Amount:phone_chip
    Name:phone_text
    Income:phone_text
    var Car:int = -1
    var Rarity:int = -1
    var Level:int = 0
    var Moving:logic = true
    var Several:logic = true
    var Used:logic = true

phone_cars := class(phone_view):
    Cards:[]phone_card
    OnRoad:phone_text
    Parked:phone_text
    PageText:phone_text
    Earlier:phone_button
    Later:phone_button
    var Sheet:int = 0
    var Latest:phone_state = phone_state{}

    Sheets()<transacts>:int = Max(1, Ceil(Latest.Cars.Length / Max(1, Cards.Length)) or 1)

    OnBack(Message:widget_message):void = Turn(-1)
    OnForth(Message:widget_message):void = Turn(1)

    # Hinter der letzten Seite kommt wieder die erste.
    Turn(Step:int):void =
        set Sheet = Mod[Sheet + Step, Sheets()] or 0
        Fill(Latest)

    Fill<override>(State:phone_state):void =
        set Latest = State
        Final := Sheets() - 1
        set Sheet = Max(0, Min(Sheet, Final))
        OnRoad.Write("DRIVING {State.Slots}")
        Parked.Write("PARKED {State.Parked}")
        PageText.Write("{Sheet + 1}/{Final + 1}")
        More := if (Final > 0) then true else false
        Earlier.SetReady(More)
        Later.SetReady(More)
        for (Index -> Card : Cards):
            if (Car := State.Cars[Sheet * Cards.Length + Index]):
                ShowCard(Card, Car)
            else if (Card.Used?):
                set Card.Used = false
                UiShow(Card.Box, false)

    ShowCard(Card:phone_card, New:phone_car):void =
        if (not Card.Used?):
            set Card.Used = true
            UiShow(Card.Box, true)
        if (New.Car <> Card.Car, Image := UiCarArt()[New.Car], Name := CarNames[New.Car]):
            set Card.Car = New.Car
            Card.Picture.SetImage(Image)
            # Nur das Modell, die Marke passt nicht in lesbarer Groesse
            Card.Name.Write(PhoneModel(Name))
        if (New.Rarity <> Card.Rarity, Panel := PhoneCards()[New.Rarity], Hex := RarityHex[New.Rarity]):
            set Card.Rarity = New.Rarity
            Card.Panel.SetImage(Panel)
            Card.Picture.SetTint(MakeColorFromHex(Hex))
        if (New.Level <> Card.Level):
            set Card.Level = New.Level
            UiShow(Card.Golden, if (New.Level = 1) then true else false)
            UiShow(Card.Diamond, if (New.Level = 2) then true else false)
        Card.Income.Write(New.Income)
        Moves := if (New.Driving > 0) then true else false
        if (Moves <> Card.Moving):
            set Card.Moving = Moves
            Card.Status.Fill.SetColor(MakeColorFromHex(if (Moves?) then "149345" else "5A6B8F"))
        # Faehrt nur ein Teil gleicher Autos, steht die Zahl dabei.
        Card.Status.Label.Write(if (New.Driving <= 0) then "PARKED" else if (New.Driving < New.Count) then "{New.Driving} DRIVE" else "DRIVES")
        Many := if (New.Count > 1) then true else false
        if (Many <> Card.Several):
            set Card.Several = Many
            UiShow(Card.Amount.Box, Many)
        Card.Amount.Label.Write("x{New.Count}")

phone_cell := class<unique>:
    Rarity:int
    Tile:texture_block
    Picture:texture_block
    Chip:phone_chip
    var Level:int = -1
    var Count:int = 1

phone_collection := class(phone_view):
    Found:phone_text
    Cells:[]phone_cell

    Fill<override>(State:phone_state):void =
        Found.Write("FOUND {State.Found}/{Cells.Length}")
        for (Index -> Cell : Cells, Level := State.Best[Index], Count := State.Counts[Index]):
            if (Level <> Cell.Level or Count <> Cell.Count):
                if (Level <> Cell.Level, Image := UiTileArt()[Cell.Rarity * 4 + Level + 1]):
                    Cell.Tile.SetImage(Image)
                    UiShow(Cell.Picture, if (Level >= 0) then true else false)
                set Cell.Level = Level
                set Cell.Count = Count
                Cell.Chip.Label.Write("x{Count}")
                UiShow(Cell.Chip.Box, if (Level >= 0, Count <> 1) then true else false)

phone_offer := class<unique>:
    Level:phone_text
    Effect:phone_text
    Price:phone_text
    Buy:phone_button

phone_upgrades := class(phone_view):
    Offers:[]phone_offer

    Fill<override>(State:phone_state):void =
        for (Index -> Offer : Offers, New := State.Upgrades[Index]):
            Offer.Level.Write("LEVEL {New.Level}")
            Offer.Effect.Write(New.Effect)
            Offer.Price.Write(New.Price)
            Offer.Buy.SetReady(New.CanBuy)

phone_rebirth := class(phone_view):
    Title:phone_text
    Bar:color_block
    Price:phone_text
    Lines:[]phone_text
    Start:phone_button
    var Share:float = -1.0

    Fill<override>(State:phone_state):void =
        Open := if (State.RebirthPrice = "") then false else true
        Title.Write(if (Open?) then "REBIRTH {State.RebirthNumber}" else "ALL REBIRTHS DONE")
        Price.Write(if (Open?) then "{State.Cash} / {State.RebirthPrice}" else "YOU DID IT!")
        NewShare := Max(0.0, Min(1.0, if (Open?) then State.RebirthShare else 1.0))
        if (NewShare <> Share):
            set Share = NewShare
            Bar.SetDesiredSize(vector2{X := PhBarWidth * NewShare, Y := 46.0})
        for (Index -> Line : Lines):
            Line.Write(State.RebirthLines[Index] or "")
        Start.SetReady(if (Open?, NewShare >= 1.0) then true else false)

phone_rewards := class(phone_view):
    Day:phone_text
    Time:phone_text
    Claim:phone_button

    Fill<override>(State:phone_state):void =
        Day.Write("DAY {State.Streak}")
        Time.Write(State.GiftText)
        Claim.SetReady(State.GiftReady)

# Knopf mit den Bildern ON und OFF.
phone_switch := class<unique>:
    Button:phone_button
    var Shown:logic = false

    Turn(On:logic):void =
        if (On <> Shown):
            set Shown = On
            Button.Picture.SetImage(if (On?) then CarArt.Textures.T_phone_btn_on else CarArt.Textures.T_phone_btn_off)

phone_auto := class(phone_view):
    Switch:phone_switch
    # Oeffnen und auf die Strecke stellen gibt es erst nach dem ersten Rebirth.
    Locks:[]texture_block
    Checks:[]texture_block
    Note:phone_text
    var Unlocked:logic = false

    Fill<override>(State:phone_state):void =
        Switch.Turn(State.Auto)
        Later := if (State.RebirthNumber > 1) then true else false
        Note.Write(if (Later?) then "EVERYTHING IS UNLOCKED" else "3 AND 4 START AFTER REBIRTH 1")
        if (Later <> Unlocked):
            set Unlocked = Later
            for (Lock : Locks):
                UiShow(Lock, if (Later?) then false else true)
            for (Check : Checks):
                UiShow(Check, Later)

phone_race := class(phone_view):
    Wins:phone_text
    Status:phone_text

    Fill<override>(State:phone_state):void =
        Wins.Write("YOUR WINS: {State.RaceWins}")
        Status.Write(State.RaceText)

# Leere Felder verschwinden.
phone_line := class<unique>:
    Panel:texture_block
    Label:phone_text
    var Full:logic = true

    Write(New:string):void =
        Label.Write(New)
        NowFull := if (New = "") then false else true
        if (NowFull <> Full):
            set Full = NowFull
            UiShow(Panel, NowFull)

phone_odds := class(phone_view):
    Lines:[]phone_line
    Luck:phone_text
    LuckBox:canvas
    Legendary:phone_text
    Mythic:phone_text
    var Sorted:logic = false

    Fill<override>(State:phone_state):void =
        # Acht Zeilen: Serien links, Seltenheiten in ihrer Farbe daneben, rechts das Glueck. Sonst einfach der Reihe nach.
        Eight := if (State.Odds.Length = 8) then true else false
        if (Eight <> Sorted):
            set Sorted = Eight
            UiShow(LuckBox, Eight)
            for (Rarity -> Hex : RarityHex, Line := Lines[5 + Rarity]):
                Line.Label.Block.SetTextColor(MakeColorFromHex(if (Eight?) then PhoneTone(Hex) else "FFFFFF"))
        for (Index -> Line : Lines):
            Source := if (not Eight?) then Index else if (Index < 3) then Index else if (Index < 5) then -1 else Index - 2
            Line.Write(State.Odds[Source] or "")
        Luck.Write(State.Luck)
        Legendary.Write("LEGENDARY FOR SURE IN {State.ToLegendary}")
        Mythic.Write("MYTHIC FOR SURE IN {State.ToMythic}")

phone_settings := class(phone_view):
    Switch:phone_switch
    Fill<override>(State:phone_state):void = Switch.Turn(State.Music)

# "Porsh Carreirra" -> "Carreirra"
PhoneModel(Name:string)<transacts>:string =
    if (Space := Name.Find[' '], Model := Name.Slice[Space + 1]) then Model else Name

PhoneMake(Name:string)<transacts>:string =
    if (Space := Name.Find[' '], Make := Name.Slice[0, Space]) then Make else Name

# Lila und Rot sind auf Dunkelblau schlecht zu lesen, deshalb heller.
PhoneTone(Hex:string)<transacts>:string =
    if (Hex = "A349FF") then "D3A6FF" else if (Hex = "FF3B3B") then "FF9A9A" else if (Hex = "3FA9FF") then "8FCBFF" else Hex

# ---------------------------------------------------------------------------- Rahmen

phone_shell := class:
    Root:canvas
    # Hier liegen die Seiten
    Stage:canvas
    Title:texture_block
    Cash:phone_text
    Income:phone_text
    Luck:phone_text
    Tabs:[]phone_button
    Marks:[]texture_block

car_phone := class<unique>:
    Player:player
    Pressed:event(phone_action) = event(phone_action){}
    Closed:event() = event(){}

    var Shell:?phone_shell = false
    var Views:[int]phone_view = map{}
    var At:int = 0
    var Latest:phone_state = phone_state{}

    IsOpen()<transacts>:logic = if (Shell?) then true else false

    Open(State:phone_state):void = OpenAt(phone_page.Home, State)

    # Ist das Handy schon offen, blaettert es nur zu der Seite.
    OpenAt(Page:phone_page, State:phone_state):void =
        set Latest = State
        var Index:int = 0
        for (Number -> Known : PhonePages(), Known = Page):
            set Index = Number
        if (IsOpen()?):
            ShowPage(Index, false)
            FillShell()
        else if (UI := GetPlayerUI[Player]):
            First := MakeView(Index)
            set Views = map{Index => First}
            set At = Index
            New := MakeShell(First.Root, Index)
            set Shell = option{New}
            FillShell()
            First.Fill(State)
            UI.AddWidget(New.Root, player_ui_slot{ZOrder := 12, InputMode := ui_input_mode.All})
            FocusTab(Index)

    # Schreibt nur geaenderte Texte und Bilder der sichtbaren Seite. Bei geschlossenem Handy ohne Wirkung.
    Refresh(State:phone_state):void =
        if (IsOpen()?):
            set Latest = State
            FillShell()
            if (View := Views[At]):
                View.Fill(State)

    # Geht auch, wenn der Spieler schon weg ist.
    Close():void =
        if (Old := Shell?):
            set Shell = false
            set Views = map{}
            set Latest = phone_state{}
            if (UI := GetPlayerUI[Player]):
                UI.RemoveWidget(Old.Root)
            Closed.Signal()

    # Focus: noetig, wenn der gedrueckte Knopf mit seiner Seite verschwindet.
    ShowPage(Index:int, Focus:logic):void =
        if (Frame := Shell?):
            if (Index <> At, Title := PhoneTitles()[Index]):
                if (Old := Views[At]):
                    UiShow(Old.Root, false)
                if (Mark := Frame.Marks[At]):
                    UiShow(Mark, false)
                if (Mark := Frame.Marks[Index]):
                    UiShow(Mark, true)
                set At = Index
                Frame.Title.SetImage(Title)
                if (Known := Views[Index]):
                    UiShow(Known.Root, true)
                else:
                    New := MakeView(Index)
                    if (set Views[Index] = New) {}
                    Frame.Stage.AddWidget(UiArea(New.Root, 0.0, 0.0, PhW, PhH))
            if (View := Views[Index]):
                View.Fill(Latest)
            if (Focus?):
                FocusTab(Index)

    FocusTab(Index:int):void =
        if (Frame := Shell?, Tab := Frame.Tabs[Index], UI := GetPlayerUI[Player]):
            UI.SetFocus(Tab.Body)

    FillShell():void =
        if (Frame := Shell?):
            Frame.Cash.Write(Latest.Cash)
            Frame.Income.Write("+{Latest.Income}")
            Frame.Luck.Write(Latest.Luck)

    OnClose(Message:widget_message):void = Close()
    OnBack(Message:widget_message):void = ShowPage(Mod[At - 1, PhoneNames.Length] or 0, false)
    OnForth(Message:widget_message):void = ShowPage(Mod[At + 1, PhoneNames.Length] or 0, false)

    Tap(Item:phone_button, Action:phone_action):void =
        Handler := phone_tap{Phone := Self, Action := Action}
        Item.Body.OnClick().Subscribe(Handler.OnPress)

    Go(Item:phone_button, Index:int):void =
        Handler := phone_go{Phone := Self, Index := Index}
        Item.Body.OnClick().Subscribe(Handler.OnPress)

    MakeShell(First:canvas, Index:int):phone_shell =
        NewTitle := UiPicture(PhoneTitles()[Index] or CarArt.Textures.T_phone_title_home, 440.0, 96.0)
        NewCash := PhoneText(PhBig, "FFFFFF")
        NewIncome := PhoneText(PhSmall, "6BE58A")
        NewLuck := PhoneText(PhText, "FFE47A")
        NewStage := canvas{Slots := array{UiArea(First, 0.0, 0.0, PhW, PhH)}}
        BackButton := PhoneButton(CarArt.Textures.T_phone_prev, 96.0, 96.0)
        ForthButton := PhoneButton(CarArt.Textures.T_phone_next, 96.0, 96.0)
        CloseButton := PhoneButton(CarArt.Textures.T_phone_close, 96.0, 96.0)
        # Zusaetzlich Q und E, LB und RB, Escape
        set BackButton.Body.TriggeringInputAction = option{PreviousTab}
        set ForthButton.Body.TriggeringInputAction = option{NextTab}
        set CloseButton.Body.TriggeringInputAction = option{Back}
        BackButton.Body.OnClick().Subscribe(OnBack)
        ForthButton.Body.OnClick().Subscribe(OnForth)
        CloseButton.Body.OnClick().Subscribe(OnClose)
        var AllSlots:[]canvas_slot = array:
            UiArea(UiPicture(CarArt.Textures.T_phone_frame, PhW, PhH), 0.0, 0.0, PhW, PhH)
            PhoneSpot(BackButton, 72.0, 52.0, 96.0, 96.0)
            UiArea(NewTitle, 180.0, 52.0, 440.0, 96.0)
            PhoneSpot(ForthButton, 630.0, 52.0, 96.0, 96.0)
            UiText(NewCash.Block, 826.0, 82.0, 0.0)
            UiText(NewIncome.Block, 826.0, 121.0, 0.0)
            UiText(NewLuck.Block, 1094.0, 100.0, 0.0)
            PhoneSpot(CloseButton, 1236.0, 52.0, 96.0, 96.0)
            UiArea(NewStage, 0.0, 0.0, PhW, PhH)
        var NewTabs:[]phone_button = array{}
        var NewMarks:[]texture_block = array{}
        for (Number -> Image : PhoneApps()):
            X := 74.0 + 128.6 * Number
            Mark := UiPicture(CarArt.Textures.T_phone_tab_on, 110.0, 110.0)
            UiShow(Mark, if (Number = Index) then true else false)
            Tab := PhoneButton(Image, 90.0, 90.0)
            Go(Tab, Number)
            set NewMarks += array{Mark}
            set NewTabs += array{Tab}
            set AllSlots += array:
                UiArea(Mark, X - 5.0, 748.0, 110.0, 110.0)
                PhoneSpot(Tab, X + 5.0, 758.0, 90.0, 90.0)
        Body := canvas{Slots := AllSlots}
        # Ein Klick neben das Handy schliesst es auch.
        Outside := button:
            Slot := button_slot:
                Widget := UiFill(MakeColorFromHex("0B1A3C"), 0.35)
                HorizontalAlignment := horizontal_alignment.Fill
                VerticalAlignment := vertical_alignment.Fill
                Padding := margin{Left := 0.0, Top := 0.0, Right := 0.0, Bottom := 0.0}
        Outside.OnClick().Subscribe(OnClose)
        Everywhere := canvas_slot:
            Anchors := anchors{Minimum := vector2{X := 0.0, Y := 0.0}, Maximum := vector2{X := 1.0, Y := 1.0}}
            Offsets := margin{Left := 0.0, Top := 0.0, Right := 0.0, Bottom := 0.0}
            Alignment := vector2{X := 0.0, Y := 0.0}
            SizeToContent := false
            Widget := Outside
        phone_shell:
            Root := canvas{Slots := array{Everywhere, UiPinned(Body, 0.5, 0.0, -0.5 * PhW, PhTop, PhW, PhH)}}
            Stage := NewStage
            Title := NewTitle
            Cash := NewCash
            Income := NewIncome
            Luck := NewLuck
            Tabs := NewTabs
            Marks := NewMarks

    MakeView(Index:int):phone_view =
        case (Index):
            1 => MakeCars()
            2 => MakeCollection()
            3 => MakeUpgrades()
            4 => MakeRebirth()
            5 => MakeRewards()
            6 => MakeAuto()
            7 => MakeRace()
            8 => MakeOdds()
            9 => MakeSettings()
            _ => MakeHome()

    MakeHome():phone_view =
        var Slots:[]canvas_slot = array{UiArea(UiPicture(CarArt.Textures.T_phone_stats, 612.0, 580.0), 724.0, 160.0, 612.0, 580.0)}
        for (Index -> Image : PhoneApps(), Index > 0, Name := PhoneNames[Index], Column := Mod[Index - 1, 3], Row := Quotient[Index - 1, 3]):
            X := 178.0 + 212.0 * Column
            Y := 162.0 + 194.0 * Row
            App := PhoneButton(Image, 140.0, 140.0)
            Go(App, Index)
            set Slots += array:
                PhoneSpot(App, X - 70.0, Y, 140.0, 140.0)
                UiText(PhoneLabel(Name, PhSmall, "FFFFFF"), X, Y + 162.0, 0.5)
        NewValues := for (Row := 0..5):
            Value := PhoneText(PhText, if (Row = 1) then "6BE58A" else if (Row = 2) then "FFE47A" else "FFFFFF")
            set Slots += array{UiText(Value.Block, 1300.0, 224.0 + 91.0 * Row, 1.0)}
            Value
        phone_home{Root := canvas{Slots := Slots}, Values := NewValues}

    MakeCars():phone_view =
        NewTrack := PhoneText(PhText, "6BE58A")
        NewParked := PhoneText(PhText, "FFFFFF")
        NewPage := PhoneText(PhText, "FFFFFF")
        BestButton := PhoneButton(CarArt.Textures.T_phone_btn_best, 364.0, 92.0)
        MergeButton := PhoneButton(CarArt.Textures.T_phone_btn_merge, 274.0, 92.0)
        SellButton := PhoneButton(CarArt.Textures.T_phone_btn_sell, 304.0, 92.0)
        BackButton := PhoneButton(CarArt.Textures.T_phone_prev, 92.0, 92.0)
        ForthButton := PhoneButton(CarArt.Textures.T_phone_next, 92.0, 92.0)
        # Zusaetzlich Z und C, LT und RT
        set BackButton.Body.TriggeringInputAction = option{PreviousPage}
        set ForthButton.Body.TriggeringInputAction = option{NextPage}
        Tap(BestButton, phone_action.BestCars)
        Tap(MergeButton, phone_action.MergeAll)
        Tap(SellButton, phone_action.SellParked)
        var Slots:[]canvas_slot = array:
            UiText(NewTrack.Block, 84.0, 177.0, 0.0)
            UiText(NewParked.Block, 704.0, 177.0, 0.5)
            UiText(PhoneLabel("BEST FIRST", PhSmall, "FFE47A"), 1328.0, 177.0, 1.0)
            PhoneSpot(BestButton, 72.0, 645.0, 364.0, 92.0)
            PhoneSpot(MergeButton, 446.0, 645.0, 274.0, 92.0)
            PhoneSpot(SellButton, 730.0, 645.0, 304.0, 92.0)
            PhoneSpot(BackButton, 1050.0, 645.0, 92.0, 92.0)
            UiText(NewPage.Block, 1193.0, 689.0, 0.5)
            PhoneSpot(ForthButton, 1244.0, 645.0, 92.0, 92.0)
        NewCards := for (Index := 0..11, Column := Mod[Index, 6], Row := Quotient[Index, 6]):
            Card := MakeCard()
            set Slots += array{UiArea(Card.Box, PhCarX + PhCarStepX * Column, PhCarY + PhCarStepY * Row, 204.0, 216.0)}
            Card
        New := phone_cars{Root := canvas{Slots := Slots}, Cards := NewCards, OnRoad := NewTrack, Parked := NewParked, PageText := NewPage, Earlier := BackButton, Later := ForthButton}
        BackButton.Body.OnClick().Subscribe(New.OnBack)
        ForthButton.Body.OnClick().Subscribe(New.OnForth)
        New

    MakeCard():phone_card =
        NewPanel := UiPicture(CarArt.Textures.T_phone_card_common, 204.0, 216.0)
        NewPicture := UiPicture(CarArt.Textures.T_car_gulf_common, 136.0, 102.0)
        NewGolden := UiPicture(CarArt.Textures.T_phone_badge_golden, 40.0, 40.0)
        NewDiamond := UiPicture(CarArt.Textures.T_phone_badge_diamond, 40.0, 40.0)
        UiShow(NewGolden, false)
        UiShow(NewDiamond, false)
        NewStatus := PhoneChip("149345")
        NewAmount := PhoneChip("14296B")
        NewName := PhoneText(PhSmall, "FFFFFF")
        NewIncome := PhoneText(PhSmall, "6BE58A")
        NewBox := canvas:
            Slots := array:
                UiArea(NewPanel, 0.0, 0.0, 204.0, 216.0)
                UiArea(NewPicture, 24.0, 28.0, 136.0, 102.0)
                UiArea(NewGolden, 6.0, 46.0, 40.0, 40.0)
                UiArea(NewDiamond, 6.0, 46.0, 40.0, 40.0)
                UiFree(NewStatus.Box, 0.0, 0.0, 192.0, 12.0, 1.0, 0.0)
                UiFree(NewAmount.Box, 0.0, 0.0, 192.0, 126.0, 1.0, 1.0)
                UiText(NewName.Block, 102.0, 147.0, 0.5)
                UiText(NewIncome.Block, 102.0, 183.0, 0.5)
        phone_card{Box := NewBox, Panel := NewPanel, Picture := NewPicture, Golden := NewGolden, Diamond := NewDiamond, Status := NewStatus, Amount := NewAmount, Name := NewName, Income := NewIncome}

    MakeCollection():phone_view =
        NewFound := PhoneText(PhText, "FFE47A")
        var Slots:[]canvas_slot = array:
            UiText(NewFound.Block, 84.0, 177.0, 0.0)
            UiText(PhoneLabel("x2 = HOW MANY YOU OWN NOW", PhSmall, "FFFFFF"), 1328.0, 177.0, 1.0)
        var NewCells:[]phone_cell = array{}
        for (Car -> Name : CarNames, Image := UiCarArt()[Car], Column := Quotient[Car, 5], Row := Mod[Car, 5]):
            X := 72.0 + PhRowSplit * Column
            Y := PhRowY + PhRowStep * Row
            set Slots += array:
                UiArea(UiPicture(CarArt.Textures.T_phone_row, 628.0, 104.0), X, Y, 628.0, 104.0)
                UiText(PhoneLabel(PhoneMake(Name), PhSmall, "FFE47A"), X + 20.0, Y + 34.0, 0.0)
                UiText(PhoneLabel(PhoneModel(Name), PhSmall, "FFFFFF"), X + 20.0, Y + 70.0, 0.0)
            for (Rarity -> Hex : RarityHex, Blank := UiTileArt()[Rarity * 4]):
                TileX := X + PhTileX + PhTileStep * Rarity
                NewTile := UiPicture(Blank, 79.0, 92.0)
                NewPicture := UiPicture(Image, 63.0, 47.0)
                NewPicture.SetTint(MakeColorFromHex(Hex))
                UiShow(NewPicture, false)
                NewChip := PhoneChip("14296B")
                UiShow(NewChip.Box, false)
                set NewCells += array{phone_cell{Rarity := Rarity, Tile := NewTile, Picture := NewPicture, Chip := NewChip}}
                set Slots += array:
                    UiArea(NewTile, TileX, Y + 6.0, 79.0, 92.0)
                    UiArea(NewPicture, TileX + 8.0, Y + 24.0, 63.0, 47.0)
                    UiFree(NewChip.Box, 0.0, 0.0, TileX + 77.0, Y + 96.0, 1.0, 1.0)
        phone_collection{Root := canvas{Slots := Slots}, Found := NewFound, Cells := NewCells}

    # Breite Zeile mit Symbol und Ueberschrift, Zeile 0 bis 3
    WideRow(Row:int, Icon:texture, Title:string):[]canvas_slot =
        Y := 160.0 + PhWideStep * Row
        array:
            UiArea(UiPicture(CarArt.Textures.T_phone_wide, 1264.0, 140.0), 72.0, Y, 1264.0, 140.0)
            UiArea(UiPicture(Icon, 108.0, 108.0), 92.0, Y + 16.0, 108.0, 108.0)
            UiText(PhoneLabel(Title, PhBig, "FFFFFF"), 222.0, Y + 46.0, 0.0)

    MakeUpgrades():phone_view =
        var Slots:[]canvas_slot = array{}
        Icons := array{CarArt.Textures.T_phone_ic_truck, CarArt.Textures.T_phone_ic_track, CarArt.Textures.T_phone_ic_seats, CarArt.Textures.T_phone_ic_garage}
        Titles := array{"TRUCK LUCK", "BIGGER TRACK", "BETTER SEATS", "GARAGE"}
        Actions := array{phone_action.BuyTruck, phone_action.BuyTrack, phone_action.BuySeats, phone_action.BuyGarage}
        NewOffers := for (Row -> Title : Titles, Icon := Icons[Row], Action := Actions[Row]):
            Y := 160.0 + PhWideStep * Row
            NewLevel := PhoneText(PhText, "FFE47A")
            NewEffect := PhoneText(PhText, "BFD0F5")
            NewPrice := PhoneText(PhBig, "FFFFFF")
            BuyButton := PhoneButton(CarArt.Textures.T_phone_btn_buy, 208.0, 104.0)
            Tap(BuyButton, Action)
            set Slots += WideRow(Row, Icon, Title) + array:
                UiText(NewEffect.Block, 222.0, Y + 97.0, 0.0)
                UiText(NewLevel.Block, 1080.0, Y + 46.0, 1.0)
                UiText(NewPrice.Block, 1080.0, Y + 97.0, 1.0)
                PhoneSpot(BuyButton, 1108.0, Y + 19.0, 208.0, 104.0)
            phone_offer{Level := NewLevel, Effect := NewEffect, Price := NewPrice, Buy := BuyButton}
        phone_upgrades{Root := canvas{Slots := Slots}, Offers := NewOffers}

    MakeRebirth():phone_view =
        NewTitle := PhoneText(PhHuge, "FFCF4A")
        NewBar := UiFill(MakeColorFromHex("149345"), 1.0)
        NewPrice := PhoneText(PhText, "FFFFFF")
        StartButton := PhoneButton(CarArt.Textures.T_phone_btn_rebirth, 420.0, 112.0)
        Tap(StartButton, phone_action.DoRebirth)
        var Slots:[]canvas_slot = array:
            UiText(NewTitle.Block, 704.0, 198.0, 0.5)
            UiArea(UiPicture(CarArt.Textures.T_phone_bar, 1120.0, 64.0), 144.0, 240.0, 1120.0, 64.0)
            UiFree(NewBar, 0.0, 0.0, 153.0, 249.0, 0.0, 0.0)
            UiText(NewPrice.Block, 704.0, 271.0, 0.5)
            PhoneSpot(StartButton, 494.0, 624.0, 420.0, 112.0)
        NewLines := for (Row -> Icon : array{CarArt.Textures.T_phone_ic_cross, CarArt.Textures.T_phone_ic_check, CarArt.Textures.T_phone_ic_star}):
            Y := 322.0 + 98.0 * Row
            Line := PhoneText(PhBig, "FFFFFF")
            set Slots += array:
                UiArea(UiPicture(CarArt.Textures.T_phone_wide, 1120.0, 92.0), 144.0, Y, 1120.0, 92.0)
                UiArea(UiPicture(Icon, 64.0, 64.0), 170.0, Y + 14.0, 64.0, 64.0)
                UiText(Line.Block, 262.0, Y + 45.0, 0.0)
            Line
        phone_rebirth{Root := canvas{Slots := Slots}, Title := NewTitle, Bar := NewBar, Price := NewPrice, Lines := NewLines, Start := StartButton}

    # Zwei grosse Karten nebeneinander: Symbol und Ueberschrift. Side 0 links, 1 rechts; Mitte bei 384 und 1024.
    BigCard(Side:int, Icon:texture, Title:string):[]canvas_slot =
        X := 72.0 + 640.0 * Side
        array:
            UiArea(UiPicture(CarArt.Textures.T_phone_card, 624.0, 580.0), X, 160.0, 624.0, 580.0)
            UiArea(UiPicture(Icon, 132.0, 132.0), X + 246.0, 178.0, 132.0, 132.0)
            UiText(PhoneLabel(Title, PhBig, "FFE47A"), X + 312.0, 338.0, 0.5)

    MakeRewards():phone_view =
        NewDay := PhoneText(PhHuge, "FFFFFF")
        NewTime := PhoneText(PhHuge, "FFFFFF")
        ClaimButton := PhoneButton(CarArt.Textures.T_phone_btn_claim, 420.0, 112.0)
        Tap(ClaimButton, phone_action.ClaimGift)
        NewSlots := BigCard(0, CarArt.Textures.T_phone_ic_calendar, "DAILY REWARD") + BigCard(1, CarArt.Textures.T_phone_app_rewards, "FREE GIFT") + array:
            UiText(NewDay.Block, 384.0, 408.0, 0.5)
            UiText(PhoneLabel("Free cash on your", PhText, "FFFFFF"), 384.0, 492.0, 0.5)
            UiText(PhoneLabel("first visit every day", PhText, "FFFFFF"), 384.0, 532.0, 0.5)
            UiText(PhoneLabel("Grows until day 10,", PhText, "BFD0F5"), 384.0, 600.0, 0.5)
            UiText(PhoneLabel("missed days do not matter", PhText, "BFD0F5"), 384.0, 640.0, 0.5)
            UiText(NewTime.Block, 1024.0, 408.0, 0.5)
            UiText(PhoneLabel("Free cash every 10 minutes", PhText, "FFFFFF"), 1024.0, 492.0, 0.5)
            PhoneSpot(ClaimButton, 814.0, 560.0, 420.0, 112.0)
        phone_rewards{Root := canvas{Slots := NewSlots}, Day := NewDay, Time := NewTime, Claim := ClaimButton}

    MakeSwitch(Action:phone_action):phone_switch =
        New := phone_switch{Button := PhoneButton(CarArt.Textures.T_phone_btn_off, 300.0, 104.0)}
        Tap(New.Button, Action)
        New

    MakeAuto():phone_view =
        NewSwitch := MakeSwitch(phone_action.ToggleAuto)
        NewNote := PhoneText(PhSmall, "BFD0F5")
        var Slots:[]canvas_slot = BigCard(0, CarArt.Textures.T_phone_app_auto, "AUTO PULL") + array:
            PhoneSpot(NewSwitch.Button, 234.0, 388.0, 300.0, 104.0)
            UiText(PhoneLabel("Does the work for you", PhText, "FFFFFF"), 384.0, 552.0, 0.5)
            UiText(PhoneLabel("while you are here", PhText, "FFFFFF"), 384.0, 592.0, 0.5)
            UiText(NewNote.Block, 384.0, 660.0, 0.5)
        var NewLocks:[]texture_block = array{}
        var NewChecks:[]texture_block = array{}
        for (Row -> Line : array{"1  PULLS CONTAINERS", "2  BUYS GOOD ONES", "3  OPENS THE GARAGES", "4  CARS TO THE TRACK"}):
            Y := 160.0 + PhWideStep * Row
            Check := UiPicture(CarArt.Textures.T_phone_ic_check, 72.0, 72.0)
            set Slots += array:
                UiArea(UiPicture(CarArt.Textures.T_phone_wide, 624.0, 140.0), 712.0, Y, 624.0, 140.0)
                UiText(PhoneLabel(Line, PhText, "FFFFFF"), 744.0, Y + 70.0, 0.0)
                UiArea(Check, 1236.0, Y + 34.0, 72.0, 72.0)
            if (Row >= 2):
                Lock := UiPicture(CarArt.Textures.T_phone_ic_lock, 72.0, 72.0)
                UiShow(Check, false)
                set NewChecks += array{Check}
                set NewLocks += array{Lock}
                set Slots += array{UiArea(Lock, 1236.0, Y + 34.0, 72.0, 72.0)}
        phone_auto{Root := canvas{Slots := Slots}, Switch := NewSwitch, Locks := NewLocks, Checks := NewChecks, Note := NewNote}

    MakeRace():phone_view =
        NewWins := PhoneText(PhText, "FFE47A")
        NewStatus := PhoneText(PhText, "FFE47A")
        BotButton := PhoneButton(CarArt.Textures.T_phone_btn_bot, 420.0, 112.0)
        PlayerButton := PhoneButton(CarArt.Textures.T_phone_btn_player, 420.0, 112.0)
        Tap(BotButton, phone_action.RaceBot)
        Tap(PlayerButton, phone_action.RacePlayer)
        NewSlots := BigCard(0, CarArt.Textures.T_phone_ic_bot, "PRACTICE") + BigCard(1, CarArt.Textures.T_phone_ic_player, "REAL RIVAL") + array:
            UiText(PhoneLabel("Press SHIFT when the needle", PhText, "FFFFFF"), 384.0, 396.0, 0.5)
            UiText(PhoneLabel("is in the green zone", PhText, "FFFFFF"), 384.0, 436.0, 0.5)
            UiText(NewWins.Block, 384.0, 500.0, 0.5)
            PhoneSpot(BotButton, 174.0, 560.0, 420.0, 112.0)
            UiText(PhoneLabel("Win a new car or cash", PhText, "FFFFFF"), 1024.0, 396.0, 0.5)
            UiText(PhoneLabel("Nobody loses a car", PhText, "FFFFFF"), 1024.0, 436.0, 0.5)
            UiText(NewStatus.Block, 1024.0, 500.0, 0.5)
            PhoneSpot(PlayerButton, 814.0, 560.0, 420.0, 112.0)
        phone_race{Root := canvas{Slots := NewSlots}, Wins := NewWins, Status := NewStatus}

    MakeOdds():phone_view =
        var Slots:[]canvas_slot = array{UiText(PhoneLabel("CHANCES OF YOUR NEXT PULL", PhText, "FFE47A"), 704.0, 180.0, 0.5)}
        NewLines := for (Index := 0..14, Column := Quotient[Index, 5], Row := Mod[Index, 5]):
            X := 72.0 + 426.0 * Column
            Y := 206.0 + 80.0 * Row
            Line := phone_line{Panel := UiPicture(CarArt.Textures.T_phone_cell, 412.0, 72.0), Label := PhoneText(PhText, "FFFFFF")}
            set Slots += array:
                UiArea(Line.Panel, X, Y, 412.0, 72.0)
                UiText(Line.Label.Block, X + 206.0, Y + 35.0, 0.5)
            Line
        NewLuck := PhoneText(PhHuge, "FFE47A")
        NewLuckBox := canvas:
            Slots := array:
                UiArea(UiPicture(CarArt.Textures.T_phone_card, 412.0, 392.0), 924.0, 206.0, 412.0, 392.0)
                UiText(PhoneLabel("YOUR LUCK", PhBig, "FFFFFF"), 1130.0, 266.0, 0.5)
                UiText(NewLuck.Block, 1130.0, 346.0, 0.5)
                UiText(PhoneLabel("A better truck brings", PhText, "FFFFFF"), 1130.0, 440.0, 0.5)
                UiText(PhoneLabel("better containers", PhText, "FFFFFF"), 1130.0, 480.0, 0.5)
        UiShow(NewLuckBox, false)
        NewLegendary := PhoneText(PhText, "FFB400")
        NewMythic := PhoneText(PhText, "FF9A9A")
        set Slots += array:
            UiArea(NewLuckBox, 0.0, 0.0, PhW, PhH)
            UiArea(UiPicture(CarArt.Textures.T_phone_row, 628.0, 104.0), 72.0, 624.0, 628.0, 104.0)
            UiText(NewLegendary.Block, 386.0, 676.0, 0.5)
            UiArea(UiPicture(CarArt.Textures.T_phone_row, 628.0, 104.0), 708.0, 624.0, 628.0, 104.0)
            UiText(NewMythic.Block, 1022.0, 676.0, 0.5)
        phone_odds{Root := canvas{Slots := Slots}, Lines := NewLines, Luck := NewLuck, LuckBox := NewLuckBox, Legendary := NewLegendary, Mythic := NewMythic}

    MakeSettings():phone_view =
        NewSwitch := MakeSwitch(phone_action.ToggleMusic)
        ReplayButton := PhoneButton(CarArt.Textures.T_phone_btn_replay, 300.0, 104.0)
        Tap(ReplayButton, phone_action.ReplayIntro)
        NewSlots := WideRow(0, CarArt.Textures.T_phone_ic_music, "MUSIC") + WideRow(1, CarArt.Textures.T_phone_ic_film, "INTRO") + WideRow(2, CarArt.Textures.T_phone_ic_check, "SAVED AUTOMATICALLY") + array:
            UiText(PhoneLabel("The radio in your yard", PhText, "BFD0F5"), 222.0, 257.0, 0.0)
            PhoneSpot(NewSwitch.Button, 1016.0, 179.0, 300.0, 104.0)
            UiText(PhoneLabel("Watch the story and the steps again", PhText, "BFD0F5"), 222.0, 403.0, 0.0)
            PhoneSpot(ReplayButton, 1016.0, 325.0, 300.0, 104.0)
            UiText(PhoneLabel("Cars, cash and upgrades stay when you leave", PhText, "BFD0F5"), 222.0, 549.0, 0.0)
        phone_settings{Root := canvas{Slots := NewSlots}, Switch := NewSwitch}

# Kleines Handy am Bildschirmrand, 120 x 150. KeyText ist die Beschriftung darunter: "MENU" oder eine Taste.
UiPhoneHint(KeyText:string):canvas =
    Chip := PhoneChip("14296B")
    Chip.Label.Write(KeyText)
    canvas:
        Slots := array:
            UiArea(UiPicture(CarArt.Textures.T_phone_hint, 120.0, 108.0), 0.0, 0.0, 120.0, 108.0)
            UiFree(Chip.Box, 0.0, 0.0, 60.0, 112.0, 0.5, 0.0)
