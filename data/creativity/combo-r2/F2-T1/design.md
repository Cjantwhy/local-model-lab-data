# 24 Hours in a City — Design Spec
### A scrollytelling data feature on one day in Lanmere (fictional, pop. 1,060,000)

---

## 1. Concept

The article's argument is that a city has a pulse you can *see*. The spine of the piece is a single instrument — a **24-hour dial** ("the Lantime Dial") — in which midnight sits at 12 o'clock and time runs clockwise, with three concentric ring-charts for metro entries, grid load and ambient noise. The dial never scrolls away: it is pinned on the right from the first viewport to the end of Chapter 06, and everything that happens in the text lands on it as a wedge highlight, a metric swap, or a marker.

The surprise: **the quietest hour of the day uses more electricity than its neighbours.** The piece earns this by reasoning *across* metrics — noise says no one was awake, so something mechanical must have switched on — and then names it (an overnight ice-storage plant at Marrow Quay) and closes the loop with an earlier observation about how small Lanmere's midday bump is. Readers should leave able to redraw the day from memory: two rail peaks, one dinner peak, three maxima in a single hour, one strange tooth at 03:00.

---

## 2. Mood, palette, typography

Night-ink editorial: dark, calm, instrument-like. Numbers are the ornament.

| Role | Hex |
| --- | --- |
| Page background | `#0B1220` |
| Panel / card surface | `#101A2C` |
| Hairlines & rules | `rgba(255,255,255,0.10)` |
| Primary text | `#E8EDF5` |
| Secondary text | `#B8C4D4` |
| Muted / labels | `#7C8AA0` |
| Metro entries (outer ring) | `#FFB43D` amber |
| Grid load (middle ring) | `#2FD6BE` teal |
| Ambient noise (inner ring) | `#B794F6` lilac |
| Anomaly signal | `#C8F04A` lime |

