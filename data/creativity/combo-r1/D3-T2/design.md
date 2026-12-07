# PATCH 07 — an interactive tree-planting diorama

## 1. Concept

The brief asks for an empty patch of ground and trees that appear where you click. My interpretation: the patch is a *surveyed plot* — a botanical field test marked with faint rings in sand, waiting on someone to make decisions about it. Every visitor plants their own small forest: never the same species mix, never the same arrangement, because every tree derives from its own random seed.

The thing that should stay with visitors is **the growing edge**: each tree does not fade or pop into existence, it *extends*, branch tip pushing outward with a pale gold filament glow at the very point of growth, leaves inflating behind it like held breath released. The second memorable beat is switching to Winter and watching an orchard you built become a bare black lace silhouette against bone-white sky — recognisably the *same* trees, emptied out.

## 2. Mood, palette, typography

Mood: risograph field-notebook meet low-poly daylight. Flat graphic bands of sky, warm matte ground, no glossy plastics, no bloom-heavy neon. Everything reads as if printed on paper, except the shadows, which are crisp and real.

| Role | Hex |
|---|---|
| Ink / text & branches (winter) | `#1B1A17` |
| Paper cream | `#F4EFE6` |
| Sand light | `#DCC79F` |
| Sand shadow | `#C2A87E` |
| Bark | `#4A3A2E` (hue drifts ±10° per tree) |
| Terracotta accent (UI, rejection pulse) | `#C05A34` |
| Spring leaf / grass | `#9BC46A`, `#7FA84F` |
| Summer leaf | `#4E7F3A`, shadow-side `#2F5629` |
| Autumn gold / rust / ochre | `#D9A23B`, `#B5502E`, `#C97B2A` |
| Blossom | `#EFB7C0` |
| Winter sky wash | `#DCE6EC` → `#F3EDE4` |
| Growing-edge filament | `#FFE39A` |

Typography (Google Fonts): **Instrument Serif** for the title and milestone lines; **IBM Plex Mono** 11–12px, letter-spacing `0.08em`, uppercase, for all data, buttons and hints. Nothing else — two faces only.

## 3. Scene composition

- **Renderer**: 1440×900 canvas, sRGB, ACES filmic tonemapping (exposure 1.05), PCFSoft shadows, antialias on.
- **Camera**: perspective, FOV 38°, near 0.5 / far 300. Rest position `(0, 14, 27)` looking at `(0, 3, 0)`. Horizon sits ~62% down the frame.
- **Intro (0 → 3.5 s)**: camera eases from `(0, 44, 58)` to rest along an eased cubic; title overlay fades out between 1.6 s and 3.0 s. The patch is empty at all times — nothing pre-planted.
- **Controls**: OrbitControls, target locked at `(0, 2.5, 0)`, polar angle clamped 22°–84° (never below the ground), distance clamped 16–52, damping 0.06. After 12 s of no input, a very slow azimuth drift begins (0.35°/s); any input stops it instantly.
- **Sky**: full-screen background shader on an inverted sphere radius 200 — three-stop vertical gradient driven by palette uniforms, plus a procedural sun disc with two soft halo rings, plus low-frequency fbm cloud bands stretched horizontally near the horizon (cloud opacity and scale are per-season). A fine dither is added to kill gradient banding.
- **Ground**: circular plane, radius 60, 180×180 segments, displaced by layered value noise into gentle dunes (amplitude 0.9, large-scale wavelength 24). Vertex-coloured between sand light and sand shadow by height and slope; tinted globally by a per-season `uGroundTint` and brightened toward white by a `uSnow` uniform on upward-facing surfaces.
- **Plot marking**: two thin rings at radius 10 and 20 (line width ~1px, colour `#B49B75`, opacity 0.35), 48 tick marks every 7.5° between them, longer ticks at the cardinal points. Rendered just above ground (y +0.03) with depth-write off so dunes occlude them naturally. The plantable region is radius **22**; clicks outside produce no tree and instead a coral ring pulse on the click point.
- **Lighting**: one directional "sun" with 2048² shadow map, orthographic frustum ±30 units; hemisphere light for sky/ground bounce; ambient 0.15. Sun elevation and azimuth are per-season keyframes (Spring low-east, Summer high, Autumn low-west, Winter very low), so shadows lengthen visibly from Summer to Winter. Each tree also drops a soft elliptical shade decal on the ground beneath it (radial-gradient CanvasTexture, opacity 0 → 0.35 depending on season).

## 4. The tree generator

On click, a seed is drawn (`mulberry32`), displayed in the HUD as six hex characters (e.g. `SEED 4B19C2`). From it:

