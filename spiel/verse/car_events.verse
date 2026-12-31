using { /Verse.org/Simulation }
using { /Verse.org/Verse }

# ============================================================================
# Kalender: Auto der Woche, Auto des Tages, Power Hour, Schatzauto.
# GRUNDGERUEST: Namen und Typen sind fest, der Inhalt kommt vom Paket Ereignisse. Zeit ist UTC (GetSecondsSinceEpoch), Anzeige und Power Hour deutsche Zeit.
# ============================================================================
# Schluessel des Autos der Woche und des Tages, -1 = gerade keins
WeekKey()<transacts>:int = -1
DayKey()<transacts>:int = -1
# Sekunden bis zum naechsten Auto
WeekLeft()<transacts>:float = 0.0
DayLeft()<transacts>:float = 0.0
# 0 aus, 1 doppeltes Geld, 2 doppeltes Glueck; Sekunden bis zum Ende oder bis zum naechsten Beginn
PowerKind()<transacts>:int = 0
PowerLeft()<transacts>:float = 0.0
