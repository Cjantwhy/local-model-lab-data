# 24 Hours in a City — Design Spec
*Scrollytelling data feature for the fictional city of Lanmere · desktop 1440×900*

---

## 1. Concept

One ordinary Tuesday, told through three instruments bolted to the pavement: pedestrian counters, grid meters, sound-level loggers. The visitor scrolls downward and the clock in a fixed panel climbs from midnight to just before noon, afternoon, past midnight again — while three thin curves draw themselves across the day, each one peaking at a different hour.

The editorial spine is **the lag**: noise peaks at 17:42, people peak at 18:20, electricity peaks at 20:15 — and by half past three in the morning foot traffic has fallen to two percent of its daily maximum while the grid is still carrying forty-two percent. Nine units in ten of that overnight load belong to nobody: refrigeration plants, pumping stations, server rooms, street lighting on timers. The city does not sleep so much as idle.

The finding that should stay with the visitor is delivered as a physical inset at 03:25 — a stacked bar showing where Lanmere's electricity actually goes in the small hours, topped by an unexpected slice: **the largest single load after midnight isn't residential or commercial at all; it's the refrigeration plant behind two grocery distribution depots (96 MW).**

Tone: print restraint. No gradients-on-type, no parallax gimmicks. Warm paper, hairline rules, one serif for prose, monospace for every number. The only "spectacle" is a small silhouette of three buildings whose lit windows are driven directly by the megawatt figure — data you can look at rather than read.

---

## 2. Mood, palette, typography

**Mood:** newsprint at a desk lamp; quiet authority; a hint of night.

| Role | Hex |
|---|---|
| Paper (page background) | `#FAF7F1` |
| Panel / card fill | `#FFFDF8` |
| Ink (primary text, chart strokes) | `#16181B` |
| Muted text | `#6E6A61` |
| Rules / hairlines | `#DFD9CC` |
| Foot traffic series | `#B03A2E` (brick) |
| Electricity series | `#C08A16` (amber, with label variant `#7A5606`) |
| Noise series | `#2F5D62` (slate teal) |
| Annotation / event accent | `#8A3B5A` (plum, used sparingly) |

**Type (Google Fonts):** **Newsreader** 400/500/600 + italic for headline and body copy; **IBM Plex Sans** 400/500/600 for kickers, labels, nav; **IBM Plex Mono** 400/500 with tabular numerals for every figure, the clock, and axis ticks.

---

## 3. Page architecture

Content column max-width **1280px**, centred (80px side margins at 1440). Vertical rhythm generous: sections separated by a 1px `#DFD9CC` rule with a small-caps section number sitting on it (`01 — THE SMALL HOURS`).

**Fixed top ribbon (all screens).** A 4px bar across the viewport top that fills left-to-right as the day progresses; inside it, right-aligned, a mono time label (`03:25`) and beneath it the word for the phase (`SMALL HOURS`, `DAWN`, `MORNING`, `MIDDAY`, `AFTERNOON`, `EVENING`, `NIGHT`). Bar fill colour interpolates between sky stops (see §6). Hidden until the reader reaches the scrolly section; fades out after it.

### 3.1 Hero — 900px tall
Kicker (Plex Sans 600, 12px, tracking `0.14em`, uppercase): **LANMERE · A DAY IN THREE NUMBERS**. Headline "24 Hours in a City" set in Newsreader 600 at **108px**, line-height 0.95, left-aligned to the content column, max 13ch. Dek (Newsreader italic, 25px/1.5, measure 40ch), below: *"We followed one city through a single Tuesday — its footsteps, its current and its noise. Only one of those three measures pays any attention to whether anyone is awake."* Byline block above the headline, hairline rules top and bottom: **By the Lanmere Data Desk** · left-aligned small pill reading **SIMULATED DATA** (1px border `#DFD9CC`, Plex Sans 600, 10px, letterspaced).
Behind everything: an SVG of the three metric curves for the full day at low opacity (`0.10`), drawing themselves via stroke-dashoffset over **1.8s** on load, staggered by 300ms. A 24px chevron centred at the bottom loops a 2.4s vertical nudge; removed permanently after first scroll.

