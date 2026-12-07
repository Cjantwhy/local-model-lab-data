# Cape Verity Light — Conservation Record 014
### A plaque that ages while you stand in front of it

---

## 1. Concept

One object, filling the screen: a bronze commemorative plaque bolted to the granite base of a decommissioned lighthouse on its north face, where the sea spray never dries.

The page does not "apply" a decay filter. It performs the actual maintenance history that was skipped. Over roughly four and a half minutes you watch salt bloom, the shallow-etched visitor information corrode away first (because it was acid-etched only 1 mm deep), wax infill crack and lift, lichen colonise the mortar joints, rain arrive, rust bleed down from the bolt heads — and finally, in a gust, both top bolts shear and the whole plaque falls away off-frame to land tilted at the bottom of the composition.

**The payoff:** behind it, for 113 years protected from the weather by the bronze, is the original 1861 granite tablet — paler, crisper, its deep-cut dedication still legible, plus a line scratched by hand long after work hours: *"I HAVE NOT MISSED A NIGHT."* The institution's administrative text was shallow and died first; the human record was cut deep and survived. Meaning is what corrosion reveals rather than destroys.

Three things should stay with the visitor: (a) they can **wipe** the corrosion away with the pointer, and within ten seconds it always comes back; (b) a single missing letter in an iron "KEEP TO THE INNER PATH" notice, eaten through by rust at 3:25; (c) the counter that reaches *"WEATHERING INDEX 100 / 100 · RECORD CLOSED"* at exactly 4:32 and then stops.

---

## 2. Mood, palette, typography

Cold, damp, patient, photographic — a conservation survey frame, not a haunted-house effect. No jumps, no gore, no sepia vignette cliché; the drama is entirely in surface truth.

| Role | Hex |
|---|---|
| Near-black / sky void | `#0B0E11` |
| Wet granite base | `#6B6862` |
| Dry exposed granite (revealed stone) | `#8E8A80` |
| Weathered dark rind | `#4A4944` |
| Damp streaks, shadows | `#3B3F41`, `#2E3235` |
| Fog / mist bands | `#566D7E`, `#8FA3AE`, highlight `#C7D3D8` |
| Lichen | `#A3AE6B` (pale), `#7E8C52`, deep moss `#3F4B2E` |
| Bronze: bright face / mid / dull | `#B08D57` / `#8A6A3C` / `#6B5637` |
| Verdigris | `#4C8578`, `#7FB1A3` |
| Rust | `#8C4A22`, bright bleed `#B9682F` |
| Wax-black infill / sheen / metal under flakes | `#17181A` / `#2E3033` / `#C6A266` |
| Enamel ground / white / chip-bare | `#101215` / `#EDEAE0` / `#4A3B33` |
| Chrome type grey | `#97A0A8` at 55% opacity |

**Typefaces (Google Fonts):** **Cinzel** 400/600/700 for every inscriptional surface — bronze plaque, granite tablet, enamel sign — with wide letterspacing to read as cut capitals. **Special Elite** 400 only for in-world paper-free stencils: the conservation record line, location caption, controls, and the painted iron warning notice.

---

## 3. Composition (1440×900, fixed, no scroll)

The whole scene is built at 1440×900 and uniformly scaled/centred to fit any window; `overflow: hidden`. Background layer order: granite wall → recessed tablet with 1861 inscription → bronze plaque → weathering layers (salt film canvas, verdigris/rust SVG, lichen canvas, crack paths) → side artefacts → fog bands → rain canvas → grain + vignette.

