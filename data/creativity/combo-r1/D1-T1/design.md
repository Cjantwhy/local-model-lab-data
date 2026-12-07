# Still Water, Restless Light
### Design spec — Three.js moonlit lake, 1440×900 desktop

---

## 1. Concept

A nocturne in three movements: sky, hills, water. The visitor stands ankle-deep at the north shore of a cold mountain lake at three in the morning, looking up-lake toward a full moon that sits low enough to lay a road of light across the surface.

The scene is calm but *not* idle — wind crosses the reeds in gusts, fireflies blink on their own private rhythms, and the water carries fine chop toward the shore. The surprise: **the lake remembers.** Every click sends a real expanding ring that visibly bends and shatters the moon's reflected column, then slowly irons itself out over ~15 seconds. And if you press **F**, all 64 fireflies abandon their individual timing and pulse in unison once — one heartbeat made of sixty-four small lights — before desynchronizing again over twelve seconds. That is the moment people screenshot.

---

## 2. Mood, palette, typography

Cold silver on deep blue-violet, punctured by one warm note.

| Role | Hex |
|---|---|
| Zenith sky | `#07061E` |
| Mid sky | `#14103A` |
| Horizon haze / fog color | `#1B1546` |
| Milky Way band (faint) | `#6F79C9` at 8% |
| Hill — far ridge | `#2A2660` |
| Hill — mid ridge | `#191541` |
| Hill / shore — near | `#0D0B26` |
| Water deep | `#070C22` |
| Water chop tone | `#1E2A55` |
| Moon core (cold white) | `#FFFFFF` → limb `#DCE6FF` |
| Moon path & glints | `#CFDBFF`, sparkles `#F2F6FF` |
| Firefly core / halo | `#E8FF7A` / `#B4E83C`; 8 of them amber `#FFD166` |
| Distant cabin window (amber) | `#FFB85C` |

**Typography:** *Cormorant Garamond* (Google Fonts, weight 300 + italic) for all poetic copy; *IBM Plex Mono* (400/500) for eyebrow text, labels and readouts. Overlays are pure DOM above the canvas — never competing with the moon in the upper left.

---

## 3. Composition

Camera: FOV 42°, near 0.5, far 2000, initial position `(2.5, 1.35, 9)`, looking up-lake and slightly left. **Horizon sits at y ≈ 456px** (lake fills the lower half), moon center lands at **(296, 158)** with a disc diameter of ~74px.

- **Sky dome:** inverted sphere r=1000, vertical gradient shader through the palette above. A radial cold halo (`#8EA6FF`, 22° falloff) blooms around the moon's azimuth. Milky Way band: fbm-noise stripe tilted 30°, opacity 0.08, brightest in the upper-right quadrant so it balances the moon.
- **Stars:** `THREE.Points`, **2,400** stars on a shell of radius 700–900, upper hemisphere only, density fading to zero below 8° elevation. The 60 brightest get an additive CanvasTexture glow sprite generated in code (radial gradient).
- **Moon:** billboarded disc, r=37px world-equivalent, with shader limb darkening and three soft procedural mare blotches; wrapped by a `CircleGeometry` corona sprite ~5× its diameter. Cloud veil: one horizontal fbm-noise plane at z = −260 crossing in front of the moon (see §5).
- **Hills:** three silhouette ridges — ribbons whose top edge is an fbm curve spanning ±400 units, extending below water — at z = −150 / −95 / −58, rising to y ≈ 300 / 200 / 110 world units. `scene.fog = Fog(#1B1546, 40, 320)` so the far ridge nearly dissolves into horizon haze while the near one reads as crisp black-violet. Five tiny amber window lights (flickering ±8% brightness over 7 s) sit on the mid ridge.
- **Shore:** dark displaced wedge occupying the bottom-left ~10% of frame (`#0B0A1E`) with a faint cold rim, so reeds stand on something and never float.
- **Reeds:** two `InstancedMesh`es — **320 blades** (tapered curved blade, height 2.2–3.6 units) plus **70 cattail spikes**. Clusters from z = +4 to +9, x −18 to +18, dense at frame edges and deliberately thin in the center so the moon's column stays visible.
- **Fireflies:** `THREE.Points`, **64** lights confined among the reeds (x ±14, y 0.3–2.6, z +2 to +10), additive, size-attenuated.

