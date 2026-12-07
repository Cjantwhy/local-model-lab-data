# THE GILDED AMPERSAND — a letterpress studio, cut open

## Concept

A dollhouse cross-section of a small letterpress shop sits on someone's actual desk. The resident is a printer who sets metal type by hand and pulls proofs one at a time. Everything inside the room is *tiny* — but everything on the desk around it is *human-scale*, and that scale collision is the whole trick: next to the miniature, there is an ordinary hexagonal pencil, a half-finished coffee, a brass ruler. The implication — someone very large has been standing here, tweezers in hand, placing sorts into their world — is what stays with the visitor.

The room is open on two sides toward the camera. The cut edges of wall and floor are painted **black poché** with a fine white hatch line, like an architectural section drawing that someone built instead of drew. It frames the warm interior with crisp graphic edges.

The one big interaction: **pull the press lever**, watch a proof get pulled, then see the fresh sheet clipped to the drying line to curl and dry. Pull again for another. A chalk tally on the wall counts up.

## Mood, palette, type

Late-afternoon workshop light: dusty gold, oxidized cast iron, ink-stained paper. Night mode shifts the same room to lamplight amber against indigo window glass.

| Role | Hex |
|---|---|
| Desk oak (base) | `#6B4A2F` / grain `#452E1C` |
| Room plinth, walnut | `#3E2C1E` |
| Floor, worn pine | `#C99B62`, seams `#A57C48` |
| Plaster walls | `#EDE3D0` |
| Poché (cut faces) | `#16181D` + hatch `#F0EAE0` at 55% |
| Cast iron press | `#23282E`, wear highlights `#4A5158` |
| Brass | `#C9A227`, polished `#F0CE6D` |
| Paper | `#F5EFE1` |
| Press ink, warm black / vermillion | `#1B1D22` / `#B4351F` |
| Day key light / night fill | `#FFD9A0` / `#6E8AC8` |
| Night interior bulb | `#FFC97A` |
| HUD ground / hairline accent | `#101216` @ 78% / amber `#E8A33D` |

Fonts (Google Fonts): **Fraunces** (display, weights 400 & 700, optical size high) for the title and foundry name; **IBM Plex Mono** (400/500) for all HUD text. Lettering on in-scene paper is drawn procedurally with Fraunces into a canvas texture.

## Camera & composition

Three.js r170, `OrthographicCamera` for true isometric feel — no perspective distortion, so tiny objects stay crisp at the edges. Target `(0, 2.6, 0)`; camera position from spherical coords: radius 40, azimuth **38°** (measured toward +x from +z), polar **58°**. Frustum height 13.5 world units at default zoom; scroll/pinch zoom range **0.78×–1.9×**. Orbit constraints: azimuth clamped to **38° ±26°**, polar **46°–70°** — the visitor can lean around but never see behind the walls or underneath the plinth. Damping 0.07. After 6 seconds without input, a slow drift of ±1.5° azimuth begins (period 34 s), easing out instantly on any input.

Renderer: ACESFilmic tone mapping, exposure 1.05; PCFSoft shadows from one directional key light (shadow map 2048) plus an interior point light for the pendant bulb; hemisphere fill sky `#C9D6E8` ground `#3E2C1E`. CSS overlays add a soft vignette and a very faint animated grain.

## Datum & desk layer

- Desk surface plane: **y = 0**, procedural oak texture (canvas: plank bands, long grain noise, a coffee ring at the mug spot).
- Room plinth occupies **y 0 → 0.35** with a 0.1 chamfer; footprint `x −4.6…+4.3`, `z −3.6…+3.3`. Its front-right edge carries an etched brass strip (canvas tick marks, ticks every 0.2 units) — the diegetic scale bar.
- **Interior floor datum F = y 0.35.** All interior heights below are above F.

Desk objects (outside the room, never occluding it from the front-right camera):
1. Hexagonal pencil, radius 0.28, length 7.4, lying along z ≈ +6.0 from x −4.2 to +3.2, rotated 4°; painted deep green `#1F5A4C`, brass ferrule, sharpened graphite tip pointing −x, a chewed flat facet on the tip.
2. Brass ruler at z ≈ +8.4 (partly out of frame bottom), length 9, width 1.1, rotated 8°, engraved ticks and the words "30 cm".
3. Ceramic mug at `(-7.4, +1.6)`: radius 1.05, height 1.5, cream glaze with a chipped rim; dark coffee surface at 70% fill; three thin ribbon steam planes rising in a 4 s staggered loop, opacity 0→0.28→0 with sine sway.
4. Spiral notebook open behind-left of the mug, rotated −12°, pages showing faint pencil thumbnails of ampersands (canvas).
5. Tweezers at `(+5.6, +3.9)` pinching a single loose metal type sort against the desk; four more sorts scattered within 1 unit — same letterforms as the room's type case.

## Room shell

