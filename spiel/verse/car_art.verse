using { /Fortnite.com/Devices }
using { /Verse.org/Assets }
using { /Verse.org/Simulation }

# ============================================================================
# Welche Modelle und Lacke zu einem Auto gehoeren. Reihenfolge wie CarNames und RarityNames in car_tables.verse.
# ============================================================================
CarMeshes()<transacts>:[]mesh = array:
    CarArt.Meshes.SM_Car0_asset
    CarArt.Meshes.SM_Car1_asset
    CarArt.Meshes.SM_Car2_asset
    CarArt.Meshes.SM_Car3_asset
    CarArt.Meshes.SM_Car4_asset
    CarArt.Meshes.SM_Car5_asset
    CarArt.Meshes.SM_Car6_asset
    CarArt.Meshes.SM_Car7_asset
    CarArt.Meshes.SM_Car8_asset
    CarArt.Meshes.SM_Car9_asset

RarityPaint(Rarity:int):material =
    case (Rarity):
        1 => CarArt.Materials.MI_Paint_Rare{}
        2 => CarArt.Materials.MI_Paint_Epic{}
        3 => CarArt.Materials.MI_Paint_Legendary{}
        4 => CarArt.Materials.MI_Paint_Mythic{}
        5 => CarArt.Materials.MI_BoxFx5{}
        6 => CarArt.Materials.MI_BoxFx6{}
        7 => CarArt.Materials.MI_BoxFx7{}
        8 => CarArt.Materials.MI_BoxFx8{}
        _ => CarArt.Materials.MI_Paint_Common{}

SeriesPaint(Series:int):material =
    case (Series):
        1 => CarArt.Materials.MI_Series_Drift{}
        2 => CarArt.Materials.MI_Series_Sport{}
        _ => CarArt.Materials.MI_Series_Street{}

# Bewegte Lacke der Autos. RarityPaint oben gilt nur noch fuer die Container.
CarPaint(Car:int, Rarity:int):material =
    case (Car * 10 + Rarity):
        5 => CarArt.Materials.MI_Car0_5{}
        6 => CarArt.Materials.MI_Car0_6{}
        7 => CarArt.Materials.MI_Car0_7{}
        8 => CarArt.Materials.MI_Car0_8{}
        15 => CarArt.Materials.MI_Car1_5{}
        16 => CarArt.Materials.MI_Car1_6{}
        17 => CarArt.Materials.MI_Car1_7{}
        18 => CarArt.Materials.MI_Car1_8{}
        25 => CarArt.Materials.MI_Car2_5{}
        26 => CarArt.Materials.MI_Car2_6{}
        27 => CarArt.Materials.MI_Car2_7{}
        28 => CarArt.Materials.MI_Car2_8{}
        35 => CarArt.Materials.MI_Car3_5{}
        36 => CarArt.Materials.MI_Car3_6{}
        37 => CarArt.Materials.MI_Car3_7{}
        38 => CarArt.Materials.MI_Car3_8{}
        45 => CarArt.Materials.MI_Car4_5{}
        46 => CarArt.Materials.MI_Car4_6{}
        47 => CarArt.Materials.MI_Car4_7{}
        48 => CarArt.Materials.MI_Car4_8{}
        55 => CarArt.Materials.MI_Car5_5{}
        56 => CarArt.Materials.MI_Car5_6{}
        57 => CarArt.Materials.MI_Car5_7{}
        58 => CarArt.Materials.MI_Car5_8{}
        65 => CarArt.Materials.MI_Car6_5{}
        66 => CarArt.Materials.MI_Car6_6{}
        67 => CarArt.Materials.MI_Car6_7{}
        68 => CarArt.Materials.MI_Car6_8{}
        75 => CarArt.Materials.MI_Car7_5{}
        76 => CarArt.Materials.MI_Car7_6{}
        77 => CarArt.Materials.MI_Car7_7{}
        78 => CarArt.Materials.MI_Car7_8{}
        85 => CarArt.Materials.MI_Car8_5{}
        86 => CarArt.Materials.MI_Car8_6{}
        87 => CarArt.Materials.MI_Car8_7{}
        88 => CarArt.Materials.MI_Car8_8{}
        95 => CarArt.Materials.MI_Car9_5{}
        96 => CarArt.Materials.MI_Car9_6{}
        97 => CarArt.Materials.MI_Car9_7{}
        98 => CarArt.Materials.MI_Car9_8{}
        108 => CarArt.Materials.MI_CarFinal{}
        _ => LowPaint(Rarity)

LowPaint(Rarity:int):material =
    case (Rarity):
        1 => CarArt.Materials.MI_CarRare{}
        2 => CarArt.Materials.MI_CarEpic{}
        3 => CarArt.Materials.MI_CarLegendary{}
        4 => CarArt.Materials.MI_CarMythic{}
        _ => CarArt.Materials.MI_Paint_Common{}

