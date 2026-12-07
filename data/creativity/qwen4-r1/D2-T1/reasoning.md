Let me build a single HTML file with Three.js, orthographic camera, isometric view, OrbitControls restricted to azimuth rotation only (minPolarAngle = maxPolarAngle for horizontal rotation), zoom via ortho camera min/maxZoom.

Elements: wooden base slab, floor, two walls (back wall and left wall), sloped ceiling? Cutaway — no ceiling. Attic studio with slanted roof beams could be nice too but keep it simple: two walls, maybe a half-wall on one side for the attic feel. Actually "only floor and two walls" — follow that. Add window in back wall (cut hole using shape geometry or build wall from boxes around opening).

Desk: sloped top plane with legs, drawing board tilted ~20°, paper on it, pencil cup, desk lamp with arm and shade. Lamp click toggles day/night via raycaster. Lamp emits spotlight with shadows, plus a small point light. Sun: directional light through window casting shadows; animate sun direction? Keep static at nice angle, maybe make visible light shaft (cone mesh with additive transparent material).

Bookshelf against left wall with 30+ books of random heights/colors — generate boxes with seeded random for determinism.

Cat curled up on a rug: torus body segment + sphere head + ears cones + tail curve (tube along curve or several spheres). Sleeping "Z" maybe skip; add tiny Zzz sprites? Text must be English, fine. Could animate Z's floating up — subtle. Keep it simple with CSS-free canvas texture for Z? Can make a sprite via canvas text "z". Optional.

Window: frame boxes + sky plane behind window opening (color changes day/night). At night add stars in sky (small points on the sky plane, visible only at night), and moon maybe. Day sky gradient blue; night dark navy with stars. Use two planes or change material color with lerp transition.

Smooth toggle: animate light intensities over ~1s via lerp.

OrbitControls: enablePan=false, minPolarAngle=maxPolarAngle=Math.PI/2.5? Actually "limited to horizontal rotation" means polar locked; allow azimuth free or restricted so you can't see behind walls? Cutaway — better restrict azimuth range so cutaway faces camera. Restrict azimuth to like [-0.3, 1.9]? With ortho camera at isometric position, default azimuth around 45°. Allow ±some range, e.g., min -Math.PI*0.2, max Math.PI*0.7... Let's compute: walls at back (-z) and left (-x), cutaway faces +x/+z so camera in +x,+z quadrant. Azimuth measured from +z axis; allow azimuth between ~0.15π and 0.35π? Keep a comfortable range [-0.2, 0.9] rad... default iso: position (10,8,10), azimuth = atan2(x,z)=45°=0.785. Range from 20° to 70° i.e., 0.35 to 1.22 rad. Good.

Shadows: renderer.shadowMap.enabled, PCFSoft. Directional light shadow camera sized to scene. Spotlight from lamp casts shadows too — enable castShadow on spotlight.

Extra props: rug, small plant, jars of brushes on desk, wall art frames (simple), stacked books on floor, chair, string? Keep reasonable.

Sky through window: place plane behind opening; day color 0x87ceeb, night 0x0b1026 with star points and moon circle mesh fading in. Use opacity lerp for stars/moon group.

Sun shaft: additive cone from window to floor, opacity animated by mode. Nice touch.

Implementation details:

Base: thick wooden box e.g., 8 x 1.2 x 8 with wood color, on top of it floor plane/box thin (floorboards via multiple boxes with slight tone variation — nice). Walls height ~5 with back wall at z=-4 area... Let's set base size 9x9 centered at origin, base from y=-1.2 to 0. Floor boards thickness 0.12 on top: floor surface y=0. Walls: back wall along x axis at z = -4.3 (inner face z=-4.5+?), height 5, thickness 0.3. Left wall along z at x=-4.5... inner faces. Window in back wall: build wall from segments: below window, above window, left of, right of.

Window opening: center at x=1.2, y from 1.6 to 3.8, width 2.0 (x from 0.2 to 2.2). Wall spans x -4.5..4.5? Base width 9 -> walls fit on top of base spanning x∈[-4.5,4.5], z∈[-4.5,4.5] minus thicknesses. Back wall: box pieces along x. Let's define WALL_H=5, T=0.3, back wall center z = -4.5 + T/2 = -4.35, spanning full width including corners; left wall spans z from -4.5+T to 4.5 (avoid overlap: fine either way).

Back wall segments:
- left segment: x from -4.65 to 0.0 → but window starts at 0.2. Let window x∈[0,2]? Simpler: opening x∈[-0.2+? ] hmm. Place window centered x=1.5, width 2.2 (x 0.4..2.6), y 1.7..3.9.
Segments: A: x -4.65..0.4 full height; B: x 2.6..4.65 full height; C: below window x 0.4..2.6, y 0..1.7; D: above x 0.4..2.6, y 3.9..5. Use helper makeWallBox(w,h,d,x,y,z).

Window frame: cross bars + outer frame boxes slightly protruding, warm white color. Sky plane at z=-5.5 (behind wall), size ~4x3.5, positioned to cover opening; plus emissive-ish material (MeshBasicMaterial) so visible regardless of light? Use MeshBasicMaterial with day sky blue; night: lerp color. Stars: small points/planes on sky plane at z=-5.49 group toggle opacity. Moon: circle mesh basic material whiteish, opacity animated.

Sunlight through window: directional light placed outside beyond window direction: from (6? ) actually sun should come through window toward interior; window on back wall so sun at +... window faces -z outward; to shine in, light must come from z < -4.5 shining toward +z? Wait the outer side of the wall is more negative z. Sun outside: position z=-10, x= maybe 2 (aligned with window), y=8, target interior (1.5,1,2). Directional shadows will pass through opening... but walls block via shadow map — need castShadow on wall segments and floor receive. That gives a nice light patch on the floor! Yes.

Directional light intensity day 3 (three r0.170 uses physically correct lighting; intensities: use ~2-3). Ambient/hemisphere low day, lower night. Lamp spotlight: warm color 0xffb56b, positioned at lamp head pointing down at desk, angle ~0.9, penumbra 0.4, castShadow, intensity night high / day low.

Click toggling: raycast against lamp group meshes (collect list). Also change cursor pointer on hover — nice via pointermove raycast. Transition using a "t" value animated in tick with lerp toward target; apply to sky color, sun intensity, hemi intensity, spot intensity, emissive of bulb, shaft opacity, star opacity, background? Keep scene background constant dark neutral or gradient — maybe page CSS background gradient behind canvas... Use renderer alpha false and scene.background = new Color lerped subtly (day warm cream → night deep). Nice.

Cat on rug near desk: body = torus (radius .45 tube .28) flattened, head sphere resting, ears cones, tail as TubeGeometry along CatmullRom curve wrapping around. Add slight breathing scale animation? Cute — subtle sin scaling of body y. Fine (plays indefinitely but fine).

Bookshelf: against left wall x=-4.3ish facing +x. Frame: sides, back panel, 4 shelves. Books generated per shelf: random width .12-.22, height .5-.8, depth .6, colors from palette; some tilted? Add a few horizontal stacks. Ensure ≥30 books total; count them and maybe log — just generate enough (each shelf ~9-11 => 4 shelves ~40).

