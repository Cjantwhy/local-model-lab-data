# STUDIO NO. 7 — a miniature studio sitting on a desk
Three.js diorama · single self-contained HTML file · 1440×900 desktop

---

## 1. Concept

Someone built a paper-and-balsa model of their working studio — one room, cut open at the front and side like an architect's presentation maquette — and left it on the desk overnight while they slept. The page opens as macro photography: shallow focus, warm pool of lamp light, wood grain close enough to see fibres. Around the model sit the ordinary evidence of a late night: a pencil, half a coffee, a stack of index cards.

The surprise is **the evening that happens without being asked**. Over three minutes the last daylight slides through the model's little window across its floor, the practical lamps flick on inside it, and eventually a moth finds the pendant bulb. The visitor can orbit around this tiny room like an object on a table — and *close its roof*, at which point it becomes a glowing box in a dark room.

Scale is deliberately consistent: 1 Three.js unit = 10 cm of real desk. Model base plate **2.4 × 1.6 units (24 × 16 cm)** representing a ~9.5 × 6.3 m room at 1:40, ceiling height 1.05 units (10.5 cm modelled / 4.2 m real). The mug beside it is therefore 0.9 units across — the model stays the hero, but you always feel the desk is real.

## 2. Mood, palette, typography

Mood: quiet workshop at night; warm practicals against cool dusk; museum-object respect; slight film grain.

| Role | Hex |
|---|---|
| Background falloff (top → bottom) | `#0B0E11` → `#141A1E` |
| Desk oak, mid / shadow grain | `#8A5A34` / `#6B421F` |
| Model walls (matte cream card) | `#EFE7DA` |
| Studio floor (pale ply) | `#D9C6A8` |
| Brass details (nameplate, lamp shades, pins) | `#C9964B` |
| Hotspot / signal accent | `#E2683B` |
| Lamp light warm white | `#FFD9A0` |
| Window dusk → rose → night sky | `#FFB271` → `#E2836B` → `#5C7FA8` → `#232F42` |
| Monstera leaf / terracotta pot | `#37543A` / `#B4633C` |
| Type: cream / muted / faint | `#EFE7DA` / `#9AA6A8` / `rgba(239,231,218,.42)` |

Fonts (Google Fonts CDN): **Fraunces** (display, wght 400, SOFT 50) for the title and card headings; **Space Grotesk** (500/700) for UI buttons and body copy; **IBM Plex Mono** (400/500) for the clock, indices, scale bar and technical labels.

## 3. Scene composition

**Origin = centre of the model's base-plate top surface.** +X right, +Y up, +Z toward camera/front.

### Desk & surroundings
- **Desk plane**: `PlaneGeometry(14, 9)`, rotated flat at y = −0.08, procedural canvas texture (1024²): sine-warped ring noise in oak hexes, plus a matching roughness map (rings 0.35–0.6). Receives shadows.
- **Contact shadow**: additive-negative plane — actually a `MeshBasicMaterial` with multiply-ish dark radial CanvasTexture, 3.2 × 2.4, at y = −0.075 under the model, opacity 0.5, so it reads as *seated* not floating.
- **Pencil**: hexagonal prism (`CylinderGeometry`, 6 segments), length 1.9, radius 0.045, colour `#E0BE79`, lying diagonally at (−1.3, −0.03, 1.5) rotated 28° about Y; conical graphite tip and a dull aluminium ferrule + pink eraser cap at the far end.
- **Coffee mug**: cylinder radius 0.45, height 1.0, positioned (3.4, 0.42, 2.2) so it is cropped by the right edge of frame; interior coffee disc `#2A170E`, roughness 0.15; simple torus handle. Steam: three additive planes with a soft radial CanvasTexture rising in a loop (period 4 s, drift ±0.03 X).
- **Index-card stack**: five 0.9 × 0.6 boxes stacked with 2–4° random Y rotations at (−3.1, 0, 2.4); top card carries faint procedural ruled lines.
- **Desk-lamp head**, cropped into the upper-left frame: a brass cone (`CylinderGeometry` open-ended, r 0.9 → 0.55) + bent arm of two boxes, at (−3.6, 3.4, 2.6), tilted toward the model. It sits nearer the camera than the model and is intentionally soft in depth-of-field — it frames the shot without competing.

