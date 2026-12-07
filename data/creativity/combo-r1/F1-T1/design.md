# Under the Eaves — Homepage Design Spec

*(Requirement references are marked inline as Req N.)*

---

## 1. Concept

The page behaves like the shop's street-level window: you look *in*, and the weather between you and the glass is real-time and in your control. The core idea is **weather as a business hour** — the bookshop literally cannot open unless the sky does, so the whole site has two moods rather than one theme.

Three things should surprise the visitor:

1. **The cursor is the cloud.** Moving down the hero doesn't reveal content — it *changes the weather*. The rain thickens from mist to a visible downpour, and the shop's status card names the intensity out loud ("Mist", "Drizzle", "Steady rain", "Downpour"). Raindrops also bend gently away from the pointer within a 60px radius, so it feels like the sky is dodging you rather than just counting drops. *(Req 1)*
2. **The toggle relights everything.** Flipping to Clear doesn't stop an animation — it swaps a full token set: ink night becomes sun-bleached paper day, text inverts, and a script line — "Come back another day" — appears beside the shop name as if someone wrote it on the glass. *(Req 3)*
3. **The map is traced, not displayed.** The walking route draws itself behind a travelling ink nib when scrolled into view, with hand-written margin notes that pop in like someone annotating a printed map. *(Reqs 6–7)*

Page order: Header → Hero (with Open Today card) → drip divider → Rainy-day picks → drip divider → Find us + route map → Footer. Total authored animation runs well under five minutes; nothing loops more than twice before settling into subtle ambience.

---

## 2. Mood, palette, typography

Mood: wet stone, lamplight, quiet authority. Nothing glossy — every surface has a grain or hairline.

**Rain (default) state — `body.is-rain`**
| Role | Hex |
|---|---|
| Background | `#1b2430` *(Req 8)* |
| Deeper panel / footer | `#141b25` |
| Card surface | `#232f3d` |
| Hairlines & borders | `#36455a` |
| Body text (off-white) | `#f2ede3` *(Req 8)* |
| Muted text | `#9fb0c1` |
| Accent amber | `#e8a85a` *(Req 8)* |
| Book-paper reveal colour | `#efe4d1` |

**Clear state — `body.is-clear`**: background `#f3ead9`, deeper panel `#e7dcc8`, card surface `#fbf6ec`, hairlines `#d6c8b0`, body text `#2a231c`, muted `#7b6f5f`, accent stays `#e8a85a` but darkened for contrast to `#c9812f`. All colour changes transition 600ms ease (background-color, color, border-color set explicitly per element — do not rely on variable interpolation).

**Typography**
- Headings / display: **Fraunces** (Google Fonts), weights 400 & 700.
- Body & UI: **Inter**, weights 300/400/500/600.
- Handwritten annotations only (map labels, script line): **Caveat**, weight 500 — never used for body copy. *(Req 8)*

Type scale: H1 108px / lh .95; section H2 56px / lh 1.05; eyebrow 12px Inter 600, uppercase, letter-spacing .3em; card title 24px Fraunces 700; body 15px Inter, lh 1.65.

---

## 3. Header (fixed)

Height 72px, transparent over the hero; after 200px of scroll it gains `#1b2430` at 92% with a 1px `#36455a` bottom hairline and 8px blur. Left: SVG monogram — an arch outline in amber containing one drop that falls and fades every 6s. Right: links **Picks** / **Find us** (Inter 13px, uppercase, tracking .18em) with animated underlines, then a status chip mirroring the card ("Today: Rain" with pulsing dot).

---

## 4. Hero *(Req 1–2)*

Full viewport height; content column centred, shifted up 40px.

