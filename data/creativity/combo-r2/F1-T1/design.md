# Under the Eaves — Homepage Design Spec

## 1. Concept

A bookshop that only exists when it rains is a shop that takes its instructions from the sky, so **the weather is the interface**. The page opens as a dark wet window: rain on canvas that answers your cursor the instant you slide down toward the bottom of the screen — the deeper you go, the harder it pours. Tucked at the hero's lower right, tilted like paper pinned to a door, is a hand-stamped notice: *Open today?* Flipping its toggle from RAIN to CLEAR drains the storm out of the entire page and lets warm light in — the canvas keeps running but becomes sunbeams and drifting dust instead of water.

The surprise people should mention later: **the shop's name has a friend appear next to it only when the sky is blue** ("Come back another day", handwritten, slightly apologetic), and **the map at the bottom draws itself in pen ink as if someone traced the route while telling you directions.** Nothing here loads a single image; every drop of rain, every book cover, every wobbly street line is drawn.

## 2. Mood, palette, type

Mood: basement lamplight, wet stone, paper that smells faintly of dust and tea. Quiet, warm, a little stubborn.

**Rain mode (default — the required palette):**
- Page background `#1b2430`; deeper "basement" gradient toward the foot of the hero: `#121924`
- Panels / cards `#232f3e`, hairline borders `rgba(232,168,90,.22)`
- Body text off-white `#f2ede4`; secondary muted `#97a5b5`
- Accent amber `#e8a85a` (rules, buttons, highlights, the route line)
- Rain strokes: far layer `rgba(169,195,216,.30)`, near layer `rgba(242,237,228,.45)`
- "Closed" / dry colour: terracotta `#b06a4f`

**Clear mode (brightened derivation of the same three colours):** page bg `#f1eadc`, section band `#e6dccb`, panels `#fbf7ee` with borders `rgba(203,124,45,.28)`, body text `#2a3441`, secondary `#5d6b7a`; amber used for *type* on light surfaces darkens to `#cb7c2d`, decorative amber stays `#e8a85a`.

**Type:** Headings — **Fraunces** (variable; `opsz` 90–140, `SOFT` 30, `WONK` 1 for the display sizes). Body/labels — **Work Sans**. Handwriting reserved strictly for map annotations and the "Come back another day" note — **Caveat**.

Scale: shop name 132px/0.95 Fraunces 700; section headings 60px Fraunces 600; card titles 30px Fraunces 600; body 17px/1.65 Work Sans 400; eyebrow labels 11px Work Sans 600, uppercase, letter-spacing .2em, amber or muted; map + note handwriting 22–34px Caveat 500.

## 3. Structure (1440×900 window)

**Top bar** — fixed, 72px tall, padding-inline 56px, background rgba(27,36,48,.62) with backdrop blur. Left: "Under the Eaves" in Fraunces 20px. Right: status pill, 12px radius, 34px tall, mirroring global state — "● Rain · Open now" / "○ Clear · Closed".

**Hero** — full viewport height (900px). Stack, back to front: canvas rain (inset 0); radial vignette + mist gradient overlay; a 90px "puddle" band along the bottom edge with SVG ripple ellipses; hero copy; notice card.
- Copy block horizontally centred, optical centre at y≈410: eyebrow `OPEN ONLY IN RAIN · LAMP LANE · TWO FLIGHTS DOWN`; name **Under the Eaves** — immediately to its right, in 34px Caveat amber, rotated -3°, hidden in rain mode. Tagline in Fraunces italic 28px, muted off-white, max-width 700px: *"Two flights down, under the eaves — we open when the roofs start to drip."*
- Scroll cue bottom-centre: "this week's picks" + a 1px amber arrow bobbing 6px every 1.8s.

**Notice card** ("Open today?") — pinned at right: `right: 96px; bottom: 120px`, width 340px, background panel colour, rotated -1.6°, two CSS-drawn "pins" (10px amber circles with a 1px highlight) at the top corners. Contents stacked, padding 28px: label `OPEN TODAY?`; state line in Fraunces 30px — rain mode **"Today: Rain — Open"** ("Open" in amber), clear mode **"Today: Clear — Closed"** ("Closed" in terracotta); toggle below; footnote 14px muted.
- Toggle: 224×46 pill, track `#2c3a4b` (light mode `#e6dccb`), knob 38px circle amber, labels "RAIN" / "CLEAR" either side in 10px Work Sans uppercase. Knob travels 178px in 380ms `cubic-bezier(.65,.02,.28,1)`. Whole track is a switch: click either half, Space/Enter toggles, arrow keys set explicitly.
- Footnote — rain: *"Doors 10:00, until the puddles dry."* clear: *"Kettle's off. Street level only today."*

