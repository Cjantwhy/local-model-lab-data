# Moonwake — A Lakeside on a Moonlit Night

## 1. Concept and interpretation

A single, unbroken night: one lake, one moon, one shore of reeds. The scene behaves like a long-exposure photograph that has started moving. Nothing loads, nothing popups, nothing announces itself — the visitor arrives mid-night at 02:14 and is invited to do almost nothing except turn their head a few degrees and touch the water once.

Two things should stay with them. First, **the moon's road on the water**: not a flat highlight but a long column of broken glitter that breathes, narrows near the horizon and splays toward the viewer. Second, **reciprocity**: every click lands as two or three concentric rings that push outward, wobble the reflected moonlight as they cross it, and fade over six seconds — the lake visibly *answers*. A quiet extra surprise: every ~50 s a thin veil of cloud drifts across the sky, dimming the hills and shrinking the moon's halo for seven seconds before clearing again.

## 2. Mood, palette, typography

Cold, high-contrast, blue-violet to near-black, with one warm accent confined to fireflies only.

| Role | Hex |
|---|---|
| Sky zenith | `#0B0725` |
| Mid sky / fog colour | `#181241` |
| Horizon haze (behind hills) | `#3A2E6E` |
| Hill far / mid / near | `#2C2360` / `#171139` / `#090820` |
| Deep water | `#060B1E` |
| Water body sheen | `#152A54` |
| Moonlight cold white (core) | `#F2F7FF` |
| Moon path glitter / ripple crest | `#B9D2FF` |
| Hill rim light | `#7C86D6` |
| Reed silhouette base → tip | `#05081A` → `#6E7CC0` |
| Firefly core / halo | `#F3FFB0` → `#9FD65A` |

Typography (Google Fonts CDN): **Cormorant Garamond** 300 + 300 italic for the display title and subtitle; **IBM Plex Mono** 400 for all micro-labels and readouts (uppercase, letter-spacing `.28em`–`.34em`, tabular numerals). No other typefaces.

## 3. Composition on a 1440×900 viewport

Full-bleed canvas, `position: fixed; inset: 0`. All overlay panels are non-interactive (`pointer-events: none`) so every click reaches the water.

**Camera.** `fov` 52, near 0.1, far 3000. Camera starts at `(1.5, 1.4, 20)`; OrbitControls target `(-1.0, 2.0, -30)`. Acceptance check the developers must hit: on first frame, **the horizon line sits at ≈ y = 468 px** and **the moon disc centre sits at ≈ (330, 182) px with a ~46 px radius**.

- `minDistance` 14, `maxDistance` 78; `rotateSpeed` 0.45; `zoomSpeed` 0.65; `enablePan` false; damping on, factor 0.055.
- Azimuth clamped to ±0.42 rad (±24°) around the initial heading — keeps the moon upper-left and never lets the camera swing behind the reeds.
- Polar angle clamped to 1.36–1.535 rad, **plus** a hard per-frame clamp raising the camera to `y ≥ 0.85` so it can never dip below the water plane at any zoom level (the polar limit alone still allows sub-water positions at maximum distance).

**Sky.** One `Points` cloud of **1,600 stars** on a sphere of radius 900, upper hemisphere only (y > 0.02), plus a second sparse group of ~600 fainter points clustered along a diagonal Milky-Way band from screen-left-low to right-high. Each star carries size (1–2.4 px) and twinkle phase/speed attributes; brightness = base × (0.62 + 0.38·sin(t·speed + phase)), speeds 0.35–1.4 Hz so no star strobes. A 6%-opacity code-generated noise texture sits over the whole page as animated grain.

**Moon.** A disc mesh at radius ~800 in the upper-left view direction, cold white `#F2F7FF` with mild limb darkening and two faint procedural mare patches (`#CBD8F0`). Behind it an additive sprite of a canvas-drawn radial gradient, ~460 px across. Bloom threshold 0.62 must catch both so the halo blooms naturally.

