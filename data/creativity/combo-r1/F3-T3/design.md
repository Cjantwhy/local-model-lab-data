# "THE AGE OF THIS PAGE" — Design Spec

## 1. Concept

A single archival sheet, hanging in a dark room, decaying in real time while you look at it. Nothing on the page is animated for decoration: every change is a consequence of *elapsed viewing time*. The visitor is not watching an illustration of aging; they are watching **this** object get older because they are here.

Three ideas carry the piece:

1. **Decay is honest and non-linear.** Grain and yellowing appear first (subtle, easy to miss), stains and cracks mid-way, tears last. At 0:20 most visitors will wonder whether anything is happening — then notice everything at once.
2. **Restoration is a lie.** A "RESTORE" button bleaches the page back toward fresh over four seconds — but each click leaves one permanent coffee ring forever, and after three clicks the button refuses to work: *the fibre will not take it again.* You can improve appearance; you cannot undo time.
3. **The last act reveals the visitor.** At 4:00 three fragments lift off the sheet and fall onto the wall behind it. Underneath the largest, faint pencil handwriting written on that wall — there all along — reads: *"you were here for every minute of it."* The page aged because you spent time; that's what it kept.

The room also darkens as the page ages (#241F1A → #0E0C0B), so a warm lamp-glow following the cursor becomes increasingly important — and increasingly moving.

## 2. Mood, Palette, Type

Mood: an archives reading room at dusk. Quiet, tactile, slightly melancholy, never kitsch. No sound.

| Role | Fresh (p=0) | p=.25 | p=.5 | p=.75 | Brittle (p=1) |
|---|---|---|---|---|---|
| Paper | `#FDFBF6` | `#FAF3E4` | `#F1E5CB` | `#E7D6B2` | `#DEC89E` |
| Browned edges (inset glow) | `rgba(120,86,40,.05)` | `.14` | `.28` | `.46` | `.62` (`#C6A16B`) |
| Print ink | `#14110F` | — | `#33291F` | — | `#584839` |
| Misregistration ghost | `rgba(200,69,47,0)` | `.08` | `.22` | `.36` | `.50` |
| Stamp red | `#C8452F` | — | — | — | `#A9705E`, opacity `.55` |
| Pencil blue-grey | `rgba(58,90,122,.0)` → grows to `.72`, drifting hue toward `#6F7C86` |
| Wall | `#241F1A` (p=0) → `#0E0C0B` (p=1) |

**Typography** (Google Fonts): **Playfair Display** 500 + Italic (headline), **Spectral** 300/400 (kicker, body, deck), **Courier Prime** 400 (labels, readout, accession slip — the voice of the institution), **Caveat** 400 (all pencil marginalia and the final reveal).

## 3. Composition

Window 1440×900, no scrolling (`overflow:hidden`). Wall fills viewport with a vignette: `radial-gradient(120% 90% at 50% 40%, wallColor, #000 130%)`, plus an inline SVG `feTurbulence` grain layer at opacity `.05`.

**Sheet:** 1320×792, centered (left/right 60px, top/bottom 54px), rotation `-0.25deg`, drifting to `+0.45deg` by p=1 via ± pointer parallax (±0.2deg). Box-shadow grows from `0 8px 24px rgba(0,0,0,.50)` to `0 22px 64px rgba(0,0,0,.72), inset 0 -30px 70px` of the browning colour. Text box inside sheet: x 56→1264 (width 1208), y 52→756.

- **Masthead row** y=52–74. Left, Spectral 11px, tracking `.22em`, uppercase: *THE INSTITUTE FOR ELAPSED TIME*. Right-aligned at x=1264, Courier Prime 11px: *SPECIMEN No. 1 · PAPER, INK, ATTENTION*.
- **Rule A** y=84, full width, ink-coloured hairline fading with p.
- **Headline** Playfair Display 500, 74px/1.0, x=56: line 1 *"This page is getting older"*, line 2 italic 400 *"while you read it."* with a 3px underline rule `#C8452F` that fades and shortens from 300→0 width across p .3–.9. Letter-spacing animates `.0em → .014em`.
- **Deck** Spectral 19px/1.5, x=56, y=314, max-width 660.
- **Two body columns** y=392–676: column A x=56 width 470; column B x=582 width 470 (gutter 56). Spectral 15.5px/1.62, justified with hyphens. Vertical hairline at x=1080, y=392→676.
- **Right rail** x=1104–1264 (see §4 copy for its three items), plus a rubber stamp: 132px double ring centred at (1184, 540), rotated `-11deg`.
- **Colophon row** y=690, Courier Prime 11px.
- **Rule B** y=712. **Footer band** y=728–752: left = live readout + age swatch; right = two text buttons ending at x=1264.

## 4. Visible copy (exact)

Masthead, headline, deck and rules as above. Body:

> **Col A** — Paper was never meant to be permanent. The first mills beat rags into pulp and called it a surface for the future, and the future arrived quietly, with acid in the sizing and sunlight in the window.
>
> A page does not age all at once. It yellows where the light reached first. It fades along the fold. It remembers the fingerprint of every hand that turned it — and keeps them, faintly, forever.

> **Col B** — Look at this sheet as a portrait of attention. Every minute you spend here is subtracted from its life and added to yours; we consider that a fair trade, and we have never found a better one.
>
> Ink is only soot suspended in something that was once alive. Given enough hours it will let go of the fibre and drift into the room you are sitting in. By the end there will be less page than weather.

Rail: pencil note A (Caveat 22px, `-1.5deg`) *"fibre turns brittle around year four."* · stamp text *ACCEPTED / FOR DECAY / ARCHIVE 1974* · accession slip on a slightly darker patch, Courier Prime 11px, two lines: *ACC. 1974/118* and *DO NOT FOLD*. Pencil note B beside the deck at x=740, y=332 (`-2deg`): *"seen this before, 1974."*

Colophon types out character-by-character between p=.28 and p=.36 with a blinking caret: *AGED FROM THE MOMENT THIS TAB OPENED · CLOSE IT AND YOU TAKE THE YEARS WITH YOU.*

Footer left: `AGE OF THIS PAGE — 00:00` (Courier Prime 13px, tabular figures) followed by a 8px swatch and the stage word. Footer right buttons: **RESTORE** and **HURRY IT ALONG**. Tooltips (`title`): on RESTORE — *"appearance only"*; after three uses the label becomes *RESTORE* with a struck-through style, tooltip reads *"the fibre will not take it again"*, and Caveat 18px appears beneath: *"the fibre will not take it again."*

Stage words by p: `.00 FRESH · .15 YELLOWING · .35 SUN-FADED · .60 BRITTLE · .85 FRAGMENTING · =1 COMPLETE`. Swatch hue travels `#7A9A6E → #C08A3E → #B2452F`. A small counter appears after the first restore, right of the stage word: *RESTORED ×n*.

## 5. Timeline (the aging itself)

Master progress `p = clamp(elapsed/240s, 0, 1)`; everything derives from `p` via interpolation — no separate keyframes. **HURRY IT ALONG** multiplies elapsed accrual ×6 until p=1, then disables and relabels *TOO LATE*.

Overlay layers (each with an appearance threshold so decay staggers):
- **Grain/fibre:** SVG turbulence + two `repeating-linear-gradient` fibre sets; opacity `.03 → .26`, fibre line opacity 0→.18 between p=.2–.7.
- **Foxing spots:** 40 seeded-random circles, each with its own threshold in p=.15–.80, fading in over 3s from `blur(6px)` alpha `.1` to `blur(1px)` alpha `.28`, colour `#A97C4F`, diameters 3–18px.
- **Cracks:** seven hand-authored jagged SVG polylines across the sheet, drawn with stroke-dashoffset between p=.45–.85; `#8A6B45` at alpha `.35`, width `.8`.
- **Coffee rings** (restore-only, permanent): 90–150px radial gradients, `rgba(107,74,34,.07)` fill with a darker rim.
- **Torn right edge:** from p=.88–1.0, fourteen triangular notches (`clip-path: polygon`) grow along the sheet's right edge to 6–26px deep in ten steps — erosion, not a clean tear.
- **Flutter:** constant `rotate ±` / `translateY` breathing on the sheet; amplitude scales `.1 → 1.0` with p (brittle paper trembles).

**At p = 1** (or immediately after hurrying to it): stage word becomes COMPLETE, readout appends * · YOU KEPT IT*, and over 2.6s three fragments detach in sequence at 700ms intervals — each lifts its drop-shadow, rotates up to `18deg`, falls ~300px with `cubic-bezier(.3,.05,.6,1)`, lands flat near the viewport's lower edge and rests there permanently. F1 is a 200×140 triangle from the sheet's bottom-right corner (reveals wall handwriting); F2 a 34×114 bite from the left margin at y=372–486; F3 a 150×60 chip from the top edge at x=380–530. Behind F1, on the wall: Caveat 30px `#E9D6A8` at alpha `.55`, `rotate -1deg`: *you were here for every minute of it.*

## 6. Interactions & finishing details

- **Cursor lamp:** a 640px radial glow (`rgba(255,236,200,.26)`, blend `soft-light`) follows the pointer with lerp .12, clipped to the sheet; its radius grows and intensity rises from p=.5 onward as the wall darkens. Off-sheet, it dims to nothing over 400ms.
- **Stamp hover:** wobbles `-13deg ↔ -9deg` over 500ms and releases a puff of six dust motes (small blurred circles rising 20px, fading in 1.2s).
- **Restore playback:** 4s; all interpolated values lerp back toward the p=0 column while grain retains 60% of current value — it looks cleaner, never new. Age readout keeps counting throughout.
- Nothing loops forever: after p=1 and all fragments landed, only the cursor lamp, breathing flutter and the live clock remain.

**Requirement mapping:** "a web page that ages" is satisfied literally (the DOM you are looking at physically deteriorates from #FDFBF6 to torn, foxed, brittle `#DEC89E`), temporally (240s full arc, well inside five minutes) and conceptually (aging measured in the visitor's attention; restoration offered and then refused).

**Build notes:** one root custom property `--p` plus a JS interpolation table drives all colour/opacity values; textures via inline SVG filters and gradients only — no external assets. All motion must respect `prefers-reduced-motion` by snapping decay to end-state changes every 30s with no flutter or falling animation.
