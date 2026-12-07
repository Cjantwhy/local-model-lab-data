# GHOST SIGN SURVEY — *Wall 2 of 41*

## 1. Concept

A conservation archive page for one specific wall. Not an ad, not a portfolio: **a survey plate** — the north-facing brick side of a building on Railway Street, carrying two hand-painted advertisements from two generations of the same family. The visitor is reading the record; then the record stops being a record and starts being live weather.

Time runs forward at one year every 2.4 seconds. From **June 1954** (the wall's last recorded condition) the page ages **100 years in four minutes**, and the visitor literally watches their stay cost it a century. The surprise: as the crisp cream drive-in ad of 1954 flakes away, it stops being the subject at all — the older oxide-red garage sign painted *beneath* it (Roy Pike's father, c. 1929) takes over the page, and by the end only a handful of surviving letters remain readable: **NIGHT**. Even the recording apparatus ages — the paper index cards yellow, one tape corner lifts, moss climbs over Card A's lower-left corner.

Aging isn't a filter here; it is the content. The wall's whole job was to hold two voices, and time decides which one survives.

## 2. Mood, palette, typography

Sun-warm, dust-in-light, archival, quietly mournful. Dead-on elevation view (no perspective), 6:40 a.m. raking light from upper left, slowly swinging to low amber dusk.

| Role | Hex |
|---|---|
| Mortar clean / recessed | `#D3C6AE` / `#AFA18A` |
| Brick lit / mid / shaded | `#BE8460` / `#A96F4C` / `#8B5738` |
| 1957 patch bricks + mortar | `#CBA182` / `#DCCFB8` |
| Spalled void | `#6E4830` + inner shadow `rgba(38,24,18,.55)` |
| Top coat cream → chalked | `#F3E9D2` → `#E7DCC2` → `#CFC0A3` |
| Marigold / oxide red outline | `#DEA53E` / `#8E3C23` |
| Under-layer red / script brown-black | `#8B4630` / `#4A3527` |
| Rust (bloom → streak) | `#C4703A` / `rgba(122,69,38,.38)` |
| Salt efflorescence / damp stain | `#EFEADA` (screen) / `rgba(74,52,38,.28)` |
| Lichen pale / moss deep / moss bright / ivy | `#B4BE9B` / `#64743C` / `#8CA04F` / `#4E6234` |
| Spray tag (fading) | `#7FA7B8` → `#9AA6A4` |
| Card paper fresh → aged; ink; stamp | `#EDE6D6` → `#DFCDA6`; `#2E2823`; `#9C4B2E` |
| UI accent / tooltip chip | `#C1872F` / `rgba(28,20,16,.88)` |

Fonts (Google Fonts CDN): **Alfa Slab One** (1954 headline), **Rye** (1929 headline), **Caveat Brush** (hand-painted small text and the graffiti tag), **IBM Plex Mono** (all archive UI, typewriter voice — also supplies tabular numerals for the year counter), **Newsreader Italic** (final interpretive lines).

## 3. Composition (1440×900, no scroll)

Scaled uniformly if the viewport is smaller; centered.

**Wall field:** full-bleed running-bond brick, unit `88×26 px`, joint `7 px`, seeded-random per-brick tone jitter, static grain texture pre-rendered once (canvas or one filtered layer — never animated). Bottom 110 px stays relatively empty: it is the water/moss zone and hosts the UI strip.

**Painted elements** (each glyph an individual node so removal can be ordered):

