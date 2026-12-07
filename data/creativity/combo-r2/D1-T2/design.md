# THE QUIET SHORE
### Design spec — Three.js lakeside at 3 a.m. (1440×900 desktop)

---

## 1. Concept

A lake that is too still. The moon writes one long column of light on the water; everything else is navy and shadow — a jetty with a single lit lantern, one empty rowboat, reeds leaning at angles they will never change. Nothing about this place is dramatic. That's the point: it is 3 a.m., and nobody came.

The visitor becomes the only weather here. Move the pointer and the reeds feel a wind that isn't blowing; click and the water answers in rings, tearing the moon's reflection apart in silver shreds — then, over nine seconds, **the lake forgets**. Every ripple dies completely. The mirror is flawless again, as if nothing happened. That recovery, more than the visuals, is what should stay with someone: you can disturb this place but you cannot mark it.

Three quiet "someone else was here" traces: a lantern left burning, an empty boat held tight to its post, and — so faint most people will miss it — one dim window light on the far hills that flickers roughly every 40 seconds.

Requirement checklist: **3D scene** (WebGL/Three.js) · **night sky + moon** · **reflections on water** (mirrored silhouettes, moon column, star sparkle) · **plants along the shore** (reeds, cattails, lily pads, grass tufts) · **interaction** (pointer wind, click ripples, drag orbit, wheel dolly, moon veil, lantern snuffing, sound) · mood **still / cool / lonely**.

---

## 2. Mood, palette, type

Cool, desaturated, low-key. Moonlight is the only light source; the lantern is the only warm one, and it occupies less than 1% of frame area so it reads precious rather than cosy.

| Role | Hex |
|---|---|
| Sky zenith / water abyss (ink) | `#03060E` |
| Sky mid · shadow navy | `#0A1729` |
| Horizon glow · slate blue | `#1B3350` |
| Cold moonlight core | `#D8E4F2` |
| Water highlight / cold rim | `#9FBBD8` |
| Mist, distant haze | `#7E9BB8` |
| Reed tips (cool teal) | `#24475A` |
| Lantern amber · warm core | `#EDA65C` · `#FFD9A0` |
| UI text | `#C9D6E6` @ 100/55/35% |

Type: **Cormorant Garamond** (weight 300, plus italic) for the wordmark and poem — old, hushed, literary. **IBM Plex Mono** 400 at 10–11px, uppercase, `letter-spacing: .22em` for all HUD labels — technical micro-text against the serif whisper is the whole graphic identity.

---

## 3. Scene composition

Units ≈ meters. Camera FOV 42°, near .1 / far 2000. Resting camera position `(0, 3.2, 18)`, look-at `(0, 2.1, -6)`; horizon sits at ~58% of frame height so the lake owns the lower two-thirds.

**Sky.** Inverted sphere r=900 with a vertical gradient shader: `#03060E` zenith → `#0A1729` → `#1B3350` in the last 8° above horizon, plus a broad soft glow lobe centred on the moon azimuth. Stars: 2400 `Points`, size 0.9–2.6px, cool white `#D8E4F2`, brightness weighted away from the horizon and dimmed by 70% within 15° of the moon (glare), twinkling ±8% at randomised 3–7s periods.

**Moon.** Sphere r=14 at `(-96, 118, -620)` — upper-left third, ~52px apparent diameter. Surface: near-white `#E9F1FA` with three darker maria blotches from a canvas-generated noise texture, faint limb darkening. Two additive glow sprites behind it (radial-gradient canvases) at scales 3× and 9× the disc, opacities .55 and .18 — this is the bloom.

