# ONE TUESDAY, 1,440 MINUTES — a data-journalism page about Kestrel City

## Concept

A single scroll is one full day. Before you read anything, the page *runs* a compressed 24 hours above the fold: sky shifts from indigo night through dawn coral to flat morning blue and back, the sun climbs an arc, windows light up in a real city skyline, steam drifts off vents. It takes **36 seconds**, then fades into the article's ink-black ground — so by the time you start scrolling, you've already lived the day and your eye is adjusted to dark.

From there, scroll position *is* the clock. A fixed bottom-right chip reads out the simulated hour (05:00 → 22:36) and repaints the page's accent hue along a solar ramp. Six data sections, each anchored to one timestamp and one chart type, end with an interactive scrubber you can drag through the whole day — then a closing twist where the clock chip stops simulating and shows **your** actual local time.

The staying detail: at night, ~8% of the skyline windows never turn off. The §05 text later explains that those are the people keeping the city awake, and you'll have watched them for 36 seconds without knowing why they mattered.

## Mood, palette, type

Editorial-nightprint: dark, calm, high-contrast, generous air. Data colours are warm-vs-cool and never rainbow.

| Token | Hex | Use |
|---|---|---|
| ink (page) | `#0C1017` | background |
| panel | `#141A25` | chart cards, tooltips |
| rule | `rgba(255,255,255,.12)` | hairlines, axes |
| text | `#F3EEE6` | headlines, body |
| muted | `#9AA5B4` | decks, captions, axis labels |
| dawn accent (00–04, 22–23) | `#7C8CF8` | indigo phase |
| morning accent (05–11) | `#FFC84A` | gold |
| midday accent (12–17) | `#3FD0C9` | teal |
| dusk accent (18–21) | `#E9608A` | rose |
| series: Quay / Fenwick / Loop / Alderwood / Canal | `#FF7A5C` `#FFC84A` `#3FD0C9` `#8E9BFF` `#6BD98A` | streamgraph, scrubber |

Type (Google Fonts): **Fraunces** 600/700 for the masthead and section titles; **Newsreader** 400 + italic for body and pull quotes; **IBM Plex Mono** 400/500 for every number, axis tick, label and stat unit. Numbers in charts are always mono so they align optically.

## Layout

1440×900 viewport, content max-width **1180px**, centred. Each section: 220px sticky left rail (big Fraunces hour stamp in current accent + a 24-tick vertical ladder with the active tick enlarged), then an **860px** right column, gap 90px. Section padding 150px top / 170px bottom. Hero and §06 are full-bleed panels.

## Copy (word for word)

**Masthead (hero, over the animation):**
kicker: `KESTREL CITY · ONE TUESDAY IN MAY`
H1: `One Tuesday, 1,440 Minutes.`
deck: `We followed a city of 1,284,000 from the first tap-in at 03:58 to the last ferry at 01:46 — in five data sets.`
stat strip (mono): `1,284,000 PEOPLE · 96 DISTRICTS · 2,520,000 METRO TAPS · 01:46 LAST FERRY`
buttons: `[ Skip to the story ↓ ]` and, after the run ends, `[ ↻ Run the day again ]`.

**§01 — `05:00` / “The city wakes on a schedule it sets for itself”**
Two paragraphs (~75 words): *Between 03:00 and 04:00, Kestrel City's metro carries 4,120 people. Four hours later the same system moves a crowd twice the size of the city's entire population-adjacent commute… The step is not gradual. It happens at 06:00 and it does not stop until 09:00.*
Stats (count-up on entry): `03:58 — first tap-in, Ferry Steps gate` · `49× — how much busier the evening peak is than 3 a.m.` · `78% — of all daily trips fall inside four hours`.
Chart caption: *Metro tap-ins per hour. Hover any bar for the exact count.*

**§02 — `08:12` / “Ninety seconds of crush”**
*Each band is one line; its width is riders, not time. Watch the commuter lines swell at 08:00 and drain by ten — and watch Canal Line, the sightseeing route, fill up only after they leave.*
Stats: `182,000 — riders across five lines in the 08:00 hour` · `0.3 m² — personal space per person on Quay Street platform at 08:14`.

**§03 — `13:20` / “A city with its own weather”**
*Walk nine minutes from Alderwood Park to the Fenwick Rail Yards and you cross 9.2 °C. Tree cover, not distance, explains almost all of it.*
Stats: `34.1 °C — hottest surface reading, Fenwick Rail Yards` · `24.9 °C — coolest, Alderwood Park`. Toggle: `[ Surface temperature ] [ Tree cover ]`.

**§04 — `17:45` / “Where the noise lives”**
Pull quote (Newsreader italic): *“We treat quiet as a luxury because we budget it that way.” — Dr Ines Alvara, Kestrel City Institute of Acoustics.* Stats: `25 dB — biggest day-to-night drop, Prewett Viaduct` · `10 dB — roughly half the perceived loudness`.

**§05 — `22:36` / “Nobody said the city sleeps”**
*42% of all movement between midnight and 05:00 is healthcare, logistics, cleaning or hospitality. The ribbon below is the whole population; the thin band at the bottom is those people.* Stats: `1 in 9 — residents awake after midnight` · `38,400 — still moving at 04:12`.

**§06 — `Drive the day` / “Scrub all 1,440 minutes”**
Instruction line: *Drag across the chart. Arrow keys move 15 minutes; hold Shift for an hour; press Space to play.* Button: `[ ▶ Play the day ]`. Readout labels: `METRO TAPS/HR · BUS BOARDINGS/HR · ROAD NOISE dBA · GRID LOAD MW · SUN ELEVATION`.

