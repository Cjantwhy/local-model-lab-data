# The Attic Studio — Design Spec
*Miniature No. 04 · an illustrator's cutaway room on a walnut plinth*

---

## 1. Concept

A doll-house cutaway, not a game level. We remove the near two walls and the ceiling so the visitor looks *into* a small working life — drafting board still wet with ink, thirty-eight books crammed onto three shelves, a ginger cat using the window's afternoon rectangle as a bed. The room is presented as a **museum model**: it stands on a thick walnut plinth with an engraved brass plaque, resting on a dark desk surface that receives its shadow.

The surprise is the hour. Everything in the room reads "4 p.m." until you click the lamp — then the sky behind the window drops to indigo, the string lights run on one bulb at a time, and the same room becomes 11 p.m. Nothing else moves except a breathing cat.

**What stays with you:** the cross-shaped shadow of the window mullions on the floorboards, and the fact that every object in the scene is a box, cylinder or sphere you could count.

---

## 2. Mood, palette, type

Warm plaster and oak by day; enamel green, brass and lamp-amber at night. Nothing saturated above 70% except the cat.

| Role | Hex |
|---|---|
| Floorboards (two tones) | `#C99357` / `#B87F49`, grain `#A26E3D` |
| Wall plaster | `#E3D9C7` · raw "cut" edges `#EFE7D6` |
| Skirting / window frame / rafters | `#A9784B`, rafter cut ends `#E8DCC0` |
| Plinth walnut + moulding | `#6B4A2F` / `#57391F` · plaque brass `#C9A227` on `#8C6E2A` |
| Desk surface (backdrop plane) | `#3A2C22`, lighter pool under model `#54402F` |
| Lamp shade enamel + brass fittings | `#3F5D53` / `#C9A227`, bulb glow `#FFD9A0` |
| Rug rings | `#B5563F`, `#E7D9BC`, `#7A4A38` |
| Cat | coat `#CB7F4E`, stripes `#A05A32`, chest/paws `#F0E2CC`, nose `#C46B6B`, eye lines `#4A3428` |
| Book spines (cycle) | `#C2544D #E3A34A #4F7D6E #3E5C76 #8B5E83 #D9C48A #A23E48 #6E8B74 #2F3E4E #E0E0D5` |
| Sky day / night | top `#8FBEE8`→horizon `#EADFC4`; top `#0F1430`→horizon `#23305C`, stars `#FFF6E0` |
| Distant skyline (day → night) | `#6C7FA0` → `#1A2340`, lit far window `#FFD9A0` |

Page background (behind a transparent WebGL canvas): radial gradient, day `#F2E8D5` centre to `#C6B295` edge; night `#171B31` to `#07080F`. Crossfade 1.2 s. Plus a fixed vignette and an inline-SVG `feTurbulence` grain layer at 5% opacity.

**Type:** *Fraunces* (display, 400/600 italic) for the title and status word; *Space Grotesk* (400/500) for all UI copy, uppercase with `letter-spacing: .14em` at 11px for eyebrows. Load both from Google Fonts; redraw the brass-plaque canvas texture after `document.fonts.ready`.

---

## 3. Scene composition

Units are arbitrary; **y = 0 is the top of the room floor**. Room interior spans x, z ∈ [−3, 3]. Camera looks in from (+x, +y, +z).

**Base & stage**
- Desk surface: 60×60 plane at y = −1.22, receives shadows, with a radial-gradient canvas texture; dark elliptical "contact shadow" sprite (12 units) just above it under the plinth.
- Plinth moulding: box 7.5 × 0.12 × 7.5, top at y = −0.22. Plinth body: 7.15 × 0.88 × 7.15 (y −0.34 → −1.22).
- Brass plaque: 1.9 × 0.46 plane on the plinth's +X face at x = 3.578, y = −0.75, over a slightly larger dark backing plate. Engraved copy, two lines: `THE ATTIC STUDIO` / `cutaway · scale 1:12`.

**Floor slab:** box 6.4 × 0.22 × 6.4 centred at y = −0.11; procedural plank canvas texture (7 planks running along z). Skirting boards: boxes 6 × 0.18 × 0.06 against both standing walls, `#A9784B`.

**Wall L — the gable wall** (interior face at x = −3, thickness 0.18): an extruded profile in its plane with points (z, y) = (−3, 0), (3, 0), (3, 2.55), (−0.6, 4.15 apex), (−3, 2.75); one rectangular hole for the window at z ∈ [−0.2, 1.8], y ∈ [1.45, 2.75]. Two materials: plaster caps `#E3D9C7`, extruded side faces raw-cut `#EFE7D6` — this is what makes the cutaway read as *sawn*, not broken.

**Wall R — the knee wall** (interior face at z = −3, thickness 0.18): rectangle x ∈ [−3, 3], y ∈ [0, 2.75]. Above both walls, four exposed rafters: boxes 0.14 × 0.18 × length, running from each wall top toward the ridge (z = −0.6, y = 4.15) and **stopping abruptly in mid-air** at ~60% of their span; end faces coloured `#E8DCC0`.

