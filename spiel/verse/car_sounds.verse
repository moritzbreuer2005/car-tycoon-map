using { /Fortnite.com/Devices }
using { /Verse.org/Simulation }

# ============================================================================
# Klaenge. Je Klang ein Audio Player mit dem Namen Snd_<Feld>, Zuordnung und Optionen in sounds/devices.json.
# Play(Agent) erreicht nur diesen Spieler, aber nur mit "Can Be Heard By" = Instigator Only.
# Eigenes Geraet "Sounds" im Level, im Manager mit dem Feld Sounds verbunden.
# ============================================================================
car_sounds := class(creative_device):
    @editable Lever:audio_player_device = audio_player_device{}
    @editable Drop:audio_player_device = audio_player_device{}
    @editable Buy:audio_player_device = audio_player_device{}
    @editable Denied:audio_player_device = audio_player_device{}
    @editable Ready:audio_player_device = audio_player_device{}
    @editable GarageOpen:audio_player_device = audio_player_device{}
    @editable RevealCommon:audio_player_device = audio_player_device{}
    @editable RevealRare:audio_player_device = audio_player_device{}
    @editable RevealMythic:audio_player_device = audio_player_device{}
    @editable Cash:audio_player_device = audio_player_device{}
    @editable Upgrade:audio_player_device = audio_player_device{}
    @editable Merge:audio_player_device = audio_player_device{}
    @editable Rebirth:audio_player_device = audio_player_device{}
    @editable Gift:audio_player_device = audio_player_device{}
    @editable ConvoyHorn:audio_player_device = audio_player_device{}
    @editable ConvoyDone:audio_player_device = audio_player_device{}
    @editable RaceBeep:audio_player_device = audio_player_device{}
    @editable RaceGo:audio_player_device = audio_player_device{}
    @editable ShiftPerfect:audio_player_device = audio_player_device{}
    @editable ShiftBad:audio_player_device = audio_player_device{}
    @editable RaceWon:audio_player_device = audio_player_device{}
    @editable RaceLost:audio_player_device = audio_player_device{}
    # Endlos nur, wenn an der SoundWave "Looping" an ist
    @editable Music:audio_player_device = audio_player_device{}

    # Container und Garage
    LeverFor(Agent:agent):void = Lever.Play(Agent)
    DropFor(Agent:agent):void = Drop.Play(Agent)
    BuyFor(Agent:agent):void = Buy.Play(Agent)
    DeniedFor(Agent:agent):void = Denied.Play(Agent)
    ReadyFor(Agent:agent):void = Ready.Play(Agent)
    GarageOpenFor(Agent:agent):void = GarageOpen.Play(Agent)

    # Rarity 0 bis 4 wie RarityNames
    RevealFor(Agent:agent, Rarity:int):void =
        if (Rarity >= 4):
            RevealMythic.Play(Agent)
        else if (Rarity >= 1):
            RevealRare.Play(Agent)
        else:
            RevealCommon.Play(Agent)

    # Auf der Geldplatte kommt staendig Geld: CashFor nur alle paar Sekunden rufen.
    CashFor(Agent:agent):void = Cash.Play(Agent)
    UpgradeFor(Agent:agent):void = Upgrade.Play(Agent)
    MergeFor(Agent:agent):void = Merge.Play(Agent)
    RebirthFor(Agent:agent):void = Rebirth.Play(Agent)
    GiftFor(Agent:agent):void = Gift.Play(Agent)

    # Die Hupe hoeren alle: im Manager fuer jeden Spieler einmal rufen.
    ConvoyHornFor(Agent:agent):void = ConvoyHorn.Play(Agent)
    ConvoyDoneFor(Agent:agent):void = ConvoyDone.Play(Agent)

    # Rennen
    RaceBeepFor(Agent:agent):void = RaceBeep.Play(Agent)
    RaceGoFor(Agent:agent):void = RaceGo.Play(Agent)
    RaceEndFor(Agent:agent, Won:logic):void =
        if (Won?) then RaceWon.Play(Agent) else RaceLost.Play(Agent)

    # Word aus car_racer.Shift. GOOD bleibt still.
    ShiftFor(Agent:agent, Word:string):void =
        if (Word = "PERFECT!"):
            ShiftPerfect.Play(Agent)
        else if (Word = "EARLY" or Word = "LATE"):
            ShiftBad.Play(Agent)

    MusicOnFor(Agent:agent):void = Music.Play(Agent)
    MusicOffFor(Agent:agent):void = Music.Stop(Agent)
