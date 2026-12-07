# Under the Eaves — Homepage Design Spec
*Fictional basement bookshop · opens only on rainy days · 1440×900 desktop*

---

## Concept

The visitor arrives **outside**, in bad weather, and the page itself is wet: rain runs down the glass of the browser window while a warm amber light leaks up from somewhere below. As they scroll, they descend — street level → courtyard → seven steps down → the room with the lamp on. The shop's two facts (open today? where?) are not buried; the status card sits in the hero and every navigation promise is kept by an anchored section.

The lingering detail: the shop has **no sign and no phone**, so "how to find it" is written as three sensory instructions ("you'll feel the cold before you see them"), paired with a hand-drawn map where each instruction line highlights its landmark on hover. The other thing that stays with people is Spout, the cat, who breathes.

---

## Mood, palette, typography

Damp, low-ceilinged, warm-lit. Cool blue-grey outside, amber inside; nothing bright or saturated. Paper cream for any surface that feels handwritten; stamp red only for status.

| Role | Hex |
|---|---|
| Night sky / page base | `#1b2530` → `#0e141b` |
| Rain & mist lines | `#7d93a8`, `#cfd8de` |
| Lamp amber / glow | `#f0b264`, `#ffd9a0` |
| Brass (sign, hairlines) | `#c8933f` |
| Wet brick & wood | `#3a2f2b`, `#2a211d` |
| Paper cream (cards) | `#efe6d5`, edge `#d9cdb6` |
| Ink | `#21262e` |
| Stamp red / slate (closed) | `#8d3a2c`, `#4b5763` |
| Moss green (map accent) | `#55684f` |

Fonts (Google Fonts): **Cormorant Garamond** 300/500/600 for display, **Spectral** 300 italic + 400 for body, **IBM Plex Mono** 400 for labels, gauge readouts and map annotations. Body copy max-width 62ch, 18px / 1.75. Content column centered at 1080px wide; generous section padding of 140px top/bottom.

---

## Page structure

### 1 — Fixed nav (height 64px)
Translucent `#0e141b` at 82% with a 24px backdrop blur, brass hairline underneath. Left: small wordmark "Under the Eaves" in Cormorant 500, 20px, letter-spacing `.08em`. Right, IBM Plex Mono 11px uppercase, tracking `.18em`, colour `#cfd8de` at 60%: **Open Today · Finding Us · Inside · House Rules**. Hover shifts to `#ffd9a0` with a 1px underline that wipes in from the left over 220ms. Links smooth-scroll to their anchors (800ms).

### 2 — Hero (full viewport, 1440×900)
Layered back-to-front:

- **Sky**: vertical gradient `#1b2530` → `#39485a`, with three blurred radial cloud shapes (`#2a3644`, blur 90px) drifting right at 4%/s on loop.
- **Rain canvas** (full hero, z above sky): ~250 drops, fall speed 700–1100 px/s, wind angle 12°, drawn as 1×(8–22)px strokes in `#cfd8de` at 14–30% opacity. Drops that reach the bottom third spawn a splash: an ellipse stroke expanding from 4→26px and fading over 400ms.
- **Eaves silhouette** across the top, 900px wide × 220px tall, centred: near-black `#12161c` SVG polygon of a tiled roof edge with a scalloped drip lip and a downpipe falling out of frame on the right. From this lip, a droplet detaches every 1.6–3.4s (randomised), falls to the hero floor and splashes.
- **Wet-glass layer** over everything: an SVG `feTurbulence` displacement plus ~40 blurred dots in `#cfd8de` at 10%, with 5 longer "running streaks" that translate downward 30px on a slow loop. This sits above the sign so the type reads as seen through rain.
- **Enamel shop sign**, 560×200, centred horizontally, top edge at y=270. Charcoal `#1a2028` panel with a 2px brass border and two bolt dots in corners. Text: "UNDER THE EAVES" — Cormorant Garamond 600, 74px, letter-spacing `.14em`, colour `#f5e7cf` with a soft outer glow `#f0b264`.
- Directly beneath the sign, Spectral italic 22px `#cfd8de`: **"Books, and a dry place to stand."** Then mono 11px tracked `.2em`, brass: **"OPEN ONLY WHEN IT RAINS"**.
- **Status card** (section 3) anchored in the hero's lower-right, its top edge overlapping the sign's baseline zone.
- Bottom-centre scroll cue: a thin vertical brass line 60px tall with a droplet sliding down it on loop, plus mono label **"SCROLL — SEVEN STEPS DOWN"**.

**Pointer behaviour:** inside the hero, a soft lamp pool (radial gradient, `#ffd9a0` at 12%, 480px) follows the cursor with 120ms easing; the wet-glass droplet layer shifts up to ±6px opposite to pointer movement.

