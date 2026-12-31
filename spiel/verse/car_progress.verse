using { /Verse.org/Simulation }
using { /Verse.org/Verse }

# ============================================================================
# Fortschritt: Zaehler, Auftraege, Trophaeen, Titel, Sterne, Sammelbuch.
# Alles haengt als Erweiterung am Manager. GRUNDGERUEST: Namen und Typen sind fest, der Inhalt kommt vom Paket Fortschritt.
# ============================================================================
# Nummern der Zaehler in Stats. Werden gespeichert, nie umnummerieren.
StatContainers:int = 0
StatRaces:int = 1
StatRaceWins:int = 2
# Autos ab Epic
StatRares:int = 3
StatMerges:int = 4
StatConvoys:int = 5
StatRebirths:int = 6
StatTreasures:int = 7
StatWeekCars:int = 8
StatCollects:int = 9

TrophySteps:[]int = array{10, 25, 50, 100, 250, 500}

# Ein Auftrag, fertig fuer die Anzeige. Kind: 0 Container, 1 Rennen gewinnen, 2 seltenes Auto, 3 Merge, 4 Konvoi, 5 Geld holen, 6 Rennen fahren, 7 Schatzauto
quest_info := struct:
    Kind:int = 0
    Text:string = ""
    Have:int = 0
    Need:int = 1
    Reward:string = ""
    Done:logic = false

# Etwas ist passiert. Ruft jeder, zaehlt nur hier.
(Game:car_manager).AddStat(Me:car_player, Stat:int, Amount:int):void =
    Old := Me.Stats[Stat] or 0
    if (set Me.Stats[Stat] = Old + Amount) {}

(Game:car_manager).QuestInfos(Me:car_player):[]quest_info = array{}
# Belohnung des Auftrags 0 bis 2 abholen, danach kommt ein neuer
(Game:car_manager).ClaimQuest(Me:car_player, Index:int):void = {}
# So viele Trophaeen hat der Spieler, 0 bis 6
TrophyCount(Me:car_player)<transacts>:int =
    Reached := for (Step : TrophySteps, Me.QuestDone >= Step):
        Step
    Reached.Length
# Was fuer einen Titel zu tun ist, und ob er offen ist
TitleTask(Id:int)<transacts>:string = ""
TitleOpen(Me:car_player, Id:int)<decides><transacts>:void =
    Has := for (Known : Me.Titles, Known = Id):
        Known
    Has.Length > 0
(Game:car_manager).WearTitle(Me:car_player, Id:int):void =
    if (TitleOpen[Me, Id]):
        set Me.Title = Id
