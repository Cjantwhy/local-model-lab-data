The user wants a Three.js "miniature studio on a desk" scene: a dollhouse cross-section room containing a creative person's workspace. Isometric/near-isometric view, rich details, orbit rotation, at least one interactive element.

Let me design a creative person: e.g., a ceramicist / potter? Or an illustrator? Let's do a "ceramicist studio" — pottery wheel, shelves with mugs, tools. Or a maker with a drawing desk... Ceramicist feels rich: kiln, wheel, shelves of pottery, tools.

Alternatively an illustrator with a drafting table, lamp, stacks of sketchbooks, brushes. Ceramicist is more 3D-friendly: pottery vessels can be made with LatheGeometry! That's great. Kiln with glowing interior, pots on shelves, wheel with a spinning pot.

Interactivity: click on the potter's wheel to spin the pot / or click the kiln to light it, click on mugs... Also maybe a lamp toggle. Raycaster for clicks. OrbitControls for rotation.

Design plan:

Scene: a desk surface (wooden table) spanning the bottom, on it a small room cross-section: floor slab, back wall, left wall (cut open on front/right side). Room contents:
- Ceramicist figure (abstract, stylized: body made of simple shapes, maybe sitting on stool at wheel).
- Pottery wheel with turned pot (LatheGeometry), rotating slowly; clicking it spins it faster / pulses.
- Shelving unit with lathe-turned vessels (various colors/sizes).
- Kiln box with glowing door (emissive), maybe smoke particles? Smoke could be simple sprite/plane animation — keep light.
- Tool shelf with brushes, palette? Ceramicist uses ribs, sponge, etc.
- Small table with stacked books, a mug, desk lamp (clickable to toggle light).
- Window on back wall with light coming in, maybe dust motes particles.
- Rug on floor.
- Wall decor: framed swatches/photos (planes with canvas textures?), shelf of dried herbs/flowers.

Lighting: warm ambient, directional key light with shadows, a lamp point light.

Isometric: use OrthographicCamera? OrbitControls with orthographic camera gives nice isometric feel. Yes, OrthographicCamera, positioned at equal angles, with OrbitControls constrained (min/max polar angle, panning/zoom limits).

Rich details: add many small props — stack of books, vase with brushes, plant (stylized: pot + leaves made of cones/spheres), stool, apron on figure, sparkles.

Interactivity:
1. Click wheel/pot → spinning burst + chime? No audio needed; maybe just visual.
2. Click lamp → toggle lamp light on/off (emissive shade + light).
3. Click kiln → toggle glow/smoke.
4. Maybe click a pot on shelf → it wiggles/bounces.

Hover: pointer cursor + slight emissive highlight.

Keep performance fine. Everything procedural.

Structure:

- HTML with overlay UI: title, small hint text, buttons? Minimal UI: "Drag to orbit · Click the lamp / wheel / kiln". Nice typography via Google Fonts (allowed CDN). Use a serif display font like "Fraunces" or "DM Serif Display" + "Inter".

- Canvas behind, full screen.

Let me write the code.

Key pieces:

Scene setup: renderer with shadows, ACES tone mapping, sRGB.

Camera: OrthographicCamera with frustum based on aspect and viewSize ~ 14. Position (18, 16, 18) looking at (0, 3, 0). OrbitControls target (0, 2.5, 0), enableDamping, minPolarAngle ~ 0.4, maxPolarAngle ~ 1.15, minZoom 0.6, maxZoom 2.5, enablePan false (or limited). Auto-rotate slowly? Maybe gentle auto-rotate that pauses on interaction. Nice touch: slow auto-rotate, disabled on user interaction and re-enable after idle. Keep it simple: autoRotate true, speed 0.6; stop on pointerdown, resume after 4s idle.

Desk: large wooden box (e.g., 46 x 1.2 x 30) at y = -0.6, top at y=0. Desk wood texture via canvas? Could do simple color with a subtle canvas-generated wood grain. Let's generate a canvas texture with wood grain lines — adds richness. Also desk legs? The room sits on the desk; desk legs optional — scene floats; add legs and maybe wall backdrop? Keep desk as a slab with rounded edge, plus a soft floor shadow beneath? Actually the desk IS the base. Add soft radial gradient background via CSS behind canvas, and a large ground plane to catch shadow? The desk sits in space; add a big soft circular shadow under it? Use a ground plane with ShadowMaterial at y = -7 or desk legs going down. Simplest: desk slab with legs (4 legs) down to a floor plane, shadow catching. Or just the desk floating with vignette. Let's do desk slab + 4 legs + floor plane with subtle color and shadows — "studio on a desk" within a larger void room is fine. Actually dollhouse cross-section on a desk: desk is big, room small on top. A big soft background gradient and floating desk is elegant. I'll add a floor plane far below? Hmm, isometric ortho looking down at 45°, floating desk could look odd without ground. Add a large soft-shadow ground plane at y = -9 with ShadowMaterial (transparent, shadow opacity 0.25). Legs length ~8. Good.

Room: floor slab 12 x 0.5 x 9 sitting on desk. Back wall at z = -4.5 (height ~7.5, width 12, thickness 0.35). Left wall at x = -6. Right side open, front open (cross-section). Wall color warm off-white. Maybe the cut edges show wall thickness with darker accent trim — add thin "cut" trim strips in a darker color on the right/top edges of walls to emphasize dollhouse cut. Nice detail: a strip along cut edges.

Interior wall decor: 
- Window on back wall: framed opening? Simpler: a framed "window" plane with sky gradient canvas texture + cross mullions, emissive slight. Place upper-left of back wall.
- Framed prints on back wall: small plane with canvas-painted art (abstract strokes).
- Shelf on right open side? Wall-mounted shelf on back wall with pots.

Furniture:
- Pottery station: wheel (base cylinder, column, spindle, spinning bowl) at left-back area; stool/figure.
- Figure: stylized potter sitting: torso (capsule-ish), head (sphere), arms (cylinders) reaching to wheel, legs tucked. Keep abstract — miniature doll style. Apron colored.
- Shelf unit on right wall side (against back wall right): 2-3 shelves with lathe vessels of various colors.
- Kiln: box with arched opening, emissive door, placed back-right corner. Glow + smoke puffs (small transparent spheres rising, looping).
- Desk lamp on a side table: articulated arm (2 cylinders), head (cone), toggles point light + emissive.
- Side table (small round desk): books stack, mug.
- Plant in pot corner.
- Rug: flattened cylinder/circle on floor with rings pattern (canvas texture or torus rings). Use circle geometry with canvas texture of concentric rings.
- Wall-mounted stool / shelving with tools: ribs (thin boxes), brushes in a cup.
- Wall shelf with rolled scrolls, cup with brushes.
- Tiny clock? Maybe skip.

Particles: dust motes in window light — small Points with slow float.