**Section 2: "Rainy-day picks this week"** — padding 130px top / 150px bottom; container max-width 1200px centred (so side margins are 120px). Heading block left-aligned: eyebrow `SHELF B · STAFF CHOSEN`; heading; subline *"Chosen by whoever is downstairs when the sky turns. Three we couldn't put back."* Below, a row of three cards, 360×520 each, gap 60px.

**Section 3: "Find us"** — full-width band in `#121924` (light mode `#e6dccb`). Heading + subline *"There is no sign. That's on purpose."*; then the map panel 1200×520, radius 18px; below it a legend line and a note.

**Footer** — 220px tall, three small SVG drips animating down from its top edge every 4s (paused in clear mode), centred copy: *"Under the Eaves · Two flights down · Open only when it rains."* plus one muted line: *"If you're reading this in sunlight, close the tab gently and come back wet."*

## 4. The weather switch (single source of truth)

One boolean on `<html>` (`data-weather="rain|clear"`) drives everything; all colours live as CSS custom properties with a 700ms transition, so flipping is a single class change that repaints the page.

Flip **to clear**: canvas stops spawning rain — existing drops finish their fall and fade over ~900ms — then the same canvas cross-fades (500ms) to warm amber light shafts (three soft rotated gradients, 8% opacity) plus slow dust motes drifting up-right; mist/vignette overlays fade out; "Come back another day" fades in next to the name over 600ms while an SVG underline draws itself beneath it via `stroke-dashoffset` (700ms); status pill and card copy swap; page drips pause.

Flip **to rain**: reverse — dust fades, vignette returns, drops resume after a 400ms beat, note retracts.

## 5. Book cards

Each card = caption block plus a book object drawn with CSS/SVG. Three clearly different cover languages:

1. **"The Cartographer of Small Rains"** by Ilse Vandermeer — *Novel · 284 pages · Shelf B-07.* Foil-stamped minimalism: flat navy field, an SVG grid of hairline amber rain-lines inside a thin double rule frame, three concentric circles bottom-right, title set in Fraunces small caps.
2. **"How the Eaves Learned to Sing"** retold by Oskar Lind — *Illustrated · 96 pages · Shelf B-12.* Naive folk picture-book: flat cut-paper shapes with 3px ink outlines — amber sun disc, two blue hills, a sparrow, a striped gutter, title in Fraunces italic stacked over the illustration.
3. **"Salt, Ink, Thunder"** by Nour Haddad — *Poems · 72 pages · Shelf B-02.* Riso overprint: duotone halftone dot field (repeating radial-gradient, teal + amber, deliberately off-register by 4px), title in heavy condensed Work Sans overlapping the dots, a torn paper edge on one side.

Captions sit *under* each book: title, author, tag row, and a muted line — cards 1/2/3 numbered "PICK 01" etc., plus pairing notes: *"reads well with thunder"*, *"best aloud, to a child"*, *"read in two sittings or none"*.

**Opening on hover:** each card is focusable (`tabindex="0"`); `:hover` and `:focus-visible` trigger the same state; click/tap toggles it. The book renders as a closed volume standing upright with its spine at the left edge (a 14px darker strip) and visible page edges on the right. Parent has `perspective: 1400px`. On open, the front cover is hinged at the spine (`transform-origin: left center`) and rotates to **-128° around Y** with a +46px Z lift over **700ms `cubic-bezier(.2,.8,.25,1)`**; unhover reverses in 450ms. Beneath it, revealed as the cover swings away, sits the inner spread: cream paper (`#efe7d8`), the blurb in Fraunces italic 16px/1.6, then a hairline rule and a first-line quote in Work Sans italic, and an amber "STAFF PICK" stamp rotated -8° with dashed border that fades in 200ms after the cover starts. A 6mm-wide amber bookmark ribbon slides down 90px from the top edge as it opens (450ms). Card also lifts `translateY(-10px)` and its shadow grows and stretches to the right; page-edge lines fan apart by 3px. The three cards' animations are staggered 60ms when they first enter view.

Blurbs / quotes, word for word:
- *The Cartographer of Small Rains*: "Every August the village loses one street, and nobody notices until the baker forgets which door to knock on. A quiet novel about maps that lie, letters that arrive twenty years late, and a woman who earns her living drawing rain." — *"Rain is only the sky correcting its handwriting."*
- *How the Eaves Learned to Sing*: "When the old town still had wooden roofs, water wrote one long song along every gutter. Here is that song: eleven woodcuts, three kinds of weather, and one very opinionated sparrow who insists the storm was a duet." — *"‘Listen,’ said the chimney. ‘That's only the beginning.’"*
- *Salt, Ink, Thunder*: "Seventy-two poems written in downpours between four in the morning and closing time. Some of them are still wet." — *"I keep my letters in a tin / so the ink can learn to float."*

