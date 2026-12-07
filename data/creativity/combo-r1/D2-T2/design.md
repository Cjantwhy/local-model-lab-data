# The Compositor's Room
### A miniature letterpress shop, cut open like a dollhouse cross-section

---

## 1. Concept

The visitor is looking down at a **diorama block sitting on a desk**: an 8 × 6 unit room sliced away on its two camera-facing sides, walls retaining only the back and left faces, all cut edges filled with flat pale "poché" cream so it reads instantly as an architectural section rather than a broken box. Inside is the workshop of a **hand-setter at a letterpress** — someone who composes text from individual metal sorts and pulls one sheet at a time.

Nothing in the room is doing its job automatically. It waits mid-task: type half-locked in a chase, an ink slab with a fresh vermilion dot on it, proofs still damp on the drying line, an apron on its hook and clogs by the doorframe. The presence of the worker is implied entirely by objects.

Two things pay off when leaned into:
1. **The type case** — hundreds of individual metal sorts sitting in pigeonholes, catching a warm lamp glint. It's built from instanced geometry so it survives zooming right in.
2. **The press itself.** Pull the lever and the whole machine runs a full impression cycle; a fresh proof swings onto the drying line and the sheet counter ticks up.

**Recursive delight:** an even smaller dollhouse-like frame on the back wall holds a printed specimen of *this same room*, so you can spot it from the default camera angle.

---

## 2. Mood, palette, typography

Late-afternoon workshop light: one hard warm shaft through a window, everything else falling into cool brown shadow. Warm woods against near-black cast iron and paper cream.

| Role | Hex |
|---|---|
| Backdrop (page void) | `#1C1917` → radial centre `#2B2521` |
| Desk surface (under plinth) | `#3A2A1E` |
| Plinth / walnut base | `#6B4630`, bevel highlight `#8A5D3F` |
| Floorboards (oak) | `#B07B4B` with seam lines `#8C5E37` |
| Wall cut faces (poché) | `#EFE3D0` |
| Wallpaper / upper wall | `#C9B393` stripe on `#D6C4A6`, wainscot `#7A5236` |
| Paper cream / bone white | `#F2E7D5` / `#FFF8EE` |
| Ink vermilion (accent) | `#C8452B` |
| Prussian blue (secondary accent) | `#2F5D74` |
| Press iron | body `#26312B`, plates `#1E1D1C`, polished edges `#4A4F4C` |
| Brass | dull `#B98A3C`, bright `#E0B15F` |
| Composing stone / steel rules | `#9AA3A8`, `#6E777C` |
| Lamp glow (dusk) | `#FFC46B` |
| Sunlight | `#FFD9A8` |

**Type:** **Fraunces** (900, high optical size) for the display title — its wonky, ink-trapped serif reads as letterpress. **Space Mono** (400/700, all-caps, letterspaced +0.12em) for every label, caption and numeral: mechanical, printerly, matches a shop tag. Both from Google Fonts.

---

## 3. Scene composition

Coordinate convention: floor top surface at `y = 0`; interior spans **x −4 → +4**, **z −3 → +3**. Back wall on `z = −3`, left wall on `x = −4`. The open (cut) sides are **+z and +x**. Default camera looks from the +x/+z corner.

**Plinth & desk.** Desk plane 60 × 45 at `y = −0.72` (dark walnut, receives no shadow detail beyond a soft contact blob). Plinth 12 × 9 × 0.7 sitting on it, top face flush with the room floor, 0.8 overhang past the cut walls. Front-right plinth edge carries an engraved brass plaque: `MARTIN & SONS · PLATEN SHOP No.4 · EST. 1897`.

**Room shell.** Walls 5 tall, 0.25 thick; both wall tops and both vertical free ends are poché-cream. Back wall has a window opening centred at `x = +0.8`, sill `y = 1.6`, **2.4 wide × 2.2 high**, six panes with real muntin bars (they cast the cross-shaped floor shadow). Left wall carries wainscot to `y = 1.3`, chair rail, cornice strip at `y = 4.7`. Two exposed rafters span the room at `y = 4.85` and are cut short over the open corner — they stripe light across the floor.

