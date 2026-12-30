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
L = ["# ERZEUGT von gen_tables.py aus car_data.json. Hier nichts von Hand aendern.",
     "# Schluessel eines Autos: Auto * 100 + Seltenheit * 10 + Stufe (0 normal, 1 Golden, 2 Diamond). Wird gespeichert, nie umnummerieren.", ""]
def put(name, typ, val): L.append(f"{name}:{typ} = {val}")
put("RarityNames", "[]string", arr([r["name"] for r in R], st)); put("RarityHex", "[]string", arr([r["color"] for r in R], st))
put("RarityFactors", "[]float", arr([r["income"] for r in R], fl)); put("RarityWeights", "[]float", arr([r["weight"] for r in R], fl)); put("RarityLuckPowers", "[]float", arr([r["luck_power"] for r in R], fl))
put("SeriesNames", "[]string", arr([s["name"] for s in S], st)); put("SeriesWeights", "[]float", arr([s["weight"] for s in S], fl)); put("SeriesLuckPowers", "[]float", arr([s["luck_power"] for s in S], fl))
for name, key in (("ContainerPrices", "prices"), ("ContainerTimers", "timers"), ("FirstFindCash", "first_find")):
    put(name, "[][]float", arr([s[key] for s in S], lambda v: arr(v, fl)))
put("SeriesCars", "[][]int", arr([[c["id"] for c in C if c["series"] == s] for s in range(len(S))], lambda v: arr(v, str)))
put("CarNames", "[]string", arr([c["name"] for c in C], st)); put("CarIncomes", "[]float", arr([c["income"] for c in C], fl)); put("CarSeries", "[]int", arr([c["series"] for c in C], str))
put("MergeNames", "[]string", arr(M["names"], st)); put("MergeFactors", "[]float", arr(M["factors"], fl)); put("MergeNeeded", "int", M["cars_needed"]); put("MergeRebirth", "int", M["rebirth"])
put("KeysByValue", "[]int", arr([c * 100 + r * 10 + m for c, r, m in order], str))
put("KeyValues", "[int]float", "map{" + ", ".join(f"{c * 100 + r * 10 + m} => {fl(value(c, r, m))}" for c, r, m in order) + "}")
put("GaragePrices", "[]float", arr(D["garages"]["prices"], fl)); put("GarageRebirths", "[]int", arr(D["garages"]["rebirth"], str))
put("TruckLuck", "[]float", arr(D["truck"]["luck"], fl)); put("TruckPrices", "[]float", arr(D["truck"]["prices"], fl)); put("TruckRebirths", "[]int", arr(D["truck"]["rebirth"], str))
put("TrackSlots", "[]int", arr(D["track"]["slots"], str)); put("TrackPrices", "[]float", arr(D["track"]["prices"], fl)); put("TrackRebirths", "[]int", arr(D["track"]["rebirth"], str))
put("SeatPrices", "[]float", arr(D["seats"]["prices"], fl)); put("SeatBonus", "float", fl(D["seats"]["bonus_percent"] / 100))
put("RebirthPrices", "[]float", arr(D["rebirth"]["prices"], fl)); put("RebirthBonus", "float", fl(D["rebirth"]["bonus_percent"] / 100))
put("PityLegendary", "int", D["pity"]["legendary"]); put("PityMythic", "int", D["pity"]["mythic"])
put("StartCash", "float", fl(D["start_cash"])); put("StartCarKey", "int", D["start_car"] * 100)
put("OfflineHours", "float", fl(D["offline_hours"])); put("OfflineShare", "float", fl(D["offline_percent"] / 100)); put("LapSeconds", "float", fl(D["lap_seconds"]))
# Rundenform aus models/world.py, relativ zur Mitte der Strecke (5350, 0)
T = json.load(open(os.path.join(HERE, "models/out/layout.json"), encoding="utf8"))["track"]
put("TrackShape", "[]tuple(float, float)", arr(T, lambda p: f"({fl(round(p[0] - 5350, 1))}, {fl(round(p[1], 1))})"))
os.makedirs(os.path.join(HERE, "verse"), exist_ok=True)
open(os.path.join(HERE, "verse", "car_tables.verse"), "w", encoding="utf8", newline="\n").write("\n".join(L) + "\n")
print(len(C), "cars x", len(R), "rarities x", len(M["factors"]), "levels =", len(order), "keys written")
