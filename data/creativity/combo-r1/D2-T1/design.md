# Miniature Studio on a Desk — Design Spec
**Working title: "The Attic Studio, Cutaway No. 07"**

---

## 1. Concept

A scale model of an illustrator's attic room, presented the way a studio presents maquettes: on a thick wooden plinth, lit by one honest sunbeam and one small warm lamp, floating in a flat paper-coloured void. Nothing is loaded from outside — every board, book, mug and cat is generated from primitives at page load, which we celebrate quietly with a one-line credit rather than shouting about it.

The cut-away is treated as *intentional*: the roof has been sliced away cleanly, so you see beam ends sitting on top of the remaining walls, and the back wall keeps its gable silhouette — that pentagon shape is what makes "attic" instantly legible without a ceiling.

What should stay with visitors:
- **The mullioned window casts a cross-shaped sun patch** on the floorboards, and the cat sleeps in it. Zoom in and the pencil sketch taped to the drafting board turns out to be — an unfinished drawing of that same sleeping cat.
- **Clicking the lamp changes the hour.** The beam dies, the sky goes navy with stars and lit rooftop windows, a strand of fairy lights warms up along the gable, and the room becomes one small amber pool. Everything cross-fades in 1.4 s; nothing snaps.
- **The cat is alive**: it breathes, its ear twitches every so often, its tail flicks once in a while — day and night alike.

---

## 2. Mood, palette, typography

Mood: quiet afternoon craft-table. Warm birch, chalky plaster, blackened steel, one signal-red lamp as the accent that tells you where to click.

| Role | Hex |
|---|---|
| Plinth sides / top | `#513427` / `#6B4A2F` |
| Floorboards (base + seams) | `#C9A06B` / `#AE8451` |
| Wall plaster | `#EADCC6` |
| Knee-wall wainscot band | `#7E9A94` |
| Birch ply (desk, shelf) | `#D9B382` |
| Blackened steel (legs, frames) | `#33373D` |
| Lamp enamel (accent) | `#D9502F` |
| Lamp glow / warm light | `#FFB454` |
| Sunlight colour | `#FFE6A8` |
| Rug terracotta / cream / indigo rings | `#B4534A` / `#EAE0CB` / `#2F4858` |
| Cat coat / stripes / chest | `#7E8791` / `#5D666F` / `#DCD6C8` |
| Cushion fabric | `#A85A3E` |
| Book spine palette (cycle through these 12) | `#C24B3A` `#E0A458` `#6A8E7F` `#3D5A6C` `#7A4E3A` `#D8C48A` `#9BB1A8` `#2F4858` `#B4534A` `#EAE0CB` `#4E6E5D` `#A33B3B` |
| Day sky (top→horizon) | `#7FB6DE` → `#DCEDF6`, rooftops `#6E8AA6` |
| Night sky (top→horizon) | `#0B1229` → `#1D2A४A`… use `#1D2A4A`; moon `#EDE7CF`; lit rooftop windows `#FFC978` |
| Page background day / night | `#EDE6DA` → `#0B1020` |

**Typography (Google Fonts):** *Fraunces* (display, soft/warm optical setting) for the title; *IBM Plex Mono* 400/500 with wide letter-spacing for eyebrow text, status readout and plinth nameplate. Overlay title 46 px / line-height 1.0; eyebrow and mono copy 11–12 px, tracking `0.18em`.

---

## 3. Stage and camera (concrete numbers)

- Plinth: box **7.2 × 0.9 × 6.2**, top face at **y = 0**, so it occupies y −0.9 → 0. Add a small chamfer strip around the top edge (a thin, slightly darker frame). A nameplate plane **1.5 × 0.34** sits flat on the plinth's front-facing side at z ≈ +3.11.
- Room footprint: x ∈ [−3, 3], z ∈ [−2.5, 2.5]. Floor slab 6.0 × 0.12 (top at y = 0), drawn with a procedural plank texture (8 boards running along X, grain lines, faint scuffs).
- **Back wall** at z = −2.5: extruded pentagon, thickness 0.18, points (−3,0) → (3,0) → (3,1.55) → (0,3.15) → (−3,1.55). Inner face therefore at z = −2.32.
- **Knee wall** at x = −3: 5.0 long × 1.5 high × 0.18 thick, with a `#7E9A94` wainscot band from y 0 to 0.62 and plaster above.
- Rafter tails: on both wall tops, a continuous top plate 0.16 tall plus **6 stub beams (0.5 long × 0.12 × 0.16)** cantilevered outward, spaced 0.85 in z along the knee wall and 0.9 in x along the back wall. Same birch ply colour, slightly weathered (`#C7A274`).
- Camera: **OrthographicCamera**, frustum height **10.5 units** (half-height 5.25, half-width 8.4 at 1440×900), position **(10.03, 9, 7.84)**, target **(0, 1.45, 0)** — a true isometric direction with a slight 52° azimuth so the corner isn't perfectly symmetric. Near 0.1, far 100.
- OrbitControls: polar angle **locked** at `acos(1/√3)` ≈ 0.9553 rad for both min and max (no vertical tilt), azimuth free with no limits, panning disabled, damping on (factor 0.08), zoom range **minZoom 0.85 / maxZoom 2.6**.