**§07 — “What a day adds up to”**
Closing paragraph (~60 words) on inequality of quiet and canopy, then the reveal: `It is 14:32 where you are.` (live local time). Button: `[ ↑ Back to morning ]`.

Under every chart: `<details>` labelled **“Read the numbers as a table”**, opening to an accessible data table.

## The animations, timed

**Hero (0–36s, then static):** 1.5 real seconds per simulated hour, starting at 02:00. Sky gradient interpolates through five keyframes (top/bottom/sun): `#05070F/#0C1120` → `#0A1020/#22183A` → `#2B2545/#C4614F` → `#7FB6D9/#CFE3EC` (daylight) → back to ink. Sunrise 04:52, sunset 20:38; sun and moon ride a quadratic arc from x=120,y=760 through apex (720,140). Rain streaks for one second at 03:20. Skyline is three SVG layers in the bottom 38%; mid-layer windows light `#FFD9A0` on a seeded stagger from 17:20–22:40 and switch off 23:30–02:00, except a fixed 8% that stay lit. Ambient loops independent of clock: vent steam rising/fading every 5s (staggered), a tram crossing the viaduct every 6s, a ferry dot with a wake line at 11:00 and 17:30, one aircraft at 20:40. Mouse parallax ±8px on layers until the run ends. At t=36s the panel fades to ink over 900ms and the deck + scroll cue rise in.

**Scroll:** top progress hairline (3px) fills in the current accent; clock chip cross-fades between section anchor hours with an 800ms hue transition on a soft radial glow behind content; hour stamps slide up 24px as sections enter. Bars grow from baseline, 12ms stagger (~430ms total), peak bar tinted accent. Streamgraph paths draw with a stroke-dash reveal (900ms) then fill fades in. Heat cells pop in on a diagonal wave (700ms). Lollipops extend left-to-right per row, 60ms apart. §03 mode toggle cross-fades cell colours over 600ms and swaps the legend gradient. §06 playhead sweeps 00:00→24:00 in **12s** on `[ ▶ Play the day ]`, easing linearly, stopping at cursor hour if dragged; legend chips mute a series to 12% opacity.

`prefers-reduced-motion`: hero renders its final daylight frame with no animation, all charts appear complete, no scroll-linked hue transitions, scrubber still interactive.

## Data (deterministic)

**Metro tap-ins per hour (thousands), 00→23:** `12,7,5,4,6,28,96,164,182,140,131,138,152,139,133,144,161,188,201,168,131,97,61,32` (total 2.52M).

**Streamgraph, five lines by hour:**
Quay `24,45,49,33,27,28` · Fenwick `21,38,42,30,26,27` · Loop `18,31,33,24,21,22` · Alderwood `17,28,30,25,23,24` · Canal `16,22,28,28,34,37`, for hours **06,07,08,09,10,11** (columns sum to 96/164/182/140/131/138). Interpolate between buckets with Catmull–Rom smoothing; stack in the listed order.

**Heat grid:** 12×8 = 96 cells, 56px, 8px gaps (760×504). Derive surface temperature by distance falloff from three hot anchors — Fenwick Rail Yards 34.1, Central Station forecourt 32.6, Ordnance Bridge approach 31.9 — minus cooling around the canal corridor and Alderwood Park (24.9); add seeded ±0.4 noise per cell so it reads organic. Legend 24→35 °C from `#7FB6D9` to `#FF6B4A`. Second mode shows tree canopy 0–38% (`#141A25`→`#6BD98A`). Eight cells permanently labelled: Fenwick Rail Yards, Central Station, Ordnance Bridge, Canal Quay, Kell Water, Alderwood Park, Prewett Viaduct, Vellum Street. Hover shows `K-## · 31.4 °C`.

**Noise dumbbells (dBA at 17:45 / 03:15):** Halberd Row 81/59, Vellum Street 78/54, Ordnance Bridge 76/52, Ferry Steps 73/48, Kestrel Loop 71/47, Prewett Viaduct 69/44, Canal Quay 66/41, Sallow Lane 58/33. Rows top-to-bottom in that order; x-axis 30–85 dBA with gridlines every 10.

**Awake ribbon (% of population awake, 00→23):** `22,14,9,7,8,16,38,64,79,84,86,87,88,88,87,87,88,89,90,89,86,78,58,34`, smooth-stacked over a 2.6%-tall “essential services” band in accent colour; night bus note `N9 every 40 min after 23:30 · 1,900 boardings`.

**§06 scrubber:** four series over 24h — metro taps (= bar chart above), bus boardings = metro × 0.62 + 8k, road noise dBA = a smooth curve peaking at 78 dBA/17:30 and troughing at 41 dBA/04:00, grid load MW from 480 to 1,190 peaking 19:00. Sun elevation computed from sunrise 04:52 / sunset 20:38; readout swaps `SUN 34° UP` for `SUN BELOW HORIZON`.

## Finishing details

Cursor-following tooltips (panel `#1B2436`, 1px rule border, 8px radius, mono, 120ms position lerp). Stat figures count up over 700ms with a tabular-width reservation so nothing reflows. Chart cards have a 1px top hairline in the section accent that draws outward on entry. The scrubber remembers your last hour when you scroll back up. Footer, mono and small: *“Figures are illustrative, built to demonstrate data-journalism form; they are modelled on the shape of open transit, land-surface-temperature and noise-monitoring feeds and do not describe a real city.”* plus `[ About this page ]` opening a short methodology note listing each series' imagined source. Scroll cue: a 1px vertical line that grows and retracts every 2.4s beneath `Scroll to begin`.