**Window:** casing of four boxes around the opening, one vertical mullion and one transom (all cast shadows — they draw the cross on the floor). Sill board 2.2 × 0.12 × 0.34 projecting into the room at y = 1.45; on it a small terracotta pot with three leaves and two brushes lying down. Glazing: one faint additive plane, opacity 0.06, `castShadow = false`.

**Sky beyond:** backdrop plane 3.4 × 3.2 at x = −4.2 (y 2.1, z 0.8) facing +X; two stacked planes — day gradient and night gradient with stars (`Points`, 90 dots), crescent moon disc, and a warm lit rectangle on the distant rooftop — crossfaded by opacity over 1.2 s. In front at x = −4.05 a thin extruded skyline silhouette plus a chimney; two bird glyphs (tiny V shapes) drift across the window view over a 40 s loop in day only, hidden at night.

**Drafting desk:** group at (−2.15, 0, 0.7), yawed −18°. Four tapered legs (0.08² × 0.95), lower shelf at y = 0.32 holding three rolled-paper cylinders, a pencil ledge along the low edge, and a drawing board 1.5 × 1.15 × 0.07 tilted so its **raised edge faces −X (the wall)** by ~22° about the desk's local depth axis; low edge at y ≈ 1.0. On the board: an A4-ish sheet with a procedurally drawn ink study (mountain ridge, sun disc, three construction lines) on a canvas texture, plus two tape strips.

**Desk lamp:** on the desk's raised corner. Cylindrical base `#C9A227` (r 0.16), lower arm 0.55, upper arm 0.48, cone shade r 0.26 in enamel green with an emissive amber interior, and a small bulb sphere. The whole lamp group is the click target; a 2% scale bump on hover.

**Bookshelf:** against Wall R at x ∈ [0.2, 2.6], z ∈ [−3, −2.55]; carcass `#A9784B`, three shelves + top, total height 1.9. **38 books**, packed left-to-right with 0.01 gaps: heights 0.28–0.46, widths 0.05–0.11, depths 0.22–0.30; colours from the 10-swatch cycle in shuffled order; two-thirds upright, five leaning at 9–14°, three stacked flat as a small pile with a tiny brass compass on top. Each upright book gets one thin lighter spine band.

**Cat:** curled on a round rug (cylinder r 1.15, h 0.02) centred (0.75, 0.01, 1.35). Cat group at (0.9, 0.06, 1.3), yawed 30°: body = sphere r 0.34 scaled y × 0.72; head sphere r 0.19 tucked low; two cone ears; closed eyes as two thin dark arcs; cream muzzle and two paw spheres; tail as a flat torus arc (r 0.26, tube 0.055) hugging the body with a tip sphere.

**Other props:** crate side-table at (−0.75, 0, −2.6) with an enamel mug and a rolled poster leaning on it; two framed canvases propped in the corner at (2.9, 0, −2.4); a wooden ladder leaning against Wall R at x = −1.6, its top crossing above the knee wall into nothing; a pinboard with three sticky notes on Wall L at z = −1.4; a framed print on Wall R above the bookshelf (y 2.3); a string of nine bulbs sagging down Wall L from (−2.98, 2.55, −2.6) to (−2.98, 2.35, 2.4), 0.22 m sag, unlit grey by day.

**Dust motes:** `Points`, 160 particles in x ∈ [−3,3], y ∈ [0.2, 3.6], z ∈ [−3,3], additive, size 0.035; each drifts upward at its own speed and wraps.

---

## 4. Lighting & camera

- **Day:** `DirectionalLight` sun `#FFF2D8`, intensity 2.6, placed at (−9, 6.5, 1.8) targeting the room centre → it enters over Wall L's eave and through the window aperture; elevation ≈35°, so a broad soft wash lands on the floor from x ≈ +1 outward while the window casts a crisp cross-mullioned patch near the desk. Shadow map 2048, ortho bounds ±9, `normalBias 0.02`. Hemisphere light sky `#CFE3F5` / ground `#6B5A48`, intensity 0.55. Lamp off (intensity 0).
- **Night:** sun → intensity 0.08 and recoloured `#4A5F8A` (moonlight through the same aperture); hemisphere `#1B2340` / `#0D0F18`, intensity 0.22; tone-mapping exposure 1.15 → 0.92. Lamp becomes dominant: `SpotLight` `#FFB765` from the shade, angle 0.7, penumbra 0.6, distance 9, castShadow (mapSize 1024), plus a small point light at the bulb for local falloff, and one low-intensity warm point (0.35) high on Wall L to sell the string lights — never brighter than the lamp.
- Shadows enabled throughout (`PCFSoftShadowMap`). A faint additive "beam" prism from the window opening to its floor patch: opacity 0.045 by day, fading out over the transition; `castShadow = false`.
- **Camera:** `OrthographicCamera`, half-height 7.2 (recomputed on resize for aspect), positioned for a true isometric view — polar angle ≈54.7°, azimuth 45°. `OrbitControls`: `enablePan = false`; polar min = max = initial value (no vertical tilt); azimuth clamped to 45° ± 55° so the cutaway always stays open; zoom clamped 0.75–2.4 (`minZoom`/`maxZoom`), damping factor 0.06.

