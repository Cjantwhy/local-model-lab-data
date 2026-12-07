# Ada's Balcony Garden — Design Spec

## Concept

A GeoCities-era personal homepage, photographed by time. The page opens at peak 1997 optimism: loud cyan-and-magenta web-safe colours, beveled borders, a hit counter with pride of place. Over three minutes the same DOM becomes an artefact: sun-bleached paper, then moss claiming the corners, then letters literally falling out of the sentences, then a collapsed layout whose fragments still hold one small sentence about light and persistence.

The surprise is the **cursor**: every pass of the mouse carves a soft-edged patch back to day-one brightness — crisp text, saturated green — before it browns again within five seconds. The visitor physically handles the nostalgia; they are also the wind that keeps eroding it.

## Mood, palette, type

Faded greenhouse and photocopy: damp moss, tobacco paper, dying CRT phosphor.

| Role | Fresh (t=0) | Ruin (t≥180s) |
|---|---|---|
| Paper | `#FFFDF2` | `#C9B67F` with stains `#A2854F` |
| Ink | `#14213D` | `#6A5C42` |
| Title bar gradient | `#0000AA` → `#1B9AF7` | `#4B4A5E` → `#7C8A93` |
| Accent magenta / cyan | `#FF3E9A` / `#00C2D1` | same at 40% saturation |
| Leaf green / moss | `#8CC63F` / — | `#4A7A2B`, tips `#7FA650`, shadow `#2F4A22` |
| Terracotta / sun | `#C1553B` / `#FFD166` | dusted with `#8A7A62` |
| Vignette | none | `#2A231B` @ 55% |

Fonts (Google Fonts): **Silkscreen** for the title bar, section headers and nav; **Courier Prime** for all body copy (crisp when new, typewriter-warm when yellowed); **Cormorant Garamond** italic for the closing line only. Hit-counter digits in Silkscreen on black with `#00FF66` glow.

## Composition (fixed 1440×900 stage, no scrolling)

- Body background: flat `#2A3127`, with a soft radial light behind the window (`rgba(255,240,200,.10)`).
- **`#window`**: 1180 × 780 px, centred at x=130, y=46. Background paper colour above. 3px `outset #C0C0C0` border, drop shadow `0 18px 40px rgba(0,0,0,.45)`.
- **Title bar** (inside window, height 46px): the gradient above; "Ada's Balcony Garden" in Silkscreen 17px white with a 2px hard shadow `#00004C`; at right three 20×18 beveled buttons drawn with CSS (`_`, `□`, `✕` glyphs). Below it a 26px toolbar strip, `#E6E2CF`, Silkscreen 11px: *"Best viewed in Netscape Navigator at 800 x 600 — last updated June 14, 1997"*, with one blinking yellow **"NEW!"** chip after "Garden".
- Content area: CSS grid, padding 18px, gap 16px, columns **250px | 1fr | 300px**.
  - **Left column**: header rule "Wander Through"; nav list of five links (Silkscreen 12px, underlined, magenta visited state); an "Under construction" note with a CSS-drawn striped barrier bar; the hit counter box: label *"You are visitor number"*, black inset panel with seven digits `0031847`, caption *"since June 1997"*; below, a webring badge — outlined rectangle reading *"BALCONY GARDEN WEBRING"* over *"Prev | Random | Next"*.
  - **Centre**: an ASCII-ish `<hr>` of repeated `~` characters; heading "Hello, neighbour!"; the self-introduction (three short paragraphs); then the balcony drawing in an inline SVG 430 × 300: window frame lines, a horizontal railing of vertical balusters, three terracotta pots, two monstera leaves with notches, one hanging pot with trailing ivy, a watering can tilted spout-down, and a half sun behind the rail. Caption under it, Courier Prime italic 12px: *"Fig. 1 — my railing, drawn in Paint Shop"*.
  - **Right column**: "Blooming this month" card (5 list rows, each with an 10×10 colour swatch); then the guestbook card: heading, three entry cards (author/date line + message), and a form with labels Name / E-mail / Message, a textarea, a beveled **Send it!** button, and small print beneath.
- **Status bar** (window bottom, 28px, `#DCD8C4`): left-aligned Courier Prime 12px *"Ada's homepage — file:///c:/garden/index.htm"*.
- **Age counter**: separate element pinned to the viewport bottom-right (right 20px, bottom 16px), Cormorant Garamond italic 15px, cream `#EFE7D2`, text-shadow for legibility. It is *not* inside the window and therefore never tilts or fades — an inscription outside the ruin.
- **Overlay stack**, all sized to `#window` coordinates: `#vines` (SVG), `#dust` (Canvas, full stage), `#fresh` (clone of the page, masked), `#final-line`.

## All visible copy

Intro paragraphs:
1. "I am Ada. I live on the fourth floor with a balcony that is nine tiles wide and gets sun from seven until nearly nine."
2. "Everything here began as one tomato seedling I refused to stop watering. The ivy was a gift; the fig was an accident."
3. "Please be gentle with the climbing plants. They have had a difficult winter and they are doing their best."

Nav: "About Ada" · "My Balcony" · "Seed Swap Club" · "Cat Photos (coming soon)" · "Sign My Guestbook". Under note: "This page is hand-coded. Please do not view it in a frame."
Counter block: *"You are visitor number 0031847"* / "since June 1997" / badge text as above.
Blooming list: "Tomato 'Sungold' — first fruit the size of a marble"; "Sweet pea 'Pink Marina' — six stems, cut them for me please"; "Basil 'Genovese' — very fragrant, mostly to itself"; "Mint — too much. Always too much."; "Marigold — keeping the aphids polite."
Guestbook: heading *"Sign my guestbook!"*; entries — Miriam, 12 Jun 1997: "Ada your mint has colonised three flats now. Beautiful."; Tomasz, 3 Aug 1997: "The fig finally took root! I am so pleased for you."; Anonymous, 19 Nov 1997: "is anyone still reading this page". Form small print: "Please no web addresses here, thank you." Footer mail link: "ada at balcony dot garden — no spam please".
Closing line (Cormorant Garamond italic 20px, `#F3EAD6`, centred in the stage, letter-spacing .04em): **"Nothing here was permanent — except the ivy, which only ever wanted light."**

