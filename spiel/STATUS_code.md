# Code: status, 30 December 2026

Files: `verse/car_manager.verse`, `car_art.verse`, `car_save.verse` (unchanged). Only checked with the language server, not built in UEFN, not played.

## Done
- `car_plot` is a `creative_device`, `TrackAnchor` + `TrackShape` replace `TrackPoints`, markers 30 cm under the floor (flat distance, 400 cm height tolerance, cars +32 cm).
- Picture signs with short live texts, `SignFace(Prop, Kind)` in car_art, sounds from `car_sounds`, race cash 30/10 s of income (at least 100/30).
- Bugs from the paper trace: lap turn of -340 degrees, possible endless loop while carrying, props that could be destroyed, a loading player taken for a new one, NEW missing with auto pull, album staying open under the race, race text sent 20 times a second, a locked garage button buying another garage.

## Not done
- Music switch for the player (no button for it). `car_sounds.MusicOffFor` is unused.
- LuckSign shows the price while no boost runs, although the picture says TIME LEFT.

## @editable of car_plot (40)
- `Home`: `teleporter_device`
- `PullButton`: `button_device`
- `BuyButton`: `button_device`
- `AutoButton`: `button_device`
- `TruckButton`: `button_device`
- `TrackButton`: `button_device`
- `SeatsButton`: `button_device`
- `RebirthButton`: `button_device`
- `LuckButton`: `button_device`
- `AlbumButton`: `button_device`
- `GiftButton`: `button_device`
- `GarageButtons`: `[]button_device`
- `GarageSigns`: `[]billboard_device`
- `OwnerSign`: `billboard_device`
- `ContainerSign`: `billboard_device`
- `PitySign`: `billboard_device`
- `PadSign`: `billboard_device`
- `SlotSign`: `billboard_device`
- `TruckSign`: `billboard_device`
- `TrackSign`: `billboard_device`
- `SeatsSign`: `billboard_device`
- `RebirthSign`: `billboard_device`
- `MythicSign`: `billboard_device`
- `TruckLevel`: `billboard_device`
- `TrackLevel`: `billboard_device`
- `SeatsLevel`: `billboard_device`
- `RebirthLevel`: `billboard_device`
- `LuckSign`: `billboard_device`
- `GiftSign`: `billboard_device`
- `GarageFaces`: `[]creative_prop`
- `AutoFace`: `creative_prop`
- `CashPad`: `creative_prop`
- `DropZone`: `creative_prop`
- `Container`: `creative_prop`
- `GarageBoxes`: `[]creative_prop`
- `GarageLocks`: `[]creative_prop`
- `CarryCar`: `creative_prop`
- `SeatProps`: `[]creative_prop`
- `Cars`: `[]creative_prop`
- `TrackAnchor`: `creative_prop`

## @editable of car_manager (17)
- `Plots`: `[]car_plot`
- `ConvoyButton`: `button_device`
- `ConvoySign`: `billboard_device`
- `ConvoyProps`: `[]creative_prop`
- `ConvoyEvery`: `float`
- `ConvoySeconds`: `float`
- `ConvoyPullsPerPlayer`: `int`
- `RaceBotButton`: `button_device`
- `RacePlayerButton`: `button_device`
- `RaceSign`: `billboard_device`
- `RaceCars`: `[]creative_prop`
- `RaceStarts`: `[]creative_prop`
- `RaceEnds`: `[]creative_prop`
- `RaceStartCamera`: `gameplay_camera_fixed_point_device`
- `RaceEndCamera`: `gameplay_camera_fixed_point_device`
- `Sounds`: `car_sounds`
- `FastTest`: `logic`