Desk: legs, top frame, tilted board rotated about x axis ~ -0.35 rad... Desk against back wall under window? Sloped desk facing chair. Place desk at (0.8?, ) Actually window occupies part of back wall; a drafting desk beneath window is charming but might block light patch — fine, keep desk to the right side, angled. Simpler: place desk near left-center with top sloping toward camera-left. Let's put desk group at position (-1.5, 0, -2.2), rotation y ~0.3. Sloped board: box 2.2x0.08x1.4 rotated x by -0.3 placed on supports. Paper plane on board (slightly above, same tilt via parenting). Lamp mounted at desk edge.

Lamp: base cylinder on floor or clamp to desk; arm two segments cylinders + joints spheres; shade cone open? Use ConeGeometry or cylinder with different radii (open-ended) as shade, plus small emissive sphere bulb inside; spotlight positioned at shade pointing toward board/floor.

Desk chair: simple stool — seat cylinder + 4 legs.

Extras: floor rug (circular, flat cylinder), potted plant in corner (pot cylinder + several leaf cones/spheres on stems... use flattened spheres as leaves), stack of books on floor, framed pictures on walls (box + inner plane colored), string lights? Maybe skip. Paint jars with brushes near desk, mug. Cat bed cushion under cat: torus + disc.

Zzz sprite above cat: canvas texture with "z" letter repeated small; animate floating up and fading in loop — within 5 min fine, loops anyway harmless. Actually requirement says unfoldings complete within 5 min — looping ambient is fine. Maybe keep Z's as simple sprites rising periodically. I'll include gentle ones.

Renderer setup: antialias, shadowMap PCFSoft, outputColorSpace default SRGB, tone mapping ACES? Use renderer.toneMapping = THREE.ACESFilmicToneMapping; exposure 1.1.

Ortho camera frustum based on window aspect: viewSize ~7. position (12, 9.5, 12) lookAt (0,1.4,0)? controls.target (0,1.5,0).

OrbitControls: enableDamping, minZoom/maxZoom for ortho (controls handles zoom via camera.zoom if using OrthographicCamera — yes OrbitControls dollies ortho by adjusting zoom with minZoom/maxZoom). Lock polar: set both equal to current polar angle computed from initial position offset. Compute: offset = pos - target; polar = acos(offset.y/len). Set minPolarAngle=maxPolarAngle=polar. Azimuth limits as planned relative default 45°.

Light shaft through window: create a slanted box/plane with additive material — approximate with a mesh shaped like a prism... simpler: a PlaneGeometry oriented along sun direction from window to floor patch, doubleSide, MeshBasicMaterial color warm white, transparent opacity ~0.12 day, 0 at night. Could use two crossed planes for volumetric feel. Direction from sun through opening to interior; I'll hand-place a slanted quad roughly aligned: from window (x∈[0.4..2.6], y up to 3.9) sloping down into room toward +z and -? Sun at (-1.5?) hmm.

Let's set sun direction: light position (0, 7, -9)? Then light goes mostly straight in through window downward slightly — patch on floor near back wall interior... window y 1.7..3.9; sun from behind-above shining forward-down: rays go +z and down. Patch lands between desk area and center. Position dirLight at (0.5, 8, -12) target (2.5? ) Let's aim light so shaft enters window angled: light pos (-1, 9, -14), target (3, 0, 3): direction normalized ~ (4,-9,17)... passes through window plane at z=-4.35 traveling mostly +z downward — plausible patch on floor around x~2, z~1. Shaft quad: from window opening corners along light direction to floor. Compute roughly in code? Easier: build shaft as BoxGeometry stretched and rotated using a group oriented via lookAt... Might get fiddly; instead use ShaderMaterial? Keep simple: two thin additive planes forming an X cross-section prism approximated: create PlaneGeometry(2.0, length~5) positioned to start at window center going along dir. I'll compute direction vector d from light pos toward target, normalize. Place quad centered at windowCenter + d*(len/2), and orient plane's local +y along -d? Use quaternion setFromUnitVectors(up, d). Then two quads rotated 90° about that axis for cross look... Honestly one soft quad plus low opacity works fine. I'll do a slightly tapered shape: use PlaneGeometry with vertex tweak or just rectangle; opacity gradient via alphaMap from canvas (white bottom→ transparent top?). Use canvas gradient texture as alphaMap so shaft fades toward floor. Good.

Shadow camera of dirLight must cover scene: left/right/top/bottom ±8, near 1 far 40. bias -0.0005.

Night mode changes: hemi intensity day 0.9 night 0.12; sun (dir) day 3.2 → 0.05 with cool moon tint? Keep dir as "sun/moon": at night reduce to 0.15 bluish. Spot lamp day 0.6 → night ~ maybe use point light intensity: spotlight intensity in candela-ish... With physicallyCorrect (r170 default), SpotLight intensity needs high values if decay=2 with distance. Set spot.decay = 1.2 and intensity ~30? Hmm, safer: set light.intensity large and tune. Alternatively keep decay low (e.g., 0.8) so small numbers work. I'll use intensity day 6, night 45, decay 1.4, distance 12. And a warm PointLight at bulb intensity scaled similarly for glow on nearby surfaces. Let me just pick values that look decent: spot intensity night 60 with decay 1.5, distance 15 — hmm hard to guarantee visually without testing. Use decay = 0 (no attenuation)? PhysicallyCorrect removed in newer three; r170 uses physical units by default but you can set decay manually. Simpler & robust: pointLight.decay=1 and intensity ~25 for lamp glow, spotlight decay=1 intensity ~40? Hmm.

Actually with renderer.useLegacyLights gone (deprecated), intensities are in candela; typical examples use spot intensities of 100+ for room scenes with decay 2. To avoid guesswork: set decay = 0? Not allowed... decay can be any number ≥ 0; three allows decay property arbitrary. decay=0 means no falloff — fine for stylized. I'll set lampSpot.decay = 0 (constant within distance), intensity day 1.5, night 9? With ACES tone mapping, a value ~8 warm spot gives nice pool. Hmm with decay 0 intensity is radiance multiplier directly like legacy. That's predictable: legacy spotlight intensity ~1.2 was typical. I'll do spot: intensity lerp(0.4 → 3.5)? plus ambient hemi night 0.06 bluish, and a small fill point light night 0.5 warm for glow near lamp (decay 0 distance... ) Fine — go with legacy-ish behavior via decay=0? Actually in r170, lights default physical; setting decay = 0 makes intensity work like old models. Good enough.

But directional light day 3.2 also legacy-style works fine.

Background: scene.background lerped cream (0xf3e5d0)? Maybe a soft gradient page with transparent canvas is nicer: renderer alpha:true, CSS radial gradient background that transitions via body class. I'll do CSS: body has transition on background between warm day and dark night gradients; renderer alpha true. That gives nice ambience without three color handling. But fog? skip.

Actually shadows onto base — fine.

Ground shadow under base? Base is the desk-top miniature; maybe add a large soft ground plane? The scene floats as miniature — CSS bg suffices. Add subtle contact: none needed.

Hover cursor pointer over lamp.

Let me also make sure OrbitControls import from three/addons.

Now write code with helper functions and a seeded RNG (mulberry32) for books.

Wood texture via canvas? Could generate simple wood grain canvas texture for floorboards/base — nice touch, cheap. I'll create a canvas texture function making horizontal streaks; apply to base and floor boards with different hue multipliers. Keep modest.

Let me structure:

