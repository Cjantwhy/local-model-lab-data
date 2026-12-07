# Skyward Grove — Interactive Spec

## 1. Concept

A single floating island of grass drifting in soft, empty air — the kind of miniature you could cup in two hands. The visitor is not playing a game so much as tending a plot: click the turf and a tree grows out of it, from trunk to leaves, in stages you can watch. Season buttons turn the whole world's light at once.

The emotional payoff, and what stays with a visitor, is **mortality inside the beauty**: when the grove reaches thirty trees the oldest one does not vanish — it greys, droops, drops its leaves and comes apart into pale motes that rise past your cursor. The island is a living plot with a carrying capacity, and you feel the cost of planting.

Second surprise: no two trees share an architecture, so returning after ten clicks reveals a forest with its own internal family resemblance (trunk proportions repeat per-tree, silhouettes never do).

## 2. Mood, palette, type

Mood: storybook naturalist. Flat-shaded low-poly geometry, long soft shadows, generous negative space of sky, warm paper-white UI floating on top like field-guide cards.

**Scene palettes (per season)**

| | Sky top → horizon | Grass / grass tips | Leaves | Key light (colour · Kelvin feel) |
|---|---|---|---|---|
| Spring | `#A7DCEF` → `#DDF1E6` | `#7FBF5A` / `#A8DB6C` | `#6FB24E`, 12% blossoms `#F3B6C8` | `#FFF6DC` · 5600K, elevation 52° |
| Summer | `#6FB6E8` → `#CBE7F2` | `#3F8B45` / `#5FA84F` | `#2E6B33`, `#245A2C` | `#FFE9B8` · 4400K, elevation 68° |
| Autumn | `#7FA6C4` → `#F0C89A` | `#8E9B4E` / `#A58B4A` | `#D2601A`, `#E8A33D`, `#B8371E`, `#E7C74C` | `#FFCF8F` · 3200K, elevation 34° |
| Winter | `#9FB6CC` → `#EAF1F6` | `#DCE6EC` / `#EEF4F8`, snow shell `#F7FAFC` | bare bark `#6A5A4C` | `#DCE9FF` · 7200K, elevation 26° |

Soil band on the rim: `#6B4A32`; rock: `#585C63` with darker facets `#41454B`. Fog colour = horizon colour, exponential density 0.012 (winter 0.020).

**UI palette:** ink `#26302B`, paper panels `rgba(250,247,240,0.86)` with 14px backdrop blur and 1px border `rgba(38,48,43,0.12)`, radius 14px. Season accents: Spring `#E192AC`, Summer `#2F6B3C`, Autumn `#D2601A`, Winter `#5D87AD`.

**Type:** *Fraunces* (variable, soft optical) for the title and numerals; *Space Grotesk* for labels, buttons and small print. Load both from Google Fonts CDN.

## 3. Scene composition

**Canvas:** full-bleed, 1440×900. Perspective camera fov 38°, initial position `(0, 11, 26)`, target `(0, 1.5, 0)`; island reads centred with its top surface just below screen mid-line and ~120px of clear sky above the tallest possible tree.

**Sky:** inverted sphere (radius 200, BackSide) with a two-colour vertical-gradient shader whose two uniforms lerp with season — no texture files. Plus scene fog for depth on the island's underside.

**Island (Req 1):** top surface is a low-poly radial disc of radius **10 units (≈20 across)**, 96 segments × 8 rings, vertex noise ±0.35 in Y with a gentle central mound (+0.6 at centre), `flatShading: true`, material colour tweened per season. Rim thickness ~0.9 revealing a soil band (`#6B4A32`) as an extruded skirt. Underneath, the same rim vertices are pulled down into an inverted jagged cone reaching **7 units below**, tapering to radius 1.4 with three irregular spurs (stalactite clusters) at radii 3–6, rock material `#585C63`. Six half-buried boulders (icosahedrons, scale 0.4–1.2, random rotation) sit on the rim; four small floating rocks orbit at radius 12–15 and Y −2 to −5, each bobbing out of phase over 7–11s. Four flattened low-poly cloud clusters (3 merged spheres each, `#FFFFFF` at 0.5 opacity) drift slowly below the island at Y −4 to −8 for parallax.

