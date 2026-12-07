# 24 Hours in a City — Design Spec

## 1. Concept

A single ordinary Tuesday in **Lanmere**, told through three instruments that never stop: fare gates, transmission meters, street microphones. The page behaves like the day it describes — it starts at night, warms toward midday, cools again, and hides one small wrongness in a sea of plausible numbers that the reader must find for themselves before we point it out.

The surprise is the opening **clock face**: three concentric radial charts stacked on one dial turn raw time-series into a single recognisable shape — an animal breathing. The thing that stays is the pinned right-hand chart, which quietly changes *what* it measures as you scroll, so the reader feels the article switching instruments mid-sentence.

## 2. Palette & Typography

Background layers interpolate per chapter (fixed full-bleed layer behind everything):

| Chapter | Top hex | Bottom glow hex |
|---|---|---|
| Hero / Ch I (00:00) | `#0B0F1A` | `#141C2C` |
| Exhibit (03:00) | `#08131A` | `#0E2C33` |
| Ch II (05:00) | `#171426` | `#3A2440` |
| Ch III (08:00) | `#1E1508` | `#4A2F0B` |
| Ch IV (12:00) | `#121A1C` | `#1D2A2E` |
| Ch V (18:00) | `#1D0F16` | `#3C1220` |
| Ch VI / Methodology | `#0B0F1A` | `#241A12` |

Ink and data colours: text warm white `#EDE7DC`, muted `#8B93A1`, hairlines `rgba(237,231,220,.10)`.
Metric series — **Subway entries** `#F5A524` (sodium amber), **Electricity load** `#35C4B5` (grid teal), **Ambient noise** `#EF5D8F` (street rose). Anomaly marker `#FF5E3A`. Tooltip card inverts to paper: `#EDE7DC` background, `#12161D` text.

Fonts (Google Fonts): **Instrument Serif** (headline, chapter titles, ghost numerals), **Newsreader** (body copy, 400/500 italic for pull quotes), **IBM Plex Mono** (kickers, axis labels, all figures — tabular numerals).

## 3. Data (index = hour 0→23)

*Subway entries, riders/hour:* 9420, 5310, 3180, 2460, 4150, 11860, 34700, 78240, 112450, 84300, 52900, 46150, 55620, 53480, 47300, 55900, 72600, 96500, 110200, 82400, 61300, 45900, 33600, 21750

*Citywide electricity load, MW:* 702, 668, 651, **848**, 645, 674, 792, 1015, 1196, 1163, 1141, 1196, 1258, 1236, 1204, 1247, 1238, 1312, 1394, 1481, 1436, 1268, 1024, 838

*Average ambient noise, dB(A):* 48.6, 44.1, 41.9, 40.7, 41.5, 45.8, 55.2, 64.9, 71.4, 68.2, 65.5, 66.8, 69.3, 68.7, 66.4, 67.6, 69.8, 71.2, 73.6, 72.1, 67.9, 62.4, 56.7, 52.9

Each series has morning and evening peaks, a smaller midday bump (indices 11–13) and late-night lows. **The hidden anomaly** is index 3 = 848 MW; its neighbours imply ~648 MW, so the spike is **+200 MW**.

## 4. Layout

Window 1440×900. Body gutter 88px left/right → inner width 1264px. Total page height ≈ 7,200px. Fixed background layer; top hairline scroll-progress bar (3px tall, amber→teal gradient) across full width.

**Hero (900px).** Left column x=88, width 470, vertically centred: mono eyebrow `THE LANMERE OBSERVER · DATA DESK`, Instrument Serif headline at 96/1.0 "24 Hours in a City", Newsreader deck at 25px, standfirst at 17px muted, then byline `By the Data Desk — 14 March`. Right: SVG dial 640×640 with centre at x=1032, y=450. Scroll cue bottom-left: vertical 1px rule with a travelling dot and mono label "Scroll to begin", fading out after first scroll input.

**Body.** Two columns from hero end to methodology start: left text column 470px wide (sticky mini chapter tag in its margin, top of viewport), right sticky panel **690×600 at `top:130px`**. Each block is a sibling with min-height 780px; body copy starts at ~240px from the block top. A 220px outlined Instrument Serif ghost numeral (opacity .08) sits behind each chapter's heading.

**Methodology** — full-width band, max 900px centred, then a footer rule with credits.

## 5. Opening clock face

SVG viewBox `0 0 640 640`, centre (320,320). Hour 0 at 12 o'clock, clockwise; hour *h* sits mid-sector at `h×15° + 7.5°`. Three closed smooth curves (Catmull-Rom) drawn as radial areas between a base radius and a value radius, each metric scaled to **its own maximum**:

- Noise: base r=232 → max 296
- Electricity: base r=158 → max 220
- Subway: base r=84 → max 146

