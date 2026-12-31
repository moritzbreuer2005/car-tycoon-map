using { /Fortnite.com/UI }
using { /UnrealEngine.com/Temporary/UI }
using { /UnrealEngine.com/Temporary/SpatialMath }
using { /Verse.org/Assets }
using { /Verse.org/Colors }
using { /Verse.org/Input/UI }
using { /Verse.org/Simulation }

# ============================================================================
# Oranges Handy: ein Menue mit zehn Seiten. Zeigt nur an und meldet Knoepfe, rechnet nichts.
# Der Rahmen steht einmal, jede Seite entsteht bei jedem Besuch neu.
# Beim Schliessen verschwindet alles. Knoepfe werden nie ausgeblendet, nur dunkler, sonst verliert der Controller die Auswahl.
# Bilder: phone_out/T_phone_*.png (gemalt von phone_preview/make_art.py). Bausteine Ui... aus car_hud.verse.
# Vorschau: phone_preview/preview.py liest die Masse Ph... und prueft die Textbreiten.
# Alle Masse in Bildpunkten bei 1080p, von der linken oberen Ecke des Handys (1400 x 900). Passt so auch in 4:3.
# ============================================================================
phone_page := enum{Home, Cars, Collection, Upgrades, Rebirth, Rewards, Auto, Race, Odds, Settings, Boosts}
phone_action := enum{BestCars, MergeAll, SellParked, BuyTruck, BuyTrack, BuySeats, BuyGarage, DoRebirth, ClaimGift, ClaimDaily, ToggleAuto, RaceBot, RacePlayer, MusicUp, MusicDown, Cheat, CheatFinal, ReplayIntro, BuyParking, BuyLuckBoost, BuyMagnet, BuySpeed, BuyCash, BuyTurbo, BuyMystery, BuyParty, BuyBomb, RaceHelp, FrontOne, FrontTwo, SellOne, SellKind}

# Level: 0 normal, 1 Golden, 2 Diamond. Income fertig geschrieben, zum Beispiel "$215/s".
# Worth ist der Verkaufspreis fuer eins, Front der Wunschplatz vorne ("1", "2", "1 + 2" oder leer).
phone_car := struct:
    Key:int = -1
    Worth:float = 0.0
    Front:string = ""
    Car:int = 0
    Rarity:int = 0
    Level:int = 0
    Count:int = 0
    Driving:int = 0
    # Steht vorne auf einem Werbeplatz, faehrt also nicht
    Showing:int = 0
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
    # Je 90 (ohne den letzten Wagen), Auto * 9 + Seltenheit. Best: -1 nie gefunden, sonst hoechste Stufe
    Best:[]int = array{}
    Counts:[]int = array{}
    # Laster, Strecke, Tribuene, Garage
    Upgrades:[]phone_upgrade = array{}
    # Glueck, Magnet, Tempo, Geld, Garage, Zufall, Party. Level ist hier die Restzeit
    Boosts:[]phone_upgrade = array{}
    # Nummer des naechsten Rebirths. RebirthPrice ist leer, wenn alle geschafft sind
    RebirthNumber:int = 0
    RebirthPrice:string = ""
    # Fortschritt zum letzten Wagen, leer vor dem letzten Rebirth und wenn er gefunden ist
    GoalText:string = ""
    RebirthShare:float = 0.0
    # Was weg ist, was bleibt, was es bringt
    RebirthLines:[]string = array{}
    Streak:int = 0
    GiftText:string = ""
    DayPrizes:[]string = array{}
    # Wie viele Tage des Kalenders schon geholt sind
    DayDone:int = 0
    DayReady:logic = false
    # Hat den letzten Wagen
    Won:logic = false
    GiftReady:logic = false
    Auto:logic = false
    # 0 aus bis 5 laut
    Music:int = 5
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
# Seite Sammlung. Noch nicht gefundene Autos sind ein dunkler Umriss
PhoneShadow:string = "0B1A3C"
PhRowY:float = 200.0
PhRowStep:float = 108.0
PhRowSplit:float = 636.0
PhTileX:float = 210.0
PhTileStep:float = 82.0
# Seite Ausbau und Einstellungen
PhWideStep:float = 146.0
PhBarWidth:float = 1102.0

PhonePages()<transacts>:[]phone_page = array{phone_page.Home, phone_page.Cars, phone_page.Collection, phone_page.Upgrades, phone_page.Rebirth, phone_page.Rewards, phone_page.Auto, phone_page.Race, phone_page.Odds, phone_page.Settings, phone_page.Boosts}
PhoneNames:[]string = array{"HOME", "MY CARS", "COLLECTION", "UPGRADES", "REBIRTH", "REWARDS", "AUTO PULL", "RACE", "ODDS", "SETTINGS", "BOOSTS"}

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
    CarArt.Textures.T_phone_app_boosts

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
    CarArt.Textures.T_phone_title_boosts

PhoneCards()<transacts>:[]texture = array:
    CarArt.Textures.T_phone_card_common
    CarArt.Textures.T_phone_card_rare
    CarArt.Textures.T_phone_card_epic
    CarArt.Textures.T_phone_card_legendary
    CarArt.Textures.T_phone_card_mythic
    CarArt.Textures.T_phone_card_neon
    CarArt.Textures.T_phone_card_chrome
    CarArt.Textures.T_phone_card_lava
    CarArt.Textures.T_phone_card_galaxy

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
PhoneSpot(Item:phone_button, X:float, Y:float, W:float, H:float):canvas_slot = UiPress(Item.Body, X - 5.0, Y - 5.0, W + 10.0, H + 10.0)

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

phone_digit := class:
    Phone:car_phone
    Digit:int
    OnPress(Message:widget_message):void = Phone.TypeDigit(Digit)

# ---------------------------------------------------------------------------- Seiten

phone_view := class<abstract>:
    Root:canvas
    # Schreibt nur, was sich geaendert hat.
    Fill(State:phone_state):void

phone_home := class(phone_view):
    # Geld, Einkommen, Glueck, gefunden, Zuege bis Legendary und Mythic
    Values:[]phone_text

    Fill<override>(State:phone_state):void =
        All := NormalCars * RarityNames.Length + 1
        Lines := array{State.Cash, State.Income, State.Luck, "{State.Found}/{All}", "{State.ToLegendary} PULLS", "{State.ToMythic} PULLS"}
        for (Index -> Value : Values, Line := Lines[Index]):
            Value.Write(Line)

# Durchsichtiger Knopf ueber einer Karte, wird heller, wenn er ausgewaehlt ist.
phone_cover := class<unique>:
    Glow:color_block
    Body:button

    Wire():void =
        Body.HighlightEvent().Subscribe(OnBright)
        Body.UnhighlightEvent().Subscribe(OnCalm)

    OnBright(Message:widget_message):void = Glow.SetOpacity(0.22)
    OnCalm(Message:widget_message):void = Glow.SetOpacity(0.0)

