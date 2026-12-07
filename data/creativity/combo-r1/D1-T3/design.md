# Moonlit Lake — Design Spec

## Concept

A quiet, cinematic walk-in moment at the edge of a still alpine lake at night. The scene is one continuous Three.js view (no page scroll): a wooden dock recedes toward the water, pine silhouettes crowd both shores, and a large moon hangs low over the far ridge, laying a shimmering reflection path across the lake. The surprise: when the visitor clicks the water, ripples spread outward *and* briefly bend the moon's reflected column — the lake reacts like an instrument being touched. Fireflies wake up as you move the mouse near the treeline.

The mood is contemplative and slightly mysterious — thinkCaspar David Friedrich painting rendered in real time. Everything loops and drifts; nothing snaps. The whole experience must be alive within 2 seconds of load (fade in from black over 1.5 s).

## Mood, Palette & Typography

- **Sky zenith:** deep ink blue `#060B1A`
- **Sky horizon:** desaturated indigo `#16233F`, warming faintly to steel `#243753` just above the ridge line
- **Water base:** near-black teal `#08151F`; moon-glitter highlights in silver-blue `#BFD4EE` and pure white `#EAF2FF`
- **Moon disc:** pale gold-white `#F4EBD6`, halo glow `#C9D8EF` at low opacity
- **Silhouettes (pines, dock, ridge):** `#05070E` — nearly black with zero detail; they read by shape only
- **Accent (warm, minimal):** one distant cabin window, `#FFB865`, the only warm pixel in frame, 3×4 px on screen at default zoom

**Typography (Google Fonts CDN):**
- Display: *Cormorant Garamond* 300 & 500 italic — title and poem lines
- UI/labels: *JetBrains Mono* 400, letterspaced small caps — hint text and controls

## Scene Composition (1440×900 viewport, fullscreen canvas)

**Camera:** Perspective 42° FOV, positioned at roughly `(0, 2.2, 14)`, looking slightly down toward the water center `(0, 0.4, -30)`. Horizon sits at ~55% screen height. Fog: exponential squared, color `#0B1626`, density tuned so the far shore fades by 70%.

**Sky & stars:** Large inverted sphere with vertical gradient shader (zenith to horizon colors above). ~900 star points on the upper hemisphere via canvas-generated sprite dots; two size classes (1.5 px and 3 px, latter at 8% density), each with an individual sine twinkle (period 2–6 s, random phase, opacity oscillation ±40%). A faint Milky-Way band: a wide strip of ~2000 sub-pixel dim points tilted 30°, brightest above the moon.

**Moon:** Positioned upper-right at screen coords approx. `(1080, 190)`. Disc is a circular plane with soft-edge shader (`#F4EBD6` core, gentle limb darkening), radius ~55 px on screen. Halo: two additive sprite layers — inner glow radius ~120 px at 35% opacity, outer atmospheric scatter ~380 px at 10%. A CSS-free lens element: nothing flashy; keep it painterly. Two slow-drifting translucent cloud planes (fractal-noise canvas textures, `#1B2A47` at 60% opacity) cross the moon every ~90 s, dimming it by ~35% while occluding — subtle, not stormy.

**Terrain:** Three silhouette layers built from extruded/profile shapes, all flat black:
- Far ridge across the lake (z ≈ −120), gentle mountain profile with two peaks; the moon sits just left of its higher peak.
- Mid shoreline (z ≈ −60): dense conifer silhouettes — 40–60 trees, each a stack of 3–5 cones with jittered proportions, heights 4–12 units, clustered so gaps let water show through near center-frame.
- Near bank: dark ground planes on left and right (x < −9 and x > +9) framing the dock, edged with 6–8 oversized foreground pines whose branch tips intrude into frame corners; these get a very slight sway (rotation ±0.3°, period ~7 s).

**Water:** A 400×400 plane at y = 0, custom ShaderMaterial:
- Base color gradient from `#0A1B29` near camera to `#08151F` far.
- Procedural wave normals (3 octaves of sine/noise Gerstner-lite) driving a fake specular from the moon direction — this creates the **moon path**: a vertical column of glitter aligned with the moon's screen x-position, narrowing toward the viewer, with individual sparkles that flicker as normals shift.
- Fresnel brightening toward the horizon so distant water meets sky lightness smoothly.
- Click ripples (see interactions) are passed to the shader as up to 6 uniform ripple centers + ages; each adds a decaying ring displacement to the normals and a faint brightness ring `#BFD4EE`.