### 3.2 Scrollytelling stage — nine steps
Two-column grid: text column **540px** left, gap **88px**, sticky instrument panel **620×600px** right (top offset 120px). Each step block is **92vh** tall with its copy vertically centred; the first and last get extra top/bottom padding so the clock can settle.

### 3.3 Closing sections
**(a) "One day, all three at once"** — full-width chart card `1280×560px`, hairline border, paper fill. Three stacked strips sharing one x-axis (each strip 130px tall, 14px gaps), y labels inline top-left of each strip (`FOOT TRAFFIC · index, peak = 100`, `ELECTRICITY · megawatts`, `NOISE · dB(A)`), vertical hairline grid at 00/03/06…/24.
**(b) "Five years of the same evening"** — a 620px card beside a 500px text column: three ghost curves of electricity between 17:00 and 01:00 for 2016, 2020, 2025, with the peak marker drifting right each year (18:55 → 19:40 → 20:15).
**(c) "The finding"** — three stat blocks on one row separated by hairlines: `2%` / foot traffic at its daily minimum, as a share of peak; `42%` / electricity at the same moment; `31 dB(A)` / the quietest reading recorded. Below them a single sentence in Newsreader 600 at 34px: *"The city does not switch off overnight. It changes shift."*
**(d) "About this data"** and footer — see §8.

---

## 4. The data (define verbatim, in code)

Three arrays over one calendar Tuesday, **hourly anchors**, hour `h0` … `h23`, plus a tail value for the chart's right edge at 24:00. Interpolate with monotone cubic splines to ~1-point-per-minute resolution. Add no random noise — every number quoted in the copy must sit exactly on the curve.

| Hour | Foot index (peak = 100) | Electricity MW | Noise dB(A) |
|---|---|---|---|
| 00 | 22 | 692 | 46 |
| 01 | 11 | 604 | 38 |
| 02 | 5 | 536 | 35 |
| 03 | 2 | 492 | 32 |
| 04 | 4 | 486 | 33 |
| 05 | 14 | 604 | 44 |
| 06 | 36 | 700 | 52 |
| 07 | 63 | 812 | 59 |
| 08 | 74 | 883 | 64 |
| 09 | 63 | 858 | 62 |
| 10 | 57 | 846 | 62 |
| 11 | 59 | 852 | 63 |
| 12 | 69 | 880 | 65 |
| 13 | 70 | 902 | 66 |
| 14 | 64 | 893 | 65 |
| 15 | 62 | 888 | 64 |
| 16 | 69 | 903 | 66 |
| 17 | 85 | 962 | 71 |
| 18 | 98 | 1048 | 72 |
| 19 | 91 | 1116 | 68 |
| 20 | 78 | 1170 | 65 |
| 21 | 60 | 1146 | 60 |
| 22 | 34 | 1078 | 57 |
| 23 | 24 | 966 | 54 |

**Sub-hour authored points (override the interpolated curve at these exact coordinates, blending over ±20 minutes):**
- Foot: `08:15 → 79` (morning maximum) · `18:20 → 100` (**daily maximum**) · `23:15 → 27` (last-tram surge) · `03:25 → 1.9` (**daily minimum**).
- Noise: `17:42 → 74` (**daily maximum**) · `08:12 → 66` · `03:25 → 31` (**daily minimum**).
- Electricity: the **timer step** — a monotone rise from `04:39 = 470 MW` to `04:57 = 558 MW`, then onward into hour 05. Rendered as a visible notch in an otherwise falling curve; it is part of the series, not an annotation overlay.
- Electricity peak marker: `20:15 → 1187` (**daily maximum**).

