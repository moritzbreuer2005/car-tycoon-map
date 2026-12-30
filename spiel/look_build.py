# Bilder aller Autos fuers Handy: 1. "keys" schreibt die Liste, 2. scripts/90_look.py nimmt auf (look_shots), 3. "bilder" schneidet zu, 4. "verse" schreibt verse/car_looks.verse
# Nummer: normales Auto = Auto*21 + (Level 0: Seltenheit | sonst 9 + (Level-1)*6 + Gruppe), Gruppe: 0 Common/Rare, 1 Epic-Mythic, 2-5 Neon-Galaxy. Letzter Wagen = 210 + Level.
import re, sys, os, glob

def keys():
    code = open("verse/car_art.verse", encoding="utf8").read().split("LowPaint(Rarity:int)")[0]
    T = dict(re.findall(r"^\s+(\d+) => CarArt\.Materials\.(MI_Car(?:\d+_\d+|Final))\{\}", code, re.M))
    LOW = ["MI_Paint_Common", "MI_CarRare", "MI_CarEpic", "MI_CarLegendary", "MI_CarMythic"]
    G = {2: "Epic", 3: "Legendary", 4: "Mythic", 8: "Rainbow"}; LV = ["", "MI_Paint_Golden", "MI_Paint_Diamond"]; K = []
    def one(i, c, r, lv):
        paint = LV[lv] or T.get(str(c * 10 + r)) or LOW[r]; g = G.get(r, "")
        if c == 10: return (f"{i:03d}", "Fx10_8", (0, paint), (2, "MI_FxRainbow"), (3, "MI_AuraRainbow"))
        if r < 2: return (f"{i:03d}", f"Car{c}", (0, paint))
        return (f"{i:03d}", f"Fx{c}_{r if r > 4 else 3}", (0, paint), (2, "MI_Fx" + g), (3, "MI_Aura" + g))
    for c in range(10):
        for r in range(9): K.append(one(c * 21 + r, c, r, 0))
        for lv in (1, 2):
            for g, r in enumerate((0, 3, 5, 6, 7, 8)): K.append(one(c * 21 + 9 + (lv - 1) * 6 + g, c, r, lv))
    for lv in range(3): K.append(one(210 + lv, 10, 8, lv))
    return K

def bilder():
    from PIL import Image
    os.makedirs("look_out", exist_ok=True)
    X = [min(1, min(i, 255 - i) / 8) for i in range(256)]; Y = [min(1, min(i, 191 - i) / 8) for i in range(192)]
    for f in sorted(glob.glob("look_shots/*_h.png")):
        # Farbe ist mit der Deckung vorgerechnet und liegt auf dem Himmel: erst verkleinern, dann den Himmel abziehen. Alpha = Durchlaessigkeit.
        im = Image.open(f).convert("RGBA"); bg = im.getpixel((4, 4))[:3]
        d = list(zip(*[c.crop((69, 64, 699, 536)).resize((256, 192), Image.LANCZOS).tobytes() for c in im.split()])); o = bytearray()
        for i, (r, g, b_, v) in enumerate(d):
            al = 255 - v
            if al < 6: o += b"\0\0\0\0"; continue
            o += bytes(max(0, min(255, round((c - k * v / 255) * 255 / al))) for c, k in zip((r, g, b_), bg)) + bytes([round(al * X[i % 256] * Y[i // 256])])
        Image.frombytes("RGBA", (256, 192), bytes(o)).save(f"look_out/T_look_{os.path.basename(f)[:3]}.png")
    from PIL import Image
    F = sorted(glob.glob("look_out/*.png")); S = Image.new("RGB", (21 * 96, 11 * 72), (40, 60, 130))
    for i, f in enumerate(F):
        m = Image.open(f).resize((96, 72)); S.paste(m, (i % 21 * 96, i // 21 * 72), m)
    S.save("sheet_look.png"); print(len(F), "Bilder")

def verse():
    L = ["# Von look_build.py geschrieben: Bild jedes Autos genau so, wie es in der Welt aussieht.", "using { /Verse.org/Assets }", "",
         "LookIndex(Key:int)<transacts>:int =",
         "    Car := Quotient[Key, 100] or 0", "    Rarity := Quotient[Mod[Key, 100], 10] or 0", "    Level := Min(2, Mod[Key, 10] or 0)",
         "    Group := if (Rarity < 2) then 0 else if (Rarity < 5) then 1 else Rarity - 3",
         "    if (Car >= NormalCars) then 210 + Level else if (Level = 0) then Car * 21 + Rarity else Car * 21 + 9 + (Level - 1) * 6 + Group",
         "", "LookArt(Key:int)<transacts>:texture =", "    case (LookIndex(Key)):"]
    L += [f"        {i} => CarArt.Textures.T_look_{i:03d}" for i in range(1, 213)] + ["        _ => CarArt.Textures.T_look_000", "", "# Dasselbe Bild als Material fuer Schilder in der Welt", "LookPaint(Key:int):material =", "    case (LookIndex(Key)):"]
    L += [f"        {i} => CarArt.Materials.MI_look_{i:03d}{{}}" for i in range(1, 213)] + ["        _ => CarArt.Materials.MI_look_000{}", ""]
    open("verse/car_looks.verse", "w", encoding="utf8", newline="\n").write("\n".join(L))

if sys.argv[1] == "keys":
    K = keys(); assert [int(k[0]) for k in K] == list(range(213)); print("KEYS=" + repr(K))
elif sys.argv[1] == "bilder": bilder()
elif sys.argv[1] == "verse": verse()