- **Archetype** chosen by weighted roll — Columnar 0.25 (poplar-like, tall, tight upward branches), Umbrella 0.30 (acacia-like, wide flat crown), Cascading 0.20 (drooping tips that fall below branch origin), Multi-stem shrub 0.25 (3–5 trunks from a shared base).
- **Parameters**, all seeded: trunk height 4.0–9.0; generations 5–7; spread angle 18°–42° ± per-generation jitter; children per node 2–3; taper factor 0.68–0.80; curvature (branch bends under its own weight) 0–0.6; tropism bias toward/away from light; wind lean up to 9°; leaf blob count 70–260 clustered at 6–14 tip clusters; leaf scale 0.7–1.5; bark hue drift.
- **Geometry**: each branch is a polyline of 7–12 Catmull-Rom points emitted as one merged tapered tube (8 radial segments) per tree; leaves are low-poly blobs (icosahedron detail 0, 20 tris) placed at tips with random rotation and non-uniform scale. Budget: ≤ 9 000 triangles per tree; whole-orchard target < 1.2 M tris via merging all trees into a handful of meshes rebuilt on plant/remove (or one InstancedMesh-free "batch mesh" per palette state).
- **Per-vertex attributes**: `aBirth` (0–1 moment in the growth timeline when this vertex appears), `aTipDist` (0 trunk → 1 outermost tip, used for wind sway amplitude and leaf colour variation), `aLeafCenter`, `aClusterId`.

## 5. Growth animation

Computing the tree produces an ordered timeline; total duration is archetype-dependent: Columnar 2.4 s, Umbrella 3.6 s, Cascading 3.9 s, Multi-stem 2.8 s (±15% jitter). A single `uGrowth` uniform animates 0 → 1 with an ease-out curve over that duration:

- Vertices where `aBirth > uGrowth` are discarded, so branches visibly extrude outward rather than scale as a whole; radius at the emerging tip ramps from 40% to full over the first 6% of its own birth window, giving a soft "pushing out" read.
- Leaves inflate: vertex position is lerped toward `aLeafCenter` by a smoothstep on `(uGrowth − aBirth) / 0.08`, so they pop open just after their branch arrives. Blossom clusters (30% of trees in Spring, always present but pink-scaled at 0 otherwise) scale in separately.
- The leading edge glows: fragments within `aTipDist` above the current front get mixed toward `#FFE39A` for 0.35 s before dimming — a filament-tip highlight travelling up the canopy.
- Simultaneously at t=0: soil mound (a shallow cone) rises from y-scale 0 → 1 over 0.45 s, an expanding dust ring travels outward to radius 2.5 in 1.2 s (ground-shader ripple, last 8 plant events passed as uniforms), and 14 dust motes arc up and fade over 1.6 s.
- Camera does not move or shake — the growth is quiet.

## 6. Seasons

Four buttons plus AUTO. One `uSeasonMix` value animates 0 → 1 across **3.5 s**, lerping every palette uniform together so sky, ground, light, grass and leaves all change as one gesture. Snow/leaf amounts animate on the same curve; nothing snaps.

| | Trees | Environment |
|---|---|---|
| **Spring** | Leaves `#9BC46A`, blossom clusters scale in on 30% of trees over 2 s after arrival; grass full height, vivid; canopy scale ×1.00 | Sky pale cyan→cream; sun low-east, warm white; pollen motes drift upward slowly (180 particles); soft short shadows; ground tint slightly greened |
| **Summer** | Deep `#4E7F3A` with darker underside shading; leaf blobs scale ×1.12 for denser crowns; high-frequency low-amplitude leaf jitter (cicada) at 9 Hz ±0.4 units of rotation | Sky deep blue→white horizon; sun near-overhead, exposure +0.1, shadow opacity up; heat-shimmer band animated across distant ground via noise-warped alpha strip above the horizon line; dust motes; shade decals strongest |
| **Autumn** | Per-tree hue rolled from gold/rust/ochre with per-leaf ±8% variation; canopy ×0.96; leaf fall begins 1 s after the switch — up to 40 leaves/sec detach from random tips, spiral down with tumble rotation, land and fade into a ground stain over 8–12 s | Sky dusty slate→amber horizon; sun low-west orange; long shadows; sky birds: one flock of 6 crossing in an arc over 9 s, once per transition |
| **Winter** | All leaves scale to 0 over 2.5 s → bare silhouettes; `uSnow` frosts upward-facing branch vertices (dot(normal, up) > 0.35) toward `#F3EDE4`; grass hidden under white ground | Sky near-monochrome pale blue→bone horizon; sun very low and flat, shadow opacity ×0.6 and very long; snowfall 900 flakes drifting on the wind vector, accumulating as brightening + soft mounds at tree bases (y-scale 0 → 0.35 over 3 s) |

**Wind** is global and continuous: direction drifts on a slow sine, gust envelope every 6–14 s scales sway by up to ×2.2 for ~2 s. Branch tips displace by `aTipDist²`, grass blades bend in their vertex shader, leaves flutter independently. The current speed appears as data in the HUD (`WIND 3.1 m/s`), so the invisible system has a readable number attached.

