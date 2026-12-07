# Under the Eaves — Homepage Design Spec

## 1. Concept

The page is not *about* a rainy bookshop; it is the inside of one, seen from just under the eaves of an old building on a wet day. Everything cold and blue belongs outside; everything amber belongs to the shop. **The single most important idea: the status of the shop is rendered as light.** If it has rained today, a warm lamp burns below the fold and its glow washes up through a floor grating into the hero — the page itself is lit. If it hasn't rained, no lamp exists anywhere on the screen; the only warm things are small printed details, like a candle seen through a window from the street.

Two facts must be unavoidable: **are we open today**, and **how do you find us**. The status sits in a hanging brass plate visible without scrolling (and repeated in the footer). Directions get their own ink-drawn map section. Everything else — the ledger, three books on the shelf, the smell joke — is atmosphere that rewards staying.

Signature surprises: (1) the scroll is measured as a *descent*, with a brass depth gauge on the left counting down to **−6.5 m**; (2) the status plate physically hangs from two chains and sways when the pointer passes; (3) the shop's "weather ledger" page is the one bright, paper-cream surface on the whole site — reading it feels like leaning over a lectern under a lamp.

## 2. Mood, palette, type

Damp, quiet, low light. Nothing pure black, nothing pure white; every warm colour sits inside a faint amber bloom.

| Role | Hex |
|---|---|
| Wet stone base / page background | `#0E1216` |
| Wall shadow, deep recess | `#141A20` |
| Mid stone, panel fills | `#1C232B` |
| Cold rain blue (rain, "closed" text) | `#8CA0AE` at 15–45% opacity |
| Lamp amber (glow, links, OPEN state) | `#F0A83C` |
| Lamp core / highlight | `#FFD79A`, hottest `#FFF1CE` |
| Brass rules, borders, pins | `#B98A45` |
| Paper cream (ledger only), body text | `#EDE3CF` |
| Muted secondary text on dark | `#96A2AC` |
| Ink on paper / oxblood stamp accent | `#2A2118`, `#6E2F2A` |

Type (Google Fonts CDN, serif fallbacks): **Cormorant Garamond** 300/600 + italic for display and the big status word; **Spectral** 300/400 + italic for all body, UI and letterspaced small-caps labels; **Caveat** 400 for handwriting (ledger lines, chalk notes, shelf tags).

## 3. Global atmosphere layers (all viewport-fixed)

1. **Background wash** — layered radial gradients: a cold `#8CA0AE` bloom top-left at 6% and, *only when open*, the lamp bloom centred at x=50%, y=112%, radius ~780px, amber at 22%.
2. **Rain canvas** — one full-viewport `<canvas>`, z-index above background, below content: ~340 streaks (1×14–34px), velocity 700–1250 px/s, wind drift `-0.35 → +0.35` following pointer x. Colour `rgba(196,214,228,0.10–0.32)`.
3. **Foreground rain** — a second sparse canvas layer above text: 14 wide, blurred, 8% alpha streaks that pass over content for depth.
4. **Vignette + eaves** — an SVG dark band across the top (full width, ~90px tall) with a slightly scalloped bottom edge; below it a soft 60px shadow gradient so no element is ever fully bright. Corners vignetted at 18%.
5. **Drips** — three fixed x positions along the eaves drop a single bead every 4–9 s (randomised); a 320ms stretch-fall, then a small ripple ring at the bottom edge of the hero.
6. **Depth rail** — left, x=64px: a 1px brass line from y=140 to y=820 with ticks every 130px labelled `0 m`, `−1.5 m` … `−6.5 m` (Spectral 11px, ls .2em, `#96A2AC` 55%). A small amber lamp dot travels down the line with scroll progress; fades in after 300px of scrolling.
7. **Control cluster**, bottom-right (x=right 48, y=bottom 40): one brass switch, "RAIN · drizzle / steady / heavy" cycling on click, and a separate sound toggle rendered in Caveat: "rain on the yard". Sound is WebAudio-generated filtered noise + occasional drip; **off by default**, starts only on click.
8. `prefers-reduced-motion`: rain becomes 40 static hairlines, no drips, no sway, reveals become instant fades.

## 4. Section 1 — The Street (hero, 100vh)

Composition at 1440×900:

- **Title block**, left-aligned at x=132, y≈250: `Under the Eaves` in Cormorant Garamond 600, 104px, ls −0.02em, colour `#EDE3CF`, with a soft upward amber text-shadow when open. Below it, Spectral italic 19px/1.7, max-width 520px:
  > We open when it rains. Come in out of the weather — down here the paper is dry.
- **Address line**, x=132, y≈470, Spectral 11px uppercase ls .28em `#96A2AC`:
  > No. 9 Kettleman's Yard · Old Town · one flight below the street
