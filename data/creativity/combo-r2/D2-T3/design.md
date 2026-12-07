# The Desk Studio — Design Spec
*Three.js miniature diorama · single self-contained HTML file · 1440×900 desktop*

---

## 1. Concept

A working recording studio, built at a believable small scale (a 30 cm diorama with an 18 cm ceiling), parked on an ordinary walnut desk between a coffee mug, two hardcovers and a steel ruler. The scene is rendered entirely in real-world centimetres — **1 scene unit = 1 cm** — so the camera never has to say "this is small." Instead we say it with macro-photography language: tight field of view, shallow tilt-shift focus, dust motes drifting through a key light, and a steel ruler lying parallel to the base as proof.

The surprise lives in the annotations. Switching on **Measurements** draws drafting-style leader lines and labels over the mic capsule, the fader pitch, the ceiling height — and one label last, 1.2 seconds after the rest, dimmer and dashed: *"This desk, too, is a model."* The visitor realises they were never inside a room at all.

Everything else is life: LED meters bouncing on procedurally randomised values, faders drifting, leaves swaying, steam off a coffee cup, a wall clock showing the visitor's actual local time, an ON AIR sign breathing.

---

## 2. Mood, palette, type

Mood: dim editorial workshop photograph of a model-maker's bench — warm practicals fighting a cool void. Restrained UI, lots of hairlines.

| Role | Hex |
|---|---|
| Background / void (radial gradient top) | `#151A24` → `#0B0D12` |
| Fog + shadow floor | `#0B0D12` |
| Desk walnut (mid) | `#3A2A1E`, highlight grain `#6B4A31`, edge `#1A120C` |
| Plywood base, ply stripes | `#C89F6B` / `#8A6236` |
| Interior wall clay | `#2E3A45`; acoustic panels charcoal `#22262D` with orange diamonds `#FF7A3D` |
| Signal accent (UI + ON AIR sign) | `#FF7A3D` |
| Warm filament practicals | `#FFB15E` |
| Cool key / monitor glow | `#CFE6FF`, mint LEDs `#6EE7C7` |
| Rug rust | `#B4552F` |
| UI text / muted | `#EDE7DF` / `#9AA3AE`; panel fill `rgba(12,14,20,.62)`, border `rgba(237,231,223,.14)` |

Typography (Google Fonts CDN): **Space Grotesk** 500/700 for headings and buttons; **IBM Plex Mono** 400/500 uppercase for eyebrows, control values, labels, dimension text. H1 40px/1.08 tracking −0.02em; body 14px/1.6; card title 18px; labels and annotations 11px with `letter-spacing: .18em`.

---

## 3. Scene composition

**Desk (set dressing).** A box top 260 × 180 × 4 cm, top surface at y = 0, model sits on it. Front edge visible across the lower frame; left/right/back fall off into fog (`color #0B0D12`, near 90, far 320) so the desk dissolves rather than ends. A dark backdrop plane at z = −160.

**Scale props (all also models).**
- Steel ruler, 30 × 2.5 × 0.2 cm, front-left at `(−4, 0.1, 20)`, rotated 4°, tick marks drawn to a generated canvas texture; aligned visually with the base's dimension line.
- Ceramic mug, r 4 cm h 9 cm, handle from a torus quarter, at `(48, 0, −16)`; faint steam: three additive sprites looping upward over 6 s.
- Two hardcovers stacked front-left, `24×17×3.6` and `22×16×3`, rotated 8°, cloth-colour materials (`#2E3A45`, `#7A3B2A`).
- Pencil: hexagonal prism, length 18 cm, radius 0.4, lacquer orange body + graphite tip, lying at `(30, 0.4, 32)` rotated 20°.

**The diorama.** Base plinth 30 (X) × 20 (Z) × 2 (Y), spanning x ∈ [−15, 15], z ∈ [−10, 10]; front face shows five alternating plywood stripes and a brass plaque (canvas-textured, "STUDIO No. 7"). Four small screw heads at the corners.

Walls: thickness 0.6, from y = 2 to y = 20. **Back wall** full width along z = −9.7; **left wall** full depth along x = −14.7. Front and right sides open toward the default camera. A ceiling strip runs 5 cm in from the back wall at y = 19.6, plus three exposed beams (0.5 × 0.8) crossing the opening for silhouette.

