# Car tycoon for Fortnite: specification, draft 2

## Decisions of the owner (29 December 2026)
- **Car names are joke versions of real makes** ("Nitsubishi" for Mitsubishi, "Folfo" for Volvo). Told: Epic's rule 1.7 forbids real brands and says nothing about joke names, so a rejection is possible. Therefore: all names only in `car_data.json`, own body shapes, no badges or logos, no make (also no joke make) in title, thumbnail, tags or description. The original game's joke names are not reused.
- **No V-Bucks shop.** Everything, boosts included, is bought with cash earned in the game.
- The other recommendations met no objection and count as agreed: no stealing, about 50 cars in 3 series, 5 rebirths, offline income up to 8 hours, 6 players, saving, English signs.

29 December 2026. Working folder name `CarRoll`; the map gets its own name. Source: recording `D:/NVIDIA Aufzeichnungen/Desktop/Desktop 2026.12.29 - 22.39.58.01.mp4` (817.9 s), a Roblox game listed as "Würfel für Autos" (cards in the video say "ROLL FOR CARS"), Triple Fox Games. **Status: confirmed by the owner with changes; UEFN project `Car_Tycoon` created, code builds with the editor's compiler; level empty, nothing placed or wired, not played.**

Marks: **seen** (second in the video), **calc** (calculated from seen values), **guess**, **plan** (our decision, open until the owner confirms).

## Built in code (29 December 2026)
- Numbers of version 1 are in `car_data.json`; they replace the seen numbers below where they differ.
- Dead end found on paper: whoever spends the start money on garage 2 has no income. Therefore everybody starts with one car.
- The best cars drive automatically, so no "equip best" button. A container that is too expensive stays until the next pull.
- Auto pull only pulls and buys before rebirth 1; afterwards it also opens and places.
- Selling only touches parked cars and asks twice. Merging always succeeds.
- Not in the code yet: drag race. Placeholder colours in the HUD until the designs exist.

## Core loop
- 10 s: pull the lever, a container comes out of the truck, buy it or let it go to the crusher, collect cash.
- 1 min: container in a garage, countdown, open, card wheel, car, carry it to the track.
- 10 min: next garage, more cars allowed, better truck luck, seats, collection rewards, rebirth.

## Rules
| Rule | Mark |
|---|---|
| Pulling is free, only buying costs. An unwanted container is crushed at the next pull | seen 90-102 |
| Container and car are carried overhead, their card beside them | seen 100, 149 |
| Garage: EMPTY, READY IN 00:xx, READY. Open by hand, wheel of cards spins about 3 s, silhouette, car, NEW | seen 142-149 |
| Only cars on the track earn; parked cars earn nothing | seen 130 |
| A car pays at the finish gate, about 9.4-10 s of its income per lap; cash waits on the pad until the player walks on it | seen payouts, calc |
| Income = sum of cars x seat bonus x active boosts | calc, fits everywhere |
| Guaranteed Legendary after 50 pulls, Mythic after 100, with visible counters | seen counters, calc totals |
| Auto roll in steps: BUY, SAVE UP, TO GARAGE, OPEN, TO TRACK, plus a container filter | seen 192-198 |
| "Equip best" post puts the best cars on the track | seen 724-730 |
| First find of a card pays once: 120 / 200 / 400 / 800 / 1.6K for Street; every few cards +0.10 luck | seen 520-560 |
| Rebirth 1: $500K, resets cash, keeps cars and upgrades, cash, luck and garage speed x1.1; opens truck 4, track 60, garages 5-6, next containers | seen 492 |
| Drag race: lights 3-2-1, five gears, shift in the green zone, EARLY / LATE, about 18 s. Practice against a bot without risk; real race: winner takes the loser's car | seen 10-40, 508 |
| Offline income exists; daily rewards 1-20 | seen 0, 93 |

## Numbers
| Thing | Values | Mark |
|---|---|---|
| Garages | first free, 1K, 5K, 20K, 100K + rebirth 1 | seen |
| Truck luck | x1, x55 (5K), x140 (125K), x200 (rebirth 1) | seen |
| Cars on track | 20, 40 (25K), 60 (rebirth 1), 6 levels | seen |
| Seats, +5 % each | free, 10K, 40K, 150K | seen |
| Street container price | 600 / 1K / ~2K / 4K / 8K | seen, Epic calc |
| Street car income/s | 6-9 / 8-12 / 13-17 / 24-34 / 40-47 | seen |
| Drift income/s | common 54-64, rare 71-77 | seen |
| Sport income/s | rare ~119, epic ~210 | seen, calc |
| Rarity factor | 1 / 1.35 / 2.2 / 3.7 / 6.3 | calc |
| Opening time | ~8 / 12 / 16 / 20 / 30 s Street; Drift 36 s, Sport up to 64 s | seen, calc |
| Income over time (with x4 boosts) | 12.6 at 0:02, 62 at 2:02, 377 at 4:32, 1.24K at 6:48, 4.33K at 10:46; without boosts 1.08K, 1.6K at 12:08 | seen |