---

## 4. Props, item by item

**Window (back wall).** Aperture **1.5 wide × 1.3 tall**, sill at y = 1.2, centred at x = +0.9 — cut as a hole in the extruded shape so it is genuinely open. Frame: 0.08 section birch trim around the aperture; two muntins (one vertical, one horizontal) 0.05 thick that **cast the cross-shadow**. Sill projects 0.14 into the room with a small succulent pot at x = 1.35 and two pencils lying on it.

**Sky.** Two flat panels just outside the wall: day plane (opaque, procedural canvas gradient + soft cloud smudges + blue-grey rooftop silhouettes) at z = −2.90; night plane (transparent overlay, navy gradient, ~140 star dots, a moon disc low-left, rooftops with 7 warm lit windows) at z = −2.86, size **4.6 × 3.2** centred on the window. Material is unlit/basic so it reads as pure colour.

**Drafting desk.** Centered (−0.6, 0, −1.3). Trestle base in blackened steel: two A-frames, each pair of legs splayed 8°, joined by a stretcher; overall height 1.25 at the high edge. The board is **birch ply 1.7 × 1.2 × 0.06**, tilted **18°** about X (high edge toward the back wall), with a 0.05 pencil rail along its low edge and two small steel stops. On it: an A3 sheet of paper (`#F4EFE2`) with a canvas-texture pencil drawing — line work of a curled cat, unfinished at one end; two pencils; a tape roll (torus); a chipped enamel mug (`#EAE0CB` + torus handle) at x = −1.25 on the desktop's flat rear ledge.

**Desk lamp.** At the desk's right end, base disc r 0.16 at (0.05, 1.3, −1.5); lower arm 0.55 long tilted back 20°, upper arm 0.6 long forward; two-tone `#D9502F` enamel shade — a truncated cone r 0.24 → 0.14, h 0.3, tilted so it points down-and-forward onto the board's centre. Emissive bulb sphere inside (r 0.06). This whole assembly is one clickable group named `lamp`.

**Bookshelf.** Against the knee wall at x = −2.78, centred z = −1.1: carcass **1.9 wide × 2.2 high × 0.38 deep**, birch ply, four shelves (spacing 0.5), back panel `#C7A274`. Books are generated shelf by shelf with a seeded PRNG (seed `0x5EED`) so the layout is reproducible: heights **0.32–0.52**, thicknesses **0.06–0.14**, colours cycling the 12-value palette, spines given a lighter 0.01 inset band and occasional dark title dashes; fill each shelf left-to-right until it runs out. Target **≈34 books**; include one deliberately leaning book at 9° on shelf 2 and a horizontal stack of three at the right end of shelf 3. Props: brush jar with 6 brushes, a trailing plant on top (pot + 7 drooping leaf ellipsoids), two rolled papers.

**Cat asleep.** On a round cushion (cylinder r 0.5, h 0.16, `#A85A3E`, slight squashed dome) at **(0.8, 0.16, 0.1)** — deliberately inside the sun patch. Body: torus r 0.28 / tube 0.14, scaled y 0.72; head sphere r 0.15 tucked onto the body ring facing inward; two cone ears (r 0.06, h 0.1); flattened cream chest sphere; front paws as two small capsules under the chin; tail as a `TubeGeometry` along a CatmullRom curve wrapping the outer edge and ending in a rounded tip. Six thin darker torus arcs across the back read as tabby stripes.