Interactivity via raycast against "clickables" list. Hover highlight: store original emissive, set emissive on hover. Click actions:
- Wheel → trigger spin burst (speed multiplier decays over ~2s), plus pot scale pop.
- Lamp → toggle on/off (point light visible, shade emissive).
- Kiln → toggle heat: glow emissive intensity + smoke on/off.
- Pots on shelf → click pop animation (scale spring) — maybe just the whole shelf group click? Individual pots clickable: bounce animation.
- Window → maybe tilt light? skip; 3-4 interactions enough. Also figure? Click figure → nod/wave? Could make figure bob. Let's add: click figure → head turns + nod. Fun.

UI overlay: title top-left, hint bottom center. Buttons minimal. A "reset view" button? Nice: small control with rotate left/right? Keep: title, hint, and a couple of toggle chips? Interactions are in-scene; chips not needed. Add a small "spin" toggle? Keep simple.

Audio: skip audio (autoplay restrictions anyway).

Smoke: small group of 4-5 spheres with opacity animating upward from kiln top, looped. Only visible when kiln on.

Dust motes: Points with ~60 particles inside a light shaft region, drifting slowly; opacity low.

Figure animation: subtle bob (breathing) via sin; wheel pot rotates continuously slow, burst on click.

Card: keep code organized with helper functions: makeLabel? No text in 3D (keep simple, no font loading needed).

Canvas textures: wood grain for desk and floor slab; rug rings; window sky; art prints; maybe poster on wall. Generate via offscreen canvases.

Let me carefully write geometry code.

Helper: canvasTexture(w,h,drawFn) returns THREE.CanvasTexture.

Desk: BoxGeometry(30, 1, 20) at y=-0.5 → top at 0? Let's set desk top at y=0: box centered y=-0.5. Legs: 4 cylinders/boxes at corners from y=-0.9 down to -8.5. Floor plane at y=-8.5.

Room floor: box 12 x 0.4 x 8.4 centered at (0, 0.2, 0)? Put floor top at y=0.4. Actually room slab sits on desk: center y=0.2, size 12 x 0.4 x 8.4. Interior space: x in [-6,6], z in [-4.2, 4.2].

Back wall: at z=-4.2 + thickness 0.3 → center z=-4.05? Let's put wall center z=-4.05, size (12, 7.2, 0.3), y center = 0.4 + 3.6 = 4.0? Let's define floorY = 0.4 (top of slab). Wall height 7, so center y = 0.4+3.5 = 3.9, top y=7.4. Left wall: at x=-6+0.15=-5.85, size (0.3, 7, 8.4), center y=3.9, same z.

Walls color: warm cream #f3e9dc with cut trim darker terracotta #c96f4a along the cut edges (right edge of back wall, top edges, front edge of left wall). Thin boxes.

Furniture layout (interior coords, x from -5.7..5.7, z from -3.9..3.9):

- Back-left: potter's wheel + figure: wheel at (-2.6, 0.4, -2.2) area. Figure sits at (-2.6, ?, -1.2) facing -z? Figure faces wheel: wheel at back-left, figure in front of it facing back wall (facing -z). Wheel at (-2.4, floor, -2.6), figure seated at (-2.4, floor, -0.9).

Hmm, figure fiddly; make a stylized seated potter: stool (cylinder seat + legs), body as rounded capsule (CapsuleGeometry) tilted slightly forward, two arms cylinders angled toward wheel, head with bun (sphere + small sphere). Apron: a slightly larger lower capsule in a color. Simple and charming.

- Right back: kiln at (3.9, floor, -2.6), box 2.6 x 3.4 x 2.4 with arched door (dark plane + emissive inner). 

- Right front: shelving unit against... right side is open (cross-section). Better put shelves against back wall right-middle between wheel and kiln? Space: between x=0.5 and x=2.7 back wall: a wooden shelf unit (two floating shelves with brackets) holding small pots. Plus a taller shelving cabinet on the left wall? Left wall interior: place tall cabinet? Left wall is a cut edge... interior side has space. Put a tall narrow shelving unit against left wall at (-5.3, z=-1) with 3 shelves and vessels.