## 6. Find us: hand-drawn map + pen-traced route

SVG, viewBox `0 0 1200 520`, all strokes round-capped and slightly jittered (hand-plotted control points, no perfect lines). Strokes in muted off-white at 1.8px; **the walking route is a single amber path, 3.4px**. Contents: a subway roundel doodle labelled **"Old Town Station — Exit C"** bottom-left; four buildings as loose rectangles with hatched roofs (**"Kiosk that never closes"**, **"St. Anselm's clock tower"**, **"Crooked Chimney Lane"**, the bicycle rack); two crossing streets drawn as double dashed lines; 14 short stair ticks descending into a doorway outlined in amber and labelled **"The blue door — 14 steps down"** with an umbrella doodle beside it. Handwritten Caveat annotations with tiny arrows: "3 min", "then right, past the smell of bread", "knock if the light is on". Endpoint marker: an amber pin plus a scribbled circle around the door.

**Draw-on-scroll:** IntersectionObserver at 35% visibility fires once (never replays). Sequence, total ~6.4s: route path draws via `stroke-dasharray`/`dashoffset` over **2600ms**; an amber ink nib — a 9px circle with a soft glow — rides the same path using `getPointAtLength`, fading out at arrival; then each landmark's outline strokes in (staggered 180ms, 500ms each); labels fade and rotate from -2° to their resting angle as their landmark finishes; finally the scribbled circle around the door draws itself in **500ms** and the amber "UNDER THE EAVES · B1" label pops with a 1.1 scale bounce. Below the map: legend *"Exit C → Lamp Lane → blue door → 14 steps"* and the note, Fraunces italic 22px: *"If the amber light in the window is off, it isn't raining yet."*

## 7. Motion budget & finishing details

- **Load sequence (≈2.8s):** canvas fades up from black over 1.4s as drizzle arrives; name rises 24px with letter-spacing easing from .06em to normal (900ms); eyebrow fades at 500ms; tagline at 900ms; card slides in from +30px and settles its -1.6° tilt at 1.9s.
- **Rain intensity (requirement 1):** `t = clamp(mouseY / heroHeight, 0, 1)`, eased by `pow(t, .8)`; drop count lerps 60 → 2400, speed ×(0.7 → 2.2), streak length 8–46px, wind angle -3° → -11° (wind also nudges ±2° with mouse X). Three depth layers, the near layer drawn as motion-blurred tapered strokes. Mist overlay opacity `t×0.28`; vignette darkens; ripple frequency in the puddle band scales with `t`. Touch/no-pointer devices default to t=0.35 with a gentle ±0.06 sine drift.
- **Depth microcopy**, bottom-left, cross-fading every 300ms: t<0.25 *"Drizzle. Enough to open."*; 0.25–0.6 *"Steady rain. Kettle's on."*; >0.6 *"Downpour. We're definitely open."*
- Title gets a faint amber text-shadow that intensifies with `t`; hero copy parallaxes max 8px opposite the cursor.
- Rain mode overlays a 2% opacity vertical streak texture on the body; clear mode swaps it for paper grain (CSS gradients only).
- Optional, off by default: a small speaker toggle in the top bar generating filtered noise via WebAudio at low volume — no files.
- Accessibility: real `<button>`/switch semantics with `aria-checked`; `prefers-reduced-motion` disables parallax, dust and the pen trace (map appears fully drawn, rain reduced to 120 static-velocity drops).

## 8. Requirement check

1. Full-screen Canvas hero, drop count/speed tied to cursor Y ✔ (§7) · 2. Name + tagline centred ✔ (§3) · 3. "Open today?" card with both exact strings and a rain/clear toggle that repaints the whole page, stops the rain and reveals "Come back another day" beside the name ✔ (§4) · 4. Three picks with invented titles/blurbs, three distinct cover styles in SVG/CSS ✔ (§5) · 5. Hover = hinged front-cover opening onto the blurb ✔ (§5) · 6. Hand-drawn SVG route from subway exit to basement stairs ✔ (§6) · 7. Route draws itself on scroll-into-view, traced by a moving pen nib ✔ (§6) · 8. `#1b2430` / `#e8a85a` / off-white palette, Fraunces headings + Work Sans body ✔ (§2).