### 3 — Status card: "Rain Gauge · Copperlane"
460×330, hero lower-right (right margin 96px). Paper cream `#efe6d5` with a torn-ish irregular edge via layered gradients and SVG turbulence grain at 6%; slight `-1.2deg` rotation; drop shadow `0 18px 40px #0e141baa`.

Contents:
- Mono eyebrow, 11px tracked, ink 55%: **RAIN GAUGE · COPPERLANE**
- A hand-drawn SVG tipping-bucket gauge (96×96) beside the headline word. If today is wet, it tips once every 3s with a 240ms clunk rotation and a droplet; if dry, it stands perfectly still.
- Headline: Cormorant Garamond 600, 58px, ink (open) or slate (closed).
- Two body lines in Spectral 17px.
- A seven-day ledger row: mono label **THIS WEEK**, then letters S M T W T F S with a dot beneath each — filled `#21262e` for rain, hollow ring for dry; today's letter circled in stamp red. Legend underneath, mono 10px: **"filled = it rained here"**.

**Copy, OPEN state:**
- Headline: **OPEN TODAY** (stamp-red)
- "Rain recorded from 06:52. We opened when the first drop struck the wellhead."
- "Doors are open now — last customer at dusk. Come in out of it; the kettle is on."

**Copy, CLOSED state:**
- Headline: **RAIN-BOUND · CLOSED TODAY** (slate)
- "The gauge said dry from dawn to dusk. No rain, no shop — that is the whole arrangement."
- "We expect water again on {Next Day, D Month}. We will be here by the first drop."

**Open/closed algorithm (deterministic, stable all day):** compute `dayOfYear` in the visitor's local timezone; `h = ((dayOfYear * 137) % 97) / 97`; wet if `h > 0.42`. When open, set a fictional start time from `(dayOfYear * 53) % 60 + 30` minutes past hour 5–8 and render it as the "recorded from" time. When closed, scan forward up to 14 days with the same rule for the next wet day and format it as a weekday plus date; if none found within 14 days (astronomically unlikely), fall back to the text "we don't know — watch the wellhead". The ledger row uses the same rule for the previous six days.

### 4 — Finding us
Cream-free, dark section on `#0e141b`. Heading Cormorant 52px cream: **Finding us.** Sub-head Spectral italic 22px mist: **"There is no sign. There are three signs."** Above the columns, an address block in Cormorant 34px brass: **No. 9 Copperlane · Courtyard side.**

Two columns, gap 80px. Left = map; right = steps.

**Map**, SVG 620×500, drawn as an old town plan: cobble streets as 3px strokes `#7d93a8` at 45%, blocks filled `#1b2530`, courtyard hatched in moss green, a wellhead circle, seven short stair ticks, and a grey door rectangle. Annotations in IBM Plex Mono 11px: **WATCH TOWER**, **COPPERLANE**, **COURTYARD**, **WELLHEAD**, **MARLOW & SONS — BAKERY**, **STAIRS, SEVEN DOWN**, **GREY DOOR**. A small compass rose reads "N". On section entry, a dashed brass route path from the tower to the grey door draws itself over 2600ms (`stroke-dashoffset`), then drifts continuously at 8px/s. Markers pop in sequentially, 320ms apart starting at 400ms after the draw begins: pulsing dot on **You are here**, then bakery, wellhead, stairs, door.

**Steps (right column)**, each an item with a large Cormorant numeral and Spectral body; hover lifts the text to `#ffd9a0` and simultaneously enlarges its matching map marker to 125% with its label fading in:
1. **Enter the archway beside Marlow & Sons, the bakery that smells of cardamom.** The arch is easy to miss because it looks like a doorway until you walk into it.
2. **Cross the courtyard to the wellhead. The stairs are behind it — seven steps down. You will feel the cold before you see them.**
3. **Follow the lamp to a grey door. No bell; the bell broke in the flood year. Push, and go down.**

Below, separated by a brass hairline: **"No phone, no sign, nothing to photograph. If you are certain we are open and cannot find us, stand under the eaves at No. 9 and knock twice on the downpipe. Someone will notice."** Then mono 12px mist: **"80 paces from the clock tower. 7 steps down. Roughly 4 seconds of rain behind you."**

### 5 — Inside (parallax room scene)
Section 1440×760, background `#0e141b`. Built entirely in CSS/SVG on three parallax layers that shift up to ±26px with scroll and ±6px with pointer: **back** = brick arch ceiling (repeating-linear-gradient in `#3a2f2b`/`#2a211d`, arched mask), a low round window well showing grey sky with three rain streaks falling behind it; **middle** = four bookshelves as rows of div-drawn spines — widths 8–22px, colours sampled from the palette's muted range plus occasional `#f0b264` and `#55684f`, each spine carrying a 1px cream title line; **front** = two hanging bulbs on cords with radial glows (`#ffd9a0`, blur 60px) that flicker subtly (opacity 0.86–1.0, randomised every 700ms), an oak table `#2a211d`, three stacked book slabs, and a cat curled under the table whose silhouette scales 1.00→1.025 over a 3.4s breath cycle.