**Additional props.** Round rug (cylinder r 1.5, h 0.03 at (−0.1, 0, −0.2), concentric terracotta/cream/indigo rings in a canvas texture); three-leg stool tucked under the desk at (−1.05, 0, −1.1); wire wastebasket at (−1.95, 0, 0.35) holding five crumpled paper balls (icosahedrons r 0.07, random rotations); four boards/canvases leaning on the knee wall at x = −2.6, z ≈ +1.4, tilted 7°; six taped-up sketch sheets (**0.34 × 0.45** planes) pinned to the inner face of the back wall left of the window between x −2.6 and −1.1, y 1.4–2.4, each with a different procedural line drawing and tiny coloured tape corners; fairy-light strand on the inner back wall from x −2.7 to +2.7 at z = −2.30, following a catenary that alternates between y 2.6 and sagging to 2.32, carrying **14 bulbs** (spheres r 0.045).

---

## 5. Lighting and shadows

Shadow map: PCF soft, enabled globally; all wood/paper/props cast and receive.

- **Sun** — DirectionalLight `#FFE6A8`, position **(1.6, 6.1, −9.2)** with target **(0.4, 0, 0.2)**, so the ray passes through the aperture and lands a skewed cross patch centred at roughly (0.54, 0, 0.35). Orthographic shadow camera ±5.5, near 1 / far 26, map 2048², bias −0.0006, normalBias 0.02.
- **Lamp** — SpotLight `#FFB765` at the shade mouth, aimed at the board centre plus a point ~0.9 in front of it; angle 0.62, penumbra 0.55, decay 2, distance 11, castShadow (map 1024²). Plus a tiny PointLight `#FFC98A` inside the shade for bounce glow.
- **Fill** — HemisphereLight sky `#BFD6E8` / ground `#C79A6B`. Optional: RoomEnvironment via PMREM with scene environment intensity 0.25 (day) / 0.12 (night) so the steel and enamel read; if omitted, rely on a second low hemisphere.
- **Beams and dust** — an additive transparent prism mesh (custom quad geometry) from the aperture to the floor patch at 6% opacity in day mode only, plus **420 Points** of slow-drifting dust (`#FFE9B8` by day, `#FFC97A` at night).
- Renderer: ACES filmic tone mapping; exposure 1.0 (day) → 0.85 (night); background colour lerped as per palette table.

**Day values:** sun 2.6, hemisphere 0.45, lamp spot 0.35, fairy lights unlit.
**Night values:** sun 0.12 with colour shifted to `#9FB6E8` (moonlight), hemisphere 0.14 tinted cool, warm interior point light 0.5 at (−0.5, 2.6, 0) for bounce, lamp spot **3.0**, fairy lights emissive on.

---

## 6. Interaction map

- **Hover the lamp** (raycast against the `lamp` group): cursor becomes pointer; shade scales to 1.04 with a springy ease over 180 ms; bulb emissive pulses once. The first time this ever happens, a small HTML tooltip anchored by projecting the shade's world position to screen fades in above it: *"Turn me on or off"*, auto-fading after 2.6 s (never shown again).
- **Click the lamp** → toggle day/night. Toggle only registers if pointer-up is within 6 px of pointer-down and under 350 ms, so orbiting never triggers it. Keyboard `L` toggles too.
- Transition over **1.4 s**, eased: sun intensity down, moonlight tint up; exposure down; background lerps to navy; night sky plane opacity 0 → 1 while day fades; fairy bulbs light in a staggered twinkle across 0.8 s (left to right); dust colour and brightness shift; lamp spot ramps with one subtle filament flicker at the end of the ramp (±3% intensity, twice).
- **Drag** orbits horizontally only; **scroll/pinch** zooms; clamped as in §3. After **25 s** without input, a very slow auto-orbit begins (0.3° per second) and stops instantly on any interaction.

---

## 7. Timeline of animation

