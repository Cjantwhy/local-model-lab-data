# A GROVE, GROWN BY YOU
### Design spec — Three.js interactive planting scene

---

## 1. Concept

An empty plain at golden hour. Nothing in it but grass and light. The visitor clicks the earth and a tree pushes out of it — not a stock model, but a procedurally generated one: different height, different branching habit, different bark tone, sometimes oak-like, sometimes pale birch, sometimes pine. Each takes about three and a half seconds to grow, so planting feels like an act with duration rather than a toggle.

The thing that stays with the visitor is **time**. The plain slowly runs through a full day — golden hour, sunset, nightfall, first light, back again — in four minutes. Shadows sweep across the ground; fireflies rise out of the grove the visitor built; at some point a flock of birds crosses the dying sun. By the end you are not looking at objects on a canvas but at a small world that aged while you were busy planting.

Two deliberate surprises: (a) wind travels *across* the grove as a visible wave — grass ripples, then trunks lean in sequence, like weather; (b) if the visitor has planted eight or more trees by the time dawn returns, a second flock circles back over them and one line of copy appears. The scene quietly acknowledges the work.

---

## 2. Mood & palette

Still, warm, hand-made, slightly melancholy. Low sun, long shadows, film grain-free but soft-edged (ACES tonemapping). No neon, no gloss.

| Role | Hex |
|---|---|
| Sun / warm key light | `#FFD9A0` → sunset `#FF8A4C` |
| Moon light | `#8FA7D6` |
| Sky zenith (day) | `#2E5F8A` · (golden) `#3B6B91` · (dusk) `#23314F` · (night) `#0C1424` |
| Sky horizon | golden `#FFC98A` → sunset `#FF7E52` → night `#17253D` |
| Sun disc / glow | `#FFE6B0`, glow halo `#FFAE5E` |
| Fog (tracks sky horizon, slightly desaturated) | golden `#F0C89A`, night `#141F33` |
| Ground near camera | `#5C6B33` · mid `#7C8A46` · far `#9AA568` (grass tint, lerp by distance) |
| Bare soil / planting flash | `#6E4A2E`, highlight `#FFDFA8` |
| Bark — dark species | `#3C2E24` → jitter to `#6B4F3A` |
| Bark — birch | `#DCD5C7` with `#4A4038` flecks |
| Foliage — broadleaf | `#6F9B3A`, `#8FB14B`, dark side `#4E7231` |
| Foliage — pine needles | `#2F5340` → `#416B4C` |
| Fireflies / pollen specks | `#FFE9A3` |
| UI ink | warm off-white `#FBF5EA`, accent `#F2C078`, dim `rgba(251,245,234,.45)` |

---

## 3. Typography

- **Display:** *Fraunces* (Google Fonts) — weights 300 & 600, plus italic for ephemeral lines. Organic serif that matches the subject without being rustic.
- **UI / labels:** *Space Grotesk* — 400 & 500; all-caps micro-labels at `letter-spacing: .28em`.

---

## 4. Scene composition (1440×900)

**Canvas:** full-bleed WebGL, renderer antialiased, ACESFilmic tone mapping (exposure lerps 1.05 day → 0.78 night), sRGB output, device pixel ratio capped at 2.

**Camera:** perspective, fov 42°, positioned `(0, 7.5, 26)`, looking at `(0, 3.2, -2)`. No drag-orbit (deliberately — clicks belong to planting). Two ambient motions: a slow idle orbit of ±3.5° yaw over 90 s, and pointer parallax offsetting camera x/y by up to ±1.2 units (lerp factor .06 per frame).

**Intro (first 3.4 s):** camera eases from `(0, 17, 46)` down to its rest position with `easeInOutCubic`. Simultaneously the grass field rises out of the ground in a wave from the centre outward over 2.5 s. Title block fades/slides up in three staggered pieces at 0.6 s / 0.9 s / 1.2 s.

**Sky:** inverted sphere, radius 400, custom gradient shader (zenith → horizon colour uniforms lerped by day-phase keyframes). Sun disc is a 12-unit billboard; its elevation drops from +14° at cycle start to −8° at t=120 s while azimuth rotates ~55°, so shadows sweep. Moon appears at t=135 s, peaks at 35° by t=205 s. Stars: 900 additive points on the dome, opacity tied to night factor, each twinkling on its own sine phase.

**Terrain:** disc, radius 42, 160 segments, rotated flat and displaced by three overlapping sines (max ±0.9 units) for gentle rolling ground; vertex-coloured from `#5C6B33` near to `#9AA568` far. A second, larger disc (radius 320) sits 1.4 units lower in fog colour to kill the horizon edge. Three low-poly ridge silhouettes at radius ~190, flat dark shapes `#4A5A63`, fading into fog for depth.