## 7. Interface (copy word for word)

- Top-left at (48, 44): **PATCH 07** — Instrument Serif 54px, ink `#1B1A17`. Beneath it: *a place where you can plant something* — IBM Plex Mono 12px, opacity 0.6.
- Bottom-centre (y = 852): four pills **SPRING · SUMMER · AUTUMN · WINTER**, then a separated pill **AUTO**. Active state is a 2px terracotta `#C05A34` underline that slides between pills in 300 ms; inactive text opacity 0.45.
- Bottom-right (right edge − 48, baseline 862), right-aligned mono: `TREES 07 · SEED 4B19C2 · WIND 3.1 m/s · SPRING · YEAR 1`. Seed field shows the most recent planting; when nothing is planted it reads `SEED — — — — — —`.
- Bottom-left (48, 792), Instrument Serif italic 19px, fades in over 600 ms / out after 5 s, one line at a time by tree count: 1 → *The first one is always the hardest.* · 6 → *Six trees. The wind has somewhere to break on now.* · 14 → *You have made a small wood without meaning to.* · 25 → *Patch 07 was empty. Look at it.* · 40 → *Full, and still not finished with you.*
- Hint, centre-bottom above the pills, visible only before the first plant: `CLICK THE GROUND TO PLANT A TREE` — fades out permanently on first successful click.

## 8. Interactions

1. **Plant**: pointerdown/up within 5 px and 250 ms over the ground inside radius 22 → generate + grow a tree at that point (snapped to ground height, rotated randomly). Raycast against the displaced ground mesh only; clicks on sky do nothing.
2. **Orbit / zoom**: drag rotates, wheel dollies. Distinguished from planting by distance and duration thresholds so exploring never accidentally plants.
3. **Too crowded**: a click landing within 1.6 units of an existing trunk is rejected — a coral ring pulses outward at the cursor for 0.7 s and the HUD data line flashes `TOO CLOSE` for 1.2 s. No tree is created, no error tone, nothing breaks.
4. **Outside the plot**: same pulse but in ink colour, plus hint text `OUTSIDE PATCH 07` briefly.
5. **Remove**: hold Shift and click within 1.2 units of a trunk — that tree shrinks into the ground over 1 s with a dust puff and a dark soil scar decal, freeing capacity.
6. **Keyboard**: `1–4` set seasons, `A` toggles auto-cycle, `Shift+R` clears the patch (all trees shrink out staggered by 30 ms each, total ≤ 3 s) after a single confirm line replaces the data field: `CLEAR THE PATCH? PRESS R AGAIN`.
7. **Auto cycle**: advances SPRING → SUMMER → AUTUMN → WINTER every **22 s**, looping; a YEAR counter increments after each full loop; each tree's canopy gains +4% scale (capped at +16%) per year, so a long visit shows a quietly maturing orchard. AUTO state persists in the pill and is visible in the HUD.

**Capacity**: hard cap 90 trees. At 85 the counter turns terracotta; at 90 planting emits the "too crowded" pulse and shows `PATCH FULL — SHIFT+CLICK TO UPROOT`.

## 9. Small details that finish it

- Dune ridges catch a slightly lighter vertex colour on their sun-facing side, so the empty patch already has form before anything is planted.
- Shadows of neighbouring trees overlap and darken additively; in Summer the crowns visibly interlock into shade pools.
- Grass tufts (instanced blades, 2 400 within radius 22) grow taller near tree trunks — shelter effect — and are absent under dense autumn canopy.
- The growing-edge glow leaves a faint warm after-image on the leaf blobs for half a second, as if they were still hot.
- Ground plane edges dissolve into fog matching the horizon colour exactly at every season, so there is never a visible disc rim.
- Cursor: default crosshair over the plantable region, `not-allowed` outside it, and a small scissors glyph hint when Shift is held.

## 10. Requirement map

| Brief | How it's met |
|---|---|
| Empty patch of ground | Surveyed sand plot, nothing planted at load; only the intro camera move plays first. |
| Tree grows wherever you click | Raycast planting inside radius 22, with growth anchored exactly at the click point and to terrain height. |
| Procedural, no two alike | Seeded archetype + ~14 continuous parameters → distinct silhouette, bark hue, leaf count and colour per tree; seed shown in HUD for traceability. |
| Visible growing process | 2.4–3.9 s staged branch extrusion with glowing growth front, inflating leaves, soil mound and dust ring. |
| Switch between seasons | Four pills + keys + AUTO cycle, all lerping together over 3.5 s. |
| Season affects trees *and* environment | Per-season table above changes leaf colour/amount/blossom/snow-frosting **and** sky gradient, sun elevation and shadow length, fog, ground tint and snow cover, grass state, falling particles, birds. |