**Water.** Two-tier. Near lake: `PlaneGeometry(200,200,256,256)` at y=0; far lake: flat `PlaneGeometry(760,760)` at y=-0.01 with matching colour so the seam hides in fog. Shader does: base gradient from `#05101F` (near) to horizon glow `#1B3350`; small chop via two scrolling sine/noise octaves (amplitude .012, speed .18); **ripple rings** from `uniform vec4 uRipples[8]` as `(x, z, startTime, strength)` — ring radius grows at 5.5 units/s, displacement `sin(9(d−r)) · exp(−(d−r)²/2.2)`, fading to zero over exactly **9.0s** and then released from the pool; moon column: a Gaussian band centred on the moon's screen x with per-row horizontal sine offset (`sin(y*14 − t*1.6)*0.35`), broken into sparkle dots by a high-frequency threshold, colour `#9FBBD8` → `#D8E4F2`, additive.

**Reflections.** Duplicate three groups (jetty + posts, rowboat, reed clusters) with `scale.y = −1`, material opacity .30, colour mixed 65% toward `#0A1729`, and a vertex wobble `x += sin(y*3 + t)*0.04·(depth factor)` so they smear like real water reflections. The water plane is drawn after them at opacity .74 with normal blending, then the additive shimmer layer on top. Draw order: mirrored → far water → near water → shimmer.

**Jetty.** From `(-6, 0.55, +9)` to `(-1.2, 0.55, −8)`: 34 planks (`BoxGeometry(1.9, .12, .34)`) laid perpendicular with 6cm gaps, dark weathered wood `#1A2130`, top faces catching a cold rim from the moon. Four posts of radius .13 descending into the water; iron hook at the far end carrying the lantern — small tapered glass box `.28×.4×.28`, emissive core `#FFD9A0`, plus a `PointLight` (`#EDA65C`, distance 26, decay 2) whose intensity flickers as layered sine + value noise between .8 and 1.15.

**Rowboat.** Moored at `(−0.35, 0.10, −9.6)`, rotated −26°. Hull: box `BoxGeometry(1.0,.46,3.4)` with vertices tapered toward +z and gunwales lifted; exterior silhouette near-black `#0B1220`, interior lip `#2A3244`. Two bench planks, a coiled rope (`TorusGeometry` r .22) in the bow. Bobs: y ±.04 at 0.16Hz, roll ±1.8° at 0.11Hz, and it lifts an extra .07 when a ripple front passes its position.

**Shore & plants.** Camera stands on a low bank: irregular `ShapeGeometry` landmass from z=+9 forward, colour `#060C18`, with a wet-sand strip (opacity-animated specular) at the waterline. **Reeds:** 210 blades in three clusters — left foreground `(-9…−3, 0, 6…11)`, right `(4…10, 0, 7…12)`, and a thin far group at z=−2; each blade a 2×8-segment tapered strip 2.5–4.6 units tall, gradient `#0C1A2A` → `#24475A`, ~30 with cattail heads (dark ellipsoid caps). Sway in the vertex shader: `sin(t·0.7 + phase) · heightFraction^1.6 · uWind` plus a local bulge pushing blades away from a pointer-projection point within 6 units. **Lily pads:** 9 flattened discs r .5–.9 between z=−3 and −8, colour `#122A3B`, with notches; they tilt as ripple fronts pass. **Grass tufts:** 40 low silhouette fans along the waterline for depth layering.

**Distance.** Hill ridge `ShapeGeometry` at z=−560, silhouette `#070E1C`, with ~24 conifer notches and one window light: a 3px sprite `#8A6B4A` at .5 opacity that flickers on for 1.2s every ~40s. Fog: `FogExp2('#0A1729', 0.0075)`. **Motes:** 55 additive points near shore, `#BFD8F2`, drifting at .05 units/s upward-sideways, scattering from the pointer within 3 units.

---

## 4. Timeline & interactions

