# TWENTY-FOUR HOURS IN CALDER CITY
### Design spec — data-journalism single-page site, 1440×900 desktop

---

## 1. Concept

A city is a dataset with a heartbeat. This page tells one Tuesday in Calder City (pop. 1,286,000, fictional) as **one continuous clock** that everything on the page obeys. A 760px circular "Day Ring" of 1,440 radial ticks — one per minute — auto-spins a full day across your screen in 24 seconds on load: transit surges, noise spikes, lights coming on, emergency calls piling up at 23:00.

The surprise is **the page itself is the data**: the background gradient is interpolated from the current hour, so midnight is indigo-black and the moment you scrub to 19:00 the whole viewport warms to dusk plum while the window grid in a full-bleed skyline lights up in proportion to real demand. The clock never resets when you scroll; it follows you down the page in a small fixed chip, so by the end of the article you are reading methodology *at 23:00*.

All figures are synthetic but internally consistent and labelled as illustrative (see Methodology copy).

---

## 2. Mood, palette, typography

Editorial-dark, technical, warm. Think a print data desk that stayed up all night.

**Palette**
| Role | Hex |
| --- | --- |
| Base ink | `#080B14` |
| Panel / card surface | `#0E1526` |
| Hairline & grid rules | `#232C42` |
| Paper (primary text) | `#F2EFE6` |
| Muted text | `#8A93A8` |
| Accent — brand amber | `#F5B841` |
| Series A · Transit | `#3FD0C9` |
| Series B · Noise | `#F2545B` |
| Series C · Electricity | `#F5B841` |
| Series D · Air (PM2.5) | `#A98BFF` |
| Dawn rose | `#E07C8A` |
| Daylight cyan | `#63D2E8` |

**Page background** is a fixed full-viewport vertical gradient (`position:fixed; z-index:-1`) whose two stops are interpolated between these keyframes as the global clock changes; transitions ease 900ms cubic-bezier(.4,0,.2,1).
- 00:00 — top `#070A12` / bottom `#0C1120`
- 05:48 (sunrise) — top `#16182E` / bottom `#3B2334`
- 07:30 — top `#0F1D33` / bottom `#123049`
- 13:00 (solar noon) — top `#0B1E2E` / bottom `#17384B`
- 19:00 (dusk peak) — top `#201632` / bottom `#4A2A2E`
- 23:59 — back to the 00:00 pair

**Typography** (Google Fonts): **Fraunces** (display serif, weights 400/700, optical size high) for headlines and pull quotes; **IBM Plex Sans** (400/500/600) for body and UI; **IBM Plex Mono** (400/500) for every number, time label, axis tick and caption. Body 19px/1.62 at max-width 68ch. Numerals always tabular-figures.

---

## 3. Global architecture: one clock

A single module owns the time of day, `t` = minutes 0–1439, with one setter and a list of listeners (Day Ring playhead + tick highlight, centre readout, window lights in the skyline band, sun/moon position, background gradient, accent hairlines, masthead clock chip).

Inputs that set it: dragging anywhere on the Day Ring; hover or drag across the Pulse chart in Section 3; hovering a tile in Section 5. Keyboard: `←`/`→` step one minute (`Shift` = ten), `Space` toggles playback. Autoplay is a flag, true on load, false forever after the first visitor input (or Pause press).

Fixed chrome: **masthead**, 1440×56, hairline bottom border `#232C42`, backdrop-blur, always visible — left wordmark "CITY SIGNAL" in Fraunces 700 with a small superscript "DATA DESK"; centre anchor links in Plex Mono 12px letterspaced .08em: `THE RING · PULSE · SIX LINES · AFTER DARK · METHOD`; right side a mono clock chip reading e.g. `08:12` plus the phase name, amber when playing. After you scroll past the hero (600ms fade-in), an extra 208×56 pill appears bottom-left with the same time in 34px mono and a 4px progress hairline for the day — it stays for the rest of the page.

---

## 4. Section 1 — The Day Ring (900px tall)

Two columns, content max-width 1200px centered: left text column 560px, right ring column 620px with the ring optically centred at x=1030, y=470.

Ring anatomy, all inline SVG (viewBox 0 0 760 760):
- **Outer tick band**, r=340–368: 1,440 radial ticks, 2px wide, drawn from a seed-stable generator; length 6→30px and colour = transit series (`#3FD0C9` at opacity mapped .15→1). Ticks in the three peak windows (07–09, 16–18, 19–22) brighten toward `#F5B841`.
- **Three concentric data rings** at r=250 (metro+bus boardings), r=200 (street noise dB), r=150 (electricity demand): each a smooth closed curve of 96 samples, stroked 3px in its series colour with a soft outer glow (`filter: blur(8px)` duplicate at .35 opacity). Fill inside each ring is the same colour at 6% opacity.
- **Air-quality ring** r=104: `#A98BFF`, dashed 2px, stroked width varying 1–6px by PM2.5.
- **Playhead**: a 3px cream line from centre to r=372 with an 11px amber dot at the tip and a 120° trailing wedge of `#F5B841` at 12% opacity.
- **Centre readout** (HTML, absolutely positioned over SVG): time in Plex Mono 500, 96px, letterspaced -0.03em; below it the phase name in Fraunces italic 26px amber; below that four mono figures in a 2×2 block at 17px with colour dots: `METRO /h`, `NOISE dB`, `GRID MW`, `PM2.5`.

