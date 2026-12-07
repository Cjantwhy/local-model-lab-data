# Still Water, Full Moon — Design Spec

## 1. Concept

A single sustained shot of a cold, windless lake at 23:47, photographed from just above a weathered timber jetty. Nothing here is "decorated": the drama comes from **mirror symmetry** — a half-lit moon cresting a dark ridge and laying a trembling column of light across black water, with every silhouette (pines, posts, a rowboat) duplicated below the surface.

The two things that should stay with a visitor:

1. **The arrival.** The page opens almost black and fog-bound. Over 75 seconds the moon physically climbs out from behind a far ridge, mist thins, exposure lifts, and only *then* does the lake "catch" the moon — the shimmering path ignites. The scene feels like it is being *revealed*, not loaded.
2. **A hidden warm window.** If the visitor drags left past −12°, tucked among the pines on the far shore, there is one 6-pixel amber window in a cabin nobody mentioned. It is the only warm light until they choose to light the lantern.

## 2. Mood, palette, type

Cool and monochrome-blue, with **one** permitted accent: lamp amber. Think Haleksor-era Romantic painting rendered as WebGL — no neon, no saturation above 60%.

| Role | Hex |
|---|---|
| Zenith sky | `#050813` |
| Horizon glow / hill far | `#141F38` / `#0C1526` |
| Nebula haze band | `#1B2947` @ 25% |
| Water deep | `#0A1524` |
| Ripple crest | `#2C4E7A` |
| Moon disc core / limb | `#FFF6E2` → `#EFE0C4` |
| Moon halo & starlight | `#CFE0FF`, `#BCD2FF` |
| Moon path glitter | `#AFC9F5`, highlights `#EAF2FF` |
| Mist | `#A8C0E4` @ 5–16% |
| Silhouettes (pines, reeds, boat) | `#03060C` → `#0B1322` |
| Lantern accent (+ cabin window) | `#FFB25E`, glow `#FF9438` |
| UI text / dim / hairline | `#E6EEFC` / `#8FA3C2` / `#2A3A57` |

**Typography:** display = **Cormorant Garamond** (300 italic for the title and tour captions). Interface = **Inter**, uppercase, wide tracking (`.18em`–`.28em`) at 10–13 px. Both from Google Fonts CDN. No other weights; no icon fonts — controls are text pills.

## 3. Scene composition

All coordinates in metres, water plane `y = 0`, camera looking down −Z. Renderer: WebGL2, antialias, `ACESFilmicToneMapping`, exposure 1.05, output sRGB, pixel ratio clamped to 2. Camera FOV 46°, default position `(2, 3.4, 34)`, pitched **down ≈3.2°** so the horizon lands ~60 px above frame centre (**horizon at y≈360 px of 900**).

**Screen anchors (validate against these):** moon path column x≈1015; rowboat at screen `(700, 430)`, world distance ≈62 m; jetty enters bottom-left corner and recedes to screen x≈880 by the horizon; reed clusters occupy the bottom-left and bottom-right corners only (never crossing frame centre); lantern flame at screen ≈(560, 610).

**Sky dome.** Inverted sphere r=1400, custom shader: vertical gradient `#050813` zenith → `#16233F` horizon, plus a low-contrast diagonal fbm haze band (`#1B2947`) suggesting the Milky Way, opacity 0.22 max.

**Stars.** 1800 Points on the dome shell; size 1–2.6 px; colours lerp `#FFFFFF`→`#BCD2FF`; per-star twinkle = alpha modulated ±35% by `sin(t·speed + phase)`, speeds 0.4–1.7 Hz; stars fade to zero within 4° of the horizon and are thinned to 40% density in a disc around the moon so glare reads cleanly.

**Moon.** Billboard circle r=28 at distance 900, texture drawn procedurally to a canvas: base `#FFF6E2`, four soft maria blobs `#EFE0C4` blurred, limb darkening ×0.82 at the rim. Additive halo sprite 5× its diameter (radial gradient from `rgba(180,205,255,.35)` to transparent), opacity breathing ±6% on a 7 s cycle. Apparent size ≈4° — deliberately larger than reality for cinematic weight.