**Intro (all story content resolves by ~110s).**
- 0–1.2s: near-black page; wordmark **THE QUIET SHORE** fades up centred at 50%/38%, Cormorant 300, 54px, tracking .34em; hairline rule draws out beneath it (width 0→260px). Under it, in mono: `A LAKE AT THREE IN THE MORNING`.
- 1.6–7.0s: title fades to the masthead position (left 56px, top 40px) shrinking to 20px @ 45% opacity while the scene cross-fades in and the camera pushes from `(0, 5.6, 34)` to resting over 5.4s with cubic-out easing.
- t=6.5s: lantern stutters on — 90ms lit, 60ms dark, 140ms dim, then steady pulse; its reflection column brightens in the same instant.
- t=7–12s: hint bar fades up bottom-centre at 35% opacity until first pointer move, then drops to 18%.

**Pointer.** Move → raycast onto y=0 plane; reeds and mist lean away from that point (wind vector lerps at .04 toward the cursor direction, magnitude by distance from centre, decays to a base breeze of 0.25 after ~3s of no movement). Fast motion over water (>250 px/s) drops small ripples (`strength .35`, max one per 90ms).

**Click on water.** One large ripple (`strength 1.0`) plus a second inner ring 260ms later; the lake forgets it after exactly nine seconds. **First five clicks reveal the poem**, one line each, newest at the bottom of a stack (bottom-left, left 56px / bottom 96px, max-width 430px, Cormorant italic 19px, line-height 1.9):

> The moon did not come for anyone.
> Reeds lean where the wind forgot to blow.
> One boat, tied tight, waiting on nobody.
> You touch the water; it answers in rings.
> The rings go out. The cold stays behind.

Each arrives with opacity 0→55% and `filter: blur(6px)` → 0 over 900ms; earlier lines sit at 30%. 2.4s after the fifth, a final line fades in beneath at full width spacing: **Stay as long as you like.** Clicks on already-revealed water give ripples only.

**Click the moon.** A thin cloud veil (a soft horizontal sprite band) slides across over 2.5s; global light drops to 40%, the moon column narrows and dims, stars brighten — after ~5s it passes right and everything recovers by +3s. An identical event happens automatically once at t≈78s if untriggered.

**Click the lantern.** It snuffs out: point light → 0 over .2s, glass goes cold `#1B3350`, the lake becomes almost unreadable for 3 seconds — then stutters back on exactly as it did at load. (This is the loneliness beat.)

**Drag / wheel.** Drag orbits azimuth within ±20° and pitch −4°…+12°, damping .07; release stays put. Wheel dollies along the view axis, clamped 14–26 units, easing .08. Arrow keys pan azimuth in 1.5° steps (accessibility parity). The camera *never* fully stops: a permanent breathing drift of ±0.6° yaw and ±0.12 y at ~0.05Hz keeps it alive but still.

**Sound (off by default, top-right toggle `SOUND OFF` / `SOUND ON`).** WebAudio only: two detuned low drones (~55/82.5Hz) through a lowpass with slow LFO gain; filtered white noise for wind whose cutoff tracks reed sway strength. Click on water = soft "plink" (triangle at 620–700Hz, 0.9s decay, one delayed echo). Near the boat, add a wood knock (bandpassed noise burst at 220Hz).

---

## 5. Finishing details

- Bottom-right mono readout **`03:14 AM`** that advances one minute every ~9 real seconds — by the five-minute mark it reads roughly `03:47`.
- CSS overlays above the canvas: a radial vignette, and 5% opacity tileable canvas-generated grain in overlay blend. No UI chrome, no borders except hairline button strokes `rgba(216,228,242,.18)`, hover raises to .38 and letter-spacing +.02em over 200ms.
- Stars and reeds twinkle at prime-ish irrational periods so nothing ever visibly loops; no two reed phases repeat.
- Cursor becomes a 1px crosshair dot (`#C9D6E6`) with a faint 8px trailing glow that dims to nothing over water.
- Clamp `pixelRatio` to 2; if frame time exceeds 24ms for 3s, drop stars to 1200 and reeds to 130 rather than stuttering — the stillness must not shimmer.
- WebGL failure fallback: full-page gradient `#03060E → #1B3350` with centred mono text **THIS BROWSER CANNOT SHOW THE LAKE.**
