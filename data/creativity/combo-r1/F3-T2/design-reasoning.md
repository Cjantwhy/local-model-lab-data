The user wants a "web page that ages" — with meaningful content where aging matters. Let me think of a concept where decay is intrinsic.

Ideas:
1. A time capsule / letter to the future — a page written in 2025 meant to be opened in 100 years. But then aging would be the "correct" thing... hmm, actually that's poignant but the aging would mean something.
2. A museum exhibit about the page itself.
3. A photograph studio / a memorial site.
4. A lighthouse keeper's logbook.
5. An observatory / deep time archive.

Let me pick: **"The Long Reading Room"** — no. Let me think about content where aging is meaningful, not decorative.

Strong concept: **A park.** The page is the interpretive sign/plaque system of a city park — no, too static.

Better idea with strong emotional payoff: **A lighthouse decommission notice**? Meh.

Let's go for something concrete and surprising: **The last-issue printing press of a newspaper that went out of business**? Aging = newsprint yellowing, brittle, headlines fading. Content: the final edition of a paper. Hmm, aging print is quite literal but very legible.

Alternative strong concept: **An "Ordinary Day Archive" — a bus timetable**? no.

What about this: the page is **a small town's flood-memorial / a photo of a house**. Hmm.

Let me try: **"HOLLOWAY & SONS, Upholsterers — Est. 1948"**? A business closing down; aging = dust settling, peeling paint on the sign. Interesting but content-heavy.

I think the most emotionally resonant and designable concept: **A greenhouse / conservatory** where the page is a seed catalog... no.

Let me reconsider. The instruction says "Design the page's own content too, so that aging means something for this particular page rather than being a filter laid on top." So the content should thematically be about time, decay, memory, permanence. And ideally the aging changes meaning — e.g., information degrades in a way that reveals or hides something.

Great concept: **A field recording / "The Weather Bureau" station** where readings degrade. Hmm.

Another great one: **"Postcards from Nowhere"**? no.

How about this, which I like a lot: The page is **a birth announcement turned obituary**? Too grim maybe.

Let me think about the mechanic first, then fit content.

Mechanic ideas (concrete, visual, CSS/SVG/Canvas):
- Layered paper texture that yellows (multiply overlays ramping in hex).
- Cracks propagating through a varnish/paint layer using SVG stroke-dasharray or clip-path masks growing.
- Rust creeping as an SVG turbulence-mask that reveals over text.
- Moss/floor growth spreading from bottom edges upward — canvas particles, slow.
- Ink fading / thermal paper fading (like receipt paper) — very meaningful: receipts fade! A cash register tape. Hmm! Thermal receipt ink actually fades in months/years. 
- Photos bleaching: colors desaturate, silver gelatin prints turn sepia then magenta.
- Wax seals cracking.
- Cobwebs stretching in corners, dust motes accumulating on a shelf.
- Vines growing over the page — nature reclaiming.

Content concept candidates that make aging *meaningful*:

**Option A: "The 400-Year Oak Registry."** No.

**Option B: A memorial garden plaque / "In loving memory of a webpage"?** Meta but weak.

**Option C: The Lighthouse Preservation Trust — the decommissioning of Cape Verity Light.** Content: notices, final log entries, hours, contact info that becomes unreadable as rust eats the sign. Aging = the page is a weathered cast-iron/brass plaque outdoors in salt air. Over 4 minutes, salt spray corrodes it, rust creeps up, moss/lichen takes the north side, paint peels, and crucially: **the practical information (opening hours, phone number, ferry times) becomes illegible while the poem/dedication becomes clearer**. That's a beautiful inversion — utility decays, meaning endures. I love that. The "surprise" is realizing the thing you can no longer read was the admin info, and what emerges is the epitaph/memo that someone chiseled underneath... Hmm, actually even better: as corrosion eats the plaque, it reveals an earlier inscription underneath — because plaques get re-cast/over-laid. Like a palimpsest!

That's genuinely great: **a palimpsest plaque**. The top layer is the current plaque; decay strips it to reveal an older, original dedication beneath (1861 vs 1974), which tells the human story. Aging means something: you literally erode the institution to reach the memory.

Let me build that out concretely.

Concept: **"CAPE VERITY LIGHT — Preservation Trust"** page = a photograph of / digital facsimile of the decommissioning plaque at the base of the lighthouse, plus trust notices. Hmm, but should it be more "web page" like? The prompt says web page; a single-screen plaque-like artifact is fine and elegant. But maybe I want a bit more scroll/structure? A 1440×900 window — could be a single screen (better for the aging choreography, everything visible and decaying simultaneously) with maybe one subtle interaction.

Let me design: full-bleed dark slate/study scene. Center: a large cast-bronze plaque (SVG + CSS), ~860×520px, mounted on granite. Around it: environmental context rendered in CSS/SVG — a stone lintel, salt spray haze, a few grass tufts, seagull silhouette? Keep restrained.