### The model shell
- **Base plate**: 2.4 × 0.08 × 1.6 at y = −0.04, `#3A2E26` stained ply with a 0.01 brass chamfer strip along the front edge. On that strip, a brass **nameplate** plane 0.5 × 0.09 generated from canvas text: `STUDIO NO. 7 · SCALE 1:40`.
- **Floor slab**: 2.3 × 0.03 × 1.5 at y = +0.015, pale ply; a rust rug (rounded plane 0.8 × 0.55) at (0.1, 0.035, 0.35) with two cream stripes from a canvas texture.
- **Two walls only** (L-cutaway so the interior always faces camera): back wall at z = −0.78 spanning x −1.18…+1.18; left wall at x = −1.18 spanning z −0.78…+0.78. Both 0.05 thick, 1.02 high, cream `#EFE7DA`, roughness 0.9. No front or right wall — raw card edge visible (slightly darker inner lip).
- **Roof plate** (toggleable): 2.44 × 0.06 × 1.64, cream with a brass lip and a 0.5 × 0.3 skylight slot filled by an emissive gradient plane; rests at y = 1.05 when closed, starts parked at y = +2.2 and out of frame above.

### Interior (positions are centre points)
- **Cyc / backdrop sweep**, right-back: 0.9 wide, from floor curving through a 0.22 radius fillet up to 1.0 high, base at (0.58, 0, −0.46), colour `#F3EEE6`, roughness 0.95. Build as an extruded L-profile with a rounded corner.
- **Softbox**: box 0.2 × 0.28 × 0.06 at (0.28, 0.62, −0.1), yawed −35° toward the cyc; emissive front face `#FFF3E0`; tripod of three cylinders r 0.007, h 0.42 splayed 14°.
- **Silver fresnel** on a stand at (0.95, 0.6, −0.12) aimed back at the cyc: cone shade + yoke + boom arm.
- **Workbench** along left wall: top 0.28 × 0.03 × 0.8 at (−1.02, 0.34, 0.05); four legs r 0.012; on it three jars (cylinders r 0.035 h 0.1, translucent) and a stack of two sketchbooks.
- **Tool pegboard** above the bench: plane 0.7 × 0.42 at (−1.145, 0.68, 0.0), rotated to face +X, with a procedural dot-hole texture; hung items — steel ruler (thin box), two brushes (tapered cylinders), tape roll (`TorusGeometry` r 0.04 / tube 0.012), coil of wire (torus, 3 loops).
- **Drafting table**: top 0.6 × 0.4 tilted 18° about X at (−0.3, 0.44, 0.28); four legs h 0.34; on it a paper roll and three tiny brass tools; a small brass task lamp with an emissive bulb at the back-left corner of the top.
- **Stool**: seat cylinder r 0.09 h 0.025 at (−0.3, 0.3, 0.62), three splayed legs.
- **Easel** far-back left: two uprights + cross brace at (−0.78, 0, −0.5), canvas panel 0.3 × 0.36 tilted back 8°, face textured with a generated abstract wash in the palette colours; ledge holds a small palette board with six colour dots.
- **Window** in the back wall at x −0.9…−0.4, y 0.34…0.92: cream frame boxes divided into 6 panes by mullions 0.015 thick; glass planes opacity 0.1 with a faint smudge alpha texture. **Behind it** at z = −4: a wide gradient "sky" plane whose colour animates, plus two or three dark roofline silhouettes and one tiny emissive dot (`#FFD9A0`) for the distant streetlight that appears late.
- **Paper string** across the back wall from (−0.25, 0.74, −0.73) to (1.05, 0.68, −0.73), a sagging tube r 0.003; five prints (planes 0.1 × 0.12) hung with clothespin blocks, each swaying ±1.4° on its own sine phase.
- **Shelf** right-back wall: two planks 0.5 × 0.03 at y 0.78 / 0.95, carrying paint tubes (capsules), a roll of paper leaning in the corner at x = 1.1.
- **Pendant bulb**: brass half-dome shade at (−0.05, 0.82, −0.05) with a cord to the ceiling plane and an emissive sphere r 0.045.
- **Monstera** in the front-right corner: lathe pot r 0.09 h 0.12 terracotta at (0.98, 0.06, 0.58); five notched leaf shapes (`Shape` → `ExtrudeGeometry`, 0.01 deep) on curved stems, varied rotations.

## 4. Lighting & post-processing

