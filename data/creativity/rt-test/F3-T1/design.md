# Ada's Balcony Garden — Design Spec

## 1. Concept

A GeoCities-era personal homepage that is *alive*, and then isn't. At 0:00 it is the most sincere page on the internet: saturated green-and-teal, one badly drawn sunflower, a hit counter, three guestbook fans. Over exactly three minutes the page undergoes entropy in four overlapping waves — paper yellows, moss colonises it from the corners, letters shake loose and fall into a heap, then the whole layout slides apart into fragments. A single line appears in the rubble.

The surprise is two-sided. First, decay reads as *care*: the vines trace the actual edges of the boxes Ada built, so the garden is finishing her work rather than destroying it. Second, hovering your mouse restores small circular patches to their 0:00 brightness — the page briefly remembers being new under your hand, then yellows again after a few seconds. Nothing snaps; every stage is an interpolation driven by one clock.

## 2. Mood, palette, typography

Mood: warm afternoon light on old paper, with the ghost of a CRT underneath. Not horror — elegiac and slightly funny.

Two stacked backgrounds (a fresh copy and an aged copy) let all colours interpolate independently.

| Role | Fresh (t=0) | Aged-out (t=180s+) |
|---|---|---|
| Page tile light / dark | `#eaf6e3` / `#dcf0d4` | `#e7dbbe` / `#dccfa9` |
| Content box fill | `#ffffff` | `#f2ead3` |
| Bevel light / dark | `#bfe8c6` / `#5f8a67` | `#d9cba9` / `#9c8d70` |
| Ink (body text) | `#17352a` | `#7a6a4e` |
| Leaf green | `#1f7a3d` | `#7d8f5c` |
| Railing teal | `#2fb6c4` | `#8bb0ae` |
| Marigold | `#ffb703` | `#cdb478` |
| Geranium pink | `#ff5d8f` | `#c99aa1` |
| Counter digits / ground | `#6cf05a` on `#0d0f0c` | unchanged (still glowing) |

Overlays: paper grain via an inline SVG `feTurbulence` filter (`baseFrequency 0.8`, desaturated), CRT scanlines as a repeating 3px gradient, a warm vignette, and two faint coffee-ring stains fading in near the guestbook at 0:50–1:10.

Typography (Google Fonts):
- **Silkscreen** — title bar, box heading strips, nav links, hit counter digits, badges, HUD. Pixel fonts sell the era.
- **Gelasio** — all body copy, captions, guestbook messages; Times-metric serif, authentic to hand-coded 1997 pages.

Sizes: title 26px/letter-spacing 2px; box headings 13px Silkscreen; body 15px Gelasio / line-height 1.45; captions 12px italic; badges and links 8–10px Silkscreen.

## 3. Composition (document is exactly 1440×900, `overflow:hidden`)

Everything sits in a centred column **x 300→1140** (840 wide). Bottom band y 760–890 is reserved as the "ground" where fallen letters heap; it holds only faint darker gradient at first.

**Layer stack (z-order):**
0 fresh background tile · 1 aged content copy (`#aged`, all decay applied here) · 2 vine canvas + dust canvas + vignette · 3 grain + scanline overlays · 4 restore layer (fresh background copy + pristine DOM copy, masked to mouse-wipe circles) · 5 final line · 6 HUD.
All boxes are laid out twice from one template function, both copies `position:absolute; inset:0`, so pixel-identical geometry is guaranteed.

### Left column (x 300–596)
1. **About Me** box y 140–356, padding 12, bevelled border (light top/left, dark bottom/right). Green heading strip `#1f7a3d`, white Silkscreen "ABOUT ME". Inside: floated SVG portrait 96×96 — a stick-and-circle Ada in a straw hat holding a watering can, beside a loaf-shaped cat. Caption below it, italic 12px: "(that's me, and Bricolage, who is technically a plant hazard)". Body Gelasio 15px.
2. **Balcony drawing** panel y 372–612 (bevelled frame, inner padding 8). One SVG scene: sky band gradient `#bfeaf5`→`#f6e7c8`, string of seven tiny bulbs across the top, a railing (two horizontal rails + nine vertical bars), a floor line with three terracotta pots (`clip-path` trapezoids, `#c1663a`), a monstera with notched leaves, one tall sunflower head tilted 12° right, a hanging pot of trailing ivy on the left, a watering can, and one ladybug. Each plant group sways: `transform-origin` at its base, rotate ±1.5–3°, 4–7s ease-in-out alternate, different delays per plant (never synchronised). Caption inside frame bottom, italic 12px, centred: "(not to scale · the cat is not included)".
3. **Hit counter** block y 628–704. Silkscreen 10px label "YOU ARE VISITOR NUMBER" above seven odometer cells (each 22×30, `#0d0f0c`, digits Silkscreen 20px `#6cf05a`, faint horizontal scanline inside each cell) starting at `0003917`. Below it Gelasio 11px: "(since 12 March 1997)".
4. **Badge row** y 716–750: four CSS-drawn 88×31 badges — "HTML 3.2", "NO FRAMES", "GARDENS WEB" (gradient fills, 1px inset bevel, Silkscreen 8px), plus one magenta `#ff2e88` badge "★NEW★" blinking at 1.4s.