- **Wall:** full bleed. Horizontal mortar courses every 108 px from y=24, vertical joints staggered per course, 3 px wide `#3B3F41`. Lighting from upper left; corner vignette to `#0B0E11` at 45%.
- **Granite tablet (the hidden record):** x 340→1100, y 140→600 (760×460), recessed with a 6 px inner shadow.
- **Bronze plaque:** exactly the same footprint, border groove inset 20 px with a beaded inner rule. Four hex bolts at (378,178), (1062,178), (378,562), (1062,562).
- **Enamel sign:** x 96→396, y 250→354, rotated −1.5°.
- **Iron warning notice:** x 1180→1380, y 250→510, rotated +2°.
- **Location caption:** x 96, y 96, Special Elite 12 px, tracking .22 em.
- **Conservation record line:** x 96, y 856. Controls: bottom right, same baseline.
- **Fallen plaque (after 3:58):** rests across the lower band, rotated −14°, its bottom edge cropped by the viewport bottom, top edge at about y=628.

---

## 4. All visible copy, word for word

**Location caption:** `CAPE VERITY LIGHT — NORTH FACE, FOOT OF TOWER · GRANITE, BRONZE, ENAMEL, WROUGHT IRON`

**Bronze plaque (raised bronze capitals on wax-black field):**
```
CAPE VERITY LIGHT
GRANITE TOWER · FIRST LIT 1861 · AUTOMATED 1974

THIS STATION WAS ESTABLISHED IN THE YEAR 1861 AND VACATED
ON THE 30TH DAY OF APRIL 1974.

THE LIGHT IS NOW TENDED BY MACHINERY WITHOUT HUMAN HAND.
THE KEEPERS' HOUSES ARE LEASED TO THE VERITY LIGHT TRUST.
```
Below a centred divider groove, in shallow acid-etch:
```
VERITY LIGHT TRUST · REGISTERED SCOTTISH CHARITY SC040218
OPEN TO VISITORS APRIL TO SEPTEMBER · LECTURES THURSDAY 3PM · ADMISSION £6
ENQUIRIES 01857 553 118 · RECORDS@VERITYLIGHT.ORG

CAST BY H. & J. BRANNIGAN, GLASGOW            No. 47 OF 60
```

**Enamel sign:** `CAPE VERITY LIGHT` / `OPEN TO VISITORS APRIL–SEPTEMBER`

**Iron notice (stencilled):** `DANGER` / `LOOSE MASONRY ABOVE` / `KEEP TO THE INNER PATH` / `VERITY LIGHT TRUST`

**Revealed 1861 granite tablet:**
```
ERECTED BY PUBLIC SUBSCRIPTION IN THE TWENTY-FOURTH YEAR OF QUEEN VICTORIA
ANNO DOMINI 1861
— ◆ —
TO THE GLORY OF GOD AND FOR THE SAFETY OF ALL WHO PASS THESE WATERS

THOMAS MARLOW, FIRST KEEPER      MARGARET BONE
JOANNA MARLOW                    JEMIMA TULLOCH
ALEXANDER DOUGLAS                WILLIAM SANDISON
ELIAS FENWICK                    ISABELLA SANDISON, KEEPER 1869–1874
ROBERT STORRAR                   ANDREW LEASK
```
Hand-scratched lower left, same capitals but jittered ±2 px vertically and ±1.5° per glyph, cut deeper and uneven: `I HAVE NOT MISSED A NIGHT` then smaller below-right `T.M.` Lower right corner: nine rows of five-bar tally marks, the last row four bars only.

**Record line:** `CONSERVATION RECORD 014 · EXPOSURE 02:14 · WEATHERING INDEX 62 / 100` — at close it becomes `... · RECORD CLOSED`.
**Controls:** `SOUND OFF` and `BEGIN AGAIN`.

---

## 5. The aging script (T = seconds since load; all randomness from a fixed seed so every visitor sees the same plaque)

