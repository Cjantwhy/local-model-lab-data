# SKYLOAM — an island you keep planting on

## 1. Concept

A single floating grass island drifts in warm empty sky. The visitor clicks it, and a tree grows there in stages — trunk first, then limb by limb, then leaves unfolding — over four seconds of visible time. Nothing else competes for attention: no menus, no scroll, no text over the horizon except a small paper HUD.

The surprise is *scale of consequence*: at 30 trees the island becomes crowded and beautiful, and the 31st click quietly kills something you already loved — the oldest tree browns, droops, and comes apart into shards before a new one rises in its place. Then the four season tiles rewrite the whole world in two seconds: light temperature, canopy density, falling leaves or settling snow. Visitors will stay to see autumn let go, and winter's bare silhouettes against cool light.

## 2. Mood, palette, type

Mood: low-poly storybook naturalism — faceted flat-shaded geometry, soft fog, long shadows, editorial typography like a field-station label card.

**Structural colors (constant):** bark base `#4E3524`, bark mid `#6B4A2F`, bark tips `#8B6141`; cliff soil `#4C3626`; upper rock `#6B6257`; deep rock `#3E3A38`; satellite stones `#7D7469`.

**Per-season table (all lerped during transitions):**

| | Spring | Summer | Autumn | Winter |
|---|---|---|---|---|
| Sky gradient top / bottom | `#A9D8EE` / `#EAF4EF` | `#5FB2E8` / `#CFEBFA` | `#8FB3CC` / `#F5D6A8` | `#9FB6CC` / `#EDF3F7` |
| Fog | `#DCEBE6` | `#CFE7F3` | `#EFD9BB` | `#DFE8EF` |
| Sun color / intensity | `#FFF1DC` / 1.25 | `#FFF8E6` / 1.45 | `#FFC078` / 1.15 | `#CFE1FA` / 0.85 |
| Sun elevation / azimuth | 50° / −35° | 62° / −10° | 34° / +15° | 22° / +28° |
| Hemi sky / ground | `#CDE7F5` / `#6E8B4B` | `#BFE1F7` / `#3F6B32` | `#EBD2B4` / `#6B5A2E` | `#DCE8F4` / `#9AA7AE` |
| Grass albedo | `#79BE52` | `#4E9C3A` | `#9FA64C` | `#E6EEF4` (snow) |
| Leaf palettes A/B/C (+rare D) | `#A6DC6C` `#7FC554` `#5FA845` | `#3E8F3C` `#2E7A34` `#1F5D2B` | `#E2703A` `#E8A93C` `#F0CE4E`, D `#B9432B` 15% | none (leaf scale 0) |
| Blossom tint / opacity | `#F7AEC6` + `#FFDCE6`, 1.0 | — , 0 | —, 0 | —, 0 |
| UI accent | `#F7AEC6` | `#4E9C3A` | `#E8853C` | `#CFE1FA` |

Leaf density factor per season: spring **0.55**, summer **1.0**, autumn **1.0**, winter **0.0**.

**HUD colors:** paper `#FCF8F0`, ink `#17231D`, muted ink `rgba(23,35,29,.62)`, hairline `rgba(23,35,29,.14)`.

**Typography (Google Fonts):** display **Fraunces** 700 and 400 italic; interface **IBM Plex Mono** 400/500, uppercase with letter-spacing `.08em–.26em` for labels, tabular figures for numbers.

## 3. Composition (1440 × 900)

**Canvas layer:** WebGL canvas fills the viewport; CSS sky gradient behind it, scene fog matched to table values. Overlays: a vignette (`radial-gradient`, transparent center → `rgba(16,30,26,.28)` corners) and an inline-SVG turbulence grain at opacity `.045`. Both non-interactive.

**Title card:** left 36, top 32; paper panel, radius 14, padding 18/22, shadow `0 10px 24px rgba(20,40,50,.18)`.
**Counter card:** right 36, top 32, width 214. Label mono 10.5px/.22em; value mono 500 34px tabular with `/ 30` at 16px muted; reserved 16px status line below so nothing jumps.
**Season readout:** right 36, bottom 44, width 260, right-aligned — season name in Fraunces italic 26px, one-line description in mono 12px.
**Legend chips:** left 36, bottom 48; two rounded paper pills (radius 8, padding 6/10, `rgba(252,248,240,.72)`), each line mono 11px/.08em.
**Season rail:** centered horizontally, bottom 36. Paper card, radius 18, padding 12 → total **612 × 80**; four tiles **138 × 56**, gap 12; each tile has a 9px dot in its accent color and label mono 500 13px/.14em. Active = full paper opacity, 2px ink border; inactive = `rgba(252,248,240,.7)` + hairline. Hover lifts −2px over 160ms; press scales to `.98`.