Copy (left column), all of it word for word:
- Eyebrow, mono 13px amber: `THURSDAY, 3 APRIL · CALDER CITY`
- Headline, Fraunces 700, 96px/0.95: `Twenty-Four Hours in Calder City`
- Deck, Plex Sans 24px paper-muted: `Six datasets, one million people, a single day measured minute by minute — from the quietest hour to the loudest.`
- Byline: `Words and data by the Signal Data Desk · Illustration by the graphics unit`
- Small instruction line above the ring, mono 12px muted: `DRAG THE RING TO CHANGE THE HOUR · PRESS SPACE TO PAUSE`

Load animation (total ≤3.0s): masthead fades 300ms; ticks grow outward from r=340 with a per-minute stagger of 1.1ms across the day (finishing at ~1.9s); rings draw via stroke-dashoffset over 800ms starting at 600ms; text lines fade and rise 24px, staggered 80ms from 300ms; **then** autoplay begins — one full rotation in exactly 24 seconds (1 second per hour), looping continuously.

---

## 5. Section 2 — Lede + four counters (720px)

Centered 900px column. Standfirst, Plex Sans 21px: `The city leaves its own record every minute it is awake. Gates count the boardings. Meters count the watts. A microphone on Fifth Street counts decibels, and a sensor above the market counts the air. Read together, they draw a portrait no census can.` Below, a hairline row of four counters (each 270px wide) that count up over 1200ms ease-out when scrolled into view: `947,300` transit boardings · `1,180 MW` peak demand at 19:00 · `58` emergency calls in the 23:00 hour · `6 µg/m³` cleanest air, at 04:05. Numbers Plex Mono 44px amber; captions mono 12px muted uppercase.

---

## 6. Section 3 — The Pulse (pinned for 3600px of scroll)

A sticky panel exactly 900px tall containing a Canvas chart, content width 1360px, height 470px, positioned y=250. It renders a **stacked area "streamgraph"** of hourly activity: eight normalised bands (metro, bus, bike-share, road freight, office energy, hospitality energy, retail footfall, nightlife) with the four headline series overlaid as bright stroked lines. X-axis is 00:00→24:00; ticks every hour in mono 10px, labels only at 00/03/06…/21.

Scroll progress through the pinned region clips the chart left→right and simultaneously sets the global clock to the revealed hour — so scrolling *is* time. Hovering (or dragging) inside the plot instead scrubs directly: a 2px cream crosshair follows the pointer with a floating readout card 300×auto, `#0E1526` with hairline border and 8px radius, showing the time and six labelled values. Under the chart sits a persistent legend of six swatches with series names and daily totals; hovering a legend row isolates that band (others drop to 8% opacity over 250ms).

Data recipe for both devs: define per-series anchors (hour → value) from the table in §7, interpolate monotonically between them, then add seeded pseudo-random jitter of ±3% keyed on `hour*100+seriesIndex` so output is identical every load. Nothing may be hand-drawn; all shapes come from those arrays.

---

## 7. Series anchors (value at hour)

- **Metro + bus boardings/hour**: 00→9,400 · 03→740 · 06→18,200 · 08→61,900 · 10→27,500 · 13→31,000 · 17→54,300 · 19→33,800 · 22→14,600 · 24→8,100
- **Road noise dB (Fifth & Warren)**: 00→61 · 02→41 · 05→47 · 08→72 · 11→64 · 13→69 · 17→72 · 20→66 · 23→68 · 24→62
- **Grid demand MW**: 00→540 · 02:48→374 (daily low) · 07→720 · 10→910 · 14→960 · 19→1,180 (peak) · 22→780 · 24→560
- **PM2.5 µg/m³**: 04:05→6 (low) · 06:35→7 · 09→21 · 13→14 · 17→24 · 19→28 (high, heating inversion) · 23→16
- **Bike-share trips/hour**: 06→180 · 08:30→3,100 · 12→1,450 · 17:30→3,940 bridge count peak · 21→620
- **Emergency calls/hour**: 10→14 · 16→22 · 20→38 · 23→58 (peak) · 04→9

---

## 8. Section 4 — Six Lines, One Day (760px)

A 3×2 grid of cards, each 384×260, gap 24, on `#0E1526` with a 1px `#232C42` border and 10px radius. Card contents: series name (Fraunces 700, 26px), the daily total (mono 15px amber), a 344×96 sparkline in the series colour that draws left→right over 900ms on reveal with a soft area fill at 12%, one caption line of ≤14 words in Plex Sans 15px, and the peak/trough hours in mono 12px. Titles: `Metro and bus boardings` / `Street noise` / `Electricity demand` / `Air quality, PM2.5` / `Bike-share trips` / `Emergency calls`. Captions include: `The morning peak moves more people than the other twenty-three hours combined.` · `At 04:12 an ambulance crossing the bridge is the loudest thing in the city.`