Chapter accent colours (used only for eyebrows, rules, wedge tint at 12% alpha, and the sticky panel's background glow): 00:00 `#6D8CFF`, 05:00 `#FF8A5B`, 08:00 `#FFD166`, 12:00 `#A9E7F2`, 18:00 `#FF7EA1`, 22:00 `#5AA7E8`.

**Fonts (Google Fonts CDN):** *Fraunces* (700, and 300 italic) for headline, chapter headings, dial centre numeral; **Inter** (400/500/600) for body and UI; **IBM Plex Mono** (400/500) for every number, label, tick, tooltip figure — always `font-variant-numeric: tabular-nums`.

---

## 3. Page architecture and geometry

Window 1440×900. Content max-width 1280px centred → x 80…1360 (80px margins). Two columns: **left text column x 80…600** (520px, measure ≈ 46ch) and **right chart panel x 640…1360** (720px). One scroll wrapper spans hero + six chapters; the Methodology section sits below it, full width.

- **Hero** — first 900px of the left column: eyebrow at y≈140; headline Fraunces 700, 76px/0.95, tracking −0.02em (wraps to three lines) ending ≈y394; subtitle Fraunces 300 italic 24px/1.4 at y≈430; standfirst Inter 17px/1.65, `#B8C4D4`, max-width 44ch at y≈535–680; byline mono 12px at y≈716; disclaimer 11px muted at y≈740; scroll cue pinned at y≈832 (mono 11px + chevron that travels 6px on a 2s loop).
- **Chapters** — six sections in the left column. Chapter 01 is 200vh tall with two beats (see §5); Chapters 02–06 are 120vh each, content vertically centred inside its section so that activation lines up with viewport centre. Block anatomy: eyebrow mono 12px uppercase accent (`CHAPTER 03 · 08:00`), headline Fraunces 700 40px/1.12, then Inter 18px/1.72 paragraphs (20px gaps). Inline data figures use IBM Plex Mono with a 1px underline in that metric's colour at 40% alpha. After paragraph two, one **pull-stat**: left rule 2px accent, value mono 56px in the relevant metric colour, caption mono 12px uppercase muted beneath.
- **Sticky panel** — `position: sticky; top: 0; height: 900px`, flex column: header block (y 24…80) with eyebrow `FIG. 1 — LANMERE'S DAY, THREE RINGS` left and active chapter label right; dial SVG **620×620** centred (x 690…1310, y 80…700); readout strip occupying the final 190px.
- **Methodology** — full-bleed section, `#0B1220`, 96px top padding, content in a 900px centred column; heading Fraunces 700 34px; three metric definitions as definition-list rows (mono term, Inter body).

---

## 4. The dial: construction and scale

SVG `viewBox="0 0 760 760"`, centre (380,380), rendered at 620px. Angle for hour *h*: `θ = h/24 × 360° − 90°`. Radii (user units):

| Ring | Baseline r | Band height | Max r |
| --- | --- | --- | --- |
| Metro entries (outer) | 234 | 60 | 294 |
| Grid load (middle) | 172 | 48 | 220 |
| Ambient noise (inner) | 110 | 48 | 158 |

`r = base + (value − dayMin) / (dayMax − dayMin) × bandHeight`. Each ring is a **closed monotone-cubic curve** through all 24 points (no straight segments, no overshoot), filled with its colour at 0.13 alpha and stroked 2 units; the active ring strokes 3.5 with a soft glow (`filter: drop-shadow(0 0 8px currentColor)`).

Guides: baseline circle per metric in white at 6%; hour spokes r 105→298 (white 4%, every third hour 8%); even hours labelled outside at r=306 in mono 18 units `#7C8AA0`, odd hours as bare ticks; quarter labels **00:00** top, **06:00** right, **12:00** bottom, **18:00** left in mono 13 units; faint outer circle at r=346. Centre clear radius ≈105 holds the current hour as Fraunces 700, 68 units (e.g. `18` with a 20-unit `HOURS` beneath). An idle "sweep" hairline from centre to r=346 rotates once every 24 seconds at 8% opacity — one rotation per day.

**Readout strip:** three metric cards, each 232×96 (x offsets 640/874/1108), containing mono-11 label, mono-500 value with tabular figures + unit, and a sub-line `MIN … · MAX …`. Inactive metrics dim to 40% opacity with their value replaced by an en-dash. Beneath them a **day ruler**: hairline across x 640…1360 with 24 ticks at 30px pitch (first tick centre x=655), labels for even hours in mono 10px, and a 6px accent dot that slides to the active hour over 520ms `cubic-bezier(0.34,1.56,0.64,1)`.

**Load sequence (once):** rings stroke-draw via dash-offset over 1400ms with 180ms stagger; fills fade in 500ms after each stroke completes; ticks and numerals fade+scale from 0.92, 24ms per hour, starting at 900ms; hero text lines rise behind a clip-path mask, 80ms stagger. Everything settled by ~3.2s. Nothing else auto-plays.

---

## 5. Scroll choreography (requirement 6)

An IntersectionObserver on each chapter with `rootMargin: "-45% 0px -45% 0px"` sets the active chapter; Chapter 01 additionally uses section scroll progress `p = clamp((top − scrollTop)/(height − 900))`.

| Active state | Hours highlighted | Ring opacities (stroke/fill) | Watermark numeral | Transition |
| --- | --- | --- | --- | --- |
| Ch 01 beat A (p<0.50) | 00 | all three 1 / 1 | `00` | — |
| Ch 01 beat B (p≥0.62; cross-fade 0.50–0.62) | **03** (+ faint shoulders 02, 04) | grid 1 / 1; riders & noise 0.25 / 0.04 | `03` | metric swap 700ms `cubic-bezier(0.4,0,0.2,1)` |
| Ch 02 | 05 | riders 1 / 1; others 0.10 / 0.04 | `05` | as above |
| Ch 03 | 08 | riders 1 / 1; grid 0.75 / 0.5; noise 0.10 | `08` | staggered 0/120ms |
| Ch 04 | 12 | grid 1 / 1; noise 0.55 / 0.2; riders 0.10 | `12` | as above |
| Ch 05 | 18 | all three 1 / 1 + three "DAY MAX" pips at h18 with mono labels | `18` | pips pop 60ms apart, 400ms each |
| Ch 06 beat A (p<0.7) | 22 | riders 0.9 / 0.5; grid & noise 1 / 1 | `22` | — |
| Ch 06 beat B (p≥0.7) | none; all rings full, dial scales to 0.94 | 1 / 1 | word mark `24 HOURS` | 900ms ease-out |

Hour highlighting: an annular-sector wedge spanning θ(h) ± 7.5° filled with the chapter accent at 12% alpha, animated by sweeping from the previous hour's angle to the new one over 500ms; a marker dot rides each visible ring at that hour (r = that metric's value radius), scaling in over 300ms. The sticky panel background carries a radial gradient of the current accent at 8%, cross-fading over 900ms. Watermark numerals are stacked text elements cross-faded over 600ms.

**Anomaly reveal (requirement 2):** on beat B, a lime bracket from hour 02 to hour 04 draws across the grid ring via dash-offset over 700ms; a pulsing `#C8F04A` dot marks 03:00 (1.6s loop); a callout leader line runs out to r=352 with a mono card reading `03:00 · +190 MW`. The anomaly element exists only in this state and is removed on exit — it is never visible during the opening sweep.

---

## 6. Hover, focus and tooltips (requirement 7)

