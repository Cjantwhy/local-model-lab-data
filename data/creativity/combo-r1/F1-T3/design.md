# PETRICHOR & SONS — Homepage Design Spec
**"A bookshop beneath the rain line." Sublevel 2, 14 Ellery Lane. Open when it rains.**

---

## 1. Concept

The page *is* the weather instrument. A single fixed canvas of rain sits behind everything; a small "Sublevel Gauge" in the status bar reads rainfall in mm/h; the shop's door is locked until that reading crosses **0.6 mm/h** and stays there for two seconds. The visitor can make it rain by holding down anywhere on the hero — an explicit affordance, bottom-left: **"HOLD TO MAKE IT RAIN."** Do that for two seconds and the whole page changes state: the stairwell in the cross-section warms from cold cyan to sodium amber, readers appear as silhouettes at the lit window, a rotated oxblood **OPEN** stamp presses itself over the headline, the ticker reverses, and an "open for 0:42" clock starts.

What should stay with you: (a) the shop is *conditionally* open — you can't visit it on demand, only by conjuring weather; (b) the ink-stamped OPEN mark looks physically pressed onto the type; (c) the ledger of past openings includes a day they closed on a rumour of rain and regret it.

---

## 2. Mood, palette, typography

Wet concrete at dusk, one warm square of light far below street level. No black, no white — everything has a blue-green damp cast except the lamp.

| Token | Hex | Use |
|---|---|---|
| Ink base | `#0B1214` | page background |
| Wet asphalt | `#131C20` | section bands |
| Slate panel | `#1C282C` | cards, table rows |
| Hairline | `#2A393E` | borders, 1px rules |
| Mist copy | `#E8E4DA` | headings, body |
| Muted copy | `#9BA9AC` | captions, metadata |
| Sodium amber | `#F0A545` | OPEN state, interior light |
| Lamp bloom | `#FFC773` | window glow when open |
| Patina teal | `#6FB3A0` | links, gauge needle |
| Puddle cyan | `#7FD3E8` | cold light, ripples |
| Stamp oxblood | `#A83A32` | stamps, OPEN/CLOSED accents |

Type (Google Fonts CDN): **Fraunces** 900/700 with SOFT and WONK axes for the shop name and headlines; **Spectral** 300 & 400 + italic for body copy; **IBM Plex Mono** 400/500 for every number, label, address line and status readout. Headline size 96px / line-height 0.92 / letter-spacing −0.02em. Body 17px Spectral / 1.65. Mono labels 12px, tracking +0.14em, uppercased.

---

## 3. Composition (desktop 1440×900)

### Layer 0 — Rain canvas
Fixed, full viewport, behind all content. **Far layer:** 1,100 drops, 1px wide, `#C8E1EB` at 18% alpha, length 12–26px, fall speed ~700px/s, wind angle 8°. **Near layer:** 280 drops, 1.6px wide, 35% alpha, length 34–70px, ~1,400px/s, wind 12°. Splash system on a horizon line at 78% viewport height: each landed drop spawns three expanding ellipses (ripple), 480ms life, `#7FD3E8` fading out. Below that, a 120px **puddle band**: mirrored gradient plus a vertical amber smear that brightens when the shop opens.

Overlays: a top-to-bottom mist gradient (`#0B1214` → transparent) and an amber radial glow anchored bottom-right, opacity driven by open state.

### Section A — Status bar (fixed, 64px tall, 48px side padding)
Left: wordmark **PETRICHOR & SONS** in Fraunces 700 at 20px, then a hairline chip: `SUBLEVEL 2`. Right, mono 12px: `RAINFALL 0.3 mm/h` · threshold marker `OPEN AT 0.6` · live clock (venue local time) · **status pill**. Pill states — CLOSED (`#A83A32` outline): `CLOSED — NO RAIN DETECTED`; STAIRS UNLOCKING (`#F0A545` at 40%): `STAIRS UNLOCKING…`; OPEN (solid amber, ink text): `OPEN · 41 MIN REMAINING`.

