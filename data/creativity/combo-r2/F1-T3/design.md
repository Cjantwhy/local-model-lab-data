# UNDERSTORY BOOKROOM
### Homepage design spec — "Open When It Rains"

---

## 1. Concept

A bookshop forty-seven metres below the street, open only while it rains. The homepage is not *about* that shop — it **is** the shop's front door, rendered as a vertical cross-section of ground. The visitor scrolls downward through asphalt, sewer line, clay strata and tree roots until they reach the vaulted room where the books live.

Three ideas carry it:

- **Depth is navigation.** A brass depth gauge is pinned to the right edge for the whole page (0 m → −47 m). As you scroll it descends with you. It's the only breadcrumb, and it makes the scroll feel like a physical journey rather than a list of sections.
- **Colour tells you where you are.** Above ground everything is cold slate and pale rain-cyan. Below about −20 m the palette warms into brick, brass lamp-amber and moss green. The shop is the only warm thing on the page — warmth reads as *open*.
- **The state is the content.** A toggle in the hero, a brass valve handle labelled `RAIN, PLEASE`, switches the shop between OPEN (drizzling, doors ajar, light spilling onto wet pavement) and SHUT (shutter down, "CLOSED — WAIT FOR WEATHER"). Because nobody visits in April during a drought, default state is **OPEN**, and the valve lets you shut it any time to see the closed face. The toggle runs a 60-second shower with an on-screen countdown: *"The shower will last 00:58."*

What should stay with you: the painted lettering on the tiled wall — not a headline, just four words in enamel: **OPEN WHEN IT RAINS** — and the final flooded floor at the bottom of the page, which mirrors an inverted copy of the wordmark.

---

## 2. Mood, palette, typography

Damp, patient, hand-lettered; a municipal noticeboard that happens to keep rare books. Wet concrete, brass lamps, oxidised copper, mildew on brick. Quiet rather than gothic. No neon, no cyberpunk rain.

**Cold / above-ground**
- `#10161A` deepest slate (page background)
- `#1B2429` asphalt
- `#2C383D` wet concrete panel
- `#5E7379` mid-grey weathered tile
- `#8FA3A8` fog text-secondary
- `#CFE7EC` rain highlight / glass pale cyan

**Warm / below-ground (the shop)**
- `#F2B45A` lamp brass glow (primary accent)
- `#C67B2C` deeper amber, for hairlines and rules
- `#6E3B2E` damp brick
- `#2F5D58` verdigris copper green
- `#4E7A63` moss
- `#EDE6D6` aged paper cream (book pages, ledger card)
- `#1C3A6E` wet ink blue (ledger data only)

**Type**
- Display / wordmark / signage: **Fraunces** (Google Fonts), weights 400 & 700, `WONK 1`, negative letter-spacing −0.02em on large sizes. Set in small caps for signage.
- UI, labels, ledger, numbers: **IBM Plex Mono** 400 / 500. Uppercase with +0.16em tracking for labels.
- Body copy: Fraunces 400 at 17px/1.65 — no third family.

---

## 3. Composition, section by section

Content column runs x = 120 → 1264 (max-width 1144). The depth gauge occupies a fixed 88px rail at the right edge (x = 1352 → 1440), full height, background `#1B2429` with a 1px left hairline in `#C67B2C` at 30% opacity.

### A — Street level, hero: 100vh (900px)
Full-bleed cross-section of a pavement edge at night. Bottom third is wet asphalt with a specular band; upper two-thirds are the tiled wall of a service entrance set into the flank of an underpass.

