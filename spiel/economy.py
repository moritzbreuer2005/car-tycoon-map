"""Plays the tycoon on paper with the numbers from car_data.json: minutes until every step, for several random runs.

  python economy.py [runs] [hours]      default 12 runs, 12 hours of play
Model: an active player with auto pull (one pull every 5 s), buys what pays back quickly, always equips the best cars,
merges three identical cars as soon as possible, collects all cash. No offline income, no convoy, no daily rewards.
"""
import heapq, json, os, random, statistics, sys
D = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "car_data.json"), encoding="utf8"))
RUNS = int(sys.argv[1]) if len(sys.argv) > 1 else 12
HOURS = float(sys.argv[2]) if len(sys.argv) > 2 else 12.0
R, S, CARS = D["rarities"], D["series"], D["cars"]
BY_SERIES = [[c for c in CARS if c["series"] == s] for s in range(len(S))]
PULL = 5.0

def weights(luck, reb=0):
    return [(s, r, S[s]["weight"] * luck ** S[s]["luck_power"] * R[r]["weight"] * luck ** R[r]["luck_power"])
            for s in range(len(S)) for r in range(len(R)) if R[r].get("rebirth", 0) <= reb]

def avg_income(s, r):
    return statistics.mean(c["income"] for c in BY_SERIES[s]) * R[r]["income"]

def run(seed):
    rng = random.Random(seed); t = 0.0; cash = D["start_cash"]; owned = {(D["start_car"], 0, 0): 1}; log = {}; found = set()
    garage = truck = track = seat = reb = 0; busy = []; leg = myth = 0; bought = 0
    merge = D["merge"]
    def note(k):
        log.setdefault(k, t / 60)
    def value(k): return CARS[k[0]]["income"] * R[k[1]]["income"] * merge["factors"][k[2]]
    def board():
        left = D["track"]["slots"][track]; total = 0.0; low = 0.0
        for k in sorted(owned, key=value, reverse=True):
            n = min(left, owned[k]); total += n * value(k); left -= n
            if left == 0: low = value(k); break
        return total, (low if left == 0 else 0.0)
    def mult(): return (1 + D["seats"]["bonus_percent"] / 100 * seat) * (1 + D["rebirth"]["bonus_percent"] / 100 * reb)
    total, low = board(); inc = total * mult(); W = weights(D["truck"]["luck"][0] * 1.0, reb); reserved = None
    while t < HOURS * 3600:
        t += PULL; cash += inc * PULL
        while busy and busy[0][0] <= t:
            _, _, s, r = heapq.heappop(busy); c = rng.choice(BY_SERIES[s]); k = (c["id"], r, 0)
            owned[k] = owned.get(k, 0) + 1
            if (c["id"], r) not in found: found.add((c["id"], r)); cash += S[s]["first_find"][r]
            if reb >= merge["rebirth"]:
                while owned.get(k, 0) >= merge["cars_needed"] and k[2] + 1 < len(merge["factors"]):
                    owned[k] -= merge["cars_needed"]; k = (k[0], k[1], k[2] + 1); owned[k] = owned.get(k, 0) + 1; note("merge %d" % k[2])
            total, low = board(); inc = total * mult()
        # upgrades: cheap compared with income, in fixed order of usefulness
        limit = max(inc * 420, 1000)
        def can(name, i, table): return i + 1 < len(table["prices"]) and table.get("rebirth", [0] * 99)[i + 1] <= reb and table["prices"][i + 1] <= min(cash, limit)
        saving = reb < len(D["rebirth"]["prices"]) and inc * 900 >= D["rebirth"]["prices"][reb]
        if can("track", track, D["track"]) and sum(owned.values()) >= D["track"]["slots"][track]:
            track += 1; cash -= D["track"]["prices"][track]; note("track %d" % (track + 1))
        elif can("garage", garage, D["garages"]): garage += 1; cash -= D["garages"]["prices"][garage]; note("garage %d" % (garage + 1))
        elif can("truck", truck, D["truck"]): truck += 1; cash -= D["truck"]["prices"][truck]; note("truck %d" % (truck + 1)); W = weights(D["truck"]["luck"][truck] * (1 + D["rebirth"]["bonus_percent"] / 100 * reb), reb)
        elif can("seats", seat, D["seats"]): seat += 1; cash -= D["seats"]["prices"][seat]; note("seats %d" % seat)
        total, low = board(); inc = total * mult()
        if reb < len(D["rebirth"]["prices"]) and cash >= D["rebirth"]["prices"][reb]:
            cash = D["start_cash"]; reb += 1; note("REBIRTH %d" % reb); W = weights(D["truck"]["luck"][truck] * (1 + D["rebirth"]["bonus_percent"] / 100 * reb), reb); inc = total * mult()
        if saving or len(busy) > garage: continue
        if reserved: s, r = reserved
        else:
            leg += 1; myth += 1
            s, r, _ = rng.choices(W, [w[2] for w in W])[0]
            if myth >= D["pity"]["mythic"]: r = 4
            elif leg >= D["pity"]["legendary"]: r = max(r, 3)
            if r >= 3: leg = 0
            if r == 4: myth = 0
        price = S[s]["prices"][r]; gain = max(0.0, avg_income(s, r) - low) * mult()
        useful = gain > 0 or reb >= merge["rebirth"] and price < inc * 20
        if not useful: reserved = None; continue
        if price <= cash:
            cash -= price; reserved = None; bought += 1; heapq.heappush(busy, (t + S[s]["timers"][r], bought, s, r))
            for name, rr in (("first Epic", 2), ("first Legendary", 3), ("first Mythic", 4)):
                if r == rr: note(name)
            if s: note("first " + S[s]["name"])
        elif price < inc * 120: reserved = (s, r)
    log["_income"] = inc; log["_found"] = len(found); log["_bought"] = bought
    return log

logs = [run(i) for i in range(RUNS)]
keys = sorted({k for l in logs for k in l if k[0] != "_"}, key=lambda k: statistics.median([l.get(k, 1e9) for l in logs]))
print(f"{'step':18}{'reached':>8}{'median':>9}{'fastest':>9}{'slowest':>9}   minutes, {RUNS} runs of {HOURS:g} h")
for k in keys:
    v = [l[k] for l in logs if k in l]; print(f"{k:18}{len(v):>5}/{RUNS}{statistics.median(v):9.1f}{min(v):9.1f}{max(v):9.1f}")
for k, n in (("_income", "income/s at the end"), ("_found", f"different cars of {len(CARS) * len(R)}"), ("_bought", "containers bought")):
    v = [l[k] for l in logs]; print(f"{n}: median {statistics.median(v):,.0f}, {min(v):,.0f} to {max(v):,.0f}")
for L in D["truck"]["luck"]:
    w = weights(L); tot = sum(x[2] for x in w); print("luck x%-3g" % L, "  ".join(f"{S[s]['name']} {100 * sum(x[2] for x in w if x[0] == s) / tot:.1f} %" for s in range(len(S))), "| Mythic %.2f %%" % (100 * sum(x[2] for x in w if x[1] == 4) / tot))
