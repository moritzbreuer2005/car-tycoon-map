# Sounds: status, 29 December 2026

## Done
- `sounds/make_sounds.py` makes and measures 23 own WAV files (48 kHz, 16 bit, mono; synthesised, no foreign recordings). `make_sounds.py check` only measures.
- `sounds/devices.json`: field, WAV, device label `Snd_<Field>`, options, where to call.
- `verse/car_sounds.verse`: class `car_sounds`.
- Checks: CHECK_RESULT

## Not done
- `car_manager.verse` does not call the sounds yet (not this agent's file). Needs `@editable Sounds:car_sounds = car_sounds{}`.
- Nothing imported, placed or wired in UEFN.
- **Nobody has heard any sound**, neither as a file nor in the game. Only measured.

## Function per event
| Call `Sounds.` | Where in car_manager.verse |
|---|---|
| `LeverFor(Me.Player)` | `Pull`, after the time check |
| `DropFor` | `SendBox`, after `Box.MoveTo`; the function has no player yet, pass one |
| `BuyFor` | `Buy`, purchase worked |
| `DeniedFor` | red "not possible" toasts (not enough cash, locked, hands full) |
| `ReadyFor` | `CheckBays`, state becomes Ready |
| `GarageOpenFor`, then `RevealFor(Player, Rarity)` about 0.7 s later | `OpenBay` |
| `CashFor` | `CheckPosition`, cash collected; at most every few seconds, the pad pays on every tick |
| `UpgradeFor` | garage, truck, track, seats, luck bought |
| `MergeFor` | `MergeAll`, Merged > 0 |
| `RebirthFor` | `DoRebirth`, worked |
| `GiftFor` | `Welcome` (daily reward), `TakeGift` |
| `ConvoyHornFor` | `RunConvoy` start, once for each player |
| `ConvoyDoneFor` | `RunConvoy`, each helper |
| `RaceBeepFor` / `RaceGoFor` | `RunRace`, 3-2-1 / GO, each human driver |
| `ShiftFor(Player, Word)` | `ShiftLoop`; GOOD stays silent |
| `RaceEndFor(Player, Won)` | `RunRace`, YOU WIN / SO CLOSE |
| `MusicOnFor` / `MusicOffFor` | after joining / a switch for the player |

With auto pull on, leave out lever, drop and buy, otherwise it never gets quiet.

## Device options
Can Be Heard By = Instigator Only, Play On Hit = False, Enable Spatialization = False, Enable Volume Attenuation = False, Restart Audio When Activated = True (Music: False), Volume from devices.json. `Audio` only through Python: `actor.set_editor_property("Audio", wave)`. Music: the device showed no loop option, so set `looping` on the imported SoundWave.

## Test in the game
- Two players trigger the same sound at once: does one cut off the other?
- Does the music loop without a gap after import?
