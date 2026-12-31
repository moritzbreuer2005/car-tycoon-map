using { /Verse.org/Simulation }
using { /Verse.org/Verse }

# ============================================================================
# Museum mit sechs Saelen. GRUNDGERUEST: Namen sind fest, der Inhalt kommt vom Paket Museum.
# ============================================================================
(Game:car_manager).EnterMuseum(Me:car_player):void = {}
(Game:car_manager).LeaveMuseum(Me:car_player):void = {}
# Nach jeder Aenderung an Trophaeen, Sternen, Titeln oder Autos: eigenen Saal neu fuellen
(Game:car_manager).ShowHall(Me:car_player):void = {}
