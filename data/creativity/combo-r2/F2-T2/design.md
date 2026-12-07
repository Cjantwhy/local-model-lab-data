# 24 Hours in a City — Design Spec

## 1. Concept

A newspaper data feature about a day in **Lanmere**, a fictional city of 1.4 million people. The device is one *playhead* that the reader drags through time: as you scroll, a chart scrubbing itself across midnight → noon → rush hour → late night, with prose short enough to read on a phone's worth of attention but composed like print.

The editorial argument has three beats, and it lands on something the reader did not expect:

1. Lanmere's busiest street hour is **lunch (12:00, 402,000 movements/hour)**, not rush hour — the commute is a shoulder, not a peak.
2. Electricity **decouples from people** after 18:00: the city loses nearly a third of its street movement between 18:00 and 20:00 while grid demand hits its daily maximum.
3. **The surprise:** at 03:00, when only **2.2%** of midday footfall is on the streets, **47% of all power going into Lanmere's districts is flowing into Harbour Quarter** — data centres and refrigerated warehouses that run flat out all night. Harbour Quarter alone draws more power at 04:00 (422 MW) than at its own quietest afternoon hour (360 MW at 15:00). Noise reinforces it: the city's second-loudest hour is **22:00**, one decibel below rush hour, with half as many pedestrians out. The night in Lanmere isn't quiet — it's switched on.

Restraint throughout: no drop shadows, no gradients except the night band and the dark section, no emoji, no confetti counters. Hairlines, tabular figures, generous whitespace.

## 2. Mood, palette, type

Restrained broadsheet: warm paper, dense hairline rules, one accent used sparingly for emphasis (the finding), three data hues that stay muted even at full stroke weight. Grain is a static CSS noise overlay on `body::after` at 3% opacity — never animated.

| Role | Hex |
|---|---|
| Paper | `#FBFAF7` |
| Ink | `#14161A` |
| Muted ink / captions | `#6E6C66` |
| Hairline rule | `#DFDBD2` |
| Foot traffic (slate blue) | `#2B4C6F` |
| Electricity (amber) | `#C0871F` |
| Noise / accent brick | `#A63D40` |
| Night band (over paper, 7% alpha) | `#141B2B` |
| Dark section ground | `#101419` |
| Text on dark | `#EDEAE3`, hairlines `rgba(237,234,227,.14)` |

Fonts (Google Fonts CDN): **Newsreader** 300/400/600/800 + italic for all editorial text; **IBM Plex Mono** 400/500 for kickers, labels, axis ticks, numerals in tables. Numerals in data readouts always tabular (`font-variant-numeric: tabular-nums`).

Scale: hero headline 96px/0.95 Newsreader 800, letter-spacing −0.02em; section headlines 46px/1.08 Newsreader 600; deck 23px/1.5 Newsreader 300 italic; body 19px/1.62 Newsreader 400, max-width 640px; kickers and labels 11px mono uppercase, letter-spacing .14em; axis ticks 10px mono.

## 3. Data (define exactly this in code)

All series are arrays of 24 values, index = hour `0…23`, drawn as piecewise-linear curves through those points (no smoothing spline beyond a light 3-point average). Optional deterministic jitter: add `((Math.sin(h*12.9898)*43758.5453) % 1 - 0.5) * amp` with amp = 0 for these anchor arrays (keep the helper, keep values exact so copy matches).

**Foot traffic — movements per hour, thousands:**
`48,26,15,9,12,31,78,165,292,246,228,265,402,371,252,239,268,331,356,302,244,189,142,91`

**Electricity — megawatts drawn from the Lanmere grid:**
`980,940,905,890,900,960,1180,1460,1620,1690,1730,1760,1810,1835,1820,1795,1740,1780,1905,2035,2120,2010,1620,1240`

**Noise — citywide LAeq, dB(A):**
`58,52,47,44,46,51,58,65,70,67,65,66,69,68,65,64,65,68,71,70,69,69,64`
(peak 71 at h18; night plateau 69 at h21–22)