**Event objects (drive annotations and one inset):**
```
EVENT_SHIFT_START   t=04:57  metric=electricity  Δ=+88 MW over 18 min, sustained
EVENT_QUET_MINUTES  t=14:12  metric=noise        −7 dB(A) for 19 minutes
                             (Ferrier St water-main repair), citywide −0.6 dB
```

**Derived constants used in copy:** peak foot traffic = **384,000 person-passages/hour** (index × 3,840); daily electricity maximum = **1,187 MW**; sensor network = **340 sites**; city population stated as **1.2 million**.

**Overnight load breakdown at 03:25 (total 496 MW)** — for the inset stacked bar, drawn in this order bottom-to-top with these colours derived by stepping the amber `#C08A16` from light to dark:
Refrigeration and cold chain **96** · Street lighting and signage **104** · Data centres and telecoms **84** · Water pumping and treatment **72** · Hospitals and other round-the-clock services **66** · Ventilation, pumps and lifts in empty buildings **40** · Homes still awake **34**.

---

## 5. Instrument panel (620×600)

No card fill, no shadow — the panel lives on the page background, divided by hairlines.

**Row A, y 0–112.** Left: the clock — `HH:MM` in IBM Plex Mono 500 at **72px**, tabular numerals, ink; above it a Plex Sans label `LANMERE · TUESDAY`; beneath it a phase word (`SMALL HOURS`) in muted 11px uppercase. Right: three stacked stat rows, each 34px tall — an 8×8 colour swatch, the metric name in Plex Sans 600 11px uppercase tracking `0.1em`, then the live value right-aligned in Plex Mono 500 at 28px with a muted unit (`index`, `MW`, `dB(A)`). The row whose metric is this step's *lead* gets full ink weight; the other two drop to `#6E6A61` over **400ms**.

**Row B, y 128–452.** Three stacked curve strips, each 96px tall with 12px gaps: foot traffic (area fill at 0.10 alpha of brick), electricity (line only, amber, 2px), noise (line only, teal, 2px). Full-day domain 00:00–24:00 on every strip; hairline vertical grid at 00/06/12/18 shared across all three — the alignment *is* the argument. Each series reveals left-to-right via clip-path as the clock advances (no re-drawing). A **playhead** — a 1px ink rule with a 5px dot on each strip where it meets the curve, plus a small mono timestamp chip riding above the top strip — tracks the current time exactly. Annotations appear only when their moment is reached: three plum peak markers (`LOUDEST · 17:42`, `BUSIEST · 18:20`, `MOST POWER · 20:15`), a callout on the electricity notch (`THE TIMER CITY STARTS · +88 MW IN 18 MINUTES`), and two bracket labels on the foot strip (`MORNING RUSH = 79% OF EVENING`). Each fades in over **350ms** with a 4px rise.

**Row C, y 476–600.** The building. A `620×124` SVG:
- **Sky**: linear gradient interpolated across time stops — `#0D1120` (00:00–03:30) → `#1B2237` (05:00) → `#4A4E63` with a horizon band of `#8C6F6B` (06:30) → `#DCD7C9` day (09:00–18:00) → `#C9BFAE` (19:30) → `#5A4E52` (21:30) → `#161C2B` (23:00). Stars are 40 one-pixel dots at opacity 0.7, present only between 21:00 and 05:00, fading over 40 minutes either side.
- **Silhouettes**: three blocks on a street line at y=112 — widths 96 / 132 / 78px, heights 86 / 104 / 70px, fill `#1D2027` at night and `#3A3B3C` by day. Windows are 7×9px rectangles on a 13×15px pitch (the wide block carries 8 columns × 6 rows; the others scale). **Lit-window count = round(litFraction × totalWindows)**, where litFraction maps electricity from `470 MW → 0.06` to `1187 MW → 0.92`. Lit windows are `#F5C55A` with a soft blurred glow behind them; unlit windows vanish at night and become 0.35-alpha hairlines by day. When the count changes, windows turn on/off individually in a randomised order staggered across **600ms**.
- **Street**: pedestrians as 3×8px ink ticks drifting horizontally along y=112; count = `round(footIndex × 0.55)` (max 55), speed slightly proportional to index, wrapping at the edges. One 34×9px tram rectangle crosses left-to-right every ~11s between 06:00–09:00 and 17:00–20:00 only.
- **Noise**: three concentric arcs above a lamppost at x=580, stroke teal; radius fixed, but stroke-width `0.5 → 3.5` and opacity `0.05 → 0.65` mapped from `31 → 74 dB(A)`, pulsing on a **2.4s** cycle whose amplitude scales with the same value (so it is almost still at 03:25).

