# Still Water — a moonlit lakeside in Three.js

## 1. Concept

One person stands at the landward end of an old wooden jetty, looking out over a lake that is too cold to have any opinions about them. Nothing is asked of them. The scene is built as **a single locked-off observation**: a wide 55° lens, low eye height, the deck leading the eye into frame, reeds framing both bottom corners like curtains, and one enormous moon sitting in the upper-left third over a black tree line.

The surprise is *scale of response*: everything here reacts to you, but nothing hurries. Touching the water opens a ring that travels 19 metres outward before it dies — you can watch it carry the moon's reflection apart and reassemble it. And at 45 seconds, without any prompt, a single warm window lights up on the far shore: someone else is awake out there too. The loneliness is never stated; it is only witnessed.

## 2. Mood, palette, typography

Cool, desaturated, blue-shifted black. Warmth exists only as two tiny apertures (the lantern you may light, the window that lights itself).

| Role | Hex |
|---|---|
| Sky zenith / mid / horizon glow | `#040a16` / `#0a1a2e` / `#173350` |
| Star + moon core | `#dce8fa` / `#fdfbf3` |
| Moon halo, glitter path | `#cfe0f5` / `#b9d3ee` |
| Water deep / shallow / rim-light foam | `#050c18` / `#0a1c2c` / `#4e6f92` |
| Reeds body / reed rim | `#07121a` / `#55748f` |
| Jetty wood shadow / lit plank | `#1b232c` / `#333d48` |
| Mist | `#8aa8c8` (alpha ≤ 0.09) |
| Warm accents: lantern flame, window | `#ffb96b`, `#ffcf9a` |
| UI text primary / secondary / hairline | `#dce7f3` / `#7b93ab` / `#1c2b3d` |

Fog: exponential squared, colour `#060d19`, density `0.0058` — the far hills should be only 40% present.
Type: **Cormorant Garamond** (300 italic) for title and captions; **Inter** (300/500, uppercase, tracking `0.28em`) for all UI. Both from Google Fonts.

## 3. Scene composition

Units are metres, water surface at `y = 0`. Camera `PerspectiveCamera(55, aspect, 0.1, 900)` at **`(-2.2, 1.70, 8.6)`**, looking at `(-2.6, 0.75, -30)`.

**Objects, back to front:**

- **Sky dome**: inverted sphere, radius `480`, vertical-gradient shader (horizon glow concentrated within 9° of the horizon line). `fog: false`, depth write off, render order `-1`.
- **Milky Way**: procedurally drawn 512×256 canvas texture — soft grey noise blobs along a diagonal band, blurred; additive plane on a sphere segment radius `470`, tilted 62°, crossing the **upper-right** sky so it contrasts with the moon. Opacity `0.35`.
- **Stars**: 2,200 `Points` at radius `460`, no fog. Per-point attributes: size `0.6–2.2 px` (attenuation off), phase. Alpha oscillates between `0.35` and `1.0` over random periods 3–9 s. Colour jittered from `#dce8fa` to `#9fc4f0`; four points get a faint cross-flare sprite.
- **Moon**: `CircleGeometry(11)` at **`(-70, 52, -240)`**, always facing camera; canvas-generated texture with soft limb darkening and three low-contrast craters near the lower-left limb. Material unlit, tone-mapped off, `fog:false`. Halo = two additive sprites (radius 34 at opacity `0.16`, radius 78 at opacity `0.05`) plus bloom doing the rest.
- **Far shore**: three overlapping silhouette ridges built from extruded 2D curves at `z = -165, -180, -200`, heights `9–19 m`, flat colour `#030a14` (farthest lightest by 10%), topped with a spiky tree-line drawn into the curve. One **window**: 0.9 × 0.6 m emissive plane at `(-24, 5.5, -168)`, colour `#ffcf9a`, opacity `0` until t=45 s.
- **Water**: see §4.
- **Jetty**: deck from `z = +9.0` to `z = -3.4`, width `1.8 m`, centred `x = -2.2`, top at `y = 0.42`. 34 planks `1.8 × 0.30 × 0.06` with 0.05 m gaps, each given ±0.4° random roll and a procedural wood canvas texture (`#1b232c` base, grain lines to `#333d48`). Four posts `0.18² × 1.9 m` at both ends; two cross-braces under the deck visible in reflection.
- **Lantern**: on a `1.2 m` iron hook at the nearest post, `x = -3.05, y = 1.05, z = 7.6`. Brass body `#4a4030`, glass pane unlit initially. Contains an additive flame sprite (`0.28 × 0.40 m`), a `PointLight(#ffb96b, 0 → 3.2, distance 22)` and a faint emissive halo sprite.
- **Rowboat**: 4.6 m skiff at `(1.4, 0, -9.5)`, yaw `+18°`. Built from a lathe-ish hull of curved segments, colour `#171d26` with a moon-rim edge in `#3d5772`; two thwarts, one stowed oar. Bobbing: heave ±0.03 m (period 6.4 s), roll ±1.8°, yaw drift ±0.6° (period 41 s). Tethered by a catenary rope `TubeGeometry` from the jetty's far post to its bow, sagging 0.22 m.
- **Reeds**: two clusters only — right cluster `x ∈ [1.8, 7]`, `z ∈ [-2, 10]`; left cluster `x ∈ [-9, -3.5]`, `z ∈ [4, 12]`. Keep `x ∈ [-1.2, 1.2]` empty so nothing crosses the moon-glitter column. 780 instanced bent-blade quads (heights 1.6–2.4 m), plus 40 cattails (capsule heads `#241b16`). Vertex-shader sway: bend proportional to height², driven by two sine waves (periods 5.3 s and 11 s) with per-instance phase offset; gust envelope raises amplitude ±40% over ~7 s intervals. Plus 9 lily pads near the left cluster: flat ellipses `0.32 m` radius at `y = 0.01`, colour `#0c2a2e`, faint rim in `#2f5866`.
- **Mist**: three additive horizontal planes at `y = 0.25, 0.55, 0.95`, each `120 × 70 m` with a soft radial canvas alpha, drifting along ±x at 0.35 / 0.22 / 0.14 m·s⁻¹, opacity `0.05–0.08`.
- **Fireflies**: 16 sprites near the reed bases, colour `#c9e07a`, radius pulse 0.06→0.13 m on random 2–5 s cycles, drifting in slow Lissajous paths within a 4 × 6 × 1.5 m box, alpha ≤ 0.8. They appear from t=8 s with a 4 s fade-in.
- **Drifting leaf**: one 0.14 m dark shape on the surface, crossing left→right in front of the camera over 70 s, then looping from off-frame.