- **Canvas rain** — full-screen, `position: fixed`, behind all text in stacking order but above section backgrounds so drops read as foreground weather. Pointer-events none.
- **Rain system**: drop count interpolated from pointer Y — at top of viewport 90 drops, bottom 980 (never zero, so the sky is always alive). Angle shifts from −8° to −22° toward the bottom; streak length grows with intensity. Default when the pointer hasn't moved or has left the window: "Steady rain" (560 drops). Drops reaching 82% of viewport height within the first screen spawn a splash ring that expands and fades in 320ms (max 40 concurrent splashes). Below the fold there are no splashes. Cap devicePixelRatio at 2, single animation loop.
- **Kicker** above the name: `Six steps below the old town · No. 9 Candlewright Lane` — Inter 12px uppercase, tracking .3em, muted.
- **H1**: `Under the Eaves` — Fraunces 700, off-white, letter-spacing −.02em. *(Req 2)*
- Under it a 180px amber hairline with a small rotated square (diamond) at centre.
- **Tagline** (authored): `The doors open when it rains.` — Fraunces italic 30px, muted colour.
- **"Come back another day"** *(Req 3)* sits immediately right of the H1, baseline-aligned, Caveat 42px amber, rotated −3°, hidden in rain state; enters with a slide-from-right + fade over 450ms delayed 250ms after switching to Clear.
- **Bottom-left**: scroll cue — thin vertical line that grows and retracts on loop plus `Scroll for the route down` (Inter 11px, uppercase).

**Open Today? card** *(Req 3)* — bottom-left of hero at x=96px, 88px above the fold, width 340px. Styled as a hanging enamel sign: `#232f3d` surface, hairline border, 3px radius, two small screw dots top corners, inner amber hairline inset 7px.

- Eyebrow: `OPEN TODAY?` with an 8px pulsing amber dot (2s loop).
- Status line 1 — rain state: **`Today: Rain — Open`**. Sub-line: `Kettle's on. Last visitor leaves at seven.` Footnote: `Lower your cursor — the sky is listening.` A small readout under it shows the live band name in amber: `Mist` (0–25% of viewport Y), `Drizzle` (25–50%), `Steady rain` (50–75%), `Downpour` (75–100%), crossfading 200ms.
- Status line 2 — clear state: **`Today: Clear — Closed`**. Sub-line: `The awning's up. The kettle's cold.` Footnote: `Switch us back and we'll open right away.` Pulsing dot turns hollow/static; readout replaced by nothing.
- **Toggle**: two-option pill switch, 168×40, labels `Rain` (three drops icon) / `Clear` (sun-ray icon), sliding amber indicator, keyboard-focusable radiogroup with visible focus ring.

**Switch transition**: on to Clear — rain spawning stops immediately so existing drops fall out (~900ms), canvas fades 500ms, two soft skewed light shafts fade in over the hero at 18% opacity, token colours brighten 600ms, script line writes itself in. On back to Rain — a single 90ms white flash at 40% opacity (lightning), then rain re-seeds and grows from 90 drops over 1.2s. Every copy instance on the page swaps with it: header chip, status card, footer note. *(Req 3)*

---

## 5. Rainy-day picks this week *(Req 4–5)*

Eyebrow `Shelf 3 · chosen by Ingrid on Tuesday`; H2 exactly `Rainy-day picks this week` (Fraunces 700, 56px); note beneath, max-width 520px: `We pick three a week, at the moment the roof starts drumming. When you come in, ask for them by number.`

Grid: container 1176px, three cards of 352px wide with 60px gutters; all stand on a "shelf" — an 8px `#33404f` bar with amber top hairline and a soft shadow ellipse under each card. Cards enter with fade + 14px rise staggered 90ms.

**Card A — `The Lamplighter's Alibi`**, author line `Marisol Wren`, meta `Mystery · 312 pages`. Blurb: `Every lamp on Candlewright Lane was lit at 9:04. Only one person could have struck the match early.`
*Cover style (Req 4):* Art-deco foil — ink vertical gradient, double rule frame inset 18px and 26px in amber at 60%, centred SVG lamp with seven rays and concentric arcs, title set small-caps across three lines. On hover a diagonal sheen sweeps the cover in 700ms.

**Card B — `A Field Guide to Waiting`**, author line `Petra Lund`, meta `Poetry · 96 pages`. Blurb: `Forty-one poems about buses that never come, kettles that boil over, and the particular patience of rain on a window ledge.`
*Cover style:* Riso two-colour on paper ground `#efe4d1` — an amber circle misregistered −7px behind a teal `#3f7b7a` circle, halftone dot overlay, hand-drawn wave lines in ink along the bottom third, title left-aligned bottom in Fraunces 28px ink.

