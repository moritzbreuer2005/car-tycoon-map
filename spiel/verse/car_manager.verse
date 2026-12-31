using { /Fortnite.com/Characters }
using { /Fortnite.com/Devices }
using { /Fortnite.com/Devices/CreativeAnimation }
using { /Fortnite.com/Itemization }
using { /Fortnite.com/Items }
using { /Fortnite.com/Playspaces }
using { /Fortnite.com/UI }
using { /UnrealEngine.com/Itemization }
using { /UnrealEngine.com/Temporary/Diagnostics }
using { /UnrealEngine.com/Temporary/SpatialMath }
using { /Verse.org/Colors }
using { /Verse.org/Random }
using { /Verse.org/SceneGraph }
using { /Verse.org/Simulation }
using { /Verse.org/Verse }

# ============================================================================
# Auto-Tycoon fuer 1 bis 6 Spieler. EIN Manager entscheidet alles, die Geraete zeigen nur an.
#
# Ablauf: Hebel -> Container -> kaufen -> Garage mit Countdown -> oeffnen -> Auto zur Strecke tragen -> Geld holen.
# Zahlen und Namen: car_tables.verse (erzeugt). Gespeichertes: car_save.verse. Anzeige: car_hud.verse.
# Nur der Besitzer kann seinen Platz bedienen. Niemand kann etwas klauen oder verlieren.
# ============================================================================
car_log := class(log_channel){}

car_action := enum{Pull, Buy, Auto, Truck, Track, Seats, Rebirth, Luck, Album, Gift, Convoy, Best, NextCars, ParkFloor}

# Ein Platz auf der Insel, als eigenes Geraet platziert. Alle sechs sind gleich aufgebaut.
# Macht selbst nichts, nur der Manager handelt.
# Text auf ein Schild schreiben und sicher anzeigen (ShowText hat sich in Realistics bewaehrt).
(Sign:billboard_device).Write<public>(Words:message):void =
    Sign.SetText(Words)
    Sign.ShowText()

car_plot := class(creative_device):
    @editable Home:teleporter_device = teleporter_device{}
    @editable PullButton:button_device = button_device{}
    @editable BuyButton:button_device = button_device{}
    @editable AutoButton:button_device = button_device{}
    @editable TruckButton:button_device = button_device{}
    @editable TrackButton:button_device = button_device{}
    @editable SeatsButton:button_device = button_device{}
    @editable RebirthButton:button_device = button_device{}
    @editable LuckButton:button_device = button_device{}
    @editable AlbumButton:button_device = button_device{}
    @editable GiftButton:button_device = button_device{}
    @editable GarageButtons:[]button_device = array{}
    @editable GarageSigns:[]billboard_device = array{}
    @editable OwnerSign:billboard_device = billboard_device{}
    # Hoch ueber der Strecke: der Skin des Besitzers als Riese, darueber Name und Umsatz auf vier Seiten
    @editable Skin:player_reference_device = player_reference_device{}
    @editable SkySigns:[]billboard_device = array{}
    @editable SkyCash:[]billboard_device = array{}
    @editable ContainerSign:billboard_device = billboard_device{}
    @editable PitySign:billboard_device = billboard_device{}
    @editable PadSign:billboard_device = billboard_device{}
    @editable SlotSign:billboard_device = billboard_device{}
    @editable TruckSign:billboard_device = billboard_device{}
    @editable TrackSign:billboard_device = billboard_device{}
    @editable SeatsSign:billboard_device = billboard_device{}
    @editable RebirthSign:billboard_device = billboard_device{}
    # Die Schilder sind Bilder, darauf steht nur der aktuelle Wert.
    @editable MythicSign:billboard_device = billboard_device{}
    @editable TruckLevel:billboard_device = billboard_device{}
    @editable TrackLevel:billboard_device = billboard_device{}
    @editable SeatsLevel:billboard_device = billboard_device{}
    @editable RebirthLevel:billboard_device = billboard_device{}
    @editable LuckSign:billboard_device = billboard_device{}
    @editable GiftSign:billboard_device = billboard_device{}
    # Bildflaechen, deren Bild je nach Zustand wechselt
    @editable GarageFaces:[]creative_prop = array{}
    @editable AutoFace:creative_prop = creative_prop{}
    # Parkplatz in der Strecke: Autos, die gerade nicht fahren, und der Knopf fuer die besten Autos
    @editable ParkedCars:[]creative_prop = array{}
    # Unsichtbare Huelle je Parkplatz, nur da, solange dort ein Auto steht. Reihenfolge wie ParkedCars
    @editable ParkHulls:[]creative_prop = array{}
    @editable BestButton:button_device = button_device{}
    # Zwei Werbeplaetze vor dem Eingang: dort stehen selbst gewaehlte Autos von der Strecke und bringen AdBonus mehr als auf der Strecke
    @editable AdCars:[]creative_prop = array{}
    # Blaettert den Parkplatz weiter, das Schild zeigt die Seite
    @editable ParkButton:button_device = button_device{}
    @editable ParkSign:billboard_device = billboard_device{}
    # Vor dem Pokal: naechstes Parkdeck kaufen, mit Preis und Stufe auf dem Schild
    @editable ParkBuyButton:button_device = button_device{}
    @editable ParkBuySign:billboard_device = billboard_device{}
    @editable ParkBuyLevel:billboard_device = billboard_device{}
    # Unsichtbare Huelle je Platz vor dem Eingang: nur da, solange dort ein Auto steht. Darauf kann man springen.
    @editable AdHulls:[]creative_prop = array{}
    # Infoschild neben jedem Ausstellauto: echtes Bild, Name, Verdienst, Verkaufswert
    @editable AdFaces:[]creative_prop = array{}
    @editable AdInfos:[]billboard_device = array{}
    # Kameras des Vorspanns, eine je Bild in car_intro.verse
    @editable IntroCams:[]gameplay_camera_fixed_point_device = array{}
    # Mitte der Geldplatte und der gruenen Zone vor der Strecke, 30 cm unter dem Boden
    @editable CashPad:creative_prop = creative_prop{}
    @editable DropZone:creative_prop = creative_prop{}
    # Container am Laster, je einer in jeder Garage, und die Sperren vor nicht gekauften Garagen
    @editable Container:creative_prop = creative_prop{}
    @editable GarageBoxes:[]creative_prop = array{}
    @editable GarageLocks:[]creative_prop = array{}
    # Das Auto, das der Besitzer ueber dem Kopf traegt
    @editable CarryCar:creative_prop = creative_prop{}
    # Damit traegt die Figur das kleine Auto mit den Armen ueber dem Kopf
    @editable CarryDevice:carryable_spawner_device = carryable_spawner_device{}
    # Tribuenen in Kaufreihenfolge
    @editable SeatProps:[]creative_prop = array{}
    # Autos auf der Strecke und deren Mitte, 30 cm unter dem Boden. Die Form der Runde steht in TrackShape.
    @editable Cars:[]creative_prop = array{}
    @editable TrackAnchor:creative_prop = creative_prop{}
    # Parkhaus: zwei Decks, der Aufzug und je Stockwerk ein Knopf (Boden zuerst). ParkedCars enthaelt erst den Boden, dann die Decks.
    @editable ParkDecks:[]creative_prop = array{}
    @editable LiftProp:creative_prop = creative_prop{}
    @editable LiftButtons:[]button_device = array{}
    # Schmuck der Strecke, je Ausbaustufe ein Stueck, und die Autos auf der oberen Bahn
    @editable TrackDecor:[]creative_prop = array{}
    @editable UpCars:[]creative_prop = array{}
    var Owner:?car_player = false
    var BoxHomes:[]transform = array{}
    var SignHomes:[]transform = array{}
    # Welches Auto auf welchem Strecken-Modell zu sehen ist, -1 = keins
    var Shown:[]int = array{}
    # Welches Bild gerade auf welcher Garage und auf dem Auto-Schild ist
    var GarageShown:[int]sign_kind = map{}
    var AutoShown:?sign_kind = false
    var ParkShown:[]int = array{}
    # So viele Huellen sind gerade fest
    var HullsUp:int = 0
    var AdShown:[]int = array{}
    var UpShown:[]int = array{}

car_boost := enum{Luck, Magnet, Speed, Cash, Turbo, Party, Bomb}
garage_state := enum{Empty, Busy, Ready}

car_garage := class:
    var State:garage_state = garage_state.Empty
    var Key:int = 0
    var EndsAt:float = 0.0

car_player := class<unique>:
    Player:player
    Hud:car_hud
    Phone:car_phone
    Plot:car_plot
    Bays:[]car_garage
    var Cash:float = 0.0
    var Pad:float = 0.0
    var Counts:[int]int = map{}
    var Found:[int]int = map{}
    var Garages:int = 0
    var Truck:int = 0
    var Track:int = 0
    var Seats:int = 0
    var Rebirths:int = 0
    var SinceLegendary:int = 0
    var SinceMythic:int = 0
    var Pulls:int = 0
    var GiftAt:float = 0.0
    var DailyDay:int = 0
    var DailyStreak:int = 0
    var SinceFinal:int = 0
    var RaceWins:int = 0
    # Grosses Update, gespeichert
    # Fertige Auftraege insgesamt, daraus folgen die Trophaeen
    var QuestDone:int = 0
    # Laufende Nummer, damit neue Auftraege nicht gleich wiederkommen
    var QuestSerial:int = 0
    # Die drei laufenden Auftraege: Art, Ziel, Stand
    var QuestKinds:[]int = array{}
    var QuestNeeds:[]int = array{}
    var QuestHave:[]int = array{}
    # Freigeschaltete Titel (0 bis 19) und der getragene, -1 = keiner
    var Titles:[]int = array{}
    var Title:int = -1
    # Sterne nach dem letzten Rebirth
    var Stars:int = 0
    # Schon bezahlte Belohnungen der Sammlung
    var BookPrizes:[]int = array{}
    # Zaehler, Nummern in car_progress.verse
    var Stats:[int]int = map{}
    # Woche, in der zuletzt ein Wochenauto gefunden wurde
    var WeekWon:int = 0
    # Reserve fuer spaetere Zahlen
    var Extras:[int]int = map{}
    # Nur fuer diese Sitzung
    var Active:logic = false
    var IsNew:logic = false
    # Was gerade faehrt (Schluessel -> Anzahl), der Rest parkt. Leer = die besten.
    var Driving:[int]int = map{}
    var BetterParked:logic = false
    var AtStall:int = -1
    var ParkPage:int = 0
    # 0 normal, 1 schnell, 2 schnell beim Tragen
    var SpeedMode:int = 0
    var SpeedAt:float = 0.0
    var MagnetUntil:float = 0.0
    var SpeedUntil:float = 0.0
    var MagnetBuys:int = 0
    var SpeedBuys:int = 0
    var CashUntil:float = 0.0
    var TurboUntil:float = 0.0
    var CashBuys:int = 0
    var TurboBuys:int = 0
    var MysteryBuys:int = 0
    var PartyBuys:int = 0
    var BombBuys:int = 0
    var RaceSeen:logic = false
    var ParkFloors:int = 0
    # Wunschautos fuer die zwei Plaetze vorne, -1 = automatisch das beste
    var AdPicks:[]int = array{-1, -1}
    var Replay:event() = event(){}
    # Letzter Wagen gefunden: Schluss laeuft, sobald er abgestellt ist
    var EndingDue:logic = false
    var Racing:logic = false
    var Income:float = 0.0
    var OnTrack:int = 0
    # Autos auf den Werbeplaetzen, bestes zuerst
    var AdKeys:[]int = array{}
    var LowestValue:float = 0.0
    # Serie * 10 + Seltenheit
    var Offer:?int = false
    var Carry:?int = false
    var PhoneSwitched:float = -1.0
    var Auto:logic = false
    # Bis dahin haelt sich die Automatik zurueck, weil der Spieler selbst zieht oder kauft
    var AutoHold:float = 0.0
    var AutoSwitched:float = -1.0
    # Worauf die Automatik gerade wartet, sonst leer
    var AutoNote:string = ""
    # Garantierter Container, und seit wann der jetzige da steht
    var OfferSure:logic = false
    var OfferAt:float = 0.0
    # Vom Spieler selbst gezogen: die Automatik wirft diesen Container 30 s lang nicht weg
    var OfferMine:logic = false
    # 0 aus bis 5 laut, wird gespeichert
    var Music:int = 5
    # Staerke des Computergegners, nur fuer diese Sitzung
    var BotLevel:int = BotStart
    var NextPull:float = 0.0
    var LuckUntil:float = 0.0
    var SellUntil:float = 0.0
    var SellKey:int = -1
    var SellAll:logic = false
    var RacePrizeAt:float = 0.0
    # Zuletzt gezeigte Texte, damit Schilder nur bei Aenderung neu geschrieben werden
    var LastPad:string = "-"
    var LastCollect:float = 0.0
    var LastLuck:string = "-"
    var LastGift:string = "-"

# Merkt sich, welcher Knopf auf welchem Platz gedrueckt wurde.
car_press := class:
    Game:car_manager
    Plot:car_plot
    Action:car_action
    OnPressed(Agent:agent):void = Game.Press(Plot, Action, Agent)

car_bay_press := class:
    Game:car_manager
    Plot:car_plot
    Bay:int
    OnPressed(Agent:agent):void = Game.PressBay(Plot, Bay, Agent)

car_lift_press := class:
    Game:car_manager
    Plot:car_plot
    Story:int
    OnPressed(Agent:agent):void = Game.UseLift(Plot, Story, Agent)

