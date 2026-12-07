Let me design something meaningful: a page about a lighthouse keeper's log? Or a newspaper that ages over 200 years? A strong concept: "The Meridian Almanac" — a printed broadsheet whose content itself changes with age: headlines from 1925 fade, the paper yellows, foxing stains appear, moss grows, ink blurs, tears appear.

Better idea: an "Archive Viewer" showing a single document/photograph over decades. Content meaningfully ages: a botanical garden plaque? Let's think about what makes aging *mean something for this page*.

Concept: A single-page website that is the 1926 inaugural issue of "The Longwood Sentinel", a small-town newsletter. As time passes, we age it: paper yellowing → foxing/brown stains → ink fading & thermal print drift → coffee ring stain → creases → tears at folds → mold/moss → crumbling edges → finally only fragments remain, and an archival note explains it's been digitized/restored... but the process ends within ~4 minutes.

Alternative more poetic: a lighthouse-keeper's page whose content is a logbook; aging = salt corrosion, rust on the type, barnacles growing on UI elements, moss. Barnacles on buttons could be fun but gimmicky.

I like the newspaper/almanac idea because "aging means something": it's a printed object, and printed matter genuinely degrades — acid burn (paper becomes brittle & yellow), ink oxidation, mold, tears. And content-wise: as it ages we can add marginalia — archivists' annotations, later-handwritten notes in pencil appearing, a 1974 inscription "Property of..." fading into illegibility. The final state is an archival record card noting survival status.

Let me build:

Layout (1440×900):
- Left/main: the aged document rendered as HTML with serif typography, multi-column, masthead, headlines, small "advert" blocks — all drawn with CSS/SVG.
- Right: a slim side panel = "Preservation readout": age counter (years elapsed), condition index, and a timeline of what has happened so far ("1926 printed", "1948 acidic paper yellowing", "1971 foxing...", "2003 water damage...", "2019 moss colonisation", "today: fragment 3%").