**Lighting:** one directional sun with soft shadows (PCFSoftShadowMap, 2048 map, orthographic frustum covering the 60-unit centre; grass and particles excluded from shadow casting), plus a hemisphere light (`skyColor` = horizon colour, `groundColor` `#3B4527`) whose intensity halves at night. At night the sun light is disabled and a dimmer directional "moon" light `#8FA7D6`, intensity 0.28, takes over from the opposite azimuth.

**Grass:** one InstancedMesh of three crossed triangles, 1400 instances scattered within radius 38, heights 0.35–0.8 units, colour jittered around `#7C8A46`. Sway uses the same wind field as trees (see §6).

**Particles:** 220 warm dust motes drifting in a slow-upward loop inside a 40-unit box near camera, opacity tied to daylight; fireflies (§7).

---

## 5. Trees

Three species, chosen by weighted random per plant: **Oak-like 40%** (short thick trunk, wide flat canopy, dense foliage), **Birch 30%** (tall thin, pale bark, sparse small leaves), **Pine 30%** (five stacked cones, bottom-up growth, no leaf pop).

Each tree is generated from a seeded RNG so it never repeats: total height 4–9 units (8% chance of a "specimen" at 10.5), branch depth 3–5, spread angle 22°–48°, trunk taper, canopy silhouette (round / oval / spreading / upright), foliage cluster count 60–140, bark and leaf colour jittered within the palette above. Geometry is **merged into one mesh per tree** plus one merged foliage mesh, with a vertex attribute carrying each vertex's growth index so the whole tree reveals progressively in a single draw call.

**Growth timeline (per tree, from click):**
1. **0–450 ms** — soil flash ring expands radius 0.5→6 units on the ground plane, opacity .55→0; 14 dark soil fragments arc outward and fade over 700 ms; a seed mound scales up with elastic overshoot.
2. **300–1500 ms** — trunk rises (non-uniform scale along its axis plus radius, `easeOutCubic`).
3. **700 + level×260 ms, each 500 ms** — branch levels unfurl outward in order; foliage clusters pop individually from 1400–2900 ms with elastic overshoot (`scale 0 → 1.12 → 1`). Pines grow cone-by-cone bottom-up over the same window.
4. **3300–3600 ms** — whole tree settles: one "breath" scale of 1.03→1.00. Fully grown at **3.6 s**.

Mature trees cast shadows and sway. Cap: 40 trees; beyond that, new clicks replace the oldest with a quick retract-and-regrow rather than erroring.

---

## 6. Interaction map

- **Hover on ground:** a planting cursor sits exactly under the pointer — two concentric rings (inner r=1.0, outer r=1.45) in `#FFDFA8` at 70% opacity, hugging terrain height, plus a soft radial glow decal and a faint 3-unit vertical "seed line". It pulses ±6% on a 1.6 s sine and tilts flat onto slopes. Off-terrain (sky) → cursor hides, system cursor becomes default; over the ground it becomes `none`.
- **Click / tap:** plants at that exact point (clamped to radius ≤38 from origin so trees stay in frame). Within 60 ms: ring flash + soil puff. Growth begins. If *BLOW WIND* audio is enabled, a soft pluck plays here (§9). The centre hint disappears permanently on the first plant.
- **Shift + click a tree:** removes it. Trees highlight while Shift is held (accent ring at base + slight desaturation); on click the tree reverses its growth over 450 ms while ~20 leaf fragments scatter and drift down.
- **BLOW WIND:** triggers one gust immediately (§7).
- **CLEAR GROVE:** all trees retract newest-first, 90 ms apart, 450 ms each; leaves settle to the ground. Button label swaps to `CLEARING…` for 2 s then back.
- **SOUND OFF / ON:** toggles synthesised audio (no external files). Default off.
- **Keyboard:** `Space` = blow wind, `Backspace` = clear grove. Both listed nowhere; purely conveniences.

---

## 7. Wind field & time-of-day events

**Wind** is a single global function of world position and time: base amplitude `0.05 × height above ground`, per-tree phase offset from its XZ position. A gust is a travelling wave from −X to +Z at ~14 units/s that multiplies local sway by up to 2.6×, with the crest brightening grass highlights slightly. Gusts fire automatically every 35–50 s (randomised) and on demand; duration ~2.6 s each. The HUD `WIND` readout steps GENTLE → BRIEZE → GUST during a gust, then decays back.

**Day cycle: 240 s loop**, starting at golden hour. Continuous keyframe interpolation of sky zenith/horizon, fog colour, hemisphere intensity, sun/moon position and tone-mapping exposure; phase label snaps between five states: **GOLDEN HOUR** (0–70 s), **SUNSET** (70–120 s), **NIGHTFALL** (120–185 s), **FIRST LIGHT** (185–225 s), then back to golden hour (225–240 s crossfade).