PhoneCover():phone_cover =
    NewGlow := UiFill(MakeColorFromHex("FFFFFF"), 0.0)
    NewBody := button:
        Slot := button_slot:
            Widget := NewGlow
            HorizontalAlignment := horizontal_alignment.Fill
            VerticalAlignment := vertical_alignment.Fill
            Padding := margin{Left := 0.0, Top := 0.0, Right := 0.0, Bottom := 0.0}
    New := phone_cover{Glow := NewGlow, Body := NewBody}
    New.Wire()
    New

phone_pick := class:
    View:phone_cars
    Index:int
    OnPress(Message:widget_message):void = View.Choose(Index)

# Ein Auto gross, mit allem, was man damit machen kann
phone_detail := class:
    Root:canvas
    Picture:texture_block
    Name:phone_text
    Kind:phone_text
    Income:phone_text
    Owned:phone_text
    Front:phone_text
    FrontOne:phone_text
    FrontTwo:phone_text
    SellOne:phone_text
    SellKind:phone_text
    Leave:car_text_button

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
    Tap:phone_cover
    var Car:int = -1
    var Rarity:int = -1
    var Level:int = 0
    var Moving:logic = true
    var Several:logic = true
    var Used:logic = true

phone_cars := class(phone_view):
    Phone:car_phone
    # Liste und Einzelansicht, immer nur eins von beiden sichtbar
    List:canvas
    Detail:phone_detail
    Cards:[]phone_card
    OnRoad:phone_text
    Parked:phone_text
    PageText:phone_text
    Earlier:phone_button
    Later:phone_button
    var Sheet:int = 0
    var Latest:phone_state = phone_state{}
    var Chosen:?int = false

    Choose(Index:int):void =
        if (Car := Latest.Cars[Sheet * Cards.Length + Index]):
            set Chosen = option{Car.Key}
            set Phone.Picked = Car.Key
            UiShow(List, false)
            UiShow(Detail.Root, true)
            Fill(Latest)
            Phone.FocusOn(Detail.Leave.Body)

    OnLeave(Message:widget_message):void = Unchoose()

    Unchoose():void =
        if (Chosen?):
            set Chosen = false
            UiShow(Detail.Root, false)
            UiShow(List, true)
            if (Card := Cards[0]):
                Phone.FocusOn(Card.Tap.Body)

    FillDetail(Car:phone_car):void =
        if (Name := CarNames[Car.Car], RarityName := RarityNames[Car.Rarity], LevelName := MergeNames[Car.Level]):
            Detail.Picture.SetImage(LookArt(Car.Car * 100 + Car.Rarity * 10 + Car.Level))
            Detail.Name.Write(Name)
            Detail.Kind.Write("{LevelName} {RarityName}")
            Detail.Income.Write("EARNS {Car.Income}")
            Detail.Owned.Write("YOU OWN {Car.Count}   DRIVING {Car.Driving}   ON SHOW {Car.Showing}   PARKED {Max(0, Car.Count - Car.Driving - Car.Showing)}")
            Detail.Front.Write(if (Car.Front = "") then "Pick it from your track for the front: +5% cash" else "ON SHOW IN FRONT, PLACE {Car.Front}. It does not drive")
            Detail.FrontOne.Write(if (Car.Front = "1" or Car.Front = "1 + 2") then "REMOVE 1" else "FRONT 1")
            Detail.FrontTwo.Write(if (Car.Front = "2" or Car.Front = "1 + 2") then "REMOVE 2" else "FRONT 2")
            Detail.SellOne.Write("SELL 1  {FormatCash(Car.Worth)}")
            Detail.SellKind.Write("SELL ALL  {FormatCash(Car.Worth * Car.Count)}")

    Sheets()<transacts>:int = Max(1, Ceil(Latest.Cars.Length / Max(1, Cards.Length)) or 1)

    OnBack(Message:widget_message):void = Turn(-1)
    OnForth(Message:widget_message):void = Turn(1)

    # Hinter der letzten Seite kommt wieder die erste.
    Turn(Step:int):void =
        set Sheet = Mod[Sheet + Step, Sheets()] or 0
        Fill(Latest)

    Fill<override>(State:phone_state):void =
        set Latest = State
        if (Key := Chosen?):
            Same := for (Car : State.Cars, Car.Key = Key):
                Car
            if (Car := Same[0]) then FillDetail(Car) else Unchoose()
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
        # Genau dieses Auto: Modell, Farbe, Muster, Effekte, Golden oder Diamond
        if (New.Car <> Card.Car or New.Rarity <> Card.Rarity or New.Level <> Card.Level):
            Card.Picture.SetImage(LookArt(New.Car * 100 + New.Rarity * 10 + New.Level))
        if (New.Car <> Card.Car, Name := CarNames[New.Car]):
            set Card.Car = New.Car
            # Nur das Modell, die Marke passt nicht in lesbarer Groesse
            Card.Name.Write(PhoneModel(Name))
        if (New.Rarity <> Card.Rarity, Panel := PhoneCards()[New.Rarity]):
            set Card.Rarity = New.Rarity
            Card.Panel.SetImage(Panel)
        if (New.Level <> Card.Level):
            set Card.Level = New.Level
            UiShow(Card.Golden, if (New.Level = 1) then true else false)
            UiShow(Card.Diamond, if (New.Level = 2) then true else false)
        Card.Income.Write(New.Income)
        Moves := if (New.Driving + New.Showing > 0) then true else false
        if (Moves <> Card.Moving):
            set Card.Moving = Moves
            Card.Status.Fill.SetColor(MakeColorFromHex(if (Moves?) then "149345" else "5A6B8F"))
        # Faehrt nur ein Teil gleicher Autos, steht die Zahl dabei.
        Card.Status.Label.Write(if (New.Driving <= 0, New.Showing > 0) then "ON SHOW" else if (New.Driving <= 0) then "PARKED" else if (New.Driving < New.Count) then "{New.Driving} DRIVE" else "DRIVES")
        Many := if (New.Count > 1) then true else false
        if (Many <> Card.Several):
            set Card.Several = Many
            UiShow(Card.Amount.Box, Many)
        Card.Amount.Label.Write("x{New.Count}")

phone_cell := class<unique>:
    Car:int
    Rarity:int
    Tile:texture_block
    Picture:texture_block
    Chip:phone_chip
    var Level:int = -1
    var Count:int = 1
    var Closed:logic = false

# Der letzte Wagen gross. Noch nicht gefunden: dunkel mit Schloss, die Form ist trotzdem zu erkennen.
phone_last := class:
    Root:canvas
    Picture:texture_block
    Lock:texture_block
    Status:phone_text
    LineOne:phone_text
    LineTwo:phone_text
    var Open:logic = false

    Fill(State:phone_state):void =
        if (State.Won? <> Open?):
            set Open = State.Won
            Picture.SetTint(MakeColorFromHex(if (Open?) then "FFFFFF" else "44527C"))
            UiShow(Lock, if (Open?) then false else true)
            Status.Block.SetTextColor(MakeColorFromHex(if (Open?) then "6BE58A" else "FF9A9A"))
        Status.Write(if (Open?) then "UNLOCKED" else "NOT UNLOCKED YET")
        Done := State.RebirthNumber - 1
        LineOne.Write(if (Open?) then "You finished the story!" else if (Done < FinalRebirth) then "Do all {FinalRebirth} rebirths first: {Done}/{FinalRebirth}" else "It can be in every container you buy")
        LineTwo.Write(if (Open?) then "It is the best car of all" else if (Done < FinalRebirth) then "Then it can be in every container" else State.GoalText)