## UEFN solution
| Part | Solution | Risk |
|---|---|---|
| Plots | 6 identical plots, one Verse manager, assignment at joining, freed at leaving | duplicate setup |
| Rolling | own weight table in Verse; result is saved first, then animated | must not look like a casino |
| Cars | own low-poly meshes as entities, keyframed movement on the client; about 12 visible per plot, all placed cars count | **performance unmeasured: first prototype** |
| Race | animated race with shift timing; no real vehicles, their speed cannot be set per car | |
| Saving | `weak_map(player, persistable class)`: version, money (float), counts per car ID, placed cars, levels, last seen | the first structure is permanent |
| Offline income | `GetSecondsSinceEpoch()`, cap 8 h | paying twice |
| Prompts | interactable entity, owner only; button device as fallback | |
| Menus | Verse UI in pages, no scrolling | touch |

## Not taken over, and why
- **Losing or winning a car as a stake**: betting on duels is banned (Epic 1.11, `publishing.md`). Plan: the winner gets a container, the loser loses nothing.
- **Wheel of cards**: gambling themes are banned even without real money. Plan: doors open, silhouette, reveal; odds shown on the sign.
- **Shop**: selling cars for V-Bucks is banned (4.4.6), paid random items need odds and age checks. Plan: no V-Bucks.
- Real car brands and their parodies, the original's name, texts, layouts and Christmas decoration. Plan: own cars, name and look.
- "Like and join the group" for free money. Plan: a free gift every 10 minutes for everybody.

## Plan for version 1 (open)
- 6 players, own plot each, nobody can steal.
- 10 own car bodies x 5 rarities = 50 cars in 3 series, 15 containers. More series after rebirth later.
- Rebirth 1 to 5, merging, collection, auto pull, races against a bot and other players, daily reward, offline income.
- Own idea: **golden convoy**, about every 10 minutes a golden truck stops in the middle; all players pull together, everybody gets a container.
- Warning before selling a car that is better than one on the track (happened in the video at 764).
- Signs in English.

## Looked up (29 December 2026)
Sources: Roblox API pages of the game (official), gameplay videos about 2-3 weeks old (before update 2.9 rebalanced prices and luck, so use as curves), KodeGG guide (secondary). No real player reviews found.

- Original name: "Roll for Cars". Start money $1K, first garage timer only 2 s.
- **Luck moves the series, not only the rarity.** Odds Street / Sport / Exotic / Hyper / Ultimate: at 1 % luck 100 / 0.2 / ~0 / ~0 / ~0; at 61 % 83 / 17 / 0.2 / 0.02 / ~0; at 1,310 % 2.8 / 17 / 37 / 40 / 3.7.
- Container prices: Sport Legendary 160K, Mythic 400K; Exotic 1M to 80M; Hypercar 250M to 40B; Ultimate from 400B. Payback of one container grows from ~85 s to ~14 h, multipliers close the gap.
- Truck: level 6 x300 (next 270M), level 7 x380, level 8 x470 (next x620, needs rebirth 6).
- Seats, further prices: 500K, 2M, 7M, 25M, 160M.
- Rebirth prices: 500K, 5M, 50M, 500M, 2.5B. Only cash is reset.
- Merging identical cars after rebirth 1: Golden x3, Diamond x10, Void x30, Celestial x100. 3 cars 60 %, 4 cars 80 %, 5 cars 100 %; a failure destroys all.
- Race: best of three against others, all cars equally fast, only timing counts.
- Official badge numbers: 5.82M joined, 53 % reached 50 rolls, 7 % reached 1,000.
- Criticised in videos: unaffordable rare containers rolling past, long timers, cars missed because garages are full, automation playing alone, shop pressure, lag with many cars.

Plan from this: merging always succeeds (3 identical = Golden); a rare container that is too expensive can be reserved; a small storage when garages are full; timers never longer than 60 s in version 1.

## Still open
- Current prices after update 2.9, sell formula, offline formula: set our own.

## Material
`frames/` every 2 s, `fine_unbox/`, `fine_roll/`, `sheets/` overviews.