- **Floor grating**: centred at bottom of hero, 360×84px — CSS slats over a hot amber gradient; when open it emits a 700px soft glow and casts a mirrored reflection onto an 120px "puddle" strip along the bottom edge (blurred vertical flip + three slow ripple rings scaling out every 3.5s). When closed, the grating is `#141A20` with only a 4% cold sheen.
- **The hanging plate** — status card, x=900–1280 (380×300), suspended from two 1px brass chains running off the top edge; border-radius 2px; background `#141A20`; 1px border `rgba(185,138,69,.45)` when open / `rgba(140,160,174,.3)` when closed. Contents, top to bottom:
  - Spectral 11px uppercase ls .22em: `{WEEKDAY} · {DATE} · {x.x} MM SINCE DAWN` (dynamic)
  - Small lamp glyph (SVG bulb + bloom) **only if open**
  - The status word, Cormorant Garamond 300, 76px: `Open.` or `Closed.`
  - Spectral italic 15px/1.65:
    - *Open:* "It is raining on Kettleman's Yard, so we are unlocked from a few minutes after the rain starts until seven in the evening."
    - *Closed:* "No rain fell here today, and so the door stays barred. The ledger has rain coming again in {n} days — {DAY}."
  - Hairline rule; two rows: `DOOR` / `unlocked until seven` (amber) or `barred`; `NEXT OPEN DAY` / `{Day}, {date}`
  - Link, Spectral 12px uppercase ls .2em amber, underline on hover: "How to find the door →" (smooth-scrolls to Section 3)
- **Scroll cue**, centred at y=800: "six steps down" (Spectral 12px ls .3em uppercase, `#96A2AC`) with a 12px chevron bobbing on a 2.4s loop.

## 5. Section 2 — The Ledger (band ~700px tall)

The one cream surface: a 1000px-wide sheet, background `#EDE3CF`, rotated −0.35°, with soft inner shadow and two faint coffee rings (radial gradients in `rgba(42,33,24,.10)`). Above it, on the dark, heading in Cormorant Garamond 600 italic 44px cream: **The rule of the house**, then Spectral 17px/1.85, max-width 680px:

> Our grandfather kept the first ledger and wrote only weather in it — one line a day, nothing else about anybody. When a line ended with the word *rain*, we unlocked the door. When it ended with anything else, we did not. We have never once argued about it.

Below the heading, on the sheet: seven columns (96px each) of ruled cells — yesterday through the next five days. Each cell: date number (Spectral 10px uppercase ls .2em `#2A2118` at 70%) and the condition in Caveat 27px (`clear`, `haze`, `drizzle`, **rain**, *downpour*). Today's cell has a slightly damp background (`rgba(42,33,24,.06)`) and is encircled by a hand-wobbled ink ellipse that draws itself over 900ms on scroll-in. Wet days are in ink `#2A2118`; dry days in `rgba(42,33,24,.5)`. Under the strip: "The last page of the ledger. Today is circled." (Caveat 20px), and a text button styled as an underlined Caveat link: **"see the month as written"** → expands a calendar grid for the current month over 420ms; rainy days carry an amber-ink dot, dry days a hollow circle, today an outlined square. Legend below: "● rain   ○ dry". Italic footnote on the sheet: "* A ledger is not a forecast. It is only what it says."

## 6. Section 3 — Finding the door (~900px tall)

Two columns: **map (left, 720×540)** and **steps (right, 480px wide)**, gutter 72px, x=132 to 1308. Heading across both, Cormorant Garamond 600 44px: **Finding the door**, subhead Spectral italic 18px: "The street looks like an ordinary street until it doesn't."

**Map**: hand-inked top-down plan in SVG — stroke `#96A2AC` at 55%, hairlines, diagonal rain hatching in the alleys, paper texture from a noise-free CSS gradient. Elements: Amberwell Square (hatched rectangle), the cathedral footprint with a small tower circle, a "dry-goods stall" tick, Kettleman's Yard as a narrow wedge, a green door drawn flat `#4E6B4F` marked *no handle*, and the tannery wall as a thicker double line. A dashed route path from the cathedral to the stair draws itself with stroke-dashoffset over 2.4s when the section enters view. Five numbered brass pins (`#B98A45` circles, 26px) sit on the route; hovering or focusing one raises its label ("ninety paces", "the blank board", "nine more paces") and highlights the matching step at full opacity while others drop to 40%. Includes a compass rose marked `N` and a scale bar labelled "twenty paces".

**Steps** (each: brass numeral in Cormorant 28px + Spectral 16px/1.75, generous 28px gaps):
> 1 — Come out of the north door of the cathedral and walk away from it until the sound of the square stops. Ninety paces.
> 2 — At the dry-goods stall, look for a sign that says nothing at all: a board whose letters have been sanded off.
> 3 — Turn into the gap on its left. It is Kettleman's Yard, and it is narrower than it looks from the street.
> 4 — Halfway down you will pass a green door with no handle. Keep going. Nine more paces.
> 5 — The stair is behind the tannery wall: iron steps, a brass plate the size of a hand, and a lamp that only works in wet weather. Ring once. Then wait for the smell to arrive before you knock again.

