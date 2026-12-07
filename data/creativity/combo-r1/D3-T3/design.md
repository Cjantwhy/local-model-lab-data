# GROVE — a scene where clicking the ground makes a tree grow there

## 1. Concept

An empty, hazy plain at dawn. Nothing in it but sky, ground and you. Every click plants one tree — not a sprite that pops in, but an actual **growth**: you watch a trunk push up out of the ripple where your cursor landed, then branch outward wave by wave until a canopy fills in about three seconds later. Trees are procedural (recursive branching, seeded per click), so no two silhouettes repeat, and every tree keeps its own sway phase forever after.

Two things should stay with the visitor:

1. **Rarity.** Roughly one seed in seven wakes up as an *Ember* — a rust-and-terracotta canopy that emits warm light motes instead of pollen. Seeing the first one makes people click again just to find another, and the HUD names it when you do.
2. **Time passing unasked.** The page runs a silent 4½-minute day cycle: dawn light rakes across the plain with long shadows, drifts to a neutral midday, then turns amber for golden hour around the 3:20 mark while the drifting pollen motes invert into fireflies that hang lower and pulse. Nothing loops or snaps; the grove you built is lit differently than it was when you started.

## 2. Mood & palette

Low-poly, flat-shaded, matte — closer to a paper model than photorealism. Soft fog erases the ground's edge so the plain reads as infinite.

| Role | Hex |
|---|---|
| Ground lit / shaded | `#7E9A63` / `#4F6B49` |
| Dawn sky top → horizon | `#7FA8C9` → `#CFDDE0` → `#F6C99A` |
| Midday sky top → horizon | `#5E93BE` → `#9FC2D6` → `#DCE7DF` |
| Dusk sky top / mid / horizon | `#2E4368` / `#8C6C86` / `#F2A35E` |
| Bark: Alder / Birch / Ember | `#6B5140` / `#E6E0D1` / `#574236` |
| Leaves: Alder / Birch / Ember | `#6FA84E` (+ hi `#9BC462`) / `#A9BE5C` / `#C4623A` + `#E08A4C` |
| Pollen / fireflies | `#F7ECCB` → `#FFD37A` |
| HUD ink / accent | `#FFFDF6` / `#FFE9AE` |

## 3. Typography

Google Fonts CDN. **Fraunces** (700, soft optical) for the wordmark and the tree counter numeral — warm, slightly botanical serif. **IBM Plex Mono** (400/500) uppercase, letter-spacing `.18em`, for every micro-label, button and toast. The tension between poetic serif numerals and technical mono captions is the whole UI voice.

## 4. Scene composition (object by object)

- **Canvas:** full-bleed `<canvas>` filling 1440×900. Camera `PerspectiveCamera` fov 45, start at `(0, 6.4, 15.5)` looking at `(0, 2.4, 0)`.
- **Ground:** `PlaneGeometry(140,140,96,96)`, rotated flat, `flatShading: true`, `MeshStandardMaterial` with per-vertex color blending `#7E9A63`→`#4F6B49` by a fixed noise value. Displacement uses one deterministic function used *by both* the mesh and tree placement so trunks never float or sink:
  `h(x,z) = 0.42·sin(0.18x)·cos(0.16z) + 0.22·sin(0.31x+1.7)·sin(0.27z)`
- **Sky:** inverted sphere, radius 300, `side: BackSide`, textured by a code-drawn 16×512 canvas linear gradient (no image files), re-rendered every ~200ms from keyframe palettes as the day cycle advances.
- **Sun + light:** `CircleGeometry(3.2)` disc with an additive canvas radial-gradient glow sprite, travelling a shallow arc from left-back to right-front over 270s. Paired `DirectionalLight` casts shadows (`PCFSoftShadowMap`, ortho shadow camera ±30, mapSize 2048, bias −0.0007); `HemisphereLight` sky/ground colors keyframe with the gradient.
- **Fog:** linear fog whose near/far (18 / 62) and color track the horizon color, so hills of haze always swallow the disc edge.
- **Trees:** each tree is a `Group` containing one `InstancedMesh` of tapered 5-sided cylinders (`CylinderGeometry(1, 0.7, 1, 5)`, unit-sized, matrices set per branch) and one `InstancedMesh` of flat-shaded `IcosahedronGeometry(0.42,0)` leaves with per-instance color. Branch generation: root segment length = trunk height (Alder 3.6–4.8, Birch 4.2–5.6 slender, Ember 2.8–3.8 broad); children spawn 2 branches (25% chance of 3 at depths 1–2), length ×0.72 ±8%, top-radius carried down ×0.68; child direction = parent direction rotated by species branching angle (Alder 27°, Birch 42°, Ember 38°, ±10° jitter) around a random axis, lerped 0.25 toward world-up so silhouettes reach the sky, azimuth advanced by the golden angle 137.5°. Recursion caps: depth ≤5, min length 0.35, max segments 240 / 160 / 190 respectively. Leaves attach to terminal branches only — 3–5 per terminal, along its last 55%, scaled 0.28–0.52 with y squashed ×0.7 and random roll.
- **Cursor ghost:** a thin translucent ring (`RingGeometry(0.5,0.62,40)`, lying 0.03 above terrain) plus a 25%-opacity preview sapling cone follows the pointer on the ground plane. Turns `#C4623A` and pulses ±8% scale when spacing is invalid (minimum 2.2 units from any trunk).
- **Motes:** one `Points` cloud, 900 particles in a 70×14×70 volume above the plain, additive, size attenuation on — pollen by day, fireflies at dusk.