**Island (world units):** grass top disc radius **10**, 64 segments × 4 rings, dome +0.55 at centre, vertex noise ±0.22, flat-shaded, named `islandTop` (the only clickable surface). Cliff soil skirt from the rim down to y = −1.9 with jagged radius ±0.7. Rock core tapering from y = −1.9 to a point at y = **−8.2**, 18 radial segments, noise displacement up to 1.6, vertex colors darkening with depth → faceted crystal underside. Three protruding rock slabs for silhouette; four dangling roots (tapered tubes) that sway ±0.03 rad. 240 instanced grass tufts (height .18–.42, sparser near the rim), 7 low-poly stones on top. Three satellite rocks orbiting slowly at radii 13–17, sizes 0.8–2.2, individual bob periods 7s / 9.5s / 11s.

**Camera:** FOV 42, target `(0, 1.6, 0)`, spherical default distance **30**, polar 58°, azimuth 25°. Clamp distance 18–52, elevation −5° to 76°. Drag = orbit with damping `.9`; wheel = zoom; after 10s idle the camera auto-orbits at 2.2°/s and stops instantly on input.

## 4. Tree generator (recursive branching)

Per tree, seed-random: level count **L ∈ {4,5,6}**; silhouette archetype — broad 45% / conical 30% / weeping 25% (weeping bends limbs downward after level 2); trunk height 1.9–3.4; base radius .16–.24; child count at level 0 = 3–5; retention `r ∈ [.45,.72]` controlling how fast branches thin out (`children(k+1) = max(1, round(children(k)·r))`, jittered); length ratio .70–.83 per level; radius ratio .60–.72; minimum tip radius .02. **Branch spread angle 22°–40°** with ±10° per-child jitter, upward bias pulling children toward vertical by 12–30%, children distributed at golden angle 137.5° + a per-tree twist offset. Segment budget capped at **190**; leaves only on terminal segments (plus second-to-terminal with 30% chance), max **70 clusters**, each an icosahedron radius .28–.5 scaled `(1, .7, 1)` and randomly rotated, colour sampled from that season's leaf palette using a per-cluster random value; ~9% of spring clusters instead render blossom `#F7AEC6`/`#FFDCE6`.

Each tree owns two InstancedMeshes: branches (unit cylinder, radialSegments 6, open-ended) and leaves. Instance matrices are written only while that tree is growing or season-blending; at rest the GPU-only sway shader does the work → ~2 draw calls per tree, ≈95k triangles total with 30 trees, comfortably 60 fps.

**Growth staging (T = random 3.4–4.6 s):**
1. Trunk extends 0 → **0.30 T**, easeOutCubic on length and radius.
2. Levels 1…L−1: level *k* starts at `0.24T + (k−1)·w` where `w = 0.50T/(L−1)`; within a level, segments stagger left-to-right across up to `0.35w`, each extending over `min(0.55 s, 1.2 w)`.
3. Leaves begin at **0.76 T**, scale 0 → full with a back-out overshoot (1 → 1.08 → 1) over 0.42 s, stagger window scaled so the last leaf is fully open exactly at **T** (±0.1 s). Consecutive stages overlap by ~35% so motion never stalls, but trunk-alone is visible for the first third of growth.

## 5. Copy (verbatim)

Title card — eyebrow: `ISLAND N° 07 · DRIFTING ARBORETUM`; title: `Skyloam`; tagline: `Plant a tree. Wait for the season.`
Counter label: `TREES ON THE ISLAND`; value: `12 / 30`. Status line (transient): `withering the oldest tree…`, and during a gust: `a gust crosses the island`.
Legend lines: `DRAG TO ORBIT · SCROLL TO ZOOM` and `CLICK GRASS TO PLANT · KEYS 1–4 SEASON · R RESET VIEW`.
Buttons: `Spring`, `Summer`, `Autumn`, `Winter`. Season readout name + description: Spring — `blossom and first green`; Summer — `deep shade, full canopy`; Autumn — `the island lets go`; Winter — `quiet under the snow`.

## 6. Interaction & time

**Load (0 → ~4 s):** paper veil fades out over 600 ms from t = 0.3 s once the first frame renders; camera dollies 44 → 30 while orbiting 12° over 2.6 s (easeOutQuad); HUD cards fade/slide up, rail tiles stagger in with 60 ms delays; three starter trees auto-plant at t = 1.0 / 1.8 / 2.7 s to demo the growth stages; season starts on **Spring**. The legend's second line carries a pulsing amber underline for 8 s or until the first click — no separate modal, so nothing interrupts planting.