**Practical column**, beneath the steps, Spectral 14px/1.8 with hairline dividers:
> From the cathedral — four minutes on foot
> Best approach — any door, in any rain
> If you lose your nerve — Kettleman's Yard smells of tallow and old glue. Follow it downhill.
> Last bus — the No. 12 stops at Amberwell Square until half past eleven.

## 7. Section 4 — On the shelf (≈760px)

Heading: **On the shelf this week**, with a Caveat subline "chosen by whoever is downstairs". Three CSS-drawn book spines/covers, each 210×300, standing on a thin brass shelf line, slight perspective tilt; covers use flat colours from the palette (`#6E2F2A`, `#4E6B4F`, `#1C232B`) with letterspaced Cormorant title text. Hover lifts the book 8px and warms its shadow (300ms).

- *The Rain Ledger* — M. Alderwey, 1931. "Sixty-one years of weather written down by a man who never mentioned anybody else." Tag: "Blue spine. Not for lending."
- *A Small History of Damp* — T. Rourke. "Mould, tide-marks and the people who came to love them." Tag: "Chapters smell faintly of the cellar. Sorry about that."
- *Letters Found in a Roof Cavity*, ed. H. Sennet. "Two hundred and four notes posted with no address; none of them later than Tuesday." Tag: "Someone has underlined page 61 twice."

## 8. Section 5 — The card / footer (≈420px)

A centred 760px panel, `#141A20`, brass hairline top border, containing the two facts again in one place:

> **Under the Eaves**
> No. 9 Kettleman's Yard · one flight down · behind the tannery wall
> Open on rainy days only — from a few minutes after the rain starts until it stops or we run out of lamp oil.
> `[ OPEN TODAY / CLOSED TODAY ]` · next open day: {Day, date}

Below, hairline, then two small columns (Spectral 12px ls .16em uppercase): left — "Ring once at the brass plate. We will come down."; right — "Ring again and we will pretend not to hear." Final line, Caveat 20px, `#96A2AC` 70%: "* A fiction kept warm for wet days. The rain on your screen is yours; the weather in here is only what today's date decides." Plus a live timestamp: "Weather check run at {HH:MM} on your clock."

## 9. Open / closed logic (must be identical across builds)

Use the visitor's **local** calendar date as seed; no network calls, so the answer is stable all day and identical for everyone on that date.

1. Build a hash from `YYYY-MM-DD`: `h = h*31 + charCode`, 32-bit signed.
2. Index into `['clear','haze','drizzle','rain','downpour','haze']` → **4 of 6 entries are wet**.
3. `isOpen = entry ∈ {drizzle, rain, downpour}`; rainfall mm: clear/haze `0.0`; drizzle `1.2 + (|h|%5)/10`; rain `4 + (|h|>>3)%7 . ?` (one decimal); downpour `18 + (|h|>>2)%9`.
4. Ledger strip and month grid use the same hash applied per date; next open day = first future date where `isOpen`, within 14 days (copy falls back to "soon" if none).

**Closed state styling:** remove every amber bloom, grating glow and lamp glyph; status word in `#8CA0AE`; plate border cold; add one Caveat chalk note under the plate: "the stair is dark — but you may look through the grating." Links stay readable (`#B98A45`). The rest of the page (ledger, map, shelf) renders identically so nothing feels broken.

## 10. Motion timeline

- **0–6 s intro:** 0.2s black hold → rain canvas fades in over 1.2s → eaves band slides down 30px and fades (700ms) → title words rise 24px with a blur-to-sharp stagger of 90ms each, finishing at 1.6s → address/strapline fade at 2.0s → the hanging plate swings in from 4° to rest over 1.8s with damping → *if open*, lamp flickers twice (120ms on/off/on) and reaches full glow by 3.4s; grating light rises with it. Scroll cue fades in at 4s and loops gently thereafter. All one-shot motion ends well inside five minutes; everything after is looping ambience or interaction-driven.
- **Scroll reveals:** each block translateY(18px) + opacity 0→1 over 700ms, `IntersectionObserver` at 15% visibility, staggered 80ms within a section, once only.
- **Pointer:** rain wind leans with cursor x; plates/panels tilt max 2° toward the pointer; ripples spawn on the hero puddle where clicked.

## 11. Finishing details & requirements check

A single condensation droplet that occasionally runs down the status plate when open; the brass depth rail reads `−6.5 m · the basement` in the footer; the cursor over links becomes a thin amber rule; the page never uses pure white or black; selection colour is `#F0A83C` on `#141A20`; rain canvas pauses when the tab is hidden and caps at ~60fps with devicePixelRatio clamped to 2.

Requirement mapping: **open today** — answered in the hero plate (word + sentence + door/next-day rows), proven by the circled ledger line, restated in the footer pill. **How to find it** — numbered steps beside an interactive ink map, plus approach notes and a repeat of the address in the footer. Rain-atmosphere on landing: rain canvas, eaves drips, puddle ripples, cold-to-warm palette shift, optional generated rain sound; safety inside: one cream lit reading surface, no fast motion, warm lamp glow anchoring the composition.