# Golden und Diamond ueberdecken die Farbe der Seltenheit.
KeyPaint(Key:int):material =
    Level := Mod[Key, 10] or 0
    if (Level = 1):
        CarArt.Materials.MI_Paint_Golden{}
    else if (Level >= 2):
        CarArt.Materials.MI_Paint_Diamond{}
    else:
        CarPaint(Quotient[Key, 100] or 0, Quotient[Mod[Key, 100], 10] or 0)

# Je Auto fuenf Fassungen mit Effekten: leicht, Neon, Chrome, Lava, Galaxy. Danach der letzte Wagen.
FxMeshes()<transacts>:[]mesh = array:
    CarArt.Meshes.SM_Fx0_3_asset
    CarArt.Meshes.SM_Fx0_5_asset
    CarArt.Meshes.SM_Fx0_6_asset
    CarArt.Meshes.SM_Fx0_7_asset
    CarArt.Meshes.SM_Fx0_8_asset
    CarArt.Meshes.SM_Fx1_3_asset
    CarArt.Meshes.SM_Fx1_5_asset
    CarArt.Meshes.SM_Fx1_6_asset
    CarArt.Meshes.SM_Fx1_7_asset
    CarArt.Meshes.SM_Fx1_8_asset
    CarArt.Meshes.SM_Fx2_3_asset
    CarArt.Meshes.SM_Fx2_5_asset
    CarArt.Meshes.SM_Fx2_6_asset
    CarArt.Meshes.SM_Fx2_7_asset
    CarArt.Meshes.SM_Fx2_8_asset
    CarArt.Meshes.SM_Fx3_3_asset
    CarArt.Meshes.SM_Fx3_5_asset
    CarArt.Meshes.SM_Fx3_6_asset
    CarArt.Meshes.SM_Fx3_7_asset
    CarArt.Meshes.SM_Fx3_8_asset
    CarArt.Meshes.SM_Fx4_3_asset
    CarArt.Meshes.SM_Fx4_5_asset
    CarArt.Meshes.SM_Fx4_6_asset
    CarArt.Meshes.SM_Fx4_7_asset
    CarArt.Meshes.SM_Fx4_8_asset
    CarArt.Meshes.SM_Fx5_3_asset
    CarArt.Meshes.SM_Fx5_5_asset
    CarArt.Meshes.SM_Fx5_6_asset
    CarArt.Meshes.SM_Fx5_7_asset
    CarArt.Meshes.SM_Fx5_8_asset
    CarArt.Meshes.SM_Fx6_3_asset
    CarArt.Meshes.SM_Fx6_5_asset
    CarArt.Meshes.SM_Fx6_6_asset
    CarArt.Meshes.SM_Fx6_7_asset
    CarArt.Meshes.SM_Fx6_8_asset
    CarArt.Meshes.SM_Fx7_3_asset
    CarArt.Meshes.SM_Fx7_5_asset
    CarArt.Meshes.SM_Fx7_6_asset
    CarArt.Meshes.SM_Fx7_7_asset
    CarArt.Meshes.SM_Fx7_8_asset
    CarArt.Meshes.SM_Fx8_3_asset
    CarArt.Meshes.SM_Fx8_5_asset
    CarArt.Meshes.SM_Fx8_6_asset
    CarArt.Meshes.SM_Fx8_7_asset
    CarArt.Meshes.SM_Fx8_8_asset
    CarArt.Meshes.SM_Fx9_3_asset
    CarArt.Meshes.SM_Fx9_5_asset
    CarArt.Meshes.SM_Fx9_6_asset
    CarArt.Meshes.SM_Fx9_7_asset
    CarArt.Meshes.SM_Fx9_8_asset
    CarArt.Meshes.SM_Fx10_8_asset

# Farbe der leuchtenden Teile und des Scheins am Boden. Sonderfarben behalten die eigenen Farben des Autos.
GlowPaint(Rarity:int):material =
    case (Rarity):
        2 => CarArt.Materials.MI_FxEpic{}
        3 => CarArt.Materials.MI_FxLegendary{}
        4 => CarArt.Materials.MI_FxMythic{}
        8 => CarArt.Materials.MI_FxRainbow{}
        _ => CarArt.Materials.MI_Fx{}

GroundPaint(Rarity:int):material =
    case (Rarity):
        2 => CarArt.Materials.MI_AuraEpic{}
        3 => CarArt.Materials.MI_AuraLegendary{}
        4 => CarArt.Materials.MI_AuraMythic{}
        8 => CarArt.Materials.MI_AuraRainbow{}
        _ => CarArt.Materials.MI_Aura{}