- const rng = mulberry32(7)
- materials helper mat(color, rough, metal?) using MeshStandardMaterial.

Room dims: BASE_W=9, base height 1.1 (y from -1.1 to 0). Floor boards on top y 0..0.1? Simpler floor surface at y=0 (top of base) — but then walls sit at y=0 and props too. Base thickness gives "thick wooden base" look with darker wood sides. Add thin floor plate at y=0..0.08 as lighter boards, and everything placed on 0.08? Keep simple: base top at y=0 is the floor; add separate floorboard plank strip boxes of slight color variation thickness 0.06 with tops at 0.06, then props on y=0.06... complexity. I'll put planks flush: plank boxes height 0.1 from -0.1..? Let base top be y=-0.1?? Overcomplicating. Decision: Base box top at y=0. Floorboards: thin boxes (h=0.08) sitting on base, top at y=0.08; define FLOOR_Y=0.08 and place walls and props with their bottoms at 0.08 using a "group" for the room whose children are positioned accordingly... I'll just use constants: wallBaseY = 0.08.

Simplify more: skip separate planks; give base top face wood texture, add subtle plank lines via canvas texture on top of base material — but one material for whole box repeats grain on sides too (fine, looks like thick wood). I'll do that: BoxGeometry(9, 1.15, 9) center y=-0.575, with wood canvas texture; floor = plane at y=0.001 receiving shadows with lighter plank-textured material? Use same box top as floor is fine (receiveShadow on the base mesh). Props sit at y=0.

Hmm receiveShadow works per-mesh — set castShadow & receiveShadow true on base. Good, no extra floor plate. But light patch onto wood texture — nice.

Actually I'd still like plank lines: make canvas texture with planks and grain; apply only via a thin plane on top (PlaneGeometry 9x9) at y=0.002 with that texture, receiveShadow. Base box gets darker side wood material... Box uses single material unless array of 6. Use material array: sides dark walnut, top plain color covered by plank plane anyway. Easiest: base box with medium wood mat + plank overlay plane on top. Good.