**Harbour Quarter electricity — MW:**
`395,402,410,418,422,415,392,370,352,344,348,356,364,371,368,360,354,358,372,398,412,405,398,396`

**District noise fingerprints — [hour, dB] control points, linearly interpolated across 24h:**
- Vael Street (nightlife): `(0,68)(1,63)(2,57)(3,52)(5,58)(8,55)(12,59)(17,61)(20,70)(22,76)(23,74)`
- Harbour Quarter (freight/waterfront): `(0,44)(3,42)(5,52)(7,66)(9,68)(16,69)(19,63)(21,55)(23,48)`
- Northgate (residential): `(0,46)(3,38)(6,50)(8,62)(9,57)(15,54)(17,60)(19,64)(21,58)(23,50)`

**Harbour Quarter share of district power load at 03:00 (%)** — used by the map: Harbour Quarter 47, Fenmoor 21, Old Mill 9, Central Interchange 8, Vael Street 6, Northgate 5, Rest of city 4.

Derived numbers quoted in copy (compute them; do not hard-code): 402/9 = **45×**; 890/2120 = **42%**; 9/402 = **2.2%**; 356→244 = −31% while 1905→2120 = +11%; 422 vs 360 = **+17%**; 48,000 movements at 00:00.

## 4. Composition

**Global:** 2px full-width scroll-progress rule pinned to the very top, ink fill on paper. All sections sit on a 12-column grid inside a 1240px container (x = 100 → 1340 at 1440 wide), except where noted "full-bleed".

### Hero — one viewport, `min-height:900px`, paper
Masthead bar at y=56: hairline top and bottom rules full-bleed; left "LANTERN & LEDGER · THE DATA DESK", right "SPECIAL REPORT No. 14" (mono 11). Headline block left edge x=200, top y=190: kicker `THE DATA DESK — SIMULATED DATA` in brick red mono; headline **"24 Hours in a City"** on one line; standfirst at y≈345, width 620px, Newsreader 300 italic 23px:
> "For one ordinary Tuesday we watched Lanmere move: 1.4 million people, 402,000 pairs of feet an hour — and a power grid that never quite switched off."

Right column x=980 width 260: two stacked stats separated by hairlines, numerals Newsreader 800 at 52px with mono labels beneath — **"45×"** / "between the busiest and emptiest hour of the day"; **"42%"** / "of peak power still drawn at three in the morning".

Bottom full-bleed band y=680 → 900: hero graphic, foot traffic area across all 1440px with electricity hairline overlaid on a secondary scale; hour ticks labelled `00` `03` `06` … `21`; hours 0–5 and 22–24 filled with the night band. Scroll cue bottom-left above it, mono: "SCROLL TO BEGIN AT MIDNIGHT" with a 14px hairline arrow.

### Section I — "The shape of a day" (the scrollytelling engine)
Sticky two-column: text column x=100 width 400; chart panel sticky at top:180, x=560 width 760 height 520. Six steps, each `min-height:88vh`, so the section runs ≈ 5.3 viewports of scroll (the whole feature resolves in well under a minute of continuous scrolling).

Chart panel = one `<canvas>` 760×460 plot inside HTML chrome: title line top-left ("FOOT TRAFFIC — MOVEMENTS PER HOUR"), unit note top-right, and a pinned readout at top-right of the text column showing hour `03:00` in mono 44px with a metric name beneath and a hairline day-progress bar (fills as the playhead advances).

Only **one** series is focused per step: focused line 3px full colour over a 10% area fill; the other two collapse to 1.5px `#DFDBD2` hairlines. The y-axis domain animates between metrics, and its tick labels cross-fade — never share an axis across three units. A vertical playhead hairline with a filled hour chip sits on the x-axis. Night band (0–5, 21–24) always visible at 7%.