**Hover:** raycast against `islandTop` only. A white ring (radius .45, tube .04) plus faint disc sits flat on the surface at the hit point, pulsing on a 1.6 s cycle; it hides while dragging or when the pointer is over sky/rock; canvas cursor is `crosshair`.

**Click to plant:** accepted only if pointer travelled < 5 px and held < 350 ms (so orbiting never plants). Hit radius clamped to ≤ 9.2 from centre, nudged up to 0.8 units away from any trunk within 0.9 units. Effects: soil puff of 14 dark shards (`#5A4230`) with gravity fading over 800 ms; ripple ring expanding .3 → 2.4 over 700 ms while fading; counter pops to 1.12× and back in 260 ms; growth begins per §4.

**Withering:** at 30 trees, a click starts the oldest tree's wither instead of growing immediately: 1.4 s desaturation toward `#8A7B62` plus droop (scale Y → .92, limb rotation +8°), then 0.9 s crumble — branches thin to 40% radius and 30 shards peel upward and fade; the mesh is removed at t = **2.3 s** and any queued planting begins immediately. Extra clicks during the wither are ignored except for one pending slot, which shows as a slow-pulsing ghost ring at its location. The status line appears throughout; counter value turns `#E8853C` while at capacity.

**Season switch (2000 ms exactly, easeInOutSine):** sun colour/intensity/elevation/azimuth, hemisphere colours, fog and background gradient lerp per table; every leaf cluster's target scale lerps to the new density factor with its own 0–15% random delay so the canopy appears to breathe rather than blink; instance colors lerp between palettes over the same window; blossoms fade in spring only. In winter, snow caps (flattened instanced cylinders offset upward along each segment above level 1) scale 0 → 1 staggered crown-first over the first 2.2 s, grass and tuft albedos lerp to `#E6EEF4`/white with 40 small mounds rising around stones and tufts, and existing autumn litter lerps to snow-white and stays. In autumn, a shared InstancedMesh (pool 700) emits leaves from random clusters at `6 + 0.3 × treesPerSecond`, capped at 14/s, falling at 1.4 u/s with sinusoidal sway ±0.35 and spin; each lands on one of twelve precomputed drift spots in a ring 0.8–2.6 units from its source tree, stacking up to .18 high, appending to a litter pool capped at 900 instances. Leaving autumn fades litter out over the blend (buried under snow in winter). Snowfall: 1400 points with a code-generated radial-gradient sprite, in a 26 × 18 × 26 box, falling .9–1.8 u/s with wind drift, recycled at y = −8; the system fades in over the first 600 ms of winter and out over its last 600 ms. The season description cross-fades (out by 300 ms, in from 900 ms).

**Wind:** a vertex-shader sway offsets instances horizontally by `sin(t·speed + phase) · amp · h²`, where h is normalized height above the island surface; amp = .05 for branches, .12 extra flutter at 3.5 rad/s for leaves, .09 for grass tufts, per-tree speed 0.7–1.1 rad/s. A gust fires first at t = 18 s then every 26–55 s: sway multiplier ramps to **3.2×** and back over 4.5 s, autumn leaf emission triples during it, four low-poly birds (spring/summer opacity 1, autumn .5, winter 0) circle twice through the crown, and the gust status line shows for 3 s. Every 12 s a pebble breaks off the island underside, tumbles and fades over 6 s.

## 7. Requirement coverage

1 — `islandTop` + cliff + faceted rock core: 20 units across (§3). 2 — click-to-plant raycast on grass only (§6). 3 — recursive generator with randomized spread 22–40°, L = 4/5/6, retention-controlled thinning, three silhouette archetypes (§4). 4 — staged trunk → levels → leaves over 3.4–4.6 s (§4). 5 — hard cap 30; oldest withers in 2.3 s before replanting; instanced geometry and on-demand matrix updates keep 30 trees smooth (§4, §6). 6 — four tiles, exact 2000 ms blend of leaf color/density, blossoms only in spring, bare winter; sun colour, intensity and elevation shift with the season table. 7 — autumn litter piles under trees, snow caps on branches, white ground, falling snow (§6). 8 — flat shading throughout, dual-amplitude shader sway plus periodic gusts affecting every plant and grass tuft (§6).

## 8. Finishing details

Capped `pixelRatio` at 2; antialiasing on; single shadow-casting directional light with a tight 14-unit ortho box and 2048² map so winter's low sun casts long branch shadows across the snow; fog hides the underside seam; hover ring doubles as feedback for invalid clicks by staying hidden over rock; `prefers-reduced-motion` reduces sway to 35%, disables auto-orbit, and fixes growth at 3.4 s; keys **1–4** switch season and **R** resets the camera with a 600 ms eased tween.