| Element | Type / size | Box (x-start, baseline) |
|---|---|---|
| Iron downpipe + 2 brackets, nails | vector, `22 px` wide | x `214–236`, y `0 → 780` |
| Bricked-in window patch | rect of paler brick | `1180–1400`, y `70–320` |
| "PIKE & SON" (1929) | Rye, 168 px, red, gentle arc ±1.5° per letter | x `130 → ~1180`, baseline `660` |
| "AUTO REPAIRING · WHILE U WAIT" (1929) | Caveat Brush, 64 px, brown-black | x `170 → 1000`, baseline `726`, swash rule to y `742` |
| "ROY'S" (1954) | Alfa Slab One, 148 px cream + marigold-red offset copy 3 px down-right | x `620 → 1090`, baseline `250` |
| "DRIVE-IN" (1954) | Alfa Slab One, 92 px marigold + red shadow | x `640 → 1180`, baseline `375` |
| "SODA · SANDWICHES · CHILE" | Caveat Brush, 44 px cream | x `650 → 1160`, baseline `436` |
| Hand-drawn box + "OPEN ALL NIGHT" | wavy red rule stroke 6 px; Alfa Slab One 38 px cream | box `648–1176`, y `462–528`, text baseline `508` |
| Graffiti tag "KRUE '85" | Caveat Brush, 78 px, pale blue, blurred 0.8 px | x `980 → 1260`, baseline `748` |

The ad's box overlaps the tops of "& SON" — cleavage there exposes older red paint through the new one.

**Card A (top-left):** paper `300×232` at `(56, 56)`, rotated `-0.7°`, two tape strips top corners, soft shadow. Typewriter mono:
```
GHOST SIGN SURVEY
PLATE 0142 · WALL 2 OF 41
RAILWAY ST., EAST ELEVATION
─────────────────────────
LAST RECORDED   JUNE 1954
YEAR            1954
ELAPSED         +0 YR 0 MO
CONDITION       GOOD — 78%   [bar 216×6]
NEXT SURVEY     UNSCHEDULED
```
Footer, two text buttons: `HOLD` and `FROM THE TOP`.

**Bottom band (y 792–872), labels taped to the wall:** left — final interpretive lines (hidden until 4:03); right (`x 720–1384`) — decay-agent strip, header `DECAY AGENTS · ONSET YEAR`, then five rows that light from `#6B6154` to ochre as each begins, its year typing in character by character:
```
SUN — chalking, fade            1961
GRAVITY — cleavage, flake fall  1965
WATER — damp line, salts        1973
LICHEN & MOSS — colonization    1994
FROST — spalling, joint loss    2008
```

## 4. Timeline (t = seconds after a 1.2 s exposure fade from white; 1 yr = 2.4 s)

| t | Year | What happens |
|---|---|---|
| 0–16 | 1954–61 | Cool dawn light, dust motes drifting through the light band. A wet-paint specular sweep crosses "ROY'S" every ~9 s — the paint is still fresh. From t=16 gloss dies; cream chalks `#F3E9D2`→`#CFC0A3`; letter edges blur 0 → 0.8 px over 40 s. SUN lights (1961). |
| 7 | 1957 | Window patch fades in over 2 s; mortar smear below it. |
| 26 / 63 | 1965 / 1980 | Rust streaks grow from the pipe bracket (`rgba(122,69,38,.38)` gradient, height → 150 px by t=80) and from a nail; orange bloom halos on brackets; a full-height drip channel develops beneath the pipe by t=150. Pipe itself corrodes `#4A4038`→`#C4703A`. |
| 34 (GRAVITY, 1965) | | First flakes let go at letter terminals — the apostrophe of ROY'S, the elbow of DRIVE-IN's D. Each detachment: a chip shape lifts with `translate(2px)` + `rotate(3°)` and 2 px shadow, then falls off-screen over 2.4 s. Flake borders remain as raised "picture-frame" ridges that later read as paint ghosts. |
| 53 (WATER, 1973) | | Damp patch under the parapet top-right grows downward over 40 s; tide-line stain rises to y≈700 then settles; salt blooms (`#EFEADA`, blurred 8–22 px circles, screen blend) appear across the lower third. |
| 74 | 1985 | Tag "KRUE '85" appears in 0.3 s with a slight scale overshoot and spray-haze blur. It fades to a blue-grey shadow by t=196 — even graffiti decays inside this record's lifetime. |
| 86 | 1990 | Major cleavage: three large irregular patches open at once, one across the box exposing red stroke-tops of "SON"; four chips fall with rotation. Coverage steps to ~70%. |
| 96 (LICHEN, 1994) | | Lichen rosettes seed along horizontal joints; moss speckles take the bottom-left corner. Two ivy stems enter at x≈380 and climb to y≈420 over t=96→228, ~50 leaves (26–46 px) appearing sequentially, each swaying ±1.5° on 4–7 s phase-offset cycles; they cast soft shadows onto the red letters. |
| 130 (FROST, 2008) | | Mortar recesses along two courses (joint color → `#AFA18A`, inner shadow); four brick faces spall to `#6E4830` voids; a diagonal crack draws from the top edge at x≈520 downward via dash-offset over 22 s; three adjacent bricks settle 1–2°. |
| 170 | 2025 | **The archive admits it is guessing.** A stamp `PROJECTED` fades in diagonally (`-14°`, ink texture) over Card A in 1.4 s; the CONDITION label becomes `(PROJECTED)`. Light begins its 60 s cross-fade from cool `#BFD3E0 @10%` to amber `#E9A24F @22%`; vignette deepens 8%. |
| 196–228 | 2036–49 | Ad coverage falls to ~25%, then to ghost outlines only; marigold/red shadow copies survive longest as thin silhouettes. Card A's paper fully yellows and its lower-left corner is colonized; one tape strip lifts (a small triangular shadow) at t≈150. Moss peaks, ivy reaches full spread. |
| 234–240 | 2054 | Final beat: the last four glyphs of "OPEN ALL NIGHT" — **NIGHT** — settle to a soft cream ghost at ~45% opacity; everything else in the ad is brick and shadow-outlines. The 1929 sign sits at ~42% red, weathered but legible. |
| 243–248 | | Two italic lines fade in over 5 s at bottom-left (x `56 → 700`, y `800`), with a subtle dark halo for legibility over moss: **"In 1954 Roy Pike painted his drive-in advertisement across the front of his father's garage sign."** / **"The weather has now taken both. It is still painting."** Card A footer gains `END OF PLATE`; "NEXT SURVEY" becomes `———`. Tab title changes to `WALL 2 OF 41 — NOT FOUND`. |