Steps (kicker / headline / body):
- `00:42` — **"The city doesn't empty at midnight"** — "Lanmere still carries 48,000 movements an hour after midnight: bars closing on Vael Street, night buses filling at Central Interchange. The day only stops four hours later."
- `03:00` — **"Nine thousand people, a grid that isn't asleep"** — "Foot traffic bottoms out at 9,000 an hour, a forty-fifth of midday. Yet the city is still drawing 890 megawatts — 42 per cent of everything Lanmere ever needs."
- `08:16` — **"Five cities' worth of people by eight"** — "Between 05:00 and 08:00 foot traffic multiplies ninefold. Noise climbs with it, from 51 to 70 dB(A), the loudest reading of the morning."
- `12:00` — **"The busiest hour is lunch, not the commute"** — "402,000 movements an hour at midday, 13 per cent above dusk and 38 per cent above the afternoon trough. Lanmere's peak is a sandwich."
- `20:00` — **"The hour the grid cannot match"** — "From 18:00 to 20:00 the streets lose 31 per cent of their movement while demand gains 11 per cent, peaking at 2,120 megawatts. People leave; appliances, lifts and lights arrive."
- `22:00` — **"The second-loudest hour is not rush hour"** — "At 22:00 the city averages 69 dB(A) on barely half the midday crowd. Noise in Lanmere measures what runs, not who is out — which is where this story really starts."

### Section II — three small multiples + scrubber (light)
Full-width panel x=100 → 1340, height 560. Three stacked 120px sparkline rows sharing one time axis: foot traffic, electricity, noise; each normalised to its own maximum with a note stating so. Kicker `II — ONE CLOCK, THREE SIGNALS`; headline **"Drag the day"**; deck "Each line is scaled to its own maximum, so what you are comparing is shape, not size." Drag anywhere in the panel (or focus + arrow keys) to move a shared hairline scrubber across all three rows; a right-hand readout stack shows `MOVEMENTS PER HOUR 268`, `MEGAWATTS 1,740`, `dB(A) 65` and updates live. Instruction line in mono: "DRAG · OR USE ← → KEYS".

### Section III — the finding (dark section, full-bleed `#101419`)
Height ≈ 2 viewports. Kicker `III — THE FINDING` in brick red on dark; headline 56px **"The busiest district in Lanmere is empty at four in the morning."**; deck "Follow the electricity and you leave the people behind."

Three stat blocks in a row, numerals Newsreader 800 at 84px counting up on entry: **47%** / "of all power entering Lanmere's districts at 03:00 goes to Harbour Quarter"; **2.2%** / "the share of midday footfall still on the streets at that hour"; **+17%** / "Harbour Quarter demand at 04:00 versus its quietest afternoon hour".

Below, side by side: (a) a line chart of Harbour Quarter MW with the night band deepened and an annotation dot at h4 reading `04:00 — 422 MW`; (b) a schematic district map built from SVG rectangles/paths — six labelled blocks (HARBOUR QUARTER, VAEL STREET, OLD MILL, NORTHGATE, CENTRAL INTERCHANGE, FENMOOR) plus "Rest of city" as background; each block's fill opacity encodes its 03:00 load share on a single amber→brick ramp, Harbour Quarter outlined in brick. Hover/focus swaps the label under the map to `HARBOUR QUARTER — 47% OF NIGHT LOAD`.

Unattributed pull quote, Newsreader 300 italic 34px, centred, width 760: **"The night in Lanmere is not quiet. It is switched on."** Supporting line beneath: "Freight corridors and cooling plant run through the small hours while Vael Street winds down — which is why the empty district can be the busy one."

### Section IV — who is loud, when
Light again. Kicker `IV — WHO IS LOUD, AND WHEN`; headline **"Three districts, twenty-four hours"**. Three toggle buttons (mono chips): `VAEL STREET` `HARBOUR QUARTER` `NORTHGATE`. One 760×380 chart, y-axis fixed at 35–75 dB(A) so shapes compare directly. All three fingerprints drawn; the selected one goes to 3px full colour and its peak hour gets a labelled chip (`VAEL STREET — 22:00 · 76 dB`), others fade to 18% opacity. Caption beneath: "Selected district in bold. Decibel scales are logarithmic: 69 dB carries roughly the acoustic energy of two rooms at 63."