---

## 5. Copy, all of it

- Loading: `Setting up the easel…`
- Title card (top-left): eyebrow `MINIATURE No. 04 — CUTAWAY SERIES`; title `The Attic Studio`; sub `An illustrator's room, kept to two walls and six metres of floor. Everything here is boxes, cylinders and light.`
- Legend (bottom-left, four rows): `Drag · orbit the plinth` / `Scroll · zoom in on details` / `Click lamp · day / night` / `Click a book or the cat · they notice`
- Status card (bottom-right), crossfading with an 8px slide: day — big `Afternoon, 16:40`, sub `Sun through the window · lamp off · one sleeping cat.`; night — big `Nightfall, 23:15`, sub `Lamp on · city quiet · one sleeping cat.` Small inline-SVG sun/moon glyph crossfades beside it.
- Cat caption (bottom-centre, after clicking the cat): `The cat does not wake.`

---

## 6. Motion & interaction timeline

**Intro assembly (ends by ~3.0 s).** Props reveal by scaling from 0.001 to 1 with a soft overshoot, so no transparency is needed: plinth scales in y at t=0.10 (600 ms) → floor slab at 0.45 → Wall R grows in y at 0.70 and Wall L at 0.85 (700 ms each) → props stagger every 60 ms from t=1.35 (bookshelf, desk + lamp, rug + cat, crate, ladder, canvases, sill plant, pinboard, print, string lights), last one settling ≈2.7 s → sky planes at 2.4. Camera zoom eases 0.74 → 1.0 and azimuth drifts −10° → +6° across the same window. HUD: title fades up at 1.1 s, sub 1.5 s, legend rows staggered from 2.2 s (80 ms apart), status card 2.6 s; hint row `Click lamp · day / night` pulses warm twice between 3–6 s then rests.

**Idle.** From t = 3.0 s a slow sinusoidal azimuth sway of ±7° over 26 s runs, amplitude eased in — permanently cancelled the first time the user drags or zooms. **Cat loop:** body scale y oscillates 1 → 1.045 on a 3.2 s sine; right ear twitches twice (±14°, 180 ms) roughly every 11 s; tail tip flicks (y ±10°, 400 ms out and back) about every 7 s. **Birds** cross the window over 40 s, day only.

**Lamp click.** Raycast against the lamp group. Hover: canvas cursor becomes `pointer`, shade emissive rises to 0.25, a `BackSide` outline shell fades in over 150 ms, and the legend's lamp row gains an amber underline. Click (or `Space`): lights crossfade day↔night over **1.2 s** with ease-in-out; sky planes crossfade on the same curve; exposure lerps; fog colour follows. On switching to night the shade dips 3° and returns (250 ms), the beam/prism fades, then the nine string bulbs light in sequence left-to-right at 45 ms intervals starting 400 ms later — a soft cascade. Switching back to day turns them off right-to-left in half that time. Toggle is fully reversible with no state drift.

**Book click.** Raycast the books; the clicked book slides out toward +z by 40% of its depth and tips 6° over 350 ms (ease-out), then holds; a previously pulled book returns over 250 ms. One at a time only.

**Cat click.** Head lifts ~6 cm with an 8° yaw turn over 500 ms, holds 500 ms, settles back over 700 ms; the caption `The cat does not wake.` fades in for 2.2 s (300 ms each way). 2 s cooldown between clicks.

---

## 7. Requirements check

1. Two walls + floor only, on a thick wooden base — §3 plinth (1.0 units of walnut with moulding) and extruded gable/knee walls with raw-cut edge material; near walls and ceiling simply absent, rafters stopping mid-air to say so.
2. Tilted drafting desk (22° board with ledge and shelf) plus articulated lamp — §3.
3. Bookshelf with 38 books of varied heights, widths, depths and ten colours, including leans and a flat stack — §3.
4. Sleeping cat assembled from spheres, cones and a torus arc, breathing on the rug — §3, §6.
5. Window in Wall L with visible sky: day/night gradient planes, skyline, birds, moon and stars beyond it — §3.
6. Sun through the window + warm lamp, shadows enabled on both (2048 / 1024 maps) — §4.
7. `OrthographicCamera` isometric with `OrbitControls` locked in polar angle and clamped in azimuth/zoom — §4.
8. Clicking the lamp toggles day↔night: sky darkens, sun nearly extinguishes, desk lamp becomes the key light, string lights cascade on — §6.
