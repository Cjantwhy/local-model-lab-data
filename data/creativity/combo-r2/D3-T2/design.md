# PLOT NO. 7 — an interactive grove

## Concept

A single circular plot of soil, floating like a specimen in soft void — a diorama you are invited to plant. The field begins genuinely empty: no tree, no bench, just wind-combed dirt and light. Every click sows a seed; the seed lands, and a tree crawls out of the ground in real time, branch by branch, tip glowing faintly, leaves popping open at the end.

The surprise has three layers:

1. **Each season has its own hour.** Spring is first light with low mist. Summer is high gold with hard short shadows. Autumn is a long amber afternoon. Winter is blue hour — cold, overcast, snow falling, the grove stripped to skeleton with snow settled on upward-facing limbs. Switching seasons re-lights the whole scene, not just the palette.
2. **The grove becomes an instrument.** Each sowing plays one soft synthesized note (WebAudio, no files) from a pentatonic set; the pitch is derived from that tree's seed and habit. Plant eight trees and you have quietly composed a chord.
3. **The soil remembers.** Every planting point leaves a permanent darker ring. When snow arrives it never fully covers those rings, so winter maps the history of what you planted.

## Mood, palette, typography

Style: editorial-botanical realism, slightly stylized — soft shadows, matte materials, no gloss, generous negative space, HUD like a field notebook.

Base UI ink and paper (constant across seasons):
- Ink `#14181A`, hairline `rgba(20,24,26,0.12)`
- Paper card `rgba(247,243,234,0.88)`, no blur heavier than 8px

Per-season palettes (sky = two-stop vertical gradient rendered as CSS layers behind a transparent canvas; ground/fog/light also lerp):

| | Sky top → horizon | Ground grass | Soil | Fog color / density | Key light color & intensity |
|---|---|---|---|---|---|
| Spring | `#CFE3D6` → `#F3EDE0` | `#7C8A54` | `#4A3B2F` | `#DFEBDD` / 0.022 | `#FFF3DC` / 1.9, elevation 22° |
| Summer | `#6FA6C4` → `#F1E2B8` | `#3F6B32` | `#574434` | `#CFE0DA` / 0.010 | `#FFEFC4` / 2.6, elevation 68° |
| Autumn | `#6D5B8E` → `#F0A25C` | `#8A7345` | `#4E3A2A` | `#E3BE93` / 0.028 | `#FFCE8A` / 2.1, elevation 16° |
| Winter | `#1E2A3D` → `#7C93A8` | `#E7EDF1` (snow) | `#5B5348` | `#B8C6CE` / 0.038 | `#DCE7F2` / 1.2, elevation 9°, ambient raised, shadows long and faint |

Foliage sets: spring leaves `#A8CC6E` + blossoms `#F4C7D4`; summer `#4E7B33`–`#2F5626`; autumn mix of `#D97B2B`, `#C24B2A`, `#E0A93B`, `#8E3B22`; winter none (blossoming conifer keeps a desaturated `#3C5340`). Bark base range `#6B5847` to `#3F362E`, roughness 0.8–0.95.

Typography: **Fraunces** (display, weights 400/700, italic for the subtitle) and **IBM Plex Mono** (400/500) for HUD labels and readouts. Google Fonts via CDN. All-caps mono at 11px with `0.14em` letter-spacing for labels; Fraunces at 30px for the title.

## Scene composition (1440×900 canvas, full viewport)

**Camera & controls.** Perspective 42° FOV, OrbitControls with damping 0.06. Start position `(0, 7.5, 20)` easing to `(0, 5.2, 13.5)` over the first 2.6 s (ease-out cubic) as the field fades up from black. Clamp polar angle 28°–78°, distance 8–26 m, target locked near origin with ±3 m pan range disabled (no panning — orbit and zoom only). Idle >6 s after a click resumes an ultra-slow auto-orbit (0.02 rad/s) until the next input.

**The plot.** A disc of radius 14 m: `CircleGeometry(14, 96)` subdivided via displacement in code — vertex Y from summed sine noise, amplitude ±0.35 m, flattened to 0 within 2 m of center so plantings read cleanly. Extruded rim: a second cylinder skirt (radius 14, height 1.1) in dark soil `#3A2E25` closing the bottom into a floating slab; bevel edge slightly irregular. Ground material is `MeshStandardMaterial`, vertex-color tinted for patchiness, roughness 0.95.