**Composing bench.** Heavy oak table against the back wall under the window: from `x −3.6 → +1.4`, depth `z −2.9 → −0.9`, top at `y = 1.05`, three drawers with brass pulls, one pulled 0.18 open showing stacked sheets. On top a steel composing stone (metallic, `roughness 0.35`) with pencil grid marks, and a locked chase holding a forme: type-high blocks, two steel quoins, a galley leaning behind it.

**Type case.** Standing case against the left wall at `x = −3.5`, spanning `z −1.2 → +1.8`, tilted back 22°, top lip at `y = 2.0`. Front divided into ~40 pigeonholes by thin timber dividers; each hole filled with an InstancedMesh of tiny metal sorts (~600 instances total, jittered rotation ±6°). Two wells hold deeper blocks of type.

**Platen press.** The hero object: cast-iron Albion-style side frames, positioned at `x = +2.5, z = +1.3`, rotated −38° so the flywheel and hand lever face the open corner. Flywheel (torus rim + 6 spokes) on the right frame, feed board to the left, ink cylinder with two roller bars above a hinged platen that swings on a rear toggle hinge. A stencilled mat on the floor beneath it carries six irregular vermilion splotches.

**Drying line.** A cord strung from a hook on the back wall (`x = +1.8, y = 3.5`) to the left rafters (`x = −2.6, y = 4.0`), with **7 wooden clips**. Initially 4 faded proofs hang there; canvas-generated print designs (a bird, an eye, a hand, and a big specimen `A`).

**Supporting props.** Wall shelf at `x +2.2 → +3.9, y = 2.9`: six ink jars (labelled color bands only), three tins, rolled paper tubes. Flat-file paper cabinet under the bench's left end. Turned wooden stool at `(−0.8, 0, −0.1)`. Crate of sorted type at `x −3.0, z +2.0`, and on it **the cat**: curled from spheres/torus, warm grey with cream chest, breathing (scale ±2%, 4s cycle). Regulator clock on the back wall at `(−3.0, y 3.7)`. Framed type-specimen poster flat on the left wall at `z −1.5, y = 3.0`: large `Aa` over `FOUNDRY OLD STYLE · ROMAN · ITALIC · BOLD · CONDENSED`. A taped card above the press: `WET INK — DO NOT LEAN`. Hanging leather apron and a pair of clogs on the floor by the left wall's cut edge. Brass swing-arm lamp clamped to the back wall at `(−1.0, 2.9)`, head over the composing stone, with a pull-chain.

---

## 4. Lighting & atmosphere

- `DirectionalLight #FFD9A8` intensity 2.6 from `(3.5, 7, −8)` targeting `(−0.8, 0.6, +1.6)`, ortho shadow camera ±9, `mapSize 2048`, PCFSoft shadows, bias `−0.0006`. This rakes light through the window and casts the muntin cross onto bench and floor.
- `HemisphereLight` sky `#BFD4E6`, ground `#3A2C22`, intensity 0.5 so shadows stay readable, never black.
- Warm `PointLight #FFB45E` at the lamp head: intensity 5, distance 9, decay 2 — a visible pool on the composing stone.
- **Light shaft:** two transparent additive quads (`#FFDFAF`, opacity 0.06, depthWrite false) extruded from the window opening to the floor patch. Inside it, 320 `Points` dust motes (size 0.025, opacity 0.5) drifting upward at ~0.04 units/s with sine wobble, respawning at the bottom.
- Fake bloom: additive radial sprite glows on the window glass and the lamp bulb; **no post-processing**. ACESFilmic tone mapping, `alpha: true` renderer over the CSS gradient backdrop. Pixel ratio capped at 2.

**Lamp toggle (dusk mode).** Lighting cross-fades to: sun intensity 0.5 and color `#8FA7C4`, hemisphere 0.14, lamp point light 9 with glow sprite growing 1.6×, page backdrop transitioning via CSS class to `#12101A / #201B2B`. Transition duration **1.2s**, eased.

---

## 5. Camera & controls