- Front-left corner: side table (round top) with lamp, books, mug at (-4.3, z=2.2).
- Front-right corner: plant at (4.6, z=2.4) and maybe small stool.
- Rug: circle at (0.3, floor, 0.9) radius 2.3.
- Wall decor on back wall: window at (-3.4?, no that's wheel area but window upper) — window on back wall center-left at x=-2.6, y=5.4. Art prints at x=1.6 (two frames), plant silhouette? On left wall: a clock or hanging brushes.

- Stool/side decor: cup with brushes on window sill? Keep moderate.

Dust motes under window.

Shadows: directional light from top-front-left (like sun through window? window on back wall means light from back-top). Place key light at (-6, 12, -2) aiming at room, casting shadows forward — actually light through window: position behind-left-top of room, e.g. (-3, 10, -8) pointing into room. Plus ambient hemisphere. Lamp adds warm point light.

Shadow map size 2048. Ortho shadow camera bounds ~ [-14,14].

Camera: ortho viewSize 13. Position (16, 13, 16) normalized dir → for isometric equal angles: direction (1, 0.8, 1)ish. Let's do position (17, 14, 17), target (0, 3.2, 0).

Clickables with userData {action}. Raycast on pointerdown (and distinguish drag vs click: track pointerdown position, if pointerup within 5px and <300ms → click).

Hover: pointermove raycast → cursor pointer + emissive lift on group. For groups, traverse set emissive. Store and restore.

Animations loop: requestAnimationFrame with clock delta; wheel rotation (base 0.8 rad/s + burst decay), figure bob, smoke update, dust update, pot bounce animation, head nod, lamp flicker subtle? no flicker, keep steady.

Kiln toggle: kilnOn bool; emissive door intensity lerp, smoke visible.

Lamp toggle: lampOn; point light intensity lerp, shade emissive.

Wheel click: burst = 6 (rad/s extra), pot scale pop 1.25 → back.

Figure click: nod timer 0.8s → head rotation.x oscillates.

Pot click: bounce timer.

Reset view button: resets camera position/target via lerp or just set and update controls; simple: controls.reset() after saving initial via controls.saveState(). Use controls.saveState() at init then reset on button click. That's supported.

Auto-rotate: controls.autoRotate = true, speed 0.5; on 'start' event (user interaction) set autoRotate=false and clear timer; on 'end', set timer 5s → autoRotate=true.

Now colors palette: warm cream walls, terracotta accents, sage green kiln, brass lamp, oak desk, colorful pots (terracotta, sage, mustard, teal, cream). Aesthetic: warm, cozy, museum-like.

Font: Google Fonts link "Fraunces" + "Inter".

UI: top-left card with title "The Kiln-Room Studio" subtitle "a miniature studio in miniature". Bottom-center hint pill. Top-right small reset view button. Use pointer-events none except button.

Let me now write the actual code carefully.

Canvas texture helpers:

```js
function makeCanvas(w,h,fn){const c=document.createElement('canvas');c.width=w;c.height=h;const ctx=c.getContext('2d');fn(ctx,w,h);const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=4;return t;}
```

Wood texture: base fill #a5713f? For desk: warm brown #8a5a34, draw horizontal grain lines with alpha. For floor slab: lighter oak #c8996b.

Rug: rings: base #d9c3a5? terracotta rings.

Window sky: gradient #ffe9c9→#aee2ff? Warm sunset: #ffd9a0 top to #b7d7e8 bottom with sun circle. Actually window shows sky: gradient soft blue-peach with sun dot and cloud blobs.

Art prints: 2 small canvases: abstract strokes (arcs, circles) in terracotta/sage/teal on cream.

Rug texture rings drawn to canvas.

LatheGeometry profiles for pots:

```js
function potGeometry(points){ // points: array of [r, y]
  const pts=points.map(p=>new THREE.Vector2(p[0],p[1]));
  return new THREE.LatheGeometry(pts, 24);
}
```

Profiles: e.g., vase: (0.02,0),(0.28,0.02),(0.38,0.25),(0.22,0.6),(0.18,0.85),(0.26,0.95)... keep smooth-ish; LatheGeometry interpolates lines; fine for stylized look. Add subtle smooth via CatmullRom? Keep simple.

Pot designs:
- Mug: cylinder body + torus handle.
- Jar: stout lathe.
- Tall vase: lathe.
- Bowl: wide lathe.

Lathe pot on wheel: lathe profile small.

Figure build (group):
- stool: seat cylinder r0.45 h0.12 at y 0.55? Let's compute: floor at 0.4. Stool: seat at y=1.05 (top), legs 3 cylinders angled. Figure seated: hips at y≈1.15.
- torso: CapsuleGeometry(0.42, 0.55) center y≈2.0, slight forward tilt rotation.x = 0.25 (leaning toward wheel/-z... figure faces -z, so lean forward means rotation.x negative? rotation.x positive tilts top toward +z. Figure at z=-0.9 facing wheel at z=-2.6 (i.e., facing -z), to lean toward -z, top should rotate toward -z → rotation.x = -0.2? Rotating around x by positive angle moves +y axis toward +z. So to lean toward -z: rotation.x = -0.2? Hmm: positive rotation.x rotates +y toward +z (right-hand rule around +x axis: y→z). Yes so top toward -z means negative angle. rotation.x = -0.25.
- Apron: another capsule slightly larger? Use a cone-ish: CylinderGeometry(0.38,0.5,0.9) at y≈1.75, terracotta.
- head: sphere r0.34 at y≈2.75, skin #e8b08c; bun: small sphere at back top.
- hair band? small torus.
- arms: left/right cylinders from shoulders down-forward toward wheel: use cylinder r0.12 length 0.9, positioned and rotated. Compute: shoulder at (±0.45, 2.35, -0.15 relative group). Arm target: wheel top (0, 1.35, -1.7 relative?) — easier: place arms as cylinders rotated x≈-1.1 pointing forward-down. Position relative.

Rather than exact, visually approximate; fine.

- legs: tucked: two cylinders bent — use two cylinders angled down (thighs forward) and shins down. Simplify: one "skirt/pants" shape: cone/cylinder below apron angled. Do: thigh cylinders (r0.16 l0.55) rotated x=1.2 horizontal forward at y=1.0, shins vertical at z forward. This is getting long; simplified: a single rounded "legs" capsule pointing forward under stool edge + two feet spheres. Charming abstract is fine.

Feet: small spheres.

Wheel build (group at position):
- base: cylinder r0.55 h0.35 at y 0.175 (on floor) color charcoal.
- column: cylinder r0.18 h1.0 y 0.85
- head/spindle: cylinder r0.3 h0.25 y 1.4
- platter disc: cylinder r0.42 h0.08 y 1.55
- wet clay pot: lathe profile up to y≈2.0, color wet grey-brown, in "spinner" subgroup rotating around y.
- bead of clay ring: torus around pot base.

Kiln build:
- body box 2.6 x 3.2 x 2.2 at y floor+1.6. Color sage #7f9c85 with darker base trim.
- arched door: use plane with arch shape via ShapeGeometry: rectangle with arc top. Place on front (+z) face. Door = dark #2a2320 plane + emissive inner arch smaller. Glow: emissive #ff7a33 intensity animated.
- top vent cylinder.
- small temp dial: tiny cylinder + needle? optional: small circle plane.

Side table: top cylinder r0.85 h0.12 wood, 3 legs cylinders, stretcher ring torus. Lamp on top:
- base cylinder r0.28, arm1 cylinder tilted, arm2 cylinder, head: cone (open) with emissive inner disc, point light inside head.
Books: 3 thin boxes stacked rotated slightly, colors mustard/teal/terracotta with lighter pages box? Each book: box with two-tone (cover + pages box slightly smaller white). Keep: box cover + thin white box on top? Simplify: cover box + page stripe box.

Mug: cylinder + torus handle, on desk? Mug on side table? Put mug on rug side... put mug on side table next to lamp. And book stack on shelf.

Shelves (left wall): 3 boards (box 0.9 x 0.08 x 2.6) at x=-5.35, y=2.2/3.4/4.6, z=-0.8, with 2 bracket triangles (small boxes). Pots on each: lathe mini pots + a vase.

Back wall floating shelf: 1 board at (1.5, 4.6, -3.95+0.35) width 3.2 with small pots/cups + tiny stack of books.

Window: on back wall at x=-2.6? Wheel is back-left at (-2.4,-2.6); window above at y=5.6, size 2.6 x 2.2. Frame: box border (4 thin boxes) wood. Sky plane with canvas texture, emissive slight. Mullions: 2 thin boxes cross. Sill: box.

Art prints: two planes with canvas art at (1.6, 5.3, -3.93) sizes 1.1x1.4 and (2.9,5.2,...) 1.0x1.3. Frames thin boxes/border via slightly larger dark box behind plane.

Wall clock? Add small round clock on left wall at y=5.2: cylinder r0.45 + face plane + hands. Cute detail. Clock on left wall (x=-5.69 plane facing +x): use cylinder rotated z=90°. Hands: thin boxes; animate second hand? Cute: minute hand slowly rotates. Do simple: hour/min static, second hand rotating. Sure, small detail.

Plant: pot (lathe or cylinder tapered) terracotta, 3-5 leaves: each leaf = flattened cone or a stretched sphere scaled, green, tilted; plus stem cylinder. Leaves as scaled icosahedron? Use SphereGeometry scaled (0.12, 0.6, 0.05) rotated outward — lush look.

Rug: circle radius 2.2 at center (0.4, floor+0.02, 1.0), canvas rings texture, plus fringe? skip fringe.

Basket with rolled paper: cylinder (open look: outer cylinder + inner dark disc) with 3 thin white rolls (cylinders) poking out, at right of kiln? Place near shelves.

Rolling pin/tool caddy on wheel side table? Add small stool with sticks.

Corner floor cushion? Enough.

Smoke: 5 spheres above kiln, each with life loop: y from 3.9 to 6.2, scale up, opacity down. Only visible when kilnOn.

Dust motes: 40 points in box region near window shaft: x -3.8..-1.4, y 2..6.5, z -3.8..-1. Use Points with PointsMaterial size 0.06, transparent opacity 0.6, color #fff2d8, depthWrite false. Drift: positions y += sin? Just move slowly upward + wrap, and slight x wobble via time.

Raycaster on clickables. For shelf pots, each pot is a clickable with userData.action='pop'. Figure group clickable → nod. Kiln → toggle. Lamp head/base → toggle. Wheel group → burst.

Hover highlight: traverse object set emissive; but wall materials etc. not clickable. Store per clickable a list of meshes with original emissive hex; on hover set emissive to 0x... For lathe pots MeshStandard color — set emissive same hue lift. Use mesh.material.emissive.setHex(0x333333) simple warm lift, or scale color? Use emissive 0x2a2118-ish lift. Save/restore via map.

UI button reset view: id resetBtn.

Also small "toggle audio"? skip.

Edge: OrbitControls with OrthographicCamera — set controls.enablePan = false? Panning could be allowed lightly; disable to keep framing. minZoom 0.55 maxZoom 2.6. minPolar 0.9? Let's allow polar from 0.55 to 1.25, azimuth free or limited to avoid going behind walls: limit azimuth between -? The room opens front-right (front +z open, right +x open). Rotate around so camera stays in front hemisphere: azimuth range [-0.2, 1.4]? Default camera direction (1,?,1) → azimuth = atan2(x,z) = atan2(17,17)=45°=0.785. Limit azimuth [0.1, 1.45] rad? Hmm negative/positive... Let's set minAzimuthAngle=0.05? That prevents seeing from left side where walls — left wall present, back wall present, fine to look from right side: azimuth ~90° means camera at +x looking -x. Range [0.15, 1.45] keeps camera in front-right quadrant mostly. Also allow slight negative? Keep [-0.05, 1.5]. Base polar [0.55, 1.2].

Resize handler update ortho frustum by aspect: viewSize constant 12.5; left = -viewSize*aspect/2 etc.

Now write the full HTML. Also add subtle vignette overlay div with radial gradient, and grain? Keep vignette.

Title text: "The Ceramicist's Studio" — creative person: ceramicist. Subtitle: "a dollhouse-scale workshop". Hint: "Drag to orbit · Scroll to zoom · Click the lamp, kiln, wheel, potter & pots".

Ensure code runs without errors: careful with three r170 API: CapsuleGeometry exists. sRGB: renderer.outputColorSpace = THREE.SRGBColorSpace (default). ACESFilmicToneMapping.

Shadows: directionalLight.castShadow with ortho shadow camera. OrthographicCamera near/far on light.

Let me write it now, mindful of length but thorough.

Code skeleton:

```html
<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8"/>
<meta name="viewport" content="width=device-width, initial-scale=1"/>
<title>The Ceramicist's Studio</title>
<fonts>
<style>...</style>
</head>
<body>
<div id="ui">...</div>
<canvas id="scene"></canvas> maybe just let renderer append.
<script type="importmap">...</script>
<script type="module">
import * as THREE from 'three';
import { OrbitControls } from 'three/addons/controls/OrbitControls.js';
...
</script>
</body>
</html>
```

Write helpers:

```js
const rand=(a,b)=>a+Math.random()*(b-a);
function mat(color,{rough=0.8,metal=0,emissive=0x000000,ei=0}={}){return new THREE.MeshStandardMaterial({color,roughness:rough,metalness:metal,emissive,emissiveIntensity:ei});}
```

Best to reuse materials where possible.

Build all inside functions, add to `room` group, scene.add(room). Clickables array of root objects.

Animation state: `const state={wheelBurst:0, lampOn:true, kilnOn:true, nod:0, poppies:[]}`.

Wheel pot spinner: `wheelSpinner` group; rotation.y += dt*(0.9 + burst). Burst decays: burst = Math.max(0, burst - dt*3.5). Pot pop: on click set wheelPop=0.35; scale = 1 + wheelPop; decays.

Pop animations: per clickable root, userData.bounce=1; in loop, if bounce>0: bounce decay; scale = 1 + Math.sin(bounce*Math.PI)*0.25*bounce? simpler: s=1+0.3*Math.sin(t*π) where t = progress. Store progress per object via userData.popT=0; on click popT=1; in loop popT-=dt*2.2; s = 1+0.35*Math.sin(Math.max(0,popT)*Math.PI) ... fine.

Figure nod: userData.nodT=1; head rotation.x = base + sin((1-nodT)*π*2)*0.25*nodT; decay nodT-=dt*1.2.

Second hand rotation.

Lamp: light intensity lerp to target (on: 14? use physicallyCorrectLights default in r170 — intensities: point light intensity 20 with distance 12 decay 2). Set renderer.useLegacyLights = false? In r170 default is false already (physical). So point light intensity ~ 30, distance 14, decay 2. Hemisphere intensity 0.9, directional 2.2.

Tone mapping exposure 1.1.

Smoke update: each puff has phase; y = base + (t*speed+phase)%1 * 2.4; scale = 0.25+prog*0.5; opacity = (1-prog)*0.35* (kilnOn?1:0). Smooth toggle: kilnGlow lerps 0..1.

Let me also add little scattered props on desk outside room: a paint brush? A few clay balls and a tool on the desk beside the room: e.g., at (7.5, 0, 2) two clay balls (spheres), a flattened rib (box), maybe a small reference book. Adds "on a desk" story. Also desk pencil cup? Add small ceramic sketchbook on desk. 3-4 props.

Background CSS: soft warm gradient (#f6ead9 → #e2d3c0), vignette.

Floor shadow plane at y=-8.4 with ShadowMaterial opacity 0.18 — the renderer needs the floor to receive shadows; desk legs cast onto it. Fine.

Let me count code size — it's large but okay.

Write the window light shaft? Could add a transparent plane gradient — maybe skip, dust motes suffice. Maybe add a subtle "light beam": a PlaneGeometry with additive gradient texture from window angled down into room — nice god-ray hint. Use canvas gradient texture, blending additive, opacity 0.18, depthWrite false. Two crossed planes from window toward floor. Cheap and pretty. Add it, subtle.

OK, also handle pointer events on touch: pointerdown/up works.

Hover raycast every pointermove is fine.

One more: pots colors — terracotta #c96f4a, sage #8fa98f, mustard #d9a441, teal #4e7d7a, cream #e8dcc8.

Now, code. I'll be careful with geometry orientation.

Detailed figure construction (group at (-2.5, 0.4, -0.75), facing -z):
- stool: seat cylinder r0.5 h0.14 at y 0.78 (local), legs: 4 cylinders r0.06 h0.78 at (±0.3, 0.39, ±0.3). Wood color.
- torso group (for bob): capsule(0.42,0.5) center y 1.55, color shirt #d96f4e? Choose cream shirt + sage apron. Lean rotation.x=-0.22.
- apron: cylinder(top r0.36, bottom r0.5, h0.75) at y 1.35 z -0.12 color #7f9c85, rotation.x=-0.22 to match.
- head group at y 2.18: sphere r0.32 skin #e7b08e; bun sphere r0.16 at (0,0.28,0.22) hair color #4a3428; band torus r0.33 tube 0.05 rotated x=π/2 at y 0.08 hair color.
- arms: cylinders r0.11 length 0.85: position z -0.55, y 1.62, rotation.x = -1.15 (leaning forward toward wheel). left at x -0.5, right at x +0.5. Sleeve color shirt, then small hand spheres r0.12 at end: position (∓?) at z -0.95, y 1.32? With rotation.x=-1.15, cylinder's +y axis tilts toward -z: direction vector (0, cos, sin)... cylinder aligned y; rotation.x = θ rotates +y toward +z for positive θ. We want toward -z → θ negative. rotation.x=-1.15: +y axis → (0, cos(1.15), -sin(1.15)) ≈ (0, 0.41, -0.91). Arm midpoint at shoulder (x, 1.95, -0.1); end = midpoint + dir*0.425*... length 0.85 → end at y 1.95-0.17=... fine, hand spheres at (x, 1.55, -0.75) approximate.

Legs: thighs: cylinder r0.15 l0.5 rotation.x=1.35 (pointing forward horizontal-ish), at (±0.22, 0.72, -0.25); knees down: shins cylinder r0.13 l0.55 vertical at (±0.22, 0.35, -0.55); feet spheres at (±0.22, 0.08, -0.58).

Good enough stylized. Slight animate: torso group bob y = sin(t*1.6)*0.02; head nod via head group rotation.x.

Wheel at (-2.5, 0.4, -2.5). Figure at z -0.75: distance to wheel 1.75 — arm reach ~0.9, hands won't touch pot but visually near; move wheel closer: wheel z=-2.35, figure z=-1.0, distance 1.35; hands at z≈-1.75 (relative) → (figure z -1.0) + hand -0.75 → -1.75 absolute; pot at -2.35. Slight gap acceptable, or increase arm length to 1.1. Set arm length 1.0, hands at z -1.95. OK good.

Wheel pieces local: base y0.2, column y 0.75, head y 1.25, platter y 1.45, pot on platter: lathe profile from y 0..0.45, spun group at y=1.49. Spinner rotation.y animated. Platter also could spin: include platter in spinner? Typically platter spins: put platter+pot in spinner. Platter disc r0.4 h0.08 at y1.42; pot lathe at y1.46.

Kiln at (3.8, 0.4, -2.5): body w2.5 h3.1 d2.1 center y 1.95 (local to room). front face z = -2.5+1.05=-1.45. Door arch plane at z=-1.44. Arch shape: width 1.3 height 1.9 with arch radius 0.65: Shape: moveTo(-0.65,0) lineTo(-0.65,1.25) absarc(0,1.25,0.65,π,0,true)? Let's construct: bottom edge y0, sides up to y1.25, then arc across top. Path: start (-0.65, 0), up to (-0.65,1.25), arc center (0,1.25) radius 0.65 from angle π to 0 (counterclockwise? need clockwise from left to right over top: from (θ=π) point (-0.65,1.25) to θ=0 point (0.65,1.25) passing θ=π/2 top — that's decreasing angle? With absarc(x,y,r,startAngle,endAngle,clockwise). Going from π to 0 passing π/2 means decreasing angle = clockwise=true? Angles decrease... from π to 0, we pass through π/2, so angle decreases from π to 0 → clockwise in standard math orientation (counterclockwise positive). In canvas/three shape coords (y up), clockwise=true decreases angle. Yes absarc(0,1.25,0.65,Math.PI,0,true). Then lineTo(0.65,0), close.

Door: dark arch shape + inner emissive arch slightly smaller (offset y+0.1, scale 0.8) with emissive orange. Smoke emitter at top y=3.55.

Temp dial: small circle on body front upper area: cylinder r0.22 h0.05 rotated x=π/2 at (0.7, 2.9?, ...) local.

Shelf unit left wall: boards box(0.85, 0.07, 2.4) at x=-5.45, z=-0.6, y=2.1/3.25/4.4, with brackets small boxes under. Pots on shelves: mini lathe pots at z=-1.4/-0.5/0.4 etc., scale ~0.55.

Floating shelf back wall: box(3.0,0.09,0.7) at (1.75, 4.35, -3.85)? Back wall front face z = -4.2+0.3= -3.9; shelf at z=-3.55 center with depth 0.7 → front -3.2. Place at y=4.3. Items: small pot, cup with 2 brushes, tiny stack of 2 books.

Brackets: two small boxes under shelf at x=0.6 and 2.9.

Window: center (-2.6, 5.55, -3.94) plane size 2.5x2.1 sky texture; frame boxes wood around; sill below. Dust shaft from window: plane from y 5.5 down to 1.2, width 2.2, angled: PlaneGeometry(2.4, 4.6) positioned, rotated to lean into room: from window top toward floor front: rotation.x about -0.5? Place center at (-2.6, 3.6, -2.6), rotation.x = 0.55 (top toward back). Additive gradient texture (white→transparent), opacity 0.16, side double, depthWrite false. Two planes crossed slightly.

Hmm ensure the beam doesn't look weird — subtle opacity is fine.

Clock on left wall: at x=-5.66 (wall inner face x=-5.7), facing +x: group rotated y=π/2. Face cylinder r0.42 h0.08 white; rim torus; hands: thin boxes rotation.x? In group local, hands rotate around z? Let's make hands planes in XY plane within group, rotate about z. Second hand red thin box rotating around z from time.

Rug at (0.35,0.415,1.0) CircleGeometry(2.1) rotated -π/2, canvas rings, receiveShadow.

Plant at (4.7, 0.4, 2.35): pot lathe tapered, 5 leaves.

Side table at (-4.35, 0.4, 2.35): top r0.95 h0.1 wood y1.35; legs 3 at r0.6; lamp on top at (-0.2 offset), books at (0.35), mug.

Lamp: base r0.3 h0.08 at table top y1.45; arm1 cylinder r0.07 l0.95 tilted rotation.z? Articulated toward +x/-z: arm1 from base tilted rotation.x=-0.3, rotation.y=0.5; arm2 from top tilted forward; head cone r0.35 h0.5 open facing down-forward, emissive inner disc. Simplify: arm base vertical up 0.5 (cylinder), arm2 tilted 50° forward (rotation.x=-0.9), head cone at end rotated facing down. Compute positions by hand — approximate visually.

Simpler classic task lamp: vertical pole 1.1, top arm 0.7 forward, head dome. Coordinates local to table group:
- pole: cylinder r0.06 h1.0 center y 0.55 (base at table top y=0 local? table group origin at table top). Let's make lamp group origin at table surface (y=1.42 world). 
- base r0.26 h0.07 y0.035
- pole r0.055 h1.05 y0.55
- arm cylinder r0.045 l0.75 at (0, 1.12, -0.3) rotation.x=-1.15 (tilts toward -z/front... we want shade over the table facing user/front: tilt toward +z? Figure? table at front-left; lamp shade should aim at table surface down. Arm tilt rotation.x = 0.9 (top toward +z... wait cylinder +y axis tilted toward +z with positive θ). Arm should extend toward +z (front, away from back wall). Arm center (0,1.05,0.33), rotation.x=0.9 → +y direction becomes (0, cos0.9, sin0.9)=(0,0.62,0.78): extends toward +z. End at (0,1.05+0.23? , ...) length 0.75 → end at (0, 1.05+0.47? ...) whatever: end ≈ (0, 1.05+0.39?, ...) — fine.
- head: cone (radius 0.34, height 0.42, openEnded) at arm end, shade opening downward-ish: rotation.x=0.9+π? Make shade a cone with opening facing down-front: default cone axis y, opening at bottom (cone apex top). Place at (0, 1.32, 0.62), rotation.x = 0.9 (tilted forward). Inner emissive disc circle r0.26 at opening bottom, facing down: position at (0,1.16,0.71) rotation.x = 0.9+π/2? Approximate: circle rotated x by (π/2+0.9). Honestly approximate; visible glow disc with emissive works.
- pointLight at (0, 1.05, 0.6) warm color, intensity animated.

Books on table: 2 stacked at (0.42, 0.05, 0.25), sizes ~0.55x0.09x0.4 rotated.

Mug at (-0.45,0.06,0.45): cylinder r0.14 h0.22 + handle torus r0.09 tube0.035 rotated y.

Basket at (2.6,0.4,2.2)? right front between shelf area and plant: basket cylinder r0.5 h0.45 open (use cylinder side + dark inner disc top), 3 rolls cylinders r0.07 l0.8 white tilted poking out. Place at (2.7,0.4,2.3).

Extra desk props outside room: clay balls at (7.3,0.18,1.2): spheres r0.28 clay grey-green; rib tool: flattened box rotated at (7.6,0.06,0.2); small sketchbook box (1.3x0.08x0.9) at (-7.4,0.06,2.4) rotated y 0.4 with pencil cylinder. And a tiny succulent? Enough.

Wall shelf small: also add hanging? skip.

Poster on back wall left of window? Window occupies -2.6 center-left... Window from x -3.85 to -1.35. Left wall section of back wall x -5.9..-3.85: small round mirror/clock? Put small framed swatch at (-4.9, 5.2). Fine: swatch card plane 0.9x0.7 canvas stripes.

Right of window: art frames at x 0.5? Window ends -1.35; shelf at x 0.6..3.2 y4.3 occupies; art frames above shelf? Put 2 frames at y 5.7 above shelf: (1.2,5.75) and (2.6,5.7). Good.

Left wall: clock at (-5.66, 5.0, 1.2) facing +x; plus small hanging string with two spoons? skip.

Now lighting values:
- HemisphereLight(0xfff3e0 sky? actually sky color, ground color) intensity 1.0: (0xfdf0dd, 0xcbb39a, 0.95)
- DirectionalLight(0xffe3c0, 2.4) pos (-7, 12, -6) target (0,2,0), castShadow, shadow.camera left/right/top/bottom ±12, near 2 far 34, mapSize 2048, bias -0.0004, normalBias 0.02.
- Ambient? hemisphere covers.
- Lamp point light warm 0xffc98a.
- Small fill directional from front-right (0xdfe8ff, 0.5) no shadow.

Exposure 1.15.

Wheel pot wet clay color #b98d6d? Wet clay: #a9805f. Wheel base charcoal #3b3b41, column #55565e.

Rug texture: rings: bg #e0cfb4, rings terracotta/sage/mustard.

Art canvas: cream bg, bold arc strokes terracotta/teal.

Sky canvas: gradient #ffe1b0→#a9cbe0? Warm afternoon: top #ffd9a3, mid #f6c9a0? hmm sky blue-peach. Use linear gradient: #bfe0e8 top → #ffe7bd bottom, sun circle #fff3cf with glow, 2 cloud ellipses white alpha.

Books colors: #d9a441 mustard, #4e7d7a teal, #a5583f terracotta.

UI styling: 
- .panel top-left with backdrop blur, border-radius 16, border 1px rgba(255,255,255,.5), soft shadow, Fraunces title.
- hint pill bottom center.
- reset button top-right: pill with rotate icon (SVG).
- Also small "badge" of interactions? skip.

Cursor: canvas default grab; hover clickable → pointer; dragging → grabbing.

Pointer logic:

```js
let downX=0,downY=0,downT=0;
renderer.domElement.addEventListener('pointerdown',e=>{downX=e.clientX;downY=e.clientY;downT=performance.now();});
window.addEventListener('pointerup',e=>{ if(Math.hypot(e.clientX-downX,e.clientY-downY)<6 && performance.now()-downT<400){ handleClick(e);} });
```

handleClick: compute NDC from event, raycast clickableRoots (recursive true), find first intersect, root = climb to object with userData.action. Trigger.

Hover: pointermove → raycast → set cursor + hover highlight. Throttle not needed.

Reset view: controls.reset() — need initial save: after setting camera & target, controls.saveState(). Then resetBtn click → controls.reset(). Also need controls.update().

Auto-rotate: controls.addEventListener('start',()=>{controls.autoRotate=false; clearTimeout(idleT);}); 'end' → idleT=setTimeout(()=>controls.autoRotate=true,4000).

Now smoke puffs: create 5 meshes sphere r0.22 material MeshStandardMaterial? Use MeshBasicMaterial transparent white-ish gray for soft smoke: color #e9e2d8, transparent, opacity 0, depthWrite false. Store array with phase.

Dust: BufferGeometry positions random; PointsMaterial({color:0xfff1cf,size:0.09,transparent:true,opacity:0.65,depthWrite:false,sizeAttenuation:true}); animate: y drift via storing base positions & time offsets; simplest: each frame positions array update y+=dt*0.12; wrap y>6.5→2.0; x += sin(t+i)*... keep baseX and add sin offset each frame: x = baseX + sin(t*0.5+i)*0.15.

Kiln door glow: store doorInner material; intensity lerp: doorInner.emissiveIntensity = lerp toward kilnOn?2.2:0.05. Kiln body small glow? plus tiny orange point light inside kiln front? Could add small point light at door front intensity kilnOn? 2:0. Nice warm accent. Add point light (0xff8a3d, intensity 6, distance 5) at door, intensity animated.

Lamp: lampLight intensity lerp toward lampOn?18:0; shade emissiveIntensity lerp 1.6 vs 0.05; disc emissive.

Also toggle chip UI? The hint pill explains clicks — fine.

Clickable hover highlight implementation:

```js
function setHover(root,on){ root.traverse(o=>{ if(o.isMesh&&o.material&&o.material.emissive){ if(on){o.userData._e=o.material.emissive.getHex();o.userData._ei=o.material.emissiveIntensity??0; o.material.emissive.setHex(0x554433); ... }
```

But materials shared across meshes! Sharing would cause cross-highlight. To be safe, for clickable roots, clone materials at build time when adding to clickables: traverse clone materials. Do a helper `uniqueMaterials(root)` that clones each mesh material once and assigns, also removing shared. Then hover sets emissive hex 0x4a3620 (warm lift) & emissiveIntensity 1. Restore restores hex+intensity. Good.

Note MeshBasicMaterial has no emissive — guard.

Figure clickable: head+torso group contains shared materials? uniqueMaterials handles.

Wheel group clickable: clones.

Kiln group clickable.

Lamp group clickable.

Shelf pots: each pot lathe unique material already (create per pot). ClickableRoots include each pot mesh — traverse fine.

Rug/plane/window not clickable.

Now numbers for ortho frustum: viewSize=12.6 covers room height 7.4+ desk? Camera at 45° distance... OrthographicCamera frustum must fit room roughly: room width 12 + margins. viewSize is vertical size. Vertical fit: room height ~7.4 plus desk 1 → scene height ~9; with iso angle, footprint projects... viewSize 12 should be fine. Zoom 1. Start maybe 1.15.

Handle resize.

Write CSS with layered gradients and nice fonts; add small corner ticks? Keep clean.

Also add a subtle "shadow under desk" — floor plane y=-8.4 receives shadow of desk; legs length from desk bottom (y=-1) to floor: 7.4. Legs: boxes 0.7x7.4x0.7 at x±13, z±8.5. Desk size 30x1x20 → legs at ±13.5, ±8.5. Floor plane 80x80 at y=-8.4 ShadowMaterial opacity 0.22.

But then background CSS shows around plane edges? Floor plane is ShadowMaterial — invisible except shadows, so background gradient visible; desk floating with legs to nothing? Legs would end mid-air above shadow plane — looks fine as soft shadow ground. Hmm legs ending mid-air is odd. Alternative: no legs; desk is a thick slab (floating) — "studio on a desk" floating island is a common aesthetic. Do: thick slab 30x1.4x20, thickness generous, no legs, shadow plane below gives float. Actually shadow plane at y=-8.4 too far → shadows detached. Put shadow plane at y=-2.6 (1.2 below slab) with soft shadow → reads as desk resting on a surface just below with soft AO. Legs then unnecessary. Let's do slab thickness 1.4 (top y=0 → center y=-0.7), plane at y=-2.2, shadow opacity 0.25. Nice.

Desk edge trim: thin darker stripe around edge: box slightly larger 30.3x0.35x20.3 at y=-0.9 (darker wood). And a subtle brass label plate on front edge: small box gold at (0,-0.55,10.02)? cute: tiny plaque "CERAMICS" text? Text needs canvas texture — do tiny canvas texture with "THE KILN ROOM" text on brass. Nice detail! Canvas 512x96, brass bg #c9a227 gradient, engraved text dark #4a350f, font Fraunces via canvas (fonts may not be loaded at canvas draw time; use generic serif). Use 'Georgia, serif' to be safe.

Room on desk: centered slightly back (z=-0.6) leaving front desk area for props: room footprint 12x8.4 at z center 0? Desk 20 deep (z -10..10). Room 8.4 deep centered at z=-1.2 → front edge at 3.0, desk front at 10 → 7 units of desk in front for props: clay balls, sketchbook, brush roll. Back: room back at -5.4, desk back at -10 → 4.6 units behind room: stack of books & vase with branch behind kiln? Add behind-room props: rolls of kraft paper bundle (cylinders) at (-3,?, -7.5)? Desk props behind room visible from high angle? Iso view looking from front-top, back-behind-room props would be occluded by walls partially — place side props left/right instead: clay balls front-right, sketchbook front-left, vase with dried stems right-back corner (x 7.4, z -5.5). OK.

Right side of room (x>6) desk area: potted succulent at (7.6, 0, -1.5)? add.

Enough planning — write code. I'll aim for a well-structured single script. Watch out: `CapsuleGeometry(radius, length, capSeg, radialSeg)`.

Let me also make sure all text English.

Write the code now. I'll be careful with lathe profiles orientation: points bottom→top with x≥0.

Pots profiles:
- jar: [[0.01,0],[0.3,0.02],[0.38,0.15],[0.34,0.5],[0.22,0.62],[0.24,0.72]]
- tall vase: [[0.01,0],[0.24,0.02],[0.28,0.3],[0.16,0.7],[0.14,0.9],[0.2,1.0]]
- bowl: [[0.01,0],[0.35,0.05],[0.45,0.22],[0.42,0.3]] — lathe surface only (open), fine.
- mini pot: scale jar 0.7.

Materials: MeshStandardMaterial roughness 0.65.

Also add small torus foot ring on cylinders? skip.

Wheel spinner pot: [[0.01,0],[0.34,0.03],[0.42,0.2],[0.36,0.42],[0.28,0.55]] wet clay.

Let me write art canvas generator for frames:

```js
function artTexture(style){ return makeCanvas(256,320,(ctx,w,h)=>{ ctx.fillStyle='#f3ead9'; ctx.fillRect(0,0,w,h); ... strokes }) }
```

Two variants.

Sky texture as described.

Rug texture: 512 canvas, bg '#e4d3b8', rings strokes widths alternating '#c96f4a','#7f9c85','#d9a441'.

Wood texture desk: 512x512? Desktop 30x20 → texture repeat (3,2). Draw: fill '#8a5a34'; grain: 40 strokes darker/lighter with wavy lines using quadratic curves horizontal.

Floor slab texture: 512 canvas lighter '#c99c6d' with plank lines: horizontal lines every 64px darker, slight grain streaks. repeat (2,1.5)? Use repeat 2,2.

Plaque texture: 512x96 brass gradient + text.

Window sky: 256x288.

Alright — write final answer. Ensure no external images. Fonts via Google Fonts CDN allowed (not an image/video/audio/model).

One concern: OrbitControls azimuth limits with autoRotate — autoRotate increases azimuth; with min/max azimuth set, autoRotate will clamp and stick at boundary! That's bad. Solution: if I want gentle auto-rotate AND azimuth limits, autoRotate would push to limit and stay. Options: don't set azimuth limits (allow full rotation). Full rotation would show the back of walls (hollow interior hidden) — with ortho from behind, you'd see wall backs; acceptable? Dollhouse from behind shows solid back — looks okay-ish but ugly. Alternatively allow full rotation but enable controls so users can peek — walls have backside color (Standard side default front; backs of boxes are fine since boxes are 3D solids — wall boxes viewed from behind look like cream panels; fine, still looks like a model). I'll allow full azimuth (no limits) for auto-rotate, polar limited [0.5,1.25]. Walls are boxes with all faces colored, so from behind it's a clean cream panel — fine.

Auto-rotate speed 0.4.

Enable zoom via ortho zoom: controls.enableZoom=true (ortho zoom works). Pan disabled.

Write everything now. Also `controls.update()` in loop with damping.

Edge: `controls.saveState()` saves target0/position0/zoom0? saveState stores target and position and zoom? Yes it saves target0, position0? Actually OrbitControls.saveState saves target0 = target.clone(), position0, zoom0. reset() restores. Good.

Let me write out final HTML fully.

Smoke placement: kiln top at y = 0.4 + 3.2/2 + ... body center local: kiln group origin at floor (0.4). Body box center y=1.6, top 3.2 + vent cylinder to 3.45. Smoke puffs local origin at (0,3.5,0).

Kiln point light: (0, 1.9, 1.15) local, warm, distance 6, intensity animated 0..7.

Lamp light: world pos — lamp group placed on table; light as child of lamp group at local (0,1.25,0.55), intensity 0..22? Point light physical units: intensity 22 with decay 2 at distance ~2 gives bright-ish. Try 30 and tune exposure.

Also add small warm ambient bounce light under lamp? skip.

Check figure material clone: use uniqueMaterials(figure) etc. And per-pot already unique.

Pots clickable hover: pot meshes with own material — hover highlight works; restore after.

Also maybe make window clickable? skip.

Let me finalize: clickable roots & actions:
- wheelGroup → action 'wheel'
- lampGroup → 'lamp'
- kilnGroup → 'kiln'
- figureGroup → 'nod'
- each shelf pot + kiln? pots on left shelf (3-4) & floating shelf (2) + wheel pot? pot on wheel included in wheel group already.
- plantGroup → 'jiggle'? Maybe fun: wobble. Add action 'jiggle' → rotation wobble timer. Sure, adds charm.

Implement generic bounce for pots via userData.popT; jiggle via userData.jigT rotating z = sin.

Fine. Write code.

For beam planes: geometry gradient texture:

```js
const beamTex = makeCanvas(128,256,(ctx,w,h)=>{const g=ctx.createLinearGradient(0,0,0,h);g.addColorStop(0,'rgba(255,236,200,0.9)');g.addColorStop(1,'rgba(255,236,200,0)');ctx.fillStyle=g;ctx.fillRect(0,0,w,h);});
```

Plane top edge at window: plane geometry (2.3, 4.4), positioned center at (-2.6, 3.5, -2.6), rotation.x = 0.62 (top tilted back toward window). Additive blending, opacity .22, depthWrite false, side double.

Position check: window at y5.55 z=-3.9; plane center y3.5 z=-2.6, half-height 2.2; top edge y=3.5+2.2*cos(.62)=3.5+1.78=5.28, z=-2.6-2.2*sin(.62)=-2.6-1.28=-3.88 — matches window. 

Now write. Also remember fog? No.

For hover raycast include wheelSpinner etc. — recursive true on root.

Unique materials helper:

```js
function uniqueMats(root){ root.traverse(o=>{ if(o.isMesh){ o.material = o.material.clone(); } }); }
```

Hover store:

```js
const hoverState = new Map(); // mesh -> {hex,intensity}
function setHover(root,on){ root.traverse(o=>{ if(o.isMesh && o.material && 'emissive' in o.material){ if(on){ hoverState.set(o, {hex:o.material.emissive.getHex(), i:o.material.emissiveIntensity}); o.material.emissive.setHex(0x8a5a2a); o.material.emissiveIntensity=0.35;} else { const s=hoverState.get(o); if(s){ o.material.emissive.setHex(s.hex); o.material.emissiveIntensity=s.i; hoverState.delete(o);} } } }); }
```

But lamp shade has animated emissiveIntensity (toggling) — hover override would fight animation; store base intensity per frame by animation; after restore sets back to stored... animation writes emissiveIntensity each frame anyway, overriding hover — minor: lamp shade highlight may not show; acceptable. Actually put lamp's emissive on inner disc material and animate that same; hover sets same material → animation overwrites hover lift each frame (sets emissiveIntensity = lampGlow). Then hover effect only shows emissive color change? We set emissive hex 0x8a5a2a but animation only sets intensity, color stays → slight glow tint. Fine.

Kiln door inner similar.

OK. Also figure nod: store headGroup reference; in loop if nodT>0: nodT-=dt*1.3; head.rotation.x = -0.22? head base rotation 0; head.rotation.x = Math.sin((1-nodT)*Math.PI*2.5)*0.3*nodT.

Jiggle: plant rotation.z = Math.sin(jigT*10)*0.08*jigT; jigT decay.

Pop: pots & clickables: userData.popT; in loop iterate clickableRoots: if r.userData.popT>0: r.userData.popT-=dt*2; const p=Math.max(0,r.userData.popT); const s=1+Math.sin(p*Math.PI)*0.28; r.scale.setScalar(s); else if popT was used reset scale 1. Actually need base scale 1 for all clickable roots — ensure initial scale 1. Pots with initial scale (mini pots scaled 0.7?) — I'll build mini pots with profile scaled instead of object scale to keep scale=1 assumption. Or store baseScale. Store userData.baseScale at setup: r.userData.baseScale = r.scale.x (1). Use that: s = base*(1+sin*0.28).

Wheel burst: wheelSpinner, wheelPop.

Time to write final code. Length ~600-700 lines. Go.

One more UI nicety: tiny footer credit? skip. Title text: "The Potter's Studio" — subtitle "a dollhouse cross-section on a desk". Hint: "Drag to orbit · Scroll to zoom · Click the lamp, kiln, wheel, potter & pots".

Reset button SVG refresh icon.

Let me write carefully and double check three.js API details:
- THREE.CapsuleGeometry(radius, length, capSegments, radialSegments) ✓
- THREE.LatheGeometry(points, segments) ✓
- ShapeGeometry ✓
- OrbitControls import path ✓
- ShadowMaterial ✓
- Points with BufferAttribute ✓

Canvas text plaque: ctx.font='600 44px Georgia, serif'.

Alright, produce final answer: only the HTML code block, nothing outside.