- **Environment**: PMREM from the three.js `RoomEnvironment` addon, `scene.environmentIntensity = 0.35` — gives the brass real reflections without an HDR file.
- **Key** (the desk lamp): DirectionalLight `#FFC98A`, intensity 2.6, position (−5, 7, 4), target model centre, shadow map 2048, bias −0.0006, radius 3 soft PCF.
- **Fill**: HemisphereLight sky `#2A3B45` / ground `#3A2A1E`, intensity 0.32.
- **Window shaft** (the moving light): SpotLight from outside at (−0.9, 1.6, −2.8), angle 0.36, penumbra 0.75, decay 1.4, castShadow (1024 map). Its colour and intensity follow the clock; its target slides along the studio floor from (0.25, 0.03, −0.1) to (−0.85, 0.03, 0.5) across the evening so the mullion shadows visibly travel.
- **Practicals**: PointLight `#FFD9A0` at the pendant, intensity ramps 0 → 3.4 with decay 2 / distance 6 and a small castShadow map; same treatment for the drafting task lamp (1.2) and softbox (emissive only, no light).
- **Light-shaft volumes**: two crossed planes through the window opening using an alpha-gradient CanvasTexture, `AdditiveBlending`, opacity tied to daylight strength — reads as dusty air.
- **Dust motes**: 300-point `Points` with size attenuation and a soft radial sprite, box 2.8 × 1.6 × 2 around the model, rising 0.02 units/s with sine sway; opacity 0.5 by day, 0.75 inside lamp light at night.
- **Tone mapping** ACESFilmic, exposure 1.05, `outputColorSpace = sRGB`, pixel ratio capped 1.75. Post: EffectComposer → RenderPass → UnrealBloom (strength 0.5, radius 0.6, threshold 0.72) → BokehPass focused on the model centre, aperture ~0.0008, maxblur 0.009 for the macro tilt-shift feel. Fallback if addons fail to load: plain renderer + a CSS radial vignette; nothing breaks.
- **CSS overlays above canvas**: static vignette (radial-gradient, `rgba(11,14,17,.55)` at edges) and an animated 96×96 noise tile scaled to cover the viewport at opacity 0.05, `mix-blend-mode: overlay`, repositioned every 3 frames.

## 5. Camera & controls

Perspective camera fov 32 (long lens = miniature look), near 0.1 far 40. OrbitControls with damping 0.06, target (0, 0.42, −0.05), polar clamp 42°–96°, azimuth clamp ±72°, distance clamp 3.2–11, panning disabled. Idle auto-rotate at 0.018 rad/s resumes after 12 s without input. Mouse-move parallax adds ±1.2° yaw/pitch when not dragging.

Hotspots are HTML dots whose screen positions are projected each frame from four world anchors: drafting table (−0.3, 0.52, 0.28), cyc + softbox (0.48, 0.66, −0.3), tool pegboard (−1.08, 0.72, 0.05), window (−0.66, 0.66, −0.7). Each is a 9 px brass dot with a ring that pulses on hover; the label slides out to its right in Plex Mono 10.5 px uppercase.

## 6. Overlay UI — all visible copy, word for word

**Title block** (top-left, x 48 / y 40):
- `STUDIO NO. 7` — Fraunces 36 px, tracking −0.01em, cream.
- `A miniature working studio, built at 1:40 and left on the desk overnight.` — Space Grotesk 12 px, uppercase, tracking 0.18em, muted.

**Scale legend** (top-right, x right 48 / y 40): mono 10 px `0` … a 56 px hairline with end ticks … `5 cm`.

**Clock** (bottom-left, x 48 / bottom 34): IBM Plex Mono 32 px time (`19:42`) over mono 10 px uppercase muted label `STUDIO TIME`, plus a 140 × 2 px progress hairline showing cycle completion in accent orange.

**Control pill** (bottom centre, radius 999, background `rgba(20,26,30,.72)`, backdrop-blur 14 px, 1 px border `rgba(239,231,218,.14)`), four buttons in Space Grotesk 11 px uppercase tracking 0.14em with a 6 px accent dot when active:
`ROOF` · `LAMPS` · `BLUEPRINT` · `REPLAY EVENING`

**Status line**, inside the pill's left edge, mono 10.5 px muted — changes at beats:
`last light on the desk` → `the lamps go on` → `rose over the rooftops` → `the room is a lantern now` → `second coffee` → `cycle complete — 03:00`.

**Caption card** (right, width 296 px, vertically centred; hidden until a hotspot is clicked): mono index `01 / 04`, Fraunces 20 px heading, Space Grotesk 13.5 px/1.6 body, then a dismiss hint in mono: `click the desk to release`.

Verbatim card copy:
- **01 — The drawing board** "Sheets pinned flat, one roll of cartridge paper waiting at the back. Everything here has been measured twice, because the model was cut from these drawings and had no second chances."
- **02 — Light, two ways** "A softbox for faces and a bare fresnel for edges. Both aimed at the sweep, which is simply a curved piece of card that pretends to be infinity."
- **03 — The tool wall** "Ruler, brushes, tape, wire. Hung within reach so that a hand can find any of them without looking down — the rule every workshop eventually learns."
- **04 — North light** "The reason for the whole plan. From six in the evening it crawls across this floor and is gone by midnight; after that the lamps take over entirely."

