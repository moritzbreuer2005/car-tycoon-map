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
        _ => CarArt.Materials.MI_Paint_Common{}

SeriesPaint(Series:int):material =
    case (Series):
        1 => CarArt.Materials.MI_Series_Drift{}
        2 => CarArt.Materials.MI_Series_Sport{}
        _ => CarArt.Materials.MI_Series_Street{}

# Golden und Diamond ueberdecken die Farbe der Seltenheit.
KeyPaint(Key:int):material =
    Level := Mod[Key, 10] or 0
    if (Level = 1):
        CarArt.Materials.MI_Paint_Golden{}
    else if (Level >= 2):
        CarArt.Materials.MI_Paint_Diamond{}
    else:
        RarityPaint(Quotient[Mod[Key, 100], 10] or 0)

# Slot 0 ist der Lack, der Rest bleibt wie im Modell.
DressCar(Prop:creative_prop, Key:int):void =
    if (Car := Quotient[Key, 100], Body := CarMeshes()[Car]):
        Prop.SetMesh(Body)
        Prop.SetMaterial(KeyPaint(Key), ?Index := 0)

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
