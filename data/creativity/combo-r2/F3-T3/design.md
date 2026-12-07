# THIS PAGE WILL DIE OF OLD AGE — Design Spec

## 1. Concept

A single, full-bleed sheet of paper fills the browser window. It is not a page *about* aging: the page itself is the specimen, and everything on it — headline, rules, data table, control furniture — decays in front of the reader on a clock that runs from "just printed" to "ghost" over three and a half minutes.

Two things should surprise the visitor. First, **the interface ages too**: the scrubber rule cracks, its stage labels flake away glyph by glyph, so at the end you are reading the last legible words of your own controls. Second, there is a hidden layer: moving the pointer over the sheet acts as a raking light that briefly reveals faint pencilled marginalia in the margins — annotations no one mentioned — which vanish when the lamp moves on.

## 2. Mood, palette, typography

Mood: a conservation lab at dusk. Quiet, physical, slightly funereal, with dry humour in the copy. No pure black or white anywhere.

Paper (interpolated linearly by age `t`):
`t=0 #F7F3E8 · 0.20 #EFE7D2 · 0.50 #E4D7B8 · 0.80 #D7C6A0 · 1.00 #CBB891`

Ink `#141210 → #7B7060`; secondary ink/captions `#5A5348 → #9C917F`; accent vermilion `#B23A22 → #CBB2A6` (fades roughly 1.6× faster than black ink); stains and foxing built from `#8A6A3E` and tea-ring stroke `#7A5A34` at low alpha; the "wall" revealed by torn corners `#201D19`; lamp light `#FFF3D6`.

Type (Google Fonts CDN): **Fraunces** 700/900 with high optical size for display, **Newsreader** 300 italic / 400 / 500 for body and standfirst, **Space Mono** 400/700 for all labels, captions and readouts (uppercase, tracking `.14em`), **Caveat** 400 for the hidden pencil marginalia only.

## 3. Composition — 1440×900 fixed stage

The whole layout is authored at 1440×900 in a centred container scaled by `min(vw/1440, vh/900)`; no scrolling; `overflow:hidden`. Side padding 64px. Three columns: **A** x 64–430 (366 wide), **B** x 486–946 (460), **C** x 1002–1376 (374).

- **Masthead**: eyebrow line, Space Mono 11px, baseline y=96. Heavy rule, 3px, full content width, y=112. Folio row beneath in 11px mono, baselines y=134: left "ACCESSION No. 2025–1147", right "MEDIUM: INK ON PAPER · PROVENANCE: THIS BROWSER".
- **Title block**: two lines at 92px Fraunces 900, line-height .95, tracking −.02em, left-aligned to x=64, cap-top y≈196. Line 1 "This Page Will", line 2 "Die of Old Age."
- **Col C beside the title**: a 1px vertical rule at x=974 running y 186–372; standfirst to its right (see copy).
- **Middle band, y 420–712**: Col A holds the standfirst continuation and the CONDITIONS table; Col B holds three paragraphs plus one red pull line; Col C holds a circular erosion wheel — SVG, 90 radial ticks from r=150 to r=170 at 4° increments, centred (1189, 566), with two-line caption below in 11px mono.
- **Bottom band**: heavy rule y=730. Controls occupy x 486–1376: a 30×30 outlined play/pause square at x 486, scrubber track from x=540 to x=1376 at y=800 (2px line, six ticks, stage names in 9.5px mono beneath at y=814). Right-aligned age readout above the track at y≈784, Space Mono 28px. Footnotes and legal line run x 64–1376 between y 822 and 844 in 10px mono, line-height 1.7.

## 4. The age model

A single normalised value `t ∈ [0,1]` equals 90 years: `year = 2025 + round(90t)`. **Every visual is a pure function of `t`**, so scrubbing backwards genuinely restores earlier states (flake classes are re-derived from `t`, never one-way). Only particles and flourishes are stateful.

Autoplay advances `t` linearly 0→1 in **205 seconds**, starting after a 1.6s "printing" intro (blank sheet 700ms, then text blocks fade up in column order over 900ms). Full play-out ≈ 215s including the completion stamp — well inside five minutes.

| Stage | `t` range | Start year | What changes |
|---|---|---|---|
| FRESH | 0–0.02 | 2025 | Crisp paper, ink bite sharp, no defects |
| TONING | 0.02–0.18 | 2027 | Paper warms along the stops; foxing spots fade to α .35; first dust motes settle in corners |
| HANDLING | 0.18–0.38 | 2041 | Two soft creases (x=560 and x=900, full height); top-right corner lifts as a shadowed triangle; thumb sheen lower-left; tea ring blooms at `t≥0.28` over 6s |
| LIGHT-STRUCK | 0.38–0.58 | 2059 | Ink lightens and bleeds (`text-shadow` blur .2px→1.1px); vermilion goes first; wheel tick lines begin breaking into dashes |
| BRITTLE | 0.58–0.80 | 2077 | Tears propagate along both creases (SVG stroke-dash reveal); corner chips bite through to the wall colour; amber tape strip top-left darkens; five "eaten" blobs open in body text |
| GHOST | 0.80–1.00 | 2097 | Title glyphs flake away in waves, leaving blurred ghost impressions; dust haze; bottom-right corner missing |