### Section V — close and method
Headline **"What a day adds up to"**, one paragraph (width 640): "Three lines, one city. Lanmere's people peak at lunch, its grid peaks after dark, and its loudest hour belongs to neither. The gap between those three curves is where the money, the noise complaints and the sleep end up."

Then two expandable controls in mono, both `<details>`-style with a +/− hairline marker:
- `SHOW THE FULL 24-HOUR TABLE` → striped table, IBM Plex Mono 13px, columns HOUR / FOOT TRAFFIC (000S) / ELECTRICITY (MW) / NOISE dB(A) / HARBOUR QUARTER (MW), all 24 rows from the arrays above.
- `HOW THIS WAS MADE` → "Every figure on this page is synthetic. Lanmere does not exist; no sensor data was used, collected or inferred. Curves are anchor values for each hour joined by straight lines, with flat overnight load in Harbour Quarter and logarithmic decibel averaging citywide. Read it as a design for how such a story would be told."

Footer full-bleed, hairline above: left "THE LANTERN & LEDGER · DATA DESK", centre "SIMULATED DATA — FICTIONAL CITY", right "SET IN NEWSREADER AND IBM PLEX MONO".

## 5. Interaction and timing summary

- **Load:** top rule fills 0→100% in 600ms; kicker fades at 200ms; headline reveals upward per line, 900ms `cubic-bezier(.2,.8,.2,1)`, 90ms stagger; standfirst and stats fade/translate 700ms from 700ms; hero band wipes left→right 1600ms from 500ms with hour labels staggering in at 40ms intervals; hero numerals count up over 1.2s from 900ms. All motion settles by ~2.8s and nothing loops.
- **Scroll → chapter:** IntersectionObserver, threshold at the viewport's horizontal centre line. On step change: playhead time tweens to the target hour — 350ms for hops under four hours, 900ms `cubic-bezier(.25,1,.35,1)` for larger jumps so the curve visibly draws itself; y-domain rescales in the same 700ms; series cross-fade 350ms; hour readout ticks digit by digit with the tween.
- **Autoplay:** button in the sticky chart footer, `PLAY THE NIGHT` / `PAUSE` / `REPLAY`. Sweeps the playhead at 0.6 hour per second (24 hours ≈ 40s), then stops; honours reduced motion by disabling and revealing a note "MOTION REDUCED — USE THE CHAPTER LINKS".
- **Scrubber section:** pointer drag maps x → hour 0–23 with no snapping; keyboard ←/→ ±1h, Shift for ±3h. Readouts tween between values over 200ms.
- **Stat counters** in Section III start at 60% visibility, run 900ms ease-out, once each.
- **District chips:** click or Enter/Space; selected curve emphasises, others to 18%, transition 400ms. Focus rings are 2px brick red offset 3px — visible on both paper and dark grounds.
- **Map blocks:** hover/focus fills ramp shifts in 200ms; caption swaps instantly.
- **Tables/details:** open over 350ms with rows fading in at 18ms stagger (24 rows ≈ 430ms).
- **Reduced motion (`prefers-reduced-motion: reduce`):** all transitions ≤1ms, no autoplay sweep, hero draws complete on paint, counters jump to final values. Scroll-linked state changes remain instant rather than absent.

## 6. Finishing details that sell it

Tabular figures everywhere so nothing jitters; hour labels always two-digit with a leading zero; thousands separators in readouts but none on axes; the brick-red accent used exactly four times in the whole page (kicker, pull quote rule, selected chip outline, focus ring); chart annotations set as mono caps on hairline leaders rather than boxes; a subtle paper grain that never animates; the night band visible in every time-based graphic so "3 a.m." reads instantly; and one honest disclaimer line above the footer — "This feature uses simulated data for a fictional city" — because restraint includes not overreaching.