Walls: warm off-white paint (#efe6d8) or muted sage? Attic cozy: soft cream #f0e7da, maybe wainscot? keep plain. Left wall color slightly different shade same. Add baseboards (thin boxes along walls) white — nice detail. Maybe slanted ceiling beam stubs at top of walls to hint attic: small triangular prism beams on left wall top... "ceiling cut away" — beams attached could contradict but they're structure; skip or add two short rafter ends sticking from back wall top? I'll add subtle crown molding instead. Keep it.

Bookshelf: left wall interior x = -4.5+T (= -4.2 inner face). Shelf depth 0.55, so shelf occupies x from -4.2 to -3.65. width along z ~3.4 centered z=-1. Height 3.2 with 4 shelves + top. Build: 2 side panels (boxes), back panel thin against wall, 5 horizontal boards. Books placed on shelves rows starting near front? Place books standing with depth .45 aligned to back... facing +x direction; book dims: width along z, height y, thickness along x=0.42. Random widths .1-.2, heights .55-.95. Fill each of 3 bottom shelves fully (~14-16 books each? spacing) too many maybe; 3 shelves × ~11 = 33 + top shelf decorative stack. Books castShadow.

Some shelves: leave a gap with a small plant or bookend horizontal stack. Fine — generate row until z limit, with occasional horizontal stack.

Desk details: group at pos (-1.2, 0, -1.6), rotationY = 0.35? The drafting desk sloping toward viewer... Let's orient so the board faces +z (camera side): board tilt top edge higher at back (−z). Board rotated about x by -0.42 (top recedes). Structure: two A-frame side legs, crossbar, and sloped board with a lip at bottom, paper sheet on it, tape strips? Add drawing = white plane + simple canvas-texture sketch? Could draw doodle lines via canvas texture for the artwork — cute: generate canvas with some line strokes (a little cat face?). I'll create a canvas texture with drawn curves in pencil gray. Nice.

Desk lamp at desk left edge on floor-standing? Classic: clamp lamp attached to sloped board sides, arching over paper. Mount: base cylinder on back crossbar... Simplest robust: tripod-ish desk lamp standing beside desk on floor? The requirement "desk with a desk lamp" — a drafting lamp clamped is classic but placement math fiddly; floor-level clamp at desk side: pole cylinder (h 1.6) rising from a clamp box attached to desk side, arm segment angled up-forward, shade cone pointing down at paper. Compute shade position and spotlight target accordingly, all within desk group so rotations inherit. Spotlight & target inside group — fine.

Chair: simple wooden chair at front of desk facing -z... place at (-1.0? , 0, 0.2) rotated to face desk. Cat sleeping on cushion near right side by window maybe at (2.4, 0, 1.6), in the sun patch — lovely.

Sun patch location: dirLight position P=(-2,9,-13), target T=(2,0,2)? Direction d = normalize(T-P) = normalize((4,-9,15)) ≈ (0.237,-0.534,0.889). Ray through window center (1.5, 2.8, -4.35): travel Δy=-2.8 → t=2.8/0.534≈5.24; land x =1.5+0.237*5.24≈2.74, z=-4.35+0.889*5.24≈0.30. So patch near (2.7, 0, 0.3) — put cat cushion there! Nice storytelling: cat asleep in sunbeam by day; at night lit by lamp glow? Cat is far from desk though. Fine either way. Maybe move cushion to (1.9, 0, -0.6)? I'll place at approximately (2.6, 0, 0.35) with rotation; also add a small side table with mug near it? Optional skip.

Shaft quad: from window center along d length ~6, width 2.2, oriented so plane contains d... Plane default XY facing +z. I want plane whose local Y axis aligns to -d and normal roughly perpendicular horizontal-ish; use Object3D lookAt: create group at windowCenter, quaternion setFromUnitVectors(new Vector3(0,-1,0)? ...). Approach: mesh = Mesh(planeGeom(w=2.2,h=6)); mesh.quaternion.setFromUnitVectors(up=(0,1,0), d.clone().negate()) → local +Y maps to -d... Then position center at windowCenter + d*(3). Plane normal then faces some horizontal perpendicular direction — from iso camera it'll be visible edge sometimes; use DoubleSide and low opacity. Add second mesh rotated 90° about its Y axis for cross-volume. Alpha gradient texture: vertical gradient fading both ends (strong near window, fade to floor). Good enough.

Also add dust particles in the beam? Small Points within shaft region drifting — cute but optional; add tiny Points with additive material near sun patch, gentle drift. Keep small count 60, animate y slowly with sin. I'll include—cheap and pretty. Maybe skip for time... include simple version.

Sky: plane behind window at z=-5.2 size (4.5 wide,3.5 tall) centered on window opening center; MeshBasicMaterial color day #8ec9ee → night #0d1633 lerp by t. Stars group of ~20 tiny circles (CircleGeometry .02-.04 basic white) at z=-5.15 random positions within plane, opacity = t(night). Moon: circle r=.28 at upper area, MeshBasicMaterial #f4f1de with slight glow ring (bigger transparent circle), visible at night (opacity). Also day: sun blob? small warm circle maybe not needed since light comes through. Add distant hills silhouette? A dark-green hill strip at bottom of sky plane both modes — nice depth. Yes: two rounded hills (CircleGeometry half or ShapeGeometry) static color, slightly darker; they'd be visible against sky both day/night. Good.

Frame around window + cross mullions cast shadows (castShadow true) → beautiful pattern on floor with the light! Mullion cross divides patch — yes include center vertical + horizontal bar. 

Night lamp interaction: clicking lamp toggles mode state target 0 or 1; each frame t += (target - t)*delta*3, apply lerp to all values. Bulb emissiveIntensity = 0.2+3t? shade inner glow etc. Also lamp "pull chain"? skip.

UI: small caption overlay text English: "Click the lamp to toggle day / night — drag to rotate, scroll to zoom." Minimal styled div bottom center. Title top-left "The Illustrator's Attic". All visible text English ✓.

Let me now write code carefully. Sizes double-check for layout no collisions:

Room interior x∈[-4.2, 4.5], z∈[-4.2?, ...]. Walls: back wall spans x [-4.65, 4.65]? base is 9 wide → x ∈[-4.5,4.5]. Back wall: width along x = 9 (x -4.5..4.5) thickness .3 center z=-4.35. Left wall: along z from -4.5 to 4.5, but overlaps back wall corner; make left wall span z ∈ [-4.2, 4.5] length 8.7, center z=0.15, x=-4.35 thickness .3 (inner face x=-4.2). OK.

Window opening in back wall: x∈[0.4,2.6], y∈[1.7,3.9]. Segments:
- S1: x from -4.5 to 0.4 → w=4.9 center x=-2.05, full h=5? walls height H=4.6 (attic-ish). Let wall height H=4.8 top at y=4.8. Actually floor is y=0 so wall y 0..4.8, center 2.4.
- S1: w=4.9,cx=-2.05,h=4.8
- S2: x 2.6..4.5 → w=1.9 cx=3.55 h=4.8
- S3 below: x .4..2.6 w=2.2, y 0..1.7 h=1.7 cy=.85
- S4 above: same x, y 3.9..4.8 h=.9 cy=4.35
All depth .3 at z=-4.35. castShadow+receiveShadow.

Left wall inner face x=-4.2 → bookshelf front around x≈ -3.6. Desk near back-left? Place desk under window right side might block patch... desk at (-0.8, 0, -2.9)? Back wall interior z=-4.2; desk depth ~1.2 facing +z: group center z=-3.3 leaving space to wall. Rotation y small like 0.25 for casual angle. Hmm the sloped board faces up/front. Fine.

Lamp clamp on desk right side arching left over paper. Spotlight from shade pointing at board center, cone hits paper/desk and spills onto floor — shadows of props! Good.

Chair between desk and camera: pos (-0.9, 0, -1.7) facing desk (rotationY ≈ π + 0.25). Simple chair may occlude view a bit; fine.

Rug under center-right where cat is: circular rug at (2.4,0,0.3)? But cat sleeps on cushion in sunbeam on the rug — combine: round woven rug radius 1.3 at (2.3,0,0.2), cushion torus+pillow on it with cat at ~(2.5,0,0.3). Sun patch centered ~ (2.74,0.3) ✓ overlap good.

Plant in far corner near window right: pos (3.8, 0, -3.6)? corner x∈? back-right interior corner (4.1,-3.8). Pot there.

Floor book stack + mug near chair. Wall frames on left wall above shelf and on back wall right segment. Shelf occupies z maybe centered at z=-1.5 length 3.2 → z from -3.1 to 0.1 along left wall; wait left wall runs along z. Bookshelf faces +x, width along z = 3.4 centered z=-1.2: z∈[-2.9,0.5]. Frames on back wall right segment (x≈3.5) two small ones; on left wall above shelf one wide frame at y≈3.6? Shelf height ~3.0, frame above at y 3.8 ok.

String of tiny pennant flags along back wall? skip.

Zzz sprites: make canvas texture "z" with stroke font; three sprites rising from cat head loop period ~4s staggered. Use SpriteMaterial transparent opacity animated. Cute and English-safe (letters are fine anyway).

Now numbers for camera: viewSize: scene bounding roughly 9 wide → ortho half-height maybe 5.2? Set frustumSize = 10.5; aspect from window. Camera pos direction iso: target (0,1.6,-0.3); offset dir normalize(1, 0.82, 1) * dist 20: pos ≈ target + (11.6,9.5,11.6). Polar locked accordingly. Zoom limits minZoom .7 maxZoom 2.4.

Resize handler updates ortho frustum by aspect and renderer size.

Shadow map sizes: dirLight.shadow.mapSize 2048; camera bounds ±7, near 2 far 35 (light distance from scene ~ |P|≈ sqrt(4+81+169)=~16; ok). Spot shadow mapSize 1024.

Tone mapping ACES with exposure 1.05. Colors: standard materials mostly roughness .8-1.

Book palette: muted set of colors ['#c0574f','#3e6b8f','#d9a441','#5e8c61','#7a5a8f','#cf7a4e','#42685f','#9c3d54','#2f4858','#e0c097'].

Wood colors: base dark walnut #6b4a32; planks oak #b98a5e w/ variation per plank (loop 12 planks width .75 across x, each slightly varied color, small gap lines? gaps via thin dark strip... simpler single texture). I'll do plank overlay plane with canvas texture drawing horizontal planks + grain, repeat maybe 1. Generate canvas 512x512: fill base #b98a63, draw darker vertical seam lines every ~42px (planks along x), plus subtle noise streaks. anisotropy 4.

Books generation code:

function addBookshelf(): group at (-4.2+? ) position shelf so back panel touches inner wall x=-4.2. depth d=0.5 → x from -4.2 to -3.7, center x=-3.95. Width along z Wz=3.4, cz=-1.2.
Parts: two side panels at z ends (thickness .06, height 3.0? h=3.1), top/bottom boards + 3 middle shelves: boards size (x depth d, y .06, z Wz). Shelf levels y: bottom .12 (raised plinth?) set base board y=.1 center; shelves at y = .85, 1.6, 2.35, top board at 3.05? Let interior heights ~.7 each. Book zones: between boards: [0.13..0.82], [.88..1.57],[1.63..2.32], and top display surface y=3.08+.
Books on first 3 shelves + horizontal stacks on shelf4? Requirement ≥30 books; generate rows across z from -2.8 to .3: each book thickness t=rng(.09,.2), height h=rng(.5,.72) must fit .69 clearance — cap heights at .68 for lower 3 shelves, taller allowed only if... keep ≤ .68 all; variety still decent (0.5–0.68). Add top of shelf decorative: a couple of horizontal stacks + small plant + tiny vase. Total standing ~ per row width available 3.1 / avg .14 ≈ 22 books per shelf?? too many visually? depth each .38. 3 shelves × up to 20 = 60 books — heavy but okay perf (boxes). Maybe cap with slight random spacing gaps; fine either way. I'll aim ~12-15 per row using avg thickness .19 + occasional lean/gap. Just loop until z end; count naturally ≥30 ✓.

Some books tilted: rotate a few about x-axis? A leaning book: rotate about the axis along its width... standing book leans sideways = rotation around x (z-along?) Let shelf run along z, book thickness along z: lean means rotating around x axis by small angle touching neighbor — needs support; do occasional 0.12 rad tilt for a few, acceptable visually if only at row end before gap. I'll add rare leans with a gap following.

Book material per color shared? Create materials lazily keyed by color to reduce count (still ~14 meshes fine). Each book: BoxGeometry(.38 depth x?, h, t) — dims: x=0.42? depth into shelf .42 vs shelf inner depth d-… shelf depth .5 minus back panel .04 → books depth .4 centered slightly forward. Actually orient: shelf front faces +x, so book thickness along z (width in row), height y, depth x=.4. Also add a thin lighter "pages" top? skip; maybe small darker spine band via second box — cost fine but 60 books ×2 =120 meshes... okay but let's keep single boxes plus occasionally an emissive? Keep simple: just colored box with slight roughness variation.

Perf total meshes maybe ~350 — fine.

Cat construction (curled): group on cushion at position; 
- Cushion: torus radius .5 tube .18 flattened y scale .6, color dusty rose; inner disc cylinder r=.42 h=.1 as pillow top.
- Cat body: torus? Curled cat = donut-ish with head tucked: body = sphere scaled (1,.7,1) r .38 at y .28; head sphere r .19 resting front on body at (offset), ears cones tiny; tail: TubeGeometry along curve from body side wrapping around front paws. Color orange tabby #d98e4a with darker ear inner? Keep single color + white muzzle? minimal: body+head same fur, tail tip maybe. Add closed eyes as two thin dark torus arcs (TorusGeometry small arc) — cute sleeping eyes; or just skip eyes and add tiny nose. I'll add two small curved lines via TorusGeometry(0.035, 0.008, arc=π) rotated — nice.
Breathing: scale body y 1+0.02*sin(t*1.6).

Chair: seat box .8×.08×.8 at h=.75? simple 4-leg chair with backrest toward +z (facing -z toward desk): legs cylinders/boxes; fine, wood color.

Desk build specifics: group D at (-0.9,0,-3.1), rotY=0.22.
- Two side frames: each an A-frame? Simpler: two vertical posts front/back + sloped board resting with lip. Drafting table style: 
  - legs: 4 boxes (.07 sq) height varying: back legs h=1.5, front legs h=.9 (slopes down toward front). positions x ±1.0? width along desk local X = 2.4. Local axes: board spans x∈[-1.15,1.15].
  - sloped board: box (2.3, .07, 1.5) rotated about X by angle θ where tanθ=(1.5-0.9)/depth... place board center at y≈1.26 covering z∈[-0.8(back high), +0.8(front low)]. Set rot.x = -0.35? If top edge (back, -z) should be higher: rotation about x positive raises -z side? Rotation about x by angle a maps z→(y?) For rot.x = a, point at -z goes y += sin(a)*|z|. We want back (-z) higher → a>0 gives point (0,y,-d): after rot about x by a: z' = z cos a - ... let's just test mentally with quaternion: rotationX(a) matrix: [y' = y cos a - z sin a; z' = y sin a + z cos a]. Point (0,0,-1) → y' = sin a... wait y' = 0*cos - (-1)*sin a = sin a >0 for a>0. Yes rot.x=+0.35 raises back edge. Hmm but that tilts drawing surface facing up and toward front (+z)? Surface normal (0,1,0) → (0,cos a, sin a): tilts toward +z — faces viewer ✓ good, drafting table tilts toward artist ✓.
  - board center: y such that edges meet leg tops: set legs: back legs h=1.45 at z=-0.72; front legs h=0.85 at z=+0.72. Board center y ≈ (1.45+0.85)/2 = 1.15 + small offset .06 → 1.2, rot.x=.33. Add side rails connecting and a bottom lip bar along front edge of board (small box child rotated with board? make lip a child positioned at front edge in board's local frame by parenting to board mesh... easier: create boardGroup with rotation applied, add board + paper + lip as children of boardGroup.)
  - paper plane 1.5×1.0 white-ish at slight offset above board surface (child of boardGroup, y=.04) with sketch canvas texture on top? Just use the textured material directly for paper. Plus pencil cup cylinder + few pencils at corner (on small side table or attached shelf under board: add a thin tray board under main board holding supplies — simpler: mug+pencils on desk... place pencil jar standing in floor next to desk: jar with brushes at (-2.6,0,-3.4)? On floor near left wall by shelf end maybe (near -3? ) Choose spot beside desk right side local? Keep world coords: brushJar at (1.0, 0, -3.5) cylinder + 4 thin tilted pencils/brushes. Also paper stack on floor (2-3 flat boxes rotated).

Lamp: clamp base box (.16,.3,.16) attached to back crossbar area of desk? Put lamp base ON the board's top edge? Real drafting lamps clamp to table sides arching over. Implementation: in D local coords, pole at left side x=-1.05: vertical cylinder from y=1.2 to 2.3 (attached via small horizontal arm box connecting to board side). Then arm1 from pole top angled toward center: cylinder length .9 rotated; joint sphere; arm2 shorter angled down-forward; shade cone at end pointing down-back onto paper; bulb sphere emissive inside; spotlight as child of shade pointing along its axis... easier: place spotLight & target manually in D local coordinates via positions computed constants and add them to D group (lights can be children). Target object added too.

Rather than exact kinematics, choose final numbers: shade center at (-0.5, 2.15, -0.15) pointing down toward paper point (0.1,1.25,0.3)? Spot target there ✓ cone angle .7, penumbra .5, distance 8, decay... set decay = 0? Hmm with decay=0 physically... In r170 light.decay default 2; setting 0 gives constant intensity — okay stylized. Actually wait: does three still support non-physical? It just multiplies by falloff factor computed from decay; decay=0 → no attenuation ✓.

Spot position = shade center in D-local (children transform fine, shadows work). targetObj position paper point, add both to D.

Bulb small sphere r .05 emissive orange; emissiveIntensity animated 0.3 day /4 night? Also add PointLight warm at bulb for local glow: intensity lerp(0 →1.2?) with decay... pointlight legacy-ish also needs units; set decay=0 distance=6 hmm no falloff weird over big area — small distances ok, use distance 5 decay=1 (some falloff) intensity lerp night ~6? Guessing again… Use decay=1: attenuation = 1/d. At d=.5 → factor2 ×intensity. Set pointlight intensity 2 night, .0 day. Should look fine with ACES.

Spotlight numbers with decay 0: night intensity maybe 3 (legacy-like 1-3 typical for standard material spotlight? old three spot intensity ~1.5 gives strong pool) → use lerp(.0 day?? but requirement lamp is one of lights in day too: "sunlight through window plus warm light of desk lamp" so lamp on but weak in day) day .8, night 4. And penumbra .6.

Hmm decay=0 with distance also cuts off abruptly at distance — set distance 9 with no smooth fade... acceptable since falls mostly downward onto nearby stuff? distance cutoff could cause visible hard edge if surfaces beyond 9 — room is 9 wide, desk center to far wall ≤ ~7 ✓ fine but ceiling/wall above may exceed → cutoff region unlit anyway dark. OK.

Moon light at night: dirLight lerp intensity down to .12 and color shift? Keep same warm-white; night sky gives bluish ambient via hemi ground/sky colors: day hemi (skyBlue, warmGround) int .8; night hemi (#26355e,#1a140f) int .18. Plus subtle blue rim from window at night: small rect? skip.

Background CSS transitions: body class 'night'. Day bg radial-gradient(#3b3f52?? ) Hmm miniature floating in space look: day background warm studio-neutral: radial #e9dcc8 center → #cbb79a edges? Night: #141826 → #05060c. Text color adjusts.

Also scene fog none.

Raycaster on click against lampMeshes array (collect all meshes under lamp group incl shade, pole). Also allow clicking bulb. Add hover pointer via same raycast on pointermove (throttle fine).

Zzz: 3 sprites cycle: each has phase; y = catHeadY + ((time*0.25+phase)%1)*0.7; opacity = sin(pi * frac) * .9 ; scale grow slightly. Canvas texture: draw "z" letter in light gray with rounded font (use 'Z'? classic Zzz uses z). Text "z".

Stars twinkle subtle skip? opacity fine static.

Let me also add tiny picture frames: box frame + inner colored plane; 2 on back wall right segment at (3.4±, y 2.6/1.9?), one above shelf on left wall facing +x. Wall-mounted → attach to walls with slight offset (z=-4.18 face). Rotation for left-wall ones rotY=π/2.

Baseboard: thin boxes along interior faces h .18 color #e8e0d2 slightly whiter — adds finish ✓. Also crown? skip.

Also maybe hang pendant bulb from nothing? no ceiling — skip.

Write the canvas wood texture and sketch texture functions.

Sketch texture (drawing on desk): 512x384 off-white paper, pencil-gray strokes: draw a simple cat face sketch + lines. Use ctx with slight rough lines; also blue guideline circle. Fine.

Now OrbitControls config:
```
controls.enableDamping=true; controls.dampingFactor=.06; controls.enablePan=false;
const off = camera.position.clone().sub(controls.target); const sph=new THREE.Spherical().setFromVector3(off);
controls.minPolarAngle=controls.maxPolarAngle=sph.phi;
controls.minAzimuthAngle=sph.theta-0.55; controls.maxAzimuthAngle=sph.theta+0.55;
controls.minZoom=.75; controls.maxZoom=2.6;
```
theta initial = atan2(x,z) with pos at (+,+): ~45° ✓ range ±31°.

Click vs drag distinction: track pointerdown position, on pointerup if moved < 5px treat as click → raycast lamp toggle. 

Resize: frustum from window size (canvas fullscreen). viewSize half-height 5.0:
```
const fs=5.0? total vertical extent needed ~ base(1.2)+walls 4.8 in iso projection ... isometric projected height ≈ walls*cos... plus base; use fs=4.6? Compute roughly: scene height along camera-up… I'll set fs such that everything fits at 1440x900 (aspect1.6): vertical world span needed maybe ~7 → halfH≈3.5..4. Set frustumHalf = 4.2 and target y 1.7. Horizontal covers 4.2*1.6=6.7 half-width; scene half-diagonal in screen x ≈ (9/√2)*? iso: horizontal extent of room projected = 9*cos30?? For classic iso from (1, .82,1) direction, the room's footprint diagonal ~ up to 9*~1.0 → half ~4.5+ walls maybe slightly cropped corners at zoom min... acceptable; set half=4.6.
```

Shadow tuning: dirLight shadow bias -0.0004, normalBias .02. Spot bias -.0003.

Dust motes in beam: Points geometry 80 random within shaft box region around patch column; material size .035 color #ffe9c4 transparent opacity day*.5 night*.0? At night maybe faint warm near lamp instead — just fade with t (day-visible). Animate slow drift using time offset per point via positions update cheap loop or shader—simple: rotate the points group slowly + bob. Fine.

Cat cushion position (2.6,0,0.35) but check collision with rug radius1.3 same center ✓, sun patch ~ (2.74,.3) ✓. Desk at (-0.9,-3.1): fine no overlap. Brush jar (0.9,-3.6) near back wall right of desk ✓ window is above at x .4..2.6 — jar under windowsill, ok depth to wall z=-4.2; jar r .12 fits.

Paper stack on floor (-2.2, 0.03, -1.9)? near chair front-left fine. Chair at (-0.85,-1.6) facing desk (rotationY ~ π+0.2). Mug on... maybe small side crate next to cat: wooden crate box with mug? optional—add tiny crate + watering can? Keep scope; add one more prop: wall clock? Round clock cylinder + hands on back wall left segment (-2,3.2) cute. Yes quick.

Also shelf decor top: stack of 3 horizontal books + small plant + camera?? keep books+plant.

OK time to write final code (~450 lines). Ensure no console errors: careful with THREE.Spherical import (exists), CanvasTexture colorSpace = SRGBColorSpace for color textures.

Light intensity plan summary:
- hemi = HemisphereLight(sky #bcd7f0? day sky ground #8a6b4e; intensity day .75 → night .12). Also lerp colors between day/night sets using Color.lerpColors each frame based on t.
- dir (sun): color #ffe3b8? warm-white; intensity day 3.0 → night 0.0 (pure off at night so lamp is main source ✓ requirement: "at night ... desk lamp becomes the main light source" — make sun 0, hemi .1). Keep tiny moon dir 0.08 blue for shape? Requirement says lamp is MAIN; a faint fill ok but to be safe set dir→0 and hemi low bluish (ambient from sky). ok.
- spot: day .7 → night 3.6, color #ffb066 warm.
- point bulb glow: day 0.15? small always on lamp? At day lamp "on"? Requirement implies toggle switches scene day/night; presumably lamp light stronger at night. Have lamp emissive slightly visible day and intensity lerp .6→3.2 spot etc. Also add tiny ambient boost night so desk area not pitch black beyond pool: hemi .12 bluish ✓ plus maybe faint warm point decay distance small — included bulb point (intensity lerp .0→2, distance 4, decay 2? with physical falloff at d=1 gives 2... fine subtle) use decay 2 default and intensity night 3.

Tone: exposure 1.15 to make it pleasant.

Let me write the HTML now. Also caption UI and title. Ensure English text ✓ ("The Illustrator's Attic", hint). No apostrophe issues in JS strings — use template or escape (apostrophe in "Illustrator's" fine inside double quotes/JSX? It's plain HTML text ✓, JS strings avoid).

Write code:

```html
<!DOCTYPE html>...
<style> body margin0 overflow hidden font-family Georgia; #ui ...
body transition background 1s; .night class.
```
Renderer alpha true so CSS bg shows ✓ but shadows need something to land on—base covers it ✓. scene.background = null.

Careful: with alpha renderer and no bg, fine.

Books color materials cache Map.

Let me write everything concretely now.

Bookshelf generation code sketch:

```
function buildShelf(parent){
 const g=new THREE.Group(); parent.add(g);
 const woodMat=mat(0x7a5236,.8);
 const d=.5, H=3.1, Wz=3.4;
 // position: back at x=-4.2 → center x = -4.2 + d/2 = -3.95; z center -1.2
 g.position.set(-3.95+? wait orientation: shelf depth along world x. Build directly in world axes.
 side panels: BoxGeometry(d, H, .07) at z=-1.2±Wz/2 ∓ ... sides at z = -1.2 ± (Wz/2-.035), y=H/2+? base of shelf sits on floor y=0 → boards bottom .0? give plinth: bottom board at y=.06 center, top board at H.
 boards at y in [0.06, 0.86, 1.66, 2.42] plus top board center 3.07 (H=3.1). Book rows on shelves whose surfaces: s0 = .09? bottom board h=.07 centered .06 → surface y .095; row heights to next board underside 0.825 → clearance .73 ✓ book heights .5-.68 ok.
 Row shelfY values: [.095, .895, 1.695] with boards at those +.?? Let's define boards center ys: b=[0.05,0.85,1.65,2.45,3.05]? spacing .8, board h .07 → surface = c+.035; clearance to next underside (c+0.8-0.035) - surface = .73 ✓. Top surface 3.085 display zone above top board? top board center 3.05 is the shelf's top: items on y=3.085.
 Actually with boards at .05 bottom, side panels height from 0 to 3.085+... set panel h = 3.12 centered 1.56; fine.
 Back panel: Box(.04? thickness x=.04) size (x .04,y 3.0,z Wz) at x=-4.2+.02? inner face -4.2 so back panel center x=-4.18+... place x = -4.2 + .02 = -4.18, but books depth then from x -4.16 forward .38 → front at -3.78; shelf front edge ~ -3.7 ✓ within d .5 (x up to -3.7): set center of g parts: side panels Box(d=.5,.? ,...) centered x=-3.95 spanning -4.2..-3.7 ✓.
 Book rows z from -1.2-Wz/2+.09 to +... loop:
  for each shelf si in 0..2:
    let z = -1.2 - Wz/2 + .1; const zEnd = -1.2 + Wz/2 - .12;
    while (z < zEnd) {
      if(rng()<0.08 && row has room){ // horizontal stack
        stack 2-3 books lying: boxes (.4 depth? orientation: lying book: size x=.3? ) simple: two flat boxes stacked h .05 each width random; skip forward extra .3
        z += .35; continue... 
      }
      t=rng range .09-.2; if(z+t>zEnd) break;
      h=.48+rng()*.2;
      lean = rng()<.1 ? (rng()-.5)*.22 : 0; // rotate about x? book thickness along z so leaning = rotation about world x axis? A standing book with face pointing +x: rotating about the x-axis tilts it sideways in z-y plane ✓ leaning toward neighbors.
      mesh Box(.36,h,t) pos(-3.98, sy+h/2, z+t/2), rot.x=lean (pivot at center causing slight clip into shelf — acceptable small; or offset y to compensate: if lean, lift by t/2*|sin| ~ .01 negligible)
      color pick; occasionally add? keep single.
      count++;
      z += t + (rng()<.85 ? 0 : .04); // occasional gap
    }
```
3 shelves × avg width span 3.1/avg(.16+.02)= ~17 each → ~50 books ✓ ≥30.

Leaning book rotation about x with center pivot: bottom corner sinks below shelf by (t/2)*sin(lean)≈ .1*.1=.01 fine, top leans into neighbor above—only if lean toward... acceptable visually small. Add slight z shift? skip.

Also decorative horizontal stack on middle-shelf gap handled by random branch ✓ plus top display items.

Cat details finalize positions in group at (2.6,.0?,0.35): cushion torus radius .5 tube .17 rotated flat (rotX=π/2) center y=.17, squish scale.y .7; pillow cylinder r .4 h .12 y=.18; cat body sphere r .36 scaled (1,.75,.9)? pos y=.42. Head sphere r .185 at (x offset toward front-right: (.2,.45,.14))? Curl: head resting near tail. Ears: two cones r .06 h .09 on head top. Tail tube curve points around body front: CatmullRomCurve3 pts [( -0.28,0.25,-0.05), (0,0.2? , -0.4)?? design: tail wraps from rear-left around bottom-front to right side. Points local: (-.3,.3,-.1) → (-.15,.26,-.42) → (.2,.25,-.4)? hmm keep simple arc in front of body base: pts [(-0.32,0.28,-0.08), (-0.2,0.22,-0.38),(0.12,0.2,-0.45),(0.36,0.24,-0.2)] tube radius .07 taper? TubeGeometry(curve, 24, .065). Fine curled look.
Eyes closed: two torus arcs r .035 tube .008 arc π rotated so smile-down curve (sleepy) on head front face; position on head sphere surface facing +x-ish... rotate group to face camera-ish: set catGroup.rotation.y = -0.6.

Muzzle/nose tiny pink sphere? skip, ears+eyes enough maybe add nose small cone dark. ok minor.

Now finalize the shaft orientation code:
```
const sunPos=new THREE.Vector3(-2,9,-13), sunTgt=new THREE.Vector3(2.4,0,1.6);
dirLight.position.copy(sunPos); dirLight.target... (add target to scene)
const d=sunTgt.clone().sub(sunPos).normalize(); // ≈? recompute patch with new tgt: from (-2,9,-13): direction (4.4,-9,14.6)... ray through window center wc=(1.5,2.8,-4.35)? solve param s where z=-4.35: t=(-4.35+13)/14.6*.?? normalized not needed: param u where P=u*dir + sunPos... using non-normalized dir v=(4.4,-9,14.6): need z=-4.35 → u=( -4.35+13)/14.6=0.5925; point x=-2+4.4*.5925=.607,y=9-9*.5925=3.67 — is that within opening (x .4..2.6 ✓, y 1.7..3.9 near top edge ✓). Floor hit: y=0 → u=1; x=-2+4.4=2.4,z=-13+14.6=1.6 ✓ matches target — patch at (2.4,0,1.6) but I planned cushion at (2.6,.35)... move cushion to (2.35, 0, 1.5)? and rug same center. Then check desk etc fine. Patch center (2.4,1.6). Update shaft accordingly: shaft start windowCenter approx ((0.4+2.6)/2=1.5? but actual entering rays pass near x .6 y3.67... The beam volume spans whole opening; shaft quad centered from opening center wc=(1.5, 2.8,-4.3) going along dir v normalized to length ~ up to floor: t where y=0 from start: u = 2.8/ (9*?) using normalized d... simpler place shaft group at wc, orient +Y→v_norm reversed? Actually just center a long quad: center = wc + dn*L/2 with L≈6 → covers window→floor region. dn=(4.4,-9,14.6).normalize() ≈ /17.85? |v|=sqrt(19.36+81+213)=sqrt313≈17.7 → dn=(.249,-.509,.825). y from 2.8 to 0 takes u=5.5, x drift 1.37→2.87 ✓ plausible patch region ~ matches (ray offsets vary across opening but fine stylistically).
```
Orientation: create PlaneGeometry(2.1, 6); mesh.quaternion.setFromUnitVectors(new Vector3(0,1,0), dn.clone().negate())? we want plane's local +Y along dn (so height runs along beam): map (0,1,0)→dn: q.setFromUnitVectors(up, dn). Then local Z (normal) ends perpendicular to dn — could face camera or not; make two quads rotated 90° about Y(local) → cross ✓. Position = wc + dn*3 (center at L/2=3 down the beam... but should start AT window: center offset 3 with height6 spans wc..wc+dn*6 → bottom beyond floor slightly, alpha fade handles).

alphaMap gradient canvas: vertical white→transparent→? want bright near top(window) fading to ~.15 at floor? plus soft edges horizontally—canvas radial/linear combo: draw linear gradient along v (top opaque .9→bottom 0), and also horizontal edge feather via second pass with destination-in using horizontal gradient. Do simple: for x,y manually create gradient overlay: fill vertical grad, then apply 'destination-in' with horizontal center-bright gradient? that would erase top/bottom edges... acceptable: final alpha = vertical * (feathered sides). Implement with two-pass ctx globalCompositeOperation. OK.

Shaft material: MeshBasicMaterial({color:0xffdfae, transparent:true, opacity:.16*(1-t), alphaMap, depthWrite:false, side:DoubleSide, blending:AdditiveBlending}). Animate opacity in tick (also store base .16; at day maybe pulse none). Also render order after opaque fine.

Dust points region: box around beam lower half: positions random x∈[0.8,3],y∈[.2,2.4],z∈[-1,2]; drift via time. opacity .5*(1-t)... also at night maybe near lamp glow skip.

Night sky visible changes: window is on back wall facing -z; camera sees interior side of window i.e., the opening shows sky plane ✓ since cutaway front (+x/+z) open and camera looks from +z toward -z sees window from inside ✓.

Also add subtle "godrays only day".

Now write final file mindfully. Also handle pointer events for click detection with renderer.domElement listeners; Raycaster against lampParts (gathered meshes list, including shade cone open-ended — raycast works on both sides? ConeGeometry material side FrontSide default; use DoubleSide for shade). Bulb inside may be blocked by shade from some angles — include a generous invisible sphere hitbox around shade+base for easy clicking: Mesh(SphereGeometry(.45), invisibleMat) at shade pos, visible=false won't raycast if visible false? Raycaster ignores invisible? It tests objects regardless of visible? THREE's raycast checks... Mesh.raycast doesn't check visibility; intersectObjects has no filter except layers—but common wisdom: invisible objects still intersect (unless you filter). Actually Object3D.visible=false only skips rendering & default recursive... Raycaster.intersectObject(object, recursive) — it does not skip invisible. I recall Raycaster ignores hidden? There's no built-in skip. To be safe use material transparent opacity 0 with depthWrite false and visible true, but that renders nothing anyway; or keep hitbox as the shade itself (visible). Simplest: raycast against array of lamp solid meshes; shade cone DoubleSide → clickable ✓ plus pole/arm spheres/cylinder ✓ enough target area at zoom.

Cursor hover check each pointermove sets canvas style cursor.

Now compose final code. I'll write it out.

Clock hands on wall clock: cylinder r .3 depth .06 white face + rim torus; two thin boxes as hands rotated static (like 10:10) ✓ at back wall left segment x=-2.2,y=3.3, z=-4.17 facing +z.

Frames: back-wall right segment center x≈3.55: frames at (3.2,2.9,-4.16) size .5x.65 and (3.9? within segment 2.6..4.5 ✓) — two frames different sizes with colored inner "art" planes (tiny canvas art = solid colors w/ simple shapes? just pastel colors + circle mesh overlay). Left wall frame above shelf facing +x at (-4.17,3.6,-1.2)? wall height 4.8 ✓ but bookshelf top 3.1 fine.

Plant: pot cylinder r .22 h .3 at (3.9,0? y .15, -3.6); leaves: 6 elongated flattened spheres/cones rotated around — use ConeGeometry(.07,.7) tilted outward various rotations color green; plus center tall one. OK.

Chair build: group at (-0.8,0,-1.5), rotY = Math.PI + .2 (facing desk/-z... desk is behind chair toward -z from chair? Desk z=-3.1 < chair z=-1.5 so facing -z ✓ default orientation front? Build symmetric-ish with backrest at +z side.)
- seat box (.72,.07,.7) y .78? legs 4 boxes (.07 sq, h .78) at ±.3; backrest: two uprights from seat up .55 at z=+.32, top rail box. wood color.

Rug: CircleGeometry(1.35) with ring texture? Use MeshStandard circle + inner circles (two flat cylinders h .02 radii 1.35 & .95 colors dusty teal & cream). receiveShadow ✓ y=.01/.015.

Alright — also add small side table next to cushion? skip, enough props: shelf, desk, lamp, chair, cat+rug+cushion, plant, jar+brushes, floor book stack, clock, frames, window, mullions, baseboards, plank floor. 

Time to write. Keep code organized with comments. Watch string lengths; go.

One more check — OrbitControls azimuth limits: initial spherical theta = atan2(offset.x, offset.z) = atan2(11.6, 11.6)=π/4 ✓ range ±0.55 rad ≈ 31°. Good — can't orbit behind walls.

Zoom via controls with OrthographicCamera: yes supported (dolly → camera.zoom), needs minZoom/maxZoom set on controls ✓ and updateProjectionMatrix handled internally? OrbitControls sets camera.updateProjectionMatrix() after zoom ✓.

Tone mapping + alpha background OK.

Let me write the plank canvas texture: 512², planks along x: draw horizontal rows? Plane rotated -π/2 about X; UV maps... whatever direction, fine. Base fill '#b78a5f'; for i rows of plank seams every 42px draw dark line rgba(90,60,35,.55) width 2; plus per-row slight shade rect overlay alpha .06 alternating; grain: 300 short strokes random light/dark low alpha. Set texture wrap repeat (2,2)? repeat maybe (1.6?) set repeat.set(2,2) for finer planks... plank spacing then smaller ✓ fine anisotropy = renderer.capabilities.getMaxAnisotropy().

Wood side material for base: canvas similar darker? Just MeshStandard color #5f4330 rough .85 with subtle noise bump skip. Maybe add slight bevel: skip. Add thin edge trim? ok.

Base also receivesShadow ✓ castShadow true (onto nothing, fine).

Also make walls double-cast: wall segments castShadow true; light patch through window requires the shadow camera to include both sun and wall — yes.

Check dirLight.shadow.camera bounds ±8 covers room(9 wide) projected along light dir maybe need 10: set left/right/top/bottom = ±9, far 45? distances: light at (-2,9,-13), scene extents ~ up to (4.5,,4.5): distance from light plane... near .5 far 60 safe with mapsize 2048 blur acceptable; bias -0.0005 normalBias .03.

Write final answer now. Also include `controls.update()` in loop, damping ✓.

Emissive for window "glass"? maybe slight glass plane transparent opacity .06 white — adds subtle reflection feel; add MeshPhysical? keep simple: none (open pass-through better for light). Skip glass.

Moon + stars positioned relative to sky plane at z=-5.2; sky plane size 4.6×3.6 center (1.5,2.8,-5.2). Stars random x∈[-0.7..3.7]? within plane area: local coords around center ±(2.1,1.6): place star meshes at z=-5.15 with positions computed world = center + offsets; but only visible through opening (x .4..2.6,y1.7..3.9) so concentrate stars there: x∈[0.5,2.5], y∈[1.8,3.8]. Moon at (2.1? ) inside opening view from camera... From iso camera looking -z-ish, visible portion of sky plane through opening shifts; keep moon around (2.2, 3.4) hmm parallax: viewing angle means line through opening top edge hits sky lower... fine approximate; put moon center (1.9,3.2), stars spread over the whole window rect plus margin.

Hills: two big circles (r 1.6 & 2.2) color #6f8f6a darker at night? use MeshBasicMaterial with per-mode lerp too: day sage green #7fa07a → night #1c2b33. Place so their tops ~ y 1.9-2.2 crossing lower window view (opening bottom edge y=1.7): circle centers y≈ .4 x .8 & x 2.4 z=-5.18 → arcs peek in opening ✓ lerp colors with t.

OK write.

function mat(c, r=.9, opts) => new MeshStandardMaterial({color:c, roughness:r, metalness:0,...})

Now writing the final HTML. I'll be careful about syntax throughout. Estimated ~600 lines. Let's go.