## 5. Copy (exact)

**Eyebrow**: `CONSERVATION SHEET · ONE OF ONE`
**Title**: `This Page Will / Die of Old Age.`
**Standfirst (Col C, beside title)**: `You are reading a document that is old right now. It will keep getting older while you look at it, and there is no way to stop that except by closing the tab — which we do not recommend.`
**Conditions table (labels left, values right):** `LIGHT EXPOSURE` → `${round(t*9400)} LUX-HOURS`; `HUMIDITY` → 45→68 `% RH`; `HANDLING EVENTS` → `t²·312`; `PAPER pH` → 8.40 down to 4.80 (turns vermilion below 5.00).
**Col B paragraphs:**

> Every page is already old the moment it dries. The fibres are cut, so they can no longer bend back into place, and the ink sits on top of the sheet instead of inside it. What follows is not a metaphor for anything. It is simply a schedule, printed in advance.

*Pull line (26px Fraunces italic, vermilion):* `The red goes first.`

> Daylight does most of the killing. A sheet hung in a bright room spends about a hundred and forty years of its life for every year it spends there, but it pays quickly at first: the colour leaves, then the black turns to grey-brown, and only last does the paper forget how to hold itself together.

> Drag the rule at the foot of this sheet and you will move a lifetime sideways. Drag it back and the stains will politely retreat — which is the one mercy this document has been promised.

**Wheel caption**: `Fig. 1 — Ninety ticks, one per year. A tick goes missing when its year does.`
**Scrubber hint (fades permanently after first drag or t>0.15)**: `DRAG TO AGE THE SHEET`
**Controls**: `PLAY`, `PAUSE`, `FRESH SHEET`, `SOUND OFF / SOUND ON`.
**Age readout format**: `AGE 34 YEARS · YEAR 2059` (months shown as `· 7 MO`).
**Footnote, Col A/B**: `Set in Fraunces and Newsreader. Drawn with SVG and Canvas. Nothing here is sent anywhere.` Right side: `ACCESSION 2025–1147 · SHEET ONE OF ONE`
**Stage list (Col C ladder above the wheel caption? No — beneath the CONDITIONS table)**: six rows, mono 9.5px: `FRESH 2025`, `TONING 2041`, `HANDLING 2061`, `LIGHT-STRUCK 2077`, `BRITTLE 2090`, `GHOST 2101`.
**Completion stamp (t ≥ 0.96)**: rubber-stamp, −7°, 300×110, centred (1240, 690), vermilion double rule: `END OF LIFE · 2115`, second line `THIS SHEET IS NOW UNSALVAGEABLE`.
**Hidden marginalia (Caveat 20px, rgba(70,60,80,.5))**: top-right margin "keep away from the window"; left of title "do not fold —"; lower-left margin "— R. read it twice".

## 6. Interactions

1. **Play/pause** button (or Spacebar) toggles autoplay; label swaps instantly.
2. **Scrubbing**: pointerdown anywhere on the track jumps `t` and begins dragging (cursor grab/grabbing); releasing leaves playback paused until PLAY is pressed. Arrow keys nudge ±0.01, Shift for ±0.05.
3. **Stage rows** are clickable: tween `t` to that stage's start over 1200ms with ease-in-out cubic; the active row is bold with a filled tick. Hover underlines in vermilion.
4. **Raking lamp**: pointermove sets `--mx/--my`; a 320px warm radial overlay (blend-mode soft-light) follows the cursor, and a second copy of the foxing/stain layer plus the three marginalia notes is masked by a 260px radial gradient at the same point, so they surface only under light. Fades out 400ms after pointer idles. Ignored on touch.
5. **Forward-only flourishes**, each ≤1.6s: tea-ring bloom (Handling); a warm wash that brightens then dims like a sun passing through cloud (Light-struck); the sheet shivers 0.5px and two paper chips drop as canvas shards over 900ms (Brittle); slow dust drift across the page (Ghost). Crossing backwards reverses states cleanly because they are `t`-driven.
6. **Ambient canvas**: up to 90 dust motes drifting down-right at 4–12px/s, count and opacity scaled by `t`; plus a tiled procedural noise texture (seeded mulberry32 PRNG on an offscreen canvas) for grain, fibre streaks and blotches, with blotch opacity rising from stage 3.
7. **Reset**: "FRESH SHEET" cross-fades to blank paper over 900ms and re-runs the printing intro from `t=0`, clearing storage. Sound toggle enables a short synthesised crackle (noise burst through a bandpass at 1800Hz, exponential decay) on flourishes only; **off by default**.
8. **Persistence**: current `t` is written to `localStorage` once per second and resumed on load, frozen while the tab was closed, so returnees find their sheet where they left it — never older than the point they abandoned it.

## 7. Finishing details

Ink "bite" softens into the paper via a growing text-shadow; rules and table borders are tinted with the paper colour, never black. Corners curl with a real drop shadow from stage 3. Selection is vermilion on cream. `prefers-reduced-motion` disables autoplay, particles and flourishes but leaves scrubbing fully functional. The completion stamp arrives with a 1.06→1 scale settle in 500ms. Everything must finish by ~215 seconds; the page then simply sits there, quiet and finished, until someone asks for another sheet.