**Dock:** Weathered wood pier from bottom-center of frame receding to z ≈ −25, slightly off-axis (angled ~8° left). ~30 planks (boxes with subtle per-plank color jitter within `#0A0D16`, so they read as texture not flat black), two rail posts and pilings. Pilings continue *underwater*: render a dim inverted mirror copy of each piling below y = 0 at 25% opacity, wobbled by the wave shader — this reflection detail sells depth.

**Cabin:** Small silhouette hut on the mid-left shore (x ≈ −38, z ≈ −70): simple gable form with one glowing window rectangle `#FFB865` plus a faint additive glow sprite. Window flickers very slowly (opacity 0.85–1.0, noise-driven, period ~4 s). A thin chimney-smoke wisp: 20 rising translucent sprites drifting right, respawning — optional if perf allows.

**Fireflies:** 60 point sprites in the near treeline zone (x ∈ ±[7,20], y ∈ 0.3–3, z ∈ −5 to 12). Each drifts on a lazy Lissajous path; blink pattern is individual: fade on over 0.4 s, hold 1 s, off over 0.8 s, gap 2–6 s. Color `#D9F2A0` additive.

## Copy (exact, word for word)

- Title (bottom-left, appears at t = 1.5 s after fade-in): **The Lake Remembers the Moon** — Cormorant Garamond 300 italic, 44 px, `#E8EEF9`, with a second line beneath in JetBrains Mono 12 px letterspaced: *A STILL SCENE IN THREE DIMENSIONS*
- Poem line (center-right, fades in at t = 20 s): *"What the water keeps, it keeps in light."* — Cormorant Garamond italic 22 px, opacity 75%
- Controls hint (bottom-right, JetBrains Mono 12 px, `#8FA3C4` at 70%): *DRAG TO LOOK · CLICK THE WATER · M FOR MIST*
- Mist button label (appears when pressed, top-center, fades after 2 s): *MIST ON — OR PRESS M*

## Interactions & Animation Timeline

1. **Load (0–1.5 s):** page is black; canvas fades in from `#000` overlay over 1.5 s ease-out. Title lines rise 12 px and fade in between 1.5–3 s.
2. **Ambient loop (always):** stars twinkle, moon path glitters, clouds drift across the moon on a ~90 s cycle, foreground pines sway, fireflies blink, cabin window flickers, smoke rises. Camera performs an autonomous "breathing" motion: slow dolly forward of 1.5 units over 60 s then back (sine easing), plus ±0.15-unit vertical bob at 45 s period.
3. **Mouse parallax:** pointer position offsets camera look-at by up to ±2° yaw, ±1° pitch, eased with lerp factor ~0.05 — no direct rotation, always smooth.
4. **Drag to look:** click-drag rotates the view within clamped limits (yaw ±25°, pitch −8°…+10°) around a fixed pivot; releasing eases back toward the parallax-controlled default over 3 s rather than snapping.
5. **Click water — ripple:** raycast against the water plane; on hit, spawn a ripple uniform (center, age = 0). The ripple expands at ~6 units/s, ring visibly distorts moon-glitter for its lifetime (~4 s decay), fades out and frees its slot after 8 s. A soft expanding white ring sprite (`#BFD4EE`, opacity 0.35 → 0) tracks it on the surface. Clicking sky or land does nothing.
6. **Mist toggle (M key):** cross-fades two long horizontal fog planes hovering at y ≈ 0.2–1 over the lake (noise-texture strips, `#8FA9CC` at low opacity). Off → on takes 4 s, on → off takes 6 s; while active they drift slowly along z and occlude the dock's far half dreamily.
7. **Shooting star:** every 20–35 s (randomized), a streak — additive line that traverses ~15° of sky in 0.6 s with a fading tail — appears somewhere in the upper-left quadrant, never crossing the moon.

## Finishing Details

- CSS radial-gradient vignette overlay (transparent center → `rgba(2,4,10,0.55)` edges) above canvas, pointer-events none.
- All silhouettes remain pure flat color — no lighting on them; only the water and sky are lit, which keeps the painterly look consistent.
- Renderer: ACESFilmic tone mapping, exposure 1.1, antialias on; cap pixel ratio at 2.
- Cursor changes to a small ring over water (raycast throttled) — reinforces "the lake is touchable."
- Tab-out handling: pause the clock so no animation jump-cuts on return.

This hits the brief directly: an explicitly Three.js, moonlit lakeside at night — moon + reflected path, stars, silhouetted shore, water shader — with layered ambient motion and three crisp interactions that stay within a calm, finished mood.