---

## 4. Water

Use `Water` from `three/addons/objects/Water.js`. Because no external textures are allowed, generate the tileable normal map **in code**: value-noise fbm (4 octaves) baked into a 256² `DataTexture` with normals encoded to RGB. Set reflection texture 1024², distortionScale 2.6, alpha 0.85, sun color `#CFDBFF`.

Inject two terms via `onBeforeCompile`:

1. **Moon path.** Compute the view's mirror direction against the moon and take the angular distance to it; multiply by animated glitter (hash sparkle modulated by the normal map) and a vertical falloff so it dissolves near the horizon. Result: a shimmering column ~5% of frame width at the horizon, widening to ~28% at the bottom edge, axis passing beneath the moon's screen x.
2. **Click ripples.** Uniform `vec4 uRipples[8]` = (x, z, startTime, amplitude). For each source: wavefront radius `R = 6.5 × elapsed`, a Gaussian envelope of width 1.2 around `|r − R|` modulated by three radial sine cycles; added to the surface normal and as cold-white glint on the crest. Main swell fades over **9 s**, residual capillary wake continues to **16 s**.

---

## 5. Interaction, animation, timeline

**Camera / OrbitControls (Req 6).** Target fixed at `(−4, 0.6, −6)`, pan disabled, `minPolarAngle 1.30 rad`, `maxPolarAngle 1.50 rad` (≈74°–86°), azimuth clamped to ±0.5 rad of the opening view, distance clamped 9–26 with damping 0.06. Because the target sits *above* water and polar angle never passes 90°, camera y stays ≥ 1.2 mathematically; additionally clamp `camera.position.y = max(camera.position.y, 1.2)` in the loop as belt-and-braces. Dragging looks around; scrolling leans in over the ripples.

**Click the lake (Req 7).** Raycast to the water plane; on hit, spawn a ripple into the oldest slot, draw a hairline SVG ring at the cursor that expands to 90px and fades in **700 ms**, increment the RIPPLES readout (`+1 STROKE` tick). Any firefly within 6 world units gets an outward impulse (exponential decay) and dims 40% for 0.9 s, then resumes — the flock flinches away from your fingertip. Clicking within 40px of the moon instead swells its corona to full and decays over **1.6 s**.

**Reed sway (Req 4).** Vertex-shader displacement ∝ `(localY/height)²`, amplitude 0.35 units: two summed sine waves plus a spatial phase from instance world x/z. Wind gusts fire every 9–16 s and *travel* left→right across the field over ~3.5 s, scaling water chop ×1.6 and nudging firefly drift speed for their duration.

**Star twinkle (Req 1).** Per-star phase and frequency; brightness oscillates smoothly between 0.55 and 1.0, with stars lower in the sky twinkling more strongly than high ones — atmospheric truth as visual texture.

**Fireflies (Req 5).** Each has a Lissajous drift path and its own pulse period of 2.6–5.5 s with a fast-rise / slow-fall flash curve plus occasional 0.8 s blackout. **Synchrony (`[F]`, or automatically once at 1:50, then every 90 s):** all 64 rise to full over 300 ms, hold 2.5 s as one field of light, then desynchronize back into their private rhythms over 12 s.

**Opening sequence.**
- 0.0–1.4 s: `#05040F` overlay with centered mono line **"CALIBRATING MOONLIGHT…"**; hairline progress fills left-to-right. Overlay fades out by **2.6 s**, horizon glow arriving first, then hills, then reeds.
- 3.0 s: bottom-left masthead fades up (14 px rise, 900 ms).
- 7.5 s: centered serif prompt fades in at y ≈ 840: **"Touch the water and it will remember."** It stays until the first successful lake click, then fades over 600 ms and never returns.