| T | What happens |
|---|---|
| 0–8 | Fade up from `#0B0E11` over 1.2 s; fog drifts in; bronze is crisp and warm. Counter starts at 00:00 / index 0. |
| 8–48 | Global salt-dust film rises to 12% opacity. Six lichen specks appear on mortar joints and the plaque's top ledge, each growing over 90–160 s from r=0. Light cools toward `#566D7E`. |
| 35 onward | Hairline cracks in the wax infill, one every ~6 s, up to 14 by T=125. |
| 42–170 | Verdigris blooms grow from each bolt to ~46 px; green drip streaks below the top bolts lengthen to full over T=50–200. Rust bleeds onto granite beneath both bottom bolts, scaleY 0→1. |
| 45–170 | **Shallow type dies first:** the etched band loses its bevel highlight (T=45–90), then each character's dark core fades with a left-to-right stagger; phone number is only a suggestion by T=120, ghost outlines by T=170. |
| 88 onward | Water beads from the plaque's bottom edge every ~7.4 s ± jitter; each drop darkens the granite below for 3.2 s and leaves an accumulating tide stain. |
| 96–210 | Enamel spalls: chips through the white ground exposing bare metal, eleven glyphs damaged in total; by T=190 the second line reads `OPEN T___SIT__`. |
| 150–246 | Thin rain begins at T=150 (full by 175), −12° slant, ~110 drops. Abruptly stops over 2 s at T=246. |
| 158–232 | Fourteen wax flakes curl up along letter edges; nine detach between T=185 and 215, drifting down with slight spin. Foundry mark and edition number vanish under rust by T=192. |
| 170→232 | A branching hairline crack grows from the lower-left bolt, three forks, its final branch crossing the header baseline at T=230. |
| 118 / 4 s | A single gull silhouette crosses upper right to left, small and unhurried — the only wildlife. |
| 205 / 238 | Rust eats a hole clean through the "I" in `INNER`, then one through an "N". The notice reads `KEEP TO THE ___NER PATH`. |
| 232 | Gust: fog accelerates ×2 for five seconds, small 2 px camera shake, slack shadow rings appear around both top bolts. |
| 238 | Both bolt heads spin free and fall with one bounce. Plaque detaches and falls in 0.9 s; impact at ~T=239 shakes the viewport 3 px for 250 ms and throws a 700 ms dust puff. It lands tilted −14° across the lower band, two damped oscillations over 1.6 s, then sways ±0.3° forever. |
| 241–268 | A soft wipe mask descends top to bottom; the pale exposed granite and its inscription resolve into legibility in reading order — colour first, then edge contrast, never a simple opacity fade. Scratched line resolves at T≈265; tally cluster at T≈270. |
| 272 (4:32) | All growth stops permanently. Record line flips to `RECORD CLOSED`. Only ambience continues: fog drift, drip cycle, fallen-plaque sway, lichen static. Nothing new appears after this. |

Aging is strictly monotonic; nothing ever improves on its own.

---

## 6. Interactions

- **Wipe.** Over the plaque surface the cursor is replaced by a soft 36 px chamois disc (`cursor: none`). Dragging erases salt film, rust freckle and lichen along a feathered path, exposing brighter metal for about two seconds of satisfaction. Nine seconds after you release any wiped area, dirt regrows across it from the edges inward. The wipe never stops aging; it only delays it, locally, visibly.
- **Fallen plaque.** After 3:58 clicking or dragging on it adds a small impulse to its sway (±0.6°, damping over 2 s) and loosens two more rust flakes that fall off-frame.
- **Sound (default OFF).** `SOUND OFF` toggles WebAudio-synthesised wind, drip ticks and one low metallic ring at the shear — no files, nothing plays before a click.
- **`BEGIN AGAIN`** resets the master clock to T=0 with the same seed; the scene returns pristine.
- **Reduced motion:** replace the shake and falling arc with 300 ms cross-fades; all surface aging, colour drift and reveals remain.

---

## 7. Details that make it feel finished

Granite inside the fallen plaque's footprint is visibly paler and rain-washed against a darker weathered rind outside it, with four rust-ringed bolt holes and old drill marks. Lichen always follows the mortar courses first — it never appears in mid-stone. The hanging/fallen bronze casts a soft shadow that grows from 35% to 50% opacity as it separates. Two fog bands drift at different speeds across the lower third. A static 3% photographic grain and a `#0B0E11` vignette unify every layer. The tally cluster ends one row short. And the last thing you read is not an instruction but a keeper's boast, scratched below the official record by someone who clearly wanted it counted.