Heading Cormorant 48px: **Down seven steps.** Body Spectral, 62ch: **"The ceiling is brick and low enough to remind you of it. Nine hundred books, four lamps, one window the size of a dinner plate. Rain arrives here as a sound behind the wall and a drop or two past the wellhead, if the wind is from the north. Nobody hurries anybody."** Beneath, a row of three mono figures: **912 BOOKS · 3 ARMCHAIRS · 1 CAT (SPOUT)**.

### 6 — On the table by the door
Three cards, 320×420 each, gap 40px, on paper cream with deckled top edge and a fine grain. Each holds a CSS-drawn cover: flat colour block, brass rule, title in Cormorant, author in mono 11px. Hover: card lifts 8px, shadow deepens, and a **paper slip** slides out from behind the cover to the right (translateY/X none — simply 20px down) over 180ms revealing an italic first line in Spectral:

- **The Cartographer's Cough** — Ilse Brandt — *"A mapmaker spends forty years correcting a coastline that keeps its own counsel."* Slip: **"He drew the harbour nine times and drowned nine times."**
- **Small Weather** — T. Okonkwo — *"Nine hundred days of rain, kept by a lighthouse keeper who was not writing a diary."* Slip: **"The wind came from the south and stayed."**
- **What the Gutter Keeps** — Marguerite Vell — *"Poems found in a downpipe, returned to their owners."* Slip: **"Everything I said to you arrived somewhere else."**

### 7 — House rules
Narrow centred column, 620px. Heading Cormorant 34px cream: **House rules.** Five lines, Spectral italic 19px, each preceded by a small brass raindrop glyph and separated by dotted hairlines; reveal one by one on scroll, 90ms stagger:
1. Rain is the only reason we open.
2. Wet coats go on the hook, not the shelves.
3. Read here as long as you like; buy one or none.
4. No umbrellas indoors — the floor is already wet enough.
5. Say nothing to Spout about the cat.

### 8 — Footer (height 260px)
`#0e141b`, brass hairline top, a repeat of the eaves/gutter silhouette at its upper edge with the same randomised drip animation for motif continuity. Three columns: left **"Under the Eaves"** in Cormorant 26px + "No. 9 Copperlane, Courtyard side"; centre **"Open when it rains · first rain to dusk"**; right a bordered mono button **CHECK TODAY AGAIN** that scrolls back up and re-thumps the status card's stamp animation. Centred closing line, Spectral italic 17px mist at 60%: **"If you can read this, you are dry."**

---

## Timing budget (everything plays out well under 5 minutes)

One-time intro on load, 0–2.8s: sky gradient fades up over 900ms; rain canvas begins at 300ms and ramps to full by 1.4s; eaves silhouette slides down from -40px over 700ms with ease-out; sign text tightens letter-spacing from `.28em` to `.14em` while fading in, 400–1600ms; scroll cue appears at 2.0s; **status card stamps in at 1.8s** — scale 1.15→1 with a −3deg settle over 220ms plus an ink-bleed text-shadow bloom fading over 500ms. Everything after this is either scroll-triggered or an ambient loop (rain, drips, lamp flicker, gauge tip, cat breath, map dash drift).

Scroll reveals: IntersectionObserver at 15% visibility; children fade + translate 18px upward, 600ms ease-out, staggered 90ms. Map path draws once, over 2600ms, on first view only.

Accessibility / performance: `prefers-reduced-motion` freezes rain as static faint diagonal streaks, disables parallax, flicker and the gauge tip, and shows the map path fully drawn. Rain intensity toggle is available in the footer as a small mono switch labelled **RAIN: HEAVY / LIGHT**, halving drop count for weaker machines or quieter browsing. Canvas capped at devicePixelRatio 2; all drip/flicker timers randomised so nothing pulses in unison.

---

## The brief, checked

- **Open today?** Answered twice — the stamped status card in the hero (with start time when open, next rainy day when closed) and again via nav "Open Today" and footer "Check today again". A seven-day ledger backs up the claim; both states are fully designed.
- **How to find it?** A dedicated section with the address set large, three sensory walking instructions, an illustrated hand-drawn map whose markers light up as you read each instruction, plus a knock-twice-on-the-downpipe fallback for anyone still stuck.
- **Damp, quiet, safe-in-here feeling** comes from rain on the glass at first paint, cool blue-grey above and amber below, low-ceilinged brick inside, and paper-cream surfaces that feel handwritten rather than designed.