- **Top bar** (height 56, y=0): left — wordmark `UNDERSTORY` in Fraunces small caps 22px `#EDE6D6`, with mono subline beneath: `BOOKROOM · UNDER THE NORTHGATE CAR PARK`. Right of centre — the status chip: a 9px dot (amber when open, grey when shut) plus mono text `GAUGE 3.4 mm/h — OPEN NOW`. Far right — the brass valve toggle: a 44×28 rounded plate in `#C67B2C` with a horizontal handle and engraved label `RAIN, PLEASE`.
- **Wall lettering** (the hero's real headline): centred at x=692, y=300. Enamel-painted words stacked on two lines, Fraunces 700, 108px / 96px line-height, colour `#EDE6D6` with a 2px offset shadow in `#6E3B2E`. Line one: `OPEN WHEN`. Line two: `IT RAINS`. The letters have a slight irregular baseline (each letter given its own ±1.5px vertical transform) so they read as hand-painted, not typeset.
- **The door**, x=612 → 782, y=430 → 790: a steel fire-door painted `#2F5D58`, set in a concrete frame. When OPEN it is ajar by 18px at the leading edge (CSS 3D rotateY −14°, transform-origin left) with a warm light wedge — a clip-path trapezoid widening from 170px to 520px across 190px of vertical drop, filled `#F2B45A` at 26% and blurred 30px. Nine dust/rain motes drift upward inside it on 12s loops.
- **Puddle ripples** along the hero's bottom edge: SVG circles spawning every 420ms at random x, radius 0 → 46px over 900ms, stroke `#CFE7EC` fading 0.5 → 0.
- Below the door line, mono caption 13px `#8FA3A8`: `We do not open on dry days. There is no phone number. Please do not knock.`

### B — Threshold: 760px
The three rules of the shop, set as a painted wall notice in a cream-bordered card (`#EDE6D6` rule, background `rgba(43,56,61,.6)`), x=120, width 560. Heading mono uppercase: `HOUSE RULES`. Body Fraunces 17px:

> **One.** Leave your umbrella at the second step. We keep them there; they can drip so you don't have to.
> **Two.** Nothing in this room dries out. Not the tables, not the paperbacks, not the argument you are having.
> **Three.** If it stops while you are reading, stay until it starts again. That is what the chairs are for.

Right column (x=760 → 1264): four stat blocks in mono, 48px numerals `#F2B45A`, 12px uppercase labels:
`1,412 / TITLES NEVER FULLY DRY` · `47 / STEPS DOWN` · `1 / DOOR` · `9 yrs / SINCE THE LEAK BECAME A FEATURE`.

### C — The Descent: 1,200px (scroll story)
A tall section, mostly parallax. Background layers move at different rates as the viewport passes: root system SVG (`#6E3B2E`), clay strata bands (`#2C383D`, `#253034`, `#1F292D`) at 0.15 / 0.30 / 0.45 scroll speed, then a sewer pipe crossing horizontally with condensation drips.

An SVG stairwell runs down the left third: 47 treads in two flights, tiled wall behind. Every seventh step carries a small brass plate — mono 10px: `−7 m · DRAINAGE`, `−14 m · CLAY`, `−28 m · COLD`, `−47 m · US`.

Centre column copy, revealed line by line (each rising 24px, 60ms stagger):

> The car park has a door marked PLANT ROOM. It is not the plant room.
> Behind it: forty-seven steps, no lift by choice, and a smell that visitors describe as *old rain*.
> We move stock down at night with a hand truck and a torch. Nothing here has been in sunlight since 2016.

### D — The Reading Room: 900px (sticky)
The vaulted brick ceiling springs into view first (`#6E3B2E` arch drawn in SVG, ribs every 84px). Below it a shelf wall: 7 bays × 4 rows of book spines generated in code — deterministic random widths 18–40px, heights 150–190px, colours sampled from the warm palette plus muted `#3E4A4F` for "not on display".

Six **featured** spines are interactive. On hover or keyboard focus (320ms, `cubic-bezier(.2,.8,.2,1)`) the spine translates 26px toward the viewer and rotates 6° so its cover faces out; a paper-cream card slides from behind it revealing title, author and first line:

1. **The Weather Bureau at the End of the Line** — M. Okonjo-Fields · *"Every town keeps one street that floods. Ours kept three."*
2. **Forty Seven Metres of Clay** — Ines Halvard · *"My grandmother measured her house in rain, and found it wanting."*
3. **A Field Guide to Damp Ceilings** — T. Brandt-Lowe · *"Look up. The stain is the story; the paint is only the caption."*
4. **The Umbrella Repairman** — Yuki Sorrel · *"He could tell a Tuesday from the sound of a closed shop."*
5. **Low Cloud, Long Winter** — A. Deem · *"Nine months of grey and one afternoon that I still think about."*
6. **Salt, Mildew, Vellum** — ed. by the staff of Understory · *"A conservation manual for people whose ceiling has opinions."*

Clicking a featured book opens an overlaid "first page": cream card 520×340 with deckled top edge, drop cap in Fraunces 700 at 62px `#1C3A6E`, and a rubber-stamp footer rotated −4°: `DUE BACK WHEN IT STOPS RAINING`.

### E — The Rain Ledger: 820px
Left: a canvas bar chart of the last 30 days' precipitation, 560×240. Bars wet-ink blue; bars over 2mm glow amber and get a small `✓` above them (those were opening days). On first view bars grow from baseline over 900ms, staggered 18ms. Axis labels mono 11px: `MM/H`, dates `MAR 03 … APR 01`.

Right: the ledger table itself — six rows, mono 14px, hairline rules in `#C67B2C` at 20%:
`14 MAR · 6.4 mm/h · opened 09:12 · 61 readers` · `02 APR · 3.1 mm/h · opened 16:40 · 28 readers` · `09 APR · 11.8 mm/h · opened 07:55 · 104 readers — standing room only` · and so on, plus a row in italics: *Dry spell since 21 April. The kettle is still on.*

Beneath it, the forecast strip: five day tiles (Mon–Fri), each with name, a vertical fill bar showing probability (`20% / 65% / 85% / 40% / 15%`) and one word: `dry`, `drizzle`, `proper rain`. Tiles at 85% pulse their amber border twice over 2.4s, once only.

### F — The Drip Line: 620px
Signup, styled as a subscription slip pinned to brick. Heading Fraunces 700 36px: `We post when we open.` Sub: `One message per wet day. Date, hours, what came up from the vault. No newsletter voice.` Input (`#1B2429` field, cream caret) + button labelled `ADD ME TO THE DRIP LINE`. On submit, the button slides down 8px into a slot and stamps: `ON THE DRIP LINE — WET WEATHER AHEAD`.

### G — Footer: 300px
Three columns of mono 12px `#8FA3A8`: address block (`9c Marchmont Stairs, beneath the Northgate Car Park / look for the green door / no phone, no sign above ground`), hours (a table of conditions rather than times — `drizzle → open`, `steady rain → open all day`, `downpour → open, bring a coat`, `anything dry → closed`), and colophon (`Set in Fraunces & IBM Plex Mono. Rain drawn in code.`).

Below everything, the **flooded floor**: a 120px band of `#10161A` with an inverted, blurred (4px) copy of the wordmark reflected at 18% opacity, rippling via a slow horizontal skew keyframe on an 11s loop. A pipe crosses the top-left corner; one drop falls every 4s into a bucket with a two-frame splash.

---

## 4. Global motion & atmosphere

- **Rain overlay:** fixed full-page canvas at z-index above content, pointer-events none. Three depth layers — far (opacity .18, speed 320px/s, drops 0.6–1px), mid (.34, 520px/s), near (.7, 900px/s, with a 2px motion-stretched streak). ~900 drops total. Wind eases between −3° and +4° over 20s cycles; every 18–30s (randomised) a gust doubles the drop count for 2.5s while easing opacity down to .8 — the sense of a sheet passing.
- In SHUT state the overlay drops to a thin drizzle at 40% density and the whole page desaturates slightly, so toggling is dramatic in both directions.
- **Depth gauge:** ticks every 1m across 47 steps; labels every 5m; the current metre highlighted amber with its value in mono (`−23 m`) and a short caption that changes per zone (`CLAY`, `DRAINAGE`, `THE VAULT`). Clicking any tick smooth-scrolls to that section over 700ms.
- **Any click** anywhere on the page spawns a ripple ring (40px → 160px, 700ms, `#CFE7EC` fading) at the cursor, so even reading feels wet.
- **Scroll reveals:** all section headings and body blocks rise 24px with 60ms stagger, triggered once at 15% visibility. Nothing auto-advances; after the initial load there are no timed sequences longer than the 60s shower or ambient loops.
- `prefers-reduced-motion`: rain becomes a static SVG streak texture at 22% opacity, parallax and ripples disabled, book interactions become instant swaps.
- Tab-hidden pauses all canvas work; restart cleanly on return with no accumulated delta jump.

## 5. Finishing details worth building

The enamel letters' uneven baseline. The warm light wedge that visibly washes down the pavement onto the reader's screen — it should be the brightest amber thing on the page and it should flicker 1% every few seconds like a failing bulb. Umbrellas hanging in a row at the top of the stairwell, each with its own drip timing offset. A hand-lettered sign taped to the ledger table: `THE KETTLE IS ON US. THE MIND WILL KEEP.` And the status chip's dot pulsing once per 2s — the only thing on the page breathing on its own when you stop moving.