## Time behaviour (all values are continuous functions of elapsed seconds; no step changes)

Global easing helper: every variable below is computed per frame from `t` with a smoothstep, so phases overlap and blend.

- **0–45s "new → faded"** (`fade = t/45`). Paper interpolates to `#EDE2BC`, ink to `#6B5B3E`, title gradient desaturates toward the right-hand column of the palette; content gets `filter: sepia(fade*0.7) contrast(1-fade*0.12)` and a 0→0.4px blur at the very end. Two overlays fade in together, both masked out by the cursor blobs: (a) *paper grain* — an inline SVG `feTurbulence` layer at opacity `fade*0.5`, plus four hand-placed radial "tea stains"; (b) *CRT* — 3px scanline gradient, green-tinted bloom in the top-left, and a vignette reaching `rgba(42,35,27,.45)`. Text-select highlights and link colours drift to olive.
- **45–135s "moss"** (`grow = (t-45)/90`). A vine system is generated once at load: 8 main tendrils starting just outside each window corner, each a sine-perturbed polyline (~600px), plus branches that snap to the *measured* bounding-box edges of `#intro`, the balcony SVG frame, both right-column cards and the counter box. Rendered as SVG paths with per-path stroke-width 3–7 and gradient strokes (`#2F4A22`→`#7FA650`). Growth is `stroke-dashoffset` driven by `grow`; leaves are ellipse clusters whose scale animates in when their arc position is reached, staggered over the same window. Moss blotches (soft radial blobs) fade under each element edge to opacity 0.75 between 90s and 140s. Vines also creep across the title bar's lower edge and down both side borders.
- **105–180s "letters fall"** (`loose = (t-105)/75`). At init, JS wraps every character of the centre column, right column and nav in a `<span>` inside `#window` only (never in `#fresh`). Each span gets a threshold sampled from `loose`, biased so intro text goes first, headers last. When passed, the glyph becomes absolutely positioned and falls with ease-in gravity plus random rotation (`-70°…70°`) over 2.4–3.8s, landing in a pile: x near its column centre ± noise, y between the bottom of the content area and just above the status bar, height following a Gaussian profile peaking under the left third (~64px high). Landed glyphs keep colour `#5E5140`, opacity 0.9, and stop; total capped at ~260 characters. Behind them a Canvas layer paints an expanding dust mound (`rgba(138,122,98,.35)` ellipses) from 130s onward. Vacated text leaves faint ghosts: the original span colour drops to `rgba(20,33,61,.07)`.
- **165–180s "ruin"** (`slip = smoothstep((t-165)/15)`). `#window` rotates to `-2.4deg`, translates `(14px, 26px)`. Each content block has authored slip values (e.g. left nav: `translate(-38px, 70px) rotate(-7deg)`; guestbook card 2: `translate(52px, 96px) rotate(4deg)` and clipped by the window's `overflow:hidden`); they interpolate with per-element stagger of up to 6s so pieces slip at slightly different moments. Some elements fade to 0.3. Two crack polylines stroke-dashoffset in across the paper. The balcony SVG loses one pot (opacity → 0, translate down) and its sun rotates out of frame.
- **178–192s**: the closing line fades from opacity 0 with an 8px blur resolving to sharp; it then holds indefinitely.
- **Hit counter**: increments by 1 every 9 seconds until t=95s, then freezes; at ruin time its last digit detaches and drops into the pile.
- **Bee detail**: a tiny bee travels a figure-eight path inside the balcony SVG for the first two minutes (CSS/JS along an SVG path), slows from 120s, and settles motionless on a leaf by 150s — later than most of the text.

## Cursor wipe (requirement 7)

`#fresh` is a JS clone of `#window` made once at load, positioned identically above it, `pointer-events:none`, never given moss, falling letters or slip transforms; only its counter/age digits are synced each frame so patches stay truthful. It carries `mask: url(#wipeMask)`. The mask is an SVG containing up to 14 `<circle>`s filled with a radial gradient (white core → transparent edge). Mouse movement (throttled to one blob per 90ms, or on mousedown always) adds/recentres a blob at radius 0 growing to 130px in 350ms; after a 3.2s hold it shrinks to 0 over 1.8s and is recycled — total ~5.4s of "new". Idle for 6s: mask empty, page fully aged again.

## Finishing details

Custom cursor: an inline data-URI watering can (16px). Selection colour `#FF3E9A` on cream. Link hover shows a 1px dotted underline offset 3px. Everything is capped at one rAF loop; the vine and dust layers are sized to device pixel ratio once. All motion finishes by 3:12, well inside five minutes.

## Requirement check

1 — title bar, intro, SVG balcony, blooming list, hit counter, guestbook with three fake entries, all present verbatim above. 2 — `fade` completes exactly at 0:45 with paper grain + CRT textures. 3 — moss growth runs 0:45→2:15 from the four corners onto element edges. 4 — characters loosen and fall from 1:45, piling at the content floor by 3:00. 5 — window and blocks tilt/slip/clip to ruin, closing line fades in centred at ~3:06–3:12. 6 — every value is a smoothstep cross-fade with overlapping windows; no discrete swaps. 7 — masked fresh clone wiped by cursor blobs, restoring for ~5s. 8 — bottom-right "This page is **X** years old", X = elapsed real seconds, updating once per second.