Composition plan:
- 1440×900 viewport, single screen, no scroll (overflow hidden). 
- Background: layered — a soft vertical gradient of coastal dusk sky (#1B2733 → #35485A), with a subtle vignette; granite wall texture via SVG feTurbulence at low opacity.
- Plaque centered at 90px from top, 860×520.
- Left column / right margin: the Trust's small informational card ("Visiting", "Hours", phone, email) as a *separate* modern white paper/alu sign — this is the utilitarian stuff that will fade/tear first. Actually better: put visitor info on a smaller aluminium plate to the left (280×360) and it's the thing that bleaches/fades. Hmm, maybe simpler: keep everything on one plaque for coherence? 

I think two artifacts is better for meaning:
1. **The 1974 bronze plaque** (center): institutional dedication + decommission notice + phone/website of the Trust. This decays heavily — verdigris, pitting, peeling paint infill, cracking, and finally a hole eaten through where the phone number was.
2. **Beneath it, revealed by decay**: the 1861 original cast-iron inscription — the first keeper's chiseled lines, plus names. As the bronze layer erodes (opacity/mask), this appears through "holes". This is the emotional payload at ~3:30–4:00.
3. **A small brass "Visitor Information" plate** lower-left: hours, admission, phone, QR-ish? No QR. It fades/bleaches first — by 2:00 it's unreadable. Represents how practical info doesn't survive; only the carved thing does.

Hmm, three items might be a lot for one screen but at 1440×900 with generous margins it works: main plaque centered slightly right (x=380..1240?) Let me lay out precisely.

Actually let's simplify to two artifacts + environmental chrome, and place the visitor info as a small "Trust" card top-left in a corner like a museum wall label — small, 300×150, at left margin. Museum wall labels do fade/are replaced... eh.

Alternative: make the utilitarian info part of the plaque itself but in small type at the bottom (the "administrative" band) — and that's what gets eaten first since it's shallowly incised while the dedication is deep-cut. That's physically elegant! Incision depth = survival. The dedication was chiselled deep with a broad graver; the notice lines are shallow etched/acid-etched, so acid rain eats them first. Then I don't need extra artifacts. 

But then what remains at the end? The 1861 layer revealed + maybe the deep-cut keeper's names and one line of verse surviving fully intact while everything else is gone. Yes: final state has the original 1861 inscription largely legible plus a couple of survivor lines. Beautiful.

Hmm, but revealing an *underneath* inscription via pitting requires layered masks. Implementation approach for developers: two stacked SVG/DOM text layers — the lower (1861) rendered in stone-grey incised type; upper (1974 bronze plaque) as a full plate with paint infill. The decay drives CSS custom properties (--erode, --verdigris, --pit) that (a) fade/blur/thin the 1974 layer's text weight and letterforms via text-shadow removal + color shift to transparent... Simpler robust approach: use SVG masks — a canvas-generated "decay mask" (procedural blobs growing with time) applied as a `<mask>` on the 1974 plaque group, so holes appear progressively; through the holes you see the granite beneath and an underlayer of 1861 type carved into the bronze back-plate. That's implementable: generate the mask once per ~500ms in canvas, or animate via many `<circle>`/`<ellipse>` elements with growing r using a seeded pseudo-random layout. Suggest both: developer picks; I'll specify the deterministic seeded blob approach so it looks the same each load and is cheap.

Actually simplest robust spec: use SVG `feTurbulence` displacement + an animated mask built from ~140 pre-seeded ellipses whose radius grows from 0 to their max over staggered windows across the timeline; plus a rust/moss layer clipped by the inverse mask so corrosion appears *around* holes... Let me not over-spec internals but give clear direction and note the developer may implement with canvas masks. I'll specify visually what it must look like: pitting starts as pinholes in the shallow text bands, coalesces into blotches eating corners; verdigris bloom creeps along seams; moss/lichen colonies colonize from lower-left and the shaded top edge (lichen grows on north side); salt tide-line stain rises slightly then settles.

Also: paint infill peeling — bronze plaques have black paint in recesses; specify small curled flakes lifting at edges (SVG paths with slight drop shadow, rotating up to 12°) revealing gold metal under, then the gold dulling.

Timeline over ~4 minutes (say 0:00–4:30 = 270s), then a gentle "after" state and a final beat. Requirements say fully play out within 5 min. Let's make it 260 seconds to reveal, plus a last act at ~4:20–4:40: the wind picks up, we see... hmm what's the surprise/end?

End beat options:
- At the end, everything settles; a line of small type fades in *at the very bottom edge* — no. Better: The final reveal is that the visitor has been standing there for X minutes and the page shows it: "You have stood here 4 minutes and 12 seconds. The plaque has aged 165 years." — mapping real time to plaque years. That's a lovely, surprising payoff and ties mechanic to content: e.g., scale = 1 second of your visit : ~1 year of decay? At 270 s that'd be 270 years — too much (plaque only since 1974 / stone since 1861). Maybe present it as "This page has been standing in the weather for X years" where X accelerates: an odometer counter. Hmm, could cheapen it.

Better final beat that's about *content*: Once the corrosion is complete, the surviving carved lines read (as a unit) a message — i.e., the surviving fragments assemble into a coherent sentence/poem across the 1974 and 1861 layers. So the visitor literally decays noise away to read the poem. That's the "aha". And then, at 4:30, a subtle final touch: a real date stamp appears — "Fog signal discontinued. Last lit: 14 November 2025." Hmm.

Also nice end beat: the sea/fog rolls in (a soft CSS gradient fog drifting), and one gull lands on the plaque top edge, then leaves; the moss keeps growing after decay stops (moss never stops? but must finish in 5 min — let it slow to near-still). I'd rather freeze at a "final state" at 4:30 with a slow ambient loop (drifting fog, dust, one bird) thereafter. Ambient loops after the main arc are fine — they don't need to "play out", but keep them subtle and note they're continuous ambience. Hmm, constraint says anything that unfolds over time must fully play out within 5 minutes. A continuous fog drift is ambient, not an unfolding narrative — I'll declare all *narrative* aging complete by 4:30 and only ambience continues (and moss stops growing at 4:30 with a "final frame" note). Good.

Now content copy — must be word for word. Let's write it.

**Artifact: Cape Verity Light, decommissioned plaque.**

Top of bronze plaque (1974 layer):

Line 1 (small caps, arched?): "CAPE VERITY LIGHT"
Line 2: "ESTABLISHED 1861 · DECOMMISSIONED 1974"? Wait — I want the lighthouse to remain? Let's decide story: The light automated in 1974 and was decommissioned... For emotional weight let's say the station closed entirely: "The last keeper left on the night of 3 March 1968" hmm.

Let me write a coherent fictional history:
- 1858: first stone tower raised (granite). 
- 1861: first light lit; first keeper: "Alec Rowat" or Scottish naming? Let's keep it generic-ish but named: keeper "M. FENWICK". Or use a name with texture: "Keeper Andrew Sillar"? I'll invent: **Keeper Thomas Bell**? Hmm, let's pick names that feel real: Keeper **Elias Marchbank**, his wife **Joanna**, and the eleven who served.
- 1974: automated; plaque cast by "Harlow & Sons, Founders, Bristol".
- Last keeper: **W. J. Tregarva**? Let's use **"last resident keeper: A. Fenwick"**. Actually maybe simpler and stronger: the station closed 1974 after 113 years; the 1861 plaque is the *original commissioning stone* set into the base of the tower — a granite tablet with the builder's inscription, which the bronze plaque was bolted over in 1974. The rust/corrosion + weathering eventually... hmm, bronze doesn't vanish that way to reveal granite under it unless unfastened. 

Physically: I should choose decay mechanics that are plausible on a single surface rather than X-ray archaeology. Options:
(a) The plaque is *unbolted* at the end — someone removes it? No time for human action... Actually! A twist: at ~3:50, we see the bolt holes and the top plaque *shifts/falls away* (it finally lets go of its lower-left fixing), swinging down to reveal what was under. That's dramatic, physical, plausible (a corroded plaque falls off), and gives the reveal without magic. And it can be foreshadowed: a hairline crack, a bolt head that pops free at 2:10 with a subtle tick, the plaque tilts by 1° then 3°, etc. Beautiful — mechanical storytelling, and the "surprise" is real.

But careful: falling plaque = maybe too big a motion for 4 min; it can happen at 4:05: plaque detaches along top edge, rotates ~28°, hangs on one bolt, revealing granite tablet behind. Then fog + gull, hold final frame. And the revealed inscription is deep-cut into granite with weathered but legible lettering, including names — and a line of the keeper's own words scratched by hand (uneven letterforms), e.g.:

"I BUILT THIS TO BE SEEN AND NEVER TO BE ENTERED." Hmm. Or something that lands: "Let it be seen from far off, and let no one come to harm upon it." That's actually a real genre of lighthouse dedication — the classic prayer for wrecks: e.g. real Scottish inscriptions: "For the guidance of those who sail; Lord, keep them all in safety" / "There is no chance nor fool-hazard..." The famous Bishop's inscription? There's a known one at Cape Sorell? I recall inscriptions like: "Erected 1861 by ... to the glory of God and for the preservation of those who navigate these seas." Also the famous warning: "Danger. Steer clear." Let me invent respectfully:

Original granite tablet (1861), deep-cut:
"ERECTED BY PUBLIC SUBSCRIPTION
 IN THE 23RD YEAR OF QUEEN VICTORIA
 ANNO DOMINI 1861
 LANTERN FIRST LIT THIS 1ST DAY OF NOVEMBER

 TO THE GLORY OF GOD
 AND FOR THE SAFETY OF SUCH
 AS NAVIGATE THESE WATERS

 THOMAS MARLOW, FIRST KEEPER
 JOANNA MARLOW
 ELIAS AND SARAH DOUGLAS
 ......" (list of keepers)
and beneath, scratched by hand in a smaller, uneven line: "LIT BY HAND EVERY EVENING FOR 113 YEARS" — hmm that's not scratched-by-hand style. Maybe: "I HAVE NOT MISSED A NIGHT." — chills. That would be the keeper claiming it. And then who knows if he did; final small text?

That's a great payload: after decay, we read "I HAVE NOT MISSED A NIGHT." scratched beneath the formal inscription by hand. Love it. Then maybe one more line underneath, nearly gone: "...EXCEPT ONCE" — devastating and funny-sad. Ooh. Two-line reveal is excellent: "I HAVE NOT MISSED A NIGHT." / faintly below, shallower and half-eroded already at reveal: "(ONE EXCEPTION)"? Hmm, might be too cute. Let's consider: "I have not missed a night." then smaller, scratched deeper with a nail: "SAVE THE TWELFTH OF MARCH. SHE WAS COLD." Hmm too much. Keep: main line + "AND NO ONE CAME TO THANK US." Ugh.

Decision: revealed tablet ends with the hand-scratched line "I HAVE NOT MISSED A NIGHT" and, below-right in a much smaller scratched hand at 20° angle, "J.M. 1874". Simple, human, final. And keep the last emotional weight on that. Maybe add one more: the very small mark of tally strokes — 113 groups? Too detailed; but five-bar tally groups incised in a corner would be a gorgeous detail that becomes visible only late (deep enough to survive). Yes! A cluster of tally marks in the lower right of the granite tablet, revealed at ~4:15, with caption-less mystery. I'll include "a grid of nine rows of five-bar tally marks" — implies nights kept. Nice.

Now the 1974 bronze plaque copy (the administrative layer that erodes):

- Header: "CAPE VERITY LIGHT"
- "GRANITE TOWER, 32 METRES · FIRST LIT 1861 · AUTOMATED 1974"
- Body: "The Commissioners of Northern Lights withdraw from this station after one hundred and thirteen years. The lantern has been replaced by a solar beacon mounted on the tower head. The keeper's house is let to the Trust for use as a shelter." Hmm, "let to the Trust". Keep concise.
- Practical band (shallow etched, dies first): 
  "VERITY LIGHT TRUST — REGISTERED CHARITY SCOTLAND 40218" 
  "OPEN APRIL–SEPTEMBER · LECTURES THURSDAY 3PM · ADMISSION £6"
  "ENQUIRIES: 01857 553 118 · TRUST@VERITYLIGHT.ORG"
- Bottom right foundry mark: "CAST BY H. & J. BRANNIGAN, GLASGOW 1974"

Note: The phone/website become unreadable early — I'll explicitly note the erosion order: shallow etched type (bottom band) is eaten first and gone by ~2:00; header survives longest as a ghost outline; the bolt failure at 3:55 removes the whole plaque. Hmm — if the plaque falls off entirely, then all its decay-before-removal is a bit moot but fine: it builds a case for why it falls (you watch it rot until it lets go). Good narrative logic! And after removal you can still see rust/moss remnants + bolt holes staining the granite + the exposed rectangle where paint/shadow shows an outline. Nice detail: the bronze leaves a clean rectangle of un-weathered... actually inverse: the covered area is *less* weathered? Bronze over granite for 150 years keeps granite dry — so revealed granite would be cleaner/lighter than surrounding weathered grey, with salt stains around its edge and rust bleed from bolts. That's a great "time capsule" logic detail — I should state it: the revealed stone is paler and sharper-edged, surrounded by darker weathered rinds and four rust-bleeding bolt scars. 

Great. Now supporting page chrome (so it reads as a designed web page, not just an artifact):
- Small wall-label style header top-left of viewport? Museum context. I like framing it as a *Trust's digitization page*: "Cape Verity Light Trust — Object Record 014" with metadata. But then the aging is on the object photo... The prompt wants the *page* to age. Keeping everything on one decaying object is cleanest, plus minimal chrome that also ages: 
  - Top-left small type block (the page's own "site" identity) — fades/blurs earliest and most (it's printed on paper? no...). Hmm, mixing media again.

Alternative framing that justifies whole-page aging: the entire viewport IS a photograph/scan of the plaque being taken *over time*? No—too clever/detached.

Better framing: **the page is an interactive "weathering window"** — nah.

Cleanest justified frame: make the whole viewport the granite wall itself, with the plaque mounted on it, and treat the few pieces of small text at edges as *carved into the wall* or as environmental facts (a painted iron sign bolted to the wall: "DANGER — LOOSE MASONRY" which rusts; a hand-painted arrow). Then no paper/media mismatch. And I can add tiny, in-world chrome:
- Top-left corner of screen, small engraved brass strip on granite? Let's instead place a *second, smaller* artifact that carries the utilitarian content and dies early: an **enamel sign** "CAPE VERITY LIGHT · MUSEUM · OPEN TO VISITORS" — enamel chips away first (glass enamel spalls). That gives the fading-info beat with material logic. And a **painted iron notice** lower-left, "DANGER: FALLING STONE / KEEP OUT BEYOND THIS POINT", which rusts through and develops holes by 3:00 — and one of its letters falls out entirely at ~2:40 (a letter missing makes people smile). 

Layout on 1440×900:
- Background wall: full-bleed granite (SVG turbulence), color #6E6A63 base with darker rinds, lichen patches, damp streaks. Lighting: soft light from upper-left; a slight vignette (#0F1216 at 45%). Add slow-moving fog band across the middle-lower area, and rain? Keep to: drifting fog + occasional drip/wetting darkening (a "tide of damp" pulse) — nice ambient.
- Main plaque: granite tablet behind is same color as wall but recessed with inner shadow; bronze plaque 780×430 centered at x=330..1110, y=150..580. Wait we need the reveal to be readable — after the plaque falls, the granite beneath shows inscription at similar size. Good: make granite tablet inscription sized for ~9 lines + names list + hand line + tallies. 780×430 is decent; maybe enlarge to 820×460.
- Bolt positions: corners inset 28px, plus mid-edge? Use 4 corner bolts (hex heads) — lower-left one fails first.
- Enamel museum sign: 300×96, top-left at (110, 150)? Might crowd. Alternatively put it bottom-center-left at (150, 660) size 280×90 rotated -1°. 
- Iron "DANGER" notice: 240×300? Let's do a painted iron plate 210×270 at right side x=1180..1390, y=560..830, slight rotation +2°, rusting with holes. Hmm, right-bottom is fine and balances the enamel sign bottom-left.
- Also: a strip of grass/sea? Since it's a wall at the base of tower, add at very top edge: sky? Let's include a horizontal band across the top 0–110px showing sky/fog (#3A4C5A → #6E8291) and the silhouette of the tower base? Actually the tower rises above; show its granite course lines continuing to the top with a lighter misty gradient — implies height. Simpler: whole background is wall in shadow, with vertical fog gradient strongest at bottom third (sea mist creeping up). And birds pass occasionally as tiny SVG silhouettes.
- Bottom-left small ground strip? no ground; keep wall-only for elegance. Add damp-dark floor line at very bottom 0–60 with lichen/moss crust — moss grows from bottom edge upward over time and also into plaque crevices.

Moss/lichen: canvas or SVG blobs, color palette #4A5D3A, #6B7A45, #8C9A5B (lichen pale), seeded colonies appearing at 0:20 on top ledge of plaque and wall joints, spreading with irregular growth curves; by 4:30 covering maybe 12% of the surface with emphasis in lower-left and along the plaque's bottom edge. Lichen should also *eat into* letters — appear over type.

Rust/verdigris: #7A3B1E, #A85A2A, #C97F3D highlights; verdigris #4E8578, #6FA79A on bronze; the plaque base metal is bronze/dark brown patina with black wax in recesses; paint infill: #1C1A17 letters painted, gold-ish letter faces? Traditional: bronze plaque with raised letters left as bright bronze (#B08D57) and recessed background filled black. Let's do that — brighter letters, dark field. Then decay: letters' bronze face dulls to #6E5C43 then to dark; black wax infill cracks and flakes off revealing raw metal patches; verdigris blooms at bolt holes and along the top edge (water runs down from bolts).

Wait—if the plaque falls away entirely, the "letters dull / infill flakes" is wasted? No, it's the reason for failure and gives 4 minutes of watching. And its ghost remains as four bolt scars + a rectangle outline. Fine. Alternatively the plaque doesn't fully fall but hinges down and hangs crookedly at ~30°, still covering part of the tablet — this is more visually interesting (diagonal composition) AND keeps the decayed object visible. Yes: it detaches at top? If lower-left bolt fails first... think: a plaque bolted at 4 corners; corrosion seizes lower two bolts; wind levers the bottom edge out, top-right bolt shears → plaque hangs by nothing? For "hangs crooked" we need one intact fixing. Let's do: plaque was fixed with 4 bolts; over time the *bottom* bolts corrode away and the top-left remains; at 3:52 wind gust levers the bottom edge outward ~15mm, at 3:56 the top-right bolt head shears off (flies out), the plaque swings down on the single remaining upper fixing... but then it'd hang with a horizontal-ish tilt pivoting around top-left, i.e., rotated maybe 20° and displaced right. Hmm physically a plaque hanging from one bolt would rotate until its center of mass is below that bolt — roughly ~35-45°. Let's say it ends at about −26° (bottom edge swung out to the right and down), overlapping the tablet's lower-right region, covering maybe 20% including two names lines. That partial occlusion is honest and slightly frustrating/poetic — and I can have moss/lichen then not matter... fine. Actually better for legibility: let it hang lower-right covering only a corner (bottom-right of tablet where the tally marks are? no—we want tallies visible). Let's have it cover the bottom-left names region partially while tallies at bottom-right stay clear, and reveal "I HAVE NOT MISSED A NIGHT" fully. Then final ambient: the hanging plaque sways ±0.4° slowly with wind — a gorgeous lingering detail (ambient loop, fine).

Hmm wait: does the plaque fall *before* we've watched enough decay? Timeline check: 0:00–3:50 watching decay; the plaque falling at ~3:52 and full legibility of granite tablet by 4:10–4:25 with fog clearing. That works — decay arc is the bulk, reveal near end. But there's a risk: if visitors don't see the fall (looking elsewhere), they miss the payload; mitigate with progressive hints from 1:30 (bolt popping, hairline crack) and subtle screen shake / low "tick" (no audio? Could add subtle audio but no external files — could use WebAudio synthesized tick. The spec can mention optional WebAudio-generated sound, muted by default with a small toggle... Risky for autoplay policy; I'll make it opt-in via a tiny speaker icon, off by default. Or skip audio entirely. I'll include an optional ambient wind + metallic tick using WebAudio, gated behind a click on "◦ sound" control, described concisely.)

Also: should there be scroll? No — fixed 1440×900 single frame, overflow hidden. Add "elapsed time" affordance? A tiny clock somewhere would help the visitor know time passes; but the counter idea: I like a subtle in-world device: **a rusted tide-clock / date plaque**? Alternatively an engraved line on the granite bottom-right that is *not* part of the artifact — e.g., faint stencil "TRUST PHOTOGRAPH ARCHIVE · FRAME 014" no.

Hmm, but there IS a nice way to convey elapsed real time meaningfully: **a small brass "sun path"?** no. Let's do this instead: as decay proceeds, the *lighting* changes — sky darkens, fog thickens, rain begins at ~2:00 (rain streaks), a drip cycle; by 4:30 it clears to cold pale light. That conveys passage of time atmospherically without a counter. Plus moss/lichen growth is legible progress. I'll also include an unobtrusive "timecode" in the corner as part of the framing device — actually let me add one honest piece of page chrome: bottom-center small caps line, letterspaced, low opacity (#8A8F94 at 0.5): "YOU HAVE STOOD HERE FOR 2:14 · THE PLAQUE HAS STANDING IN THE WEATHER FOR 6 YEARS" where years = elapsed × scale with acceleration curve... The mismatch of scales could be a deliberate poetic device: the plaque ages faster than you. Maybe state it as: for every minute you stay, ten years pass; final at 4:30 ≈ "45 years" → matches 1974→2019ish? Hmm if the story ends in present day, then... Let me not overthink. I'll include a modest readout: left-bottom small type "TIME EXPOSED — 0:00" hmm.

Decision: include a minimal counter at bottom center, styled as stencilled survey text on the granite (like a conservator's marking), format: "CONSERVATION RECORD · EXPOSURE 00:42 · WEATHERING INDEX 18". Weathering index rises 0→100. It's in-world (a monitoring log) and doubles as progress UI. Good — justified and unobtrusive, 11px letterspaced #9AA0A6 at 55% opacity. And it also answers "has anything happened?" 

Now the interaction list:
- Hovering over plaque: cursor becomes a soft cloth? Idea: **hover = you wipe/clean a spot**. Ooh — that's an inversion: the visitor can *clean* but time re-dirties immediately (dirt regrows within 8 s). That is a great interactive metaphor: "you can rub away the corrosion, but it always comes back." Let's do it: pointer drag over plaque surface performs a soft clean (radial-gradient mask / canvas erase with feathered edges, revealing brighter metal), and after release a film of salt-dust regrows over that area in ~6–10 s. This is genuinely delightful and thematic ("the longer they stay the older the page gets" — but you can delay it slightly). Include also that cleaning reveals a faint scratched graffito? Maybe too much. Keep cleaning + regrowth. Also cursor: a soft "sleeve"/chamois shape? Use `cursor: none` with a custom 34px CSS circle (soft radial gradient, warm) when over the plaque — nice detail. And on mobile/no-pointer fallback: skip.
- Click on the hanging plaque after it falls: gentle sway impulse + a tiny metallic ring animation (concentric SVG circles fading) if sound enabled; else just sway. Keep small.
- Keyboard: not necessary. Maybe "R" restarts? Not needed but cheap; spec says avoid clutter. I'll add one control cluster top-right: two tiny ghost buttons "SOUND ON/OFF" and "RESTART". Hmm, restart is useful (2 visits). Include as minimal text links bottom-right at 40% opacity that brighten on hover. Fine — they're chrome, but styled to look stencilled/engraved so no mismatch.
- No scroll; window resize: scale the whole composition with a uniform transform based on min(w/1440, h/900) so it always looks right.

Accessibility note: honor prefers-reduced-motion by jumping... Provide "instant" variant? Keep brief: if reduced motion is preferred, still age but skip shake/falling animation (cut instead). Fine — one line.

Timing table — let me define precise stages with timestamps (T = seconds since load):

Stage 0 — T=0 to 8: Intro. Page fades up from #0B0E11 over 1.2 s; fog drifts in; plaque crisp, new-ish: bronze warm (#9C7A45 highlights), black infill glossy, letters bright, salt haze light. Wall label counter at "EXPOSURE 00:00 · WEATHERING INDEX 0".
Stage 1 — T=8 to 45 "First weather": a fine salt-dust film rises globally (opacity 0→0.12); lichen specks appear on the wall joints and top ledge of plaque (6 seeded points); the black wax infill in two letters develops hairline cracks; light begins to cool.
Stage 2 — T=45 to 100 "The shallow type goes": bottom administrative band (phone/email/hours) blurs then thins: letterforms lose their highlight bevel first, then their dark core goes translucent — by T=95 the phone number is a suggestion; by T=110 only faint ghost. Simultaneously verdigris blooms appear at bolt holes and creep down-streaks from each top bolt (#4E8578 → #6FA79A), and rust-orange bleed on granite under lower bolts.
Stage 3 — T=100 to 150 "Enamel sign spalls": chips appear in the enamel museum sign's lettering, first the "V" of VERITY (a chip through the white ground exposing black beneath) at T=126; by T=150 about 9 letters are damaged. Iron danger notice starts rust freckling. A single drip cycle begins: water beads and falls from plaque bottom edge every ~7 s, each drop darkening granite below for 3 s.
Stage 4 — T=150 to 200 "Rain & peeling": rain streaks (canvas, 90 drops/slight wind angle) begin, thin; wax flakes lift: 14 small flake paths along letter edges curl up (rotateY-ish via scale/skew + drop-shadow), some fall away (translate down + fade at T=185). Lichen spreads to cover ~5% of plaque; rust creeps across the foundry mark, making it unreadable by T=190. Wind audio (if on) rises briefly and a gust tilts fog bands.
Stage 5 — T=200 to 232 "Failure begins": a hairline crack appears in the bronze from the lower-left bolt, growing over 12 s with two subtle branch forks; at T=214 the bottom-right bolt head pops free (small pop animation + shake of 2px for 300 ms); at T=228 the plaque's bottom edge visibly swings out 6 px and its top-left fixing stretches — plaque is now slightly non-parallel: render it with a subtle perspective skew increasing over these seconds; the wall label weathering index crosses 70.
Stage 6 — T=232 to 248 "Let go": at T=232 a stronger gust (fog accelerates, moss fronds shake); at T=236 the top-right bolt shears: bolt head spins out and falls with gravity + one bounce on an imaginary ledge (0.9 s), landing off-frame? It should land somewhere visible — let it fall to the bottom edge of viewport and stop, tiny dark hexagon; at T=238–241 the plaque swings down and right about 26°, easing with a slight overshoot (2-stage ease, ~2.6 s total), coming to rest overlapping the tablet's lower-left, gently swaying ±0.5° for the remainder with random-ish phase.
Stage 7 — T=248 to 272 "What was underneath": rain stops; fog thins over the exposed rectangle from center outward (a mask wipe) revealing pale granite; the 1861 inscription fades up as legibility rather than opacity: implement via a "weathered→clear" pass where lettering goes from wall-matching grey to slightly crisper edges with inner shadow contrast; specifically reveal in reading order over 20 s, top line first, so the eye is led down to the hand-scratched line at T=268 and the tally cluster at T=271. Then stop aging: no further growth after T=272 (4:32); only ambience continues.

Hmm total 4:32 — good, under 5 min. But also need final copy visible; let me add one small line that appears at the very end at bottom-center replacing the conservation record? e.g., weathering index reaches "100" and label reads "EXPOSURE END". Meh. Instead: after T=272 nothing new; keep it quiet for 6 s so visitor can read, then... a gentle looping ambient. Also maybe add: at T=285 (4:45) the fog rolls fully in and dims everything slightly — final "shutter" feel? Then no more changes. Ok: state that after 4:35 the scene is static except ambience; optionally one gull lands on the plaque's top edge at ~5:00... must be within 5 minutes → put gull at T=278 (4:38): a distant bird crosses at load+~T=60 as an ambient event, and another lands? I'll put a single gull crossing high at T=118 for ambience. Keep it simple; mention "no new events after 4:35".

Now the granite tablet (1861) copy — final word-for-word text:

Line 1: "ERECTED BY PUBLIC SUBSCRIPTION"
Line 2: "ANNO DOMINI 1861" — maybe combined: 
Design as centered inscription, incised 3 mm deep, letterforms Trajan-ish (use a serif with small caps; web font for carved Roman capitals — good options: "Cormorant Garamond", "EB Garamond" (has SC?), "Spectral", or Google's "Marcellus" (Trajan-like), "Cinzel" (Roman capitals, perfect for stone inscription). Cinzel is ideal for the 1861 carving. For the bronze plaque, a more utilitarian late-19th/20th century foundry look: use "Bitter"? Or classic engraved plaques often used Roman caps too — differentiate via letter-spacing and weight. Let's specify:
- 1861 granite inscription + hand-scratched line: **Cinzel** (weights 400–700), wide letterspacing; the hand-scratched line uses Cinzel Decorative? no—hand scratching should look uneven: specify "Caveat"? too casual. Better: use a font for scratched text like **"Herr Von Muellerhoff"**? Hmm. Options on Google Fonts with engraved/hand feel: "Amatic SC" (tall thin, chalky), "Special Elite" (typewriter, distressed — good for stencil/labels!), "Cutive Mono", "IM Fell English" (old print). For a scratched-by-hand stone line, I'd use **"Rye"**? no. I'll specify: hand-scratched lines in **Amatic SC** at large size with slight per-letter rotation/jitter — reads as hurried chiselling, uneven baselines. Hmm Amatic is quite "chalk board". Alternative "Josefin Sans" no. Let's go **"Special Elite"** for stencil/conservation chrome + the iron warning sign (it's a painted/stencilled look), and for the scratched line use **Cinzel** but with random per-letter offsets, mixed letter widths via slight scaleX variation and uneven depth — actually simplest convincing: keep Cinzel for the scratched line too but *smaller*, with each glyph randomly offset ±2px vertically/±1.5° rotation and irregular stroke... Since it's chiseled by a non-professional, using the same Roman capitals with jitter is historically plausible (keepers carved capitals). Good — use Cinzel + jitter. And add one more font for the Trust/enamel sign: **"Oswald"**? For enamel museum sign mid-century look maybe "Fjalla One"? Let's use **Special Elite** for stencil chrome/iron notice, and for the enamel sign use **Cinzel**? Hmm — enamel signs of that era used bold sans. Use **"Archivo Black"**? Not necessary; I'll allow 3 fonts total: Cinzel (all stone/bronze inscriptional type), Special Elite (stencilled conservation record + iron danger sign), and EB Garamond? Let's cut to two plus one: **Cormorant Garamond** italic for a single line of Trust voice if any. Do I need Trust voice text? Maybe not; the piece is stronger pure-in-world. I'll allow Cormorant Garamond only if needed — say no. Two fonts, tight.

Wait: does anything else on page use body copy? The conservation record (Special Elite), plaque/tablet/enamel/iron signs (Cinzel + Special Elite). Good, two web fonts.

Full text inventory (word for word):

A) Bronze plaque (1974), raised bronze capitals on black-waxed field, 780×460 centered:
- Top rule line? Design: border groove inset 22px with a small beaded inner line.
- Header: "CAPE VERITY LIGHT" (Cinzel 700, ~54px, letter-spacing .12em)
- Sub-header: "GRANITE TOWER · FIRST LIT 1861 · AUTOMATED 1974" (~17px, ls .18em)
- Body (3 short paragraphs, centered, Cinzel 400 ~15.5px, line-height 2):
 "UNDER ONE HUNDRED AND THIRTEEN YEARS OF HAND KEEPING THIS STATION IS CLOSED."
 "THE LANTERN IS NOW TENDED BY MACHINE ALONE AND THE KEEPER'S HOUSE STANDS EMPTY ABOVE THE SEA."
 "WE WHO SERVED HERE ASK ONLY THAT IT BE REMEMBERED WITH KINDNESS."  — hmm, on a 1974 official plaque this emotional line is odd. Maybe put the sentimental line as the *hand-scratched* one and keep 1974 dry/administrative. Yes! Contrast: institution dry; human underneath. So body:
 P1: "THIS STATION WAS ESTABLISHED IN THE YEAR 1861 AND VACATED ON THE 30TH DAY OF APRIL 1974."
 P2: "THE LIGHT IS NOW TENDED BY MACHINERY WITHOUT HUMAN HAND. THE KEEPERS' HOUSES ARE LEASED TO THE VERITY LIGHT TRUST."
- Divider groove (60% width) at ~62% height, below which the shallow etched band:
 "VERITY LIGHT TRUST · REGISTERED SCOTTISH CHARITY SC040218"
 "OPEN TO VISITORS APRIL TO SEPTEMBER · LECTURES THURSDAY 3PM · ADMISSION £6"
 "ENQUIRIES 01857 553 118 · RECORDS@VERITYLIGHT.ORG"
- Bottom-left foundry mark small: "CAST BY H. & J. BRANNIGAN, GLASGOW" ; bottom-right: "No. 47 OF 60"

B) Granite tablet revealed (incised, Cinzel):
 "ERECTED BY PUBLIC SUBSCRIPTION IN THE TWENTY-FOURTH YEAR OF QUEEN VICTORIA"
 "ANNO DOMINI 1861"
 rule with a small carved rosette/diamond
 "TO THE GLORY OF GOD AND FOR THE SAFETY OF ALL WHO PASS THESE WATERS"
 Keepers list (two columns, smaller):
 left col: "THOMAS MARLOW FIRST KEEPER / JOANNA MARLOW / ALEXANDER DOUGLAS / ELIAS FENWICK / ROBERT STORRAR"
 right col: "MARGARET BONE / JEMIMA TULLOCH / WILLIAM SANDISON / HANNAH McKECKNIE / ANDREW LEASK"
 Hmm 113 years of keepers — five each is fine. Note: include a wife's name and maybe one woman alone (widow keeper) — "MARGARET BONE" ok, or "ISABELLA SANDISON (KEEPER'S WIDOW)". Nice historical texture: women kept lights as widows. Let me put in right column last line: "ISABELLA SANDISON KEEPER 1869–1874"? Overlaps 1974. Fine to have years per keeper — adds authenticity but a lot of type; keep names only, plus one with dates.
 Hand-scratched lines (lower-left area, jittered):
 "I HAVE NOT MISSED A NIGHT"
 and below-right smaller: "J.M." with a tiny heart? Let's do "J.M. 1874". Hmm whose? Joanna Marlow scratching that her husband never missed a night — or Thomas claiming it. Make it: the scratched line signed "T.M." Consistency: if Thomas wrote "I have not missed a night", sign "T.M." Good. And then tally marks near it (his count of nights) in lower-right corner region... but plaque covers lower-left; put tallies lower-RIGHT so visible. Ok.
 Also add faint earlier graffito? no, enough.

C) Enamel sign (bottom-left, 300×104, rotated −1.5°), white enamel on black ground, Cinzel-ish: 
 "CAPE VERITY LIGHT" / "OPEN TO VISITORS APRIL–SEPTEMBER" — with a chipped corner. Text will spall off over time; by end only "CAPE VER_______ LIGHT" partially missing → shows loss of access info. Good beat.

D) Iron warning notice (right, 200×260, rotated +2°), painted black with white stencilled Special Elite:
 "DANGER" / "LOOSE MASONRY ABOVE" / "KEEP TO THE INNER PATH" / "VERITY LIGHT TRUST" — rusts through with a hole by T=205 that swallows the word "INNER".