**Lake.** A 900×900 plane at `y = 0`, 320 segments, custom `ShaderMaterial`. Three layers of detail: (a) fine ripples — sum of four directional sine/gradients plus a hashed micro-noise perturbing the normal; (b) Fresnel blend from deep water `#060B1E` in the down-looking angle to horizon haze `#3A2E6E` at grazing angles, with the reflected ray also analytically sampling an approximate hill band and the moon disc, which is what produces **the shimmering path**: a vertical column beneath the moon's azimuth, half-width 6 units at the horizon widening to ~55 units near the camera, masked by animated streak noise so it breaks into individual glints; (c) ripple displacement from click events (below). No external textures anywhere — every normal is computed in-shader.

**Hills.** Three flat silhouette meshes built as `Shape` outlines from layered sine/noise profiles, placed at z = −260 / −460 / −780, screen heights ≈ 95 px / 155 px / 235 px, colours far→near `#2C2360`, `#171139`, `#090820`. Fog: `FogExp2` colour `#181241`, density tuned so the far layer reads ~2 tones lighter than the near one and fully hazes into the horizon band. Each silhouette carries a 2 px additive rim line along its top edge in `#7C86D6` at 35% opacity — moonlight grazing the ridge.

**Shore.** Reeds: **one InstancedMesh, 240 blades**, each a tapered strip of 8 segments (curved back slightly), placed in an arc from z = +6 to z = +21 across x = −34…+34, denser at the left and right thirds with a gap near screen centre so the moon path stays visible. Per-instance attributes: phase, height 1.6–3.2 units, lean, tint. Vertex shader bends each blade by `sin(t·1.4 + phase + worldX·0.35)` scaled by a global wind value; colour ramps from `#05081A` at the base to `#6E7CC0` at the tip using height and view angle. A second InstancedMesh of **26 cattail heads** (small capsules, `#12112B` with a hint of `#3B2A22`) rides on selected blades. Where blades meet water, small dark elliptical decals (`#04071A`, 45% alpha) ground them.

**Fireflies.** **64 additive point sprites** (canvas radial-gradient texture), core `#F3FFB0`, halo out to transparent `#9FD65A`; on-screen 3–7 px core with an 18–34 px glow, all above bloom threshold so they read as lights, not dots. Volume: x −30…+30, y 0.15…2.6, z +4…+22 — inside the reed band. Drift is three summed sine terms per firefly (different frequencies and phases) plus a slow bob; brightness pulses at 0.2–0.6 Hz with an occasional 1.2 s blackout roughly every 9 s per firefly.

## 4. Overlays — all visible copy, word for word

**Top-right block** (`right: 56px; top: 48px; width: 420px; text-align: right`):
- Kicker (IBM Plex Mono 11px, `#8FA0D8` @70%): `NORTH SHORE · 02:14 AM · CLEAR SKY`
- Title (Cormorant Garamond 300, 66px, line-height .95, `#EAF0FF`, soft text-shadow `0 0 34px rgba(185,210,255,.35)`): `Moonwake`
- Subtitle (Cormorant Garamond 300 italic, 21px, `#A9B7E4`): `The lake keeps everything the moon lends it.`

**Bottom-left** (`left: 56px; bottom: 44px`), a 28 px hairline rule in `#4C5A93` above three mono lines at 11px:
- `DRAG TO TURN — SCROLL TO DRIFT CLOSER` (`#7F8DC0`)
- `CLICK THE WATER AND IT ANSWERS` (`#C9D6FA`)
- `R RESETS THE VIEW` (`#5E6BA0`)

**Bottom-right** (`right: 56px; bottom: 44px`, right-aligned, labels `#6E7CB4`, values `#DCE7FF`, updated ~8×/s):
- `AZ 318.4°` (live camera azimuth)
- `WIND 2.4 KT` (value 0.8–5.6 following the gust curve)
- `RINGS 00` (active ripple count, zero-padded)

