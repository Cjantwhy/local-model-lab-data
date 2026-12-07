Build a single HTML file containing Three.js. A dollhouse-style cutaway of a room — let's pick a pottery/ceramic artist's studio, or an illustrator's workspace. Make it rich: walls (two sides), floor, desk, shelves, tiny furniture, lamp light, window with warm light coming in, small interactive elements (e.g., clicking the kiln lights up and the pot spins, turning on the desk lamp changes lighting, etc.). Add OrbitControls for rotation, and maybe a subtle auto-rotation too.

Interaction ideas: click the desk lamp to toggle lighting; click records to switch sound? No audio files... could generate tones with WebAudio but skip it. Clicking the turntable/potter's wheel starts the spinning animation, or clicking a radio... let's do this: clickable objects — desk lamp toggles warm light, ceiling pendant also toggles?, potter's wheel spins and clay forms; maybe clicking a cat wakes it up (tail wags). Provide an HTML overlay with hover tooltips.

Design: A cross-section of the room with two walls meeting at the back corner, floor slab visible like a miniature diorama block on a "desk" — might place it on a simple desk surface with subtle grain? Prompt: "miniature studio atop a desk." Could add a big wooden plane as the "desk," with the diorama box sitting on top. Nice touch: title card.

Implement in Three.js module + importmap. Use shadows, ACES tone mapping, soft light from window (rect-ish via directional), warm point light for lamp.

