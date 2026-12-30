"""Writes verse/car_tables.verse from car_data.json. Run it after every change of names, prices or incomes."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__)); D = json.load(open(os.path.join(HERE, "car_data.json"), encoding="utf8"))
R, S, C, M = D["rarities"], D["series"], D["cars"], D["merge"]
assert [c["id"] for c in C] == list(range(len(C))), "car ids must be 0, 1, 2 ... without gaps"
def fl(v):
    text = f"{float(v):.4f}".rstrip("0")
    return text + "0" if text.endswith(".") else text
arr = lambda v, f: "array{" + ", ".join(f(x) for x in v) + "}"
st = lambda s: '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'
value = lambda c, r, m: C[c]["income"] * R[r]["income"] * M["factors"][m]
order = sorted(((c, r, m) for c in range(len(C)) for r in range(len(R)) for m in range(len(M["factors"]))), key=lambda k: (-value(*k), k))
F = D["final"]; assert F["key"] // 100 == len(C) and F["income"] > value(*order[0])
L = ["# ERZEUGT von gen_tables.py aus car_data.json. Hier nichts von Hand aendern.",
     "# Schluessel eines Autos: Auto * 100 + Seltenheit * 10 + Stufe (0 normal, 1 Golden, 2 Diamond). Wird gespeichert, nie umnummerieren.", ""]
def put(name, typ, val): L.append(f"{name}:{typ} = {val}")
put("RarityNames", "[]string", arr([r["name"] for r in R], st)); put("RarityHex", "[]string", arr([r["color"] for r in R], st))
put("RarityFactors", "[]float", arr([r["income"] for r in R], fl)); put("RarityWeights", "[]float", arr([r["weight"] for r in R], fl)); put("RarityLuckPowers", "[]float", arr([r["luck_power"] for r in R], fl))
put("RarityRebirths", "[]int", arr([r.get("rebirth", 0) for r in R], str))
put("SeriesNames", "[]string", arr([s["name"] for s in S], st)); put("SeriesWeights", "[]float", arr([s["weight"] for s in S], fl)); put("SeriesLuckPowers", "[]float", arr([s["luck_power"] for s in S], fl))
for name, key in (("ContainerPrices", "prices"), ("ContainerTimers", "timers"), ("FirstFindCash", "first_find")):
    put(name, "[][]float", arr([s[key] for s in S], lambda v: arr(v, fl)))
put("SeriesCars", "[][]int", arr([[c["id"] for c in C if c["series"] == s] for s in range(len(S))], lambda v: arr(v, str)))
put("CarNames", "[]string", arr([c["name"] for c in C] + [F["name"]], st)); put("CarIncomes", "[]float", arr([c["income"] for c in C], fl)); put("CarSeries", "[]int", arr([c["series"] for c in C] + [len(S) - 1], str))
put("NormalCars", "int", len(C))
put("MergeNames", "[]string", arr(M["names"], st)); put("MergeFactors", "[]float", arr(M["factors"], fl)); put("MergeNeeded", "int", M["cars_needed"]); put("MergeRebirth", "int", M["rebirth"])
put("KeysByValue", "[]int", arr([F["key"]] + [c * 100 + r * 10 + m for c, r, m in order], str))
put("KeyValues", "[int]float", "map{" + f"{F['key']} => {fl(F['income'])}, " + ", ".join(f"{c * 100 + r * 10 + m} => {fl(value(c, r, m))}" for c, r, m in order) + "}")
put("GaragePrices", "[]float", arr(D["garages"]["prices"], fl)); put("GarageRebirths", "[]int", arr(D["garages"]["rebirth"], str))
put("TruckLuck", "[]float", arr(D["truck"]["luck"], fl)); put("TruckPrices", "[]float", arr(D["truck"]["prices"], fl)); put("TruckRebirths", "[]int", arr(D["truck"]["rebirth"], str))
put("TrackSlots", "[]int", arr(D["track"]["slots"], str)); put("TrackPrices", "[]float", arr(D["track"]["prices"], fl)); put("TrackRebirths", "[]int", arr(D["track"]["rebirth"], str))
put("SeatPrices", "[]float", arr(D["seats"]["prices"], fl)); put("SeatBonus", "float", fl(D["seats"]["bonus_percent"] / 100))
put("RebirthPrices", "[]float", arr(D["rebirth"]["prices"], fl)); put("RebirthBonus", "float", fl(D["rebirth"]["bonus_percent"] / 100))
put("PityLegendary", "int", D["pity"]["legendary"]); put("PityMythic", "int", D["pity"]["mythic"])
put("StartCash", "float", fl(D["start_cash"])); put("StartCarKey", "int", D["start_car"] * 100)
L.append("# So lange verdienen die Autos weiter, wenn man weg ist"); put("OfflineMinutes", "float", fl(D["offline_minutes"])); put("OfflineShare", "float", fl(D["offline_percent"] / 100)); put("LapSeconds", "float", fl(D["lap_seconds"]))
L += ["", "# Der letzte Wagen: nur nach dem letzten Rebirth, einmal je Spieler, Chance je gekauftem Container, spaetestens nach FinalPity Containern"]
put("FinalKey", "int", F["key"]); put("FinalRebirth", "int", F["rebirth"]); put("FinalChance", "float", fl(F["chance"])); put("FinalPity", "int", F["pity"])
L += ["", "# Parkhaus: Stockwerk 0 ist der Parkplatz am Boden"]
put("ParkPrices", "[]float", arr(D["park"]["prices"], fl)); put("ParkRebirths", "[]int", arr(D["park"]["rebirth"], str))
L += ["# Gemeinsame Zuege je Spieler fuer die drei Stufen des goldenen Konvois"]
put("ConvoyGoals", "[]int", arr(D["convoy_goals"], str))
L += ["# Ein Auto auf dem Werbeplatz bringt so viel mehr als auf der Strecke"]
put("AdBonus", "float", fl(D["ad_bonus"]))
L += ["# Ab diesem Rebirth ist man auch auf dem eigenen Platz immer schnell"]
put("FastRebirth", "int", D["fast_rebirth"])
L += ["", "# NUR ZUM TESTEN: Cheat-Code auf der Seite Einstellungen im Handy. Vor dem Veroeffentlichen CheatsOn auf false."]
put("CheatsOn", "logic", "false"); put("CheatCode", "string", st("1234")); put("FinalCode", "string", st("12345")); put("CheatMoney", "float", "1000000000000.0")
L += ["", "# Computergegner im Drag-Rennen: Stufe 0 bis BotTop. Sieg +1, Niederlage -2 (nachgerechnet mit scripts/race_sim.py)"]
put("BotStart", "int", 2); put("BotTop", "int", 8)
# Rundenform aus models/world.py, relativ zur Mitte der Strecke (5350, 0)
T = json.load(open(os.path.join(HERE, "models/out/layout.json"), encoding="utf8"))["track"]
put("TrackShape", "[]tuple(float, float)", arr(T, lambda p: f"({fl(round(p[0] - 5350, 1))}, {fl(round(p[1], 1))})"))
os.makedirs(os.path.join(HERE, "verse"), exist_ok=True)
open(os.path.join(HERE, "verse", "car_tables.verse"), "w", encoding="utf8", newline="\n").write("\n".join(L) + "\n")
print(len(C), "cars x", len(R), "rarities x", len(M["factors"]), "levels =", len(order), "keys written")
