# Car tycoon map: 2D design set

Everything in this folder is original 2D art for the map. It is drawn by code, so a new name or number needs only a new export.

| Folder or file | Content |
|---|---|
| `png/` | Finished pictures for UEFN |
| `svg/` | Editable source of every PNG, same name |
| `data/design-data.json` | Cars, names, income, rarities, series, colours, map name proposals |
| `data/texts.json` | All fixed English texts |
| `data/files.json` | Every file with size, purpose, colours and the exact position of each live field |
| `FILES.md`, `TEXTS.md` | The same as readable tables |
| `build/` | Drawing code |
| `fonts/` | Kanit (SIL Open Font License 1.1, text in `fonts/OFL.txt`) |

## Change a name or a number

1. Edit `data/design-data.json` (for example `"model": "Huracoon"`) or `data/texts.json`.
2. Export again (Node 18 or newer):

```bash
npm install
```

```bash
npx playwright install chromium
```

```bash
npm run build
```

A part of the name exports only matching files, for example `npm run build -- huracoon`. The build fits every text into its panel. It reports text that leaves its box or touches other text; `0 text problems` is the goal. Keep the `id` of a car when only its name changes, then the file names stay the same.

## How the parts work together

- **Cards:** the 50 files in `png/cards/` are complete. The files in `png/cards/overlays/` have the same size and are laid on top: NEW, count, PARKED, GOLDEN, DIAMOND. GOLDEN and DIAMOND cover the income, so the game writes the new value there. `png/cards/blank/` holds empty cards.
- **Live fields:** signs, HUD parts and menus are exported empty. `png/**/examples/` shows them filled. Positions are in `data/files.json` under `liveFields` (x, y, w, h in the size shown at 1080p, colour, alignment).
- **HUD and menu parts** are exported at 2x. Show them at the size in the column "Shown at 1080p".
- **Rarity** is always colour + shape + 1 to 5 bars. **Series** is always colour + symbol. Both work without colour.
- **Rev meter:** the needle only slides sideways, nothing has to rotate. The green zone is its own picture and can be moved.
- **Live numbers in this font:** `png/digits/` has single characters (0-9 $ , . : / + % x s K M B) in case the font itself cannot be used in UEFN.

## Notes for UEFN

These points come from search results about Epic's texture page and forum, not from a test in UEFN:

- Epic asks for texture sides that are powers of two. 1920x1080 and 1024x1536 are not. The texture setting "Padding and Resizing" can pad or stretch them. Icons, containers, digits and the floor picture already fit.
- Font import for UI was still a feature request in the forum thread that was found.

## Look

Chamfered "pit board" panels, flat facets like the low-poly cars, one thick dark blue outline (`#0B1A3C`), red-white kerb strips, gold and blue. No gradients on parts, no small details.

Kanit Black Italic is used for titles and numbers, Kanit ExtraBold for hint lines.

## Still placeholders

- The map name: three proposals in `png/logo/`; the choice is open. The names were not checked against trademarks.
- Prices, levels, timers and prize amounts in the examples are samples.
- Income is rounded to whole dollars; the rounding in the game code decides.
- Car names are jokes on real makes and may have to change if Epic rejects them.