Each ring carries 24 invisible annular-sector hit areas (±7.5°, spanning that band plus padding), `cursor: crosshair`. Hovering sets a *focused hour*: the wedge moves to it, all visible rings show a dot at their value radius, and the centre numeral changes — with values counting up over 600ms ease-out in tabular mono. Tooltip: card anchored on the ring's outer edge along that hour's angle (radius 352 user units), clamped inside the panel; `#101A2C`, 1px border at 30% of the active metric colour, radius 10, padding 10/14, shadow `0 8px 24px rgba(0,0,0,.5)`; fades in over 120ms, out after a 90ms delay. Structure: bold time line (`08:00`), then one row per **currently visible** metric — colour swatch, name, mono value + unit. Example for Chapter 03: `08:00 / METRO ENTRIES 12,980 riders/hour / GRID LOAD 1,470 MW`. On mouseleave the readout returns to the chapter's default hour after 600ms. Keyboard: the dial is focusable; `←`/`→` step one hour, `Home`/`End` jump to 00/23, `Escape` clears. Hovering a day-ruler tick focuses that hour and clicking it smooth-scrolls to its chapter (0–3 → Ch 01, 4–7 → 02, 8–11 → 03, 12–16 → 04, 17–21 → 05, 22–23 → 06).

Below 1100px viewport width the columns stack: text first, dial inline (not sticky), one ring per chart. `prefers-reduced-motion` removes the draw-in, sweep and pulse; all transitions become 150ms opacity changes.

---

## 7. Datasets (requirement 1)

Declare three arrays indexed by hour — `subwayEntries`, `gridLoadMW`, `noiseDb` — plus derived day min/max for ring scaling. Hour 03 of `gridLoadMW` is the anomaly (requirement 2).

| Hr | Riders | MW | dB | | Hr | Riders | MW | dB |
|---|-:|-:|--:|---|---|-:|-:|--:|
|00|820|918|48| |12|8,120|1,462|68|
|01|410|862|43| |13|7,260|1,455|65|
|02|190|871|39| |14|5,840|1,398|62|
|03|120|**1,050**|37| |15|6,410|1,412|63|
|04|165|849|38| |16|8,870|1,470|65|
|05|780|868|42| |17|11,450|1,566|70|
|06|3,150|1,012|51| |18|**13,640**|**1,684**|**73**|
|07|7,420|1,246|62| |19|9,120|1,612|72|
|08|**12,980**|1,470|71| |20|6,280|1,548|69|
|09|8,240|1,352|66| |21|4,390|1,436|64|
|10|5,310|1,308|62| |22|2,870|1,262|57|
|11|5,980|1,341|63| |23|1,540|1,078|52|

All three series share the shape: deep late-night troughs (riders 120 / MW 849 / 37 dB at 03:00), a 08:00 rail peak, a modest midday bump at 12:00 in all three, and an evening crest at 18:00 that is the day's maximum for riders, load and noise.

---

## 8. Copy (word for word)

**Hero.** Eyebrow: `LANMERE · FIELD DATA · ONE DAY`. Headline: `24 Hours in a City`. Subtitle: *A city of one million people, drawn as three rings and measured every hour.* Standfirst: "Lanmere is not a dramatic city. It has no great landmark and no great crisis — just 1.06 million people who mostly want the same things at roughly the same times: a train, some power, and a quiet night. We logged its metro gates, its grid load and its noise floor for twenty-four straight hours. Then we found one hour that did not behave." Byline: `Words and charts by the Lanmere Data Desk`. Disclaimer: "All figures in this feature are illustrative and fictional." Scroll cue: `SCROLL — THE DAY BEGINS AT 00:00`.

**Ch 01 · 00:00.** Headline: *Midnight, and a small wrongness at three.* Beat A: "The last train on the Fen Street line leaves its platform at 00:48 and the city begins to let go. By one o'clock the metro is carrying 410 riders an hour. The grid has slid from its evening crest of 1,684 megawatts down to 862. And out on the pavement, the noise floor sits at 43 decibels — traffic reduced to a rumour." Pull-stat: `120 — metro entries at 03:00, the fewest of any hour`. Beat B headline: *Three hours later, something wakes up.* "At 03:00 the city draws 1,050 megawatts. An hour earlier it asked for 871. An hour later, 849. That is a jump of about 190 MW in a single hour, from a population that was asleep. The noise record rules out a crowd: 37 decibels at 03:00 is the quietest reading of the entire day. Whatever raised the load made no noise worth hearing. It was mechanical. Nine hundred metres up Marrow Quay sit twenty-two chillers, nine megawatts each, at the Northgate Thermal Battery — a building that does one thing all night: it freezes water." "Lanmere's district-cooling utility buys electricity between 02:30 and 04:30 on an off-peak tariff roughly a third of the daytime rate, uses that power to make 62 tonnes of ice, and spends the following afternoon melting it instead of running chillers. The tooth at three in the morning is not waste. It is the day's cheapest hour being bought on purpose — and one reason noon barely rises above ten."