**Ridges and shore.** Two silhouette ridge meshes: far crest peaking at screen y≈250 (`#141F38`), near crest y≈300 (`#0C1526`); both get a faint right-flank rim of `#2A3B5C` where the moon side faces. Pine line: ~140 instanced stacked-cone silhouettes at z=−180…−210, heights 9–30 m, colour `#060A14`, tops between screen y≈330 and 345; a second sparser row behind in `#0B1322` for depth. A mist band (`#8FA8CE`, alpha .16) hugs the tree-line base at all times.

**The jetty.** Deck 3.2 m wide running from world `(−9, 1.5, 20)` to `(7, 1.2, −34)`, with a 6 cm sag in the middle; planks are instanced boxes with procedural grain (striped noise + 3% per-plank value jitter), colour `#0A0F18` top faces catching a cool sheen `#1E2C45`. Nine post pairs driven into the water, each with a darker barnacle band from y=0 to 0.4 (`#050910`). One cleat carries a slack rope (tube along a catenary) that sways ±3 cm on an 11 s period.

**Lantern.** Iron frame + glass box, 0.34 m tall, mounted mid-jetty at world `(−2, 2.9, −6)`. Off by default: `#FFB25E` PointLight intensity 0, no glow sprite. On: intensity ramps over **1.2 s**, additive glow sprite radius 1.6 m, a warm smeared reflection patch added to the water shader beneath it, and three pale moths (small quads with flutter noise) orbiting at 0.8 m radius.

**Rowboat.** 4.2 m dinghy silhouette `#070C15` with a moon-side rim light; bobbing amplitude 0.06 m on a 4.3 s period plus slow roll; drifts +X at 0.12 m/s and yaw ±6° over 40 s, looping so it stays framed for the whole session and periodically crosses the moon path (a silhouette flash against glitter). Two oars rest inside.

**Reeds.** ~380 instanced blades in two foreground clusters; vertex-shader sway `sin(x·0.6 + t·0.9) · 0.12 m` with per-blade phase; colour `#04070E`, tips `#0C1524`; 14 cattail heads. 26 cool motes (`#DCE8FF`) drift among them at 0.4 m/s, alpha pulsing 0–0.7 on random 3–6 s cycles.

## 4. Water and reflection (the centrepiece)

Single plane 1200×1200 with a custom `ShaderMaterial`:

- **Planar reflection:** mirrored camera rendered to a 960×600 target each frame, sampled with screen-space UVs. Reflections must include pines, both ridges, moon + halo, jetty posts, lantern glow and the boat.
- **Ripples:** three scrolling value-noise octaves (wavelengths 0.35 / 0.9 / 2.4 m) perturbing reflection UVs by up to 7 px; a uniform array of 8 `vec4(x, z, startTime, strength)` drives interactive splash rings that both bend normals and brighten crests with `#2C4E7A`.
- **Fresnel** mix between `#0A1524` deep water and the reflection (grazing angles ≈90% reflective).
- **Moon path:** a glitter band whose centre follows the moon's *actual world position* projected into reflection space — 90 px wide at the horizon, widening to ~340 px near camera — modulated by horizontally scrolling noise so it reads as thousands of tiny facets. Backed by 120 additive glint sprites for sparkle density.

## 5. Time: arrival and ambient schedule