**Interior.**
- Mixing console: top plate 9 × 4.5 × 0.4 at y = 8 on box legs, against the back wall centred x = 1. Twelve fader slots with caps that drift ±2 mm; eight knobs rotating ±15°; two LED meter strips (green→amber segments) updated from a seeded noise walk every 120 ms.
- Two monitors, each 2.6 × 0.9 × 3.4, on wedge stands at x = −3 and x = 5; screens are canvas textures redrawn every 100 ms with scrolling waveform bars (`#6EE7C7` on `#0E1620`). Two sticky notes on the right bezel. Coffee cup (r 0.9) with steam.
- Chair: five-star base, seat at y = 4.5, low back, in front of console.
- Mic: stand at `(10, 2, −7)`; bent boom arm reaching to `(6, 13, −3)`; condenser body r 0.25 with a shock-mount ring and a pop filter disc (line mesh) angled toward the camera.
- Softbox on tripod inside the room at `(9, 2, 4)`: head tilted toward the chair, emissive plane 6 × 8 from y = 8 to 15, plus its own spot child aimed at the console.
- Record shelf: three boards on the left wall at y = 6, 10, 14 spanning z −8…+2; fourteen instanced sleeves (0.25 × 3.2 × 3.2), generated hues, leaning 0–6°.
- Lounge corner: rug 8 × 6 × 0.08 (`#B4552F`), beanbag (squashed sphere) at `(−9, 2, 5)`; plant in the front-left interior corner — pot r 1.2 h 1.8, five stems, eight leaves swaying ±0.6°.
- Wall dressing: **ON AIR** sign, emissive box 4 × 1.2 at `(−2, 14, −9.3)`, glow pulsing on a 3 s sine; round wall clock r 1.6 at `x = −8` showing real local time (second hand sweeps in 1 s steps); two framed posters and a pinned note strip on the back wall; acoustic foam as an instanced diamond grid, orange every fifth tile.
- Floor detail: three cable runs built from tubes along Catmull-Rom curves exiting through a grommet; taped power brick; two gaffer-tape crosses.

---

## 4. Lighting

Ambient hemisphere `#172033` at 0.35, always on. Shadow-casting key spot (PCFSoft, map 2048², near 20 / far 400). Interior practicals: three small point lights (`#FFB15E`) + the ON AIR sign's own light.

Three modes, cross-faded over **900 ms** (colors, intensities, scene background lerp):
- **Studio** (default) — key `#FFE6C8` intensity 2.4 from `(−90, 120, 80)`; practicals on; softbox full; bloom strength .55, radius .6, threshold .85.
- **Golden Hour** — key `#FF9C4A` intensity 3.0 from a low angle `(−130, 45, 40)`, long shadows; practicals to 0.6×; background warmed toward `#241712`; window/poster glow rose `#FF7E9A`.
- **Practical Only** — key off entirely so the model floats in void; monitor glow + LED strip + ON AIR dominate; bloom strength 1.1, threshold .60.

Post-processing: `EffectComposer` → `RenderPass` → `UnrealBloomPass` → `BokehPass`, all from three 0.170.0's examples via an import map. Bokeh focus tracks the distance from camera to model centre; **Tilt-Shift** cycles Off / Subtle (maxblur .006) / Heavy (.014).

---

## 5. Camera and intro timeline

Camera: fov 32, near .5, far 800. Hero framing at distance ~62 from the model centre, azimuth +35°, elevation 22°. OrbitControls with damping .07, panning disabled, polar clamped to 15°–78°, distance clamped 34–150.

- **t = 0.0 s** — black overlay with animated film grain; eyebrow and H1 fade in (600 ms).
- **t = 0.4 s** — camera sits 6 cm from a single fader cap, fov 20, heavy bokeh. Only two LED meters glow (emissive, no lights on): the visitor cannot yet tell what they're looking at.
- **t = 1.4 → 5.6 s** — camera dollies along a bezier to the hero framing while fov eases 20 → 32 and bokeh relaxes to Subtle. Staggered light-up: key spot fades up at 2.0 (800 ms); practical bulb pops on at 2.6 with two flicker frames; softbox ramps from 3.4, dust motes fade in at 4.0; ON AIR sign flickers on at 4.6.
- **t = 5.9 s** — title block dims to 70% opacity over 800 ms so the model takes focus.
- **t = 6.2 → 7.1 s** — a dashed dimension line draws left→right along the base front edge, exactly above the steel ruler; label "30.0 cm" fades in at 7.0; both fade out by 8.6 s (unless Measurements is on).
- **t = 9.0 s** — control panel slides in from the right (500 ms); six hotspot dots pop in, staggered 90 ms apart; hint line appears bottom-centre and fades on first pointerdown or after 6 s.