**Trees (Req 3):** each tree is a hierarchy of cylinder segments (radialSegments 6, flat shaded, no caps), base-translated geometry so every segment grows from its own root. Per-tree randomised: trunk height 2.2–3.4 units; levels **L ∈ {4,5,6}**; branch angle spread 18°–38°; twist between children 90°–137° (golden-angle-ish); thinning factor 0.55–0.78 controlling how fast child count decays (2–3 children at level 1 falling off steeply); length ratio 0.68–0.82; radius taper 0.62–0.72. Bark material single shared low-poly brown `#7A5C42` → season-tinted (autumn slightly warmer, winter cooler and desaturated).

**Leaves:** **one InstancedMesh for the entire scene**, budget 1800 instances of a flattened diamond leaf (~0.22 units), with per-instance colour so seasonal recoloring is a buffer write. Each terminal branch gets a cluster of 5–9 leaves at slightly jittered positions/rotations. In spring, ~12% of each tree's clusters are recoloured to blossom pink; in winter those instances scale to zero along with everything else.

**Winter snow caps (Req 7):** second InstancedMesh (~600 flattened white blobs) attached to precomputed upward-facing points on branch segments. **Snowfall:** ~700 instanced flakes falling inside a radius-14 cylinder, respawning at Y 9. **Autumn litter:** falling leaf instances (cap 500) that flatten onto the island's top height where they land, accumulating visibly; oldest fade and recycle at cap.

**Wind (Req 8):** one global wind value — base speed 0.6, with a gust envelope every ~7s that sweeps across the island left→right in ~1.2s. Per tree: `sin(t · freq + phase)` where freq is randomised 0.7–1.3 rad/s and amplitude scales with branch depth (deeper levels swing more), offset by world X so a gust ripples visibly through the grove. Idle trunk-tip displacement ≈0.06 units; during gusts up to 0.25. Grass tufts: 300 tiny instanced blades that share the same wind function.

## 4. HUD layout and copy (Req 6)

- **Top-left card**, 48px from left/top, padding 22/26: H1 *Skyward Grove* (Fraunces, 42px); beneath it, in Space Grotesk 15px: **"Click the grass to plant a tree."**
- **Top-right counter card**: label **"TREES"** (11px, letterspaced), large numeral **"07 / 30"** (Fraunces 34px), and one muted line beneath: **"The oldest tree withers first when the grove is full."** Directly right of it, a small speaker icon toggle for synthesized audio.
- **Bottom-centre season bar**, baseline 40px from bottom: four buttons **128×56**, gap 12 (total 548 wide), labels exactly **Spring / Summer / Autumn / Winter** with a 16px inline-SVG glyph each — blossom, sun, leaf, snowflake. Tiny corner key chips `1`–`4`. Inactive: paper fill + ink text; hover lifts 2px and grows a 3px accent underline from centre; active: filled with that season's accent, white text.
- **Bottom-left ticker**, one line at a time, cross-fading every 8s:
 1. "Every tree is grown from its own roll of chance — angle, depth, patience."
 2. "A grove keeps only thirty trees; the eldest makes room."
 3. "Autumn leaves return to the soil they came from."
 4. "Winter takes the colour and leaves the shape behind."
- **Bottom-right hint**, 12px muted: **"Drag to orbit · Scroll to zoom"**
- Centre-bottom, 96px above the season bar — a transient pill that appears after 7s without planting and fades on the first click: **"Click anywhere on the grass."**

## 5. Interaction and timing

**Intro (0–3.4s).** Paper-coloured overlay `#F7F3E9` with the title and a slowly rotating seed glyph fades out over 0.9s once the scene is ready. The island rises from Y −6 to 0 over 1.4s ease-out while fog density eases down. Two demonstration saplings plant automatically at +1.2s and +2.2s so the mechanic is legible without instruction. Total intro completes in under 5s — far inside the 5-minute ceiling.