**Slow arc (all looping).** Moon drifts up-left ~0.6° per minute so the reflected column migrates imperceptibly; a breath of cloud crosses in front of the moon every ~80 s for ~14 s, dimming it 35% and widening its corona; nothing else ever repeats identically.

---

## 6. Overlay layout & copy (word for word)

**Bottom-left block**, left: 56px, sitting on y ≈ 700–846:
- eyebrow, mono 11px, tracking .28em, `#8F97CF`: `REAL-TIME NOCTURNE — WEBGL`
- title, Cormorant Garamond 300 italic, 64px / 1.02, `#EAF0FF`, two lines: `Still Water,` / `Restless Light`
- hairline rule 220px, gradient `#B9C7FF` → transparent
- caption, mono 12px, `#9AA3D8`: `Drag to look · Scroll to lean in · Click the lake`

**Bottom-right panel**, right: 56px, width 244px, hairline border `rgba(150,163,235,.22)`, background `rgba(9,7,28,.42)` with backdrop blur 8px. Mono 11px labels, `.2em` tracking:
- sliders **WIND** (default 0.42) and **MOONLIGHT** (default 0.78) — hairline tracks with a 9px round thumb; WIND scales reed amplitude + water chop, MOONLIGHT drives bloom strength and the moon-path term.
- divider, then readout rows: `STARS 2,400` · `REEDS 320` · `FIREFLIES 64` · `RIPPLES 0`
- key row: `[G] GUST   [F] SYNCHRONY   [S] SOUND OFF` — **[S]** toggles a code-synthesized soft water "plink" (sine with fast decay + short noise tail) on each ripple. Default off, so nothing ever plays unasked.

**Fallback:** if WebGL is unavailable or lost, centered Cormorant italic 28px `#CFDBFF`: `This nocturne needs WebGL.`

---

## 7. Finishing details

- **Post-processing:** EffectComposer → RenderPass → `UnrealBloomPass` (strength 0.75, radius 0.65, threshold 0.62) → custom final pass with vignette, a slight blue lift in shadows and 3% film grain. ACESFilmic tone mapping, exposure 1.05, sRGB output; pixel ratio capped at 1.75.
- **Rim light** on reeds: a fresnel-style term tinted `#A9B8FF` at 12%, moon side only — without it the blades vanish into the hills.
- **Cursor:** default crosshair over canvas; when raycast hits water, a thin 26px ring follows the pointer at 30% opacity.
- **Adaptive quality:** if average frame time exceeds 26 ms after 3 s, drop pixel ratio to 1.25 and reduce glitter octaves from 4 to 2 (never stars or reeds).
- Water reflects hills, reeds and fireflies; ripples are the only thing allowed to be rude about it.

---

## 8. Requirement coverage

1 Night sky — moon disc upper-left at (296,158); **2,400** twinkling stars + faint Milky Way.
2 Lake — lower half of frame below y=456; Water addon with code-generated normals plus a shader-injected shimmering moon column and procedural chop.
3 Hills — three fog-separated silhouette ridges at z −150 / −95 / −58.
4 Shore — 320 instanced reed blades (+70 spikes) swaying in traveling gusts.
5 Fireflies — 64 warm yellow-green lights drifting and blinking among the reeds.
6 Camera — low at shoreline facing the moon; OrbitControls polar/azimuth/distance clamped plus a y≥1.2 guard so it can never enter the water.
7 Click ripples — real expanding wavefront rings in the shader, up to 8 concurrent, decaying over 9–16 s.
8 Bloom + palette — UnrealBloomPass at threshold 0.62 glowing moon and fireflies within a `#07061E` / `#CFDBFF` / `#E8FF7A` scheme.