Nothing new unfolds after t=248; only leaves sway, motes drift, and light shimmers on a 20 s cycle. Time suspends when the tab is hidden so "staying" means actually staying.

## 5. Interactions

- **Raking torch.** Pointer over the wall drives a 600 px warm radial highlight (`#FFE3B8 @9%`, soft-light blend) that reveals relief — peeled edges and paint ridges read only where you look. The top coat's offset shadow copy shifts ±1.5 px horizontally with pointer x, so lettering has believable thickness.
- **Hover any painted element** → survey note in a dark chip (`rgba(28,20,16,.88)`, mono 12 px cream) offset from the cursor, with a 1 px leader line to it. Text: `ROY'S` — "Top coat — oil enamel over casein wash. Letter height 560 mm." / `DRIVE-IN` — "Marigold with brick-red shadow stroked freehand. Typical of the period." / small script — "Smaller lettering, different brush pressure — a second hand was used here." / box — "Hand-drawn rule. The corners do not meet; the string line ran out." / `PIKE & SON` — "Earlier sign, oxide red on brick, c. 1929. Present beneath — deliberately not restored." / patch — "Opening bricked in 1957. The mortar has never matched and will not." / pipe — "Cast iron downspout. Its drip line has washed this wall for a century." / tag — "Spray paint, later than this record's scope. Kept as observed, not catalogued." Sign notes append a live line `REMAINING nn%` computed from that element's current opacity state.
- **Click an agent row** in the bottom strip: its onset year retypes and the dominant wall region for that agent pulses once with a soft ochre outline over 1.2 s (e.g. WATER pulses the lower third, FROST the upper-left courses).
- **`HOLD` / `FROM THE TOP`**: pause/resume; restart wipes to white in 900 ms and replays from 1954. Keyboard: Space = hold, R = replay.

## 6. Finishing details

Year numeral ticks with a 120 ms projector-flicker on each new year; `ELAPSED` counts months in mono tabular figures so the numbers feel measured. Every random element (flake polygons, lichen placement, brick jitter) comes from one seeded PRNG so the decay is identical for every visitor — this is *the* wall, not a random ruin. Total node budget ~600: static texture baked once, only shapes and masks animate.