Faint circles at the three base radii, 24 radial ticks (long at every third hour), mono labels `00 03 06 … 21` outside at r=318. Centre well (Ø150px) shows stacked "24 HOURS / LANMERE". Legend below the dial: three rows, swatch + label + daily peak value; hovering a row dims the other two rings over 200ms, clicking isolates it until clicked again.

**Load animation:** 0–900ms headline mask-reveals line by line; 600–1600ms deck and standfirst fade up 14px; 900ms dial grid draws clockwise via dash-offset over 900ms; 1200ms, 1650ms, 2100ms the three rings sweep in (rotating clip 0→360°, 1100ms each, easeOutCubic) with fill fading behind the sweep. A 1px "hand" then makes one revolution in 8s and parks at hour 0.

**Hover:** invisible 15° wedge hit areas. Hovering brightens that sector, draws a faint radial line from centre to rim, and swaps the centre readout to: hour (`03:00`, mono 28px) plus three rows `SUBWAY 2,460 · LOAD 848 MW · NOISE 40.7 dB` with values in tabular mono. Restores on leave over 150ms.

## 6. Pinned main chart (all six chapters + exhibit)

Panel: header 76px — big hour stamp `00:00` (Instrument Serif? no: IBM Plex Mono 44px, letter-spacing -.02em), roman chapter tag above it in mono 11px, and a one-line caption to the right that changes per metric ("Subway entries · riders per hour", "Citywide electricity load · MW", "Average ambient noise · dB(A)", "All three, indexed"). Plot: SVG viewBox `0 0 640 420`, padding left 56 / right 16 / top 28 / bottom 36; 24 hour slots ≈ 23.8px wide, points at slot centres.

Series rendering: smooth area+line for the active metric only — line 2.5px round join in the metric colour, fill gradient from that colour at 30% to transparent at the baseline; dots r=3.2 at .5 opacity. Four horizontal gridlines with mono 11px value labels that animate to the new scale. X labels every third hour plus small triangles on the baseline for the seven story hours; the current chapter's triangle becomes a filled marker in the metric colour. Active hour: vertical guide line, dot enlarged to r=7 with a warm-white ring, and a paper-toned flag above showing the exact value.

Bottom row of the panel: three clickable metric chips (Subway / Electricity / Noise). They reflect the story's current choice; clicking one overrides it manually until the next chapter is entered. Bottom-right corner: an 84px **mini dial** repeating all three hero rings with a hand that rotates to the active hour.

**Hover anywhere in the plot:** full-height column hit zones (23.8×360px) so the reader need not be precise; a paper tooltip rises 4px over 160ms near the cursor showing e.g. `19:00 — 72.1 dB`, clamped inside the panel, and the guide line follows. Keyboard: focusing the chart and pressing ←/→ moves the active hour and shows the same readout.

## 7. Scroll choreography

An IntersectionObserver with `-45% 0px -45%` root margins sets the active block. On entry (~320ms): background gradient interpolates over 900ms; ghost numeral crossfades; chapter text blocks fade up in sequence, 60ms apart; hour stamp digits roll vertically (old slides up, new in) over 280ms; mini-dial hand rotates by shortest arc.

Chart behaviour on entry:
- **Metric changes:** old area collapses to baseline and the line strokes out over 180ms; gridline labels crossfade with unit swap; new series draws left→right over 700ms easeOutCubic as its fill fades in.
- **Same metric returns:** no redraw — the highlight glides along the x-axis from the previous hour to the new one over 600ms easeInOutCubic.

Chapter sequence: **I · 00:00 → Noise** (night soundscape). **Exhibit · 03:00 → Electricity, zoomed.** **II · 05:00 → Subway.** **III · 08:00 → Electricity.** **IV · 12:00 → Subway.** **V · 18:00 → Noise.** **VI · 22:00 → all three overlaid** on a normalised axis with the legend inline, lines drawing staggered 150ms apart.

**Exhibit zoom:** x-domain switches to hours 22→06; points animate to new positions over 700ms. The 848 MW point is drawn in `#FF5E3A` at r=9 with a slow pulse (opacity .5→1, 1.6s) that stops after 20s of the block being active. A dashed muted polyline extrapolates through 03:00 labelled "expected overnight load", with a vertical connector and flag "+200 MW above trend". A second dashed ghost line sits ~235 MW lower, labelled "same hour in June, before Kestrel Point II". The exhibit block is styled as a cold card: `#101820` fill, 3px teal left border; its ghost numeral reads `03:00`.

## 8. Visible copy (verbatim)

**Hero.** Eyebrow: "THE LANMERE OBSERVER · DATA DESK". Headline: "24 Hours in a City". Deck: "One day in Lanmere, measured three times over: who moves, what burns, and how loud it gets." Standfirst: "We tracked an ordinary Tuesday — no holiday, no strike, no rain — across the city's three living systems. What follows is that day, hour by hour, with one hour that does not behave." Cue: "Scroll to begin".