Auto-shown closing note at cycle end (same card, index `— / 04`, heading **Handed over**): "At three the model is switched off in its own way — one room still lit on a desk in an empty flat. Drag to look around it as long as you like."

Footer hint, bottom-right mono 10 px: `drag to orbit · scroll to zoom · click a brass pin`. Keyboard: `R` roof, `L` lamps, `B` blueprint, `Space` replay, `Esc` release view.

## 7. Timeline of the evening (t = seconds from load)

| t | Studio clock | Event |
|---|---|---|
| 0.0–2.0 | — | Fade from black over 900 ms; grain and vignette come up first, title rises 14 px while fading in. Model is unlit except a faint rim. |
| 0.6–6.5 | — | Intro flight: camera starts at distance 3.4 close on the pendant bulb, eases (cubic in-out) out to the hero framing at distance 7.2 with a 55° azimuth sweep and target rise from y 0.8 to 0.42. Skippable by any input. |
| 8.0 | 18:00 | Clock starts; window spot is `#FFB271` at intensity 2.0, long low patch through the mullions. 9 scene-hours map onto 168 s (~37 min/s). |
| 32 | ~19:45 | Lamps toggle on by themselves: pendant flickers twice (80 ms gaps) then steadies over 600 ms; softbox emissive rises to full; bloom breathes once. Status line changes. |
| 70 | ~21:40 | Window light lerps to `#E2836B`; the sun patch narrows and slides toward the left wall over the following 90 s, casting mullion shadows across workbench legs. |
| 104 | ~00:15 | Sky plane deepens through `#5C7FA8` to `#232F42`; window spot fades to a cold moon-ish 0.5 intensity; the tiny distant streetlight dot appears and holds. |
| 138 | ~02:05 | Mug steam begins looping; interior practicals are now the only warm light — bloom threshold effectively lowered so the roof glow reads. |
| 145 | ~02:30 | A moth arrives: two dark triangle wings flapping at 9 Hz on a Lissajous path (radii 0.16 / 0.09) around the pendant bulb, casting no shadow but occasionally crossing it and dimming the bulb by 15% for 200 ms. |
| 176 | 03:00 | Clock stops at `03:00`, progress hairline completes, closing caption card slides in automatically (480 ms), `REPLAY EVENING` pulses its accent dot once every 6 s until pressed. Auto-rotate resumes after 12 s idle. |

## 8. Interactions

- **Orbit / zoom** always live; damping as above. Double-click anywhere on the desk = reset to hero framing over 900 ms.
- **Hotspot click**: raycast against four invisible spheres (r 0.16). Camera tweens (1.2 s, cubic in-out) to a preset position/target per hotspot, distance ~2.4; caption card slides in from +16 px X with `cubic-bezier(.16,1,.3,1)`; other dots fade to 0.25 opacity. **Esc**, clicking empty desk, or the dismiss hint returns to hero framing and closes the card.
- **ROOF**: roof plate eases down from above over 900 ms (`cubic-bezier(.22,1,.36,1)`), lands with a two-frame settle (y overshoot −0.012 then back), brass lip catching a specular glint. Interior practicals become the dominant light; with it closed the model reads as a lit box. Toggling again lifts and drifts it out of frame upward.
- **LAMPS**: kills/restores pendant, task lamp and softbox emissives. Off-state leaves only window/desk-lamp light — noticeably colder and flatter. Includes a synthesized relay click on press (WebAudio oscillator + short noise burst), *off* by default via a tiny `SOUND` mono toggle in the pill's far right.
- **BLUEPRINT**: over 700 ms all model-shell and interior materials crossfade to flat cream `#E9E2D4` (roughness 1, no metal) while `EdgesGeometry` LineSegments in `#2A3B45` fade in at 0.6 opacity and the desk props desaturate slightly — it becomes a paper maquette on a real desk. Toggling back reverses over 700 ms.
- **REPLAY EVENING**: resets clock to 18:00, clears auto-fired lamp/window/moth/steam states, re-flies the intro camera from the current view in 2.4 s.

## 9. Finishing details

Slight bloom on every emissive; brass always metallic (metalness 1, roughness 0.35) so it picks up the environment; a hair of ambient occlusion faked with darkened inner corners on wall/floor joins; card edges on walls in a half-step darker cream; prints sway at five different phases; dust density doubled inside both light shafts; grain never static; every overlay uses `pointer-events: none` except buttons and dots; rendering pauses on `visibilitychange`; resize recentres the composer. Target 60 fps at 1440×900 with under ~120 draw calls — merge repeated props per material where practical.