**Scatter.** One InstancedMesh of grass tufts (600 instances, thin two-blade cones) placed by rejection sampling avoiding the rim 1 m; another of stones (48 instances, `DodecahedronGeometry(0.12–0.3)`). Tuft color follows season palette with ±8% value jitter; grass scale shrinks to 60% in winter under a snow fade-in.

**Sky & light.** Renderer with `alpha: true`; two stacked fixed full-screen gradient divs cross-faded for the sky. One DirectionalLight casting shadows (`PCFSoftShadowMap`, 2048 map, ortho box ±18 m), plus HemisphereLight (sky/ground colors from the season row) and a small fill PointLight near camera in winter only. Fog is `THREE.Fog` with the listed color/density. A soft disc mesh (radius 1.1, additive, opacity 0.35) sits at the light's azimuth as sun/moon bloom, low on the horizon in spring/autumn/winter.

**HUD placement.** Title block anchored top-left at (40, 32). Season rail as a vertical column right edge, centered vertically, four rows of chip + sub-label, x = 1440−64, row height 78 px. Specimen plaque bottom-right at (1440−40, 900−40), width 250 px. Counter line directly under the title. Hint line centered at y = 900−52. Buttons "CLEAR THE FIELD" and "SOUND ON" stacked bottom-left at (40, 900−96).

## The tree generator (no two alike)

Per planting: `seed = floor(random()*1e9)` → mulberry32 PRNG drives everything below. Nothing is hand-authored; there are no tree assets.

- **Habit**, weighted random: VASE 40%, CONICAL 25%, CASCADE 20%, TWISTED MULTI-STEM 15%.
- **Skeleton**: trunk height `H` = vase 3.4–5.6 m, conical 4.5–7.0 m, cascade 2.8–4.2 m, twisted 2.2–3.6 m × 2–4 stems splayed 12–26°. Recursion depth `D = 5 + floor(rand*3)`.
- **Branching**: at each node emit 2 children (60%) or 3 (40%); tilt from parent axis 18°–42°, azimuth spaced by golden angle 137.5° × index plus ±12° jitter; length = parent × 0.68–0.82; radius = parent × 0.62–0.74, with a global taper curve so tips are hairline. Stop when length < 0.18 m or depth = D. Cascade habit biases child direction downward after depth 3 (gravity term −0.5). Twist adds ±30% azimuth noise and occasional 90° kinks.
- **Curvature**: every limb is a quadratic Bézier with its control point offset randomly perpendicular by 6–14% of its length; sampled to 5 points, so branches bend instead of looking like stacked sticks.
- **Foliage**: at the last two depths, attach 3–9 leaves on short petioles — flat quads or icosahedral "clusters" (0.10–0.22 m), random orientation, size jitter ±25%. Conical habit instead grows needle cones and keeps them in winter.
- **Budget & uniqueness**: 40–90 limbs per tree; max 40 trees standing (oldest is retracted before a new one starts). Because seed drives H, D, angles, counts, curvature, bark tint and note pitch, two plantings essentially never match — and the readout prints each seed so visitors can compare.

## Growth you actually watch

A planting plays out on this timeline (times from click):

| t | Event |
|---|---|
| 0–260 ms | Seed capsule falls from 3.2 m, ease-in; 8-point dust puff scales up and fades over 400 ms; soft soil ring appears (permanent decal) |
| 260–380 ms | Sprout tip breaks surface: a single tapered spike, 0.15 m |
| 380 ms → maturity | Skeleton reveals in BFS order. Each limb extends over `0.9 × length / H` seconds with ease-out; children begin at 70% of their parent's completion so growth reads as continuous crawling, not stepping. A tiny emissive spark (additive sphere, radius 0.06) rides the active tips and dies with them |
| maturity −35% → maturity +12% | Leafing: instances pop from scale 0 to 1 with a slight elastic overshoot, staggered outward from trunk base over ~900 ms; blossom/needle variant per habit |
| continuous | Group sway around the root: amplitude 0.01–0.035 rad (scaled by tree height), period 3.4–6 s, per-tree phase. Autumn gusts every ~9 s add a decaying wind burst of ±0.05 rad traveling across the grove left to right over 700 ms |