`PerspectiveCamera`, fov 28, looking at `(0, 1.9, 0)`; default position `(13.5, 9.5, 13.5)` — near-isometric (long lens, shallow perspective). OrbitControls with damping 0.06: polar angle clamped `52°–80°`, azimuth clamped to a **−35° → +70°** arc around the open corner so the visitor can never get behind the walls; distance clamped 14 → 28. Scroll = dolly.

**Intro (once, on load):** canvas fades in from black over 0.8s while the camera eases from `(26, 17, 26)` to the default position over **2.8s**, ease-out-cubic; input disabled during it. Then a bottom-centre chip appears: `CLICK ANYTHING THAT GLOWS`, fading after 6s or on first interaction. A small drag hint (`DRAG TO TURN THE ROOM`) fades on first pointer-down.

---

## 6. Interactions

**Discoverability.** Two pulsing brass hotspots (emissive spheres, opacity 0.3 → 0.75 over a 1.5s cycle): one on the press's hand lever grip, one on the lamp pull-chain. Hover scales them 1.4× and swaps the cursor to pointer.

**A — Pull the press (primary).** Click the press or its hotspot. Five-second sequence:
- `0.0–0.5s` flywheel spin lerps 0.8 → 4.5 rad/s; a 40-point dust puff bursts from the plinth under the press, rising and fading over 1.6s. Caption swaps to `Pulling…`.
- `0.3–1.2s` hand lever rotates −35°; feed arm pushes a blank sheet along an arc onto the grippers.
- `1.2–2.4s` platen and toggles swing up closed on the forme. At **t = 2.4s** contact: camera shake, amplitude 0.06 units decaying over 0.35s; three splotches flash brighter.
- `2.4–2.9s` hold (the impression).
- `2.9–4.0s` platen swings back open; flywheel turns a further half rotation, spin easing back to 0.8 rad/s.
- `4.0–5.0s` a new proof — cycling through four different designs — swings into the next free clip with an elastic ease and damps out swaying ±6° over 1.2s; existing prints shift one slot right. The HUD counter increments: `SHEETS PULLED 01`. A caption card appears for 3s: `PROOF No.N — PULLED AT HH:MM` (local time).
- When all 7 clips are full, the leftmost faded proof fades out over 1s as each new one arrives. Unlimited repeats.

**B — Lamp chain.** Click toggles day/dusk as specified above; caption `THE SHOP, AFTER HOURS`.

**C — Hover captions.** A raycast over eight labelled objects shows a cursor-following card (Space Mono on cream, max-width 260px):
- Type case → `CASE A — upper case. Six fonts of Foundry Old Style, sorted by hand.`
- Composing stone → `COMPOSING STONE — steel plate, type laid line by line, right to left.`
- Press → `ALBION PLATEN PRESS, 1897 — one sheet at a time.`
- Drying line → `DRYING LINE — proofs from this afternoon, still cool to the touch.`
- Clock → `REGULATOR — keeps your local time, as it has since 1897.` (hands actually driven by real clock time; second hand sweeps.)
- Cat → `MOSS, NIGHT WATCHMAN — do not wake for anyone but the milk.` Clicking makes her ears flick and the tail curl once.
- Ink jars → `INK JARS — vermilion, prussian, bone. Mixed to match a swatch card.`
- Lamp/chain → `BRASS SWING-ARM LAMP — click to dim the shop.`

---

## 7. Ambient life (always running)

Flywheel turning slowly · clock hands at real time · dust motes in the shaft · cat breathing, tail flicking every 9–16s randomly · paper on the drying line swaying ±2° on a slow sine with per-clip phase offset · lamp glow pulsing ±8% · after 20s without input the camera resumes a slow auto-orbit of ±8° on an 18s cycle. No sequence depends on time beyond the 2.8s intro, so nothing can fail to complete inside five minutes.

---

## 8. Requirement coverage & finish

Isometric (fov 28 from an equal-distance corner) · rotatable with constrained OrbitControls · interactive press plus a second toggle and eight hover targets · cross-section dollhouse read guaranteed by cream poché on every cut face · density via instanced type, books and jars (< 250 draw calls). Finishing details: per-object ±4% color jitter so no two wood panels match, ink smudges on the setter's forearms of apron... rather: thumbprints on the glass pane, a curl of paper shaving by the plane, a single sort lying out of place on the bench.