## 4. Water (the centrepiece)

`Reflector` from `three/addons/objects/Reflector.js`, 600 × 600 plane rotated −90°, texture `1024²`, driven by a **custom shader** with uniforms:

- `tDiffuse` sampled at projected UV offset by perturbed normal × `0.05`.
- Fresnel (exponent 3) mixed against deep colour `#050c18`; **minimum reflection mix 0.42** so stars and the moon stay readable on still water at grazing angles.
- Normal perturbation from two scrolling procedural noise textures (`256²`, speeds `(0.011, 0.007)` and `(-0.008, 0.013)`) — amplitude small enough that the reflection stays "still", not choppy.
- Blinn specular toward `moonDir` with exponent 420, colour `#b9d3ee`, producing a broken glitter column running from the horizon down past the jetty end.
- **Interactive ripples**: `uniform vec4 uRipples[8]` = `(centerX, centerZ, startTime, strength)`. Ring wave: `sin((r - 2.4·age) · 3.2) · exp(-|r - 2.4·age| · 1.6) · exp(-age · 0.55)`, amplitude `0.045 m`; a ring is discarded after 8 s or when strength ≤ 0 (pool-recycled newest-first). Ripples feed both the fragment normal and a slight vertex displacement so the reflected moon visibly tears and heals.
- Hover affordance: raycast against an invisible plane at `y = 0`; a soft additive circle (`radius 0.5 m`, colour `#9fc4f0`, opacity `0.13`) follows the cursor on water only, fading in over 200 ms and out over 400 ms. Cursor becomes `pointer` when it hits water or the lantern.

Renderer: antialias, `ACESFilmicToneMapping`, exposure `1.05`, pixel ratio capped at 2; `EffectComposer` + `UnrealBloomPass(strength 0.72, radius 0.55, threshold 0.62)`.

## 5. Overlay (1440 × 900) and copy

- **Veil**: full-screen `#050a12`, centred Cormorant Garamond italic 30px, colour `#8ba2bb`: **`the lake is still`**. Fades out at t=1.4 s over 1.2 s; removed from DOM at 3 s regardless of load state.
- **Title block**, top-left at `56 / 48 px`: `Still Water` — Cormorant Garamond italic 300, 72px, `#dce7f3`. Beneath it, Inter 500, 11px, tracking 0.28em, `#7b93ab`: **`A LAKESIDE AT MOONRISE`**. Enters at t=1.6 s: opacity + 14 px rise over 1.4 s; settles to opacity `0.62`.
- **Hints**, bottom-left, Inter 300 12px, line-height 22px, colour `#7b93ab`, each preceded by a 6 px hairline dash:
  - `Drag to look around`
  - `Click the water for ripples`
  - `Click the lantern on the post` — swaps to **`Click again to put out the lantern`** while lit.