## 5. All visible copy

**Top-left (32px from edges):**
```
grove.
A PROCEDURAL ORCHARD, GROWN ONE CLICK AT A TIME
```
**Top-right counter:** label `TREES PLANTED`, numeral in Fraunces 64px starting at `00`, and a subline with a species color dot: `just planted: Alder` / `Birch` / `Ember`.

**Bottom-center pill (before the first planting):**
```
Click anywhere on the ground to plant a tree.
```
**Toasts (center, 96px from bottom, fade in 400ms, hold 3.2s, fade 700ms):**
- At 5 trees: `Five trees. The wind has somewhere to go now.`
- First Ember found: `One in seven seeds wakes up rusty.`
- At 12 trees: `A grove is just a crowd that agreed to be quiet.`
- At 20 trees: `You are making a forest nobody asked for. Keep going.`
- When the standing-tree cap forces a fade-out: `The grove makes room.`
- At t=200s: `The light is turning.`
- After clearing: `Cleared. The ground is waiting.`

**Bottom-left buttons (ghost, 1px `#FFFDF6` hairline border):** `clear the grove` · `sound off` / `sound on`
**Bottom-right hint:** `drag to turn · scroll to lean in`

## 6. Interaction map

- **Plant:** pointerdown→pointerup with under 5px of travel and a valid ground hit plants a tree at that point. A double ripple ring (RingGeometry, scaled 0.4→3.2 over 1.1s, opacity .85→0) expands on the terrain; 0.18s later the trunk begins growing. Each segment carries `birth = distanceFromRoot / 3.4` seconds and eases its own scale from 0 to full over 0.45s (`easeOutCubic`), children waiting for theirs — so growth visibly *travels* outward. Leaves pop in with a slight overshoot as their parent branch completes. Full tree: ~3.2s. Multiple clicks stagger freely and independently.
- **Invalid spot:** no planting; the ripple plays once in rust color and the ghost ring keeps pulsing until you move away.
- **Drag / scroll:** left-drag orbits (azimuth clamped ±55°, elevation 8°–55°); wheel dollies distance 9→26 with camera y never below terrain height +1.6. Pointer parallax adds ±0.25 units of idle drift so the scene breathes when untouched.
- **Double-click a tree:** it shakes — leaves flash brighter and ~14 leaf instances detach as motes that fall over 2.5s while fading.
- **Hover sway:** all trees rotate about their base with `sin(t·0.9 + phase)·0.02` and `cos(t·0.7 + phase)·0.028`, amplitude scaled by height/4, so the grove is never still.
- **Clear:** `clear the grove` (or key `R`) reverses every tree's growth over 1.2s with a 20ms stagger as they sink slightly; counter ticks down; hint pill returns.
- **Sound:** default off. When on, each planting plays a WebAudio sine+triangle pluck through a low-pass filter (0.9s exponential decay), pitch climbing a pentatonic scale with tree count — no audio files.

## 7. Change over time

t=0 dawn, sun low behind-left, shadows stretched ~4× trunk height, sky peach-to-blue. t≈40–200s the light rises and neutralizes, shadows shorten. t=200s toast `The light is turning.`; from 205s the sun descends right, fog turns rose `#E9B69A`, pollen colors lerp toward `#FFD37A` and drift lower into a pulsing firefly layer. By t=270s it holds at sunset indefinitely — no reset, no jump. Trees also age quietly: any tree older than 150s has its canopy desaturated ~8% so new plantings read as vivid against settled ones. Standing trees cap at 40; past that the oldest fades and sheds its leaves over 2s while the counter keeps climbing.

## 8. Details that make it feel finished

Fog color matched exactly to the horizon stop of the sky gradient, so there is no visible seam. A subtle CSS vignette (radial-gradient overlay, `pointer-events:none`) plus faint top/bottom scrim gradients keep HUD text legible over bright sky without any panel cards. Leaves shimmer with a per-instance lightness wobble. Cursor is a custom 2px `#FFFDF6` crosshair dot when over plantable ground and `default` over the HUD. HUD elements stop click propagation so nothing gets planted through a button. Rendering capped with `powerPreference: 'high-performance'`, pixel ratio clamped to 2, shadow map updated every frame only while any tree is mid-growth or the sun has moved since last frame.

## 9. How the brief is met

Three.js r170 from CDN; single self-contained file; click on ground → a procedurally generated tree grows *at that exact point*, animated rather than instantiated complete, on an infinite-looking plain with no external assets, all English copy, and every animation resolving inside 5 minutes.