phone_collection := class(phone_view):
    Found:phone_text
    Cells:[]phone_cell
    Note:phone_text
    # Drei Blaetter: normale Farben, Sonderfarben, der letzte Wagen
    Rows:canvas
    Normal:canvas
    Extra:canvas
    LastPage:phone_last
    SwitchText:phone_text
    var Sheet:int = 0
    var Latest:phone_state = phone_state{}

    OnSwitch(Message:widget_message):void = Turn(if (Sheet = 0) then 1 else 0)
    OnLast(Message:widget_message):void = Turn(2)

    Turn(To:int):void =
        set Sheet = To
        UiShow(Rows, if (To < 2) then true else false)
        UiShow(Normal, if (To = 0) then true else false)
        UiShow(Extra, if (To = 1) then true else false)
        UiShow(LastPage.Root, if (To = 2) then true else false)
        SwitchText.Write(if (To = 0) then "SHOW SPECIAL" else "SHOW NORMAL")
        Fill(Latest)

    Fill<override>(State:phone_state):void =
        set Latest = State
        Found.Write("FOUND {State.Found}/{Cells.Length + 1}")
        Note.Write(if (Sheet = 2) then "ONLY ONE FOR EACH PLAYER" else "x2 = HOW MANY YOU OWN NOW")
        LastPage.Fill(State)
        for (Index -> Cell : Cells, Level := State.Best[Index], Count := State.Counts[Index]):
            # Gesperrte Sonderfarben sagen, ab wann es sie gibt.
            Needed := RarityRebirths[Cell.Rarity] or 0
            Closed := if (Level < 0, State.RebirthNumber <= Needed) then true else false
            if (Closed <> Cell.Closed):
                set Cell.Closed = Closed
                if (Closed?):
                    Cell.Chip.Label.Write("REB {Needed}")
                    UiShow(Cell.Chip.Box, true)
                else:
                    Cell.Chip.Label.Write("x{Count}")
                    UiShow(Cell.Chip.Box, if (Level >= 0, Count <> 1) then true else false)
            if (Level <> Cell.Level or Count <> Cell.Count):
                if (Level <> Cell.Level, Image := UiTileArt()[Cell.Rarity * 4 + Level + 1]):
                    Cell.Tile.SetImage(Image)
                    Cell.Picture.SetTint(MakeColorFromHex(if (Level >= 0) then "FFFFFF" else PhoneShadow))
                    if (Level >= 0):
                        Cell.Picture.SetImage(LookArt(Cell.Car * 100 + Cell.Rarity * 10 + Level))
                set Cell.Level = Level
                set Cell.Count = Count
                if (not Closed?):
                    Cell.Chip.Label.Write("x{Count}")
                if (not Closed?):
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

phone_boost := class<unique>:
    Effect:phone_text
    # Preis, bei einem laufenden Boost die Restzeit
    Price:phone_text
    Buy:phone_button

phone_boosts := class(phone_view):
    Offers:[]phone_boost

    Fill<override>(State:phone_state):void =
        for (Index -> Offer : Offers, New := State.Boosts[Index]):
            Offer.Effect.Write(New.Effect)
            Offer.Price.Write(if (New.Level = "") then New.Price else New.Level)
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
        Title.Write(if (Open?) then "REBIRTH {State.RebirthNumber}" else if (State.Won?) then "ALL REBIRTHS DONE" else "FINAL GOAL: THE LAST CAR")
        Price.Write(if (Open?) then "{State.Cash} / {State.RebirthPrice}" else if (State.Won?) then "YOU DID IT!" else State.GoalText)
        NewShare := Max(0.0, Min(1.0, State.RebirthShare))
        if (NewShare <> Share):
            set Share = NewShare
            Bar.SetDesiredSize(vector2{X := PhBarWidth * NewShare, Y := 46.0})
        for (Index -> Line : Lines):
            Line.Write(State.RebirthLines[Index] or "")
        Start.SetReady(if (Open?, NewShare >= 1.0) then true else false)

phone_day := class<unique>:
    Panel:texture_block
    Gift:texture_block
    Prize:phone_text
    # -1 neu, 0 wartet, 1 heute, 2 geholt
    var Kind:int = -1

phone_rewards := class(phone_view):
    Days:[]phone_day
    DayText:phone_text
    ClaimDay:phone_button
    Time:phone_text
    Claim:phone_button

    Fill<override>(State:phone_state):void =
        for (Index -> Day : Days):
            Kind := if (Index < State.DayDone) then 2 else if (Index = State.DayDone, State.DayReady?) then 1 else 0
            if (Kind <> Day.Kind):
                set Day.Kind = Kind
                Day.Panel.SetImage(if (Kind = 2) then CarArt.Textures.T_phone_day_done else if (Kind = 1) then CarArt.Textures.T_phone_day_today else if (Index = Days.Length - 1) then CarArt.Textures.T_phone_day_final else CarArt.Textures.T_phone_day_wait)
                UiShow(Day.Gift, if (Kind = 2) then false else true)
            Day.Prize.Write(if (Kind = 2) then "CLAIMED" else "+{State.DayPrizes[Index] or ""}")
        DayText.Write(if (State.DayReady?) then "DAY {State.DayDone + 1} IS READY" else "NEXT DAY: TOMORROW")
        ClaimDay.SetReady(State.DayReady)
        Time.Write("FREE GIFT: {State.GiftText}")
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
    # Drei Spalten zu fuenf: Serien und Glueck, normale Seltenheiten, Sonderfarben und letzter Wagen
    Lines:[]phone_line
    Legendary:phone_text
    Mythic:phone_text

    Fill<override>(State:phone_state):void =
        for (Index -> Line : Lines):
            if (Index = 3):
                Line.Write("YOUR LUCK  {State.Luck}")
            else:
                Source := if (Index < 3) then Index else if (Index < 5) then -1 else Index - 2
                Line.Write(State.Odds[Source] or "")
        Legendary.Write("LEGENDARY FOR SURE IN {State.ToLegendary}")
        Mythic.Write("MYTHIC FOR SURE IN {State.ToMythic}")

phone_settings := class(phone_view):
    Phone:car_phone
    Music:phone_text
    Code:phone_text

    Fill<override>(State:phone_state):void =
        Music.Write(if (State.Music <= 0) then "OFF" else "{State.Music}/5")
        Code.Write(Phone.CodeLine())