Scene contents (potter's studio):
- Diorama base: a wooden slab beneath the room block.
- Room: floor with tile pattern (canvas texture or geometry grid — use canvas-generated textures for tiles/wood). Generate textures procedurally on canvas: wood planks, wall paint, tiles. That boosts detail without external images.
- Two walls: back-left and back-right; one wall has a window with a night sky visible? Window could show gradient light. Or the window is open to an evening blue backdrop, warm interior = cozy. 
- Furniture: desk/table with pots, shelves lined with various vases (lathe geometry!), potter's wheel, stool, kiln maybe, plants, rug, pegboard with tools on wall, picture frames, mug, jars of brushes, stacked boards, ladder or crate, cat sleeping on a shelf, hanging light bulb.
- LatheGeometry for pots gives good shapes.

Interaction: raycaster hover highlight (emissive), click actions:
1. Potter's wheel pedal — start spin: wheel and clay rotate, clay scales into vase shape over a few seconds? Fun but complex; simpler: spinning with slight wobble.
2. Desk lamp toggle (warm point light on/off).
3. Cat: click → tail swishes, ears twitch... or the cat curls up/stretching animation. Simpler: tail wag + "meow" text bubble? Let's stick with just the tail wag.
4. Radio toggles a small EQ bar animation.

Keep 3 interactives: lamp, wheel, radio. Or record player too. Overlay description UI listing clickable items; hover highlights and cursor pointer.

Camera: near-isometric orthographic? OrbitControls works with perspective camera too but iso feel needs narrow fov or OrthographicCamera. Use OrthographicCamera for true isometric look; OrbitControls supports ortho zoom via zoom property. Good.

Lighting: ambient/hemisphere low, cool blue directional from window (moonlight/evening), warm lamp point light, small emissive bulbs. Background dark studio gradient with subtle vignette — CSS radial gradient on body, renderer alpha or scene fog color. Add a big soft "desk" plane that receives shadows.

Add gentle idle animations: plant sway? dust particles floating in light (points). Slow auto-rotate until user interacts.

Let's write code carefully and compactly but detailed. Target ~600-800 lines.

Procedural textures via canvas:
- Wood floor planks texture
- Wall subtle plaster
- Rug pattern maybe simple color with border

Pot shapes: function makeVase(profile points) using LatheGeometry, glaze colors.

Wheel animation: wheel disc rotates; clay mesh is a small lump (scaled sphere); while spinning the clay slowly rises into a cylinder — animate scale y and radius slightly. On off-state it stays. Maybe clicking again resets. Fine: click toggles spin + clay morphs into a pot over 6 sec, then stops? Simplify: toggle spin; when on, wheel spins fast with slight wobble; that's the interaction.

Lamp: point light + bulb emissive, glow sprite (canvas radial texture). Toggle intensity smoothly lerp to target.

Radio: little box with knob; toggling it moves a needle and shows an animating equalizer of tiny bars? Simplest: on toggle the little speaker grille... hmm, do a "record player" instead: click → disc spins + tonearm swings in. Easier visual read. Let's make radio: two knobs turn (rotate), small red light comes on.

Cat: sphere body + head, ears cones, tail curve — animate tail wag on hover/click? Make cat a 4th interactive with a quick "stretch" squash animation and eyes... skip eyes closed/open; just tail flick always slow animates, click = happy hop. Cute enough. Maybe keep scope down: interactions = lamp, wheel, radio. Cat just has ambient tail swish.

Dust particles in light shaft from window too? Add window shaft with additive transparent plane (cheap). Nice touch.

Window: on back-right wall, frame + slightly emissive pane showing evening gradient (canvas texture with sky gradient + stars + moon?). Cute: draw a small dusk sky with distant hills on the canvas. Warm interior vs cool exterior.

Pegboard tools: small shapes on board (brushes = thin cylinders, ribs). Keep modest.

Shelves with pots (lathe), stack of crates/bowls, hanging plant from ceiling? A shelf mounted plant.

Text overlay: top-left title "The Glazehound Studio — a miniature pottery atelier", bottom hint "drag to orbit · scroll to zoom · click highlighted objects". Interactives get pointer cursor and slight emissive pulse.

Sound: skip (no audio requirement; could do a soft blip on radio toggle with WebAudio oscillator? adds delight without files... allowed since no external file. Maybe add subtle click synth tone on interactions, guarded by user gesture.) Add small blips — low risk. Actually keep it minimal to avoid complexity; let's do one tiny WebAudio "click/tick" via AudioContext created lazily. Fine.

Implementation plan (module script):

- Init renderer with shadowMap PCFSoft, outputColorSpace SRGB, toneMapping ACESFilmic exposure 1.1.
- OrthoCamera: frustum size ~ based on aspect; position (10,8,10) look at center of diorama (~ y=2). OrbitControls target (0,1.6,0), enableDamping, min/maxPolarAngle limited so can't go below floor, zoom limits, autoRotate 0.4 until pointerdown.
- Desk: big rounded box wood texture? Use MeshStandard with canvas wood grain; plane extends beyond diorama. Also a soft shadow-catcher — the desk receives shadows. Add subtle vignette in CSS behind.
- Diorama base slab: like a thick plinth (box) beneath room floor, painted edge maybe whitish. Room footprint 6×6? Let's say W=5.6 (x), D=5.6 (z), wall height 3.4. Back walls at x=-W/2 and z=-D/2 sides (so from iso camera looking +? we position camera at (+, ,+) so back corner is (-x,-z). Good: walls along x=-w and z=-d.)
- Cutaway edges: show wall thickness — make walls boxes with visible top cut edge; add a small trim cap (lighter color) on the open top face for that "cut" dollhouse look. Nice detail.

Floor texture: planks along x. Walls: warm cream plaster, maybe two-tone paint bottom wainscot? Simple: single warm color + noise texture.

Lighting:
- hemi (0x8fa3c8 sky, 0x3a2f28 ground, 0.5)
- directional "dusk" from window direction through window opening... actually the light coming in: cool blue dir light low intensity from outside, casts soft shadow into room. Place at (-6? outside the -x wall...). Window is on back-right wall z=-D/2; dusk enters through it toward +z slightly downward direction. dirLight position (1.5, 4, -8) target inside — but the wall would block since walls cast shadows. To fake shaft of light coming in: put a spotlight from outside through window with penumbra; walls have holes? Wall is solid box; need actual hole for light to pass. Build z=-D/2 wall as segments around window opening (four boxes). Then directional/spot can shine through real gap and we get nice pattern on floor! Nice touch: place cool rect-ish SpotLight outside the window pointing inside, low angle → pool of light patch on floor. Plus emissive sky texture in window plane.

Lamp point light: warm 0xffb066 on desk lamp, intensity toggle; shadows maybe (one shadow-casting spot is enough for performance). Lamp with castShadow true small map 512 fine. Total shadow lights: window dir + lamp = ok.

Dust particles: Points inside shaft area drifting slowly.

Glow sprites for bulbs/lamp.

Raycast interactables list: each has an onClick and hover highlight (store original emissive). On pointermove raycast; set cursor.

Wheel spin: rotate group.z? Wheel axis vertical → rotate y... potter wheel: horizontal disc spinning around Y, pedal at base. Spin with wobble ±0.03 rotation.y when active; clay morphs into vase via lerp of scale/shape: keep two meshes (lump & small lathe vase) crossfade scale during spin time? Simpler and cute: lump slowly stretches upward (scaleY up, scaleXZ down), then "finished pot" pops on turntable... Let's do this: clay mesh with morph by scaling to a cylinder; when active grows over 8s from lump → tall shape, then holds. On off it stays as-is. Good enough.

Radio: box with two knob cylinders and a speaker (canvas texture circles) + small emissive dot. Toggle → knobs rotate to new angle over time, red light on, add subtle "vibration" jitter? plus tiny equalizer... skip eq; add a spinning tuner dial glow. Also play soft synth chord via WebAudio — fun! When radio on: gently looping arpeggio using oscillators (gain very low). Risky for annoyance but it's opt-in via click default off. Implement simple pentatonic pluck loop with setInterval-like scheduling in animation timing. Keep small: schedule notes via AudioContext time each beat while radioOn. OK, doable ~40 lines.

Cat ambient tail swish sin.

Auto-quality: keep poly low; fine.

Let's write code now. Careful about length but rich. Structure helpers: mat(color, rough), box(w,h,d,mat), etc.

Texture functions:
- woodFloorTex(): canvas 512, horizontal plank rows with varied brown, grain lines, gaps. Repeat on floor.
- plasterTex(baseColor): noise speckle over base color fill.
- skyTex(): vertical gradient dusk (deep blue → orange near horizon) + stars + hill silhouette + moon circle.
- radioGrille: skip texture, use geometry circles? Use small dark cylinders as knobs and thin boxes for grille slats — cheap detail.

Pots: lathe profiles array; colors from palette (celadon, terracotta, cream, cobalt). Place on shelves, floor cluster, sill.

Shelf unit: wall-mounted 2 planks with brackets + items. Pegboard near desk with tools: brushes (cylinder+cone tip), sponge (box), rib (torus segment? just curved box — thin torus ok).

Desk: top box + 4 legs; on desk: lamp (arm segments, shade cone, emissive bulb sphere, glow sprite), mug with pencil cups?, small stack of papers, tiny finished vase. Stool near wheel.

Kiln in corner? adds narrative but big; maybe a small "test kiln" — box with stripes and door lines, blinking indicator light! Cute: little green/red dot pulsing = "kiln is running". Add slow pulse emissive. Good ambient life.

Hanging bulb over center: cord + shade cone + warm point? Keep lighting budget: lamp point (shadow) + window spot (shadow) + hemi + small non-shadow point for the ceiling bulb? Maybe make ceiling bulb the main warm light (point, shadow off), and desk lamp adds accent on toggle. Fine.

Rug: circle mesh flat, two-tone rings via canvas texture or two circles. Use RingGeometry stack? Simplest: CircleGeometry with a radial ring canvas texture. OK small canvas.

Plant: pot + leaves = several bent cones? use spheres cluster (monstera-ish blobs) — acceptable at miniature scale. Shelf plant with trailing leaves as chains of small spheres going down. Cute.

Frame on wall: box + inner colored plane, three frames with abstract canvases (canvas textures with simple shapes). Adds lean-in detail.

Baseboard trim along walls. Small vent? Maybe skip.

Interactions summary UI bottom left chips: "Lamp", "Wheel", "Radio" state indicators updating ("on/off"). Good for discoverability plus hover outline pulse. Hover effect: scale? emissive boost via material.emissive add. Save baseEmissive per mesh; on hover set emissive 0x332200 style. Interactables are groups so raycast children recursively, map to root group by userData.rootId.

Ortho camera zoom limits: minZoom .6 maxZoom 3. Resize handler updates frustum.

Autorotate until first pointerdown; re-enable after idle too? Just stop permanently on interaction... or resume after 20s idle — nice touch, implement lastInteract time; controls.autoRotate = (now-last>15000).

Write HTML skeleton with importmap and overlay CSS: serif title font from Google fonts? load "Fraunces" via link. Fine.

Time budget fine. Let's write final code now, being careful of syntax errors. Estimate ~700 lines; acceptable.

Key numbers:
Room W=5.6 (x is -2.8..2.8), D=5.4 (z -2.7..2.7). Wall thickness .18, height 3.3. Floor slab thickness .3 top at y=0 so floor top surface at y=0: place slab centered at y=-0.15, room contents above y=0. Base plinth beneath: bigger box under slab? Desk is the ground; diorama base = wood-look slab (like a physical model). Make the slab painted white edge with floor texture on top face — use multi-material for BoxGeometry? Simpler: slab box in cream + separate thin plank-textured plane at y=0.001 on room interior area only, walls sit on it. Good.

Back walls: wall A along x=-2.8 (from z -2.7 to 2.7), wall B along z=-2.7 with window hole. Camera default position around (7.5, 6.5, 7.5). Window in wall B at say center x=0.9, width 1.4 height 1.3 sill y=1.0..2.3. Build wall B: pieces: left segment x=-2.8 to windowLeft; right segment; below window; above window. Compute with boxes.

Wall thickness .18 centered on line z=-2.7? put inner face at -2.7. Window frame: 4 white thin boxes around opening + mullion crossbars; sky plane behind outside (z=-2.9) slightly larger emissive MeshBasicMaterial with sky texture. Also outer sill board.

Spot for moonlight/dusk: place outside window at say (0.9+?, ...) actually cool dusk from outside: position (1.6, 3.4, -5.5), target on floor inside (-0.2, 0, 0.4)? Angle through the window — will get patch shape. intensity ~2.5 color 0x7f9fd8? Dusk warm-cool mix: use cool blue for contrast with interior warmth. Shadow camera tuned tight-ish (SpotLight shadow bias -0.0005).

Ceiling bulb at (0,2.6? no ceiling — dollhouse cutaway is open top!). No ceiling! So bulb hangs from... nothing. Skip ceiling light; instead warm ambient comes from lamp + wall sconce? Put a floor lamp or hanging string lights along the two walls (small emissive spheres on a catenary) for cozy glow without needing ceiling. String lights: little points of light along wall A near top, emissive bulbs, no shadow — charming and adds "lean-in." 

Warm base ambient: hemi with warm ground; plus point light center-top intensity moderate castShadow false, color 0xffc78a to simulate general warmth ("ambient practical"). Plus lamp toggle adds a focused one. Good.

Wheel position (0.9? front area) let's plan layout:
- Desk along wall A (x=-2.8): desk facing +x at x≈-1.9, z from -1.4..0.6 or so. On top of it lamp etc. Above desk pegboard on wall A.
- Wall B window is at x≈0.9 area... wait wall B spans in x; desk under? Put shelf above desk (wall A). Window at positive x, sill plant.
- Wheel around middle-right: (-0.2? ) let's put wheel near center-front (-0.3, 0, 1.2), stool beside it, rug underneath.
- Kiln in corner front-left: (-2.0, 0, 1.8).
- Radio on crate at right side near window wall: (1.9, .5?, -2.2) atop a small stool/crate at (2.0, 0, -2.1).
- Cat sleeps on kiln top? or on rug by wheel — cat curled on round cushion (-1.2, 0, 1.6)? On windowsill? Let's do cat bed cushion near right wall front corner (2.1,0,0.9), with curled-up cat.

Cat build: flattened body sphere, head sphere, two cone ears, tail = curve of small spheres animated by group rotation; all dark grey color. Tail pivot group rotates sin z. Click cat → hop + ear wiggle? Let's make cat interactive too: click toggles "awake" — sits up (head rises, eyes?) Simpler: click triggers a quick "stretch and meow" squash animation over 1s with soft synth meow? Meow synthesis is tricky; just do squish anim. OK cat = fourth interactable, label "Studio Cat".

Given complexity, keep code organized. Writing now.

Some helpers:
```js
const M=(c,r=0.85,m=0)=>new THREE.MeshStandardMaterial({color:c,roughness:r,metalness:m});
function B(w,h,d,mat,x,y,z,parent){...}
```

Lathe vase profile helper:
```js
function lathe(pts, mat){ const v = pts.map(p=>new THREE.Vector2(p[0],p[1])); return new THREE.Mesh(new THREE.LatheGeometry(v, 24), mat); }
```
Give profiles.

Clay morph: clay mesh is a scaled sphere; when wheel active over time, lerp to vase-like scale (y up). Use lathe lump shape with scale animate — acceptable.

Radio knobs rotate target angles on toggle. Red LED emissive intensity toggles.

Audio: 
```js
let actx; function blip(f=600,d=0.07,gain=0.05){...}
```
Radio loop: while radioOn, schedule pluck notes: in animate use ctx.currentTime and a nextNoteTime var to compare each frame.

Pentatonic freqs around A minor pentatonic [220, 261.6, 293.7, 329.6, 392]. Pluck = triangle osc + gain envelope exp decay. Add slight random octave for variation. Volume low 0.04.

Dust: BufferGeometry with ~80 points inside shaft region near window path; drift slowly upward-ish loop; additive, size attenuation, opacity .5 color 0xaabbee... maybe warm dust instead. PointsMaterial map? round sprite canvas texture — create small radial texture. OK reuse glowTex.

Glow tex canvas: radial gradient white→transparent.

Vignette: CSS overlay div with radial-gradient, pointer-events none. Renderer alpha false; scene background = color 0x0e1420? Desk plane is big; background beyond desk shows in upper corners — set scene.background gradient? Use large sphere backdrop or just dark solid + fog. Solid dark blue-grey + subtle CSS won't help if canvas opaque. Instead: make renderer alpha:true, transparent clear, body has radial gradient bg. Nice. Shadows on desk plane still fine (shadowMaterial-ish via MeshStandard receiving). Desk wood texture standard material receives shadows. Good with transparent background.

Contact grounding too: soft dark radial decal under diorama slab? The desk + shadow from spot/lamp gives shading; also add subtle AO disc texture plane under the plinth (dark circle gradient, opacity .35) — grounds well. Make a canvas shadowTex used for that.

OrbitControls import from addons.

OK let me write code now carefully.

Wall construction detail with trim cap: on top edge of walls and cut vertical edges add thin box "cut face" slightly wider than wall thickness in lighter color (like #e8dcc8) to indicate cross section. Simplest: separate caps: for each wall, a box at y=height+0.01 covering the full length with width = t+0.04, colored clay/pink like architectural cut hatching? Use soft coral #d9a08f? Actually many dollhouses use white trim; let's go warm cream cap #eadfce. Plus maybe thin red "cut" lines? keep cream.

Wall A top cap: box(t+0.06, .05, D) at x=-2.8? walls centered on line: put wall A centered x=-2.8-... let's set interior extents: floor region x ∈ [-2.71, 2.71]. Wall A: BoxGeometry(0.18, H, D+0.36?) hmm corners: wall B spans full width including corner: length W+0.18*? Simplify: wall B (back, along z=-2.7): size (W + 0.18*2?, ...) — let's do: floor interior W=5.4 D=5.4; walls: A centered x = -2.7-0.09 = ... ugh.

Concretely: Interior spans x:[-2.7,2.7], z:[-2.7,2.7]. Wall thickness t=.18, height H=3.3.
Wall A (left): center (-2.7 - t/2, H/2, 0) size (t, H, D + t), z from -2.7-t to 2.7 → depth 5.4+.18=5.58 centered at z = -t/2? If we want wall A to cover z∈[-2.79, 2.7], depth 5.49... Simpler: Wall B covers full x extent [-2.7-t, 2.7]?? Overthinking — use symmetric: both walls length covering corners overlap slightly (boxes intersecting is fine visually).
Wall A: size (t,H,D+ t)= (.18,3.3,5.58) centered at (-2.79? ) center x=-2.7-0.09=-2.79? then interior face at -2.7 ✓. Center z=0 with depth 5.58 covers z ±2.79 — front edge sticks past floor front? Floor slab should match: slab size (5.58+?, ...). Let's define everything relative:

t=.18, H=3.3.
Inner region I = 5.4×5.4 with x,z∈[-2.7,2.7].
Slab: covers interior + wall footprints: size ((2.7+t+?)... Just make slab 6.0 × 5.9? Let's define slab: x from -2.88-0.12 margin to 2.7+0.35 (open sides extend a bit as a "cut" display edge?). Honestly easiest: slab is symmetric: outer footprint = interior + walls on two closed sides + small lip .25 on open sides:
minX=-2.88, maxX=2.95; minZ=-2.88, maxZ=2.95. Slab box size (5.83,.3,5.83) center ((maxX+minX)/2 -? ) = (0.035?,...) centerX=(−2.88+2.95)/2=0.035, similarly z. Ok good: slabB(5.83,.3,5.83, creamMat, .035, -.15, .035).

Floor plank plane at y=.002 size 5.4×5.4 center (0,.002,0)? Interior is x -2.7..2.7 yes centered at 0 minus? interior center x=0? interior [-2.7,2.7] centered at 0 ✓ walls sit on top of slab: Wall A center (-2.79,1.65,0) size(.18,3.3,5.76) z range ±2.88 ✓ matches slab min/maxZ=-2.88/2.95? front sticks out .07 — let me set slab Z max 2.88 and X max 2.88 too then: slab size (5.76,.3,5.76) center (.0,.? ) minX -2.88 maxX 2.88 → center x=0! symmetric ✓ but open sides have no lip... add slight overhang looks better; whatever — let's keep flush clean look and give slab edge color cream + darker base plinth below (like a model on stand): second box (6.1,.25,6.1) dark walnut beneath, giving pedestal. Nice "miniature atop desk" = pedestal atop wooden desk.

Wall A: center x=-2.79 z=0 size(.18,H,5.76).
Wall B: along back? which wall gets window — wall on the -z side: center z=-2.79 size(5.4?,H,t) but corners overlap with wall A; make wall B x from -2.7 to 2.7 length 5.4 → corner covered by wall A ✓ (wall A spans full). Wall B pieces around window:
Window opening: x∈[0.3,1.8], y∈[1.05,2.35] on wall B (z=-2.79 center). Pieces (size in x,y,t):
- left: x from -2.7 to .3 → w=3.0 center x=-1.2
- right: 1.8..2.7 → w=.9 center 2.25
- below: y0..1.05 at window span: w=1.5 h=1.05 center (1.05, .525)
- above: y 2.35..3.3 h=.95 center(1.05,2.825)
All size d=t centered z=-2.79.

Cut caps on top of walls: A cap box(.26,.06,5.76+?) cream at y=H+.03; B cap similar but pieces spanning x -2.7..2.7 w 5.4 (+ overlap to corner OK) — plus cap on front vertical cut edge (open ends) at x=2.7 end of wall B: box(.06?...) skip caps on vertical edges maybe, top caps + slightly darker wall paint is enough. Also thin baseboards along interior faces A & B (dark wood).

Window frame: white boxes around opening inside face; mullion cross thin bars. Sky plane at z=-2.95 size(1.7,1.4) MeshBasic skyTex at (1.05,1.7,-2.98), plus subtle glow sprite behind? Add faint blue point light outside? Spot handles it.

Sill: box(1.6,.05,.3) white protruding inside y=1.03, z=-2.68 top... place at (-?) center (1.05,1.04,-2.6). Plant pot on sill + small vase.

Dusk spot: from outside toward window through: position (1.6? , 4.2, -6.5) target (-0.3,0,0.9): direction goes through opening and hits floor/rug — angle check: passes through wall B plane z=-2.79 at parameter... start (1.6,4.2,-6.5), end(-0.3,0,0.9). At z=-2.79: t=( -2.79+6.5)/(0.9+6.5)=3.71/7.4=.501 → x=1.6-1.9*.501≈0.65, y=4.2*(1-.501)? y=4.2+(0-4.2)*.501≈2.09. Window is at x .3..1.8, y 1.05..2.35: point (0.65,2.09) inside ✓ good, will get a shaft patch on floor to back-left. Angle of spot: about atan? distance from position to window ≈ sqrt(2.25+4.4+13.7)? Set angle .28 rad penumbra .5. intensity maybe 60 (physical light in newer three?). r170 uses physically correct lighting default; SpotLight intensity is candelas — need large values with distance/decay. Use decay=1.2? Safer: set spot.decay = 0 and use legacy-ish behavior: with decay 0 no attenuation, intensity ~3 works like old times. Similarly point lamps: decay 0 or high intensity. Let's explicitly set decay to avoid guesswork: lamp point light decay=1.5, intensity maybe 8, distance 6; ambient spot decay 0? Actually simpler: renderer.useLegacyLights removed in r170? Legacy lights removed (r165? — useLegacyLights deprecated & default false; still exists until r16x). With physically-based: PointLight intensity is candelas; a point light at distance ~2m with intensity 5 gives 5/4=1.25 — usable. Let's tune values reasonably: hemi .45, dir? window spot intensity 20 decay 1.2?, lamp 6 warm distance 7, ambient fill via hemi enough + small ambient light .15.

For safety and consistency I'll use intensities that look good under default physical: HemisphereLight(0x9db4d8, 0x54463a, 0.6), AmbientLight? skip; warm PointLight at (0,2.6,0) decay 1.6 intensity 6 color 0xffc184 for "practical" glow; lamp light on toggle same but smaller + spot down from shade maybe. Window spot: SpotLight(0x93aee0? dusk blue 0x8fa8d8), position (2.2,5,-7), target (-0.4,0,1.0), angle .3, penumbra .6, intensity 25, decay 1.1, distance 20 — will produce ~25/d² at floor; d≈9 → .3 too dim. Ugh physical falloff is harsh for far spot. Use decay=0 for window (no attenuation, like directional-ish) with intensity 1.6? decay 0 keeps constant. Let's do: window SpotLight decay 0, intensity 2.2. Lamp point: decay 0 distance 5 intensity toggle 0→1.4? PointLight with distance & decay 0 = constant inside then cut... acceptable soft. OK use decay 0 everywhere for predictability; tune intensity modestly (hemi .6).

Shadows: window spot castShadow true, mapSize 1024, bias -0.0004. Lamp point castShadow true mapSize 512 (point shadow is cubemap cost OK small scene) — maybe restrict: lamp is toggleable; leave shadow off for perf and use just glow. Actually a warm shadow from lamp adds coziness; enable with 512, near .1 far 8.

Bulb string lights: along wall A near top (y≈3.0), points sagging in three catenaries; each bulb small emissive sphere r .035 + wire as Line? Use TubeGeometry along a CatmullRom curve for the wire — thin, dark color. Bulbs alternate warm colors, subtle pulsing emissiveIntensity? Static OK + maybe slow shimmer sine offset. Also add glow sprites.

Pegboard on wall A above desk: board box(.05?,...) on interior face x=-2.7: pegboard size (z 1.6 wide? ) orientation: plane facing +x: BoxGeometry(.04, .9, 1.6) at (-2.68, 2.0, -0.4). Tools hang on it: brush = small cylinder rotated, sponge box, rib = flat torus arc (TorusGeometry(0.07,0.015, 8, 16, Math.PI)) placed with rotation. Also a tiny scissors? skip.

Desk: top at y=1.0? Desk height .95 miniature-ish relative... whole room H=3.3 units; furniture real scale: desk h .74 etc — use roughly realistic meters: floor plan 5.4m is large for "mini studio" but fine visually (it's a diorama). Use realistic: desk top y .76, wheel ~0.5 stool .45, kiln 1.1 tall, cat .25 long. With walls H 3.3 — proportionally OK? Real rooms 3m high, 5.4 wide is generous studio; fine.

Desk against wall A: top box(.7?,) orientation desk facing +x, length along z 1.9: top size (.6,.05,1.9) center (-2.7+.3=-2.4? ) let's do x=-2.38 (with .02 gap from wall interior -2.7 → top from -2.68..-2.08). Legs four small boxes/cylinders dark wood. On desk:
- Lamp at (-2.45,?, -1.0): base cylinder, arm 2 segments thin cylinders angled, shade cone opening downward toward desk with bulb emissive sphere + glow sprite; lampLight point at shade position; also a small spot? Just point is fine.
- Mug (cylinder + torus handle) with brushes in it (3 thin cylinders tilted).
- Small stack of papers (thin boxes slightly rotated), tiny celadon vase, maybe phone? skip.
Stool before desk: cylinder seat + 3 legs at (-1.9,0,-0.5)? tucked partially under desk.

Pegboard above desk y center 2.0 z -0.4 spans z -1.2..0.4 — desk length z -1.35..0.55 ✓ (top center z=-0.4 size z 1.9 → -1.35..0.55) let's set that.

Shelf on wall B left of window: two planks at x -2.3..-0.3? Wall A or B? Above desk is pegboard; add plank shelf above y 2.7 with pots row + trailing plant on wall B (back). Plank boxes(1.6,.04,.28) z=-2.56, y=2.6 and maybe another at 2.0? One plank enough + brackets.

Kiln front-left corner: box(.9,.85,.9) metal grey with rounded? box fine, on legs, front door panel inset lines (thin dark boxes), top lid slight overhang, pipe cylinder up the wall? Pipe to corner and out — but no walls in corner... put pipe going up to height 2.4 with a cap. Blinking indicator small sphere emissive green pulse + tiny label? Add "dial" circle.

Radio on crate near front right (1.8,0,-2.0): crate box(.5) wood slats (frame boxes), radio atop y .5+: body box(.5,.3,.2) rounded? use plain with slight bevel illusion: main box + darker inset front; two knob cylinders at front face, handle torus on top?, speaker grille = 6 thin horizontal dark boxes. LED sphere red emissive toggleable.

Wheel center (0.1,0,0.9): base box(.5,.35,.4) grey, column, wheelhead disc cylinder r .28 h .04 at y .55 metal + splash pan tray torus/cylinder ring; clay: lathe lump scaled; seat? potter stands — add stool nearby instead... potters use stool with back — simple 3 leg round stool offset (-0.1? ) place stool at (0.1,0,1.7)? or wheel faces desk area and wheel is front. Whatever.

Rug: circle r .9 at (0.1,0.012,0.9) under wheel area with ring texture; clay bucket nearby cylinder + water?, tools board lean against wall A? small shelf of sponges.

Cat bed right front corner (2.0,0,1.7): round cushion = squashed torus? Squashed sphere + smaller inner disc; cat on top curled: body flattened scaled sphere r .16 at y .1 with head sphere .09 offset, ears cones, tail: chain of 5 small spheres parented to a pivot group at back curving around; color #4a4a52 with white chest? Single color + darker stripes maybe skip.

Frames on wall A right section (z 1.0..2.2): three frames sizes .3-.45 with canvas art textures (miniature abstract: arcs, blobs in palette colors) at y ~1.9-2.3. And a small round clock? Clock is nice ambient detail (ticking hands!). Add clock on wall B left upper (-1.6? ) circle + 2 hands rotated by real time — slow rotate minute hand = life. Cute lean-in. Place on wall A right side above frames maybe: circle cylinder white face r .18 + rim torus dark, hour/minute thin boxes rotating around z facing +x. Rotate at actual rate (real clock speed; minute hand imperceptible but hour... ok just set from Date and let tick — second hand ticks! Second hand rotation gives motion ✓).

Dust particles near window shaft region: box x -0.5..1.8, y .3..2.6, z -2.5..1 random; slow drift + wrap; opacity subtle .5 size .03 warm white additive? use normal blending with soft sprite, color 0xffe9c4 opacity .35 — visible against dark bg only where lit... fine either way.

Now interaction registry:
```js
const interactives=[]; function makeInteractive(obj,label,onToggle){obj.userData.ix={label,onToggle,hover:false}; interactives.push(obj); tag descendants userData.root=obj}
```
Hover raycast finds root by walking up parents until parent in set. Set canvas cursor pointer on hover. Hover visual: outline via scale? Add emissive pulse: traverse meshes with standard material and store baseEmissive; on hover each frame lerp their emissive toward 0x3a2c14... simpler: keep a "halo" — add invisible slightly larger? Simplest & robust: pulse a small label chip in HTML near cursor: div#tooltip follows mouse showing label ("Potter's Wheel — click to spin"). Plus brighten: traverse and mat.emissive.setHex(base).lerp? Let me implement brightness: on register collect list of materials; each frame if hover set emissiveIntensity target .35 else base. Materials need emissive color set first (emissive 0x000 default → setting intensity no effect). Give interactable meshes with shared material instances! Must clone material per interactive to avoid affecting others. Let's create dedicated materials for lamp parts, wheel parts, radio parts, cat body — fine since we build them individually.

Simplify hover: tooltip + cursor change + subtle scale-up of the root group (1→1.06 lerp) with pivot? Scaling around group origin may offset if not centered; set each interactive group's position such that its contents are near local origin and scaling is OK (slight positional shift acceptable?). Cat scaling fine, lamp base at desk — slight float weirdness... Instead just tooltip + cursor + tooltip chip in bottom UI lights up. Plus a gentle "sparkle" — skip 3D highlight; make tooltip clear. Hmm "at least one interactable" plus discoverability: also draw pulsing ring markers under interactive items (flat rings on floor/wall with subtle pulse)? Rings floating near objects: small torus at fixed offset pulsing opacity, toggle-visible? Let's add: each interactive has a glow sprite marker floating above with soft bobbing until first activation. That's charming and discoverable ✓. Marker = Sprite with ring texture (canvas circle stroke), gentle sine y-bob + pulse scale; remove after 2 activations on that item.

Tooltip div follows pointer when hovering interactable showing label.

Click behavior:
- Lamp: toggle lampOn → target light intensity & bulb emissive & glow sprite opacity animate via lerp in tick. Sound blip (click: short square wave 180Hz).
- Wheel: toggle spin; while on wheel disc rotates ~12 rad/s with ease-in; clay grows from lump toward small pot form over ~6 sec then holds; sound = soft hum? loop oscillator while spinning, gain .02 freq 70Hz + slight wobble — doable but managing stop... include a simple hum with gain envelope on toggle. Maybe skip hum to reduce risk: just blip and visual spin. Do small wheel rotation tick sound? skip. Keep: click blip only.
- Radio: toggles music loop + LED + knob rotate. Implement scheduler in tick when radioOn: if actx && t>=nextNote → pluck. nextNote += 0.4s (150bpm eighths?). Pattern: pentatonic sequence with occasional rest; triangle osc, gain envelope attack .005 decay .25, freq note*octave random 90%. Also add bass every 4th note at freq/2 sine. Volume master .12? Keep gentle at .08.
- Cat: on click → hop anim (scale squash & small jump y over .6s) + blip meow-ish (osc slide 600→300Hz sawtooth lowpass? just short triangle glide) fun. Also always tail swish; after click faster for 2s ("happy").

Idle: controls.autoRotate resume after 18s of no pointer interaction, speed .5, stops on 'start' event and any click sets lastInteract.

Kiln indicator blink + clock second hand = ambient motion ✓ dust drift ✓ string light shimmer subtle (skip maybe for perf simplicity — add tiny emissiveIntensity sin per bulb cheap).

Desk plane: large BoxGeometry(30,.5,20) top y at pedestal bottom → desk top surface y=-?. Pedestal: walnut box 6.4×.35 dark under cream slab? Layering: desk surface world y=0; pedestal on desk from y0..0.28 (dark wood); diorama slab .28... let's set pedestal top at y=.3, slab sits atop it: slab bottom .3 → slab center .45 (.3 thick) interior floor at y=.6?? then all room contents get +offset... simpler: place entire diorama as a group `room` and position it; build room internals with floor top = 0. Then room.position.y = slabTopWorld e.g., desk 0, pedestal h .25 top .25, slab thickness .3 → floor world y=.55. Set room.position.y=.55, slab built centered at -.15 locally ✓ (top face 0). Pedestal: B(6.4,.25,6.4) center y=.125 dark walnut; desk plane top at y=0 size 26×18 thickness .4 center y=-.2 wood texture repeat.

Contact shadow decal under pedestal: circle gradient r 4.6 at y=.003 opacity .5 — actually real shadows will fall on desk from hemi? no, need directional for cast shadow of whole model... window spot is inside room; nothing casts shadow onto the desk → floating look risk. Add a soft "key" DirectionalLight from (8,12,6) intensity .9 warm-neutral castShadow true large ortho shadow covering diorama + pedestal — gives good grounding and general modeling. Plus hemi fills. Then window spot adds blue patch. That's 3 shadow lights? Directional + spot (window) = ok; lamp point no shadow (or yes at 512… enable, cozy). Let's keep directional & window spot as shadows only, lamp no shadow to be safe on perf.

Shadow camera for key light: left/right ±6 top/bot ±6 near 4 far 30 bias -0.0005 mapSize 2048.

Tone check overall brightness: tune roughly; pick sane values.

Now write code. Be disciplined with syntax. Include clock hand mapping too:
sec hand rotation = -(s/60)*2π etc. Clock faces +x direction (wall A) or -z? Put on wall B left area above shelves? Shelves occupy there. Wall A right section has frames; put clock at (-2.68, 2.55, 1.7)? Frames at y~2.0 z .9..2.3... collide maybe; put clock higher on wall B x=-0.9,y=2.6 (above nothing? plank shelf at z -2.56 spans x -2.3..-0.7 → overlap x -0.9. Move shelf to span x -2.45..-1.3 (w 1.15, center -1.88) and clock at x=-0.4? window starts .3 — clock at (-0.45, 2.5, -2.68) on wall B ✓.

Wall A frames: z 0.9..2.2, y ~2.1 staggered. ok.

Wheel "clay grows": implement clay as Mesh with latheGeometry of a fixed profile (a pot being formed shape), scale animate from lump-like (sy .35, sxz .9) to full over spin time; plus rotation with wheel disc? Clay sits on wheelhead — parent clay to wheel group so it spins ✓. Also add slight wobble: while spinning fast wheelGroup.rotation.y += speed*dt, and clay mesh position.x tiny jitter *speed factor... skip jitter.

Splash pan ring around head static. Pedal box at base front; animate pedal press when spinning (rotation.x sin). Cute.

OK final code writing time. Let's define palette too:
walls #e9dfd0 warm cream with plaster noise; wall B maybe muted sage? two-tone: A cream, B dusty blue-green #cdd6cd? cozy contrast. Floor wood planks mid-brown. Accents terracotta #c2714f, celadon #9fbfae, cobalt #3f5d8c, mustard #d9a441.

Sky texture: gradient from top #1b2a52 → #6a4d78 → horizon #e08a4e; stars up top small white dots; hill silhouette dark #101820 at bottom third; moon pale circle + glow upper right. Draw on canvas 512×384.

Plaster: fill base, speckle noise with alpha .05 random grey/white dots ~4000 → texture repeat per wall size... set wrap repeat and per-wall repeat (roughly same for both walls since BoxGeometry UV 0..1 per face — texture stretched; acceptable).

Wood floor canvas 512: rows of planks h=512/8, each row offset random, plank color varied #8a6a4d±, grain streak lines alpha .06 dark, gap line darker 2px. Repeat (3,3) rotation? Floor plane rotated -π/2; texture repeat 2.5,2.5 maybe.

Desk wood: larger planks or walnut: base #5b4632 with long horizontal grain curves strokes alpha .08 lighter/darker + subtle vignette. repeat(2,1)? size 512 fine stretched over 26m — set repeat (4,3).

Rug texture canvas 256: concentric rings colors (#b7563f, #d9a441, #efe3cf...) drawn circles; used on circle geometry.

Ring marker texture for sprite: transparent bg, white/amber stroked circle lineWidth ~10 with soft shadow glow + inner dot? maybe plus "+". Amber ring reads as "clickable" ✓.

Glow sprite tex radial white→transparent; tint by material.color per use (warm for bulbs, blueish subtle moon?).

Dust points: PointsMaterial size .045 map=glowTex transparent depthWrite false opacity .5 color 0xffe6c0 blending additive? Additive on bright wall may blow out; opacity .28 fine.

String lights: two swags along top of wall A from z -1.3..0.1 and 0.1..1.5, sag to y 2.75 from ends at y=3.05 attached near cap. TubeGeometry CatmullRomCurve3 with sampled points (parabolic-ish): p(t)=lerp + sag*sin(πt). Bulbs every ~.28 hanging .04 below wire with tiny cylinder socket. Emissive spheres color alternating (#ffd9a0,#ffcf7e,#ffe9c9) intensity 1.6 base; store in array for shimmer sin phase.

Also add small wall sconce? enough already.

Front-left "open side" — camera orbits around; when user rotates to view from other sides, back of walls visible (box faces fine) and front open sides show interior ✓ good dollhouse behavior. Also set controls min/max azimuth? Full 360 orbit is fun but from behind you see wall backs blocking view... limit azimuth to nice range: default cam at (+x,+z) looking toward corner (-,-). Allow azimuth ±75° around that quadrant? OrbitControls azimuthal angle 0 = +z axis. Default position (8,?,8) → azimuth π/4 ≈ .785. Limit min -0.15 max 1.72 (~±~50° from default). Polar: min .35? polar min .9 rad? Actually polar measured from +y: iso view polar ~ atan(horiz/vert)= position (8,6.5?) polar≈? let's set controls.minPolarAngle=0.6, max=1.45 so can't go below floor and not top-down too far. minAzimuth -0.3+π/4... compute: min=Math.PI/4-1.0 ≈ -0.21, max=Math.PI/4+1.0 ≈ 1.78. Fine.

Zoom: ortho camera zoom .5..2.6 clamp via controls.minZoom/maxZoom (works with ortho ✓).

Fog? no fog with transparent bg.

Title overlay & footer hint & tooltip styling: dark text on light glass chip, serif title. Font 'Fraunces' Google + fallback. All English ✓.

Audio init on first click (click handler creates actx). Implement blip(freq,dur,type,gain). Radio notes scheduled in animate when radioOn && actx.

Let me write everything now, carefully checking bracket balance mentally as I go. Also ensure no undefined variables, and dispose not needed.

One more: "must play out fully within 5 min" — scene is idle-interactive; animations (kiln blink, dust) run indefinitely but that's fine ("if something unfolds over time..." satisfied anyway since it loops continuously). Good.

Also add initial gentle intro: camera zoom in from far? small ease: start zoom .8 → lerp to 1 over 2s. Simple: controls handles; just set camera.zoom=0.7 and tween variable zoomTarget... Implement manual lerp of camera.zoom toward 1 until user interacts. OK minor.

Let's write file now.

Cat tail: pivot group at back of body; spheres placed along curve in local space; rotate pivot.y? Tail lies on cushion curving around — animate pivot.rotation.z small sin. After click (happy) faster amplitude for 2.5s, and cat hop anim: y = sin(π*t)*0.15 with squash.

Kiln blink: led.material.emissiveIntensity = (sin(t*3)>0)?2:.3 — better smooth pulse .5+1.5*max(0,sin). Clock second hand rotation from Date each frame ✓ minute & hour set too.

Radio knob targets: store knobL/knobR meshes and targetRot; on toggle lerp += ±π/1.2; LED emissiveIntensity lerp to 2 or .1... make it red emissive material with intensity var; music start blip chord.

Wheel speed variable eases toward target (0 or 14 rad/s). Clay scale s lerps slowly while spinning: form += dt/6 clamp 1 if spinOn else hold? Also allow reverse reset when off? keep persistent growth (pot in progress) — nice narrative.

Lamp glow sprite opacity lerp; bulb emissiveIntensity lerp too. lampLight.intensity lerp to 0 or 2.4 (decay 0 distance 5? PointLight(color, intensity, distance, decay): with distance set and decay 0 → constant within radius cut-off at edge... hard cutoff ring may show on desk — use decay 1.8 intensity 6 dist 7: at .8m→ 6/.64≈9 hot spot center; fine tune 4.5). Eh values are guesses; pick lamp intensity 3.2, distance 6, decay 1.6 — pool of warm light on desk ~ reasonable with exposure ACES 1.15.

Window spot: color 0x9db8e8? dusk blue but "window shows sunset" → maybe cool-warm mix; pick soft moon-blue #a8c4ee intensity 2 decay 0? With ACES a constant 2 spot on floor might be strong; try 1.6, penumbra .7, angle .34, mapSize 1024, near 2 far 15.

Key directional: color 0xfff1dd intensity 1.1 pos (7,11,5).
Hemi: (0x8fa3c8? sky-blue-ish top, ground 0x4a3b30) .55.

Interior warm fill point at (0.3,2.4,0.6) color 0xffbf80 intensity 1.4 distance 9 decay 1.7 no shadow — simulates ambient warmth from unseen practicals/string lights. OK.

Emissive material for sky MeshBasic toneMapped default true fine; set sky plane's material.toneMapped=false? keep true for blend, maybe brighter canvas colors.

Let me write out the code now in final answer. Ensure OrbitControls imported from 'three/addons/controls/OrbitControls.js'.

Structure of script:
1. imports, constants palette
2. renderer/scene/camera/controls setup, resize
3. texture builders (canvas) — woodFloor, plaster(color), sky, rugTex, glowTex, ringTex, deskWood
4. lights
5. materials/helpers B(), M()
6. build desk, pedestal
7. room group: slab, floor, walls (+caps+baseboard), window frame+sill+sky, shelves+pots, pegboard+tools, frames, clock, string lights, rug, kiln, desk furniture (desk, stool, lamp(interactive), mug...), wheel(interactive)+clay, radio on crate(interactive), cat bed + cat(interactive), bucket, plants
8. dust particles
9. interaction system: raycaster, tooltip div, markers (sprites) list, click handler
10. audio blip + radio scheduler
11. animate loop with all updates
12. intro zoom lerp

Marker sprites positioned above each interactive; store {sprite, baseY, active count}. Remove when used≥1? keep until first activation → fade out then remove.

Tooltip div updated on pointermove (store mouse ndc); raycast in tick (cheap scene) or on move — do on move directly.

Edge case: raycaster with ortho camera works via setFromCamera ✓ sprites intersect fine — exclude markers from raycast list by only testing interactives array (with recursive true). Sprite inside room group not child of interactive root, ok.

Walk up parents to find root: object.traverse? On intersection, let o=hit.object; while(o && !o.userData.ix) o=o.parent.

Hover scale pulse alternative skip.

Now write. Also make sure every geometry/material created before use. Careful with LatheGeometry vector2 x>0 (radius). Profile e.g., pot: [[0.0? ]] radius must be ≥0; include r=0 start/end for closed shape: points from bottom center (0,0) → …(r,y)… → top center. For open vases fine either way.

Define helper `potPts` generator? Just hand-code a few arrays.

Vase profile function:
```js
function latheProf(prof, mat){ return new THREE.Mesh(new THREE.LatheGeometry(prof.map(p=>new THREE.Vector2(Math.max(p[0],0.001),p[1])), 28), mat); }
const profAmber=[[0,0],[.09,.01],[.13,.06],[.15,.16],[.11,.26],[.07,.3],[.08,.34]];
```
etc. Clay pot being formed: tall thin [[0,0],[.1,.01],[.12,.05],[.11,.3],[.09,.34]] scaled animate — actually lump → cylinder; use this shape and scale sy from .3→1, sxz 1.25→1? At small scale lump looks like mound ✓ acceptable illusion with wet clay material (color #8a6650 roughness .9).

Number of meshes ~150 fine.

Write final HTML now. Keep tidy. Also handle pointerdown vs click for orbit drag: use 'click' event but skip if dragged (track pointerdown position, if move > 6px ignore).

Alright composing answer. Aim correctness over max detail, include all planned items and verify syntax mentally as I write.