### Right column (x 620–1140)
5. **Blooming This Month** box y 140–456. Marigold heading strip, dark-brown text "BLOOMING THIS MONTH — JUNE"; italic subline "month four of the balcony, roughly". Six rows, each 38px tall from y 190, separated by dotted 1px `#b8cfae` rules; each row = 20×20 inline SVG bloom icon (distinct silhouette + colour), plant name Gelasio 15px bold, then a status pill in Silkscreen 10px:
 - Basil, 'Genovese' — **thriving** (green)
 - Marigold, 'Africa First' — **first flower open** (marigold)
 - Nasturtium — **climbing the railing** (teal)
 - Chili pepper, 'Twilight' — **turning red** (pink)
 - Lemon verbena — **smells like rain** (violet `#7a6bd6`→aged `#9b93b8`)
 - Mint — **taking over. I advise nothing.** (olive `#6f7a3f`)
6. **Guestbook** box y 472–706. Pink heading strip "SIGN MY GUESTBOOK". Three bevelled entry cards, each: Silkscreen 10px name + date line, then Gelasio 13px message (copy in §5). Below them two bevelled 3D buttons — "SIGN!" and "EMAIL ADA" — and one line Gelasio 12px italic.
7. **Links block** y 720–780: Silkscreen 10px, separated by `·`: "back to my homepage · plant trades · see the cat", then Gelasio 11px site credit line (copy in §5).

### HUD (not part of either copy)
8. **Age readout** fixed at right 24px / bottom 20px: bevelled parchment box, one Silkscreen 11px line reading exactly `This page is N years old`, N starting at 0 and incrementing by 1 every real second (so it reads 180 at the 3-minute mark). It ages visually with everything else but never tilts more than 2°, keeping it legible.

## 4. Timeline — one clock, all stages interpolated

A single `t` in seconds, updated by `requestAnimationFrame`. Stage values are smoothstep-eased ranges so they overlap and blend; nothing has a hard cut.

**0:00–0:45 · Yellowing.** Root CSS variables lerp from the Fresh column to the Aged column above (computed RGB lerps set on `:root`, ~60Hz). The aged wrapper also gains `filter: sepia(0→0.32) saturate(1→0.58) contrast(1→0.9)` over the same window. Grain overlay opacity 0→0.26; scanlines 0→0.14 starting at 0:22 with a slow 8s background-position drift; vignette 0→0.35; box borders lose their crisp white bevel highlights (bevel-light var lerps toward the aged value), so edges soften. Coffee stains fade in 0:50–1:10 (opacity 0→0.22). At 0:06 a Silkscreen 9px hint fades in beneath the hit counter and blinks out permanently at 0:34 (copy in §5).

**0:45–1:30 · First mould, first stillness.** Moss blotches begin appearing on the vine canvas from t=70s. Plant sway amplitude halves between 1:00 and 2:00; leaves desaturate via a `filter: saturate()` transition on the aged copy's SVG; the sunflower head nods from 12° to −4°. Dust motes (60 particles, 1–2.5px, warm cream) fade in from t=70s and drift down-right at 6–18 px/s with sinusoidal sway.

**1:30–3:25 · Vines and moss.** Full-viewport canvas, deterministic PRNG (fixed seed → identical growth every load).
- *Primary vines* t=90→140s: four stems emerge from the viewport corners and run along the edges — top edge left corner out to x≈520 and right corner back to x≈980; bottom edges likewise. Stems taper 7px at root → 1.4px at tip, colour lerping `#3c5a26`→`#7aa04a`, drawn over a blurred dark-green shadow pass (`shadowBlur 8`, `rgba(40,70,30,.35)`).
- *Edge vines* t=118→175s: for each of the ~14 boxes, a path starts at one box corner (chosen per-box by hash) and traces its perimeter with 6–26px jitter, creeping along borders as they were built. Staggered start times so growth ripples down the page rather than appearing at once.
- *Tendrils & moss* t=150→205s: thin 1px curls, plus 40–70 moss clusters (12–30 circles each, radius 1.5–6px) thickening in all four corners and along the bottom edge.
- Leaves: small heart/ellipse shapes spawn every ~26px of stem growth, popping scale over 0.6s as the head passes them; each leaf keeps its own random side and rotation.

**2:15–3:00 · Characters let go.** Every text node in the aged copy is pre-split into per-character `<span>`s at build time (spaces excluded). From t=138s, characters are released on a hashed schedule spread across 138→176s (~60% of all glyphs; the rest stay as legible fragments — headings and the blooming list hold longest, captions fall earliest). Each release adds a class that runs one shared CSS keyframe animation whose endpoint comes from per-element custom properties: `--dx` (±34px drift), `--dy` (distance to its resting place on the ground line), `--rot` (±120°), duration 2.2–3.4s, cubic-bezier(.3,.05,.6,1) with a small overshoot at 88%. Resting y is computed from a hash-based stack height so letters genuinely pile into a mound across the bottom band, deepest in the centre. Only transform/opacity animate, so hundreds of glyphs stay cheap.