# Raeder: stehen still, rollen auf der Strecke oder drehen schnell im Rennen (Material M_Wheel, 68_wheel_mat.py)
wheel_kind := enum{Still, Rolling, Racing}

WheelPaint(Kind:wheel_kind):material =
    case (Kind):
        wheel_kind.Still => CarArt.Materials.MI_WheelStill{}
        wheel_kind.Rolling => CarArt.Materials.MI_WheelRoll{}
        wheel_kind.Racing => CarArt.Materials.MI_WheelRace{}

# Slots: 0 Lack, 1 bleibt, dann bei CarMeshes 2 Raeder, bei FxMeshes 2 leuchtende Teile, 3 Schein am Boden, 4 Raeder.
# Full: alle Effekte. Ohne Full die leichte Fassung fuer Strecke und Parkplatz, wo viele Autos stehen.
DressCar(Prop:creative_prop, Key:int, Full:logic, Wheels:wheel_kind):void =
    if (Car := Quotient[Key, 100], Rarity := Quotient[Mod[Key, 100], 10]):
        if (Rarity < 2, Body := CarMeshes()[Car]):
            Prop.SetMesh(Body)
            Prop.SetMaterial(KeyPaint(Key), ?Index := 0)
            Prop.SetMaterial(WheelPaint(Wheels), ?Index := 2)
        else:
            Kind := if (Car >= NormalCars) then 0 else if (Full?, Rarity >= 5) then Rarity - 4 else 0
            if (Body := FxMeshes()[Car * 5 + Kind]):
                Prop.SetMesh(Body)
                Prop.SetMaterial(KeyPaint(Key), ?Index := 0)
                Prop.SetMaterial(GlowPaint(Rarity), ?Index := 2)
                Prop.SetMaterial(GroundPaint(Rarity), ?Index := 3)
                Prop.SetMaterial(WheelPaint(Wheels), ?Index := 4)

# Nur die Raeder umschalten, das Auto bleibt wie es ist.
SpinWheels(Prop:creative_prop, Key:int, Wheels:wheel_kind):void =
    Place := if (Rarity := Quotient[Mod[Key, 100], 10], Rarity < 2) then 2 else 4
    Prop.SetMaterial(WheelPaint(Wheels), ?Index := Place)

MiniMeshes()<transacts>:[]mesh = array:
    CarArt.Meshes.SM_Mini0_asset
    CarArt.Meshes.SM_Mini1_asset
    CarArt.Meshes.SM_Mini2_asset
    CarArt.Meshes.SM_Mini3_asset
    CarArt.Meshes.SM_Mini4_asset
    CarArt.Meshes.SM_Mini5_asset
    CarArt.Meshes.SM_Mini6_asset
    CarArt.Meshes.SM_Mini7_asset
    CarArt.Meshes.SM_Mini8_asset
    CarArt.Meshes.SM_Mini9_asset
    CarArt.Meshes.SM_Mini10_asset

# Kleines Auto fuer die Haende
DressMini(Device:carryable_spawner_device, Key:int):void =
    if (Body := MiniMeshes()[Quotient[Key, 100]]):
        Device.SetCarryableMesh(Body)
        Device.SetCarryableMaterial(KeyPaint(Key), ?Index := 0)

# Slot 0 Seltenheit, Slot 1 Serie. Offer = Serie * 10 + Seltenheit
DressContainer(Prop:creative_prop, Offer:int):void =
    Prop.SetMaterial(RarityPaint(Mod[Offer, 10] or 0), ?Index := 0)
    Prop.SetMaterial(SeriesPaint(Quotient[Offer, 10] or 0), ?Index := 1)

# Bilder der Schilder, die je nach Zustand wechseln
sign_kind := enum{GarageEmpty, GarageCountdown, GarageReady, GarageLocked, GaragePrice, AutoOn, AutoOff}

SignFace(Prop:creative_prop, Kind:sign_kind):void =
    Picture:material = case (Kind):
        sign_kind.GarageEmpty => CarArt.Materials.MI_sign_garage_empty{}
        sign_kind.GarageCountdown => CarArt.Materials.MI_sign_garage_countdown{}
        sign_kind.GarageReady => CarArt.Materials.MI_sign_garage_ready{}
        sign_kind.GarageLocked => CarArt.Materials.MI_sign_garage_locked{}
        sign_kind.GaragePrice => CarArt.Materials.MI_sign_garage_price{}
        sign_kind.AutoOn => CarArt.Materials.MI_sign_auto_pull_on{}
        sign_kind.AutoOff => CarArt.Materials.MI_sign_auto_pull_off{}
    Prop.SetMaterial(Picture, ?Index := 0)