1. **0.0–0.6 s:** overlay reads *"Building the room…"*; plinth rises from y −1.4 with slight overshoot; camera starts at azimuth 52° − 24° and eases to final over 3.6 s (controls disabled until it lands).
2. **0.3–1.2 s:** floor scales in; back wall then knee wall rise by scaling their height 0 → 1, staggered 250 ms; rafter tails pop after.
3. **0.9–1.8 s:** books spring onto the shelves one at a time (scaleY 0 → 1 with a small overshoot), 18 ms apart — about 0.7 s total.
4. **1.6–2.2 s:** desk drops in from y +0.4; lamp assembles arm by arm; sketches tape themselves on one after another (rotation settle).
5. **2.2–3.0 s:** rug unrolls (scale z 0 → 1), cat settles onto the cushion with a soft squash-and-stretch, wastebasket paper balls drop in.
6. **2.8–3.6 s:** sunbeam prism and dust fade up; overlay fades out; status readout types itself in.
7. **From ~4 s onward, looping ambience only:** cat breathing (±3% body height, 2.4 s cycle) with a slight head bob; ear twitch every 9–14 s (random); tail-tip flick every ~20 s; dust motes drifting on sine noise; sun azimuth creeping ±6° over four minutes so the light patch visibly slides across the boards; lamp filament micro-flicker at night.

No timed narrative runs beyond these — everything scheduled resolves inside 4 seconds of load.

---

## 8. Visible copy (verbatim)

- Loading: `Building the room…`
- Eyebrow: `CUTAWAY MODEL No. 07`
- Title: `The Attic Studio`
- Subtitle: `An illustrator's room, kept small enough to hold in two hands.`
- Hint before first toggle: `Click the desk lamp to change the hour`
- Hint after first toggle: `Drag to orbit · scroll to zoom`
- Lamp tooltip (first hover only): `Turn me on or off`
- Status readout — day: `07:24 / MORNING LIGHT`; night: `23:10 / LAMP WORK`
- Credit line, bottom centre, 10 px mono: `All geometry generated in code · no external models`
- Plinth nameplate texture: `ATTIC STUDIO — No. 07`

---

## 9. Overlay layout (1440 × 900)

Fixed layer above the canvas, non-interactive except text selection off. Top-left title block at 56 px from top, 64 px from left: eyebrow, then *Fraunces* title 46 px in `#2C231B` (day) / `#EDE6DA` (night), colour transitioned with the scene; subtitle 13 px IBM Plex Mono at 70% opacity below. Bottom-left hint pill at 48/56 px: rounded rect, `rgba(255,255,255,.55)` by day and `rgba(20,26,48,.6)` by night with a 1 px hairline border; a 14 px inline SVG lamp glyph at its left that flips colour with the mode. Bottom-right status readout, mono 11 px tracked wide, aligned right at 56 px margin, values cross-fading (old slides up 6 px and out, new slides in) rather than swapping. Full-screen vignette div behind the text: radial gradient transparent centre → `#0B1020` edges, opacity 0.35 day / 0.72 night.

---

## 10. Requirement checklist & finishing details

1. **Structure** — floor slab plus exactly two walls (pentagon gable back wall, low knee wall) sitting on a 0.9-thick plinth; the other two sides and the ceiling are simply absent, with beam ends marking where the roof used to be. ✔
2. **Tilted desk + lamp** — 18° drafting board on trestles, articulated `#D9502F` lamp that is also the interaction. ✔
3. **Bookshelf ≥ 30 books** — ≈34 procedurally placed books of varied height, thickness and colour across four shelves, plus leaning book and horizontal stack. ✔
4. **Sleeping cat** — torus body, sphere head, cone ears, tube tail, cream chest on a cushion, inside the sunbeam, breathing. ✔
5. **Window with sky colour outside** — real aperture in the wall, muntins, two sky planes (blue-day gradient / navy night with stars and moon) visible through it. ✔
6. **Sunlight through window + warm lamp light, shadows on** — directional sun aimed to land a cross patch, shadow-casting spot inside the shade, soft PCF shadows throughout. ✔
7. **OrthographicCamera isometric + OrbitControls limited to horizontal rotation and zoom** — camera at (10.03, 9, 7.84) looking at (0, 1.45, 0); polar angle locked; azimuth free; pan disabled; zoom clamped 0.85–2.6. ✔
8. **Lamp click toggles day/night** — full 1.4 s relight described in §6. ✔

Details that make it feel finished: plank grain and faint scuffs on the floor; plaster noise on the walls; end-grain striping on the plinth with an engraved-style nameplate; tape corners on every sketch; eraser crumbs beside the paper; a chipped rim on the mug; slight rotation jitter (±0.6°) on each book so nothing looks stamped out; dust motes only ever dense inside the light shafts; and one quiet asymmetry — the wastebasket is fuller than it should be, because the drawing still isn't finished.