---

## 6. Scroll behaviour and copy, step by step

Steps are observed with an IntersectionObserver (rootMargin `-45% 0px -45% 0px`). On entry, the clock animates from its current value to the step's time using eased interpolation of minutes-since-midnight over a duration proportional to distance but clamped to **900ms–2200ms**; all readouts, curves' clip-path, annotation visibility and building state track that single animated `t`. Scrolling backwards replays it in reverse. Only one step is active at a time; each text block fades from 0.35 to 1.0 opacity over **400ms** as it becomes active (and stays readable, never fully hidden).

**Step 1 — 00:07 · lead: foot traffic.** *Just after midnight the sensors can still hear the city, though hardly anyone is in it. Lanmere's counters log 84,500 passages this hour — about a fifth of what they log at half past six in the evening. The grid is drawing 692 megawatts, well over half its busy-evening load. On Ferrier Street a meter reads 46 decibels, which is roughly the sound of a city idling.*

**Step 2 — 03:25 · lead: electricity + FINDING INSET.** *Here is the strangest number in the dataset. By half past three, foot traffic has fallen to two percent of its daily peak. Electricity has fallen only to forty-two percent. Noise has genuinely dropped — thirty-one decibels, quieter than a library. Two of our three instruments have gone to bed; the third hasn't noticed.*
The inset animates in below this paragraph (**500ms**, hairline border, paper fill): the stacked overnight-load bar with each slice labelled by name and MW on hover-on-arrival (staggered **80ms** apart), caption: *Where Lanmere's electricity goes at 03:25. The single largest slice is not a home — it is the refrigeration plant behind two grocery distribution depots.*

**Step 3 — 04:57 · lead: electricity.** *At twenty to five, something happens that no commuter will ever notice. Between 04:39 and 04:57 the city's demand climbs eighty-eight megawatts in eighteen minutes — a steeper rise than any other before nine o'clock. It is not an event; it is a schedule. Bakeries, laundries, hospital theatres, brewery kettles and ten thousand fixed-timer appliances start at once.*

**Step 4 — 06:48 · lead: noise.** *Noise wakes before people do. Refuse collection, first trams, ovens: by 06:48 the city is already eleven decibels louder than it was three hours earlier, while foot traffic is still barely a third of its morning peak. For forty minutes the sound of Lanmere belongs almost entirely to machines.*

**Step 5 — 08:15 · lead: foot traffic.** *The commuter maximum arrives broad and shallow at 08:15 — an index of 79. The evening will reach 100. In other words, the morning rush moves about four fifths as many people as the night out does, which is not how a city usually describes itself.*

**Step 6 — 12:30 · lead: all three.** *Midday is the flattest stretch of the day on all three measures at once. The grid holds around 890 megawatts for five hours; foot traffic never leaves the range 57 to 74. If you had to run Lanmere on its average hour, this would be it — and nothing much happens in it.*

**Step 7 — 14:12 · lead: noise + QUIET-MINUTES CARD.** *For nineteen minutes at twenty past two, a burst water main closes Ferrier Street. The block goes seven decibels quieter and pedestrian routing drops by about 3,400 an hour. A card animates in beneath the copy showing a zoomed ±40-minute noise curve with the dip shaded: caption — Nineteen quiet minutes. It is the only sustained silence in Lanmere's day that no one planned.*

