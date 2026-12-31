using { /Verse.org/Simulation }
using { /Verse.org/Verse }

# ============================================================================
# Gespeicherter Stand eines Spielers. ACHTUNG nach der ersten Veroeffentlichung:
# nur neue Felder MIT Standardwert ergaenzen. Nichts umbenennen, entfernen oder im Typ aendern.
# ============================================================================
car_save := class<final><persistable>:
    Version:int = 1
    Cash:float = 0.0
    Pad:float = 0.0
    # Schluessel -> Anzahl, siehe car_tables.verse
    Counts:[int]int = map{}
    # Auto * 10 + Seltenheit -> 1, sobald einmal gefunden
    Found:[int]int = map{}
    # Bezahlt, aber noch in einer Garage oder in der Hand. Kommt beim naechsten Beitritt direkt dazu.
    Pending:[]int = array{}
    Garages:int = 0
    Truck:int = 0
    Track:int = 0
    Seats:int = 0
    Rebirths:int = 0
    SinceLegendary:int = 0
    SinceMythic:int = 0
    Pulls:int = 0
    # Sekunden seit 1970 (UTC)
    LastSeen:float = 0.0
    GiftAt:float = 0.0
    DailyDay:int = 0
    DailyStreak:int = 0
    RaceWins:int = 0
    # Seit 30.12.2026: Wunschautos fuer die zwei Plaetze vorne (-1 = automatisch), Boostkaeufe seit dem letzten Rebirth, Parkdecks
    AdPicks:[]int = array{}
    MagnetBuys:int = 0
    SpeedBuys:int = 0
    ParkFloors:int = 0
    # Gekaufte Container seit dem letzten Rebirth ohne den letzten Wagen
    SinceFinal:int = 0
    # 0 aus bis 5 laut
    MusicLevel:int = 5
    # Boostkaeufe seit dem letzten Rebirth
    CashBuys:int = 0
    TurboBuys:int = 0
    MysteryBuys:int = 0
    PartyBuys:int = 0
    BombBuys:int = 0
    # Tutorial des Drag-Rennens schon gesehen
    RaceSeen:logic = false
    # Seit dem grossen Update (Januar 2027)
    # Fertige Auftraege insgesamt, daraus folgen die Trophaeen
    QuestDone:int = 0
    # Laufende Nummer, damit neue Auftraege nicht gleich wiederkommen
    QuestSerial:int = 0
    # Die drei laufenden Auftraege: Art, Ziel, Stand
    QuestKinds:[]int = array{}
    QuestNeeds:[]int = array{}
    QuestHave:[]int = array{}
    # Freigeschaltete Titel (0 bis 19) und der getragene, -1 = keiner
    Titles:[]int = array{}
    Title:int = -1
    # Sterne nach dem letzten Rebirth
    Stars:int = 0
    # Schon bezahlte Belohnungen der Sammlung
    BookPrizes:[]int = array{}
    # Zaehler, Nummern in car_progress.verse
    Stats:[int]int = map{}
    # Woche, in der zuletzt ein Wochenauto gefunden wurde
    WeekWon:int = 0
    # Reserve fuer spaetere Zahlen
    Extras:[int]int = map{}

var CarSaves:weak_map(player, car_save) = map{}

# Schlaegt fehl, wenn der Spieler neu ist oder schon weg.
LoadCarSave(Player:player)<decides><transacts>:car_save =
    Player.IsActive[]
    CarSaves[Player]

# Schlaegt fehl und aendert nichts, wenn der Spieler schon weg ist.
StoreCarSave(Player:player, New:car_save)<decides><transacts>:void =
    Player.IsActive[]
    set CarSaves[Player] = New