### Section B — Hero (exactly one viewport)
Two columns inside a 1,344px content width. **Left column x=48→700:** headline in three rising lines — "We open" / "when it opens." (Fraunces 96px, second line indented 96px and set in italic for tension). Below at y≈560: subhead, Spectral 21px, max-width 34ch —

> *Second-hand books two floors under Ellery Lane. The door unlocks only while the rain holds; we have never seen the point of arguing with weather.*

Then a mono address block: `THROUGH THE VENDING MACHINE · 14 ELLERY LANE` / `RING TWICE. WE MAY NOT HEAR YOU.` **Right column x=792→1392:** the signature drawing — an SVG cross-section, 600×560, of street level (rain lines), a pavement, and a stairwell descending to two basements where a warm rectangle glows. Drawn in 1px `#2A393E` strokes with a faint `#7FD3E8` fill for standing water on the lowest step. Street name plate reads `ELLERY LANE`; the basement window is labelled in 8px mono `SUBLEVEL 2`.

Bottom-left of hero: the hold control — a 44px pill, patina outline, droplet icon that fills left-to-right as you press, caption `HOLD TO MAKE IT RAIN`. Bottom edge: full-width **ticker**, 40px tall, hairline top and bottom borders, mono 13px scrolling at ~60s per loop.

Ticker copy (closed): `SHELVED THIS MORNING — GORMENGHAST · THE PEREGRINE · A MONTH IN THE COUNTRY · PILGRIM AT TINKER CREEK · THE WINGS OF THE DOVE ·`
Ticker copy (open, reversed direction): `OPEN NOW — SHELVES ARE WET · NO UMBRELLAS BELOW STAIR NINE · DRY HANDS ONLY · WE ARE NOT CLOSED ·`

### Section C — The Ledger (`#131C20`, 620px tall)
Header: Fraunces 700, 56px — **Twelve openings we can prove.** Sub-line mono: `EXTRACTED FROM THE TILL ROLL`. A three-column table, hairline rules, slate rows on hover. Columns: DATE / RAINFALL / WHAT IT TOOK.

| DATE | mm/h | NOTE |
|---|---|---|
| 14 MAR | 6.2 | All three copies of The Peregrine gone by four o'clock |
| 02 APR | 0.7 | Sold the last Peake to a man who came down in wellies |
| 09 APR | 0.4 | Closed on a rumour of rain. We still think about it |
| 21 APR | 3.8 | Pump failed at noon. Read until it didn't |
| 30 MAY | 1.1 | Someone cried in the sump room. We pretended not to |

### Section D — Shelves below the water table (760px)
Five cards, 216×312px, gap 24px, each a CSS-drawn cover: layered gradients for cloth binding, a darker spine strip at left with two raised bands, blind-stamped title in Fraunces 700 at 22px, and an oxblood shelf stamp rotated −7° reading the date it went on the shelf. Hover lifts the card `translateY(-10px)` and rotates to 6° about Y over 400ms; a slate note panel slides up from inside covering the lower third:

- **The Peregrine**, J. A. Baker — £4.50 — *Water stain across the last chapter. We kept it.*
- **Gormenghast**, Mervyn Peake — £6.00 — *Spine cracked at 214, which is where I'd crack it too.*
- **A Month in the Country**, J. L. Carr — £3.80 — *A train ticket pressed at p. 84. Still valid?*
- **Pilgrim at Tinker Creek**, Annie Dillard — £5.20 — *Dog-eared everywhere except the good bit.*
- **The Sea and the Timber**, unnamed, rebound — £2.00 — *No author. No cover. Best thing we own.*

### Section E — The opening rules (560px)
Two columns of six numbered items, mono numerals in patina, Spectral 18px text:

> **1.** We open when rain reaches 0.6 mm/h and has lasted longer than you have been disappointed.
> **2.** No umbrellas below stair nine. They drink the humidity we sell.
> **3.** Wet books are our books. Dry hands only.
> **4.** Read at the table by the sump. The lamp is warm; the floor is not.
> **5.** If the pump fails, we close and read until it doesn't.
> **6.** We have never opened on a sunny Sunday. Please don't test it.