E) Conservation record chrome (bottom center, Special Elite 11px, ls .2em, color #97A0A8 @ 55%):
 left: "CONSERVATION RECORD · OBJECT 014" ; right of it live: "EXPOSURE 03:12 · WEATHERING INDEX 62 / 100". Also small controls at bottom-right: "SOUND OFF", "BEGIN AGAIN". And top-left tiny stencil? Add top-left "CAPE VERITY LIGHT · NORTH FACE AT THE TOWER BASE" as a location caption in Special Elite 12px — helps orient. Ok that's page chrome consistent with conservation-record framing.

Palette (hex):
- Sky/mist: #2A3947, #566D7E, #8FA3AE (fog), highlight #C7D3D8
- Wet granite base: #6B6862; dry pale exposed granite: #8E8A80; weathered dark rind: #4A4944; damp streaks #3B3F41; 
- Lichen/moss: #7E8C52, #59663A, #A3AE6B (pale lichen), moss deep #3F4B2E
- Bronze: bright face #B08D57, mid #8A6A3C, dull #6B5637; verdigris #4C8578 / #7FB1A3; rust #8C4A22 / #B9682F
- Wax black infill: #17181A with sheen #2E3033; peeled metal under flakes #C6A266
- Enamel: ground #101215, white #EDEAE0, chip showing #4A3B33 (rust under)
- Type chrome grey: #97A0A8
- Vignette/near-black: #0B0E11

Typography summary: Cinzel 400/600/700 (+ small caps via letterspacing), Special Elite 400. Both Google Fonts CDN. Fallback serif / monospace.

Interaction details for cleaning mechanic: implement as a canvas overlay masked to plaque rect, with the "dirt" drawn in canvas (salt film + rust blooms) so erasing is trivial; regrowth redraws that region at increasing alpha over 9 s. Also on drag, a faint audio-free shimmer? no.

Detail list ("small things that make it feel finished"):
- Water bead drip from plaque bottom edge every ~7 s with expanding ripple stain on granite below.
- Fog band drifts left→right at variable speed; two speeds (near slow big band, far thin).
- Grain/photographic noise overlay 3% opacity animated in 4-frame steps? Static SVG turbulence better for perf; add a very subtle "living" grain by shifting the noise background-position every 250 ms at 1.5% opacity — optional.
- Vignette + slight lens falloff darkening corners (#0B0E11).
- Gull silhouette crosses top-right at T≈118 (3 s), wings static two-beat flap via CSS transform on a tiny SVG path... keep as simple 2-frame morph? Simplify: a small dark "M" shape scaling across; acceptable.
- The wall's mortar joints host lichen first — implies the plaque is built of courses with visible joints every ~110 px, and later moss creeps along those joints toward the inscription.
- Bolt scars: four hex-head bolts, each with rust bleed streak that lengthens over time (scaleY on a gradient path) — the lower-left one longest.
- After the fall: exposed granite is *paler* than surrounding weathered stone with a crisp 2 mm shadow line where plaque sat; four rust-ringed bolt holes and old drilled marks; plus a rectangle of un-faded paint? Include "the granite inside the plaque's footprint is distinctly paler, with rain washed clean, and outside it a darker rind runs along the top edge" — good.
- The hanging plaque: its inner face? We only see front; but if it swings out 26°, an observer would see slightly of its edge/thickness (bevel side) plus shadow cast on tablet that grows/softens with light change. Specify a soft drop shadow behind the swung plaque, offset ~14px down-right, blur 18px, opacity ramps from .35 to .5 as it separates.
- Cursor: over plaque = custom 36 px chamois circle; elsewhere default; over controls = pointer with underline glow.
- prefers-reduced-motion: skip shake and swing (cross-fade instead), keep all color/mask aging, no rain motion? Keep simple note.
- Restart control resets timeline to T=0 cleanly (reseed RNG same seed so identical).

Also specify determinism: seeded PRNG with fixed seed 20251974 for all blob/crack placement.

Performance guidance: single SVG + one canvas layer; cap animation with requestAnimationFrame driven by one master clock T; compute stage progress from T (no many tweens); use CSS custom properties updated ~4×/s for global tints, and mask element attribute updates throttled to 10/s. Keep under some complexity note — I should include brief implementation-direction lines since developers build it (but not code).

Word count target 800–1500. Let me write the spec with sections: Concept; Mood & palette; Typography; Scene composition (with a table of positions); Content copy verbatim; Timeline/aging script (staged, timestamps); Interactions; Details that make it finished; Requirements check (only one requirement here—aging within minutes, page's own content). Let me include "How the brief is met" briefly.

Let me also give exact geometry numbers:
Viewport 1440×900, composition scaled to fit, centered.
- Wall background full bleed; mortar courses horizontal every 108 px starting y=24, vertical joints staggered.
- Granite tablet (recessed panel): x=352..1088 (w=736), y=138..598 (h=460). Hmm I earlier said 780×460; use w=760: x=340..1100, y=140..600. Center x = 720 ✓.
- Bronze plaque overlay: same footprint as tablet but slightly smaller? Real plaques are bolted onto the stone; make bronze exactly cover tablet: x=340..1100, y=140..600 (760×460), border groove inset 20 px.
- Bolts at (378,178), (1062,178), (378,562), (1062,562). Lower-left bolt = primary failure? I said top-right shears last and bottom corrodes. Fine: bolts 3 & 4 (bottom) seize; the plaque hangs by bolt 1 (top-left, x=378) — so swinging pivot at upper-left → plaque rotates clockwise (positive angle) about that point and swings out/down-right. Rotating about top-left with the body going down means it ends lower and to the right... rotating clockwise moves the bottom edge left-ish? Let's compute: pivot at (378,178). Plaque extends right 720 and down 420. Rotate by +θ (clockwise in screen coords) → a point at (right, down) offset rotates... For clockwise rotation, points to the right of pivot go downward; points below pivot go leftward. Net: plaque body swings down-right overall? The far corner (1062,562) is at offset (684,384), distance 785, angle 29.3° below horizontal. Rotating clockwise by 26° → new angle 55.3° below horizontal → new position pivot + 785*(cos55.3, sin55.3) = (378+447, 178+645) = (825, 823). That's off the tablet bottom (tablet ends at y=600) and near viewport bottom-right — plaque would hang diagonally across the lower right, covering a lot. Too much occlusion; also it'd extend to y=823 which is fine within 900 but covers center-bottom.

Maybe better: pivot = top-RIGHT bolt (1062,178), rotate counter-clockwise (negative θ) so the plaque swings down-left... symmetric problem mirrored. Hmm. Realistically a corroded fixing at one corner means the plaque pivots about the *intact* bolts — with two bottom bolts intact and both top ones gone, it hangs like a curtain, tilting slightly forward/outward: we'd see mostly a perspective foreshortening rather than rotation in-plane. That's actually nicer visually and more physical: keep bolt positions but rotate the plaque about its horizontal axis (top edge tipping outward), producing a trapezoid perspective — bottom edge appears wider/lower, top edge recedes; plus overall translate down-right by ~18 px and rotate −3° in plane, with shadow separating. And moss/rust at remaining bolts. But then it covers the whole tablet still → no reveal! 

So for the reveal I need significant displacement. Options:
(a) Plaque falls entirely out of frame (drops to bottom edge of screen, lying at an angle against the "ground"/bottom margin). That reveals everything and leaves a decaying object in the composition's lower area — great composition actually: revealed tablet upper 2/3; fallen bronze plaque resting tilted at bottom, still rusting/mossy, partially cropped by viewport bottom. And its own decay continues visibly (rust flakes into the moss below). This is cleanest. Physical story: both top bolts shear in a gust; plaque drops ~300px and lands leaning against the wall base / on a ledge, tilted −14°, with a small dust puff + subtle shake at impact (T=240), then sways/settles.
   Then layout: tablet center y 140..600; fallen plaque occupies roughly x=300..1080, y=630..900 (cropped). But I also planned enamel sign bottom-left and iron notice right — those would collide with the fallen plaque. Move them: enamel sign to left margin at (96, 250) size 300×104 rotated −1.5°; iron notice right margin at (1180, 250)? Hmm both flanking upper area is fine and leaves bottom band for the fallen plaque. But then during 0–4 min, two side signs + central plaque = balanced triptych. Then after fall: fallen bronze lands in lower band, cropped by bottom edge — good, doesn't hide anything essential; conservation record chrome sits at very bottom center over/behind it? Put chrome bottom-left (96, 856) and controls bottom-right. Fallen plaque occupies center-bottom. Works.

   Where do tallies sit then: tablet lower-right corner region visible ✓. Scratched line lower-left of tablet — also visible since plaque is gone entirely ✓. Good.
(b) Keep hanging — rejected for occlusion.

Go with (a). Also after fall, the granite inside footprint pale; fallen bronze at bottom continues to rust and gather moss (its own final beat: by 4:35 a fringe of moss along its top edge and rain rings around it). Nice symmetry: the fallen thing keeps aging in the foreground while the truth stands revealed behind.

Hmm wait — one concern: if the plaque drops out of the way at 4:00, does the visitor feel the "aging" was on the wrong object? I think it's a strong act-two reveal and the copy makes it meaningful (the institution removed; the record remains). Also the fallen plaque is still aging. Good.

Add foreshadowing so the drop isn't random: at T=170 a hairline crack; at T=214 bottom-right bolt head lifts slightly & rust crumbles; at T=236 both top bolts show rotating slack (a small ring of dark shadow around each) then shear.

Let me finalize timeline numbers (T in seconds):
- 0:00–0:08 fade-in from black (#0B0E11) with fog; chrome types in at 0.6s letter by letter? Keep simple: fade up + counter starts.
- 0:08 salt film global opacity 0→0.12 over 40 s (to T=48). Lichen specks appear at T=14, 20, 27 on wall joints & plaque top ledge; each grows from r=0 to full over 90–160 s.
- Wax infill hairline cracks: first at T=35 in "CAPE" (letter C), 1 per ~6 s until 14 cracks by T=125.
- Verdigris bloom: appears at each bolt from T=42, radius growing to ~46px by T=170; drip streaks under top bolts grow scaleY 0→1 over T=50..200 (color #4C8578 alpha .5).
- Shallow band decay: highlight bevel loss T=45..90 (letters lose the light edge → look flat/etched); dark core alpha 1→0 by T=150 with slight per-character stagger left-to-right; complete ghost by T=170. Phone number effectively unreadable ~T=120.
- Enamel sign spall: chips at T=96, 118, 133, 149, 165... total 11 glyphs damaged by T=210; "VISITORS" loses V,I,S by T=190 → reads "CAPE VERITY LIGHT / OPEN T___SIT__".
- Drip cycle: starts T=88, every 7.4 s ± jitter; each drop darkens granite below for 3.2 s and leaves a faint tide stain that accumulates (max alpha .1).
- Rust freckles on iron notice from T=110; a hole forms through the letter "I" of INNER at T=205 (grow to 9px over 6 s), second hole through "N" T=238.
- Rain: begins T=150, ramps opacity/数量 to full by T=175, ends abruptly T=246 (2 s fade). ~110 drops in flight, angle −12°, canvas.
- Wax flakes lift: 14 flake elements from T=158 staggered over 30 s; 9 of them detach and fall at T≈185–215 with slight spin (fade out below).
- Foundry mark & "No. 47 OF 60" lost under rust by T=192.
- Crack in bronze: from lower-left bolt, grows T=170→T=232 over three branches; total length reaches top edge? Keep it a 210px branching hairline with the last branch appearing at T=230 near the header baseline — makes people wince. 
- Gull crossing: T=118, 4 s duration, upper right to left, small (26px), opacity .5.
- Counter: exposure mm:ss real elapsed; weathering index = eased curve 0→97 by T=272 reaching "100" at T=284? Let's have it hit 100 exactly when aging stops (T=272) and label changes to "STABLE" — nice closure: "WEATHERING INDEX 100 / 100 · RECORD CLOSED". Good final line, appears at T=276 with a 400 ms fade.
- Failure sequence: gust at T=232 (fog accelerates ×2 for 5 s; slight shake), bolt slack rings appear T=234, shear at T=238 (bolt heads spin off, fall, one bounce), plaque detaches T=238, falls 0.9 s with ease-in (gravity), impact at T≈239.1: viewport shake 3px for 250 ms; dust puff (radial gradient burst, 700 ms); then settles with tilt −14° and two small damped oscillations over 1.6 s (ambient sway ±0.3° afterwards).
- Reveal: from T=241 to T=268 the pale granite + inscription become legible in reading order via a soft wipe mask descending top→bottom, plus overall contrast increase; hand-scratched line resolves at T≈265, tally cluster at T≈270.
- 272 (4:32): all growth stops; rain gone; fog thins to steady drift; counter reads "RECORD CLOSED". Ambience continues: slow fog, drip, sway of fallen plaque, grain.

Also mention that the aging is monotonic — no reversal — except visitor's wiping which regrows (thematic).

Enamel sign text final: "CAPE VERITY LIGHT" / "OPEN TO VISITORS APRIL–SEPTEMBER". Fine.

Iron notice final:
"DANGER"
"LOOSE MASONRY ABOVE"
"KEEP TO THE INNER PATH"
"VERITY LIGHT TRUST"

Location caption top-left: "CAPE VERITY LIGHT — NORTH FACE, FOOT OF TOWER · GRANITE, BRONZE, ENAMEL, WROUGHT IRON". And conservation record bottom-left: "CONSERVATION RECORD 014 · EXPOSURE 00:00 · WEATHERING INDEX 0/100". Controls bottom-right: "SOUND OFF" / "BEGIN AGAIN".

Word count: I'll aim ~1350. Write it now, organized with headers and a timing table. Be concrete about sizes/positions/colors. Avoid code.

One more consideration: the brief says "the longer a visitor stays, the older the page gets" — my design does exactly that on load (no need for revisit persistence). Could add optional localStorage memory ("this record has been here before")? Not needed; but maybe mention restart reseeds. Skip persistence to keep scope tight — actually one nice touch: if reopened, show nothing different. Fine, skip.

Write the spec.