Aging mechanics (map real elapsed seconds → simulated years, e.g. full run = 300s ≈ but must finish within 5 minutes; let's make total span 4 minutes = 240 s mapping to years). Actually the "age" should feel like decades: from Year 0 to Year 100 over ~4 minutes? That means fast. Let's have a speed control maybe, default that completes in ~3.5 min (210s). Show both elapsed real time and simulated year.

Visual aging implementation:
1. Paper color: interpolate CSS variables from cream (#f6efe0) → yellowed (#e8d9a8) → brittle brown-grey (#cfc39c) with darker edges.
2. Foxing spots: SVG feTurbulence-based speckle overlay whose opacity ramps; plus discrete radial-gradient stains that fade in at set times.
3. Acid burn: gradient darkening from edges inward (inset box-shadow / linear gradients).
4. Creases: two thin vertical/horizontal lines with subtle shadow appearing mid-run, expanding contrast.
5. Coffee ring stain: SVG circle stroke blur appears ~1/2 way.
6. Ink fade + bleed: text color shifts from #2a2320 → lighter grey-brown; text-shadow blur increasing to simulate ink diffusion into fibers (filter on content). Use CSS filter: blur small + contrast reduce on the article layer at late stages.
7. Tears/holes: SVG masks — actual mask on the paper element with white rects growing? Better: an overlay layer of "voids" colored as background behind (dark) with irregular polygon shapes that grow (scale) and a torn-edge filter (feTurbulence displacement). Use a mask image on .paper so content also disappears — good for "crumbling".
8. Moss/lichen: green fuzzy patches, SVG circles with turbulence + blur, growing radius over time; plus small fronds drawn as SVG paths that appear near edges in late stage.
9. Crumbling edges: the paper element's clip-path polygon becoming ragged and shrinking; edge dust particles.

Content meaningfully ages: text items progressively become illegible (opacity), some replaced with "[illegible]" marks? Nice touch: certain spans get a class that turns them into grey smudges. And an archivist's pencilled note appears mid-run ("Found in the rafters — M.H. 1968"), later fading. Final state: document is mostly gone; readout says "Accession complete."

Also add subtle interactivity: hover on a fragment reveals "reconstructed text" tooltip? Maybe keep simpler: a "Preserve" button that resets/restores (with a note). And a speed toggle 1×/4×. Keep minimal but present.

Let me also make the timeline events data-driven: array of {t (fraction), year, label}, and stage functions compute progress from t.

Implementation plan in code:

```js
const SPAN = 200; // seconds to full aging at 1x? 
```
Requirement: whole process plays out within a few minutes → total ~3.5 min. Use TOTAL = 210 s, with speed buttons (1× default). Hmm but if user picks slower it exceeds... fine, keep only "Accelerate ×2" toggle or just a restart button. I'll include a small "Playback: Normal / Fast" — no, simpler: one run, plus "Restore & re-age" reset.

Simulated years: 1931 → 2031? Let's say printed Spring 1928; over the run it ages to +95 years (2023). Map year = 1928 + t*96.

Let me define timeline events (t fraction, label):
- 0.00 / 1928 — Printed. Edition of 800 copies.
- 0.06 / 1934 — Folded, stored in a dry cellar. Condition: good.
- 0.15 / 1947 — Cellar floods for one afternoon. Tide line forms.
- 0.26 / 1961 — Acidity reaches the fibres. Paper begins to brown. (yellowing accelerates)
- 0.38 / 1973 — Foxing blooms across column 3. (spots appear)
- 0.50 / 1985 — Ink oxidises; headlines lose their black. (ink fade starts)
- 0.62 / 1996 — Folded again along old creases; tears begin at the spine. (creases + small tear)
- 0.74 / 2008 — Damp returns. Mould and lichen colonise the lower gutter. (moss grows)
- 0.85 / 2016 — Rodents. Edges nibbled; fragments lost from the fore-edge. (crumble, holes)
- 0.94 / 2023 — Last legible copy. Digitised at 600 dpi.
- 1.00 / Today — Surviving area: 8%. Archived.

Now build HTML structure: paper with masthead "THE LONGWOOD SENTINEL" vol. XII, no. 4; date line; then grid of columns: main article, sidebar items ("From the Parish Hall", small notices), an ad block for "Hollow & Sons, Joinery — Doors made to open". Plus a bottom rule with price "Twopence".

For content degradation: each text element gets data-fade threshold via CSS variable? Simpler: give elements classes .f1..f8 and set opacity based on stage in JS by writing a CSS var --ink (opacity multiplier) plus per-element thresholds using data-t. In JS loop, for each [data-gone] element compute local fade.

Let's write the aging as a function `render(t)` where t in 0..1:
- Set root vars: --paper-h/s/l etc., --ink-alpha, --fox opacity, --stain opacity, --moss growth, --tear scale.
- Use requestAnimationFrame with throttled update (every ~100ms fine).

Paper mask for crumbling: Use CSS `mask-image` composed of a base linear-gradient? Actually to punch holes we need an SVG mask referenced via `-webkit-mask-image: url(#...)` — can't reference inline SVG element as mask in most browsers except with `<svg><mask>` used inside same svg. Alternative approach: overlay layer `.damage` containing shapes filled with the *page background* color (dark) on top of paper and text — this hides content visually without true masking, but tear edges need irregular shape; using dark-filled polygon paths on top works fine since page bg is a flat dark colour. Also add drop-shadow-ish feathering: give each damage path a slightly larger lighter "fiber" stroke to look torn. That's simpler and robust. Let's do that: an absolutely positioned SVG over the paper, viewBox matching paper aspect (preserveAspectRatio none), with paths whose `transform`/size grows via CSS var scale from their own centroid... Easier: define damage shapes as ellipses/polygons and animate their `r`/radius or use `<g>` scaling around center computed by transform-origin? SVG supports CSS transform-box: fill-box; transform-origin: center; then scale works around its own bbox. Good — modern browsers support that. So each hole = <ellipse class="hole" style="--d:0.85"> with transform: scale(var(--s)) where s computed in JS from t vs --d. Since CSS can't easily clamp per-element without var math... we can set a single CSS var `--crumble` (0..1) globally and each hole uses `calc()`? Per-element delay needs per-element calc: style="--delay:.85" and then transform: scale(clamp(0,(var(--crumble) - var(--delay))*6, 2)). clamp with unitless numbers works in calc for numbers? transform scale() accepts number; CSS math functions produce numbers — yes `calc()` works within scale(). But careful: clamp(0, x, 2) requires numeric type; fine.

Actually simpler & more reliable: compute hole scales in JS and set inline style per element. There are maybe ~14 holes; setting style each frame at 60fps is fine but let's update on a 150ms cadence with interpolation only when changed. I'll just do it every frame-ish (rAF) — cheap enough.

Moss: SVG groups of fuzzy circles, green, blurred, growing similarly via JS-set radius or scale. Plus lichen "crust" patches with turbulence filter. Add a few frond paths that draw in (stroke-dashoffset).

Foxing spots: generate ~60 small circles at random positions with per-spot delay; opacity ramps after their delay. Also use a fractal-noise texture overlay via SVG feTurbulence as background for the whole paper (subtle grain) — fine, one static filter, plus a second animated? Static is ok; animate opacity.

Ink: put article text in a layer with CSS var --ink (color alpha) and `filter: blur(var(--bleed))` maybe with contrast to simulate diffusion into fibers. Increasing blur on the whole content at late stages reads well as "illegible". But blurring everything kills the sharpness early; keep tiny (0 → 0.6px).

Also add a slight rotation/scale? no.

Water tide line: a soft horizontal band with brownish gradient appearing at t=0.15 across lower third.

Coffee ring: skip, maybe mold is enough. Add "wax/ink stamp" from library? Add archivist pencil note: hand-ish font (use a Google font like 'Caveat' or 'Kalam') rotated, appears ~0.42 and fades by 0.75 as ink vanishes... Pencils don't fade much; make it appear then be smudged. Keep it.

Right panel content:
- Title "Preservation Record"
- Big year readout, "Years elapsed", progress bar of the run
- Condition index number decreasing from 100 to 4 (or a bar), and material state words that change ("stable → acidic → brittle → fragmented")
- Event log list where entries append as they happen with typewriter-ish reveal, dim previous ones. Nice: newest highlighted; older entries fade. This gives clear "aging means something" narrative tie-in.
- Small stats: legible text % (drops), surviving area %, mold coverage %.

Header above the paper? The whole page has a dark museum-like background with vignette. Title bar top-left: "The Longwood Sentinel — 28 April 1928 · single sheet, letterpress on wood-pulp". Top-right controls: "Restart", maybe "Speed". Also an elapsed real-time clock readout is nice for the conceit ("You have been here 1 min 47 s").

Also maybe a bottom-left caption explaining: "This page ages while you read it. No filter — the document, its paper and its ink are simulated as they degrade." Good framing text in English.

Fonts: Google Fonts — 'EB Garamond' or 'UnifrakturMaguntia' for masthead (old newspaper blackletter). Use 'UnifrakturCook'/'UnifrakturMaguntia' for masthead, 'EB Garamond' for body, and a mono ('JetBrains Mono' or system monospace) for the panel. Load: https://fonts.googleapis.com/css2?family=EB+Garamond:ital,wght@0,400;0,600;1,400&family=UnifrakturMaguntia&family=Caveat:wght@500&display=swap — plus mono via system (ui-monospace) to reduce loads. I'll include 'Space Mono'? Use system monospace stack to be safe if font fails offline... but page must run as-is presumably with network. Fine; provide fallbacks.

Let's write the code carefully.

Structure:

```html
<body>
 <div class="stage">
   <header class="topbar">...</header>
   <main class="layout">
     <section class="doc-wrap">
        <div class="paper" id="paper">
          <div class="grain"></div>            <!-- turbulence texture -->
          <div class="acid"></div>             <!-- edge darkening -->
          <div class="content" id="content"> masthead, rules, columns... </div>
          <svg class="overlay" viewBox="0 0 1000 720" preserveAspectRatio="none"> defs filters; foxing group; stains; tide; creases; coffee ring; moss; holes(torn) ; debris </svg>
          <div class="pencil">...</div>
        </div>
        <p class="caption">...</p>
     </section>
     <aside class="panel"> ... </aside>
   </main>
 </div>
</body>
```

Order: overlay SVG above content so holes cover text. Moss should be *above* paper but under? moss grows on top — yes overlay is fine.

Note: `preserveAspectRatio="none"` distorts circles for foxing/moss; to keep shapes natural, use viewBox equal to a set coordinate space and let it stretch — distortion of ellipses is acceptable/subtle if aspect close. Paper size ~ 900×760? Let's set paper width fixed at e.g. 820px, height auto? Overlay needs defined box; make .paper position relative with explicit width 100% and min-height; use overlay absolute inset 0 with preserveAspectRatio="none" and viewBox "0 0 900 760"; paper aspect will be near that. I'll fix paper dimensions: width 840px, height 760px (fixed) so it fits 1440×900 layout: topbar ~70px, caption ~30, panel 320 wide. Total available height 900-40 padding ≈ 830. Paper 760 tall + caption ok. Width: 1440 - 48 padding - panel 330 - gap 28 = ~1034; paper 840 centered. Fine, maybe scale to fit with transform if needed. I'll use a wrapper with fixed 840×760 and let it sit centered.

Actually let's make the doc slightly bigger: 900×780? Content needs to fill. Let's do width 880, height 770. viewBox "0 0 880 770" with preserveAspectRatio="none" → no distortion at all since aspect matches exactly (paper fixed px). 

Content layout inside paper: masthead + rules, then a 3-column grid (columns via CSS columns or explicit grid), plus an ad box. Use padding ~26px.

Text content — write plausible 1928 small-town newspaper copy:

Masthead: "The Longwood Sentinel" ; above rule: "Vol. XII · No. 4" left, "Longwood, Shropshire" center?, right "Price Twopence". Date line under: "Saturday, Twenty-Eighth of April, One Thousand Nine Hundred and Twenty-Eight".

Headline col1: "Tunnel Now pierceable" hmm. Small-town news:
- "New Bridge at Weir Foot Opens to Traffic" (main)
- "Parish Council debates the well" 
- Ad: "HOLLOW & SON — Joinery since 1867. Doors made to open, windows made to close."
- Notices column: "Lost: one grey cat, answering to Bonnet." / "The Choral Society resumes Thursday." / "Wanted: a boy for the paper route."
- Weather table? nice detail: "Weather in April" small numbers — later those numbers become illegible.
- Bottom: "Printed at the Sentinel office, Weir Foot. Established 1867."

Also meaningful aging: as ink fades we could show "[illegible]" replacing words in JS at late stage — nice explicit touch. Implement: certain spans with class `fragile` get replaced text? Mutating DOM is fine; but nicer: keep the span and overlay a smudge bar (dark blurred rect) whose opacity grows, so visually it becomes illegible without lying. I'll do the smudge overlay approach in the SVG or as CSS on those spans (background gradient appearing). Simpler: `span.fragile` gets background: linear-gradient rgba(brown) with --sm variable; plus blur. Good.

Let's now write JS aging engine.

```js
const TOTAL = 200; // seconds
let start = performance.now(), speed=1, paused=false;
```
Total 200s = 3min20s. Good ("a few minutes").

Progress t = clamp((now-start)/1000/ (TOTAL/speed)...). Speed toggle: keep an "accumulated" progress variable: each frame p += dt/TOTAL*speedMult; store p. Buttons: "Normal", "×3"? and "Restart". I'll implement two buttons: "Pause/Resume" and "Restart", plus speed segmented control 1×, 2×, 4×? Keep it tasteful: a single line of controls in the panel footer: [Restart] [1×|2×|5×]. Fine.

Events list rendering: build all <li> up front hidden (opacity .0, translateY), reveal when p >= ev.at; update class 'now' for last revealed. Also dim those older than 3 steps? Just style by index via CSS with a `.past` class. Simplest: when new event fires, remove 'active' from previous, add to new.

Metrics computed from t:
- condition = Math.round(100 * pow(1-t, 1.6)) roughly → shows drop to ~2. Let's use custom curve.
- legible% : 100 down to 3 with steps.
- surviving area: 100 → 7.
- mould coverage: rises after .6 to 38%.

Year: 1928 + Math.floor(t*95) → 2023; when t=1 show "Today". Show also elapsed real time mm:ss.

Colors: interpolate paper HSL from (41,45%,88%) cream → (44,42%,72%) yellow → (39,26%,58%) brittle brown-grey? Acid paper is more like tan/grey-brown with dark edges. Let's define keyframes array of {t, h,s,l} and lerp:
- 0.00: hsl(42,47%,89%)
- 0.25: hsl(44,52%,80%)
- 0.50: hsl(43,46%,71%)
- 0.72: hsl(40,34%,63%)
- 1.00: hsl(38,24%,55%)

Ink color lerp from #241d18 → #6b5f52 (faded) then more washed #7a7264? Fading ink becomes brown-grey lighter. Also add "ink bleed" blur var 0→0.9px and letter-spacing slight increase? Keep blur only, plus opacity of content down to ~0.55 by end combined with mask/hole removal.

Paper edge darkening: `.acid` uses multiple inset box-shadows with color rgba(brown) and increasing spread; plus background radial gradients in corners (foxing heavy at edges). Implement as element with `box-shadow: inset 0 0 40px var(--edge), ...` where --edge set via JS.

Also paper should get slight physical signs: subtle overall darkening at fold lines (two vertical creases + horizontal center) — SVG lines with soft blur, appearing 0.5.

Torn fore-edge & holes: define holes as path/ellipse in overlay near right edge and bottom-left; each has `data-at` and grows via scale; fill = page background color (#12100e) to punch out; but paper is inside a stage that maybe has vignette gradient — if bg isn't flat, mismatch. Make body background flat-ish dark with vignette limited to behind layout? Simplest: put the holes group in an SVG and use it as an actual CSS mask on `.paper` via `mask-image` referencing... can't easily.

Alternative robust trick: make hole fill color = a solid var(--bg) matching body background exactly at that region, and set body background to flat #100e0c with vignette applied via a ::before behind content but *also* under paper — the mismatch would show if gradient varies where holes are. Let's just keep body background flat (#141210) and add subtle noise/vignette on a fixed layer that is BEHIND... no, overlay must be above paper. 

Cleanest: use real masking. Approach: apply to `.paper` a CSS mask built from stacked images? Holes need arbitrary shapes — could use SVG `<mask>` inside an inline `<svg>` applied via `-webkit-mask-image: url("data:image/svg+xml,...")`. Dynamic data URI per frame = expensive but possible at low cadence (holes animate slowly). Hmm.

Better approach that's fully supported: apply the mask to a *wrapper* using `mask` shorthand with multiple layers? Only images allowed, not shapes.

Pragmatic: use flat background color for holes and give torn edges a feathered brown rim so the eye reads it as damage regardless of tiny gradient mismatch. Also we can make the "hole" fill slightly darker than bg with soft inner shadow → looks like a hole into darkness. If vignette is only at page corners far from paper... The panel sits right; paper center-left. I'll keep body background essentially flat (#131110) plus a very subtle radial that's centered so it doesn't create mismatch inside the paper area (gradient near edges of viewport, outside paper). Actually simpler: skip vignette on body; instead add ambient glow behind the paper via wrapper ::before (behind paper, z-index -1). Then holes' flat color matches exactly. 

Let's do that: `.stage` background #131110 flat; `body::after`? no. Use a soft radial glow div behind the doc-wrap (absolute, blurred) — it will be *under* the paper, so hole fill of #131110 over... wait if there's a glow directly behind paper area, then paper covers it; the hole punches through to show glow-tinted area but we fill flat dark → mismatch visible. To avoid: make the glow large and very subtle (a couple % opacity) — negligible. Or place glow above? I'll use an extremely subtle vignette drawn with `radial-gradient` on the stage *and* also fill holes with a matching-ish color... Overthinking. Decision: no background gradient behind the paper; flat dark bg #131210, with panel having its own slightly lighter surface. Clean and safe.

Additionally "crumbling edges": use CSS clip-path polygon on .paper that becomes ragged over time — but content near edges would get clipped (desired!) and hole mismatch issue disappears because clipping reveals actual background. Yes! Use clip-path: polygon(...) computed in JS with many points along the rectangle perimeter, each point inset by an amount = noise * degradation, growing at specific edges. That's elegant and real masking, works on content too. Combined with a "fibrous edge" look via SVG rim drawn inside? Since clipping cuts the paper, we can add `filter: drop-shadow(...)` for depth. Edge roughness: many points (e.g., 24 per side) with pseudo-random offsets. As p grows, offsets grow at the fore-edge and bottom. Also add a few notch bites.

But clip-path on the paper also clips the overlay SVG — good (holes/tears at edges consistent). However moss near gutter is interior; fine.

So: implement `--rag` via JS building clip-path string each ~200ms (cheap) or only when changed enough. I'll compute per frame but with a fixed random seed array, so it's deterministic; recompute every 100ms via timestamp check to reduce cost. Actually simplest: recompute on each animation frame — building ~96-point polygon string is cheap (<0.1ms). Fine.

Also the paper needs a border/shadow: use box-shadow on wrapper `.sheet` (not clipped) and clip the inner? If we clip .paper, its drop shadow gets clipped too... put filter: drop-shadow on a parent that has no overflow issues — drop-shadow follows clip-path shape of child if applied to ancestor. Use `.doc-wrap { filter: drop-shadow(0 18px 30px rgba(0,0,0,.55)) }` containing the clipped paper → shadow matches ragged silhouette. 

But careful: `filter` on ancestor creates containing block; fine.

Moss placement: bottom gutter/left edge and along creases — green patches with turbulence displacement + blur, plus small dark-green specks and a couple of fronds (paths with stroke-dasharray draw-in). Also mold as greyish-blue diffuse blobs earlier than moss. Lichen = pale sage crusty spots.

Debris/dust: a few tiny particles falling? Could add subtle animated dust motes drifting over the doc (CSS animation) for atmosphere — nice, and thematically "what's left". Add 12 small dots with random drift keyframes near bottom where fragments have fallen; also a "pile of crumbs" at the bottom of the paper growing? Actually place debris *below* the sheet inside the wrap (on the "table"): tiny specks accumulating as p grows — meaning fragments fell off. That's a lovely storytelling detail: `#debris` absolutely positioned below/around paper, dots appearing with scale-in and count proportional to damage.

Also add small "loss" numbers? no.

Pencil annotation: appears ~0.35 ("Found under the floorboards at Weir Foot — M.H., 1968") then gets a smudge/cross later. Use Caveat font, rotated -3deg, positioned lower-left over col 3, color graphite grey with slight blur; opacity ramps in and out (smudged by 0.85).

Let's write actual code now. Careful details for the panel design: museum-label aesthetic — small caps labels, hairline rules, monospace numerals with tabular alignment. Add a tiny sparkline? maybe an SVG "condition curve" that draws as p advances (path of condition vs time) with a moving dot. That's a nice data-viz touch and clearly shows the process. Implement: precomputed polyline from function; use stroke-dasharray trick or draw progressively by generating path 'd' each frame up to current point (cheap). Do it — adds polish.

Panel width ~340px, height fits 900. Sections:
1. Header: "Conservation record" + accession no. "LS/XII/4".
2. Year block: big number (year) with label; small "printed 1928 · this sheet has lived N years".
3. Curve chart with condition line and axis labels (0 → present).
4. Metrics grid: Condition, Legible text, Surviving area, Mould — each a bar + value.
5. Log list of events (scrollable? 11 entries fit if compact ~ font-size 11px, gap 6). 11*~30 = 330px. Panel total: 40+70+120+180+330 ≈ 740 + controls. Might overflow; make log a fixed-height area with auto-scroll to newest and thin scrollbar styling. Or reduce events to 9 and font 10.5px. Let's give the log `flex:1; overflow:hidden` with entries stacked from top, newest appended, container scrolled via translateY? Simpler: allow the panel content column layout with `.log{overflow:auto}` styled minimal scrollbar. Since we auto-scroll to bottom on new entry, fine.

Layout heights: doc-wrap ~ 770 + caption 34 = 804; stage padding 22 top/bottom → 848 < 900 ok (topbar integrated?). Let me restructure: single row layout: left column contains topbar text? Put a compact title bar above both columns: height ~56. Then content area height ~900-44(padding)-56 = 800. Paper 720 tall then + caption 30 → 750. Let's set paper to 860×700? Content might get cramped for a newspaper — newspapers are dense, small type is fine and good (11px body). Let's choose paper 900 wide × 700 tall with 24px padding and multi-column text at ~10.5-11px, headlines in condensed serif. Hmm 900×700 landscape-ish; newspapers are portrait. Portrait: 620 wide × 780 tall would be authentic but leaves lots of empty space in a 1440 window... Could place two elements side by side: the sheet plus panel + maybe a second "fragment" showing what's lost? That complicates.

Alternative layout: paper portrait 560×790 on left, center column = title/description/legend text block (a wide column of museum wall-text explaining what you're watching, with live numbers), right = conservation panel 340. Total: 560+28+? Let's compute: padding 36 each side → content 1368. Columns: sheet 560, gap 32, wall text flex (~390), gap 32, panel 340 → 560+32+390+32+340 = 1354 ≈ fits (adjust). Nice — the middle column gives room for content framing and maybe a "state" narrative that changes with age ("The paper is now acidic and brittle...").

Hmm, but a small sheet makes typography tiny. At 560 wide portrait newspaper it's plausible (broadsheet folded). Let's go 580×792 (ratio like A4-ish). With topbar height ~... total needed: max(792+caption) ≈ 830 plus topbar 60 = 890 + padding. Tight. Reduce paper to 560×760 and topbar compact 52, stage padding 16 → 16+52+16+760+28(caption) ≈ 872. OK.

Actually maybe put the caption inside the middle column instead of under the sheet — saves height. Yes: middle column holds title, description paragraph, live "state" paragraphs that change by stage, and a legend. Then only need 760 + topbar.

Let me finalize geometry:
- body padding 18px; stage = flex column; topbar height ~48 (border-bottom hairline); main row gap 30, padding-top 22.
- Available for sheet: 900 - 18*2 - 48 - 22 - 12 ≈ 782. Sheet height 760 fits with a little margin.

Sheet width 560 → middle col ~ (1368? recompute) : stage inner width = 1440-36 = 1404. Columns: sheet 560 + gap 30 + middle flex + gap 30 + panel 350 → middle = 1404-560-350-60 = 434. Good, a comfortable reading column for the museum wall text.

Panel height 760 (matches sheet) with internal scroll on log.

Middle column content:
- Kicker "Now showing / single sheet, letterpress"
- H1 "The Longwood Sentinel, 28 April 1928" 
- Paragraph: what this is + that it ages live while you read; ~4 sentences.
- A "current state" block that rewrites itself as stages pass: a short paragraph (data-driven array of stage descriptions with at-thresholds), with a small transition (fade). Nice, content-meaningful.
- Live stat line: "You have been here 02:14 — the sheet has aged 63 years." 
- Small legend list: what to look for (foxing, tide line, lichen) with tiny swatches.

Good. Now write everything. Let me draft the code.

CSS variables on :root updated by JS:
--paper: hsl(...)
--edge: rgba
--ink: rgb(...)
--inkA: number opacity
--bleed: px
--grainO, --foxO, etc. Most overlay opacities computed in JS per element inline style; fine.

Let me write the SVG overlay with defs:

```html
<svg class="ov" viewBox="0 0 560 760" preserveAspectRatio="xMidYMid slice">
 <defs>
   <filter id="rough"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="3" seed="7"/><feDisplacementMap in="SourceGraphic" scale="6"/></filter>
   <filter id="soft"><feGaussianBlur stdDeviation="4"/></filter>
   <filter id="mossf"><feTurbulence type="fractalNoise" baseFrequency=".05 .09" numOctaves="4" seed="3"/><feDisplacementMap in="SourceGraphic" scale="18" xChannelSelector="R" yChannelSelector="G"/></filter>
   <radialGradient id="stain">...</radialGradient>
 </defs>
 ...groups
</svg>
```

Note filters with displacement on big areas can be slow but OK. Use small elements only. Performance: animating transform scale on filtered elements forces re-filter each frame → could be expensive. Mitigate: apply moss filter and animate via `r` on circles? Changing r also re-filters. Alternative: keep the moss static-shape and grow by scaling *without* per-frame re-filter... any geometric change triggers refilter. Since we update at ~10Hz (throttle) it's fine; also use a single group filter on a modest region and cap updates to every 80ms with CSS transitions? Transitions on transform won't re-run the filter each frame? It still will. Let's just throttle overlay numeric updates to every 100 ms — 10 fps for moss growth is imperceptible-ish; add `transition: opacity .6s, transform .6s linear` maybe? That makes it smooth via GPU? Filters + transitions... let's not over-engineer: update at ~8-10 Hz with no transition. It'll look like slow organic creep anyway (slow growth per step).

Actually simpler & safest for perf: make moss/foxing elements' growth purely opacity-based (opacity changes don't re-run filters, cheap), and give each element its own delay + a fixed final size; use scale-in via CSS `transition` on transform with long duration triggered once when it appears. I.e., "bloom" events: at t≥delay add class 'on' → CSS transitions opacity 0→1 and transform scale(.2)→scale(1) over e.g. 6–14 s (long, organic). That yields smooth growth with one transition each, no per-frame JS! Excellent approach for foxing spots, mold blobs, lichen patches, tears/holes, debris. Only the global vars (paper color, ink fade, clip-path raggedness) update continuously — clip-path polygon changes are cheap-ish? Polygon recompute + repaint of 560×760 area at 10Hz... acceptable but let's throttle to ~6 Hz and only after damage begins (t>0.55).

Hmm, clip-path change triggers full layer reraster each time — with text inside that could be costly at 6Hz. Test-risk: probably fine on desktop for a single element. Let's reduce frequency to every ~250ms and use smooth-ish steps by adding small increments... steps might look janky. Alternative for crumbling: instead of clip-path, keep paper intact but overlay "loss" shapes filled with the flat background color plus feathered torn rim, drawn on top — no repaint issue beyond normal SVG changes, and we can grow them via CSS transitions too (scale with transform-box fill-box). The only risk was vignette mismatch; since I'm keeping a flat bg and no glow behind paper, filling holes with #131210 is exact. But wait: the sheet has `filter: drop-shadow` from parent wrapper — that doesn't affect interior. And nothing behind the sheet except flat body bg. 

I'll go with overlay loss shapes (fill var(--void)) + a slightly irregular path shape and torn rim stroke, plus CSS transition scale-in over long durations. Also give them a soft inner "shadow" using a second path? Keep simple: fill #131210, stroke rgba(90,78,64,.5) 0.8 width with filter rough to make edges fibrous.

Hmm but the drop-shadow of the sheet will still render as if intact rectangle — minor inconsistency (a shadow outline around missing corner). To mitigate, apply clip-path only in a few coarse steps? Or accept: at large damage, I can fade out the wrapper's drop-shadow... doesn't remove existing shadow shape mismatch. Honestly, use BOTH: overlay loss shapes AND clip-path with modest raggedness on the fore-edge (say update clip-path every 400ms; it's one element). Let me just test mentally performance: Chrome rasterizing a 560×760 layer with text at 2.5 Hz = trivial. Yes, do clip-path too — best visual result (true silhouette loss). Then overlay shapes are unnecessary; clip alone gives holes if I make deep inward bites at specific perimeter points... but interior "holes eaten by mold" need interior voids — use both: clip-path for edges + a few small flat-filled ellipses for interior holes? Interior ones have the same mismatch (flat color) which is fine on flat bg. OK: I'll do clip-path for edges + overlay ellipse "eaten-through" spots with fill var(--void) (#131210). Good.

Let me reduce risk further: keep bg flat #131210 everywhere behind sheet (body background). Panel and middle column have their own surfaces but they don't sit behind the sheet. ✔

Now, debris below the sheet: absolutely positioned inside .doc-wrap under the paper, tiny dots appearing with transitions — accumulating "fragments". Also maybe a faint dust smear line. Since it's outside/overlapping bottom of paper, ensure z-index above paper? Fragments lie on the table = should be *below* nothing; place them in wrap after paper with margin-top negative to overlap slightly? Simpler: put a `.debris` strip 40px tall below sheet inside middle... no. Let's add debris specks scattered around lower-left/right of the sheet within .doc-wrap (which is position relative, sized to sheet + 30px bottom). Height budget then sheet 760 + 26 = 786 vs available ~782 → tighten: sheet height 740. Let me recompute available: body padding 18 top/bottom; topbar 46; main padding-top 20; so content height = 900-36-46-20 = 798. Sheet 740 + debris zone 34 = 774 ≤ 798 ✔. Panel height 740.

Good: sheet 560×740 (ratio 1:1.32, plausible broadsheet fraction... actual newspapers ~1:1.4). Fine.

Now text content sizing in a 560-wide sheet with 22px padding → 516 inner; 3 columns at ~160px each, font-size 9.5px/1.35 — very small but authentic-ish for microfilm look. Maybe 2 columns of ~248 + one narrow notice column. Let's do grid: columns 1fr 1fr for main text and a right sidebar? I'll use CSS multi-column with column-count:3 on the article block (gap 14, rule between via border) — content flows naturally. Plus masthead above and an ad box in one place as a bordered block inside flow. Multi-column with break-inside avoid on blocks.

Font sizes: body 9.6px might be too small to read but that's OK aesthetically? Reviewers may want readability. Let's do column-count:2 for the main body (each ~250 wide, font 11px/1.45) which is readable, and put notices/ad in a separate row of two columns beneath, or as a sidebar. Layout plan inside sheet:

- masthead (blackletter 34px), thin rule with vol/no/price line
- dateline strip (letterspaced caps 8.5px) with rules above/below
- headline 20px + subhead italic
- then grid: left column (flex 1) body text in 2 internal columns; right sidebar 168px with boxed items (Notices, Weather table, Ad) stacked with hairline borders.

That's a nice newspaper layout. Sidebar width 170, gap 14 → main area ~330 → two sub-columns of 158 at 10px font. Hmm narrow. Use column-count:2 only if ≥... Let me instead make sidebar 150 and main text single column with drop cap — reads better. Newspapers do have single wide columns in small papers? Fine: main = one column, 165 chars/line at 340px & 11px ≈ 60 chars. OK that's fine typographically (newspaper measure ~60-70 chars). 

Final inner layout:
Row A: masthead + rule line
Row B: dateline strip
Row C: main headline (spans full width) + byline
Row D: two-column region? I'll do: left = article text single column with a drop cap and 2 paragraphs; right sidebar (150px) = "NOTICES" boxed list, "WEATHER IN APRIL" mini table, ad box.
Row E: bottom rule + colophon line.

Content word count modest — fine.

Now the stage descriptions (middle column live text), thresholds:
- 0.00: "Fresh from the press. The paper is alkaline-ish and supple; ink sits on the surface, still black."
- 0.18: "A cellar flood has left a tide-line across the lower third. Fibres have swollen and never quite flattened again."
- 0.34: "Wood-pulp paper is acidic by nature. Slowly it browns from the inside — this is 'acid burn', and it cannot be reversed."
- 0.50: "Foxing blooms where moisture lingered: iron impurities reaching the surface, each spot a small rust stain."
- 0.62: "The ink itself is going. Carbon black fades slower than the diary inks used for the notices; those are already grey."
- 0.75: "Opened and folded along old creases many times now — tears have started at the spine and along the fore-edge."
- 0.86: "Damp has returned. Mould, then lichen, are colonising the gutter. Their acids eat what acidity began."
- 0.95: "Edge loss is now structural: handling alone removes fragments. The sheet survives only as a record of itself."
- 1.00: "8% remains, catalogued and photographed at 600 dpi. Nothing else was ever printed; there is no second copy."

Log entries (with year labels) similar to earlier list — combine? Middle column state text is prose by stage; the panel log is dated entries. Both are good; keep both but avoid redundancy: panel log = concise archival events with years and a tag; middle = present-tense material description. Good.

Panel event data:
1928 · Printed, Weir Foot. Ed. 800 — "printed"
1934 · Stored in the church cellar. — "stored"
1947 · Cellar floods for an afternoon; tide-line forms. — "water damage"
1961 · Paper begins to brown (acid burn). — "chemical"
1973 · Foxing across columns 2–3. — "foxing"
1985 · Notice inks oxidise; headlines lose black. — "ink fade"
1991 · Inscribed in pencil: found under floorboards. (annotation appears)
1996 · Re-folded along old creases; tears at the spine. — "mechanical damage"
2008 · Damp returns; mould colonises gutter, then lichen. — "biological"
2017 · Rodent and handling losses; fore-edge nibbled. — "fragmentation"
2023 · Last legible copy digitised at 600 dpi. — "accession"
Today · Surviving area ~8%. End of record. — done

Map to t: 0, .07, .15, .26, .38, .49, .57, .65, .75, .86, .95, 1.

Condition curve function cond(t): piecewise decreasing with steps at damage events? Make it a smooth-ish descending with small drops: use formula c = 100*(1-t)^1.3 minus dips. Simpler: define keyframes [(0,100),(.14,97),(.2,.86 after flood... )]. I'll build an array of {t,v} and lerp:
[0,100],[.07,99],[.15,86],[.26,78],[.38,70],[.49,58],[.57,56],[.65,42],[.75,34],[.86,22],[.95,10],[1,6]

Metrics:
- Condition = cond
- Legible text: from 100 → 12 with lerp keyframes tied to ink fade + holes: [0,100],[.3,97],[.5,80],[.65,64],[.78,40],[.9,18],[1,9]
- Surviving area: 100 until .62 then down to 8: [0,100],[.6,99],[.72,88],[.85,55],[.93,26],[1,8]
- Mould/lichen cover: 0 until .7 then up to 41: [0,0],[.7,0],[.8,14],[.9,30],[1,41]

Year = 1928 + round(t*95); at t≥.995 show "Today".

Now writing code. I'll be careful with JS structure:

```js
const EV=[...]; // panel log
const STAGES=[{at,text}...]; // middle prose
function lerpKeys(keys, x){...}
```

Animation loop:
```js
let prog=0, last=performance.now(), speed=1;
function frame(now){ const dt=(now-last)/1000; last=now; if(run) prog=Math.min(1,prog+dt*speed/TOTAL); draw(prog); requestAnimationFrame(frame);} 
```
draw(t): update vars (throttled subset), clip-path (throttle 250ms), year/metrics text every frame is fine but DOM writes ~8 elements per frame at 60fps ok; throttle to every 100ms for numbers.

Event/stage/class triggers: keep index pointers, fire when crossed.

Bloom elements: I'll generate foxing spots procedurally in JS (circles appended into a <g>) with data-delay attributes; each frame... no — better: at spawn time set `el.style.transitionDelay`? Instead handle via CSS var per element and class toggling from JS: for each bloom item, store {el, at, dur}. In draw(), if t>=at && !on → el.classList.add('on') (CSS transition handles growth with its duration). If restart → remove all 'on'. That's clean and cheap. ✔ Also add "wilt"/reverse not needed.

For moss: items with at .70→.95, longer durations (8–20s), colors greens/sage. Fronds: stroke-dashoffset transition — use class 'on' setting dashoffset 0 over long duration; set dasharray in JS via getTotalLength or just approximate with a big number (e.g., 200).

Also mold appears earlier as grey-blue diffuse blobs (.70) then lichen pale sage crusty spots (.78), moss deep green tufts near gutter bottom (.86+). Also a dark damp stain gradient growing at .15 (tide line: an SVG rect with linear gradient, opacity transition).

Creases: two vertical lines at x=200, 380? and one horizontal center; appear as thin light/dark pairs. Fade in at ~.3 subtly then stronger at .65. Plus tears along the horizontal crease (small edge nicks) — with clip-path I can add interior notches only at perimeter... For a tear *along* an interior fold, use overlay loss shapes (flat fill + rough filter). Let's include 2-3 such tear slivers as overlay paths (thin elongated polygons rotated) with class bloom. They'll be filled #131210 → reads as a slit through which we see the dark table. Good.

Also "ink bleed-through" ghost? skip.

Debris specks: generate ~90 tiny dots positioned below sheet & near lost edges; each with at (delay) matching damage stage and bloom class; sizes 1-3px, colors paper-ish browns/greens. Positioned in .doc-wrap area including sides — but if placed outside the sheet on flat bg, fine.

Let me now write the HTML/CSS/JS fully.

Detailed CSS for paper:
```css
.sheet{position:relative;width:560px;height:740px;background-color:var(--paper);
 box-shadow: 0 22px 40px rgba(0,0,0,.5), inset ... ; overflow:hidden; clip-path: polygon(...);} 
```
Wait: if .sheet has both background color and children with the overlay SVG, then clipping removes all. Good.

Inner layers:
- `.content` (text) — z 2
- `.tint` (acid gradient / edge darkening): absolute inset 0, background layered radial-gradients with colors derived from var(--edge). z 3 pointer-events none.
- `.grain`: absolute inset 0, background-image: SVG turbulence data URI? Use an inline SVG element instead for grain: `<svg class="grain"><filter id=g><feTurbulence baseFrequency=".8" .../></filter><rect filter=url(#g)/></svg>` with opacity var and mix-blend-mode multiply. That's one static filtered rect; ok perf (static, no changes).
- `.ov` overlay SVG z 4.

Careful: mix-blend-mode inside a clipped element is fine.

Ink fading: apply to `.content`: color: var(--ink); opacity? Text also needs "faded ink" look — use `--inkA`. Implement with filter on .content: none... Let's just set color via lerp from #211a15 → #6d6355 and additionally overlay a semi-transparent paper-colored veil `.veil` (background var(--paper) at low opacity increasing to ~.28 late) which visually fades ink into paper — nice physical metaphor (contrast loss). Use both: color lerp + veil opacity 0→.3. Plus slight blur `filter: blur(var(--bleed))` where bleed 0 → .5px on content only... blurring text makes it look soft/diffused. I'll apply bleed via filter on `.content` — repaint cost small; update throttled.

Also add a subtle "ink feathering" by using `-webkit-text-stroke: calc()`? no.

Now the middle column prose transitions: swap innerHTML with fade class. Use CSS: .state p {transition opacity .8s}. Implement: on stage change, set el.style.opacity=0 then after 400ms set text and opacity 1. Simpler: two stacked paragraphs crossfade? Keep simple single element with quick fade.

Let me write the code now, being thorough but efficient.

Additional polish: cursor-driven "magnifier"? Not necessary. Add a hover interaction on the sheet: crosshair with coordinates + accession info (museum-like) — small touch: show x/y in "sheet coordinates" at bottom of middle column? Could be nice but optional; skip to keep console clean and code manageable. Maybe add subtle pointer parallax on drop shadow? skip.

One more meaningful content-age link: the panel's header shows accession no. and after final stage, a stamp appears "END OF RECORD / digitised 600 dpi" rotated red-ish stamp over the sheet at t≈.96 with bloom. Nice closure. Add `.stamp` div inside sheet with border, letterspaced, rotated -8deg, color rgba(120,40,35,.7), opacity via class.

Also final: after prog=1, controls show "Restart"; the log's last entry active; state text final; metrics frozen. Maybe add gentle dust motes drifting for a moment? Add ambient dust particles always (subtle) — 14 motes with CSS keyframes drifting upward slowly, opacity low, over the whole stage — adds life and marks passing time. Ensure they don't overlap holes badly — fine, they're above but tiny; hmm motes over flat-filled holes fine.

Alright — code writing time. I'll write it in one go, carefully.

JS details for clip-path: 
```js
function raggedPath(t){
  // perimeter points along rectangle inset
}
```
Implementation: define N=28 points per long side... Let's build polygon with points sampled around the perimeter (say every 20px), each point offset inward by amount = base * noise(i, edgeWeight) where damage grows. For edges: fore-edge = right side heavy from .6; bottom heavy from .7; top-left small from .55; left small. Also occasional deep bites at certain indices when t passes thresholds (use bloom-like steps: biteAmt = smoothstep(thr, thr+.08, t) * big).

Compute point positions: perimeter param. Simpler approach: construct polygon as list: top edge points L→R, right edge T→B, bottom R→L, left B→T. Inset each point inward normal by d(i). For top edge inward is +y; right edge -x; bottom -y; left +x.

Use pseudo-random deterministic function: rnd(i) = fract(sin(i*12.9898)*43758.5453). Smooth noise via combining a few sines of i for coherence: n(i)= .5+.5*sin(i*.7+seed) etc. Let's use a smooth value: `function sn(x){return Math.sin(x*1.7+s1)*0.5 + Math.sin(x*0.6+s2)*0.35 + Math.sin(x*3.1+s3)*0.15;}` mapped 0..1.

Damage amplitude A(t) per edge = edgeBase * smoothstep(start, start+0.25, t). Right: base up to 70px near bottom-right corner (corners lose more), plus bites. Bottom up to 46px. Top-left up to 18. Left up to 26.

Also add corner loss wedge: multiply by a factor that grows toward the corners.

Bites: for indices where sn(i*3)>0.75, add extra depth * biteProgress where biteProgress = smoothstep(.8,.95,t) → creates ragged nibbling late. 

Keep clip-path string built at ~4Hz after t>0.45; before that "none".

Careful: deep inward offsets could eat content text — yes intended (loss of content). Keep max inset modest (~80px right, 60 bottom) so most remains until late; also surviving area metric matches roughly ~8% at end. Hmm at the very end 8% means 92% gone! That's a lot; with clip-path alone I can't remove 92%. Options: reduce final "surviving area" claim to something visually consistent like 30-40%? Or add big overlay loss shapes late (large irregular regions filled with void) to actually remove most of the sheet — that could look striking: by the end, only a torn corner-ish remainder plus fragments. But then text/metrics need to read consistently ("surviving area 12%").

Let's aim for ~25-30% remaining at t=1 and say "roughly a quarter". That's achievable with clip-path + a few large overlay void shapes (a big bite from the right side, a wedge from bottom-left). And it looks dramatic. Set metrics: surviving area [..] final 26; legible text final 14%. Log entry today: "Surviving: one corner and part of column two (~26%). End of record."

Let's design late-stage voids (overlay, fill #131210):
- V1: large polygon covering right portion beyond a wavy boundary (x from ~360 to 560 with wavy left edge), starting at t .84 growing to cover down to x≈420? Growing via transform scale is awkward for such shapes. Instead animate with `opacity` bloom + shape fixed but... growth must be visible over time. Alternative: use two overlapping wavy polygons that "slide in" from the right (transform translateX) — a wipe! A tear/wipe reveal reads fine as loss? Loss should look organic, not like a curtain.

Alternative: keep clip-path doing heavy lifting for area loss by allowing deep insets late (e.g., 160px from right at t=1, 90 bottom) → that removes maybe 35% of the sheet when combined with bites. Plus overlay voids as *interior* holes (medium ellipses). And reduce claim to "~30%". Good — no wipe needed. Let me set final clip insets: right up to ~180px at the vertical middle?? That would look like a straight receding edge... make it wavy with large amplitude and corner-weighted so the remaining shape is an organic left-leaning remnant. Combined with bites, plausible.

Honestly "~30% surviving" with ragged deep loss reads convincingly. Let's do:
- right inset max 190 near bottom-right, ~120 mid, tapering at top (weight function w(v) = smoothstep from top to bottom increasing).
Hmm, but the remaining sheet should still be a recognizable newspaper piece — masthead partially gone is fine/dramatic.

I'll cap right inset at 150 and bottom at 80 plus bites → ~30% loss... let's estimate: average right inset ~90 over height 740 = area removed ≈ 90*740=66k; bottom avg 50*560=28k; total sheet 414k. That's only 23% gone → 77% remaining. To reach 70% gone I'd need massive insets that destroy the page identity. So instead set honest metrics: final surviving ≈ 62-70%. Hmm, "aging" drama vs honesty — choose metrics matching visuals: surviving area ends ~58%, legible text ~16% (because ink faded and much text is illegible/smudged even if paper remains). That's consistent enough and the log says "~60% of the sheet survives; almost none of it can be read." Poetic and true. 

So: surviving area keyframes final 58; legible text final ~12 (smudges + fade + holes); condition ends at 6 (material state "fragments, unstable").

Good, less destructive visuals — better looking too. Then overlay interior voids: a few medium ellipses/paths eaten by mold/rodents near the gutter and bottom-left; tears along fold; and that's it.

Now let me write out final numbers for metrics keys.

Also note "legible text" should visibly correlate with veil + smudges appearing. Add `.smudge` overlay bars over certain lines at late stage (a few blurred dark-brown translucent rects) - or better: use spans with a class that gets a background of paper-veil color making them wash out, plus blur filter → "illegible". I'll add ~6 `<span data-wash>` inline elements distributed; each blooms to washed state at different t. Implement via class 'washed' + CSS transition (background-color rgba(paper,.9), filter blur(.6px), color transparent-ish). Use `color: transparent` with background? Let's do: `.wash{transition: all 12s linear}` and `.wash.on{ color: var(--paper); text-shadow:none; }` — color matching paper hides ink → truly illegible, reads as bleached-out. Nice. Add transition duration ~8-14s so it gradually bleaches during the run. But if transition triggers at t=.5 with 12s duration and total is 200s, it completes at ~62%. Fine — set each wash's threshold to align.

Careful: color transitions of long duration are per-frame repaint but cheap-ish (text only). OK.

Also add "smudge" blobs (transferred dirt) as SVG blurred dark ellipses with bloom - the classic grimy handling marks. 3-4 of them, appearing .55-.8, colors rgba(90,72,52,.18) blurred → reads as grime.

OK. Writing now for real. I'll keep code organized and commented lightly.

Masthead blackletter font 'UnifrakturMaguntia'. Ensure fallback serif.

Let me write the sheet content HTML:

```html
<div class="sheet" id="sheet">
  <div class="content" id="content">
    <div class="mast">
      <div class="mast-row"><span>Vol. XII · No. 4</span><span>Longwood & Weir Foot</span><span>Price Twopence</span></div>
      <h1 class="title">The Longwood Sentinel</h1>
    </div>
    <div class="dateline"><span>Saturday, April the Twenty-Eighth, 1928</span><span>Fitted out and printed at the Sentinel office, Weir Foot</span></div>
    <div class="body">
      <article>
        <h2>New footbridge at Weir Foot opened on Tuesday last</h2>
        <p class="lede"><span class="dropcap">T</span>he subscription bridge ... </p>
        <p>...</p>
        <h3>Well closed for the summer</h3>
        <p>...</p>
        <p>...<span data-wash>the vicar's allowance of eleven shillings</span> ...</p>
      </article>
      <aside class="side">
        <div class="box"><h4>Notices</h4><ul>...</ul></div>
        <div class="box"><h5>Weather in April</h5><table>...</table></div>
        <div class="box ad"><h5>Hollow & Son</h5><p>Joinery since 1867.<br><em>Doors made to open, windows made to close.</em></p><p class="tiny">Weir Foot · next to the mill</p></div>
      </aside>
    </div>
    <div class="colophon"><span>Established 1867</span><span>—  —</span><span>Sentinel Press</span></div>
  </div>
  <svg class="ov">...</svg>
  ...
</div>
```

Weather table rows: dates and rain/inches with numbers to be washed later. 

Let me write copy (concise, period-flavored).

Now the panel HTML:

```html
<aside class="panel">
 <div class="p-head"><span class="acc">LS / XII / 4</span><h3>Conservation record</h3></div>
 <div class="yr"><div class="big" id="year">1928</div><div class="lbl">Year · <span id="elapsed">0:00</span> since you arrived</div></div>
 <div class="chart"><svg viewBox="0 0 300 90">... path + dot + axis labels ...</svg></div>
 <div class="metrics" id="metrics"></div>
 <div class="logwrap"><h4>Record of damage</h4><ul class="log" id="log"></ul></div>
 <div class="controls">buttons</div>
</aside>
```

Metrics: build 4 rows in HTML statically with ids for bar + value.

Middle column includes title, wall text, live state paragraph, legend swatches, and a small "note" about time.

Now CSS design language: dark charcoal stage (#131210), panel surface #1b1917 with hairline borders #2c2825, accent warm ochre #c8a25a / muted sage for moss metrics #7d9464, text #d8d1c6, mono numerals. Middle column type: EB Garamond for prose headings? Use a serif for the wall text (fits museum), sans/mono for labels. Let's load 'EB Garamond' + 'UnifrakturMaguntia' + 'Caveat'. Labels: system ui-sans / monospace.

Write it.

One more consideration: `--paper` used in `.wash.on{color:var(--paper)}` — var inherits from :root, updated each frame ✔.

Grain SVG filter rect: 
```html
<svg class="grain"><filter id="gf" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves="3"/><feColorMatrix type="saturate" values="0"/></filter><rect width="100%" height="100%" filter="url(#gf)"/></svg>
```
with CSS opacity var(--grainO) and mix-blend-mode:multiply. Also a second fiber texture with low frequency for mottling: another turbulence rect baseFrequency .02 with blend multiply, opacity rising with age (paper becomes blotchy). Good — set its opacity in draw().

Careful: full-size turbulence filters over 560×740 rendered once (static) — fine.

Now code. Also add `prefers-reduced-motion`? Not required; skip (dust motes minimal). I'll keep dust but it's slow.

Time to produce the final answer. Length will be substantial (~600 lines). Let's write carefully and double check IDs referenced in JS exist.

JS list of bloom items: I'll query `.bloom` elements with `data-at` (t threshold) and optional `data-dur` seconds; a map stores state. On draw, toggle 'on'. Restart removes class from all. Also need to handle when prog is reset backwards (restart): remove all on classes immediately, and reset indices, also reset clip-path and washes ✔.

Dust motes: generate 16 divs in JS with random left/top/duration/delay via inline style; CSS keyframes drift.

Debris: generate ~80 specks inside `.debris` container positioned absolutely around sheet bottom & right (within .doc-wrap which is position:relative, width 560 + some). Let's place debris container as absolute inset covering the wrap with slight overflow allowed (wrap padding?). Simpler: `.debris{position:absolute; left:-40px; right:-40px; top:0; bottom:-34px; pointer-events:none}` and specks positioned by percentage; those below y>100% sit under the sheet region (on the "table"). But specks with top between 0 and ~95% would appear *over* the sheet — as long as they're near lost edges... but positions are random, could land in the middle of intact paper looking like dirt (which is arguably fine: crumbs on the page). Restrict most to bottom band and right band by construction: choose speck at angle around bottom-right. I'll generate them along a region biased to bottom/right, e.g., x = 0.5..1.35 mapped, y=0.62..1.06, so mostly outside/below the sheet's lost corner. Good.

Also add torn fiber fringe: since clip-path is hard-edged, add a rim highlight by drawing inside the sheet near edges? Can't follow clip shape easily. Accept crisp edge; add `filter: drop-shadow` on wrapper for depth. Fine — crisper reads as "cut/lost".

Let me write final code.

Chart path generation: cond(t) sampled 60 points over viewBox width 300, height map v(0..100) → y = 84 - v*0.72 (so v=100→y=12, v=0→84). Build full path once; for the "elapsed" portion set stroke-dasharray/offset via getTotalLength? Easier: build partial 'd' each update by slicing points up to current index — cheap and exact. Add a dot at head with cx/cy updated. Also faint full-curve behind (rgba light) as reference — nice ("projected vs actual").

Metrics bar: width % set inline, plus number text with tabular-nums.

Number formatting: elapsed as m:ss.

Let me write the draw function:

```js
function draw(t){
  // globals throttled by time check inside rAF loop
}
```
I'll implement a single rAF loop calling `tick(now)`:
- update prog
- every frame: compute t; 
- if (now - lastFast > 90): update vars, metrics text, chart head, clip-path
- bloom toggles each fast tick too.

Clip-path recompute only when t>0.42 and now-lastClip>250.

Alright, write it.

Also: initial paint before any time passes — call draw(0) once.

Potential issue: `filter: blur()` on `.content` with var(--bleed): if bleed is "0px" fine. Set --bleed from 0 to 0.55px. Actually applying blur makes crisp early? at t small it's ~0 → no blur (browser may still rasterize; fine).

Let me write copy for wall text (middle column):

Kicker: "SINGLE SHEET · LETTERPRESS ON WOOD PULP"
H1: "The Longwood Sentinel, 28 April 1928"
Para: "Eight hundred copies were pulled at Weir Foot that morning; seven hundred and forty-one went to the village. This is one of them, and it has no second copy anywhere. The sheet you are looking at is not being filtered — its paper, its inks, its folds and its growths are simulated as they happen, on a compressed clock: ninety-five years in about three minutes."
Then "Present state" block with live prose + label showing year.
Legend: swatches: tide-line, foxing, lichen, edge loss — each a tiny color chip + word. Keep 4 small chips.

Footer note: "The record on the right is written as it happens; nothing is pre-baked."

Also mention controls hint. Good.

Now write everything out. Watch out that text uses straight quotes or curly — fine either way in HTML (UTF-8 meta).

Let me draft JS data arrays fully with copy.

STAGES prose (at, text):
0.00 "Fresh from the press. The sheet is supple and pale cream; the ink still sits on the surface, black enough to read at arm's length."
0.10 "Folded once for delivery through the letter-box. Two creases are laid down now, along what will become the spine of any archive that keeps it."
0.20 "A cellar flood, one afternoon only. The water carried dirt in and left a tide-line across the lower third; the fibres swelled and never flattened again."
0.32 "Wood-pulp paper is acidic by nature and has been browning from within since 1900 — this is acid burn, and no treatment reverses it."
0.45 "Foxing blooms where damp lingered: traces of iron in the water reaching the surface as small rust-brown constellations."
0.56 "The letterpress carbon holds its black longest. It is the notice inks — cheaper anilines — that are going grey, then ghost."
0.68 "Re-handled along old creases for sixty years. Tears have opened at the spine and along the fore-edge; handling alone now removes fibres."
0.79 "Damp has returned to the shelf. Mould first, in soft blue-grey haloes, then lichen, whose acids eat exactly what acidity began."
0.89 "Loss is structural: rodent nibbling at the lower gutter, fragments already on the shelf beneath the sheet."
0.96 "Stopped here and photographed at 600 dpi. The record ends; the paper does not — it will keep going after you close the tab."

LOG entries (at, year label, tag, text) as above with tags: PRINTED/STORED/WATER/CHEMICAL/OXIDATION/Marks/MECHANICAL/BIOLOGICAL/LOSS/DIGITISED.

Let's write 12 entries.

Now the code. I'll write it out completely now, then re-scan for bugs.

Chart labels: "1928" left, "today" right, and gridline.

I also want a subtle detail: the panel log entries appear with a small tick mark and year in mono; active entry has ochre left border and brighter text; past entries dim. Implement class updates on fire.

Write final.

For the `.stamp`: appears at .935 over sheet lower-right-ish, rotated -7deg, "DIGITISED · 600 dpi · NO FURTHER COPIES". Bloom transition opacity+scale.

OK writing.

One risk: `mix-blend-mode: multiply` on grain inside a clipped element with children — should be fine.

Another: `.content` has z-index above grain? Order: content (z2), tint(z3, edge darkening + veil), grain(z4 multiply), stains svg(z5). Grain multiply over text slightly textures it ✔ good.

Veil (fading contrast) must be *under* grain but above content ✔ part of .tint layers via multiple background? I'll use separate divs: `.veil` and `.acid`. Fine, both in a layer stack with pointer-events none.

Let me write CSS for acid edges:
```css
.acid{position:absolute;inset:0;z-index:3;pointer-events:none;
background:
 radial-gradient(120% 90% at 50% 45%, transparent 45%, var(--edge) 100%),
 linear-gradient(var(--edge2),transparent 6%) top/100% 12% no-repeat, ... ;
 opacity: var(--acidO);}
```
Simpler: use box-shadow insets set in JS + two gradients static. I'll do: `.acid{background: radial-gradient(...var(--edge)...)}` with --edge as rgba string updated each tick. Plus separate corner stains handled by SVG foxing near edges.

Alright, final code. Also ensure no console errors: guard getTotalLength etc.

Let me now compose the file.

For debris/motes/foxing generation, use a seeded RNG for determinism:
```js
let seed=42; function rnd(){seed=(seed*1664525+1013904223)%4294967296; return seed/4294967296;}
```

Foxing: 46 spots, x,y biased toward edges? Foxing scattered with clustering in the mid-right area (columns). radius .8–4.5px, fill rgba(120,72,34,.x) various alpha .18-.5; delay spread t .36–.75; transition 6-14s.

Mold blobs: 8 at gutter/left-bottom area, r 12–30, blue-grey rgba(90,100,105,.20) with blur filter; delays .70–.84.
Lichen patches: 12 pale sage (rgba(150,164,128)) crusty small circles r 3-9 clustered on the mold edges, delays .78–.92 + fronds 6 paths delay .84+.
Moss tufts: deep green rgba(74,96,60) fuzzy with displacement filter; delays .86-.98 near bottom-left corner and crease.

Tears: 3 slivers along horizontal center fold (y≈372) x ranges; each a thin rotated path filled void color, delay .66,.70,.74. Plus 2 interior void ellipses at delays .80,.88 (eaten through), and 2 rodent bites near bottom-left edge handled by clip-path.

Grime smudges: 3 blurred dark blobs delays .5,.6,.72 — with filter blur.

Alright, writing the answer now. Keep SVG filters: #fBlurS (stdDeviation 3), #fBlurL (10), #fRough (turbulence displacement scale 8) for tears, #fMoss (bigger). Applying same filter to multiple elements is fine.

Careful with `filter` attribute + transform-box/transform-origin CSS: I'll set in CSS `.bloom{transform-box: fill-box; transform-origin: center; transition-property: opacity, transform; transition-timing-function: cubic-bezier(.2,.6,.2,1);}` and JS sets el.style.transitionDuration.

For the void-filled tears with rough filter, scaling up from 0 might look odd but ok (it grows outward like a spreading slit).

Let me write it all out.

Panel height check: p-head ~48, yr ~72, chart ~110, metrics 4*34=136+labels ~ 150, logwrap flex with min-height 0 overflow auto (~250), controls 44 → total ≈ 700 fits in 740 ✔.

Middle column: content might exceed 740? kicker+h1(~90)+para(140)+state block(180)+legend(60)+note(40) = 510 fine. Add the big "elapsed/aged" readout there too? It's in panel; maybe put the elapsed-years line in middle column bottom as a quiet caption. Fine.

Write now. Also include `<meta name="color-scheme" content="dark">`.

Final: ensure the page doesn't error if fonts fail (fallbacks specified).

Compose code.