---

## 9. Section 5 — After Dark (full-bleed band + hour tiles)

**Skyline band**, 1440×380, baseline y=340 with a 4px ground rule `#2A3550`. 26 procedurally placed buildings, widths 34–78px, heights 90–300px, gaps 6–14px, seeded; window grids of 6×9px panes with 5px gutters (~700 windows total). Lit fraction tracks electricity demand from §7: unlit pane `#1A2338`, lit pane `#F5B841` at 0.85 opacity, each pane's opacity transition 600ms with a randomised delay under 500ms (throttled so dragging stays smooth). A single 56px disc travels the band on a quadratic arc from left horizon to right: warm cream `#F7E3B0` between 05:48 and 21:16, pale moon `#D9DEEA` with a soft crater shadow otherwise.

Below it, a horizontally draggable strip of **25 tiles**, each 208×300, gap 16 (total ≈5,700px), wheel-over-strip mapped to horizontal scroll plus a hairline scrub bar under the strip showing viewport position. Tile: mono time (28px amber), bold metric and one clause (Plex Sans 17px), and a tiny SVG glyph tinted by dominant series. Hover sets the global clock to that hour; click pins it for 3 seconds with an amber outline. Copy, in order:

`00:00 · 61 dB — Fifth and Warren is still awake.` / `01:24 · 31 riders on the entire network.` / `02:48 · 374 MW — the day's lowest draw.` / `04:12 · The last night bus leaves Northgate; it returns empty.` / `05:20 · Nine bakery vans leave one depot on Kell Street.` / `05:48 · Sunrise. Traffic has not noticed yet.` / `06:35 · 7 µg/m³ — the cleanest air of the day.` / `07:02 · First surge: 24,100 boardings in one hour.` / `08:12 · Peak boarding hour: 61,900 people move.` / `09:40 · Bike-share trips triple since sunrise.` / `11:30 · Office towers run at 82% of daytime lighting load.` / `13:07 · Market decibels touch 69 before easing.` / `14:45 · Rooftop solar covers 19% of demand — the high point.` / `16:00 · The evening surge begins on time, as ever.` / `17:10 · Roads reach 72 dB; freight moves inland.` / `17:30 · 3,940 bikes cross Calder Bridge in one hour.` / `19:00 · Peak demand: 1,180 MW. Every window lit.` / `20:15 · Kitchens and cinemas peak together, footfall index 88.` / `21:16 · Sunset; streetlights come on all at once.` / `22:30 · Emergency calls climb to 41. Night shift begins.` / `23:00 · Busiest emergency hour: 58 calls, most not emergencies.` / `23:41 · The last train north departs with 412 riders.` / `00:00 tomorrow · It happens again.`

---

## 10. Section 6 — Method and Loop (900px)

Left column method text, 68ch: `How we counted` + body copy: `Calder City publishes transit gate counts, utility demand and sensor readings at one-minute resolution; figures here are normalised to hourly values and rounded. This page is an illustration of a typical weekday built from synthetic data modelled on those patterns — the shape is real, the numbers are not.` Right column: three hairline stat blocks (`Sources · Gate counters, substation telemetry, 41 noise sensors`, `Window · Thursday, 3 April, 00:00–23:59`, `Corrections · corrections@citysignal.example`) and a wide amber-outline button, mono 14px: `RUN THE DAY AGAIN`. Pressing it scrolls to the top over 700ms, resets the clock to 00:00 and re-enables autoplay.

---

## 11. Timing rules and finishing details

- All scroll reveals share one pattern: translateY(24px) + opacity 0→1, 700ms ease-out, 80ms stagger, triggered once via IntersectionObserver at 25% visibility.
- Nothing on the page runs longer than ~30 seconds unattended; autoplay loops are visually calm and fully pause on any input or on Pause press.
- `prefers-reduced-motion`: disable autoplay (clock parks at 08:12, "the number of the day"), remove tick stagger and count-ups, make reveals instant, replace window-light transitions with a static lit pattern.
- Hairlines everywhere are 1px `#232C42`, never pure black; section headings each carry a small mono index (`01 —`) in amber.
- Cursor over the ring, chart and tile strip is `grab`/`grabbing`; focus rings are 2px `#F5B841` with 3px offset for all interactive elements, tabbable in DOM order.
- Final detail: when the clock crosses 00:00 during playback, the masthead clock chip blinks its colon twice — a quiet nod that the day is looping.

**Brief check:** one city ✔; one day ✔ (minute-resolution clock drives every visual); data journalism structure — headline, standfirst, chart-led sections, small multiples, methodology and correction line ✔; graphics built entirely in SVG/Canvas/CSS with no external assets ✔.