**Step 8 — 18:00 · lead: all three, peak markers.** *The city peaks three times, and never twice at the same moment. Sound tops out at 17:42, when traffic thickens and a building site comes down for its afternoon break. People top out thirty-eight minutes later, at 18:20, on their way to dinner. Electricity follows last of all, reaching 1,187 megawatts at 20:15 — two hours and thirty-three minutes after the loudest moment of the day. Buildings do not run on footsteps; they run on thermostats, ovens and car chargers.*

**Step 9 — 23:47 · lead: noise falling.** *The last tram is a quarter of an hour old by now. Foot traffic has eased to about a quarter of the evening peak, electricity is still above nine hundred megawatts, and the city holds at fifty-three decibels — noisier than the morning commute's shoulder, though nowhere near its own maximum. Lanmere at midnight is not a sleeping thing with a few lights on. It is a different shift, clocking in.*

---

## 7. Interactions and motion inventory (beyond scroll)

1. **Hover on any curve strip** — crosshair rule + mono tooltip listing time (`HH:MM`) and all three values; strips keep their own y-scale so tooltips read real units. Crosshair snaps to the nearest minute.
2. **Legend toggles** in the full-day chart — clicking a metric name dims its other siblings to 0.15 alpha over 300ms (does not remove them).
3. **Peak markers are hoverable** — cursor change only; no tooltips, they carry their own labels.
4. **Five-years card**: three hairline ghost curves (`#DFD9CC`, `#C6BFB1`, ink) with a mono year label at each curve's right end; the 2025 peak dot pulses once on section entry.
5. **Top ribbon** updates continuously and is itself scrollable-to-top (click → smooth scroll to hero).
6. **Keyboard**: arrow keys / space page normally; `↑`/`↓` while in the scrolly section moves focus between steps and re-triggers their clock animation.

All ambient loops are short (<3s) and low-contrast. Under `prefers-reduced-motion`: no dash-draw, no clock tween (values set instantly per step), no window stagger, tram and pedestrian drift replaced by static dot densities, star fade removed. Nothing on the page depends on time passing unattended beyond these loops; the whole piece plays out well inside five minutes of normal reading.

---

## 8. Closing copy

**About this data.** *Lanmere is not a real city. Every figure in this feature is simulated for demonstration: hourly anchors for three measures across one fictional Tuesday, interpolated continuously, with two authored events. Foot traffic is an index whose maximum is set to 100; converting it to people requires the assumed peak of 384,000 person-passages per hour across 340 sensor sites. Electricity is total grid demand in megawatts at half-hourly metering resolution. Noise is citywide equivalent continuous level, dB(A), from distributed logging stations. The overnight load split is a modelled breakdown, not an audited one. Comparisons to libraries, kitchens and conversation are approximate.*

**Footer.** Hairline rule; left column: **Lanmere Data Desk · Simulated data journalism feature**; centre: typeface credit set in Plex Sans 10px — *Newsreader and IBM Plex*; right: a mono link-style label `BACK TO MIDNIGHT` that smooth-scrolls to the hero. Below, one last line in Newsreader italic 15px muted: *Made up entirely. Plausibly.*

---

## 9. How this meets the brief

- **Simulated data defined in code:** §4 gives the exact hourly arrays, sub-hour overrides and two event objects; copy quotes only values that exist on those curves.
- **Three measures, small hours to late night:** all three run continuously across nine steps from 00:07 to 23:47, sharing one aligned x-axis so their relative timing is the story.
- **Restrained newspaper sensibility:** warm paper, hairline structure, serif prose with monospace figures; graphics are thin lines and small multiples rather than ornament.
- **A surprising finding:** the overnight-idling reveal (2% of peak foot traffic vs 42% of peak electricity), reinforced by the timer-city notch at 04:57, the three-lagged-peaks chapter, and the refrigeration-depot slice that tops the small-hours load bar.