### Section F — Find the door + footer (700px)
An SVG of the green-painted door at a slight three-quarter angle: recessed panels, brass plate engraved `PETRICHOR & SONS · EST. 1974`, a letterbox slot with a lip of rust, and a thin cyan line of water creeping out from underneath that grows and shrinks with the gauge. Clicking it produces a rattle (three quick scale jolts), the door opens inward on the lower third revealing amber light, and a folded paper note slides out reading: **IF IT'S RAINING, PUSH.**

Footer, mono 12px, three columns: `PETRICHOR & SONS · SUBLEVEL 2 · 14 ELLERY LANE` / `OPEN WHEN IT RAINS. CLOSED OTHERWISE.` / `PETRICHOR & SONS HAS BEEN DAMP SINCE 1974.`

---

## 4. Motion timeline

**Intro (must complete by t=8s).** 0.0–0.4s: page is Ink base, rain at zero. 0.4s: first drops fade in; intensity ramps to a drizzle over 2.5s. 1.6s: status bar slides down 24px and fades (600ms). 2.0s: the three headline lines rise — translateY 30→0, blur 8→0, staggered 140ms, 700ms each. 3.0s: subhead and pill fade in; the gauge needle sweeps to its current reading over 900ms with a slight overshoot. 3.8s: cross-section draws itself via stroke reveal over 1.6s, then fills appear. 5.4s and 6.2s: the basement window flickers on twice, 180ms each, like a tube starting. 7.0s: ticker begins; intro finished.

**Hold-to-rain.** Pressing anywhere in the hero adds +2.6 mm/h to the gauge while held; releasing decays rain intensity to baseline over 6 seconds. Crossing and holding 0.6 for two consecutive seconds triggers **OPEN**: pill flips to solid amber with a 300ms scale pop; window glow crossfades cyan→`#FFC773` over 1.2s; two reader silhouettes fade in at the window (opacity →50%, 900ms); the OPEN stamp presses onto the headline, scaling 1.25→1 with −6° rotation and a subtle ink-edge distortion, 400ms; ticker reverses direction over 600ms; amber radial overlay rises 0→18% over 2s; counter begins reading `OPEN FOR 0:00` in one-second steps.

**Closing.** Once open, the shop needs a minimum of 30 seconds; after that it closes when the gauge stays below threshold for 8 seconds — lights fade to cold over 3s, pill returns to CLOSED with copy `THE RAIN HAS STOPPED`, and a small line appears under the subhead: *Back when it does.*

**Scheduled payoff.** Roughly 100 seconds after load, an uninvited squall pushes the gauge to ~0.9 mm/h for 25 seconds so a visitor who touches nothing still sees the shop open in full within two minutes of arrival. Ambient baseline otherwise drifts between 0.0 and 0.5 via slow noise; natural lightning occurs every 40–90 seconds — at most two flashes, peak wash opacity 12% white, 60ms then 90ms.

**Cursor.** Mouse movement in the hero shifts rain wind angle with pointer velocity (±4°) and parallaxes the cross-section up to ±8px; every 120ms of motion leaves a small droplet dot that fades over 700ms, capped at 24 live dots. Section headers drift 3% slower than scroll for depth.

---

## 5. Finishing details

Hairline borders are always `#2A393E`, never pure white; the OPEN stamp uses an SVG displacement filter so its edges look bled rather than vector-perfect; every price and measurement is set in mono so numbers feel read off a machine; the ledger row for 09 APR has its rainfall figure struck through once; hovering the wordmark in the status bar briefly swaps it to `PETRICHOR & SONS ☔` — no, to `WET & SONS`; if the visitor opens the door while the shop is closed, the note reads **NOT YET. LISTEN.** instead. All motion respects a reduced-motion preference: rain becomes a static diagonal line texture in two opacity steps, flashes and parallax are disabled, and the intro collapses to a single 200ms fade with state changes applied instantly.