**I · 00:00 — The city dims to a hum.** "At midnight Lanmere's noise floor sits at 48.6 dB — roughly a quiet library with one page turning. By three in the morning it has fallen further, to 40.7 dB, lower than anything in the city's ninety-year sensor archive." / "The night crew measured from station LM-07 on Farrow Street, between the tram depot and the river. 'You can hear infrastructure at this hour,' says Nour Achebe-Hall of Lanmere Metro Control. 'Transformers. The last tram. Somebody's freezer.'" Callout: "40.7 dB — the quietest hour of the day".

**Exhibit · 03:00 — The hour that refuses to go quiet.** "Follow the overnight electricity line and something interrupts it. At 03:00 citywide load rises from the roughly 648 megawatts its neighbours imply to 848 MW, at the one hour when Lanmere should be drawing as little power as physically possible." / "The cause is not old industry. It is Kestrel Point, the former telephone exchange at Harrow Quay that became a data hall in November. Between 02:45 and 03:35 every night it runs the transit authority's fare reconciliation and overnight video-analytics jobs on a fixed schedule, pulling about 165 megawatts with it. The Bramwharf Cold Store across the water adds another 35 for its nightly pull-down cycle." / "'It is the most predictable thing on the grid,' says Dr. Petros Lindqvist of the Lanmere Power Authority. 'We plan around it like a train timetable. Almost nobody notices, because it happens while everyone is asleep.'"

**II · 05:00 — First trains, first bread.** "The first northbound train leaves Harrowgate at 05:04. By five o'clock the subway is carrying 11,860 riders, up from a nightly trough of 2,460 at 03:00." / "It is not commuters yet; it is bakers, nurses and the two night ferry crews. 'The five o'clock crowd doesn't commute,' says Achebe-Hall. 'They arrive.'"

**III · 08:00 — The kettle effect.** "Grid load crosses one gigawatt at 07:00, having added 341 megawatts since five. By eight it reaches 1,196 MW." / "Lanmere's morning peak is not industry. It is kettles, showers and forty thousand induction hobs coming on at once, stacked directly behind the transit rush. Dr. Lindqvist calls it 'the flattest ramp we still have to buy power for.'"

**IV · 12:00 — The midday bump.** "There is no lunch-hour collapse. Subway entries rise again at noon to 55,620 riders, a second and smaller wave that holds from eleven until two." / "It belongs to deliveries and errands: couriers on foot and by bike, market runners, students trading out of the university district. Planners once called it 'the shape of a city that works from home half the week.'"

**V · 18:00 — Loudest hour.** "Ambient noise peaks at 73.6 dB at 18:00, within two decibels of a vacuum cleaner at one metre." / "'At six the city stops averaging,' says acoustician Ruth Vail. 'Everything becomes discrete again — brakes, shutters, four hundred conversations.'"

**VI · 22:00 — Three rhythms, one axis.** "Put all three lines on one chart and Lanmere looks like a single animal breathing: riders, then megawatts, then decibels, each lagging the last by about forty minutes." / "By 22:00 entries have fallen to 33,600 riders, load to 1,024 MW and noise to 56.7 dB. The city has not gone quiet so much as changed key — and at 03:00 it will do so once more."

**Methodology.** "All data in this feature is fictional. Lanmere, Lanmere Metro, the Lanmere Power Authority, Kestrel Point and every sensor named here are invented; no real operator contributed these numbers. Three metrics are measured hourly across one day. *Subway entries* — the count of fare-card taps at station gates per hour, summed across all 214 stations. *Citywide electricity load* — average demand in megawatts, taken as one-hour means from transmission-meter data. *Ambient noise* — A-weighted equivalent continuous sound level in decibels, averaged across 38 street-level sensors including station LM-07 on Farrow Street. On the opening clock face each ring is scaled to its own maximum so all three rhythms are visible at once; hovering any point reveals the true value." Footer: "The Data Desk · Lanmere Observer · All figures fictional".

## 9. Requirement map & finishing touches

1 Three datasets as JS arrays of 24 plausible values — §3, with morning/evening peaks, midday bump at 11–13, night lows. 2 Anomaly hidden at index 3, explained in the Exhibit chapter — §6/§8. 3 Headline, deck, standfirst plus 24-hour concentric radial clock — §4/§5. 4 Six chapters at the specified hours — roman numerals I–VI. 5 Text left, sticky chart right — §4. 6 Hour highlight plus metric switching with animated morph per chapter — §7. 7 Hover any data point for exact values on both charts — §5/§6. 8 Methodology note declaring fiction and defining each metric — §8.

Details that finish it: a very low-opacity SVG turbulence grain over the whole page; tabular numerals everywhere figures appear so nothing jitters during value changes; pull quotes in Newsreader italic with a 2px rule that grows downward as the quote enters; the anomaly marker's only colour flash on the page, reserved for the exhibit; and `prefers-reduced-motion` collapsing every morph to a 120ms crossfade with no sweep or pulse.