Maturity takes **4.5–7 s** depending on `H`. Implementation note for the developer: keep a lightweight pivot/skeleton graph; while growing, rebuild that tree's merged limb BufferGeometry at ≤20 Hz and freeze it into static geometry at maturity (sway afterwards is group-matrix only). Leaves are one preallocated InstancedMesh per tree. Snow uses a shader chunk on the bark material mixing toward `#EDF2F5` by world-normal Y × a `snowAmount` uniform, so winter accumulation appears to settle rather than recolor the whole tree.

## Seasons — what changes

Chips (click or keys **1–4**) trigger one 1.6 s transition in which everything moves together: sky gradient cross-fade, fog color/density lerp, light color/intensity/elevation and shadow direction arc to their new pose, ground and grass colors lerp, tuft scale shrinks in winter.

Simultaneously the grove responds with a **center-out ripple** (stagger 0.8 s total by distance from origin): leaf instance colors lerp over 900 ms and counts change by per-instance fade/shrink. Spring: blossoms pop across all trees over 1.2 s plus drifting petals (≤80 quads). Autumn: leaves detach in a gust burst, tumble with rotation, settle, then fade; continuous emission ~6/s while autumn persists. Winter: all deciduous leaves shed at once and blow off-screen, `snowAmount` ramps 0→1 over 800 ms, snowfall particle field (400 flakes, drifting sine sway) fades in, ground lightens.

## Interaction inventory

- **Hover**: cursor becomes a fine crosshair; a ghost ring (radius 0.55 m, opacity pulsing on a 1.6 s loop) tracks the pointer's ground projection and snaps inside the rim margin.
- **Click** on the field: sow as above. Audio note initializes only after this first gesture.
- **Drag / scroll**: orbit and dolly, per clamp rules.
- **Keys 1–4**: seasons. **C**: clear the field — every tree retracts in reverse growth order over 1.2 s total while snow/wind continue; scars fade with them.
- **Idle >10 s with zero trees**: a shimmering ring appears at center and the subtitle swaps to "The field is still empty."

## Visible copy (word for word)

Top-left: `PLOT NO. 7` / *An empty field, and whatever you put in it.*
Counter under it: `0 trees · plot 28 m across`
Hint: `Click the ground to sow a tree · Drag to orbit · Scroll to move closer`
Season rail label: `SEASON`; rows: `SPRING — first light`, `SUMMER — high gold`, `AUTUMN — long amber`, `WINTER — blue hour`
Buttons: `CLEAR THE FIELD`, `SOUND ON` / `SOUND OFF`
Plaque, empty state: `NO SPECIMEN YET` / `Sow one and it will tell you what it is.`
Plaque, after planting (mono, labels then values):
```
SPECIMEN 04
QUERCUS NOCTURNA "the quiet keeper"
HABIT   vase
LIMBS   68
HEIGHT  5.8 m
SOWN    spring, first light
SEED    8C1A
```
Genera list `QUERCUS, SALIX, FAGUS, ALNUS, CARPINUS, PLATANUS`; epithets `MINIMA, VAGANS, OBLIQUA, FEROX, PENDULA, RIGIDA, NOCTURNA`; nicknames `the patient one, small storm, lantern, held breath, long afternoon, the quiet keeper, umbrella for no one`.

## Finishing details

Shadow acne avoided by bias tuned per season (winter needs a softer normal bias); fog hides the slab edge so the plot feels infinite-adjacent; grass tufts near a trunk darken slightly; the newest sapling gets a 2 s hairline leader line and its seed tag in Fraunces italic that fades out; the tallest-tree figure in the counter animates by count-up over 400 ms; a barely-visible vignette (radial gradient, 6% opacity) anchors the composition. Everything above resolves within seconds of interaction — nothing loops endlessly toward a climax, so the piece can sit for five minutes without ever feeling unfinished.

## Requirement coverage

Interactive Three.js scene on empty ground with click-to-grow: plot disc + sowing timeline. Procedurally unique trees: seeded generator across four habits, 40–90 limbs each, printed seed. Visible growth: staged BFS reveal over 4.5–7 s with glowing tips and staggered leafing. Season switching affecting trees *and* environment: light/fog/sky/ground/grass plus color, count, shedding, blossoming, snow accumulation. Style: floating soil specimen rendered as a botanical field notebook.