Interior spans **x −4 → +4**, **z −3 → +3**. Wall thickness 0.35; back wall inner face z = −3, left wall inner face x = −4; both rise to y = F+4.9. Outer faces are unpainted plaster-grey `#B9AC96`; **cut faces** (top edges of both walls, and the +x / +z cut ends) get the black poché material with a white 1 px hatch texture running at 45°. A ceiling stub covers only `z −3 → −1.2`, thickness 0.3, its cut edge facing +z — the pendant bulb hangs from it, so half the room is open to the sky-light and half is under cover.

## Interior zones

**A. Cast-iron press (the hero).** Centered `x = +1.7, z = −2.1`. Footprint 1.8 × 1.4, height 3.0: two tapered uprights, a top cross-frame with an exposed screw thread (stack of thin tori), a hinged platen, and a 1.6-long bed on rails at **y = F+1.25** that racks out toward +z by 1.2 units. The lever pivots off the right upright at y ≈ F+3.4: arm length 2.2 angled up and toward +x/+z, tipped with a polished brass ball. On the bed sits the forme — a black slab studded with ~90 tiny raised sorts (instanced boxes) reading as a dense printed block. Cast-iron body dark green-black with edge-wear highlights where geometry catches light.

**B. Composing table.** `x = −3.1, z = −0.6`, top 1.5 × 2.4 at height F+1.5. On it: a composing stick holding a right-reading line of sorts; an empty chase frame with locking furniture; an ink slab smeared vermillion-to-black (canvas gradient); a glass jar of red rubber-based ink; two brushes in a tin; a quoin key on a short chain; nine loose sorts.

**C. Type case.** Wall-mounted pigeonhole cabinet on the back wall, `x −4 → −1.8`, y F+1.6 → F+3.0, depth 0.5: 7 columns × 3 rows of open compartments, each holding 4–9 tiny letter blocks with dark inked tops and a pale wood body. Above it a shelf at y F+3.2 with four ink jars and a roll of gauze; above that a pegboard strip (y F+3.6 → F+4.6) with hanging bone folder, tweezers, brush, string trimmer — thin extruded shapes casting fine shadows.

**D. Window + sill.** Left wall, opening centered `z = +0.2`, width 1.6 (in z), y F+1.5 → F+3.2, six small panes with wooden muntins. Sill protrudes to x = −3.6 and holds a marigold in a jam jar and a thimble. Behind the glass: a canvas plane that swaps between a warm sky gradient (day) and deep indigo with a moon disc (night). A soft light shaft — slanted, additive, opacity ≤ 0.08 day / 0.13 night — drops from the window toward the floor, with ~120 dust-mote points drifting inside it on slow sine paths.

**E. Chalk slate.** Left wall above the window, y F+3.5 → F+4.6: dark green board, chalk frame, hand-scrawled tally marks and today's count (canvas texture that redraws as proofs are pulled).

**F. Proofing wall.** Back wall, `x −1.2 → +0.8`: two small framed ampersand proofs at y F+3.4 / F+4.2, rotated ±3°, plus one large unframed sheet pinned by a single thumbtack and slightly cocked.

**G. Drying line.** A turned wooden post at `(x = +3.5, z = +1.6)`, height 2.8; cotton cord from its top to a brass hook on the back wall at `(x = +0.2, z = −3.3, y = F+4.2)`, sagging 0.5 in a catenary. Up to six printed sheets hang from wire clips along it; each sheet is slightly curved with a procedurally printed ampersand or ornament (a different one every pull), and unfurls on arrival.

**H. Floor clutter.** Paper ream stack at `(0.2, +2.3)`; ink bucket at `(-3.4, +2.4)` with a rag over the rim; a three-legged stool at `(0.9, +0.6)`; twelve loose sorts and two curled paper shavings scattered near the press; a fringed rag rug under the composing table (`#A85C3B` on `#D9C7A4`).

**I. Bodkin.** A sleeping cat (simplified: body capsule, head sphere, ears cones, wrapped tail) curled on a folded blanket atop a crate at `(-1.4, +1.9)` — dead center of the open corner so it is always visible in profile. Body scale oscillates 1.0 → 1.02 on a 3.2 s breath.

## HUD & copy (exact)

- **Title card**, top-left at 64 px / 48 px margins, fades out after the intro:
 > THE GILDED AMPERSAND
 > A letterpress studio, cut open — scale 1:24
- **Caption bar**, bottom-left, IBM Plex Mono 13 px, amber hairline above it that draws left-to-right on change. Typewriter reveal at 22 ms/char, previous text cleared instantly. Strings keyed to hovered hotspots:
 - Press lever → `Lever · click to pull a proof`
 - Press body → `Albion hand press, 1897. Four horse-power of pressure, delivered by wrist.`
 - Type case → `Pigeonholes sorted by height and frequency. The 'e' well is worn through.`
 - Composing stick → `Twenty-three sorts, set right-reading for the forme.`
 - Ink slab → `Rubber-based ink mixed on glass. Too much red, as always.`
 - Type case shelf jars → `Ink jars in order of exhaustion.`
 - Pegboard tools → `Bone folder, tweezers, string trimmer. All within reach.`
 - Window / marigold → `Marigold in a jam jar. Watered when remembered.`
 - Chalk slate → `Chalk tally — whatever the press ran today.`
 - Drying line sheet → `Fresh sheets curl before they lie flat. Give it a minute.`
 - Proofing wall frames → `Rejected proofs, kept anyway.`
 - Cat → `Bodkin, shop cat. Asleep on press time.`
 - Pencil → `The hand that sets this world is very large.`
 - Tweezers + sort → `One sort, mid-air, exactly where it goes.`
 - Mug → `Cold by now.`