**Card C — `Six Steps Down: A History of Old Town Basements`**, author line `Anton Fery`, meta `Non-fiction · 208 pages`. Blurb: `A footnoted love letter to the rooms under the rooms — bakeries, shelters, presses, and one very stubborn cobbler.`
*Cover style:* Cloth-bound slipcase — 6px twill stripes in `#2a3644`/`#243040`, blind-embossed amber rounded rectangle, a wax-seal circle at lower right bearing the monogram, title on an off-white tape strip with wide-tracked caps. Cover is inset 14px from card edges so sleeve edges show — visibly different silhouette.

Each cover also carries its shelf number (`01`, `02`, `03`) in amber Caveat at top-left.

**"Being opened" hover/focus** *(Req 5)*: the card container establishes depth (perspective ≈1400px). The cover is a layer above an inner page; on hover the cover rotates around its **left edge as spine** to roughly −72° over 550ms with an eased curve and a slight extra tilt so it isn't mechanical, while the inner page — warm `#efe4d1` paper with grain — fades in carrying a title-page block: the book's title in ink Fraunces, then `First edition · printed six steps below street level`, then the opening line of the blurb. A soft shadow gradient sweeps across the exposed paper left-to-right as the cover passes 30°. Card lifts 12px; an amber ribbon bookmark sways ±4° twice and settles. Under the card, a CTA fades in: `Ask at the desk — we'll hold it.` Keyboard focus produces the identical state.

---

## 6. Find us & route map *(Req 6–7)*

Eyebrow `Six minutes from Platform 3`; H2 `Find us`. Below it, three columns (widths 1fr each, 48px gaps), each fading in staggered:
- **Where** — `Candlewright Lane 9 — the unmarked green door beside Fournier's bakery.`
- **When** — `Rainy days only. 11 am to 7 pm. We close when the roofs dry.`
- **Sound** — `Ask for the small window at street level. You read better with traffic overhead.`

The map panel: 1176×540, surface one step deeper than background, hairline border, subtle paper grain and a low-opacity amber coffee ring in the lower-right corner.

Inside it, a hand-drawn SVG (all strokes round-capped, slightly wobbled paths so nothing is perfectly straight): mist-coloured building outlines at 35% opacity with diagonal hatch shading; the route as one continuous 3px amber path from the station to the door; labels in Caveat 20px — `Old Town Station` / `(Exit B)` beside a rounded square bearing an amber **B**; `Candlewright Lane` written along the street; small awning glyph with `Fournier's Bakery` and note `the green door is next door`; a gargoyle head silhouette marked `Gargoyle No. 4` with note `drips even in a drought` (one drop falls from it every 4s, always); `No. 9`; `six steps down →` beside four stair ticks; and the destination — an amber-outlined door glyph labelled `Under the Eaves` that glows softly once reached. A tiny compass rose reads `N`. Pencil margin note at lower left: `If it's pouring, take the left fork — the right one floods.`

**Draw-on-scroll**: an IntersectionObserver fires at 35% visible; a small ink nib travels the path while stroke-dashoffset animates to zero over **2.6s ease-out**, so the line appears traced rather than revealed. Landmarks fade-and-rise on timers matched to when the nib passes them (400 / 850 / 1300 / 1700 / 2100ms), and the destination door glows with a 600ms amber bloom at 2.6s. A text button beneath reads `Trace it again ↺` and replays the whole sequence from zero. In Clear state, the gargoyle drip stops and one extra Caveat note appears in amber: `Not today — but I'll remember the way.`

Footer (`#141b25`): monogram, `Under the Eaves · No. 9 Candlewright Lane`, line `If you can read this, it's raining where you are.` (swaps in Clear state to `It isn't raining here either.`), a small amber chip `Open in rain only`, and a back-to-top link.

---

## 7. Finishing details

Custom selection colour (amber ground, ink text); thin styled scrollbar (amber thumb on `#1b2430`); drip divider between major sections — a hairline amber rule from which three drops fall into the next section every 3s; paper grain generated in code (SVG noise) rather than images; focus rings identical to hover affordances everywhere; all colour/type tokens defined once so both states stay in sync across header, card, picks shelf and map. With `prefers-reduced-motion`, rain renders as a single static frame of streaks, the map shows fully drawn at once, and no element loops or sweeps.