**2:40–3:05 · Layout slips.** Each major box gets its own interpolated drift (`--shiftx`, `--drop`, `--tilt` set from JS each frame): title bar slides 60px left and tilts −4°, the blooming box drops 70px and rotates 2.5°, the guestbook shifts 38px right and tilts 6°, badges scatter, the balcony panel tips its whole SVG 9° with one pot rolling out (a handful of dark soil dots spill). Interpolation is smoothstep over the window so it reads as settling, not collapsing.

**2:45–3:10 · The last line.** Above everything else, centred at x=720, baseline y≈432: Gelasio italic 18px, colour `#6b5f4a`, letter-spacing easing 6px→0.5px and opacity 0→1 over t=198→202s, backed by a soft cream radial glow (700×120) that fades in slightly ahead of the text. Copy below.

Everything resolves by **3:25**. After that: ambient dust continues, and the age counter keeps ticking upward — years accrue on an empty ruin.

## 5. All visible copy, word for word

- Title bar: `ADA'S BALCONY GARDEN` · badge: `NEW!`
- Scrolling strip (Silkscreen 10px, right-to-left, one 22s loop): `★ best viewed in 800×600 ★ please sign my guestbook ★ the tomatoes are talking again ★ do not feed Bricolage after midnight ★`
- About Me body: *"Hi! I'm Ada. I live on the fourth floor of a brick building on Vellum Street and I have forty-one plants up here in the sun. This page is my balcony, more or less — what's flowering, what's dying, and what the cat has knocked over this week."* / *"I keep a notebook of what I sow and when. This page is the notebook, if the notebook had a hit counter."*
- Portrait caption: `(that's me, and Bricolage, who is technically a plant hazard)`
- Drawing caption: `(not to scale · the cat is not included)`
- Counter label: `YOU ARE VISITOR NUMBER` · note: `(since 12 March 1997)`
- Hint (0:06–0:34 only): `run your mouse over the page — it remembers being new`
- Blooming subline: `month four of the balcony, roughly` (items in §3.5)
- Guestbook entries:
 1. `MARNIE_T · Jun 3` — *"The nasturtiums have gone entirely too far up my neighbour's railing. Send help, or stakes."*
 2. `webmaster_dave · Jun 9` — *"cool page. nice plants. my cousin also has a balcony but much smaller and his are all dead."*
 3. `ANON-4471 · ??` — *"i have read this page before. i will read it again."* (date smudged beyond reading)
- Guestbook footer line: `I read every entry. Really.`
- Links: `back to my homepage · plant trades · see the cat`
- Site credit: `Site maintained by Ada, with a trowel in the other hand.`
- HUD: `This page is 0 years old` → increments each second.
- Final centred line: `Nothing on this balcony was meant to last. It grew anyway.`

## 6. Interaction — the mouse wipe

The restore layer holds a pristine copy of the whole page (bright tile, un-wilted plants, all glyphs in place). It is normally hidden by a mask that is entirely transparent; JS rebuilds `mask-image` as an **additive stack of radial gradients**, one per active wipe: `radial-gradient(circle Rpx at Xpx Ypx, white 0%, white 58%, transparent 100%)`.

- Moving the pointer spawns a wipe every ~90ms or 40px of travel. A wipe grows its radius from 32→130px over 260ms (ease-out), holds for 1.8s, then shrinks and feathers out over 1.5s — total life ≈3.6s, so the patch "ages again" on its own without any visible seam.
- A click spawns a 200px wipe plus an expanding 1px ring (scale 0.4→1.6, fade over 700ms) and clicks the hit counter up by one if it's under the cursor.
- Max 14 concurrent wipes; mask string is rebuilt at most ~20Hz. `pointer-events:none` on all overlay layers so hits land on the document.
- A soft teal circle (90px, `mix-blend-mode:overlay`, opacity .12) trails the pointer to advertise the effect. Cursor stays default arrow.

## 7. Build notes and requirement map

One rAF loop drives clock, variable lerps, canvas draws and per-box transforms; vines canvas repaints only while its progress changes; glyphs use one shared keyframe with custom properties (no per-frame JS); fonts via Google Fonts CDN; all graphics CSS/SVG/Canvas — no image files. Two DOM copies of the layout come from a single template so geometry can never drift apart.

1. Title bar, self-introduction, SVG balcony drawing, blooming list, hit counter, guestbook with three entries — §3.1–§3.6. 2. Fresh→yellowed in 0:45 via variable + filter + grain/scanline ramps — §4. 3. Canvas vines from corners and along element edges, starting at 1:30 — §4 vine schedule. 4. Per-character release from 2:15 piling at the bottom band — §4 glyph stage. 5. Layout drift to fragments by 3:00, then one centred line of small text — §4 final stages. 6. Every transition is a smoothstep-eased overlap; no step functions anywhere in the clock. 7. Additive radial-gradient mask on a pristine copy restores patches for ~3.6s at the cursor. 8. Bottom-right HUD increments one year per real second, reaching 180 at 3:00 and continuing thereafter.