**Hover.** A raycast against the island's top mesh only places a glowing ring decal (radius 0.45, opacity pulsing 0.5→0.9 over 1.2s) at the hit point; it turns amber `#E8A33D` on valid grass and disappears entirely over rock, sky or soil rim. Cursor becomes `pointer`.

**Plant (Req 2).** A click registers only if pointer travel <6px and hold <400ms (so orbiting never plants by accident). On plant: a soil ring expands 0→2.4 units over 0.5s while fading; six dirt particles arc up and settle over 0.7s; a soft synthesized marimba blip plays; the counter ticks with a quick numeral flip.

**Growth (Req 4), total duration D randomised in [3.9, 4.9]s.** Trunk `scale.y` eases out over `[0, 0.26D]`, its child group's local Y riding from 0 to full length so children travel with the growing tip. Branch phase budget B = 0.42D; per-level duration `d = B / ((L−1)·0.55 + 1)` and step `s = 0.55d`, so level *k* begins at `0.26D + (k−1)s` — a clear stagger where each tier visibly extends before the next begins. Leaves start near branch-end and finish exactly at D, popping per cluster with scale overshoot to 1.18 then settle over 0.25s, staggered 12ms apart. Sway amplitude ramps in across growth so nothing whips.

**Season switch (Req 6).** One global tween over **2.0s** interpolates: sky shader colours, fog colour/density, grass and bark colours, key-light colour + intensity + elevation/azimuth (per the table above), hemisphere light, and exposure. Leaf instance colours lerp from stored previous values to new. In winter, leaves scale out during the first 0.9s while snow caps fade in over the last 1.2s; autumn litter fades out in the first 0.8s. Keys 1–4 mirror the buttons.

**Autumn (Req 7).** While Autumn is active, ~2 falling leaves spawn per second under random canopies, fluttering down with sinusoidal sway and tumbling rotation, then flattening onto the ground where they accumulate as litter.

**Winter (Req 7).** Ground lerps toward `#EEF4F8` and a raised snow shell (offset copy of the top geometry) fades in over the blend's second half; flakes fall continuously thereafter with slight horizontal drift.

**Withering (Req 5), duration 2.6s.** Triggered immediately when a 31st tree is planted: bark lerps to `#7A7266` over 1.4s; each branch level rotates an extra 8°–14° downward, staggered by depth so the droop travels down from the crown; leaves detach progressively and become falling instances that fade by t=1.9s; from 1.9s to 2.6s the tree scales to zero while twenty pale motes (`#F5EBD0`) spiral upward. The object is then disposed and its instance ranges reclaimed, keeping the counter at a hard **30** with no frame hitch — all foliage lives in the shared InstancedMeshes, draw calls stay under ~25, shadow map 1024 single directional light, targets 60fps on integrated graphics.

## 6. Finishing details

Island bob ±0.18 units over a 9s cycle with ±0.4° roll; camera auto-rotates at 0.05°/frame after 6s idle and instantly yields to the visitor's drag; polar angle clamped 25°–78°, distance 14–32, no panning, damping 0.08; a CSS vignette (`rgba(20,26,22,0.18)`) and 3% grain over the canvas; first-load of fonts before the intro fades so type never reflows; buttons keyboard-focusable with a visible `#D2601A` focus ring.

**Requirement mapping:** island size/underside → §3 Island; click-to-plant → §5 Plant; recursive randomised 4–6-level branching → §3 Trees; staged 3.9–4.9s growth ending in leaves → §5 Growth; hard cap of 30 with oldest withering first and instanced budget for smoothness → §5 Withering; four season buttons with 2s blend and shifting light temperature → §2 table, §3 Sky/Lights, §5 Season switch; autumn litter piling and winter snow on branches/ground/air → §5 Autumn/Winter; flat-shaded low-poly plus wind sway on branches and leaves → §3 Trees/Leaves/Wind.