- **0.0 s** loading curtain `#05080F`, hairline progress bar 320 px, text "GATHERING THE MIST" + percentage (Inter 11 px).
- **On ready:** exposure eases 0.35 → 1.05 over **6 s**; camera settles from FOV 50° / pitch −1° to default over **9 s** (ease-out cubic), then a permanent idle drift continues: yaw ±0.6°, sine period 34 s; dolly breathing ±1%.
- **0–75 s:** moon rises from behind the far ridge (screen y≈262 → 210) and keeps climbing that rate, so it visibly moves ~3.6° across five minutes. Fog density drops to target over 40 s and then breathes ±25% on an **18 s** cycle forever.
- **8–15 s:** hint toast fades in/out (see §7).
- **Recurring, first instances timed for a visitor who lingers:** fish rise every **28–55 s** (first at ~35 s) — a dark ellipse arc plus 12 tiny particles and two expanding ripple rings between z=−60 and −110; shooting star every **40–90 s** (first at ~62 s), 0.7–1.2 s streak of `#EAF2FF`, never more than one.

## 6. Interactions

- **Drag** anywhere: yaw clamped −26°…+26°, pitch −5°…+11°, inertia damping 0.9; on release the idle drift blends back over 4 s. Cursor grab/grabbing.
- **Scroll:** FOV 46° → 38°, eased, stays where left; bottom-right meta updates "LENS 46 MM".
- **Click water:** raycast to plane; ripple ring expands to 9 m over **2.6 s** (ease-out) with decaying amplitude, plus a synthesised plink (sine 520→180 Hz, 0.35 s decay, low-passed). Max 8 concurrent.
- **Lantern:** hovering shows the label "LANTERN" beside it; click or press `L` toggles with the 1.2 s ramp both ways.
- **"BEGIN THE SLOW TOUR":** a **70 s** camera path — low jetty-level angle (0–24 s), tracking shot following the boat (24–48 s), high wide revealing the full moon road (48–70 s) — with three captions crossfading in Cormorant italic at 4 s, 30 s and 54 s. Any drag or keypress cancels; camera eases home over 3 s. Button relabels to "RETURN TO SHORE".

## 7. Overlay layout (1440×900) and copy

- **Top-left**, x=64 / y=56: eyebrow `NORTHERN SHORE — LIVE`; title **"Still Water, Full Moon"** Cormorant Garamond italic 400 at 54 px, max-width 420 px; a 96×1 hairline rule `#3A4C70`; caption **"Drag to turn your head. Scroll to lean in."**
- **Top-right**, right edge x=1376: label "LOCAL TIME" + live clock at 22 px tabular figures; below, right-aligned 10 px stack: `MOON — WAXING GIBBOUS` / `WATER — 9 °C` / `WIND — 0.4 M/S ENE`.
- **Bottom-right**, stacked pills (34 px tall, hairline `#2A3A57`, hover fill `rgba(120,150,200,.10)`): `BEGIN THE SLOW TOUR` · `SOUND: OFF` · `LANTERN: OFF`.
- **Bottom-left**, x=64 / y=... tour captions (26 px italic) with 11 px sublines — **"The dock holds its breath."** / **"No wind tonight. The lake agrees to be a mirror."** / **"From here you can see the whole road the moon is walking."** Plus a persistent readout that increments: `RIPPLES ON THE WATER — 0`.
- **Hint toast**, bottom-centre y=812: `CLICK THE WATER FOR RIPPLES`.

## 8. Audio, performance, finishing details

Sound is off until toggled; then a code-generated bed fades in over 3 s: two filtered-noise wind layers with a 0.05 Hz cutoff LFO, soft lap bursts every 4–7 s, ripples/fish/splash pings, and one distant two-tone owl hoot at ~90 s if still enabled.

Post-processing via EffectComposer (UnrealBloomPass: threshold .72, radius .6, strength .55), then a custom pass adding vignette 0.35 and film grain 3.5%. Adaptive quality: if average frame time exceeds 22 ms over 90 frames, step reflection target scale 1.0 → 0.8 → 0.65 and drop stars to 900. Pause the loop on tab blur; `prefers-reduced-motion` disables camera drift and grain and shortens arrival to 4 s. Buttons are real focusable elements with visible outlines. **Every** texture is generated in canvas or shader — no external image, video or audio assets anywhere.