# "Porsh Carreirra" -> "Carreirra"
PhoneModel(Name:string)<transacts>:string =
    if (Space := Name.Find[' '], Model := Name.Slice[Space + 1]) then Model else Name

PhoneMake(Name:string)<transacts>:string =
    if (Space := Name.Find[' '], Make := Name.Slice[0, Space]) then Make else Name

# Lila und Rot sind auf Dunkelblau schlecht zu lesen, deshalb heller.
PhoneTone(Hex:string)<transacts>:string =
    if (Hex = "A349FF") then "D3A6FF" else if (Hex = "FF3B3B") then "FF9A9A" else if (Hex = "3FA9FF") then "8FCBFF" else Hex

# ---------------------------------------------------------------------------- Rahmen

phone_shell := class<unique>:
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
    # Schluessel des Autos in der Einzelansicht, der Manager liest ihn beim Verkaufen und Aufstellen
    var Picked:int = -1

    # Cheat-Code auf der Seite Einstellungen (CheatsOn in car_tables.verse)
    var BackKey:?cancelable = false

    var Code:string = ""
    var CodeNote:string = ""

    CodeLine():string =
        if (CodeNote <> ""):
            CodeNote
        else:
            var Line:string = Code
            for (Blank := Code.Length..FinalCode.Length - 1):
                set Line = "{Line}-"
            Line

    TypeDigit(Digit:int):void =
        set CodeNote = ""
        set Code = "{Code}{Digit}"
        # 12345 beginnt mit 1234: nach vier Ziffern gibt es das Geld, eine 5 danach bringt noch den letzten Wagen.
        if (Code = CheatCode):
            set CodeNote = "CODE OK"
            Pressed.Signal(phone_action.Cheat)
        else if (Code.Length >= FinalCode.Length):
            if (Code = FinalCode):
                set CodeNote = "LAST CAR IS YOURS"
                set Code = ""
                Pressed.Signal(phone_action.CheatFinal)
            else if (Code.Slice[0, CheatCode.Length] = CheatCode):
                set Code = "{Digit}"
            else:
                set CodeNote = "WRONG CODE"
                set Code = ""
        if (View := Views[At]):
            View.Fill(Latest)

    FocusOn(Item:widget):void =
        if (IsOpen()?, UI := GetPlayerUI[Player]):
            UI.SetFocus(Item)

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
            MenuKeys(Player, true)
            Keys := BackEvents(Player)
            if (BackSignals := Keys?):
                set BackKey = option{BackSignals.BeginDetectEvent.Subscribe(OnBackKey)}
            spawn{LateFocus(New)}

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
            if (Key := BackKey?):
                Key.Cancel()
            set BackKey = false
            MenuKeys(Player, false)
            set Views = map{}
            set Latest = phone_state{}
            set Code = ""
            set CodeNote = ""
            if (UI := GetPlayerUI[Player]):
                UI.RemoveWidget(Old.Root)
            Closed.Signal()

    # Focus: noetig, wenn der gedrueckte Knopf mit seiner Seite verschwindet.
    ShowPage(Index:int, Focus:logic):void =
        if (Frame := Shell?):
            if (Index <> At, Title := PhoneTitles()[Index]):
                # Die alte Seite kommt ganz weg und die neue entsteht frisch. Eine wieder eingeblendete Seite faengt Klicks auf
                # freie Stellen ab und gibt sie ans Spiel weiter, danach reagierte manchmal kein Knopf mehr.
                if (Old := Views[At]):
                    Frame.Stage.RemoveWidget(Old.Root)
                if (Mark := Frame.Marks[At]):
                    UiShow(Mark, false)
                if (Mark := Frame.Marks[Index]):
                    UiShow(Mark, true)
                set At = Index
                Frame.Title.SetImage(Title)
                New := MakeView(Index)
                set Views = map{Index => New}
                Frame.Stage.AddWidget(UiArea(New.Root, 0.0, 0.0, PhW, PhH))
            if (View := Views[Index]):
                View.Fill(Latest)
            if (Focus?):
                FocusTab(Index)

    # Direkt nach dem Oeffnen ist das Handy noch nicht gezeichnet, dann geht die erste Auswahl manchmal verloren.
    LateFocus(Frame:phone_shell)<suspends>:void =
        Sleep(0.25)
        if (Shell? = Frame):
            FocusTab(At)

    # Holt mit Maus und Tastatur die Auswahl zurueck ins Handy, falls ein Klick daneben sie ans Spiel gegeben hat.
    # Mit dem Controller nicht, dort wuerde die Auswahl unter dem Daumen wegspringen.
    Wake():void =
        if (IsOpen()?, not UsesPad(Player)?):
            FocusTab(At)

    FocusTab(Index:int):void =
        if (Frame := Shell?, Tab := Frame.Tabs[Index], UI := GetPlayerUI[Player]):
            UI.SetFocus(Tab.Body)

    FillShell():void =
        if (Frame := Shell?):
            Frame.Cash.Write(Latest.Cash)
            Frame.Income.Write("+{Latest.Income}")
            Frame.Luck.Write(Latest.Luck)

    OnClose(Message:widget_message):void = Close()
    OnBackKey(Press:tuple(player, logic)):void = Close()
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
            # Unter den Knoepfen des Rahmens: eine wieder eingeblendete Seite ist so gross wie das Handy und faengt alle Klicks darunter ab.
            UiOnTop(UiArea(NewStage, 0.0, 0.0, PhW, PhH), 1)
            UiOnTop(PhoneSpot(BackButton, 72.0, 52.0, 96.0, 96.0), 3)
            UiOnTop(UiArea(NewTitle, 180.0, 52.0, 440.0, 96.0), 2)
            UiOnTop(PhoneSpot(ForthButton, 630.0, 52.0, 96.0, 96.0), 3)
            UiOnTop(UiText(NewCash.Block, 826.0, 82.0, 0.0), 2)
            UiOnTop(UiText(NewIncome.Block, 826.0, 121.0, 0.0), 2)
            UiOnTop(UiText(NewLuck.Block, 1094.0, 100.0, 0.0), 2)
            UiOnTop(PhoneSpot(CloseButton, 1236.0, 52.0, 96.0, 96.0), 3)
        var NewTabs:[]phone_button = array{}
        var NewMarks:[]texture_block = array{}
        for (Number -> Image : PhoneApps()):
            X := 74.0 + 115.2 * Number
            Mark := UiPicture(CarArt.Textures.T_phone_tab_on, 110.0, 110.0)
            UiShow(Mark, if (Number = Index) then true else false)
            Tab := PhoneButton(Image, 90.0, 90.0)
            Go(Tab, Number)
            set NewMarks += array{Mark}
            set NewTabs += array{Tab}
            set AllSlots += array:
                UiOnTop(UiArea(Mark, X - 5.0, 748.0, 110.0, 110.0), 2)
                UiOnTop(PhoneSpot(Tab, X + 5.0, 758.0, 90.0, 90.0), 3)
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
            Root := canvas{Slots := array{Everywhere, UiOnTop(UiPinned(Body, 0.5, 0.0, -0.5 * PhW, PhTop, PhW, PhH), 1)}}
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
            10 => MakeBoosts()
            _ => MakeHome()

    MakeHome():phone_view =
        var Slots:[]canvas_slot = array{UiArea(UiPicture(CarArt.Textures.T_phone_stats, 612.0, 580.0), 724.0, 160.0, 612.0, 580.0)}
        for (Index -> Image : PhoneApps(), Index > 0, Name := PhoneNames[Index], Column := Mod[Index - 1, 4], Row := Quotient[Index - 1, 4]):
            X := 150.0 + 162.0 * Column
            Y := 162.0 + 194.0 * Row
            App := PhoneButton(Image, 128.0, 128.0)
            Go(App, Index)
            set Slots += array:
                PhoneSpot(App, X - 64.0, Y + 8.0, 128.0, 128.0)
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
            UiText(PhoneLabel("CLICK A CAR FOR MORE", PhSmall, "FFE47A"), 1328.0, 177.0, 1.0)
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
        NewList := canvas{Slots := Slots}
        NewDetail := MakeDetail()
        UiShow(NewDetail.Root, false)
        NewRoot := canvas{Slots := array{UiArea(NewList, 0.0, 0.0, PhW, PhH), UiTile(NewDetail.Root, 0.0, 0.0, PhW, PhH)}}
        New := phone_cars{Root := NewRoot, Phone := Self, List := NewList, Detail := NewDetail, Cards := NewCards, OnRoad := NewTrack, Parked := NewParked, PageText := NewPage, Earlier := BackButton, Later := ForthButton}
        BackButton.Body.OnClick().Subscribe(New.OnBack)
        ForthButton.Body.OnClick().Subscribe(New.OnForth)
        NewDetail.Leave.Body.OnClick().Subscribe(New.OnLeave)
        for (Index -> Card : NewCards):
            Card.Tap.Body.OnClick().Subscribe(phone_pick{View := New, Index := Index}.OnPress)
        New

    # Einzelansicht eines Autos, gleiche Flaeche wie die Liste
    MakeDetail():phone_detail =
        NewPicture := UiPicture(CarArt.Textures.T_car_gulf_common, 420.0, 315.0)
        NewName := PhoneText(36.0, "FFFFFF")
        NewKind := PhoneText(PhBig, "FFE47A")
        NewIncome := PhoneText(PhBig, "6BE58A")
        NewOwned := PhoneText(PhText, "FFFFFF")
        NewFront := PhoneText(PhSmall, "BFD0F5")
        var Labels:[]phone_text = array{}
        var Slots:[]canvas_slot = array:
            UiArea(UiPicture(CarArt.Textures.T_phone_wide, 1264.0, 456.0), 72.0, 170.0, 1264.0, 456.0)
            UiImage(NewPicture, 110.0, 236.0, 420.0, 315.0)
            UiText(NewName.Block, 570.0, 232.0, 0.0)
            UiText(NewKind.Block, 570.0, 306.0, 0.0)
            UiText(NewIncome.Block, 570.0, 376.0, 0.0)
            UiText(NewOwned.Block, 570.0, 450.0, 0.0)
            UiText(NewFront.Block, 570.0, 524.0, 0.0)
        for (Index -> Action : array{phone_action.FrontOne, phone_action.FrontTwo, phone_action.SellOne, phone_action.SellKind}):
            Label := PhoneText(PhSmall, "FFFFFF")
            Item := UiTextButton(Label.Block)
            Item.Body.OnClick().Subscribe(phone_tap{Phone := Self, Action := Action}.OnPress)
            set Labels += array{Label}
            set Slots += array{UiPress(Item.Body, (array{72.0, 262.0, 452.0, 742.0})[Index] or 0.0, 645.0, if (Index < 2) then 180.0 else if (Index = 2) then 280.0 else 330.0, 92.0)}
        LeaveButton := UiTextButton(PhoneLabel("ALL CARS", PhText, "FFE47A"))
        set Slots += array{UiPress(LeaveButton.Body, 1082.0, 645.0, 254.0, 92.0)}
        phone_detail:
            Root := canvas{Slots := Slots}
            Picture := NewPicture
            Name := NewName
            Kind := NewKind
            Income := NewIncome
            Owned := NewOwned
            Front := NewFront
            FrontOne := Labels[0] or NewOwned
            FrontTwo := Labels[1] or NewOwned
            SellOne := Labels[2] or NewOwned
            SellKind := Labels[3] or NewOwned
            Leave := LeaveButton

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
        NewTap := PhoneCover()
        NewBox := canvas:
            Slots := array:
                UiArea(NewPanel, 0.0, 0.0, 204.0, 216.0)
                UiImage(NewPicture, 24.0, 28.0, 136.0, 102.0)
                UiBadge(NewGolden, 6.0, 46.0, 40.0, 40.0)
                UiBadge(NewDiamond, 6.0, 46.0, 40.0, 40.0)
                UiFree(NewStatus.Box, 0.0, 0.0, 192.0, 12.0, 1.0, 0.0)
                UiFree(NewAmount.Box, 0.0, 0.0, 192.0, 126.0, 1.0, 1.0)
                UiText(NewName.Block, 102.0, 147.0, 0.5)
                UiText(NewIncome.Block, 102.0, 183.0, 0.5)
                UiPress(NewTap.Body, 0.0, 0.0, 204.0, 216.0)
        phone_card{Tap := NewTap, Box := NewBox, Panel := NewPanel, Picture := NewPicture, Golden := NewGolden, Diamond := NewDiamond, Status := NewStatus, Amount := NewAmount, Name := NewName, Income := NewIncome}

    # Jede Seite braucht mindestens einen eigenen Knopf: auf Seiten ohne reagierte danach auch der Rahmen nicht mehr.
    HomeButton():button =
        Item := UiTextButton(PhoneLabel("BACK TO HOME", PhSmall, "FFE47A"))
        Item.Body.OnClick().Subscribe(phone_go{Phone := Self, Index := 0}.OnPress)
        Item.Body

    # Zwei Blaetter: die fuenf normalen Seltenheiten und die vier Sonderfarben
    MakeCollection():phone_view =
        NewFound := PhoneText(PhText, "FFE47A")
        NewNote := PhoneText(PhSmall, "FFFFFF")
        NewSwitchText := PhoneText(PhSmall, "FFE47A")
        NewSwitchText.Write("SHOW SPECIAL")
        SwitchButton := UiTextButton(NewSwitchText.Block)
        NewLastText := PhoneText(PhSmall, "FFE47A")
        NewLastText.Write("SHOW LAST CAR")
        LastButton := UiTextButton(NewLastText.Block)
        var Rows:[]canvas_slot = array{}
        var Tiles:[]canvas_slot = array{}
        var ExtraTiles:[]canvas_slot = array{}
        var NewCells:[]phone_cell = array{}
        for (Car -> Name : CarNames, Car < NormalCars, Image := UiCarArt()[Car], Column := Quotient[Car, 5], Row := Mod[Car, 5]):
            X := 72.0 + PhRowSplit * Column
            Y := PhRowY + PhRowStep * Row
            set Rows += array:
                UiArea(UiPicture(CarArt.Textures.T_phone_row, 628.0, 104.0), X, Y, 628.0, 104.0)
                UiText(PhoneLabel(PhoneMake(Name), PhSmall, "FFE47A"), X + 20.0, Y + 34.0, 0.0)
                UiText(PhoneLabel(PhoneModel(Name), PhSmall, "FFFFFF"), X + 20.0, Y + 70.0, 0.0)
            for (Rarity -> Hex : RarityHex, Blank := UiTileArt()[Rarity * 4]):
                TileX := X + PhTileX + (if (Rarity < 5) then PhTileStep * Rarity else 103.0 * (Rarity - 5) + 6.0)
                NewTile := UiPicture(Blank, 79.0, 92.0)
                NewPicture := UiPicture(Image, 63.0, 47.0)
                NewPicture.SetTint(MakeColorFromHex(PhoneShadow))
                NewChip := PhoneChip("14296B")
                UiShow(NewChip.Box, false)
                set NewCells += array{phone_cell{Car := Car, Rarity := Rarity, Tile := NewTile, Picture := NewPicture, Chip := NewChip}}
                Group := array:
                    UiTile(NewTile, TileX, Y + 6.0, 79.0, 92.0)
                    UiImage(NewPicture, TileX + 8.0, Y + 24.0, 63.0, 47.0)
                    UiFree(NewChip.Box, 0.0, 0.0, TileX + 77.0, Y + 96.0, 1.0, 1.0)
                if (Rarity < 5):
                    set Tiles += Group
                else:
                    set ExtraTiles += Group
        NewNormal := canvas{Slots := Tiles}
        NewExtra := canvas{Slots := ExtraTiles}
        UiShow(NewExtra, false)
        NewRows := canvas{Slots := Rows}
        NewLast := MakeLast()
        UiShow(NewLast.Root, false)
        Slots:[]canvas_slot = array:
            UiArea(NewRows, 0.0, 0.0, PhW, PhH)
            UiTile(NewLast.Root, 0.0, 0.0, PhW, PhH)
            UiArea(NewNormal, 0.0, 0.0, PhW, PhH)
            UiArea(NewExtra, 0.0, 0.0, PhW, PhH)
            UiText(NewFound.Block, 84.0, 177.0, 0.0)
            UiText(NewNote.Block, 1328.0, 177.0, 1.0)
            UiPress(SwitchButton.Body, 330.0, 150.0, 270.0, 49.0)
            UiPress(LastButton.Body, 610.0, 150.0, 280.0, 49.0)
        New := phone_collection{Root := canvas{Slots := Slots}, Found := NewFound, Cells := NewCells, Note := NewNote, Rows := NewRows, Normal := NewNormal, Extra := NewExtra, LastPage := NewLast, SwitchText := NewSwitchText}
        SwitchButton.Body.OnClick().Subscribe(New.OnSwitch)
        LastButton.Body.OnClick().Subscribe(New.OnLast)
        New

    MakeLast():phone_last =
        NewPicture := UiPicture(LookArt(FinalKey), 520.0, 390.0)
        NewPicture.SetTint(MakeColorFromHex("44527C"))
        NewLock := UiPicture(CarArt.Textures.T_phone_ic_lock, 110.0, 110.0)
        NewStatus := PhoneText(PhBig, "FF9A9A")
        NewOne := PhoneText(PhText, "FFFFFF")
        NewTwo := PhoneText(PhText, "FFE47A")
        NewSlots:[]canvas_slot = array:
            UiArea(UiPicture(CarArt.Textures.T_phone_wide, 1264.0, 526.0), 72.0, 206.0, 1264.0, 526.0)
            UiImage(NewPicture, 104.0, 274.0, 520.0, 390.0)
            UiBadge(NewLock, 309.0, 414.0, 110.0, 110.0)
            UiText(PhoneLabel("THE LAST CAR", PhBig, "FFE47A"), 670.0, 282.0, 0.0)
            UiText(PhoneLabel(CarNames[Quotient[FinalKey, 100]] or "", 40.0, "FFFFFF"), 670.0, 348.0, 0.0)
            UiText(NewStatus.Block, 670.0, 424.0, 0.0)
            UiText(PhoneLabel("EARNS {FormatCash(KeyValues[FinalKey] or 0.0)}/s", PhBig, "6BE58A"), 670.0, 490.0, 0.0)
            UiText(NewOne.Block, 670.0, 566.0, 0.0)
            UiText(NewTwo.Block, 670.0, 622.0, 0.0)
        phone_last{Root := canvas{Slots := NewSlots}, Picture := NewPicture, Lock := NewLock, Status := NewStatus, LineOne := NewOne, LineTwo := NewTwo}

    # Zeile mit Kaufknopf, Hoehe frei waehlbar
    BuyRow(Y:float, H:float, Icon:texture, Title:string, Action:phone_action):tuple([]canvas_slot, phone_offer) =
        NewLevel := PhoneText(PhText, "FFE47A")
        NewEffect := PhoneText(PhText, "BFD0F5")
        NewPrice := PhoneText(PhBig, "FFFFFF")
        BuyButton := PhoneButton(CarArt.Textures.T_phone_btn_buy, 184.0, 92.0)
        Tap(BuyButton, Action)
        Size := H - 24.0
        NewSlots := array:
            UiArea(UiPicture(CarArt.Textures.T_phone_wide, 1264.0, H), 72.0, Y, 1264.0, H)
            UiImage(UiPicture(Icon, Size, Size), 92.0, Y + 12.0, Size, Size)
            UiText(PhoneLabel(Title, PhBig, "FFFFFF"), 222.0, Y + 0.3 * H, 0.0)
            UiText(NewEffect.Block, 222.0, Y + 0.7 * H, 0.0)
            UiText(NewLevel.Block, 1100.0, Y + 0.3 * H, 1.0)
            UiText(NewPrice.Block, 1100.0, Y + 0.7 * H, 1.0)
            PhoneSpot(BuyButton, 1130.0, Y + 0.5 * H - 46.0, 184.0, 92.0)
        (NewSlots, phone_offer{Level := NewLevel, Effect := NewEffect, Price := NewPrice, Buy := BuyButton})

    MakeUpgrades():phone_view =
        var Slots:[]canvas_slot = array{}
        Icons := array{CarArt.Textures.T_phone_ic_truck, CarArt.Textures.T_phone_ic_track, CarArt.Textures.T_phone_ic_seats, CarArt.Textures.T_phone_ic_garage, CarArt.Textures.T_phone_ic_parking}
        Titles := array{"TRUCK LUCK", "BIGGER TRACK", "BETTER SEATS", "GARAGE", "PARKING FLOOR"}
        Actions := array{phone_action.BuyTruck, phone_action.BuyTrack, phone_action.BuySeats, phone_action.BuyGarage, phone_action.BuyParking}
        NewOffers := for (Row -> Title : Titles, Icon := Icons[Row], Action := Actions[Row]):
            Parts := BuyRow(160.0 + 117.0 * Row, 112.0, Icon, Title, Action)
            set Slots += Parts(0)
            Parts(1)
        phone_upgrades{Root := canvas{Slots := Slots}, Offers := NewOffers}

    # Zwei Spalten mit je vier Feldern. Effect passt bis etwa 22 Zeichen.
    MakeBoosts():phone_view =
        var Slots:[]canvas_slot = array{}
        Icons := array{CarArt.Textures.T_boost_ic_luck, CarArt.Textures.T_boost_ic_magnet, CarArt.Textures.T_boost_ic_speed, CarArt.Textures.T_boost_ic_cash, CarArt.Textures.T_boost_ic_turbo, CarArt.Textures.T_boost_ic_mystery, CarArt.Textures.T_boost_ic_party, CarArt.Textures.T_boost_ic_bomb}
        Titles := array{"LUCK x2", "CASH MAGNET", "SPEED BOOST", "CASH RUSH", "GARAGE TURBO", "MYSTERY BOOST", "SERVER PARTY", "CASH BOMB"}
        Actions := array{phone_action.BuyLuckBoost, phone_action.BuyMagnet, phone_action.BuySpeed, phone_action.BuyCash, phone_action.BuyTurbo, phone_action.BuyMystery, phone_action.BuyParty, phone_action.BuyBomb}
        NewOffers := for (Index -> Title : Titles, Icon := Icons[Index], Action := Actions[Index], Column := Mod[Index, 2], Row := Quotient[Index, 2]):
            X := 72.0 + PhRowSplit * Column
            Y := 160.0 + PhWideStep * Row
            NewEffect := PhoneText(PhSmall, "BFD0F5")
            NewPrice := PhoneText(PhText, "FFE47A")
            BuyButton := PhoneButton(CarArt.Textures.T_phone_btn_buy, 148.0, 74.0)
            Tap(BuyButton, Action)
            set Slots += array:
                UiArea(UiPicture(CarArt.Textures.T_phone_wide, 628.0, 140.0), X, Y, 628.0, 140.0)
                UiImage(UiPicture(Icon, 104.0, 104.0), X + 16.0, Y + 18.0, 104.0, 104.0)
                UiText(PhoneLabel(Title, PhBig, "FFFFFF"), X + 134.0, Y + 34.0, 0.0)
                UiText(NewEffect.Block, X + 134.0, Y + 70.0, 0.0)
                UiText(NewPrice.Block, X + 134.0, Y + 105.0, 0.0)
                PhoneSpot(BuyButton, X + 462.0, Y + 33.0, 148.0, 74.0)
            phone_boost{Effect := NewEffect, Price := NewPrice, Buy := BuyButton}
        phone_boosts{Root := canvas{Slots := Slots}, Offers := NewOffers}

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
                UiImage(UiPicture(Icon, 64.0, 64.0), 170.0, Y + 14.0, 64.0, 64.0)
                UiText(Line.Block, 262.0, Y + 45.0, 0.0)
            Line
        phone_rebirth{Root := canvas{Slots := Slots}, Title := NewTitle, Bar := NewBar, Price := NewPrice, Lines := NewLines, Start := StartButton}

    # Zwei grosse Karten nebeneinander: Symbol und Ueberschrift. Side 0 links, 1 rechts; Mitte bei 384 und 1024.
    BigCard(Side:int, Icon:texture, Title:string):[]canvas_slot =
        X := 72.0 + 640.0 * Side
        array:
            UiArea(UiPicture(CarArt.Textures.T_phone_card, 624.0, 580.0), X, 160.0, 624.0, 580.0)
            UiImage(UiPicture(Icon, 132.0, 132.0), X + 246.0, 178.0, 132.0, 132.0)
            UiText(PhoneLabel(Title, PhBig, "FFE47A"), X + 312.0, 338.0, 0.5)

    # Kalender mit zehn Tagen, zwei Reihen zu fuenf. Darunter abholen und das Geschenk alle zehn Minuten
    MakeRewards():phone_view =
        var Slots:[]canvas_slot = array{}
        NewDays := for (Index := 0..9, Column := Mod[Index, 5], Row := Quotient[Index, 5]):
            X := 72.0 + 258.0 * Column
            Y := 156.0 + 242.0 * Row
            # Tag 5 und 10 bringen zusaetzlich ein Auto.
            Extra := if (Index = 4) then "EPIC CAR" else if (Index = 9) then "MYTHIC CAR" else ""
            Day := phone_day{Panel := UiPicture(CarArt.Textures.T_phone_day_wait, 232.0, 236.0), Gift := UiPicture(if (Extra = "") then CarArt.Textures.T_phone_app_rewards else CarArt.Textures.T_phone_app_cars, 84.0, 84.0), Prize := PhoneText(PhText, "FFE47A")}
            set Slots += array:
                UiArea(Day.Panel, X, Y, 232.0, 236.0)
                UiText(PhoneLabel("DAY {Index + 1}", PhText, "FFFFFF"), X + 116.0, Y + 39.0, 0.5)
                UiArea(Day.Gift, X + 74.0, Y + 78.0, 84.0, 84.0)
                UiText(Day.Prize.Block, X + 116.0, Y + 180.0, 0.5)
                UiText(PhoneLabel(Extra, PhSmall, "FFFFFF"), X + 116.0, Y + 208.0, 0.5)
            Day
        NewDayText := PhoneText(PhText, "FFE47A")
        NewTime := PhoneText(PhText, "FFFFFF")
        DayButton := PhoneButton(CarArt.Textures.T_phone_btn_claim, 285.0, 76.0)
        GiftButton := PhoneButton(CarArt.Textures.T_phone_btn_claim, 285.0, 76.0)
        Tap(DayButton, phone_action.ClaimDaily)
        Tap(GiftButton, phone_action.ClaimGift)
        set Slots += array:
            UiArea(UiPicture(CarArt.Textures.T_phone_row, 628.0, 100.0), 72.0, 640.0, 628.0, 100.0)
            UiText(NewDayText.Block, 100.0, 689.0, 0.0)
            PhoneSpot(DayButton, 396.0, 652.0, 285.0, 76.0)
            UiArea(UiPicture(CarArt.Textures.T_phone_row, 628.0, 100.0), 708.0, 640.0, 628.0, 100.0)
            UiText(NewTime.Block, 736.0, 689.0, 0.0)
            PhoneSpot(GiftButton, 1032.0, 652.0, 285.0, 76.0)
        phone_rewards{Root := canvas{Slots := Slots}, Days := NewDays, DayText := NewDayText, ClaimDay := DayButton, Time := NewTime, Claim := GiftButton}

    MakeSwitch(Action:phone_action):phone_switch =
        New := phone_switch{Button := PhoneButton(CarArt.Textures.T_phone_btn_off, 300.0, 104.0)}
        Tap(New.Button, Action)
        New

    # Breite Zeile mit Symbol und Ueberschrift, Zeile 0 bis 3
    WideRow(Row:int, Icon:texture, Title:string):[]canvas_slot =
        Y := 160.0 + PhWideStep * Row
        array:
            UiArea(UiPicture(CarArt.Textures.T_phone_wide, 1264.0, 140.0), 72.0, Y, 1264.0, 140.0)
            UiArea(UiPicture(Icon, 108.0, 108.0), 92.0, Y + 16.0, 108.0, 108.0)
            UiText(PhoneLabel(Title, PhBig, "FFFFFF"), 222.0, Y + 46.0, 0.0)

    # Zeile mit Kaufknopf, Hoehe frei waehlbar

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
                UiImage(Check, 1236.0, Y + 34.0, 72.0, 72.0)
            if (Row >= 2):
                Lock := UiPicture(CarArt.Textures.T_phone_ic_lock, 72.0, 72.0)
                UiShow(Check, false)
                set NewChecks += array{Check}
                set NewLocks += array{Lock}
                set Slots += array{UiBadge(Lock, 1236.0, Y + 34.0, 72.0, 72.0)}
        phone_auto{Root := canvas{Slots := Slots}, Switch := NewSwitch, Locks := NewLocks, Checks := NewChecks, Note := NewNote}

    MakeRace():phone_view =
        NewWins := PhoneText(PhText, "FFE47A")
        NewStatus := PhoneText(PhText, "FFE47A")
        BotButton := PhoneButton(CarArt.Textures.T_phone_btn_bot, 420.0, 112.0)
        PlayerButton := PhoneButton(CarArt.Textures.T_phone_btn_player, 420.0, 112.0)
        Tap(BotButton, phone_action.RaceBot)
        Tap(PlayerButton, phone_action.RacePlayer)
        NewSlots := BigCard(0, CarArt.Textures.T_phone_ic_bot, "PRACTICE") + BigCard(1, CarArt.Textures.T_phone_ic_player, "REAL RIVAL") + array:
            UiText(PhoneLabel("Shift at GO! and in the green", PhText, "FFFFFF"), 384.0, 396.0, 0.5)
            UiText(PhoneLabel("PC: SPACE   PAD: A / X", PhText, "FFFFFF"), 384.0, 436.0, 0.5)
            UiText(NewWins.Block, 384.0, 500.0, 0.5)
            PhoneSpot(BotButton, 174.0, 560.0, 420.0, 112.0)
            UiPress(SettingsButton("TUTORIAL AGAIN", PhSmall, phone_action.RaceHelp), 234.0, 682.0, 300.0, 49.0)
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
        for (Rarity -> Hex : RarityHex, Line := NewLines[5 + Rarity]):
            Line.Label.Block.SetTextColor(MakeColorFromHex(PhoneTone(Hex)))
        for (Place : array{3, 14}, Line := NewLines[Place]):
            Line.Label.Block.SetTextColor(MakeColorFromHex("FFE47A"))
        NewLegendary := PhoneText(PhText, "FFB400")
        NewMythic := PhoneText(PhText, "FF9A9A")
        set Slots += array:
            UiArea(UiPicture(CarArt.Textures.T_phone_row, 628.0, 104.0), 72.0, 624.0, 628.0, 104.0)
            UiText(NewLegendary.Block, 386.0, 676.0, 0.5)
            UiArea(UiPicture(CarArt.Textures.T_phone_row, 628.0, 104.0), 708.0, 624.0, 628.0, 104.0)
            UiText(NewMythic.Block, 1022.0, 676.0, 0.5)
        set Slots += array{UiPress(HomeButton(), 1036.0, 150.0, 300.0, 49.0)}
        phone_odds{Root := canvas{Slots := Slots}, Lines := NewLines, Legendary := NewLegendary, Mythic := NewMythic}

    SettingsButton(Text:string, Size:float, Action:phone_action):button =
        Item := UiTextButton(PhoneLabel(Text, Size, "FFFFFF"))
        Item.Body.OnClick().Subscribe(phone_tap{Phone := Self, Action := Action}.OnPress)
        Item.Body

    MakeSettings():phone_view =
        NewMusic := PhoneText(PhBig, "FFE47A")
        NewCode := PhoneText(PhText, "FFE47A")
        ReplayButton := PhoneButton(CarArt.Textures.T_phone_btn_replay, 300.0, 104.0)
        Tap(ReplayButton, phone_action.ReplayIntro)
        var NewSlots:[]canvas_slot = WideRow(0, CarArt.Textures.T_phone_ic_music, "MUSIC VOLUME") + WideRow(1, CarArt.Textures.T_phone_ic_film, "INTRO") + WideRow(2, CarArt.Textures.T_phone_ic_check, "SAVED AUTOMATICALLY") + array:
            UiText(PhoneLabel("The radio in your yard", PhText, "BFD0F5"), 222.0, 257.0, 0.0)
            UiPress(SettingsButton("-", PhBig, phone_action.MusicDown), 1016.0, 186.0, 88.0, 88.0)
            UiText(NewMusic.Block, 1166.0, 230.0, 0.5)
            UiPress(SettingsButton("+", PhBig, phone_action.MusicUp), 1228.0, 186.0, 88.0, 88.0)
            UiText(PhoneLabel("Watch the story and the steps again", PhText, "BFD0F5"), 222.0, 403.0, 0.0)
            PhoneSpot(ReplayButton, 1016.0, 325.0, 300.0, 104.0)
            UiText(PhoneLabel("Cars, cash and upgrades stay when you leave", PhText, "BFD0F5"), 222.0, 549.0, 0.0)
        if (CheatsOn?):
            set NewSlots += WideRow(3, CarArt.Textures.T_phone_ic_star, "CHEAT CODE") + array{UiText(NewCode.Block, 222.0, 695.0, 0.0)}
            for (Place := 0..9, Digit := Mod[Place + 1, 10]):
                Item := UiTextButton(PhoneLabel("{Digit}", PhText, "FFFFFF"))
                Item.Body.OnClick().Subscribe(phone_digit{Phone := Self, Digit := Digit}.OnPress)
                set NewSlots += array{UiPress(Item.Body, 520.0 + 80.0 * Place, 631.0, 74.0, 74.0)}
        phone_settings{Root := canvas{Slots := NewSlots}, Phone := Self, Music := NewMusic, Code := NewCode}

# Kleines Handy am Bildschirmrand, 120 x 150. KeyText ist die Beschriftung darunter: "MENU" oder eine Taste.
UiPhoneHint(KeyText:string):canvas =
    Chip := PhoneChip("14296B")
    Chip.Label.Write(KeyText)
    canvas:
        Slots := array:
            UiArea(UiPicture(CarArt.Textures.T_phone_hint, 120.0, 108.0), 0.0, 0.0, 120.0, 108.0)
            UiFree(Chip.Box, 0.0, 0.0, 60.0, 112.0, 0.5, 0.0)