car_manager := class(creative_device):
    Logger:log = log{Channel := car_log}
    @editable Plots:[]car_plot = array{}
    # Goldener Konvoi in der Mitte
    @editable ConvoyButton:button_device = button_device{}
    # Gegenueber auf der anderen Seite des Lasters
    @editable ConvoyButton2:button_device = button_device{}
    # Sechs Schilder rund um den Kegel hoch ueber der Mitte, damit man den Konvoi von ueberall sieht
    @editable ConvoySigns:[]billboard_device = array{}
    @editable ConvoyProps:[]creative_prop = array{}
    @editable ConvoyEvery:float = 600.0
    @editable ConvoySeconds:float = 90.0
    @editable ConvoyPullsPerPlayer:int = 12
    # Drag-Rennen: je zwei Autos, Startpunkte und Zielpunkte, zwei Kameras
    @editable RaceBotButton:button_device = button_device{}
    @editable RacePlayerButton:button_device = button_device{}
    @editable RaceSign:billboard_device = billboard_device{}
    @editable RaceCars:[]creative_prop = array{}
    @editable RaceStarts:[]creative_prop = array{}
    @editable RaceEnds:[]creative_prop = array{}
    @editable RaceStartCamera:gameplay_camera_fixed_point_device = gameplay_camera_fixed_point_device{}
    @editable RaceEndCamera:gameplay_camera_fixed_point_device = gameplay_camera_fixed_point_device{}
    @editable Sounds:car_sounds = car_sounds{}
    # Nur zum Testen: alle Wartezeiten durch 10. Vor dem Veroeffentlichen aus!
    @editable FastTest:logic = false
    # Taste fuer das Handy und Tempo ausserhalb des eigenen Platzes
    @editable PhoneKey:input_trigger_device = input_trigger_device{}
    # Das Handy in der Hand: der Verteiler gibt es, jeder Klick damit oeffnet oder schliesst das Menue
    @editable PhoneRemote:signal_remote_manager_device = signal_remote_manager_device{}
    @editable PhoneGranter:item_granter_device = item_granter_device{}
    @editable Boost:movement_modulator_device = movement_modulator_device{}
    # Schub beim Tragen, gleicht einen Teil der Bremse durch das Tragen aus. Staerke am Geraet (47_phone_boost.py)
    @editable CarryBoost:movement_modulator_device = movement_modulator_device{}
    # Vorspann nur beim allerersten Besuch. Zum Testen true: dann bei jedem Beitritt.
    @editable IntroAlways:logic = true
    # Schluss: zwei Kameras am letzten Wagen, eine auf der Hauptstrasse, dazu der Wagen, der dort ins Licht faehrt
    @editable EndCams:[]gameplay_camera_fixed_point_device = array{}
    @editable EndCar:creative_prop = creative_prop{}
    # Server Party: Discokugeln und Konfetti ueber der ganzen Karte
    @editable PartyLights:[]vfx_spawner_device = array{}
    @editable PartyConfetti:[]vfx_creator_device = array{}

    Good:color = MakeColorFromHex("5CFF6B")
    Bad:color = MakeColorFromHex("FF6E62")
    Gold:color = MakeColorFromHex("FFCF4A")

    TickSeconds:float = 0.5
    PullSeconds:float = 1.5
    GiftSeconds:float = 600.0
    LuckSeconds:float = 300.0
    PadRange:float = 260.0
    DropRange:float = 420.0
    StallRange:float = 330.0
    # Getragenes Auto: klein und knapp ueber dem Kopf (Figur-Mitte + 108 cm)
    CarryScale:float = 0.15
    CarryHeight:float = 108.0
    CarryStep:float = 0.12
    # Das Geraet wirkt ohne Zeitgrenze; ab und zu neu, falls die Wirkung durch Neustart der Figur weg ist
    BoostAgain:float = 30.0
    # Hoehe der oberen Bahn und der Parkdecks ueber dem Boden, muss zu den Modellen passen (scripts/make_meshes.py)
    UpTrackHeight:float = 860.0
    DeckHeights:[]float = array{0.0, 580.0, 1000.0}
    # Wo man aus dem Aufzug kommt, von der Mitte der Strecke aus
    LiftExit:vector3 = vector3{X := 0.0, Y := 880.0, Z := 130.0}
    ConvoyTime:float = 120.0
    DailyDays:int = 10
    # Hoehe der Autos ueber den Markern, die 30 cm unter dem Boden stehen
    MarkerLift:float = 32.0

    var People:[player]car_player = map{}
    var Joining:[player]logic = map{}
    var ConvoyOpen:logic = false
    var ConvoyPulls:int = 0
    var ConvoyHelpers:[player]int = map{}
    var RaceBusy:logic = false
    # Server Party: doppeltes Glueck fuer alle bis dahin
    var PartyUntil:float = 0.0
    # Cash Bomb: doppeltes Geld fuer alle bis dahin
    var BombUntil:float = 0.0
    # Wer sie gezuendet hat
    var PartyHost:?player = false
    var BombHost:?player = false
    var RaceWaiting:?car_player = false

    OnBegin<override>()<suspends>:void =
        if (Plots.Length = 0):
            Logger.Print("Keine Plaetze zugewiesen", ?Level := log_level.Error)
            return
        if (FastTest?):
            Logger.Print("FastTest ist AN, Wartezeiten sind verkuerzt", ?Level := log_level.Warning)
        for (Plot : Plots):
            set Plot.BoxHomes = for (Box : Plot.GarageBoxes):
                Box.GetTransform()
            set Plot.SignHomes = for (Sign : Plot.GarageSigns):
                Sign.GetTransform()
            WirePlot(Plot)
            ClearPlot(Plot)
            Protect(Plot.GarageLocks + Plot.SeatProps + Plot.GarageBoxes + Plot.Cars + Plot.GarageFaces + Plot.ParkedCars + Plot.AdCars + Plot.AdHulls + Plot.ParkHulls + Plot.AdFaces + Plot.ParkDecks + Plot.TrackDecor + Plot.UpCars + array{Plot.Container, Plot.CarryCar, Plot.AutoFace, Plot.LiftProp})
        Protect(ConvoyProps + RaceCars + array{EndCar})
        ConvoyButton.InteractedWithEvent.Subscribe(OnConvoyPressed)
        ConvoyButton2.InteractedWithEvent.Subscribe(OnConvoyPressed)
        PhoneKey.PressedEvent.Subscribe(OnHandKey)
        PhoneRemote.PrimarySignalEvent.Subscribe(OnPhoneKey)
        PhoneRemote.SecondarySignalEvent.Subscribe(OnPhoneKey)
        ShowConvoy(false)
        RaceBotButton.InteractedWithEvent.Subscribe(OnRaceBot)
        RacePlayerButton.InteractedWithEvent.Subscribe(OnRacePlayer)
        for (Prop : RaceCars):
            Prop.Hide()
        ShowRaceSign()
        Space := GetPlayspace()
        Space.PlayerAddedEvent().Subscribe(OnPlayerAdded)
        for (P : Space.GetPlayers()):
            OnPlayerAdded(P)
        # Erst jetzt und je Takt nur ein Platz, damit der Start nicht zu viel auf einmal rechnet.
        for (Plot : Plots):
            StartLaps(Plot, Plot.Cars, 0.0)
            StartLaps(Plot, Plot.UpCars, UpTrackHeight)
            Sleep(0.0)
        spawn{SweepItems()}
        ConvoyLoop()

    # Ein zerstoertes Modell wuerde beim naechsten Zugriff alles anhalten.
    Protect(Props:[]creative_prop):void =
        for (Prop : Props):
            set Prop.CanBeDamaged = false

    WirePlot(Plot:car_plot):void =
        Wire(Plot, Plot.PullButton, car_action.Pull)
        Wire(Plot, Plot.BuyButton, car_action.Buy)
        Wire(Plot, Plot.AutoButton, car_action.Auto)
        Wire(Plot, Plot.TruckButton, car_action.Truck)
        Wire(Plot, Plot.TrackButton, car_action.Track)
        Wire(Plot, Plot.SeatsButton, car_action.Seats)
        Wire(Plot, Plot.RebirthButton, car_action.Rebirth)
        Wire(Plot, Plot.LuckButton, car_action.Luck)
        Wire(Plot, Plot.AlbumButton, car_action.Album)
        Wire(Plot, Plot.GiftButton, car_action.Gift)
        Wire(Plot, Plot.BestButton, car_action.Best)
        Wire(Plot, Plot.ParkButton, car_action.NextCars)
        Wire(Plot, Plot.ParkBuyButton, car_action.ParkFloor)
        for (Story -> Button : Plot.LiftButtons):
            Button.InteractedWithEvent.Subscribe(car_lift_press{Game := Self, Plot := Plot, Story := Story}.OnPressed)
        for (Bay -> Button : Plot.GarageButtons):
            Button.InteractedWithEvent.Subscribe(car_bay_press{Game := Self, Plot := Plot, Bay := Bay}.OnPressed)
        if (Plot.GarageButtons.Length <> GaragePrices.Length or Plot.GarageSigns.Length <> GaragePrices.Length):
            Logger.Print("Ein Platz hat nicht genau so viele Garagen wie Preise", ?Level := log_level.Warning)
        if (Plot.GarageFaces.Length <> GaragePrices.Length):
            Logger.Print("Ein Platz hat nicht genau so viele Garagenbilder wie Preise", ?Level := log_level.Warning)

    Wire(Plot:car_plot, Button:button_device, Action:car_action):void =
        Button.InteractedWithEvent.Subscribe(car_press{Game := Self, Plot := Plot, Action := Action}.OnPressed)

    # ------------------------------------------------------------------ Kommen und Gehen

    # Fuer Anwesende und Neue; zweimal aufrufen schadet nicht.
    OnPlayerAdded(Player:player):void =
        if (not Joining[Player]):
            if (set Joining[Player] = true) {}
            spawn{PlayerLife(Player)}

    PlayerLife(Player:player)<suspends>:void =
        race:
            AwaitLeft(Player)
            PlayerWork(Player)
        # Hier ist der Spieler weg. Erst sichern und Platz raeumen, dann vergessen.
        if (Me := People[Player]):
            Leave(Me)
        Forget(Player)

    AwaitLeft(Player:player)<suspends>:void =
        loop:
            Left := GetPlayspace().PlayerRemovedEvent().Await()
            if (Left = Player):
                break

    PlayerWork(Player:player)<suspends>:void =
        Plot := AwaitFreePlot()
        Me := MakePlayer(Player, Plot)
        set Plot.Owner = option{Me}
        if (set People[Player] = Me) {}
        AwaitCharacter(Player)
        CleanHud(Player)
        Plot.Skin.Enable()
        Plot.Skin.Register(Me.Player)
        Me.Hud.Build()
        LoadPlayer(Me)
        set Me.Active = true
        Plot.Home.Teleport(Player)
        Sounds.MusicFor(Player, Me.Music)
        Refresh(Me)
        if (Me.IsNew? or IntroAlways?):
            PlayIntro(Me)
        sync:
            LateWelcome(Me)
            TickLoop(Me)
            PhoneLoop(Me)
            PhoneRefresh(Me)
            PhoneClosed(Me)
            CarryLoop(Me)
            HoldPhone(Me)
            ReplayLoop(Me)
            EndingLoop(Me)

    # Keine Lebensanzeige (niemand kann Schaden nehmen) und in der Leiste nur Faeuste und Handy
    CleanHud(Player:player):void =
        Hidden:[]hud_element_identifier = array{creative_hud_identifier_health{}, creative_hud_identifier_health_numbers{}, creative_hud_identifier_shields{}, creative_hud_identifier_shield_numbers{}}
        GetPlayspace().GetHUDController().HideElementsForPlayer(Player, Hidden)
        ShowBar(Player)
        TwoSlots(Player)

    # Fortnites eigene Leiste ausdruecklich einblenden: eine aeltere Fassung hatte sie ausgeblendet, und das kann nachwirken.
    ShowBar(Player:player):void =
        GetPlayspace().GetHUDController().ShowElementsForPlayer(Player, array{creative_hud_identifier_player_inventory{}, creative_hud_identifier_equipped_item{}})

    # Genau zwei Plaetze: Faeuste und Handy, Reihenfolge egal. Das Feld der Spitzhacke ist in den Insel-Einstellungen aus (bDisableHarvestSlot).
    TwoSlots(Player:player):void =
        for (Bar : Player.FindDescendantComponents(fort_inventory_weapon_hotbar_component)):
            if (not Bar.GetMaxSlots[] = 2):
                Bar.SetMaxSlots(2)

    # Handy und Faeuste, die auf dem Boden liegen (wer geht, laesst sie fallen), verschwinden.
    # Erst wenn sie zweimal hintereinander herumliegen, sonst traefe es ein Handy, das gerade erst vergeben wird.
    SweepItems()<suspends>:void =
        var Before:[]entity = array{}
        loop:
            Sleep(1.5)
            var Lying:[]entity = array{}
            if (World := GetSimulationEntity[]):
                set Lying = for (Item : World.FindDescendantComponents(item_component), not Item.GetParentInventory[], SignalRemoteD_Creative_V1_Legendary[Item.Entity] or Unarmed_Creative_V1_Common[Item.Entity]):
                    Item.Entity
            for (Thing : Lying, Before.Find[Thing]):
                Thing.RemoveFromParent()
            set Before = Lying

    # Das Handy im Slot = Epics Signalfernsteuerung
    FindPhone(Player:player)<transacts><decides>:item_component =
        Found := for (Bar : Player.FindDescendantComponents(fort_inventory_weapon_hotbar_component), Thing : Bar.GetItems(), SignalRemoteD_Creative_V1_Legendary[Thing], Item := Thing.GetComponent[item_component]):
            Item
        Found[0]

    # Faeuste = Epics Gegenstand "Unarmed"
    FindHands(Player:player)<transacts><decides>:item_component =
        Found := for (Bar : Player.FindDescendantComponents(fort_inventory_weapon_hotbar_component), Thing : Bar.GetItems(), Unarmed_Creative_V1_Common[Thing], Item := Thing.GetComponent[item_component]):
            Item
        Found[0]

    # Spitzhacken-Taste: wechselt zwischen Handy und Faeusten. Ohne Handy in der Leiste oeffnet sie das Menue direkt.
    OnHandKey(Agent:agent):void =
        if (Player := player[Agent], Item := FindPhone[Player]):
            if (Item.IsEquipped[]):
                if (Hands := FindHands[Player], Hands.Equip().GetSuccess[]) {} else Item.Unequip()
                if (Me := People[Player], Me.Phone.IsOpen()?):
                    Me.Phone.Close()
            else:
                Item.Equip()
        else:
            OnPhoneKey(Agent)

    # Ergaenzt nur, was fehlt. Die Leiste NIE leeren: in beiden Fassungen, die das taten, war das Handy im Spiel nicht zu sehen (30.12.2026).
    # Nach Start, Vorspann, Rennen und Tragen kommt das Handy von selbst in die Hand, danach entscheidet der Spieler.
    HoldPhone(Me:car_player)<suspends>:void =
        var Fresh:logic = true
        var Tries:int = 0
        loop:
            if (not Me.Carry?, not Me.Racing?, Character := Me.Player.GetFortCharacter[], Character.IsActive[]):
                TwoSlots(Me.Player)
                if (FindHands[Me.Player], FindPhone[Me.Player]):
                    set Tries = 0
                else if (Tries < 8):
                    set Tries += 1
                    set Fresh = true
                    if (not FindHands[Me.Player]):
                        for (Bar : Me.Player.FindDescendantComponents(fort_inventory_weapon_hotbar_component)):
                            Bar.AddItem(Unarmed_Creative_V1_Common{})
                        Sleep(0.3)
                    if (not FindPhone[Me.Player]):
                        PhoneGranter.GrantItem(Me.Player)
                        Sleep(0.5)
                    HandsText := if (FindHands[Me.Player]) then "ja" else "NEIN"
                    HeldText := if (FindPhone[Me.Player]) then "ja" else "NEIN"
                    All := for (Bar : Me.Player.FindDescendantComponents(fort_inventory_weapon_hotbar_component), Thing : Bar.GetItems()):
                        Thing
                    Logger.Print("Leiste ergaenzt: Faeuste {HandsText}, Handy {HeldText}, Teile {All.Length}", ?Level := log_level.Warning)
                if (Fresh?, Item := FindPhone[Me.Player]):
                    ShowBar(Me.Player)
                    if (not Item.IsEquipped[]):
                        Item.Equip()
                    set Fresh = false
            else:
                set Fresh = true
            Sleep(1.0)

    # Der Vorspann laeuft neben dem Handy, sonst gingen dort solange alle Knoepfe verloren.
    ReplayLoop(Me:car_player)<suspends>:void =
        loop:
            Me.Replay.Await()
            if (not Me.Racing?):
                PlayIntro(Me)
                Refresh(Me)
                # Wer die Geschichte schon beendet hat, sieht danach auch den Schluss.
                if (Me.Found[Quotient[FinalKey, 10]]):
                    set Me.EndingDue = true
            Sleep(0.0)

    # ------------------------------------------------------------------ Schluss

    EndingLoop(Me:car_player)<suspends>:void =
        loop:
            Sleep(1.0)
            if (Me.EndingDue?, not Me.Carry?, not Me.Racing?):
                set Me.EndingDue = false
                Sleep(1.5)
                if (not Me.Racing?):
                    PlayEnding(Me)
                    Refresh(Me)

    PlayEnding(Me:car_player)<suspends>:void =
        Shots := EndingShots()
        var Cameras:[]gameplay_camera_fixed_point_device = array{}
        if (One := EndCams[0], Two := EndCams[1], Road := EndCams[2], Yard := Me.Plot.IntroCams[0], Track := Me.Plot.IntroCams[3]):
            set Cameras = array{One, Two, Yard, Track, Road}
        if (Cameras.Length < Shots.Length):
            Logger.Print("Kameras fuer den Schluss fehlen, er wird uebersprungen", ?Level := log_level.Warning)
            return
        Me.Phone.Close()
        Ui := intro_ui{Player := Me.Player}
        set Me.Racing = true
        if (RaceWaiting? = Me):
            set RaceWaiting = false
            ShowRaceSign()
        Me.Hud.RaceMode(true)
        Ui.Open()
        race:
            Ui.SkipPressed.Await()
            block:
                for (Index -> Shot : Shots, Camera := Cameras[Index]):
                    Camera.AddTo(Me.Player)
                    if (Before := Cameras[Index - 1]):
                        Before.RemoveFrom(Me.Player)
                    Ui.Show(Shot)
                    if (Index = Shots.Length - 1):
                        spawn{LastRide()}
                        sync:
                            HoldShot(Me, Camera, Shot.Seconds)
                            block:
                                Sleep(Shot.Seconds - 2.5)
                                Ui.FadeToLight(2.4)
                    else:
                        HoldShot(Me, Camera, Shot.Seconds)
                Ui.Credits()
        Ui.Close()
        for (Camera : Cameras):
            Camera.RemoveFrom(Me.Player)
        Me.Hud.RaceMode(false)
        set Me.Racing = false

    # Der letzte Wagen faehrt die Hauptstrasse hinunter. Sehen alle, die gerade dort stehen.
    var RideNumber:int = 0
    LastRide()<suspends>:void =
        set RideNumber += 1
        Mine := RideNumber
        Start := vector3{X := 0.0, Y := -1500.0, Z := 4.0}
        Facing := MakeRotationFromYawPitchRollDegrees(-90.0, 0.0, 0.0)
        DressCar(EndCar, FinalKey, true, wheel_kind.Racing)
        if (EndCar.TeleportTo[Start, Facing]) {}
        EndCar.Show()
        EndCar.MoveTo(vector3{X := 0.0, Y := -9000.0, Z := 4.0}, Facing, 7.0)
        if (Mine = RideNumber):
            EndCar.Hide()

    # ------------------------------------------------------------------ Vorspann

    # Kamerafahrt ueber den eigenen Platz mit Geschichte und Anleitung, mit SKIP jederzeit zu Ende.
    PlayIntro(Me:car_player)<suspends>:void =
        Plot := Me.Plot
        Shots := IntroShots()
        if (Plot.IntroCams.Length < Shots.Length):
            Logger.Print("Dem Platz fehlen Kameras fuer den Vorspann, er wird uebersprungen", ?Level := log_level.Warning)
            return
        for (Camera : Plot.IntroCams):
            Camera.RemoveFrom(Me.Player)
        Ui := intro_ui{Player := Me.Player}
        # Waehrenddessen kein Handy und kein Rennen
        set Me.Racing = true
        if (RaceWaiting? = Me):
            set RaceWaiting = false
            ShowRaceSign()
        Me.Hud.RaceMode(true)
        Ui.Open()
        race:
            Ui.SkipPressed.Await()
            RunIntro(Me, Ui, Shots)
        Ui.Close()
        for (Camera : Plot.IntroCams):
            Camera.RemoveFrom(Me.Player)
        # Beim zweiten Ansehen stehen vielleicht schon echte Container da.
        if (not Me.Offer?):
            Plot.Container.Hide()
        for (Index -> Box : Plot.GarageBoxes):
            if (Bay := Me.Bays[Index], Bay.State <> garage_state.Empty) then Box.Show() else Box.Hide()
        Me.Hud.RaceMode(false)
        set Me.Racing = false

    RunIntro(Me:car_player, Ui:intro_ui, Shots:[]intro_shot)<suspends>:void =
        for (Index -> Shot : Shots, Camera := Me.Plot.IntroCams[Index]):
            Camera.AddTo(Me.Player)
            if (Before := Me.Plot.IntroCams[Index - 1]):
                Before.RemoveFrom(Me.Player)
            Ui.Show(Shot)
            # Zum Zeigen: Container am Kran, danach in der ersten Garage
            if (Index = 1):
                Me.Plot.Container.Show()
                Sounds.LeverFor(Me.Player)
            else if (Index = 2, Box := Me.Plot.GarageBoxes[0]):
                Me.Plot.Container.Hide()
                Box.Show()
            else if (Index = 3, Box := Me.Plot.GarageBoxes[0]):
                Box.Hide()
            else if (Index = 4):
                Sounds.CashFor(Me.Player)
            HoldShot(Me, Camera, Shot.Seconds)

    # Bekommt der Spieler mitten im Bild eine neue Figur (Beitritt in ein laufendes Spiel), verliert er die Kamera. Dann neu setzen.
    HoldShot(Me:car_player, Camera:gameplay_camera_fixed_point_device, Seconds:float)<suspends>:void =
        EndsAt := GetSimulationElapsedTime() + Seconds
        var Seen:?fort_character = option{Me.Player.GetFortCharacter[]}
        loop:
            if (GetSimulationElapsedTime() >= EndsAt):
                break
            if (Character := Me.Player.GetFortCharacter[], Character.IsActive[], not Seen? = Character):
                set Seen = option{Character}
                Camera.RemoveFrom(Me.Player)
                Camera.AddTo(Me.Player)
            Sleep(0.1)

    AwaitFreePlot()<suspends>:car_plot =
        loop:
            for (Plot : Plots, not Plot.Owner?):
                return Plot
            Sleep(0.5)

    AwaitCharacter(Player:player)<suspends>:void =
        var LastBody:?fort_character = false
        var Calm:int = 0
        loop:
            # Ohne Player.IsActive[] saehe ein alter Spielstand wie ein neuer Spieler aus.
            # Wer in ein laufendes Spiel kommt, bekommt manchmal kurz hintereinander zwei Figuren: erst weiter, wenn eine 1 s bleibt.
            if (Player.IsActive[], Character := Player.GetFortCharacter[], Character.IsActive[]):
                if (LastBody? = Character):
                    set Calm += 1
                else:
                    set LastBody = option{Character}
                    set Calm = 0
            else:
                set Calm = 0
            if (Calm >= 10):
                break
            Sleep(0.1)

    MakePlayer(Player:player, Plot:car_plot):car_player =
        car_player:
            Player := Player
            Hud := car_hud{Player := Player}
            Phone := car_phone{Player := Player}
            Plot := Plot
            Bays := for (Price : GaragePrices):
                car_garage{}

    Leave(Me:car_player):void =
        if (Me.Active?):
            Save(Me)
        set Me.Active = false
        Me.Hud.Remove()
        Me.Phone.Close()
        set Me.Plot.Owner = false
        ClearPlot(Me.Plot)
        if (RaceWaiting? = Me):
            set RaceWaiting = false
            ShowRaceSign()

    Forget(Player:player):void =
        var KeptPeople:[player]car_player = map{}
        for (Key -> Value : People, Key <> Player):
            if (set KeptPeople[Key] = Value) {}
        set People = KeptPeople
        var KeptJoining:[player]logic = map{}
        for (Key -> Value : Joining, Key <> Player):
            if (set KeptJoining[Key] = Value) {}
        set Joining = KeptJoining
        var KeptHelpers:[player]int = map{}
        for (Key -> Value : ConvoyHelpers, Key <> Player):
            if (set KeptHelpers[Key] = Value) {}
        set ConvoyHelpers = KeptHelpers

    # ------------------------------------------------------------------ Speichern

    LoadPlayer(Me:car_player):void =
        Now := GetSecondsSinceEpoch()
        if (Old := LoadCarSave[Me.Player], Old.LastSeen > 0.0):
            set Me.Cash = Old.Cash
            set Me.Pad = Old.Pad
            set Me.Counts = Old.Counts
            set Me.Found = Old.Found
            set Me.Garages = Limit(Old.Garages, GaragePrices.Length)
            set Me.Truck = Limit(Old.Truck, TruckPrices.Length)
            set Me.Track = Limit(Old.Track, TrackPrices.Length)
            set Me.Seats = Limit(Old.Seats, SeatPrices.Length)
            set Me.Rebirths = Limit(Old.Rebirths, RebirthPrices.Length + 1)
            set Me.SinceLegendary = Old.SinceLegendary
            set Me.SinceMythic = Old.SinceMythic
            set Me.Pulls = Old.Pulls
            set Me.GiftAt = Old.GiftAt
            set Me.DailyDay = Old.DailyDay
            set Me.DailyStreak = Old.DailyStreak
            set Me.RaceWins = Old.RaceWins
            set Me.AdPicks = array{Old.AdPicks[0] or -1, Old.AdPicks[1] or -1}
            set Me.MagnetBuys = Old.MagnetBuys
            set Me.SpeedBuys = Old.SpeedBuys
            set Me.SinceFinal = Old.SinceFinal
            set Me.CashBuys = Old.CashBuys
            set Me.TurboBuys = Old.TurboBuys
            set Me.MysteryBuys = Old.MysteryBuys
            set Me.PartyBuys = Old.PartyBuys
            set Me.BombBuys = Old.BombBuys
            set Me.RaceSeen = Old.RaceSeen
            set Me.ParkFloors = Limit(Old.ParkFloors, ParkPrices.Length)
            set Me.QuestDone = Old.QuestDone
            set Me.QuestSerial = Old.QuestSerial
            set Me.QuestKinds = Old.QuestKinds
            set Me.QuestNeeds = Old.QuestNeeds
            set Me.QuestHave = Old.QuestHave
            set Me.Titles = Old.Titles
            set Me.Title = Old.Title
            set Me.Stars = Old.Stars
            set Me.BookPrizes = Old.BookPrizes
            set Me.Stats = Old.Stats
            set Me.WeekWon = Old.WeekWon
            set Me.Extras = Old.Extras
            set Me.Music = Limit(Old.MusicLevel, 6)
            for (Key : Old.Pending):
                AddCar(Me, Key)
            Recalculate(Me)
            # Offline-Geld, danach sofort sichern, damit es nicht zweimal kommt.
            Away := Max(0.0, Min(Now - Old.LastSeen, OfflineMinutes * 60.0))
            Earned := Away * Me.Income * OfflineShare
            if (Away > 60.0, Earned > 1.0):
                set Me.Cash += Earned
                EarnedText := FormatCash(Earned)
                Me.Hud.Toast("WELCOME BACK", "Your cars earned {EarnedText} while you were away", Good, 5.0)
        else:
            set Me.IsNew = true
            set Me.Cash = StartCash
            AddCar(Me, StartCarKey)
            Recalculate(Me)
        Save(Me)

    Limit(Level:int, Steps:int)<transacts>:int = Max(0, Min(Level, Steps - 1))

    Save(Me:car_player):void =
        var Pending:[]int = for (Bay : Me.Bays, Bay.State <> garage_state.Empty):
            Bay.Key
        if (Key := Me.Carry?):
            set Pending += array{Key}
        New := car_save:
            Cash := Me.Cash
            Pad := Me.Pad
            Counts := Me.Counts
            Found := Me.Found
            Pending := Pending
            Garages := Me.Garages
            Truck := Me.Truck
            Track := Me.Track
            Seats := Me.Seats
            Rebirths := Me.Rebirths
            SinceLegendary := Me.SinceLegendary
            SinceMythic := Me.SinceMythic
            Pulls := Me.Pulls
            LastSeen := GetSecondsSinceEpoch()
            GiftAt := Me.GiftAt
            DailyDay := Me.DailyDay
            DailyStreak := Me.DailyStreak
            RaceWins := Me.RaceWins
            AdPicks := Me.AdPicks
            MagnetBuys := Me.MagnetBuys
            SpeedBuys := Me.SpeedBuys
            CashBuys := Me.CashBuys
            TurboBuys := Me.TurboBuys
            MysteryBuys := Me.MysteryBuys
            PartyBuys := Me.PartyBuys
            BombBuys := Me.BombBuys
            RaceSeen := Me.RaceSeen
            ParkFloors := Me.ParkFloors
            SinceFinal := Me.SinceFinal
            MusicLevel := Me.Music
            QuestDone := Me.QuestDone
            QuestSerial := Me.QuestSerial
            QuestKinds := Me.QuestKinds
            QuestNeeds := Me.QuestNeeds
            QuestHave := Me.QuestHave
            Titles := Me.Titles
            Title := Me.Title
            Stars := Me.Stars
            BookPrizes := Me.BookPrizes
            Stats := Me.Stats
            WeekWon := Me.WeekWon
            Extras := Me.Extras
        if (StoreCarSave[Me.Player, New]) {}

    # Nach der Meldung ueber das Offline-Geld, damit beide zu lesen sind.
    LateWelcome(Me:car_player)<suspends>:void =
        Sleep(6.0)
        Welcome(Me)

    # ------------------------------------------------------------------ Kalender: zehn Tage, danach von vorn

    Today()<transacts>:int = Floor[GetSecondsSinceEpoch() / 86400.0] or 0

    DailyReady(Me:car_player)<decides><transacts>:void = Today() > Me.DailyDay

    # Welcher Tag des Kalenders als Naechstes dran ist, 1 bis 10
    DailyNext(Me:car_player)<transacts>:int = (Mod[Me.DailyStreak, DailyDays] or 0) + 1

    DailyCash(Me:car_player, Day:int)<transacts>:float = Max(500.0, Me.Income * 60.0 * (4.0 + 1.0 * Day))

    # Nur ein Hinweis, abgeholt wird im Handy unter REWARDS.
    Welcome(Me:car_player):void =
        if (DailyReady[Me]):
            Me.Hud.Banner("DAILY REWARD", "Day {DailyNext(Me)} is ready! Open your phone and tap REWARDS", Gold, 7.0)

    # Ein verpasster Tag setzt die Reihe nicht zurueck.
    TakeDaily(Me:car_player):void =
        if (DailyReady[Me]):
            Day := DailyNext(Me)
            Reward := DailyCash(Me, Day)
            set Me.DailyDay = Today()
            set Me.DailyStreak += 1
            set Me.Cash += Reward
            Sounds.GiftFor(Me.Player)
            RewardText := FormatCash(Reward)
            Me.Hud.ShowReward("+{RewardText}", "DAY {Day}")
            if (Day = 5):
                GiveCar(Me, 2, 0)
            else if (Day = DailyDays):
                GiveCar(Me, 4, 0)
            Save(Me)
        else:
            Deny(Me, "DAILY REWARD", "Come back tomorrow for day {DailyNext(Me)}", 2.5)

    # ------------------------------------------------------------------ Takt eines Spielers

    TickLoop(Me:car_player)<suspends>:void =
        var LastTick:float = GetSimulationElapsedTime()
        var NextSave:float = LastTick + 15.0
        loop:
            Sleep(TickSeconds)
            Now := GetSimulationElapsedTime()
            set Me.Pad += CashRate(Me) * (Now - LastTick)
            set LastTick = Now
            CheckBays(Me, Now)
            CheckBoosts(Me, Now)
            CheckPosition(Me)
            if (Me.Auto?):
                AutoStep(Me, Now)
            ShowLiveSigns(Me, Now)
            Me.Hud.ShowMoney(Me.Cash, CashRate(Me), LuckText(Me))
            Me.Hud.ShowHint(NextHint(Me, Now))
            Me.Hud.ShowGoal(GoalLine(Me), GoalShare(Me))
            ShowMissing(Me, Now)
            Me.Hud.ShowBoosts(BoostLines(Me, Now))
            if (Now >= NextSave):
                set NextSave = Now + 15.0
                Save(Me)

    # Ab dem letzten Rebirth: was in der Sammlung noch fehlt, haeufige zuerst, alle fuenf Sekunden die naechsten.
    ShowMissing(Me:car_player, Now:float):void =
        if (Me.Rebirths >= FinalRebirth):
            Missing := for (Rarity -> RarityName : RarityNames, Car := 0..NormalCars - 1, not Me.Found[Car * 10 + Rarity]):
                Car * 100 + Rarity * 10
            Pages := Max(1, Ceil(Missing.Length / UiMissRows) or 1)
            Page := Mod[Floor[Now / 5.0], Pages] or 0
            Shown := for (Index -> Key : Missing, Quotient[Index, UiMissRows] = Page):
                Key
            Me.Hud.ShowMissing(Shown, Missing.Length)

    # Geld, Glueck und Geschenk aendern sich mit der Zeit.
    ShowLiveSigns(Me:car_player, Now:float):void =
        PadText := FormatCash(Me.Pad)
        if (PadText <> Me.LastPad):
            set Me.LastPad = PadText
            Me.Plot.PadSign.Write(CarText(PadText))
        # Restzeit, sonst der Preis
        LuckLine := if (Me.LuckUntil > Now) then FormatTime(Me.LuckUntil - Now) else FormatCash(LuckPrice(Me))
        if (LuckLine <> Me.LastLuck):
            set Me.LastLuck = LuckLine
            Me.Plot.LuckSign.Write(CarText(LuckLine))
        GiftLeft := Me.GiftAt - GetSecondsSinceEpoch()
        GiftLine := if (GiftLeft > 0.0) then FormatTime(GiftLeft) else "OPEN"
        if (GiftLine <> Me.LastGift):
            set Me.LastGift = GiftLine
            Me.Plot.GiftSign.Write(CarText(GiftLine))

    CheckBays(Me:car_player, Now:float):void =
        for (Index -> Bay : Me.Bays, Bay.State = garage_state.Busy):
            if (Now >= Bay.EndsAt):
                set Bay.State = garage_state.Ready
                # Die Automatik oeffnet nach dem ersten Rebirth selbst, dann still.
                if (not Me.Auto? or Me.Rebirths < 1):
                    Sounds.ReadyFor(Me.Player)
            ShowBaySign(Me, Index)

    # Geldplatte und gruene Zone ueber den Abstand, damit kein Geraet falsch eingestellt sein kann.
    CheckPosition(Me:car_player):void =
        if (Character := Me.Player.GetFortCharacter[], Character.IsActive[]):
            Here := Character.GetTransform().Translation
            if (Me.Pad >= 1.0, Near[Here, Me.Plot.CashPad, PadRange]):
                set Me.Cash += Me.Pad
                set Me.Pad = 0.0
                # Nur beim Betreten der Platte, nicht dauernd beim Stehen.
                Now := GetSimulationElapsedTime()
                if (Now - Me.LastCollect > 3.0):
                    Sounds.CashFor(Me.Player)
                set Me.LastCollect = Now
            if (Key := Me.Carry?, Near[Here, Me.Plot.DropZone, DropRange]):
                set Me.Carry = false
                Me.Hud.EndHold()
                AddCar(Me, Key)
                Changed(Me)
            CheckStall(Me, Here)
            CheckSpeed(Me, Here)

    # Der Magnet holt das Geld von der Platte, egal wo man ist. Laeuft ein Boost ab, sagt es eine Meldung.
    CheckBoosts(Me:car_player, Now:float):void =
        if (Me.MagnetUntil > 0.0):
            set Me.Cash += Me.Pad
            set Me.Pad = 0.0
            if (Now >= Me.MagnetUntil):
                set Me.MagnetUntil = 0.0
                Me.Hud.Toast("MAGNET IS OVER", "Buy it again in your phone: BOOSTS", Gold, 3.0)
        if (Me.SpeedUntil > 0.0, Now >= Me.SpeedUntil):
            set Me.SpeedUntil = 0.0
            Me.Hud.Toast("SPEED IS OVER", "Buy it again in your phone: BOOSTS", Gold, 3.0)
        if (Me.CashUntil > 0.0, Now >= Me.CashUntil):
            set Me.CashUntil = 0.0
            Refresh(Me)
            Me.Hud.Toast("CASH RUSH IS OVER", "Buy it again in your phone: BOOSTS", Gold, 3.0)
        if (Me.TurboUntil > 0.0, Now >= Me.TurboUntil):
            set Me.TurboUntil = 0.0
            Me.Hud.Toast("GARAGE TURBO IS OVER", "Buy it again in your phone: BOOSTS", Gold, 3.0)

    # Wer neben ein geparktes Auto tritt, sieht einmal, was es ist. Auch auf fremden Plaetzen, zum Angeben.
    CheckStall(Me:car_player, Here:vector3):void =
        var Found:int = -1
        var FoundKey:int = -1
        for (Number -> Plot : Plots, Plot.Owner?, DistanceXY(Here, Plot.TrackAnchor.GetTransform().Translation) < 1900.0):
            for (Index -> Key : Plot.ParkShown, Prop := Plot.ParkedCars[Index]):
                There := Prop.GetTransform().Translation
                if (DistanceXY(Here, There) < StallRange, Abs(Here.Z - There.Z) < 300.0):
                    set Found = Number * 1000 + Index
                    set FoundKey = Key
        if (Found <> Me.AtStall):
            set Me.AtStall = Found
            if (Key := KeyIn[FoundKey], Car := Quotient[Key, 100], Rarity := Quotient[Mod[Key, 100], 10], Name := CarNames[Car], RarityName := RarityNames[Rarity], Value := KeyValues[Key], LevelName := MergeNames[Mod[Key, 10]]):
                ValueText := FormatCash(Value)
                Mine := if (Plots[Quotient[Found, 1000]].Owner? = Me) then true else false
                Me.Hud.Toast("{LevelName} {Name}", if (Mine?) then "{RarityName}, parked. Would earn {ValueText}/s on the track" else "{RarityName}, worth {ValueText}/s. Collect cars and show yours too!", Gold, 2.5)

    KeyIn(Key:int)<decides><transacts>:int =
        Key >= 0
        Key

    # Ausserhalb des eigenen Platzes laeuft man schneller, mit dem Boost oder ab FastRebirth ueberall.
    # Wer ein Auto traegt, bekommt stattdessen den staerkeren Schub, der die Bremse durch das Tragen aufhebt. Nie beide zusammen.
    CheckSpeed(Me:car_player, Here:vector3):void =
        Now := GetSimulationElapsedTime()
        Door := Me.Plot.CashPad.GetTransform().Translation
        Far := Me.Plot.TrackAnchor.GetTransform().Translation
        Middle := (Door.X + Far.X) / 2.0
        Outside := if (Abs(Here.X - Middle) > 4300.0 or Abs(Here.Y - Far.Y) > 3150.0) then true else false
        Mode := if (Me.Carry?) then 2 else if (Outside? or Me.SpeedUntil > Now or Me.Rebirths >= FastRebirth) then 1 else 0
        if (Mode <> Me.SpeedMode):
            if (Me.SpeedMode = 1):
                Boost.Deactivate(Me.Player)
            else if (Me.SpeedMode = 2):
                CarryBoost.Deactivate(Me.Player)
            set Me.SpeedMode = Mode
            set Me.SpeedAt = 0.0
        if (Mode > 0, Now >= Me.SpeedAt):
            set Me.SpeedAt = Now + BoostAgain
            if (Mode = 1) then Boost.Activate(Me.Player) else CarryBoost.Activate(Me.Player)

    # Abstand flach gemessen, die Marker stehen unter dem Boden.
    Near(Here:vector3, Marker:creative_prop, Range:float)<decides><transacts>:void =
        Marker.IsValid[]
        There := Marker.GetTransform().Translation
        DistanceXY(Here, There) < Range
        Abs(Here.Z - There.Z) < 400.0

    # ------------------------------------------------------------------ Knoepfe

    # Rote Meldung mit Ton: das geht gerade nicht.
    Deny(Me:car_player, Title:string, Line:string, Seconds:float):void =
        Me.Hud.Toast(Title, Line, Bad, Seconds)
        Sounds.DeniedFor(Me.Player)

    Press(Plot:car_plot, Action:car_action, Agent:agent):void =
        if (Player := player[Agent], Me := People[Player], Me.Active?):
            if (Plot.Owner? = Me):
                case (Action):
                    car_action.Pull =>
                        TakeOver(Me)
                        Pull(Me)
                    car_action.Buy =>
                        TakeOver(Me)
                        Buy(Me)
                    car_action.Auto => ToggleAuto(Me)
                    car_action.Truck => UpgradeTruck(Me)
                    car_action.Track => UpgradeTrack(Me)
                    car_action.Seats => UpgradeSeats(Me)
                    car_action.Rebirth => DoRebirth(Me)
                    car_action.Luck => BuyLuck(Me)
                    car_action.Album => ShowAlbum(Me)
                    car_action.Gift => TakeGift(Me)
                    car_action.Best => EquipBest(Me)
                    car_action.NextCars => NextParked(Me)
                    car_action.ParkFloor => BuyParking(Me)
                    car_action.Convoy => {}
            else:
                Deny(Me, "NOT YOUR PLOT", "Your own plot has your name on the sign", 2.5)

    PressBay(Plot:car_plot, Index:int, Agent:agent):void =
        if (Player := player[Agent], Me := People[Player], Me.Active?):
            if (not Plot.Owner? = Me):
                Deny(Me, "NOT YOUR PLOT", "Your own plot has your name on the sign", 2.5)
            else if (Index > Me.Garages + 1):
                Deny(Me, "LOCKED", "Buy the garage before this one first", 2.5)
            else if (Index > Me.Garages):
                BuyGarage(Me)
            else if (Bay := Me.Bays[Index]):
                case (Bay.State):
                    garage_state.Empty => Deny(Me, "EMPTY", "Buy a container from the truck first", 2.0)
                    garage_state.Busy => Deny(Me, "STILL UNLOADING", "Come back when the sign says READY", 2.0)
                    garage_state.Ready => OpenBay(Me, Index, Bay)

    # Aufzug: ein Stockwerk hoeher, vom obersten wieder nach unten. Alle duerfen mitfahren und die Autos ansehen.
    UseLift(Plot:car_plot, Story:int, Agent:agent):void =
        if (Player := player[Agent], Me := People[Player], Me.Active?, Owner := Plot.Owner?, Character := Player.GetFortCharacter[]):
            if (Owner.ParkFloors < 1):
                Deny(Me, "NO UPPER FLOOR YET", if (Owner = Me) then "Buy a parking floor at the sign in front of the trophy" else "The owner has to build it first", 3.0)
            else:
                Next := if (Story >= Owner.ParkFloors) then 0 else Story + 1
                Anchor := Plot.TrackAnchor.GetTransform()
                Up := vector3{X := 0.0, Y := 0.0, Z := (DeckHeights[Next] or 0.0) + 30.0}
                if (Character.TeleportTo[Anchor.Translation + Anchor.Rotation.RotateVector(LiftExit) + Up, Anchor.Rotation]):
                    Sounds.GarageOpenFor(Player)
                    Me.Hud.Toast(if (Next = 0) then "GROUND FLOOR" else "FLOOR {Next}", "Parking", Gold, 1.5)

    # ------------------------------------------------------------------ Container

    Luck(Me:car_player)<transacts>:float =
        Base := TruckLuck[Me.Truck] or 1.0
        Doubled := if (Me.LuckUntil > GetSimulationElapsedTime()) then 2.0 else 1.0
        Party := if (PartyUntil > GetSimulationElapsedTime()) then 2.0 else 1.0
        Base * (1.0 + RebirthBonus * Me.Rebirths) * (1.0 + 0.01 * Me.Found.Length) * Doubled * Party

    LuckText(Me:car_player)<transacts>:string =
        Tenths := Floor[Luck(Me) * 10.0] or 10
        Whole := Quotient[Tenths, 10] or 1
        Rest := Mod[Tenths, 10] or 0
        "{Whole}.{Rest}"

    # Serie * 10 + Seltenheit. MinRarity hebt schlechtere Ergebnisse an. Sonderfarben gibt es erst ab ihrem Rebirth.
    Draw(MyLuck:float, MinRarity:int, Rebirths:int)<transacts>:int =
        var Total:float = 0.0
        var Weights:[]tuple(int, float) = array{}
        for (Series -> SeriesWeight : SeriesWeights, SeriesPower := SeriesLuckPowers[Series], Rarity -> RarityWeight : RarityWeights, RarityPower := RarityLuckPowers[Rarity], Rebirths >= RarityRebirths[Rarity]):
            Weight := SeriesWeight * Pow(MyLuck, SeriesPower) * RarityWeight * Pow(MyLuck, RarityPower)
            set Total += Weight
            set Weights += array{(Series * 10 + Max(Rarity, MinRarity), Weight)}
        var Point:float = GetRandomFloat(0.0, Total)
        var Result:int = MinRarity
        var Done:logic = false
        for (Entry : Weights, not Done?):
            set Result = Entry(0)
            set Point -= Entry(1)
            if (Point <= 0.0):
                set Done = true
        Result

    OfferPrice(Offer:int)<decides><transacts>:float = ContainerPrices[Quotient[Offer, 10]][Mod[Offer, 10]]

    OfferName(Offer:int)<transacts>:string =
        Series := SeriesNames[Quotient[Offer, 10]] or "?"
        Rarity := RarityNames[Mod[Offer, 10]] or "?"
        "{Rarity} {Series}"

    AutoRuns(Me:car_player)<decides><transacts>:void =
        Me.Auto?
        GetSimulationElapsedTime() >= Me.AutoHold

    # Die eigene Hand hat Vorrang: Automatik kurz anhalten und ihre Wartezeit am Hebel aufheben, sonst geht der Druck ins Leere.
    TakeOver(Me:car_player):void =
        if (AutoRuns[Me]):
            set Me.NextPull = 0.0
        set Me.AutoHold = GetSimulationElapsedTime() + 8.0

    # Ein nicht gekaufter Container geht dabei in die Presse. Ziehen ist immer kostenlos.
    Pull(Me:car_player):void =
        Now := GetSimulationElapsedTime()
        if (Now >= Me.NextPull):
            set Me.NextPull = Now + PullSeconds
            set Me.Pulls += 1
            if (not AutoRuns[Me]):
                Sounds.LeverFor(Me.Player)
            set Me.SinceLegendary += 1
            set Me.SinceMythic += 1
            MinRarity := if (Me.SinceMythic >= PityMythic) then 4 else if (Me.SinceLegendary >= PityLegendary) then 3 else 0
            Offer := Draw(Luck(Me), MinRarity, Me.Rebirths)
            # Der Zaehler springt nur nach der Garantie zurueck, nicht bei einem Gluecksfund davor.
            # Sind beide faellig, kommt erst Mythic. Legendary bleibt faellig und kommt beim naechsten Zug.
            if (MinRarity = 4):
                set Me.SinceMythic = 0
            else if (MinRarity = 3):
                set Me.SinceLegendary = 0
            set Me.OfferSure = if (MinRarity > 0) then true else false
            set Me.OfferAt = Now
            set Me.OfferMine = if (AutoRuns[Me]) then false else true
            set Me.Offer = option{Offer}
            ShowOffer(Me)

    ShowOffer(Me:car_player):void =
        if (Offer := Me.Offer?, Price := OfferPrice[Offer]):
            DressContainer(Me.Plot.Container, Offer)
            Me.Plot.Container.Show()
            Name := OfferName(Offer)
            PriceText := FormatCash(Price)
            Me.Plot.ContainerSign.Write(CarText("{Name}\n{PriceText}"))
        else:
            Me.Plot.Container.Hide()
            Me.Plot.ContainerSign.Write(CarText("READY\nPULL THE LEVER"))
        ToLegendary := Max(1, PityLegendary - Me.SinceLegendary)
        ToMythic := Max(1, PityMythic - Me.SinceMythic)
        Me.Plot.PitySign.Write(CarText("{ToLegendary}"))
        Me.Plot.MythicSign.Write(CarText("{ToMythic}"))

    FreeBay(Me:car_player)<decides><transacts>:int =
        var Free:?int = false
        for (Index -> Bay : Me.Bays, Index <= Me.Garages, Bay.State = garage_state.Empty, not Free?):
            set Free = option{Index}
        Free?

    Buy(Me:car_player):void =
        if (Offer := Me.Offer?, Price := OfferPrice[Offer]):
            if (Me.Cash < Price):
                Missing := FormatCash(Price - Me.Cash)
                Deny(Me, "NOT ENOUGH CASH", "You need {Missing} more. The container waits for you", 2.5)
            else if (Index := FreeBay[Me], Bay := Me.Bays[Index], Series := Quotient[Offer, 10], Rarity := Mod[Offer, 10], Choices := SeriesCars[Series], Choices.Length > 0, Car := Choices[GetRandomInt(0, Choices.Length - 1)], Seconds := ContainerTimers[Series][Rarity]):
                set Me.Cash -= Price
                set Me.Offer = false
                AddStat(Me, StatContainers, 1)
                # Ausserhalb von FinalDrop, sonst wird das Zaehlen beim Scheitern zurueckgenommen
                if (Me.Rebirths >= FinalRebirth, not HasFinal[Me]):
                    set Me.SinceFinal += 1
                # Das Auto steht schon beim Kauf fest und wird gespeichert.
                set Bay.Key = if (FinalDrop[Me]) then FinalKey else Car * 100 + Rarity * 10
                Turbo := if (Me.TurboUntil > GetSimulationElapsedTime()) then 0.5 else 1.0
                Shorter := if (FastTest?) then 0.1 else Turbo
                set Bay.EndsAt = GetSimulationElapsedTime() + Seconds * Shorter
                set Bay.State = garage_state.Busy
                ShowOffer(Me)
                ShowBaySign(Me, Index)
                if (not AutoRuns[Me]):
                    Sounds.BuyFor(Me.Player)
                spawn{SendBox(Me, Index, Offer)}
                Save(Me)
            else:
                Deny(Me, "NO FREE GARAGE", "Open a finished garage or buy another one", 2.5)
        else:
            Deny(Me, "NO CONTAINER", "Pull the lever first", 2.0)

    # Der letzte Wagen: nach dem letzten Rebirth in irgendeinem gekauften Container, je Spieler nur einmal.
    FinalDrop(Me:car_player)<decides><transacts>:void =
        Me.Rebirths >= FinalRebirth
        not HasFinal[Me]
        Me.SinceFinal >= FinalPity or GetRandomFloat(0.0, 1.0) < FinalChance
        set Me.SinceFinal = 0

    # Schon gefunden, in der Hand oder noch in einer Garage
    HasFinal(Me:car_player)<decides><transacts>:void =
        Waiting := for (Bay : Me.Bays, Bay.State <> garage_state.Empty, Bay.Key = FinalKey):
            Bay
        Me.Found[Quotient[FinalKey, 10]] or Me.Carry? = FinalKey or Waiting.Length > 0

    # Der Container faehrt sichtbar vom Laster in die Garage.
    SendBox(Me:car_player, Index:int, Offer:int)<suspends>:void =
        Plot := Me.Plot
        if (Box := Plot.GarageBoxes[Index], Home := Plot.BoxHomes[Index]):
            DressContainer(Box, Offer)
            From := Plot.Container.GetTransform()
            if (Box.TeleportTo[From.Translation, From.Rotation]) {}
            Box.Show()
            Box.MoveTo(Home.Translation, Home.Rotation, 1.2)
            if (Me.Active?, not AutoRuns[Me]):
                Sounds.DropFor(Me.Player)

    OpenBay(Me:car_player, Index:int, Bay:car_garage):void =
        if (Me.Carry?):
            Deny(Me, "HANDS FULL", "Bring your car to the green zone first", 2.5)
        else:
            Key := Bay.Key
            set Bay.State = garage_state.Empty
            set Me.Carry = option{Key}
            if ((Quotient[Mod[Key, 100], 10] or 0) >= 2):
                AddStat(Me, StatRares, 1)
            Reveal(Me, Key, true)
            Sounds.GarageOpenFor(Me.Player)
            spawn{RevealSound(Me, Key)}
            ShowBaySign(Me, Index)
            Save(Me)

    RevealSound(Me:car_player, Key:int)<suspends>:void =
        Sleep(0.7)
        if (Me.Active?):
            Sounds.RevealFor(Me.Player, Quotient[Mod[Key, 100], 10] or 0)

    # Carried: der Spieler traegt es, dann bleibt die Karte bis zum Abstellen.
    Reveal(Me:car_player, Key:int, Carried:logic):void =
        if (Car := Quotient[Key, 100], Rarity := Quotient[Mod[Key, 100], 10], Name := CarNames[Car], Value := KeyValues[Key]):
            IsNew := if (Me.Found[Car * 10 + Rarity]) then false else true
            ValueText := FormatCash(Value)
            Me.Hud.ShowCar(Key, IsNew, "{ValueText}/s", Carried)
            if (IsNew?):
                Sounds.ConvoyDoneFor(Me.Player)
            if (Key = FinalKey):
                set Me.EndingDue = true
                CallOut(Me.Player, "UNPACKED THE LAST CAR: {Name}!", Gold, 6.0)
                Me.Hud.Banner("THE {Name}!", "From a rusty garage to the greatest car of all. You finished the story!", Gold, 12.0)

    # ------------------------------------------------------------------ Autos

    AddCar(Me:car_player, Key:int):void =
        # Unbekannte Schluessel aus alten Staenden werden uebergangen.
        if (KeyValues[Key], Car := Quotient[Key, 100], Rarity := Quotient[Mod[Key, 100], 10]):
            Old := Me.Counts[Key] or 0
            if (set Me.Counts[Key] = Old + 1) {}
            FoundKey := Car * 10 + Rarity
            if (not Me.Found[FoundKey], set Me.Found[FoundKey] = 1, Series := CarSeries[Car], Bonus := FirstFindCash[Series][Rarity]):
                set Me.Cash += Bonus

    # Belegte Plaetze vor dem Eingang
    AdTotal(Me:car_player)<transacts>:int =
        var Found:int = 0
        for (AdKey : Me.AdKeys, AdKey >= 0):
            set Found += 1
        Found

    # Wie viele Autos dieser Art gerade auf den Werbeplaetzen stehen
    AdCount(Me:car_player, Key:int)<transacts>:int =
        var Found:int = 0
        for (AdKey : Me.AdKeys, AdKey = Key):
            set Found += 1
        Found

    # Wer faehrt, faehrt weiter. Freie Plaetze fuellt das beste geparkte Auto, tauschen macht nur BEST CARS (EquipBest).
    Recalculate(Me:car_player):void =
        Slots := TrackSlots[Me.Track] or 10
        var Left:int = Slots
        var Now:[int]int = map{}
        # Zuerst die zwei Plaetze vor dem Eingang: nur, was der Spieler selbst gewaehlt hat (PickFront), sonst bleiben sie leer (-1).
        # Was verkauft oder verschmolzen ist, verschwindet auch aus der Auswahl.
        var Ads:[]int = array{}
        for (Index := 0..Me.Plot.AdCars.Length - 1):
            Pick := Me.AdPicks[Index] or -1
            Before := for (Old : Ads, Old = Pick):
                Old
            if (Pick >= 0, (Me.Counts[Pick] or 0) > Before.Length):
                set Ads += array{Pick}
            else:
                set Ads += array{-1}
                if (set Me.AdPicks[Index] = -1) {}
        set Me.AdKeys = Ads
        for (Key : KeysByValue, Left > 0, Old := Me.Driving[Key], Old > 0, Owned := Me.Counts[Key], Count := Owned - AdCount(Me, Key)):
            Used := Min(Left, Min(Old, Count))
            set Left -= Used
            if (set Now[Key] = Used) {}
        for (Key : KeysByValue, Left > 0, Owned := Me.Counts[Key], Count := Owned - AdCount(Me, Key)):
            Old := Now[Key] or 0
            Used := Min(Left, Count - Old)
            if (Used > 0):
                set Left -= Used
                if (set Now[Key] = Old + Used) {}
        set Me.Driving = Now
        var Sum:float = 0.0
        var Lowest:float = 0.0
        var BestParked:float = 0.0
        for (Key : Me.AdKeys, Value := KeyValues[Key]):
            set Sum += Value * (1.0 + AdBonus)
        for (Key : KeysByValue, Value := KeyValues[Key], Owned := Me.Counts[Key], Count := Owned - AdCount(Me, Key), Count > 0):
            Used := Now[Key] or 0
            if (Used > 0):
                set Sum += Value * Used
                set Lowest = Value
            if (Count > Used, Value > BestParked):
                set BestParked = Value
        set Me.OnTrack = Slots - Left
        set Me.LowestValue = if (Left > 0) then 0.0 else Lowest
        set Me.BetterParked = if (BestParked > Lowest) then true else false
        set Me.Income = Sum * (1.0 + SeatBonus * Me.Seats) * (1.0 + RebirthBonus * Me.Rebirths)

    # Stellt die wertvollsten Autos auf die Strecke, alle anderen auf den Parkplatz.
    EquipBest(Me:car_player):void =
        Before := Me.Income
        set Me.Driving = map{}
        Changed(Me)
        Sounds.UpgradeFor(Me.Player)
        MoreText := FormatCash(Max(0.0, Me.Income - Before))
        Me.Hud.Toast("BEST CARS ON TRACK", if (Me.Income > Before) then "+{MoreText}/s" else "Your best cars are already driving", Good, 3.0)

    # So viele Autos passen auf den Parkplatz mit den gekauften Decks.
    ParkRoom(Me:car_player)<transacts>:int =
        All := Max(1, Me.Plot.ParkedCars.Length)
        Decks := Me.Plot.ParkDecks.Length
        if (Decks > 0, Each := Quotient[All, Decks + 1], Each > 0) then Min(All, Each * (1 + Me.ParkFloors)) else All

    # So viele Seiten hat der Parkplatz, mindestens eine.
    ParkPages(Me:car_player)<transacts>:int =
        Size := ParkRoom(Me)
        Max(1, Quotient[Max(0, TotalCars(Me) - Me.OnTrack - AdTotal(Me)) + Size - 1, Size] or 1)

    # Die naechsten geparkten Autos in die Buchten stellen, nach der letzten Seite wieder die besten.
    NextParked(Me:car_player):void =
        Pages := ParkPages(Me)
        if (Pages < 2):
            Me.Hud.Toast("PARKING", "You see all your parked cars already", Gold, 2.5)
        else:
            set Me.ParkPage += 1
            set Me.AtStall = -1
            ShowTrackCars(Me)

    # Schluessel der geparkten Autos, beste zuerst.
    ParkedKeys(Me:car_player, Most:int)<transacts>:[]int =
        var Keys:[]int = array{}
        for (Key : KeysByValue, Count := Me.Counts[Key]):
            Driving := (Me.Driving[Key] or 0) + AdCount(Me, Key)
            for (Number := 1..Count - Driving, Keys.Length < Most):
                set Keys += array{Key}
        Keys

    TotalCars(Me:car_player)<transacts>:int =
        var Sum:int = 0
        for (Key -> Count : Me.Counts):
            set Sum += Count
        Sum

    Changed(Me:car_player):void =
        Recalculate(Me)
        Refresh(Me)
        Save(Me)

    MergeAll(Me:car_player):void =
        if (Me.Rebirths < MergeRebirth):
            Deny(Me, "LOCKED", "Merging starts after your first rebirth", 2.5)
        else:
            var Merged:int = 0
            for (Car -> Name : CarNames, Car < NormalCars, Rarity -> RarityName : RarityNames, Level := 0..MergeFactors.Length - 2):
                Key := Car * 100 + Rarity * 10 + Level
                Count := Me.Counts[Key] or 0
                Groups := Quotient[Count, MergeNeeded] or 0
                if (Groups > 0):
                    Higher := Me.Counts[Key + 1] or 0
                    if (set Me.Counts[Key] = Count - Groups * MergeNeeded, set Me.Counts[Key + 1] = Higher + Groups):
                        set Merged += Groups
            if (Merged > 0):
                Sounds.MergeFor(Me.Player)
                Me.Hud.Toast("MERGED", "{Merged} better cars", Gold, 3.0)
                AddStat(Me, StatMerges, Merged)
                Changed(Me)
                Me.Phone.Refresh(PhoneState(Me))
            else:
                Deny(Me, "NOTHING TO MERGE", "You need {MergeNeeded} identical cars", 2.5)

    # ------------------------------------------------------------------ Handy

    OnPhoneKey(Agent:agent):void =
        if (Player := player[Agent], Me := People[Player], Me.Active?, not Me.Racing?):
            # Ein Druck darf nicht gleich wieder umschalten.
            Now := GetSimulationElapsedTime()
            if (Now - Me.PhoneSwitched < 0.3):
                return
            set Me.PhoneSwitched = Now
            if (Me.Phone.IsOpen()?):
                Me.Phone.Close()
            else:
                Me.Phone.Open(PhoneState(Me))
                Me.Hud.PhoneMode(true)

    # Jeder Knopf im Handy macht dasselbe wie sein Knopf auf dem Platz.
    PhoneLoop(Me:car_player)<suspends>:void =
        loop:
            Action := Me.Phone.Pressed.Await()
            Sleep(0.0)
            case (Action):
                phone_action.BestCars => EquipBest(Me)
                phone_action.MergeAll => MergeAll(Me)
                phone_action.SellParked => SellParked(Me)
                phone_action.BuyTruck => UpgradeTruck(Me)
                phone_action.BuyTrack => UpgradeTrack(Me)
                phone_action.BuySeats => UpgradeSeats(Me)
                phone_action.BuyGarage => BuyGarage(Me)
                phone_action.DoRebirth => DoRebirth(Me)
                phone_action.ClaimGift => TakeGift(Me)
                phone_action.ClaimDaily => TakeDaily(Me)
                phone_action.ToggleAuto => ToggleAuto(Me)
                phone_action.RaceBot =>
                    Me.Phone.Close()
                    OnRaceBot(Me.Player)
                phone_action.RacePlayer =>
                    Me.Phone.Close()
                    OnRacePlayer(Me.Player)
                phone_action.MusicUp => ChangeMusic(Me, 1)
                phone_action.MusicDown => ChangeMusic(Me, -1)
                phone_action.Cheat => GiveCheat(Me)
                phone_action.CheatFinal => GiveFinal(Me)
                phone_action.ReplayIntro =>
                    Me.Phone.Close()
                    Me.Replay.Signal()
                phone_action.BuyParking => BuyParking(Me)
                phone_action.BuyLuckBoost => BuyLuck(Me)
                phone_action.BuyMagnet => BuyMagnet(Me)
                phone_action.BuySpeed => BuySpeed(Me)
                phone_action.BuyCash => BuyCash(Me)
                phone_action.BuyTurbo => BuyTurbo(Me)
                phone_action.BuyMystery => BuyMystery(Me)
                phone_action.BuyParty => BuyParty(Me)
                phone_action.BuyBomb => BuyBomb(Me)
                phone_action.RaceHelp =>
                    set Me.RaceSeen = false
                    Me.Hud.Toast("RACE TUTORIAL", "It starts with your next race", Good, 3.0)
                phone_action.FrontOne => PickFront(Me, 0, Me.Phone.Picked)
                phone_action.FrontTwo => PickFront(Me, 1, Me.Phone.Picked)
                phone_action.SellOne => SellCars(Me, Me.Phone.Picked, false)
                phone_action.SellKind => SellCars(Me, Me.Phone.Picked, true)
            if (Me.Phone.IsOpen()?):
                Me.Phone.Refresh(PhoneState(Me))

    PhoneClosed(Me:car_player)<suspends>:void =
        loop:
            Me.Phone.Closed.Await()
            Me.Hud.PhoneMode(false)
            Sleep(0.0)

    # Wer laufen kann, dem hat das Handy die Eingabe verloren (zum Beispiel nach dem Fortnite-Menue).
    # Dann reagiert auch das X nicht mehr, also schliesst es sich beim Weglaufen selbst.
    PhoneRefresh(Me:car_player)<suspends>:void =
        var Ticks:int = 0
        var Place:vector3 = vector3{}
        loop:
            Sleep(1.0)
            if (Mod[Ticks, 3] = 2):
                Me.Phone.Wake()
            if (not Me.Phone.IsOpen()?):
                set Ticks = 0
            else if (Character := Me.Player.GetFortCharacter[]):
                Here := Character.GetTransform().Translation
                set Ticks += 1
                if (Ticks = 2):
                    set Place = Here
                else if (Ticks > 2, Distance(Here, Place) > 150.0):
                    Me.Phone.Close()
            if (Me.Phone.IsOpen()?):
                Me.Phone.Refresh(PhoneState(Me))

    ChangeMusic(Me:car_player, Step:int):void =
        New := Max(0, Min(5, Me.Music + Step))
        if (New <> Me.Music):
            set Me.Music = New
            Sounds.MusicFor(Me.Player, New)
            Save(Me)

    # Nur zum Testen: der letzte Wagen sofort auf die Strecke, danach laeuft der Schluss. Wer ihn schon hat, sieht nur den Schluss.
    GiveFinal(Me:car_player):void =
        if (CheatsOn?):
            if (not HasFinal[Me]):
                Reveal(Me, FinalKey, false)
                AddCar(Me, FinalKey)
                Changed(Me)
                Save(Me)
            set Me.EndingDue = true

    # Nur zum Testen, siehe CheatsOn in car_tables.verse
    GiveCheat(Me:car_player):void =
        if (CheatsOn?):
            set Me.Cash += CheatMoney
            Sounds.CashFor(Me.Player)
            Me.Hud.Toast("CHEAT CODE", "+{FormatCash(CheatMoney)}", Gold, 3.0)
            Refresh(Me)
            Save(Me)

    PhoneUpgrade(Me:car_player, Level:int, Shown:int, Most:int, Effect:string, Prices:[]float, Needed:[]int):phone_upgrade =
        Affordable := if (Price := Prices[Level + 1], Me.Cash >= Price, Me.Rebirths >= (Needed[Level + 1] or 0)) then true else false
        phone_upgrade{Level := "{Shown}/{Most}", Effect := Effect, Price := UpgradeText(Me, Level, Prices, Needed), CanBuy := Affordable}

    PhoneBoost(Me:car_player, Left:float, Effect:string, Price:float, Forever:logic):phone_upgrade =
        Ready := if (Forever? or Left > 0.0 or Me.Cash < Price) then false else true
        phone_upgrade{Level := if (Left > 0.0, not Forever?) then "{FormatTime(Left)} LEFT" else "", Effect := Effect, Price := if (Forever?) then "ACTIVE" else FormatCash(Price), CanBuy := Ready}

    FrontText(Me:car_player, Key:int)<transacts>:string =
        First := if (Me.AdPicks[0] = Key) then true else false
        Second := if (Me.AdPicks[1] = Key) then true else false
        if (First?, Second?) then "1 + 2" else if (First?) then "1" else if (Second?) then "2" else ""

    PhoneState(Me:car_player):phone_state =
        Now := GetSimulationElapsedTime()
        var Cars:[]phone_car = array{}
        for (Key : KeysByValue, Count := Me.Counts[Key], Count > 0, Value := KeyValues[Key], Car := Quotient[Key, 100], Rarity := Quotient[Mod[Key, 100], 10], Level := Mod[Key, 10]):
            ValueText := FormatCash(Value)
            set Cars += array{phone_car{Key := Key, Worth := Value * 30.0, Front := FrontText(Me, Key), Car := Car, Rarity := Rarity, Level := Level, Count := Count, Driving := Me.Driving[Key] or 0, Showing := AdCount(Me, Key), Income := "{ValueText}/s"}}
        var Counts:[]int = array{}
        var Best:[]int = array{}
        for (Car -> Name : CarNames, Car < NormalCars, Rarity -> RarityName : RarityNames):
            var Sum:int = 0
            var Highest:int = if (Me.Found[Car * 10 + Rarity]) then 0 else -1
            for (Level -> Factor : MergeFactors, Count := Me.Counts[Car * 100 + Rarity * 10 + Level], Count > 0):
                set Sum += Count
                set Highest = Level
            set Counts += array{Sum}
            set Best += array{Highest}
        Slots := TrackSlots[Me.Track] or 0
        NextSlots := TrackSlots[Me.Track + 1] or Slots
        LuckNow := Floor[TruckLuck[Me.Truck]] or 1
        LuckNext := Floor[TruckLuck[Me.Truck + 1]] or LuckNow
        CashText := FormatCash(Me.Cash)
        IncomeText := FormatCash(CashRate(Me))
        GiftLeft := Me.GiftAt - GetSecondsSinceEpoch()
        NextPrice := RebirthPrices[Me.Rebirths] or 0.0
        GoalNow := GoalLine(Me)
        phone_state:
            Cash := CashText
            Income := "{IncomeText}/s"
            Luck := "x{LuckText(Me)}"
            Found := Me.Found.Length
            ToLegendary := Max(1, PityLegendary - Me.SinceLegendary)
            ToMythic := Max(1, PityMythic - Me.SinceMythic)
            Slots := "{Me.OnTrack}/{Slots}"
            Parked := Max(0, TotalCars(Me) - Me.OnTrack - AdTotal(Me))
            Cars := Cars
            Best := Best
            Counts := Counts
            Upgrades := array:
                PhoneUpgrade(Me, Me.Truck, Me.Truck + 1, TruckPrices.Length, "LUCK x{LuckNow} > x{LuckNext}", TruckPrices, TruckRebirths)
                PhoneUpgrade(Me, Me.Track, Me.Track + 1, TrackPrices.Length, "{Slots} > {NextSlots} CARS, NEW LOOK", TrackPrices, TrackRebirths)
                PhoneUpgrade(Me, Me.Seats, Me.Seats, SeatPrices.Length - 1, "+5% CASH", SeatPrices, array{})
                PhoneUpgrade(Me, Me.Garages, Me.Garages + 1, GaragePrices.Length, "ONE MORE CONTAINER", GaragePrices, GarageRebirths)
                PhoneUpgrade(Me, Me.ParkFloors, Me.ParkFloors, ParkPrices.Length - 1, "+12 SPACES AND A LIFT", ParkPrices, ParkRebirths)
            Boosts := array:
                PhoneBoost(Me, Me.LuckUntil - Now, "BETTER CARS, {FormatTime(LuckTime(Me))}", LuckPrice(Me), false)
                PhoneBoost(Me, Me.MagnetUntil - Now, "AUTO CASH, {FormatTime(BoostTime(Me))}", MagnetPrice(Me), false)
                PhoneBoost(Me, Me.SpeedUntil - Now, if (Me.Rebirths >= FastRebirth) then "YOU ARE FAST FOREVER" else "RUN FASTER, {FormatTime(BoostTime(Me))}", SpeedPrice(Me), if (Me.Rebirths >= FastRebirth) then true else false)
                PhoneBoost(Me, Me.CashUntil - Now, "INCOME x2, {FormatTime(CashTime(Me))}", CashPrice(Me), false)
                PhoneBoost(Me, Me.TurboUntil - Now, "HALF THE WAIT, {FormatTime(BoostTime(Me))}", TurboPrice(Me), false)
                PhoneBoost(Me, 0.0, "A RANDOM BOOST", MysteryPrice(Me), false)
                PhoneBoost(Me, PartyUntil - Now, "LUCK x2 FOR ALL, {FormatTime(PartySeconds)}", PartyPrice(Me), false)
                PhoneBoost(Me, BombUntil - Now, "CASH x2 FOR ALL, {FormatTime(PartySeconds)}", BombPrice(Me), false)
            RebirthNumber := Me.Rebirths + 1
            RebirthPrice := if (NextPrice > 0.0) then FormatCash(NextPrice) else ""
            RebirthShare := if (NextPrice > 0.0) then Max(0.0, Min(1.0, Me.Cash / NextPrice)) else if (GoalNow <> "") then GoalShare(Me) else 1.0
            RebirthLines := if (GoalNow <> "") then array{"Every container can be the LAST CAR", "Sure after {FinalPity} containers, use AUTO PULL", "Get it and see how the story ends"} else array{"Only your cash is reset", "Cars and upgrades stay", if (NewColor(Me.Rebirths + 1) = "") then "+25% cash and luck forever" else "+25% cash and luck, unlocks {NewColor(Me.Rebirths + 1)} cars"}
            GoalText := GoalNow
            DayPrizes := for (Day := 1..DailyDays):
                FormatCash(DailyCash(Me, Day))
            DayDone := if (DailyReady[Me]) then Mod[Me.DailyStreak, DailyDays] or 0 else if (Me.DailyStreak > 0) then (Mod[Me.DailyStreak - 1, DailyDays] or 0) + 1 else 0
            DayReady := if (DailyReady[Me]) then true else false
            Won := if (Me.Found[Quotient[FinalKey, 10]]) then true else false
            GiftText := if (GiftLeft > 0.0) then FormatTime(GiftLeft) else "READY"
            GiftReady := if (GiftLeft > 0.0) then false else true
            Auto := Me.Auto
            Music := Me.Music
            RaceWins := Me.RaceWins
            RaceText := if (RaceBusy?) then "RACE IS RUNNING" else if (RaceWaiting? = Me) then "WAITING FOR A RIVAL" else if (RaceWaiting?) then "A PLAYER IS WAITING" else "TRACK IS FREE"
            Odds := OddsLines(Me)

    # Echte Chancen beim naechsten Zug, mit dem eigenen Glueck gerechnet.
    OddsLines(Me:car_player):[]string =
        MyLuck := Luck(Me)
        var Total:float = 0.0
        var SeriesSums:[]float = array{}
        var RaritySums:[]float = for (Weight : RarityWeights):
            0.0
        for (Series -> SeriesWeight : SeriesWeights, SeriesPower := SeriesLuckPowers[Series]):
            var Sum:float = 0.0
            for (Rarity -> RarityWeight : RarityWeights, RarityPower := RarityLuckPowers[Rarity], Me.Rebirths >= RarityRebirths[Rarity], Old := RaritySums[Rarity]):
                Weight := SeriesWeight * Pow(MyLuck, SeriesPower) * RarityWeight * Pow(MyLuck, RarityPower)
                set Sum += Weight
                if (set RaritySums[Rarity] = Old + Weight) {}
            set SeriesSums += array{Sum}
            set Total += Sum
        SeriesLines := for (Series -> Sum : SeriesSums, Name := SeriesNames[Series]):
            "{Name}  {Percent(Sum / Total)}"
        RarityLines := for (Rarity -> Sum : RaritySums, Name := RarityNames[Rarity], Needed := RarityRebirths[Rarity]):
            if (Me.Rebirths < Needed) then "{Name}  REBIRTH {Needed}" else "{Name}  {Percent(Sum / Total)}"
        FinalLine := if (Me.Rebirths < FinalRebirth) then "LAST CAR  REBIRTH {FinalRebirth}" else if (HasFinal[Me]) then "LAST CAR  FOUND" else "LAST CAR  {Percent(FinalChance)}"
        SeriesLines + RarityLines + array{FinalLine}

    Percent(Share:float)<transacts>:string =
        Tenths := Round[Share * 1000.0] or 0
        Whole := Quotient[Tenths, 10] or 0
        Rest := Mod[Tenths, 10] or 0
        "{Whole}.{Rest}%"

    # Verkauft nur Autos, die nicht fahren. Erst der zweite Druck innerhalb von 5 s verkauft.
    SellParked(Me:car_player):void =
        var Kept:[int]int = map{}
        var Sold:int = 0
        var Money:float = 0.0
        for (Key : KeysByValue, Count := Me.Counts[Key], Count > 0, Value := KeyValues[Key]):
            Stay := Min(Count, (Me.Driving[Key] or 0) + AdCount(Me, Key))
            set Sold += Count - Stay
            set Money += Value * 30.0 * (Count - Stay)
            if (Stay > 0):
                if (set Kept[Key] = Stay) {}
        Now := GetSimulationElapsedTime()
        MoneyText := FormatCash(Money)
        if (Sold = 0):
            Deny(Me, "NOTHING PARKED", "All your cars are on the track", 2.5)
        else if (Now > Me.SellUntil or Me.SellKey <> -2):
            set Me.SellUntil = Now + 5.0
            set Me.SellKey = -2
            Me.Hud.Toast("SELL {Sold} PARKED CARS?", if (Me.BetterParked?) then "Careful: a parked car is better than one on the track. Press again for {MoneyText}" else "Press again to get {MoneyText}", Gold, 5.0)
        else:
            set Me.SellUntil = 0.0
            set Me.Counts = Kept
            set Me.Cash += Money
            Me.Hud.Toast("SOLD", "+{MoneyText}", Good, 3.0)
            Changed(Me)
            Me.Phone.Refresh(PhoneState(Me))

    # Stellt ein Auto nach vorne. Nochmal druecken: wieder automatisch das beste.
    # Hoechstens die Haelfte der Autos darf vorne stehen, damit am Anfang auch eins faehrt.
    FrontRoom(Me:car_player)<transacts>:int = Min(Me.Plot.AdCars.Length, Quotient[TotalCars(Me), 2] or 0)

    PickFront(Me:car_player, Place:int, Key:int):void =
        Room := FrontRoom(Me)
        Name := CarNames[Quotient[Key, 100]] or "Your car"
        Others := for (Index -> Pick : Me.AdPicks, Index <> Place, Pick = Key):
            Pick
        if (Me.AdPicks[Place] = Key):
            if (set Me.AdPicks[Place] = -1) {}
            Me.Hud.Toast("FRONT {Place + 1}", "This place is empty now", Gold, 2.5)
            Changed(Me)
        else if (Place >= Room):
            Deny(Me, "NOT YET", "You need {2 * (Place + 1)} cars for this place", 3.0)
        else if ((Me.Counts[Key] or 0) <= Others.Length):
            Deny(Me, "ALREADY IN FRONT", "You own only one of this car", 2.5)
        else if ((Me.Driving[Key] or 0) < 1):
            Deny(Me, "NOT ON YOUR TRACK", "Pick a car that is driving on your track", 3.0)
        else if (set Me.AdPicks[Place] = Key):
            Sounds.UpgradeFor(Me.Player)
            Me.Hud.Toast("FRONT {Place + 1}", "{Name} is now in front of your plot", Good, 3.0)
            Changed(Me)

    # Verkauft eins oder alle dieser Art. Geparkte gehen zuerst, das ergibt sich aus Recalculate.
    # Wertvolle, letzte und alle auf einmal: erst der zweite Druck innerhalb von 5 s.
    SellCars(Me:car_player, Key:int, All:logic):void =
        Now := GetSimulationElapsedTime()
        if (Count := Me.Counts[Key], Count > 0, Value := KeyValues[Key], Name := CarNames[Quotient[Key, 100]], Rarity := Quotient[Mod[Key, 100], 10], Level := Mod[Key, 10]):
            Number := if (All?) then Count else 1
            Money := Value * 30.0 * Number
            MoneyText := FormatCash(Money)
            Careful := if (All? or Count = 1 or Rarity >= 3 or Level > 0) then true else false
            Again := if (Me.SellKey = Key, Me.SellAll = All, Now <= Me.SellUntil) then true else false
            if (Key = FinalKey):
                Deny(Me, "NOT FOR SALE", "There is only one of this car", 3.0)
            else if (TotalCars(Me) <= Number):
                Deny(Me, "KEEP ONE CAR", "You need at least one car to earn cash", 3.0)
            else if (Careful?, not Again?):
                set Me.SellKey = Key
                set Me.SellAll = All
                set Me.SellUntil = Now + 5.0
                Me.Hud.Toast("SELL {Number} x {Name}?", "Press again to get {MoneyText}", Gold, 5.0)
            else if (set Me.Counts[Key] = Count - Number):
                set Me.SellKey = -1
                set Me.SellUntil = 0.0
                set Me.Cash += Money
                Sounds.CashFor(Me.Player)
                Me.Hud.Toast("SOLD", "+{MoneyText}", Good, 2.5)
                Changed(Me)

    ShowAlbum(Me:car_player):void =
        Me.Phone.OpenAt(phone_page.Collection, PhoneState(Me))
        Me.Hud.PhoneMode(true)

    # ------------------------------------------------------------------ Ausbau

    # Zieht das Geld ab, wenn Stufe, Rebirth und Geld passen. Sonst sagt eine Meldung, was fehlt.
    PayUpgrade(Me:car_player, Level:int, Prices:[]float, Needed:[]int):logic =
        if (Price := Prices[Level + 1]):
            NeededRebirth := Needed[Level + 1] or 0
            if (Me.Rebirths < NeededRebirth):
                Deny(Me, "LOCKED", "Needs rebirth {NeededRebirth}", 2.5)
                false
            else if (Me.Cash < Price):
                Missing := FormatCash(Price - Me.Cash)
                Deny(Me, "NOT ENOUGH CASH", "You need {Missing} more", 2.5)
                false
            else:
                set Me.Cash -= Price
                true
        else:
            Me.Hud.Toast("MAXIMUM", "This is already the best level", Gold, 2.5)
            false

    BuyGarage(Me:car_player):void =
        Paid := PayUpgrade(Me, Me.Garages, GaragePrices, GarageRebirths)
        if (Paid?):
            set Me.Garages += 1
            Sounds.UpgradeFor(Me.Player)
            Me.Hud.Toast("GARAGE {Me.Garages + 1}", "One more container at the same time", Good, 3.0)
            Changed(Me)

    UpgradeTruck(Me:car_player):void =
        Paid := PayUpgrade(Me, Me.Truck, TruckPrices, TruckRebirths)
        if (Paid?):
            set Me.Truck += 1
            Sounds.UpgradeFor(Me.Player)
            Me.Hud.Toast("BETTER TRUCK", "More luck, better car series", Good, 3.0)
            Changed(Me)

    UpgradeTrack(Me:car_player):void =
        Paid := PayUpgrade(Me, Me.Track, TrackPrices, TrackRebirths)
        if (Paid?):
            set Me.Track += 1
            Sounds.UpgradeFor(Me.Player)
            Slots := TrackSlots[Me.Track] or 0
            Me.Hud.Toast("BIGGER TRACK", "Room for {Slots} cars", Good, 3.0)
            Changed(Me)

    UpgradeSeats(Me:car_player):void =
        Paid := PayUpgrade(Me, Me.Seats, SeatPrices, array{})
        if (Paid?):
            set Me.Seats += 1
            Sounds.UpgradeFor(Me.Player)
            Me.Hud.Toast("MORE FANS", "+5% cash from every car", Good, 3.0)
            Changed(Me)

    BuyParking(Me:car_player):void =
        Paid := PayUpgrade(Me, Me.ParkFloors, ParkPrices, ParkRebirths)
        if (Paid?):
            set Me.ParkFloors += 1
            set Me.AtStall = -1
            Sounds.UpgradeFor(Me.Player)
            Me.Hud.Toast("PARKING FLOOR {Me.ParkFloors}", "12 more spaces. Take the lift at the end of the parking lot", Good, 4.0)
            Changed(Me)

    # Name der Sonderfarbe, die es ab diesem Rebirth gibt
    NewColor(Rebirth:int)<transacts>:string =
        var Found:string = ""
        for (Rarity -> Needed : RarityRebirths, Needed = Rebirth, Needed > 0, Name := RarityNames[Rarity]):
            set Found = Name
        Found

    RebirthNews(Rebirth:int)<transacts>:string =
        Color := NewColor(Rebirth)
        if (Rebirth >= FinalRebirth) then "{Color} cars and the LAST CAR are in the containers now" else if (Color = "") then "More cash and luck forever, new upgrades unlocked" else "{Color} cars are in the containers now, more cash and luck"

    # Setzt nur das Geld zurueck. Autos und Ausbau bleiben.
    DoRebirth(Me:car_player):void =
        if (Price := RebirthPrices[Me.Rebirths]):
            if (Me.Cash >= Price):
                set Me.Rebirths += 1
                Sounds.RebirthFor(Me.Player)
                AddStat(Me, StatRebirths, 1)
                set Me.Cash = StartCash
                set Me.Pad = 0.0
                set Me.MagnetBuys = 0
                set Me.SpeedBuys = 0
                set Me.CashBuys = 0
                set Me.TurboBuys = 0
                set Me.MysteryBuys = 0
                set Me.PartyBuys = 0
                set Me.BombBuys = 0
                Me.Hud.Toast("REBIRTH {Me.Rebirths}", RebirthNews(Me.Rebirths), Gold, 5.0)
                if (Me.Rebirths = FinalRebirth, not HasFinal[Me]):
                    Me.Hud.Banner("NEW GOAL: THE LAST CAR", "Every container can be it now. Get it and finish the story", Gold, 7.0)
                Changed(Me)
            else:
                Missing := FormatCash(Price - Me.Cash)
                Deny(Me, "REBIRTH", "You need {Missing} more. It resets only your cash", 3.5)
        else:
            Me.Hud.Toast("MAXIMUM", "You finished every rebirth", Gold, 3.0)

    LuckPrice(Me:car_player)<transacts>:float = Max(500.0, Me.Income * 120.0)

    # Jeder Rebirth macht die Boosts laenger.
    LuckTime(Me:car_player)<transacts>:float = LuckSeconds + 60.0 * Me.Rebirths
    BoostTime(Me:car_player)<transacts>:float = 180.0 + 30.0 * Me.Rebirths

    # Mit jedem Kauf 25 % teurer, hoechstens das Fuenffache. Ein Rebirth setzt den Preis zurueck.
    BoostPrice(Me:car_player, Buys:int)<transacts>:float = Max(500.0, Me.Income * 30.0) * (1.0 + 0.25 * Min(Buys, 16))
    MagnetPrice(Me:car_player)<transacts>:float = BoostPrice(Me, Me.MagnetBuys)
    SpeedPrice(Me:car_player)<transacts>:float = BoostPrice(Me, Me.SpeedBuys)

    # Was gerade wirklich je Sekunde kommt. Me.Income bleibt ohne Cash Rush, danach richten sich Preise und Belohnungen.
    CashRate(Me:car_player)<transacts>:float =
        Now := GetSimulationElapsedTime()
        Own := if (Me.CashUntil > Now) then 2.0 else 1.0
        All := if (BombUntil > Now) then 2.0 else 1.0
        Me.Income * Own * All

    CashTime(Me:car_player)<transacts>:float = 120.0 + 20.0 * Me.Rebirths
    PartySeconds:float = 180.0

    # Cash Rush kostet immer weniger, als er einbringt: 60 bis 105 s Einkommen fuer mindestens 120 s extra.
    CashPrice(Me:car_player)<transacts>:float = Max(500.0, Me.Income * 60.0) * (1.0 + 0.25 * Min(Me.CashBuys, 3))
    TurboPrice(Me:car_player)<transacts>:float = BoostPrice(Me, Me.TurboBuys)
    MysteryPrice(Me:car_player)<transacts>:float = Max(500.0, Me.Income * 40.0) * (1.0 + 0.25 * Min(Me.MysteryBuys, 16))
    PartyPrice(Me:car_player)<transacts>:float = Max(5000.0, Me.Income * 300.0) * (1.0 + 0.25 * Min(Me.PartyBuys, 16))

    # Bringt dem Kaeufer allein 180 s Einkommen, kostet etwas mehr: lohnt sich mit Cash Rush oder fuer Freunde.
    BombPrice(Me:car_player)<transacts>:float = Max(5000.0, Me.Income * 200.0) * (1.0 + 0.25 * Min(Me.BombBuys, 16))

    # Wer schon weg ist, hat keinen Namen mehr.
    HostName(Host:?player)<transacts>:?agent = if (Player := Host?, People[Player]) then option{Player} else false

    # Alles, was gerade laeuft, mit Restzeit: erst was fuer alle gilt (mit Name), dann die eigenen.
    BoostLines(Me:car_player, Now:float)<transacts>:[]boost_line =
        var Lines:[]boost_line = array{}
        if (PartyUntil > Now):
            set Lines += array{boost_line{Text := "PARTY LUCK x2", Card := CarArt.Textures.T_boost_party, Left := PartyUntil - Now, Who := HostName(PartyHost)}}
        if (BombUntil > Now):
            set Lines += array{boost_line{Text := "BOMB CASH x2", Card := CarArt.Textures.T_boost_bomb, Left := BombUntil - Now, Who := HostName(BombHost)}}
        Own := array:
            boost_line{Text := "LUCK x2", Card := CarArt.Textures.T_boost_luck, Left := Me.LuckUntil - Now}
            boost_line{Text := "CASH RUSH x2", Card := CarArt.Textures.T_boost_cash, Left := Me.CashUntil - Now}
            boost_line{Text := "CASH MAGNET", Card := CarArt.Textures.T_boost_magnet, Left := Me.MagnetUntil - Now}
            boost_line{Text := "GARAGE TURBO", Card := CarArt.Textures.T_boost_turbo, Left := Me.TurboUntil - Now}
            boost_line{Text := "SPEED BOOST", Card := CarArt.Textures.T_boost_speed, Left := Me.SpeedUntil - Now}
        for (Line : Own, Line.Left > 0.0):
            set Lines += array{Line}
        Lines

    BoostName(Kind:car_boost):string =
        case (Kind):
            car_boost.Luck => "LUCK x2"
            car_boost.Magnet => "CASH MAGNET"
            car_boost.Speed => "SPEED BOOST"
            car_boost.Cash => "CASH RUSH"
            car_boost.Turbo => "GARAGE TURBO"
            car_boost.Party => "SERVER PARTY"
            car_boost.Bomb => "CASH BOMB"

    # Startet einen Boost, bezahlt wird woanders.
    StartBoost(Me:car_player, Kind:car_boost):void =
        Now := GetSimulationElapsedTime()
        case (Kind):
            car_boost.Luck => set Me.LuckUntil = Now + LuckTime(Me)
            car_boost.Magnet => set Me.MagnetUntil = Now + BoostTime(Me)
            car_boost.Speed => set Me.SpeedUntil = Now + BoostTime(Me)
            car_boost.Cash =>
                set Me.CashUntil = Now + CashTime(Me)
                Refresh(Me)
            car_boost.Turbo =>
                set Me.TurboUntil = Now + BoostTime(Me)
                # Auch was schon auslaedt, wird sofort schneller.
                for (Bay : Me.Bays, Bay.State = garage_state.Busy, Bay.EndsAt > Now):
                    set Bay.EndsAt = Now + (Bay.EndsAt - Now) * 0.5
            car_boost.Party =>
                set PartyUntil = Now + PartySeconds
                set PartyHost = option{Me.Player}
                spawn{RunParty(Me.Player)}
            car_boost.Bomb =>
                set BombUntil = Now + PartySeconds
                set BombHost = option{Me.Player}
                spawn{RunBomb(Me.Player)}

    # Klang fuer alle, dazu gross der Name des Spielers, der es gezuendet hat
    CallOut(Host:player, Line:string, Tone:color, Seconds:float):void =
        for (Player -> Me : People, Me.Active?, not Me.Racing?):
            Sounds.PartyFor(Player)
            if (People[Host]):
                Me.Hud.BannerWho(Host, Line, Tone, Seconds)
            else:
                Me.Hud.Banner("SERVER PERK", Line, Tone, Seconds)

    # Gehoert allen, laeuft also weiter, wenn der Kaeufer geht.
    RunParty(Host:player)<suspends>:void =
        CallOut(Host, "STARTED A SERVER PARTY!\nx2 LUCK FOR EVERYBODY, {FormatTime(PartySeconds)} MINUTES", Gold, 6.0)
        for (Light : PartyLights):
            Light.Enable()
        for (Paper : PartyConfetti):
            Paper.Begin()
        # Jede Minute noch einmal, damit man die Party merkt.
        Sleep(PartySeconds / 3.0)
        CallOut(Host, "THE SERVER PARTY IS STILL ON, {FormatTime(PartySeconds * 2.0 / 3.0)} LEFT", Gold, 3.5)
        Sleep(PartySeconds / 3.0)
        CallOut(Host, "THE SERVER PARTY IS STILL ON, {FormatTime(PartySeconds * 1.0 / 3.0)} LEFT", Gold, 3.5)
        Sleep(PartySeconds / 3.0)
        for (Light : PartyLights):
            Light.Disable()
        if (BombUntil <= GetSimulationElapsedTime()):
            for (Paper : PartyConfetti):
                Paper.End()
        ToastAll("THE PARTY IS OVER", "Start the next one in your phone: BOOSTS", Gold, 3.0)

    RunBomb(Host:player)<suspends>:void =
        CallOut(Host, "DROPPED A CASH BOMB!\nx2 CASH FOR EVERYBODY, {FormatTime(PartySeconds)} MINUTES", Good, 6.0)
        for (Paper : PartyConfetti):
            Paper.Begin()
        Sleep(PartySeconds)
        if (PartyUntil <= GetSimulationElapsedTime()):
            for (Paper : PartyConfetti):
                Paper.End()
        ToastAll("THE CASH BOMB IS OVER", "Drop the next one in your phone: BOOSTS", Gold, 3.0)

    BuyBomb(Me:car_player):void =
        Paid := PayBoost(Me, "CASH BOMB", BombUntil - GetSimulationElapsedTime(), BombPrice(Me), PartySeconds)
        if (Paid?):
            set Me.BombBuys += 1
            StartBoost(Me, car_boost.Bomb)
            Save(Me)

    BuyCash(Me:car_player):void =
        Paid := PayBoost(Me, "CASH RUSH", Me.CashUntil - GetSimulationElapsedTime(), CashPrice(Me), CashTime(Me))
        if (Paid?):
            set Me.CashBuys += 1
            StartBoost(Me, car_boost.Cash)
            Save(Me)

    BuyTurbo(Me:car_player):void =
        Paid := PayBoost(Me, "GARAGE TURBO", Me.TurboUntil - GetSimulationElapsedTime(), TurboPrice(Me), BoostTime(Me))
        if (Paid?):
            set Me.TurboBuys += 1
            StartBoost(Me, car_boost.Turbo)
            Save(Me)

    BuyParty(Me:car_player):void =
        Paid := PayBoost(Me, "SERVER PARTY", PartyUntil - GetSimulationElapsedTime(), PartyPrice(Me), PartySeconds)
        if (Paid?):
            set Me.PartyBuys += 1
            StartBoost(Me, car_boost.Party)
            Save(Me)

    # Ein zufaelliger Boost, der gerade nicht laeuft. Mit etwas Glueck (5 %) die Party fuer alle.
    BuyMystery(Me:car_player):void =
        Now := GetSimulationElapsedTime()
        var Kinds:[]car_boost = array{}
        if (Me.LuckUntil <= Now):
            set Kinds += array{car_boost.Luck}
        if (Me.MagnetUntil <= Now):
            set Kinds += array{car_boost.Magnet}
        if (Me.SpeedUntil <= Now, Me.Rebirths < FastRebirth):
            set Kinds += array{car_boost.Speed}
        if (Me.CashUntil <= Now):
            set Kinds += array{car_boost.Cash}
        if (Me.TurboUntil <= Now):
            set Kinds += array{car_boost.Turbo}
        if (Kind := Kinds[GetRandomInt(0, Max(0, Kinds.Length - 1))]):
            Paid := PayBoost(Me, "MYSTERY BOOST", 0.0, MysteryPrice(Me), BoostTime(Me))
            if (Paid?):
                set Me.MysteryBuys += 1
                Lucky := if (PartyUntil <= Now, GetRandomFloat(0.0, 1.0) < 0.05) then true else false
                Won := if (Lucky?) then car_boost.Party else Kind
                Me.Hud.Toast("MYSTERY BOOST", "You got: {BoostName(Won)}!", Gold, 4.0)
                StartBoost(Me, Won)
                Save(Me)
        else:
            Me.Hud.Toast("MYSTERY BOOST", "All your boosts are already active", Gold, 2.5)

    PayBoost(Me:car_player, Title:string, Left:float, Price:float, Seconds:float):logic =
        if (Left > 0.0):
            Me.Hud.Toast("{Title} IS ACTIVE", "{FormatTime(Left)} left", Gold, 2.5)
            false
        else if (Me.Cash < Price):
            Missing := FormatCash(Price - Me.Cash)
            Deny(Me, "NOT ENOUGH CASH", "You need {Missing} more", 2.5)
            false
        else:
            set Me.Cash -= Price
            Sounds.UpgradeFor(Me.Player)
            Me.Hud.Toast(Title, "Active for {FormatTime(Seconds)}", Good, 3.0)
            true

    BuyMagnet(Me:car_player):void =
        Now := GetSimulationElapsedTime()
        Paid := PayBoost(Me, "CASH MAGNET", Me.MagnetUntil - Now, MagnetPrice(Me), BoostTime(Me))
        if (Paid?):
            set Me.MagnetBuys += 1
            set Me.MagnetUntil = Now + BoostTime(Me)
            Save(Me)

    BuySpeed(Me:car_player):void =
        Now := GetSimulationElapsedTime()
        if (Me.Rebirths >= FastRebirth):
            Me.Hud.Toast("SPEED", "You are fast forever", Gold, 2.5)
        else:
            Paid := PayBoost(Me, "SPEED BOOST", Me.SpeedUntil - Now, SpeedPrice(Me), BoostTime(Me))
            if (Paid?):
                set Me.SpeedBuys += 1
                set Me.SpeedUntil = Now + BoostTime(Me)
                Save(Me)

    BuyLuck(Me:car_player):void =
        Now := GetSimulationElapsedTime()
        Price := LuckPrice(Me)
        if (Me.LuckUntil > Now):
            TimeText := FormatTime(Me.LuckUntil - Now)
            Me.Hud.Toast("LUCK x2 IS ACTIVE", "{TimeText} left", Gold, 2.5)
        else if (Me.Cash < Price):
            PriceText := FormatCash(Price)
            Deny(Me, "LUCK x2", "{FormatTime(LuckTime(Me))} minutes for {PriceText}", 2.5)
        else:
            set Me.Cash -= Price
            set Me.LuckUntil = Now + LuckTime(Me)
            Sounds.UpgradeFor(Me.Player)
            Me.Hud.Toast("LUCK x2", "For the next {FormatTime(LuckTime(Me))} minutes", Good, 3.0)

    TakeGift(Me:car_player):void =
        Now := GetSecondsSinceEpoch()
        if (Now >= Me.GiftAt):
            Reward := Max(500.0, Me.Income * (120.0 + 30.0 * Me.Rebirths))
            set Me.Cash += Reward
            set Me.GiftAt = Now + GiftSeconds
            Sounds.GiftFor(Me.Player)
            RewardText := FormatCash(Reward)
            Me.Hud.ShowReward("+{RewardText}", "")
            Save(Me)
        else:
            TimeText := FormatTime(Me.GiftAt - Now)
            Deny(Me, "FREE GIFT", "Ready in {TimeText}", 2.5)

    # ------------------------------------------------------------------ Automatik

    ToggleAuto(Me:car_player):void =
        Now := GetSimulationElapsedTime()
        # Ein Druck darf nicht gleich wieder ausschalten.
        if (Now - Me.AutoSwitched < 0.4):
            return
        set Me.AutoSwitched = Now
        set Me.AutoNote = ""
        if (Me.Auto?):
            set Me.Auto = false
            SetAutoFace(Me.Plot, sign_kind.AutoOff)
            Me.Hud.Toast("AUTO PULL OFF", "You decide again", Bad, 2.5)
        else:
            set Me.Auto = true
            set Me.AutoHold = 0.0
            set Me.NextPull = 0.0
            SetAutoFace(Me.Plot, sign_kind.AutoOn)
            Line := if (Me.Rebirths >= 1) then "Pulls, buys, opens and parks for you" else "Pulls and buys. You open the garages"
            Me.Hud.Toast("AUTO PULL ON", Line, Good, 3.0)
            # Sofort loslegen und hoeren lassen, sonst wirkt der erste Druck wie kaputt.
            Sounds.LeverFor(Me.Player)
            AutoStep(Me, Now)

    # Bis zum ersten Rebirth nur ziehen und kaufen, danach auch oeffnen und einreihen.
    AutoStep(Me:car_player, Now:float):void =
        if (Me.Rebirths >= 1):
            for (Index -> Bay : Me.Bays, Bay.State = garage_state.Ready):
                set Bay.State = garage_state.Empty
                # Erst zeigen, dann eintragen, sonst ist nie etwas NEW.
                Reveal(Me, Bay.Key, false)
                AddCar(Me, Bay.Key)
                set Me.Driving = map{}
                ShowBaySign(Me, Index)
                Changed(Me)
        if (Now < Me.AutoHold):
            set Me.AutoNote = "Your turn. Auto Pull goes on in a moment"
            return
        # Ohne freie Garage oder ohne Geld fuer den billigsten Container nicht weiterziehen, sonst laufen nur Container durch.
        if (not FreeBay[Me]):
            set Me.AutoNote = AutoWait(Me, Now)
            return
        Cheapest := ContainerPrices[0][0] or 0.0
        if (Me.Cash < Cheapest):
            set Me.AutoNote = if (Me.Cash + Me.Pad >= Cheapest) then "Auto Pull needs your cash: collect it" else "Auto Pull saves up: {FormatCash(Me.Cash + Me.Pad)} of {FormatCash(Cheapest)}"
            return
        if (Offer := Me.Offer?, Price := OfferPrice[Offer], Best := BestValue[Offer]):
            Useful := if (Best > Me.LowestValue or Me.Rebirths >= MergeRebirth) then true else false
            TooMuch := if (not Me.OfferSure?, Price > Max(5000.0, Me.Income * 120.0)) then true else false
            # So lange lohnt sich Warten auf das Geld, bei einem garantierten Container laenger.
            Rest := Me.OfferAt + (if (Me.OfferSure?) then 60.0 else 15.0) - Now
            Mine := if (Me.OfferMine?, Now < Me.OfferAt + 30.0) then true else false
            set Me.AutoNote = "Auto Pull is looking for a container"
            if (Mine?, Me.Cash < Price or not Useful? or TooMuch?):
                set Me.AutoNote = "Your container waits. Auto Pull goes on soon"
            else if (not Useful? or TooMuch?):
                Pull(Me)
            else if (Me.Cash >= Price):
                Buy(Me)
            else if (Me.Cash + Me.Pad >= Price, Now < Me.OfferAt + 60.0):
                set Me.AutoNote = "Auto Pull needs your cash: collect it"
            else if (Rest > 0.0, Me.Cash + Me.Pad + CashRate(Me) * Rest >= Price):
                set Me.AutoNote = "Auto Pull saves up for this container"
            else:
                # Zu teuer: weiterziehen statt stehen bleiben.
                Pull(Me)
        else:
            Pull(Me)

    # Alle Garagen voll: wann die naechste fertig ist. Fertige oeffnet vor dem ersten Rebirth der Spieler selbst.
    AutoWait(Me:car_player, Now:float)<transacts>:string =
        var Next:float = -1.0
        var Open:logic = false
        for (Bay : Me.Bays):
            if (Bay.State = garage_state.Ready):
                set Open = true
            else if (Bay.State = garage_state.Busy, Next < 0.0 or Bay.EndsAt < Next):
                set Next = Bay.EndsAt
        if (Open?) then "Open your garage, then Auto Pull goes on" else "All garages are busy, next one in {FormatTime(Max(0.0, Next - Now))}"

    # Wert des besten Autos, das in diesem Container sein kann.
    BestValue(Offer:int)<decides><transacts>:float =
        Series := Quotient[Offer, 10]
        Rarity := Mod[Offer, 10]
        Choices := SeriesCars[Series]
        var Best:float = 0.0
        for (Car : Choices, Value := KeyValues[Car * 100 + Rarity * 10], Value > Best):
            set Best = Value
        Best

    # ------------------------------------------------------------------ Hinweise und Schilder

    # Nach dem letzten Rebirth ist der letzte Wagen das Ziel. Leer, wenn es noch nicht oder nicht mehr gilt.
    GoalLine(Me:car_player)<transacts>:string =
        if (Me.Rebirths < FinalRebirth or Me.Found[Quotient[FinalKey, 10]]):
            ""
        else if (HasFinal[Me]):
            "OPEN YOUR GARAGE NOW!"
        else:
            "{Me.SinceFinal} / {FinalPity} CONTAINERS"

    GoalShare(Me:car_player)<transacts>:float = if (HasFinal[Me]) then 1.0 else (1.0 * Me.SinceFinal) / (1.0 * FinalPity)

    NextHint(Me:car_player, Now:float)<transacts>:string =
        ReadyBays := for (Bay : Me.Bays, Bay.State = garage_state.Ready):
            Bay
        if (Me.Carry?):
            "Bring your car to the green zone"
        else if (ConvoyOpen?):
            "GOLDEN CONVOY! Run to the middle and pull"
        else if (ReadyBays.Length > 0):
            "Open your garage"
        else if (Me.Auto?, Me.AutoNote <> ""):
            Me.AutoNote
        else if (Price := RebirthPrices[Me.Rebirths], Me.Cash >= Price):
            "You can do a rebirth"
        # Freier Platz vor dem Eingang: nur ab und zu daran erinnern, aufstellen muss der Spieler selbst.
        else if (AdTotal(Me) < FrontRoom(Me), Mod[Floor[Now], 45] < 8):
            "Show off a car: phone, MY CARS, FRONT 1"
        else if (Me.BetterParked?):
            "A better car is parked: press BEST CARS"
        else if (Me.Pad >= 200.0, Me.Pad > Me.Cash):
            "Collect your cash"
        else if (Offer := Me.Offer?, Price := OfferPrice[Offer]):
            if (Me.Cash >= Price, FreeBay[Me]) then "Buy the container or pull again" else ""
        else if (FreeBay[Me]):
            "Pull the lever"
        else:
            ""

    Refresh(Me:car_player):void =
        Plot := Me.Plot
        IncomeText := FormatCash(CashRate(Me))
        Slots := TrackSlots[Me.Track] or 0
        Plot.OwnerSign.Write(OwnerText(Me.Player, IncomeText))
        for (Sign : Plot.SkySigns):
            Sign.Write(NameText(Me.Player))
        for (Sign : Plot.SkyCash):
            Sign.Write(CarText("{IncomeText}/s"))
        Parked := Max(0, TotalCars(Me) - Me.OnTrack - AdTotal(Me))
        ParkedText := if (Parked > 0) then "  +{Parked} PARKED" else ""
        Plot.SlotSign.Write(CarText("{Me.OnTrack}/{Slots}{ParkedText}"))
        Plot.TruckSign.Write(CarText(UpgradeText(Me, Me.Truck, TruckPrices, TruckRebirths)))
        Plot.TrackSign.Write(CarText(UpgradeText(Me, Me.Track, TrackPrices, TrackRebirths)))
        Plot.SeatsSign.Write(CarText(UpgradeText(Me, Me.Seats, SeatPrices, array{})))
        Plot.TruckLevel.Write(CarText("{Me.Truck + 1}/{TruckPrices.Length}"))
        Plot.TrackLevel.Write(CarText("{Me.Track + 1}/{TrackPrices.Length}"))
        Plot.SeatsLevel.Write(CarText("{Me.Seats}/{SeatPrices.Length - 1}"))
        Plot.ParkBuySign.Write(CarText(UpgradeText(Me, Me.ParkFloors, ParkPrices, ParkRebirths)))
        Plot.ParkBuyLevel.Write(CarText("{Me.ParkFloors}/{ParkPrices.Length - 1}"))
        # Das Schild folgt immer dem echten Zustand, egal ob am Platz oder im Handy umgeschaltet wurde.
        AutoKind := if (Me.Auto?) then sign_kind.AutoOn else sign_kind.AutoOff
        if (not Plot.AutoShown? = AutoKind):
            SetAutoFace(Plot, AutoKind)
        RebirthText := if (Price := RebirthPrices[Me.Rebirths]) then FormatCash(Price) else "MAX"
        Plot.RebirthSign.Write(CarText(RebirthText))
        Plot.RebirthLevel.Write(CarText("{Me.Rebirths}/{RebirthPrices.Length}"))
        for (Index -> Bay : Me.Bays):
            ShowBaySign(Me, Index)
        for (Index -> Prop : Plot.SeatProps):
            if (Index < Me.Seats) then Prop.Show() else Prop.Hide()
        for (Index -> Prop : Plot.GarageLocks):
            if (Index > Me.Garages) then Prop.Show() else Prop.Hide()
        for (Index -> Prop : Plot.TrackDecor):
            if (Index < Me.Track) then Prop.Show() else Prop.Hide()
        for (Index -> Prop : Plot.ParkDecks):
            if (Index < Me.ParkFloors) then Prop.Show() else Prop.Hide()
        if (Me.ParkFloors > 0) then Plot.LiftProp.Show() else Plot.LiftProp.Hide()
        for (Story -> Button : Plot.LiftButtons):
            if (Story <= Me.ParkFloors) then Button.Enable() else Button.Disable()
        ShowTrackCars(Me)
        ShowOffer(Me)

    # Die wertvollsten Autos sind zu sehen, jedes mit eigenem Modell und Lack. Es zaehlen immer alle auf der Strecke.
    ShowTrackCars(Me:car_player):void =
        Plot := Me.Plot
        # Die obere Bahn gibt es ab der dritten Ausbaustufe.
        UpPlaces := if (Me.Track >= 3) then Plot.UpCars.Length else 0
        var Left:int = Min(Me.OnTrack, Plot.Cars.Length + UpPlaces)
        var Wanted:[]int = array{}
        for (Key : KeysByValue, Left > 0, Count := Me.Driving[Key], Count > 0):
            Used := Min(Left, Count)
            set Left -= Used
            for (Number := 1..Used):
                set Wanted += array{Key}
        Below := if (Wanted.Length > Plot.Cars.Length, First := Wanted.Slice[0, Plot.Cars.Length]) then First else Wanted
        Above := Wanted.Slice[Below.Length] or array{}
        ShowRow(Plot.Cars, Plot.Shown, Below, false, wheel_kind.Rolling)
        set Plot.Shown = Below
        ShowRow(Plot.UpCars, Plot.UpShown, Above, false, wheel_kind.Rolling)
        set Plot.UpShown = Above
        Size := ParkRoom(Me)
        Pages := ParkPages(Me)
        if (Me.ParkPage >= Pages):
            set Me.ParkPage = 0
        AllParked := ParkedKeys(Me, (Me.ParkPage + 1) * Size)
        Waiting := AllParked.Slice[Me.ParkPage * Size, AllParked.Length] or array{}
        Plot.ParkSign.Write(CarText("{Me.ParkPage + 1}/{Pages}"))
        ShowRow(Plot.ParkedCars, Plot.ParkShown, Waiting, false, wheel_kind.Still)
        set Plot.ParkShown = Waiting
        SetHulls(Plot, Waiting.Length)
        ShowRow(Plot.AdCars, Plot.AdShown, Me.AdKeys, true, wheel_kind.Still)
        for (Index -> Hull : Plot.AdHulls):
            if (Key := Me.AdKeys[Index], Key >= 0) then Hull.Show() else Hull.Hide()
        for (Index -> Info : Plot.AdInfos, Face := Plot.AdFaces[Index]):
            ShowAdInfo(Info, Face, Me.AdKeys[Index] or -1)
        set Plot.AdShown = Me.AdKeys

    # Geparkt wird immer von vorn, also sind die ersten Count Huellen fest.
    SetHulls(Plot:car_plot, Count:int):void =
        for (Index -> Hull : Plot.ParkHulls):
            if (Index < Count, Index >= Plot.HullsUp):
                Hull.Show()
            else if (Index >= Count, Index < Plot.HullsUp):
                Hull.Hide()
        set Plot.HullsUp = Count

    ShowAdInfo(Info:billboard_device, Face:creative_prop, Key:int):void =
        if (Key >= 0, Name := CarNames[Quotient[Key, 100]], RarityName := RarityNames[Quotient[Mod[Key, 100], 10]], Value := KeyValues[Key]):
            Kind := if (LevelName := MergeNames[Mod[Key, 10]], LevelName <> "") then "{LevelName} {RarityName}" else RarityName
            Face.SetMesh(LookBoard(Key))
            Face.Show()
            Info.Write(CarText("{Name}\n{Kind}\n{FormatCash(Value * (1.0 + AdBonus))}/s\nSELLS FOR {FormatCash(Value * 30.0)}"))
        else:
            Face.Hide()
            Info.Write(CarText("SHOW A CAR\nOPEN YOUR PHONE\nMY CARS\nTAP A CAR"))

    # Nur was sich geaendert hat, bekommt ein neues Modell.
    ShowRow(Props:[]creative_prop, Before:[]int, Wanted:[]int, Full:logic, Wheels:wheel_kind):void =
        for (Index -> Prop : Props):
            Old := Before[Index] or -1
            if (Key := Wanted[Index], Key >= 0):
                if (Key <> Old):
                    DressCar(Prop, Key, Full, Wheels)
                    Prop.Show()
            else:
                Prop.Hide()

    BestKey(Me:car_player)<transacts>:int =
        var Best:?int = false
        for (Key : KeysByValue, not Best?, Count := Me.Counts[Key], Count > 0):
            set Best = option{Key}
        Best? or StartCarKey

    # Haelt die Figur das kleine Auto? Sonst nochmal in die Haende geben.
    Held(Me:car_player)<transacts><decides>:void =
        Holder := Me.Plot.CarryDevice.CarryingAgent?
        Holder = Me.Player

    # Mit den Armen tragen. Klappt das mehrmals nicht, schwebt das Auto ueber dem Kopf (FloatStep), damit man es immer sieht.
    CarryLoop(Me:car_player)<suspends>:void =
        Device := Me.Plot.CarryDevice
        var InHands:logic = false
        var Tries:int = 0
        loop:
            if (Key := Me.Carry?, Character := Me.Player.GetFortCharacter[], Character.IsActive[]):
                if (Held[Me]):
                    set Tries = 0
                    Sleep(0.2)
                else if (Tries < 4):
                    set Tries += 1
                    set InHands = true
                    DressMini(Device, Key)
                    if (not Device.IsSpawned[]):
                        Device.Spawn()
                        Sleep(0.1)
                    Device.ForcePlayerToCarry(Me.Player)
                    Sleep(0.4)
                else:
                    Device.Despawn()
                    set InHands = false
                    race:
                        FloatCar(Me)
                        # Nach einer Weile wieder mit den Armen versuchen, zum Beispiel nach einer Rutschpartie
                        Sleep(6.0)
                    Me.Plot.CarryCar.Hide()
                    set Tries = 0
            else:
                if (InHands?):
                    set InHands = false
                    Device.Despawn()
                set Tries = 0
                Sleep(0.2)

    FloatCar(Me:car_player)<suspends>:void =
        var Visible:logic = false
        var LastPlace:vector3 = vector3{}
        var LastTime:float = 0.0
        Prop := Me.Plot.CarryCar
        loop:
            if (Key := Me.Carry?, Character := Me.Player.GetFortCharacter[], Character.IsActive[]):
                Here := Character.GetTransform()
                Now := GetSimulationElapsedTime()
                # Dorthin zielen, wo die Figur am Ende des Schritts ist, sonst haengt das Auto beim Rennen hinterher.
                # Bei einem Teleport (sehr grosser Weg) nicht vorausrechnen.
                Way := Here.Translation - LastPlace
                Ahead := if (Visible?, Now - LastTime > 0.01, Distance(Here.Translation, LastPlace) < 600.0) then Way * (CarryStep / (Now - LastTime)) else vector3{}
                set LastPlace = Here.Translation
                set LastTime = Now
                Above := transform:
                    Translation := Here.Translation + Ahead + vector3{X := 0.0, Y := 0.0, Z := CarryHeight}
                    Rotation := Here.Rotation
                    Scale := vector3{X := CarryScale, Y := CarryScale, Z := CarryScale}
                if (Visible?):
                    Prop.MoveTo(Above, CarryStep)
                    # MoveTo darf sofort zurueckkommen, dann waere das eine Endlosschleife.
                    Sleep(0.0)
                else:
                    set Visible = true
                    DressCar(Prop, Key, false, wheel_kind.Still)
                    if (Prop.TeleportTo[Above]) {}
                    Prop.Show()
                    Sleep(0.0)
            else:
                return

    NameText<localizes>(Who:agent):message = "{Who}"
    OwnerText<localizes>(Who:agent, Income:string):message = "{Who}\n{Income}/s"

    # Was die naechste Stufe kostet oder was dafuer fehlt
    UpgradeText(Me:car_player, Level:int, Prices:[]float, Needed:[]int):string =
        if (Price := Prices[Level + 1]):
            NeededRebirth := Needed[Level + 1] or 0
            if (Me.Rebirths < NeededRebirth) then "REBIRTH {NeededRebirth}" else FormatCash(Price)
        else:
            "MAX"

    ShowBaySign(Me:car_player, Index:int):void =
        if (Bay := Me.Bays[Index]):
            if (Box := Me.Plot.GarageBoxes[Index], Bay.State = garage_state.Empty):
                Box.Hide()
            if (Index <= Me.Garages):
                case (Bay.State):
                    garage_state.Empty => ShowGarage(Me.Plot, Index, sign_kind.GarageEmpty, "")
                    garage_state.Ready => ShowGarage(Me.Plot, Index, sign_kind.GarageReady, "")
                    garage_state.Busy => ShowGarage(Me.Plot, Index, sign_kind.GarageCountdown, FormatTime(Bay.EndsAt - GetSimulationElapsedTime()))
            else if (Index = Me.Garages + 1):
                ShowGarage(Me.Plot, Index, sign_kind.GaragePrice, UpgradeText(Me, Me.Garages, GaragePrices, GarageRebirths))
            else:
                ShowGarage(Me.Plot, Index, sign_kind.GarageLocked, "")

    # Das Bild wechselt nur, wenn sich der Zustand aendert.
    ShowGarage(Plot:car_plot, Index:int, Kind:sign_kind, Words:string):void =
        if (Sign := Plot.GarageSigns[Index]):
            Sign.Write(CarText(if (Words = "") then " " else Words))
        if (Face := Plot.GarageFaces[Index], not Plot.GarageShown[Index] = Kind):
            if (set Plot.GarageShown[Index] = Kind) {}
            SignFace(Face, Kind)
            # Im Bild mit der Uhr sitzt das Textfeld hoeher und weiter links als beim Preis.
            if (Sign := Plot.GarageSigns[Index], Home := Plot.SignHomes[Index], First := Plot.SignHomes[0], Second := Plot.SignHomes[1]):
                Left := (Second.Translation - First.Translation) * (23.0 / Max(1.0, Distance(Second.Translation, First.Translation)))
                Shift := if (Kind = sign_kind.GarageCountdown) then Left + vector3{X := 0.0, Y := 0.0, Z := 22.0} else vector3{}
                if (Sign.TeleportTo[Home.Translation + Shift, Home.Rotation]) {}

    SetAutoFace(Plot:car_plot, Kind:sign_kind):void =
        set Plot.AutoShown = option{Kind}
        SignFace(Plot.AutoFace, Kind)

    ClearPlot(Plot:car_plot):void =
        Plot.OwnerSign.Write(CarText("FREE PLOT\nNO OWNER YET"))
        for (Sign : Plot.SkySigns):
            Sign.Write(CarText("FREE PLOT"))
        for (Sign : Plot.SkyCash):
            Sign.Write(CarText(" "))
        Plot.Skin.Clear()
        Plot.Skin.Disable()
        for (Sign : array{Plot.ContainerSign, Plot.PitySign, Plot.PadSign, Plot.SlotSign, Plot.TruckSign, Plot.TrackSign, Plot.SeatsSign, Plot.ParkBuySign, Plot.ParkBuyLevel, Plot.RebirthSign, Plot.MythicSign, Plot.TruckLevel, Plot.TrackLevel, Plot.SeatsLevel, Plot.RebirthLevel, Plot.LuckSign, Plot.GiftSign}):
            Sign.Write(CarText(" "))
        for (Index -> Sign : Plot.GarageSigns):
            ShowGarage(Plot, Index, sign_kind.GarageEmpty, "")
        SetAutoFace(Plot, sign_kind.AutoOff)
        for (Prop : Plot.Cars):
            Prop.Hide()
        for (Prop : Plot.ParkedCars):
            Prop.Hide()
        set Plot.ParkShown = array{}
        for (Prop : Plot.ParkHulls):
            Prop.Hide()
        set Plot.HullsUp = 0
        for (Info : Plot.AdInfos):
            Info.Write(CarText(" "))
        for (Prop : Plot.AdCars + Plot.AdHulls + Plot.AdFaces):
            Prop.Hide()
        set Plot.AdShown = array{}
        for (Prop : Plot.UpCars + Plot.ParkDecks + Plot.TrackDecor):
            Prop.Hide()
        set Plot.UpShown = array{}
        Plot.LiftProp.Hide()
        for (Button : Plot.LiftButtons):
            Button.Disable()
        for (Prop : Plot.GarageBoxes):
            Prop.Hide()
        for (Prop : Plot.GarageLocks):
            Prop.Hide()
        Plot.Container.Hide()
        Plot.CarryCar.Hide()
        Plot.CarryDevice.Despawn()
        set Plot.Shown = array{}
        for (Prop : Plot.SeatProps):
            Prop.Hide()

    # Jedes Auto faehrt dieselbe Runde in Dauerschleife, um gleich viele Punkte versetzt. Laeuft beim Spieler, nicht im Takt.
    # Jeder Schritt zaehlt ab dem vorigen Punkt, nicht ab dem Start (Epic: "concatenated onto the previous").
    # NOCH NICHT IM SPIEL GETESTET: auch die Bildrate mit 72 Autos nicht.
    StartLaps(Plot:car_plot, Cars:[]creative_prop, Height:float):void =
        Count := TrackShape.Length
        if (Count >= 3, Plot.TrackAnchor.IsValid[]):
            Anchor := Plot.TrackAnchor.GetTransform()
            # Tabelle: X nach vorn, Y nach rechts vom Anker aus
            Places := for (Point : TrackShape):
                Anchor.Translation + Anchor.Rotation.RotateVector(vector3{X := Point(0), Y := Point(1), Z := 0.0}) + vector3{X := 0.0, Y := 0.0, Z := MarkerLift + Height}
            var LapLength:float = 0.0
            for (Index -> Place : Places, Next := Places[Mod[Index + 1, Count]]):
                set LapLength += Distance(Place, Next)
            for (Number -> Car : Cars, First := Quotient[Number * Count, Cars.Length], Start := Places[First], Second := Places[Mod[First + 1, Count]]):
                StartYaw := YawTo(Start, Second)
                if (Car.TeleportTo[Start, MakeRotationFromYawPitchRollDegrees(StartYaw, 0.0, 0.0)]):
                    Frames := for (Step := 1..Count, From := Places[Mod[First + Step - 1, Count]], To := Places[Mod[First + Step, Count]], After := Places[Mod[First + Step + 1, Count]]):
                        keyframe_delta:
                            DeltaLocation := To - From
                            DeltaRotation := MakeRotationFromYawPitchRollDegrees(ShortTurn(YawTo(To, After) - YawTo(From, To)), 0.0, 0.0)
                            Time := Max(0.05, LapSeconds * Distance(From, To) / Max(1.0, LapLength))
                    if (Controller := Car.GetAnimationController[]):
                        Controller.SetAnimation(Frames, ?Mode := animation_mode.Loop)
                        Controller.Play()
                    else:
                        Logger.Print("Ein Auto laesst sich nicht animieren", ?Level := log_level.Warning)
        else:
            Logger.Print("Ein Platz hat keinen Streckenanker, Autos stehen still", ?Level := log_level.Warning)

    YawTo(From:vector3, To:vector3)<transacts>:float =
        ArcTan(To.Y - From.Y, To.X - From.X) * 180.0 / PiFloat

    # Aus -340 wird 20, sonst dreht sich das Auto einmal pro Runde falsch herum.
    ShortTurn(Degrees:float)<transacts>:float =
        if (Degrees > 180.0) then Degrees - 360.0 else if (Degrees < -180.0) then Degrees + 360.0 else Degrees

    # ------------------------------------------------------------------ Goldener Konvoi

    ConvoyLoop()<suspends>:void =
        loop:
            Shorter := if (FastTest?) then 0.1 else 1.0
            # Bis dahin zeigt der Kegel, wann der naechste kommt
            NextAt := GetSimulationElapsedTime() + Max(5.0, ConvoyEvery * Shorter)
            loop:
                Left := NextAt - GetSimulationElapsedTime()
                if (Left <= 0.0):
                    break
                TimeText := FormatTime(Left)
                WriteConvoy("IN {TimeText}")
                Sleep(1.0)
            RunConvoy()

    WriteConvoy(Line:string):void =
        for (Sign : ConvoySigns):
            Sign.Write(CarText("GOLDEN CONVOY\n{Line}"))

    RunConvoy()<suspends>:void =
        set ConvoyPulls = 0
        set ConvoyHelpers = map{}
        set ConvoyOpen = true
        ShowConvoy(true)
        for (Player -> Me : People, Me.Active?):
            Me.Hud.Banner("GOLDEN CONVOY!", "Run to the middle and pull together. 3 stages: Epic, Legendary, golden Mythic!", Gold, 8.0)
        spawn{ConvoyHorns()}
        EndsAt := GetSimulationElapsedTime() + ConvoyTime
        # Wie viele Stufen schon geschafft sind. Einmal geschafft bleibt geschafft.
        var Stage:int = 0
        loop:
            Left := EndsAt - GetSimulationElapsedTime()
            # Nur wer wirklich spielt, zaehlt fuer das Ziel. Geht jemand, wird es sofort leichter.
            Needed := (ConvoyGoals[Stage] or 12) * Max(1, People.Length)
            if (ConvoyPulls >= Needed):
                set Stage += 1
                if (Stage >= ConvoyGoals.Length):
                    break
                Next := if (Stage = 1) then "LEGENDARY" else "a golden MYTHIC"
                ToastAll("CONVOY STAGE {Stage} DONE!", "Keep pulling, next prize: {Next}", Gold, 4.0)
                for (Player -> Me : People, Me.Active?):
                    Sounds.UpgradeFor(Player)
            if (Left <= 0.0):
                break
            TimeText := FormatTime(Left)
            WriteConvoy("STAGE {Stage + 1}  {TimeText}\n{ConvoyPulls}/{(ConvoyGoals[Stage] or 12) * Max(1, People.Length)}")
            Sleep(0.25)
        set ConvoyOpen = false
        ShowConvoy(false)
        if (Stage > 0):
            for (Helper -> Count : ConvoyHelpers, Me := People[Helper], Me.Active?):
                RewardConvoy(Me, Stage)
                AddStat(Me, StatConvoys, 1)
                Sounds.ConvoyDoneFor(Helper)
        else:
            for (Player -> Me : People, Me.Active?):
                Me.Hud.Banner("CONVOY LEFT", "Pull together faster next time", Bad, 5.0)

    # Dreimal, damit man es auch hinten auf dem Platz mitbekommt.
    ConvoyHorns()<suspends>:void =
        for (Number := 1..3):
            for (Player -> Me : People, Me.Active?):
                Sounds.ConvoyHornFor(Player)
            Sleep(2.0)

    # Stufe 1 ab Epic, 2 ab Legendary, 3 Mythic und gleich Golden
    RewardConvoy(Me:car_player, Stage:int):void = GiveCar(Me, Min(4, 1 + Stage), if (Stage >= 3) then 1 else 0)

    # Schenkt ein Auto ab der genannten Seltenheit, Serie nach dem eigenen Glueck. Level 1 ist Golden.
    GiveCar(Me:car_player, MinRarity:int, Level:int):void =
        Offer := Draw(Luck(Me), MinRarity, Me.Rebirths)
        if (Series := Quotient[Offer, 10], Rarity := Mod[Offer, 10], Choices := SeriesCars[Series], Choices.Length > 0, Car := Choices[GetRandomInt(0, Choices.Length - 1)]):
            Key := Car * 100 + Rarity * 10 + Level
            Reveal(Me, Key, false)
            AddCar(Me, Key)
            Changed(Me)

    OnConvoyPressed(Agent:agent):void =
        if (ConvoyOpen?, Player := player[Agent], Me := People[Player], Me.Active?):
            set ConvoyPulls += 1
            Old := ConvoyHelpers[Player] or 0
            if (set ConvoyHelpers[Player] = Old + 1) {}

    ShowConvoy(Visible:logic):void =
        for (Prop : ConvoyProps):
            if (Visible?) then Prop.Show() else Prop.Hide()
        if (Visible?):
            ConvoyButton.Enable()
            ConvoyButton2.Enable()
        else:
            ConvoyButton.Disable()
            ConvoyButton2.Disable()
            WriteConvoy("SOON")

    ToastAll(Title:string, Line:string, Tone:color, Seconds:float):void =
        for (Player -> Me : People, Me.Active?):
            Me.Hud.Toast(Title, Line, Tone, Seconds)

    # ------------------------------------------------------------------ Drag-Rennen

    ShowRaceSign():void =
        if (RaceBusy?):
            RaceSign.Write(CarText("RACE IS\nRUNNING"))
        else if (RaceWaiting?):
            RaceSign.Write(CarText("PLAYER\nWAITING"))
        else:
            RaceSign.Write(CarText("SHIFT IN\nTHE GREEN"))

    # Nur wer gerade spielt und die Strecke frei findet. Sagt sonst, woran es liegt.
    RaceGuest(Agent:agent):?car_player =
        if (Player := player[Agent], Me := People[Player], Me.Active?):
            if (Me.Racing?):
                false
            else if (RaceBusy?):
                Deny(Me, "RACE IS RUNNING", "The track is free in a few seconds", 2.5)
                false
            else if (RaceCars.Length < 2 or RaceStarts.Length < 2 or RaceEnds.Length < 2):
                Logger.Print("Drag-Rennen: Autos oder Punkte fehlen", ?Level := log_level.Error)
                false
            else:
                option{Me}
        else:
            false

    OnRaceBot(Agent:agent):void =
        Guest := RaceGuest(Agent)
        if (Me := Guest?):
            if (RaceWaiting? = Me):
                set RaceWaiting = false
            set RaceBusy = true
            spawn{RunRace(Me, false)}

    OnRacePlayer(Agent:agent):void =
        Guest := RaceGuest(Agent)
        if (Me := Guest?):
            if (Rival := RaceWaiting?):
                set RaceWaiting = false
                if (Rival = Me):
                    Me.Hud.Toast("DRAG RACE", "You left the queue", Bad, 2.5)
                else if (Rival.Active?):
                    set RaceBusy = true
                    spawn{RunRace(Rival, option{Me})}
                else:
                    # Der Wartende ist schon weg: dann wartet eben dieser Spieler.
                    set RaceWaiting = option{Me}
            else:
                set RaceWaiting = option{Me}
                ToastAll("DRAG RACE", "A player is waiting for a rival at the race track", Gold, 4.0)
            ShowRaceSign()

    RunRace(First:car_player, Second:?car_player)<suspends>:void =
        ShowRaceSign()
        Level := if (First.RaceSeen? or First.RaceWins > 0) then First.BotLevel else 0
        # Wer wartet, hat vielleicht noch das Album offen.
        First.Phone.Close()
        MyUi := race_ui{Player := First.Player}
        Mine := car_racer{Name := "YOU", Ui := option{MyUi}}
        var RivalUi:?race_ui = false
        if (Rival := Second?):
            Rival.Phone.Close()
            set RivalUi = option{race_ui{Player := Rival.Player}}
        Other := if (Second?) then car_racer{Name := "YOU", Ui := RivalUi} else car_racer{Name := "BOT", BotSpread := 0.32 - 0.024 * Level, BotPower := 0.9 + 0.013 * Level}
        MyUi.Open("YOU", if (Second?) then "RIVAL" else "BOT")
        if (Ui := RivalUi?):
            Ui.Open("YOU", "RIVAL")
        PlaceRaceCar(0, BestKey(First))
        if (Rival := Second?):
            PlaceRaceCar(1, BestKey(Rival))
        else:
            BotCar := GetRandomInt(0, NormalCars - 1)
            PlaceRaceCar(1, BotCar * 100 + 10 * GetRandomInt(0, 4))
        SetRaceCamera(First, Second, true)
        TeachRace(First, Second, MyUi, RivalUi)
        RaceBig(MyUi, RivalUi, "{MyUi.Press()} {MyUi.Key()} AT GO!")
        if (Ui := RivalUi?):
            Ui.ShowBig("{Ui.Press()} {Ui.Key()} AT GO!", Gold)
        Sleep(1.5)
        for (Count := 0..2):
            RaceBig(MyUi, RivalUi, "{3 - Count}")
            for (Me : array{option{First}, Second}, Racer := Me?, Racer.Active?):
                Sounds.RaceBeepFor(Racer.Player)
            Sleep(1.0)
        RaceBig(MyUi, RivalUi, "GO!")
        for (Me : array{option{First}, Second}, Racer := Me?, Racer.Active?):
            Sounds.RaceGoFor(Racer.Player)
        Begin := GetSimulationElapsedTime()
        Mine.Start(Begin)
        Other.Start(Begin)
        race:
            DriveRace(First, Second, Mine, Other, MyUi, RivalUi)
            ShiftLoop(Mine, MyUi)
            block:
                if (Ui := RivalUi?):
                    ShiftLoop(Other, Ui)
                else:
                    Sleep(Inf)
            MoveRaceCar(0, Mine)
            MoveRaceCar(1, Other)
        # Nicht auf der Linie einfrieren: beide rollen aus.
        spawn{RollOut(0, Mine)}
        spawn{RollOut(1, Other)}
        FirstWins := if (Mine.Meters >= Other.Meters) then true else false
        Gap := Floor[Abs(Mine.Meters - Other.Meters)] or 0
        if (not Second?):
            set First.BotLevel = Max(0, Min(BotTop, if (FirstWins?) then Level + 1 else Level - 2))
        MyUi.ShowBig(if (FirstWins?) then "YOU WIN! +{Gap} M" else "SO CLOSE! -{Gap} M", if (FirstWins?) then Good else Bad)
        if (Ui := RivalUi?):
            Ui.ShowBig(if (FirstWins?) then "SO CLOSE!" else "YOU WIN!", if (FirstWins?) then Bad else Good)
        if (First.Active?):
            Sounds.RaceEndFor(First.Player, FirstWins)
        if (Rival := Second?, Rival.Active?):
            Sounds.RaceEndFor(Rival.Player, if (FirstWins?) then false else true)
        Sleep(2.5)
        MyUi.Close()
        if (Ui := RivalUi?):
            Ui.Close()
        SetRaceCamera(First, Second, false)
        for (Prop : RaceCars):
            Prop.Hide()
        RewardRace(First, FirstWins, if (Second?) then true else false, if (Second?) then 0 else Level)
        if (Rival := Second?):
            RewardRace(Rival, if (FirstWins?) then false else true, true, 0)
        set RaceBusy = false
        ShowRaceSign()

    # Wer zum ersten Mal faehrt, bekommt vor dem Start das Tutorial. Ein Gegner, der es schon kennt, wartet so lange.
    TeachRace(First:car_player, Second:?car_player, MyUi:race_ui, RivalUi:?race_ui)<suspends>:void =
        NewHere := if (not First.RaceSeen? or (Other := Second?, not Other.RaceSeen?)) then true else false
        if (NewHere?):
            sync:
                TeachOne(First, MyUi)
                block:
                    if (Other := Second?, Ui := RivalUi?):
                        TeachOne(Other, Ui)
            MyUi.ShowHelp("", "")
            if (Ui := RivalUi?):
                Ui.ShowHelp("", "")

    TeachOne(Me:car_player, Ui:race_ui)<suspends>:void =
        if (Me.RaceSeen?):
            Ui.ShowHelp("ONE MOMENT", "Your rival is learning how to race")
        else:
            race:
                Ui.Teach()
                loop:
                    Word := Ui.Judged.Await()
                    Sounds.ShiftFor(Me.Player, Word)
                loop:
                    Sleep(0.5)
                    if (not Me.Active?):
                        break
            if (Me.Active?):
                set Me.RaceSeen = true
                Save(Me)
                Ui.ShowHelp("READY!", "The race starts in a moment")

    RaceBig(A:race_ui, B:?race_ui, Words:string):void =
        A.ShowBig(Words, Gold)
        if (Ui := B?):
            Ui.ShowBig(Words, Gold)

    # Endet am Ziel, nach 40 s, oder wenn kein Fahrer mehr da ist.
    DriveRace(First:car_player, Second:?car_player, Mine:car_racer, Other:car_racer, MyUi:race_ui, RivalUi:?race_ui)<suspends>:void =
        Begin := GetSimulationElapsedTime()
        var LastStep:float = Begin
        var Halfway:logic = false
        var Cleared:logic = false
        loop:
            Sleep(0.05)
            Now := GetSimulationElapsedTime()
            Mine.Step(Now, Now - LastStep)
            if (not Second?):
                set Other.Ease = if (Other.Meters > Mine.Meters + 10.0) then 0.93 else 1.0
            Other.Step(Now, Now - LastStep)
            set LastStep = Now
            A := Mine.Meters / RaceLength
            B := Other.Meters / RaceLength
            MyUi.ShowState(Mine.Rev(Now), Mine.Gear, A, B)
            if (Ui := RivalUi?):
                Ui.ShowState(Other.Rev(Now), Other.Gear, B, A)
            if (Now - Begin > 1.0, not Cleared?):
                set Cleared = true
                RaceBig(MyUi, RivalUi, "")
            if (Max(A, B) > 0.5, not Halfway?):
                set Halfway = true
                SwitchRaceCamera(First)
                if (Rival := Second?):
                    SwitchRaceCamera(Rival)
            SomebodyThere := if (First.Active? or Second?.Active?) then true else false
            if (A >= 1.0 or B >= 1.0 or Now - Begin > 40.0 or not SomebodyThere?):
                break

    ShiftLoop(Racer:car_racer, Ui:race_ui)<suspends>:void =
        loop:
            Ui.ShiftPressed.Await()
            Word := Racer.Shift(GetSimulationElapsedTime())
            if (Word <> ""):
                Ui.ShowWord(Word)
                Sounds.ShiftFor(Ui.Player, Word)

    RacePoint(Marker:creative_prop):vector3 =
        Marker.GetTransform().Translation + vector3{X := 0.0, Y := 0.0, Z := MarkerLift}

    # Welches Auto auf welcher Bahn steht, damit sich seine Raeder umschalten lassen
    var RaceKeys:[]int = array{0, 0}

    SpinRaceCar(Lane:int, Wheels:wheel_kind):void =
        if (Prop := RaceCars[Lane], Key := RaceKeys[Lane]):
            SpinWheels(Prop, Key, Wheels)

    PlaceRaceCar(Lane:int, Key:int):void =
        if (Prop := RaceCars[Lane], Start := RaceStarts[Lane], End := RaceEnds[Lane]):
            From := RacePoint(Start)
            To := RacePoint(End)
            DressCar(Prop, Key, true, wheel_kind.Still)
            if (set RaceKeys[Lane] = Key) {}
            if (Prop.TeleportTo[From, MakeRotationFromYawPitchRollDegrees(YawTo(From, To), 0.0, 0.0)]) {}
            Prop.Show()

    # Zielt immer 0.5 s voraus und bekommt nach 0.2 s ein neues Ziel, bevor es ankommt. So bleibt das Auto nie kurz stehen.
    MoveRaceCar(Lane:int, Racer:car_racer)<suspends>:void =
        SpinRaceCar(Lane, wheel_kind.Racing)
        if (Prop := RaceCars[Lane], Start := RaceStarts[Lane], End := RaceEnds[Lane]):
            From := RacePoint(Start)
            To := RacePoint(End)
            Facing := MakeRotationFromYawPitchRollDegrees(YawTo(From, To), 0.0, 0.0)
            loop:
                Share := (Racer.Meters + Racer.Speed(GetSimulationElapsedTime()) * 0.5) / RaceLength
                spawn{Glide(Prop, From + (To - From) * Share, Facing, 0.5)}
                Sleep(0.2)
        Sleep(Inf)

    # Ein neues Ziel loest das alte ab, ohne dass jemand auf das alte wartet.
    Glide(Prop:creative_prop, To:vector3, Facing:rotation, Seconds:float)<suspends>:void =
        Prop.MoveTo(To, Facing, Seconds)

    RollOut(Lane:int, Racer:car_racer)<suspends>:void =
        if (Prop := RaceCars[Lane], Start := RaceStarts[Lane], End := RaceEnds[Lane]):
            From := RacePoint(Start)
            To := RacePoint(End)
            Share := (Racer.Meters + Racer.Speed(GetSimulationElapsedTime()) * 0.8) / RaceLength
            Prop.MoveTo(From + (To - From) * Min(1.05, Share), Prop.GetTransform().Rotation, 1.6)
        SpinRaceCar(Lane, wheel_kind.Still)

    SetRaceCamera(First:car_player, Second:?car_player, On:logic):void =
        for (Me : array{option{First}, Second}, Racer := Me?, Racer.Active?):
            set Racer.Racing = On
            Racer.Hud.RaceMode(On)
            if (On?):
                RaceStartCamera.AddTo(Racer.Player)
            else:
                RaceEndCamera.RemoveFrom(Racer.Player)
                RaceStartCamera.RemoveFrom(Racer.Player)

    SwitchRaceCamera(Me:car_player):void =
        if (Me.Active?):
            RaceEndCamera.AddTo(Me.Player)

    # Sieg gegen einen Menschen: ein Auto, hoechstens alle 5 Minuten. Sonst Geld. Verlieren kostet nie etwas.
    # Ein staerkerer Computergegner bringt je Stufe 15 % mehr.
    RewardRace(Me:car_player, Won:logic, Versus:logic, Level:int):void =
        if (Me.Active?):
            Now := GetSimulationElapsedTime()
            AddStat(Me, StatRaces, 1)
            if (Won?):
                set Me.RaceWins += 1
                AddStat(Me, StatRaceWins, 1)
            if (Won?, Versus?, Now >= Me.RacePrizeAt):
                set Me.RacePrizeAt = Now + 300.0
                GiveCar(Me, 1, 0)
            else:
                Seconds := if (Won?) then 30.0 * (1.0 + 0.15 * Level) else 10.0
                Reward := Max(if (Won?) then 100.0 else 30.0, Me.Income * Seconds)
                set Me.Cash += Reward
                RewardText := FormatCash(Reward)
                Me.Hud.ShowReward("+{RewardText}", if (Won?) then "WON" else "")
                Save(Me)