- **Status line**, bottom-left under the caption bar: `PULLS TODAY · 03` (zero-padded).
- **Hint**, bottom-right, fades after first interaction with anything: `Drag to orbit · Scroll to zoom · Click things`
- In-scene plinth plaque (canvas texture): `GILDED AMPERSAND — PRESS ROOM No. 2`

## Interactions & timing

**Intro (0 → 4.6 s).** Screen fades from `#101216`. Plinth drops from y+7 onto the desk, ease-out with a 0.08 overshoot, landing at 1.1 s (tiny 3 px camera shake, dust ring sprite). Back wall rises by Y-scale 0→1 between 1.2–1.75 s; left wall 1.45–2.0 s. Furniture clusters drop in eight staggered waves of 0.06 s from y+3 over 0.55 s each, all settled by 3.4 s. Pendant bulb flickers on twice at 2.9 s then holds. Title card fades out 3.8–4.6 s; hint appears at 4.2 s.

**Orbit / zoom.** Drag to orbit within the clamps; wheel or pinch to zoom; hover anywhere is free-look, no click required.

**Press cycle — primary interaction (click lever).** Total **9.0 s**, and it cannot be re-triggered until it finishes:
1. 0.0–1.2 s: lever swings down 58° about its pivot with a weighted ease; the screw turns (thread texture rotates).
2. 1.2–2.1 s: bed racks in toward −z by 1.2 units; ink roller makes one pass over the forme, leaving it glossy for 0.6 s.
3. 2.1–3.4 s: platen swings down onto the bed and holds pressure; at 3.4 s a soft synthesized thump (no files — WebAudio sine at 90 Hz with fast decay plus a filtered noise burst), 3 px shake, and a dust puff of 30 points from the press base.
4. 3.4–4.2 s: hold. 4.2–5.4 s: platen releases upward.
5. 5.4–6.4 s: bed racks out; the printed sheet is now face-up on it.
6. 6.4–7.8 s: a new sheet travels along the drying-line catenary to its next free clip, unfurling (Y-scale 0→1 plus a curl rotation easing from 22° to 6°).
7. Simultaneously: chalk slate redraws with one more tally mark; status line increments. Beyond six sheets on the line, the oldest sheet fades and is removed at step 6.

**Night toggle.** Clicking the pendant bulb (or its cord) crossfades lighting over 1.2 s: key light dims to `#4C6BB8` at 0.35 intensity, interior point light rises 0.9 → 2.4 with a warm pool on the press and composing table, window canvas swaps to indigo-plus-moon, dust motes brighten in the shaft. Clicking again returns to day. Tally and sheet state persist across toggles; shadows update live.

**Hover system.** Raycast against ~15 named hotspot meshes (invisible slightly-larger proxy boxes for small objects). On hover: cursor becomes pointer, the object's material emissive tweens to amber `#E8A33D` at 0.16 over 0.18 s, a 7 px amber ring pins to its projected anchor point and pulses at 1.4 Hz, and the caption types out. Before any interaction, three rings pulse permanently on lever, bulb and cat to advertise them; each one retires when first used.

**Cat easter egg.** Hovering Bodkin twitches an ear (0.25 s). Clicking wakes him: he lifts his head over 0.6 s, blinks twice, settles into a sitting pose, and begins flicking his tail every 5 s; caption changes to `Bodkin is awake now. This is significant.`

## Finishing details

Contact-shadow blobs (radial-gradient planes) under all furniture so nothing floats; ink smudges on the floor around the press rendered as decal-like dark alpha planes; visible chamfers and bevels on every wooden box edge; a faint 0.4° per-second sway on hanging sheets; brass specular that shifts as you orbit; desk-level parallax between room and pencil proving they share one surface; grain and vignette over the whole frame so it reads photographic rather than CG. All motion is idle-safe and nothing runs longer than ~9 s, well inside the 5-minute envelope.

## Requirement check

Three.js r170 via CDN, single HTML file, no external image/audio/font files (all textures drawn to `<canvas>`; sound synthesized) · English copy only ✓ · near-isometric orthographic view of a cut-open room on a desk ✓ · rotatable within safe clamps plus zoom ✓ · primary interaction (pull the press lever → prints a proof that appears on the drying line, counted in chalk) plus night toggle, hover captions and cat easter egg ✓ · rich enough to reward close zoom: 21 compartments of type, loose sorts, tools, clutter, scale cues ✓
