# Models: status, 30 December 2026 (v3: rounder, new zones, parking lot). Exported, not seen in UEFN yet

`models/out` is up to date (32 files: the 31 old ones with the same slots and origin, plus SM_Parking). Backups: `models/out_v1` (old export), `models/src_v1` (old generators and import scripts).

## Changed
- All models now export smooth normals (soft up to 50 degrees, sharp edges stay sharp).
- Cars: ten new lofted bodies, 20-sided wheels with rims, mirrors, lights, grilles, spoilers. Length within 8 cm of before; 8-24 cm narrower in total (mirrors).
- Plot: rounded sign boards, each framed in the colour of its button; low bright button pedestals (58 cm; button device stays on z 100); small separate boards for MYTHIC / LEGENDARY; round palms, tyres, pylons, tower, trophy; corrugated containers; fences white with red caps.
- Floor zones: cash (banknote), drop (car and arrows), garages 1-6 (numbers), lever, offer (hazard stripes), each with dark outline, white border and strong colour. Centres unchanged.
- SM_Parking: 12 numbered stalls in two rows, aisle 500 cm, gate with PARKING board, blue P zone, light beams, NEXT CARS pedestal and board. Zebra crossing at the finish gate. Trophy moved to the end of the infield (5350,-1625).
- Middle: round kiosk, helmet, tyre monument, gates. Hills and mountains smooth.

## layout.json (old values identical, new keys)
Stalls (12 x [x,y,z,yaw]), BestButton [3080,880,100], BestSign [3355,880,265,180,190], ParkButton [4960,5,100], ParkSign [4705,5,215,0,170], ParkingSign [4500,310,410,180,190] (optional second PARKING picture on the lot's own gate). Signs = [x,y,z of the picture centre, facing, picture height].

## Triangles (before -> now)
PlotBuild 15434 -> 23929, PlotFloor 2353 -> 3557, Parking 3655 (new), Plaza 7840 -> 13670 (2544 of them the show car), Strip 8884 -> 12987, Lobby 1054 -> 1660, Stand 1020 -> 1324, Convoy 1228 -> 1764, Container 504 -> 592, Lock 420 -> 612, Light 240 -> 356, Lever 112 -> 166, Ground 1634 -> 4142, Tree 136 -> 454, Shops 408-696 -> 504-840, cars 1088-1420 -> 2271-2598. One plot with parking lot and 8 stands: 41733.
Over the 1.5x goal: Plaza (1.74x), Lobby (1.57x), Light, PlotFloor and Shop4 are at or just around it.

## Import order
10a, 10b, 10c, 10d (10d is new; every model and T_Palette changed, so all four), 15_props, 18_lods, 20_world, then 16_parking (20 deletes everything named W_), then 24, 30, 40, 50 as usual.

## Tools (in models/, py -3.12)
- `world.py` export; `view2.py out.png [views | parken]`, `view_scenes.py out.png mitte|strip|teile|autos`, `carsheet.py out.png 0 3 7`.
- `zcheck.py` near-coplanar faces and normals: 0 findings. `freecheck.py` free space, lane, stalls. `facecheck.py` picture planes taken from scripts/40_devices.py: all free.

## Open
- Album sign and gift box are 227 and 192 cm from their buttons (goal 250), as before.
- Import scripts and 16_parking.py are only syntax-checked. Normals setting (recompute_normals off) is in try/except; if the output shows "Normalen:", check that the cars look smooth.
- Preview light is not the game's light: check brightness, collision in the parking lot and frame rate in Performance Mode.