**Scheduled life:**
- Dust motes only when daylight factor > 0.3.
- **Flock of 7 birds**, silhouettes `#2A2F38`, simple triangle wings flapping on offset sines, crosses the sky at t≈95 s in a loose V over 14 s — timed to pass just below the setting sun.
- **Fireflies:** when night factor exceeds 0.3 (roughly t=128–215 s), up to `min(140, trees × 7)` additive points fade in over 4 s and drift on slow sine loops within 6 units of randomly chosen planted trees, each twinkling on its own phase. They fade out entirely by t=219 s. If no trees exist, none appear — the night belongs to whoever planted.
- **Return flock at dawn:** if cycle t ≥ 225 s and trees ≥ 8, a flock circles the grove for 18 s and the line **"They came back."** appears (§8).

---

## 8. HUD layout & copy (all text word for word)

A pointer-events-none overlay sits above the canvas: linear gradient darkening `rgba(8,10,16,.5)` from top 0–18% and bottom 74–100%, guaranteeing legibility in every phase. All type is `#FBF5EA` with a soft shadow `0 2px 18px rgba(10,14,20,.55)`.

**Top-left block — left 56 px, top 46 px, width 430 px:**
- Eyebrow (Space Grotesk 500, 11 px, caps, `.3em`): `INTERACTIVE · FIELD STUDY NO. 04`
- H1 (Fraunces 600, 54 px / 1.02, `-0.02em`), two lines: `A Grove,` / `Grown by You`
- Horizontal rule: 1 × 64 px, `#F2C078`, margin 22 px 0
- Body (Space Grotesk 400, 15.5 px / 1.55, max-width 380 px): `Click anywhere on the ground to plant a seed. Every tree grows differently — no two alike.`

**Bottom-left stats — left 56 px, bottom 46 px, width 300 px:**
- Label (11 px caps `.28em`, opacity .6): `TREES PLANTED`
- Number: Fraunces 600, 64 px, colour `#F2C078`
- Hairline divider `rgba(251,245,234,.18)`
- Rows (Space Grotesk 12 px caps `.12em`, label left / value right): `TALLEST` · live metres, one decimal; `OLDEST` · `0 M 42 S`; `WIND` · GENTLE/BRIEZE/GUST
- Hint (11 px, opacity .45): `Hold SHIFT and click a tree to take it back.`

**Top-right — right 56 px, top 50 px, text-align right:** phase name (13 px caps `.24em`), beneath it a 160 × 2 px track `rgba(251,245,234,.2)` with an accent fill showing cycle progress.

**Bottom-right — right 56 px, bottom 46 px:** three text buttons, 28 px gap, Space Grotesk 12 px caps `.22em`, opacity .72 → 1 on hover with a left-to-right underline wipe over 260 ms: `BLOW WIND` · `CLEAR GROVE` · `SOUND OFF`

**Centre hint — centred, bottom 190 px:** Fraunces italic 26 px: `Click the earth.` Below it a 1 × 40 px accent caret bobbing 6 px on a 2.2 s sine. Fades to nothing over 900 ms at first plant and never returns.

**Milestone lines — centred, bottom 250 px:** Fraunces italic 30 px, `#F7E9CF`; fade in 600 ms, hold 3 s, out 1200 ms; one at a time, queued. Triggers:
- 1st tree — `One seed takes root.`
- 5th — `A clearing becomes a copse.`
- 8th + dawn — `They came back.`
- 12th — `The grove is thick enough to hide in.`
- 20th — `You have made a forest.`

---

## 9. Finishing details & requirements check

**Sound (WebAudio, synthesised):** plant = lowpassed noise "soil" burst plus a triangle-wave pluck whose pitch steps up a pentatonic scale with each successive tree; gust = filtered noise swell over 1.8 s; clear = descending sine glide. All under −14 dBFS.

**Other finishes:** grass highlights brighten subtly on the wind crest; fireflies cast no light but dim neighbouring dust motes nearby; trees near the origin never exceed radius clamp so nothing clips the HUD corners; `prefers-reduced-motion` reduces camera drift and disables gusts while keeping planting intact; window resize keeps fov fixed and re-centres the composition.

**Requirement coverage:** *Three.js scene* → full-bleed WebGL renderer with procedural geometry only, no external assets. *Clicking the ground* → raycast against the terrain disc exclusively; clicks on sky do nothing and give a clear cursor affordance either way. *A tree grows there* → planting feedback lands within 60 ms of the click (flash ring + soil puff) and growth animates from the exact hit point over 3.6 s, producing a visually unique tree each time — so cause and effect are unmistakable, immediate, and repeatable as many times as the visitor likes.