**Pre-roll veil**, centre: `PREPARING SHORELINE…` in mono 11px, `#7F8DC0`. **WebGL fallback message**: `This scene needs WebGL.`

## 5. Time, interaction, animation

- **0.0–1.8 s:** page fades up from `#05040F`; veil text disappears at 1.2 s.
- **0.6–2.4 s:** overlay reveal — kicker fades (0.9 s), title fades in with letter-spacing easing `.30em → .12em` and blur `6px → 0` over 1.4 s, subtitle +0.35 s, bottom hints fade at 2.4 s.
- **0–4 s:** reeds grow from zero height, each instance staggered by a hashed delay up to 2.5 s with a 1.2 s ease-out — the shoreline visibly grows as you watch.
- **3–7 s:** fireflies ignite on random delays; before that the lake and hills only.
- **6 s:** one **demonstration ripple** fires automatically ~28 units out along the moon path so the interaction is taught without words.
- **Continuous:** wind value from a slow noise (0.8–5.6 kt) feeding reed amplitude; the moon-path glitter intensity breathes on an 18 s cycle; stars twinkle.
- **Every ~14 s** a gust: wind ramps ×2 over 0.9 s and back over 1.6 s, reeds flatten then recoil, ripple normals shear downwind for 2.5 s. The `WIND` readout follows.
- **Every ~50 s (first at 30 s), the veil:** a soft dark band drifts left-to-right across sky and hills over 7 s; moon halo shrinks to 70%, hill rim light dims to 12%, water glitter loses 30% brightness, then everything recovers.
- **Clicking the lake (requirement 7):** `pointerdown`→`pointerup` within 6 px and 400 ms counts as a click; raycast against an invisible plane at `y = 0`. Ignore hits closer than 3 units to camera or beyond 220. Spawn a ripple: uniform slot from a pool of 10 (oldest reused), storing centre xz, birth time, strength. Lifetime **6 s**; radius grows as `3.0 · age^0.92` units/s; wave profile is two-to-three concentric crests (`sin((d − r)·7)` gated by an exponential falloff of ~1.4); amplitude fades `(1 − age/6)^1.6`; crest colour `#B9D2FF`, with a faint dark trough just inside the leading crest and a 0.35 s bright dot at the epicentre. Rings visibly distort the reflected moon glitter where they intersect it, since ripple normals feed the specular term.
- **Key `R`:** eases the camera back to the opening position over 1.5 s (controls temporarily locked), then restores user control.

## 6. Finishing details

ACES filmic tone mapping, exposure 1.05; EffectComposer = RenderPass → UnrealBloomPass (`strength` 0.92, `radius` 0.78, `threshold` 0.62) → OutputPass; pixel ratio capped at 2. A CSS radial vignette darkens the corners by ~18% so attention stays on the moon and its path. Grain layer shifts position every 100 ms. Composer resizes with the window while water/ripple uniforms stay in world units, so the composition — moon upper-left, horizon mid-frame, reeds bottom-left and bottom-right — holds at any aspect near 16:10.

## 7. Requirements coverage

1 Night sky: 1,600 twinkling stars, full moon at ≈(330, 182) px with bloomed halo.
2 Lake: custom ShaderMaterial fills the lower ~48% of frame; fine procedural ripples plus an analytic, noise-broken moonlight path beneath the moon.
3 Hills: three fog-separated silhouette layers (`FogExp2`) in graduated blue-violets.
4 Shore: 240 reeds in one InstancedMesh (+26 cattails) swaying on a shared wind curve.
5 Fireflies: 64 additive warm yellow-green drifting lights inside the reed volume, bloomed.
6 Camera: low shoreline start facing the moon; OrbitControls azimuth-limited and hard-clamped to `y ≥ 0.85`.
7 Ripples: click spawns expanding multi-crest rings from a pool of ten, distorting reflected glitter.
8 Glow: UnrealBloomPass on moon disc, halo, fireflies and ripple crests against the blue-violet / cold-white / warm-yellow palette.