Total intro ≈ 10 s. With `prefers-reduced-motion`: skip the dolly (cut to hero framing), no auto-rotate, all light transitions instant.

---

## 6. Interactions

- **Drag / scroll** — orbit and zoom with clamps above; camera auto-orbits at ~0.25 rpm until first interaction.
- **Hotspot dots** — six pulsing rings (console, mic, softbox, record wall, window/poster group, mug-and-ruler prop cluster). Hover expands the ring 1 → 1.6× and shows its short label; click flies the camera to a preset framing over **1.1 s** ease-in-out-cubic and slides in an info card (400 ms) bottom-left. Any wall between camera and target fades to opacity .12 over 400 ms for interior shots.
- **Card close** — close button, clicking empty space, or `Esc`; camera returns to the previous framing over 900 ms.
- **Light** — cycles Studio → Golden Hour → Practical Only; keys `1`/`2`/`3`.
- **Turntable** — key `T`: plinth group rotates at 30 s per revolution, eased in/out over 1.2 s; a thin emissive ring under the base pulses while running.
- **Tilt-Shift** — cycles Off / Subtle / Heavy.
- **Measurements** — key `M`: six annotation labels appear as HTML overlays projected from 3D anchors each frame, each with a hairline leader and a small tick. The first five fade in over 700 ms; the sixth arrives at **+1.2 s**, dashed and dimmed.
- **Room tone** (default off) — Web Audio only, no files: brown noise through a lowpass at 600 Hz plus sines at 110 Hz and 164.8 Hz, master gain ≈ −34 dB, fade in/out over 1.5 s.
- **Reset view** / key `R` — returns camera and clears the open card over 1.2 s; toggles unchanged.

---

## 7. Copy (exact)

Eyebrow: `MINIATURE No. 07 · DESK SERIES`
H1: `The Desk Studio`
Deck: `A working micro-studio, built at a believable small scale and parked on an ordinary walnut desk. Orbit it, lean in until the dust motes look real.`

Panel title `CONTROLS`; rows `LIGHT`, `TURNTABLE`, `TILT-SHIFT`, `MEASUREMENTS`, `ROOM TONE`; button `RESET VIEW`.
Hint: `Drag to orbit · Click a glowing dot`
Legend (bottom-right): `1 2 3 light · T turntable · M measurements · R reset · ESC close`

Info cards — title, then two lines:
- **Mixing console** — "Nine centimetres across. Every channel strip is generated in code, and the meters bounce on a seeded random walk that has never once reached zero."
- **Condenser microphone** — "The capsule is four millimetres wide, which means the shock mount, the boom joint and the pop filter each had to be argued into existence vertex by vertex."
- **Key light** — "A 6 × 8 panel that only has to be as bright as it looks. Bloom does the rest of the lying."
- **Record wall** — "Fourteen sleeves on three shelves, none of them real bands, all of them printed from a hue value."
- **Poster and clock group** — "The clock is not decoration: it is set to the time you opened this page, and its second hand has been honest about it ever since."
- **Mug and ruler** — "Kept in frame for honesty. The ruler confirms thirty centimetres; the mug is roughly the size of two coffee cups stacked."

Measurements labels: `30.0 cm — full base width` · `18.0 cm clear ceiling height` · `mic capsule Ø 4 mm` · `fader pitch 3 mm` · `wall thickness 6 mm (plywood)` · *(dashed, dimmer)* `This desk, too, is a model. There is no room behind any of it.`

---

## 8. Small details that finish it

Flicker the practical bulb with two frames of full darkness before stabilising; give each monitor screen a 1-frame scanline offset when its waveform redraws; let dust motes only exist where the softbox light cone is, so switching to Practical Only makes the air suddenly still; add a CSS vignette plus animated grain overlay at 4% opacity above the canvas; draw fader caps with a soft specular top edge so they read as plastic; keep every UI focus state on `#FF7A3D`; cap pixel ratio at 2, instance all repeated geometry (foam tiles, sleeves, faders, knobs), and hold a steady 60 fps at 1440 × 900.