**Ch 02 · 05:00.** Headline: *The first doors.* "At 165 riders an hour, four o'clock is a rounding error. At five it is 780, because the Halvard Street service starts at 05:04 and because bakers, cleaners and night-shift nurses all happen to live on the same side of town." Pull-stat: `05:04 — first departure`. "By six the figure triples again, to 3,150. The metro is the only system in Lanmere that runs a curve this steep; buses ease into their morning pattern gradually and the roads barely move until seven."

**Ch 03 · 08:00.** Headline: *The rush, measured at the gate.* "Between 08:00 and 09:00 the gates record 12,980 entries — the busiest hour of rail in Lanmere and more than a hundred times the traffic of three in the morning. The grid answers within the hour, climbing to 1,470 MW as elevators, kettles and signal systems join the same commute." Pull-stat: `12,980 — metro entries at 08:00`. "Noise peaks here too, at 71 decibels, though not because people are loud. It is engines idling on Ellery Road."

**Ch 04 · 12:00.** Headline: *Noon barely rises.* "Midday in Lanmere produces a bump, not a wave. Grid load at noon reads 1,462 MW against 1,308 at ten — a rise of 154 MW, less than a fifth of the climb the city makes between dawn and dinner." Pull-stat: `+154 MW — noon over ten o'clock`. "What does change is noise. At 68 decibels the hour is louder than mid-morning offices and second only to rush hour: terraces on Ellery Park, delivery vans double-parking on Kiln Street, and a hundred thousand conversations conducted at once. The city gets louder at noon before it gets busier at six."

**Ch 05 · 18:00.** Headline: *Three maxima in one hour.* "Eighteen hundred is the only hour that tops all three instruments: 13,640 metro entries, 1,684 megawatts on the grid and 73 decibels outside. But they are not the same city producing them." Pull-stat: `1,684 MW — the day's peak load`. "Rail is already thinning by 19:00, dropping to 9,120 as people head out rather than in. Power and noise climb later, because dinner starts at eight and the bar streets on Halvard fill after nine. Transit peaks in the morning; Lanmere eats at its busiest."

**Ch 06 · 22:00.** Headline: *The long descent.* "By ten the metro is down to 2,870 entries, a little over a fifth of the rush-hour figure. The grid sits at 1,262 MW and noise has fallen to 57 decibels — audible footsteps on Marrow Quay." Pull-stat: `37 dB — the quietest hour`. "The city never reaches zero. It bottoms out at 120 riders, 849 megawatts and 37 decibels, and then the whole cycle starts again. Tomorrow's first thing to switch on will be the same twenty-two chillers, at half past two in the morning."

**Methodology.** Heading: `Methodology`. "Every number in this feature is fictional. Lanmere does not exist; its transit authority, grid operator and sensor network were invented for this page to make a familiar urban rhythm legible. No real city's data was used or imitated." Then three definitions: **Metro entries** — fare gates opened per clock hour on the Lanmere Transit Authority network, counting single rides only; transfers and staff passes excluded. **Grid load** — hourly mean of five-minute citywide demand at the grid interconnection meter, in megawatts, inclusive of distribution losses. **Ambient noise** — A-weighted equivalent continuous level (dB re 20 µPa) averaged across twenty-four fixed roadside and plaza sensors, reported as an hourly mean; permitted construction hours excluded. Closing lines: "All times are Lanmere Local Time on a single Tuesday. Values are rounded to the nearest whole unit; ring radii are scaled to each metric's own daily minimum and maximum, so rings compare shape, not magnitude." Footer: `24 Hours in a City · A fictional data feature` · `Keyboard: ← → step through hours.` · link `RETURN TO 00:00`.

---

## 9. Finishing details

Text selection colour set to `#FFB43D` at 25%; focus rings 2px accent with offset; a hairline scroll progress line (2px, chapter accent) across the very top of the window; the sticky dial fades to 0 in the last 120px before Chapter 06 ends so the Methodology arrives clean; the dial's outer circle carries a barely-visible paper-grain texture via an SVG turbulence filter at 3% opacity.

---

## 10. Requirement check

1 §7 declares three 24-point arrays with plausible peaks, midday bump and night troughs. 2 Hour 03 grid load (1,050 MW) is the hidden anomaly; Chapter 01 beat B (§5) explains it via Marrow Quay ice storage and ties it to the flat noon bump in Ch 04. 3 Hero carries headline, subtitle, standfirst beside the concentric radial clock (§3–§4). 4 Six chapters at 00:00, 05:00, 08:00, 12:00, 18:00, 22:00. 5 Text left (x 80–600), sticky chart right (x 640–1360). 6 Per-chapter highlight + metric swap with 700ms animated transitions (§5 table). 7 Hover/focus tooltips with exact values (§6). 8 Methodology states the data is fictional and defines all three metrics (§8).