- **Readout**, bottom-right, right-aligned Inter 300 11px tracking 0.24em, rows separated by `#1c2b3d` hairlines:
  - `LAKE VELEN · NORTH SHORE` (colour `#9fb6cc`)
  - `WIND  0.6 KT` / `AIR  11°C`
  - `MOON  WAXING GIBBOUS · 82%`
  - Button below: **`SOUND OFF`** ↔ **`SOUND ON`**, hairline border, hover fills text to `#dce7f3` and tracking to 0.34em over 250 ms. Keyboard focus ring `1px #4e6f92`, offset 4 px.
- **Captions**, centred, bottom `108 px`, Cormorant Garamond italic 27px, colour `#c6d7ea`, fade in/out 2.4 s each:
  - t=16–30 s — `Nothing happens here for hours.`
  - t=47–62 s — `Someone else is awake.`
  - t=150–168 s — `The night is longer than it looks.`

## 6. Interaction map

- **Drag** (pointer down/move): yaw ±18°, pitch −6°…+9°, damped at 0.08 per frame; releases glide back toward centre at 30% strength only, so the visitor's chosen angle persists while they hold, then relaxes slowly.
- **Cursor parallax** when not dragging: camera position ±0.12 m and yaw ±2.5° following pointer, damped — keeps the frame alive without letting anyone fly it away from the composition.
- **Wheel**: dolly along the jetty axis, clamped `0–3.4 m` forward (and −0.8 m back), easing over 600 ms; slowly reveals more of the boat's reflection.
- **Click on water**: pushes a ripple into the pool; three simultaneous clicks produce overlapping rings that interfere. If sound is on, each ring plays a soft sine "plink" (`520 Hz` → detuned pair, exponential decay 1.4 s) with pitch jittered ±8%.
- **Click lantern**: `PointLight` and flame ramp from 0 to full over **3 s** (ease-in), warm bounce added to reed rims via a second low-intensity point light; water gains a moving amber shimmer because the reflection now includes it. Click again: fade out over 2 s. Key `L` mirrors this.
- **Sound toggle**: WebAudio only, no files — two detuned triangle oscillators at 58/58.4 Hz plus brown noise through a 380 Hz lowpass with an 11 s LFO on cutoff; master gain ramps in over 2 s, out over 1.5 s. Off by default; key `S` mirrors the button.
- **Idle**: after 22 s without input the camera gains a slow autonomous sway (period 37 s, ±0.9° yaw) and reeds' gust amplitude rises slightly — the lake keeps living even when you stop touching it.

## 7. Timeline of change over time

| t | Event |
|---|---|
| 0–1.4 s | Veil holds; veil text fades out by 2.6 s |
| 1.6 s | Title, hints and readout fade in (staggered 0.25 s) |
| 8 s | Fireflies fade in over 4 s |
| 10–38 s | A thin cloud wisp crosses the moon; opacity peaks at t=24 s to `0.3` |
| 16 / 47 / 150 s | Captions A, B, C |
| 45 s | Far-shore window fades in over 6 s, then flickers ±12% brightness at ~0.7 Hz indefinitely |
| every 3–9 s | Random quiet fish-rise: three concentric auto-ripples at a point beyond `z = -40` |

Everything resolves inside ~3 minutes and then simply continues; no animation loops longer than the visitor's session, nothing pends indefinitely off-screen.

## 8. Finishing details

- The moon disc is deliberately oversized (≈2.6° across) — slightly wrong, memorably so.
- Reflection of the jetty posts wobbles more than the water looks like it should: the perturbation amplitude is raised inside a 3 m radius around each post.
- Reeds closest to camera are rendered with only their silhouette and rim, never interior detail, keeping foreground mush soft.
- A single grain/vignette pass (`opacity 0.05`, `1280×720` static noise texture, screen blend) keeps the blacks from banding on gradients.
- If `prefers-reduced-motion: reduce`: camera sway and parallax off, water amplitude halved, cloud wisp skipped — timings of all captions unchanged.
- Resize handler updates composer and reflection render targets; layout is anchored in px so 1440 × 900 stays pixel-exact.

## 9. Requirement check

Night sky (gradient dome, Milky Way band, 2,200 twinkling stars) ✓ · moon (textured disc, halo, bloom, cloud wisp, real reflection) ✓ · reflections on water (planar reflector + Fresnel + glitter column + interactive ripples that tear and heal it) ✓ · plants along the shore (two reed clusters with sway, cattails, lily pads, distant grass ridges) ✓ · interaction (drag look, parallax, wheel dolly, click-to-ripple water, lighting the lantern, sound toggle, hover affordances, idle behaviour) ✓ — all text English, no external media files.
