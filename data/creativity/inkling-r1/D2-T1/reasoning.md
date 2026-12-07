Let me plan a Three.js cutaway attic studio scene.

Key components:
- Wooden base (thick box)
- Floor + two walls (back wall and left wall, say), cutaway
- Tilted drawing desk (angled top) with desk lamp
- Bookshelf with 30+ books varied heights/colors
- Cat curled up asleep (torus/sphere combos)
- Window with sky visible outside (a plane or a box outside the window with gradient sky color)
- Lighting: directional light (sun) through window + warm point light (desk lamp), shadows
- OrthographicCamera isometric, OrbitControls with limited polar angle (horizontal rotation only), zoom only
- Click lamp toggles day/night: sky darkens, lamp becomes main light, sun dims

Let me design geometry:

Base: box ~ 14 x 1 x 10, wood color. Floor: box 13 x 0.3 x 9 on top of base. Walls: back wall 13 wide x 5.5 high x 0.3 thick at back, left wall 0.3 x 5.5 x 9 at left.

Window on back wall (or left wall). Let's put window on the back wall, right side maybe. Sky: a plane outside the window, slightly beyond wall, with color that changes day/night. Maybe add some sun/moon circle on the sky plane. Also add clouds? Could do simple shapes on the sky plane: plane with vertex colors or a canvas texture. Canvas texture is allowed (created in code). I could make a gradient sky texture via canvas, then swap for night. Simpler: sky plane with solid color material, plus a circle (sun) and later moon. Let's do canvas texture gradient for day (light blue to warm horizon) and night (dark navy). Could just lerp colors. Let's use a canvas texture with gradient; redraw on toggle.

Sun: directional light aimed through window. Position light outside window, target inside. Shadows: renderer.shadowMap enabled, PCFSoft.

Desk: tilted — a drawing board tilted at ~30 degrees, supported by legs. Desk top: box rotated. Legs: a couple of angled boxes. Lamp: cylinder stem, arm segments, cone shade, small emissive bulb; point light at shade.

Bookshelf: frame (two sides, back, shelves) with books: boxes with varied heights/widths/colors, some leaning. 30+ books across 3 shelves.

Cat: curled - use a torus for body, sphere head, small cone ears, tail curve (tube geometry). Cute.

Extra props: rug (cylinder flattened or circle), plant, stack of papers, pencils cup, mug, cushion, wall frames, yarn ball, jar, picture frames on walls, dust motes maybe.

Interaction: raycaster on lamp group click → toggle day/night. Change sky texture, sun intensity/color, ambient, lamp intensity, bulb emissive.

Camera: OrthographicCamera, positioned isometrically e.g. (10, 10, 10) looking at center. OrbitControls: enableRotate with minPolarAngle/maxPolarAngle equal to the iso polar angle? "limited to horizontal rotation and zoom" — so fix polar angle. Set minPolarAngle = maxPolarAngle = Math.atan2(...). Actually isometric polar angle: position (d, d, d) gives polar angle = atan(sqrt(2)/1)... Let's just set camera at (12, 12, 12)-ish and lock polar. minZoom/maxZoom.

Orthographic camera with zoom via OrbitControls: zoom changes camera.zoom — fine.

UI: small overlay label "Day/Night — click the lamp". Title.

Shadows through window: wall with window hole — need window cut out in wall geometry. Approach: build wall from boxes around window opening (left section, right section, top section, bottom section). That creates a real hole; sunlight shines through casting wall shadow with window-shaped light. 

Sky plane outside the window, large enough to cover the hole. Also a soft glow plane maybe.

Day sky: gradient canvas (top #87CEEB-ish to warm #ffe8c0 horizon). Night: #0b1026 to #1b2a4a. Add sun disc and moon disc drawn on canvas, plus stars at night. Redraw canvas on toggle.

Also maybe faint hemisphere light.

Lamp toggle animation: lerp intensities over ~0.6s. I'll implement simple lerp in animate loop toward target values.

Let me write the code carefully.

Scene layout: floor spans x from -6.5 to 6.5, z from -4.5 to 4.5 (width 13, depth 9). Walls: back wall at z = -4.5 (thickness 0.3), left wall at x = -6.5. Base: 15 x 1.2 x 11 centered, top at y=0? Let's put base top at y=0: base center y=-0.6. Floor on top of base: floor box 13.4 x 0.35 x 9.4, center y=0.175, so top ~0.35? Let's set floor top at y=0.35? Simpler: base top at y=0, floor sits y=0.1 center thickness 0.2, top at 0.2. Walls start at y=0.2.

Hmm, keep simple: base box height 1.2, center y = -0.6 (top at 0). Floor: 13 x 0.3 x 9, center y = 0.15, top at y = 0.3. Walls height 5.5, from y=0.3 to 5.8. Back wall: 13 wide, center z = -4.5+0.15 = -4.35, depth 0.3. Left wall: x = -6.5+0.15 = -6.35, width 0.3 (x), depth 9, center z=0.

Window in back wall: opening from x=1.5 to x=5.5? Let's center window at x=2.2, width 2.6, height 2.2, sill at y=2.2 (wall coords). Opening: x in [0.9, 3.5], y in [2.2, 4.4]. Build wall segments:
- left segment: x from -6.5 to 0.9 → width 7.4, center x = (-6.5+0.9)/2 = -2.8
- right segment: x from 3.5 to 6.5 → width 3.0, center x = 5.0
- bottom segment: x from 0.9 to 3.5, y from 0.3 to 2.2 → height 1.9
- top segment: x from 0.9 to 3.5, y from 4.4 to 5.8 → height 1.4

Wall height: 0.3 to 5.8 (5.5). Good.

Window frame: box frame around opening, plus cross bars (mullions): vertical bar and horizontal bar. Sill: box protruding.

Sky plane: at z = -4.35 - 0.35 = -4.9, size 20 x 12, positioned to cover. Actually just make it big: 30x16 centered at (2.2, 3, -6). Canvas texture 256x256 gradient + sun/moon + stars.

Sun directional light: position outside window: (2.2, 6.5, -9), target (0.5, 0.5, 2) inside room. Day: intensity ~2.2 warm white; night: intensity 0.05 (moonlight maybe bluish dim 0.15). Keep the dark blue moonlight faintly.

Also a big ambient/hemisphere light low.

Desk: drawing desk (drafting table) at right area: position (-2.5? ) Let's arrange: bookshelf along back wall left side? Window in back wall right side. Bookshelf against back wall left section: x from -6 to -1, z ~ -3.8. Desk on right under window? Tilted drawing board with lamp on it. Desk at (2.2, 0, -1.5) under window — lamp glow at night, sun through window onto desk. Cat on rug center-front (0, 0.3, 1.5). Good composition.

Desk construction: tilted top: box 2.6 x 0.12 x 1.8, rotated x by -0.45 rad (tilting back), positioned y ~1.5. Legs: two front legs boxes, back support. Add a small shelf under? Keep simple: 4 legs or 2 side panels. Use legs: front two at z offset, back two taller with tilt. Easier: build desk group, tilt only the top. Legs vertical: front legs height 1.1 at front edge (lower edge side). Top rotated around x so back edge higher. Position top center y=1.55, rotation.x = -0.5 (back up). Front edge y = 1.55 - sin? Fine, just make legs tall enough and overlapping.

Actually easier: create desk group; top mesh rotated; legs as boxes positioned to approximate. Let's compute: top width 2.6 (x), depth 1.8 (z). rotation.x = -0.5 means rotate top around x axis: front edge goes down (toward viewer +z). Point at local (0,0,+0.9) (front) rotates to y = -sin? Rotation about x by angle θ: y' = y cosθ - z sinθ... For θ=-0.5: y' = y cos(0.5) + z sin(0.5)? Let's not overthink — visually it'll be fine with legs of varying heights: front legs 1.0, back legs 1.9.

Legs: height = top_y_at_edge - floor. Front edge of top: y ≈ 1.55 - sin(0.5)*0.9 ≈ 1.55 - 0.43 = 1.12. Back edge: ≈ 1.55 + 0.43 = 1.98. Legs: front height 1.12 (center y=0.3+0.56), back height 1.98. OK approximate; overlap slightly into top.

Lamp on desk top: base cylinder on the tilted top — need lamp attached to tilted top group so it sits perpendicular. Make lamp as child of top mesh? Easier: create deskTop group at same rotation & position; lamp built upright within that group (its local y aligns with tilted normal). Put lamp group as child of top group; lamp local position (0.9, 0.06, -0.5). Click handler on lamp meshes.

Lamp design: base (cylinder r=0.22 h=0.08), lower arm (thin cylinder rotated), upper arm, shade (cone, open? use CylinderGeometry with different radii), bulb sphere emissive, point light inside shade. Pivot arms for two segments.

Bookshelf: width 4.2, height 3.6, depth 0.7. Position x=-3.6 center, z=-3.9, against back wall. Frame: sides, top, bottom, back panel, shelves (3 shelves → 4 rows?). Let's do 3 shelves rows → 4 compartments? Books: fill each row with books. 30+ books: rows of ~9 books. 4 rows × 9 = 36. Good.

Book colors palette: muted studio colors: #c95d63, #e0a458, #7f9c6f, #5b7a8c, #8d6f9e, #d9c27a, #b5553f, #4e6e5d, #a34a6b... varied heights 0.55-0.95 (row height ~0.85). Some books leaning (rotation.z on one or two). Vary depth 0.45-0.6, widths 0.18-0.32.

Rows: bottom shelf y start 0.3+0.15... Let's define shelf interior: shelf unit from y=0.3 (floor) to 3.9. Bottom board at y=0.45, then shelves at y=1.35, 2.25, 3.15, top at 3.85. Books stand on each board. Row height ~0.8.

Cat: curled up: torus (radius 0.42, tube 0.22) laid flat on floor at rug position? Rug: flattened cylinder radius 1.3 at (0.3,0.31,1.6). Cat on rug. Body torus rotated x = π/2, y ~0.45. Head sphere r=0.24 at front edge of torus. Ears: cones. Tail: TubeGeometry along arc curve around body. Eyes closed: two small torus arcs? Keep simple: small darker spheres/curved lines — could skip eyes, or use two tiny black spheres flattened. Ears: cone 0.09.

Extra props: 
- Rug (cylinder h=0.05, radius 1.4, color #a8546b with ring)
- Wall frames: 2-3 boxes with inner canvas-ish color on left wall and back wall
- Potted plant on floor near right
- Stack of books on floor + papers on desk (white boxes slightly rotated)
- Pencil cup with 3 pencils (thin cylinders) on desk or shelf
- Yarn ball + needle? Maybe skip
- Mug on desk
- Cushion
- Sunbeam: volumetric-ish — add a translucent plane "light shaft" through window? Nice touch: a transparent plane/prism from window into room with additive blending, visible in day. Use a PlaneGeometry rotated, opacity 0.12, color warm. Cheap and pretty. Toggle with day/night.

Dust motes: small Points drifting? Could add small sprites animating. Nice extra; keep simple with points + sin movement.

Day/night toggle animation: store targets: sunIntensity, hemisphereIntensity, ambient, lamp intensity, sky canvas redraw, bulb emissive, shaft opacity. Lerp each frame: current += (target-current)*0.08. Sky canvas: redraw instantly (cross-fade complicated) — could just swap texture at toggle; maybe fine. Or lerp sky via two textures... simpler: swap texture with a quick fade overlay. Just redraw canvas with night gradient; instant swap acceptable but less smooth. Alternative: keep one canvas, draw gradient each frame lerping colors between day/night palettes — that's cheap (256px canvas) and gives smooth transition. Do that: drawSky(t) where t is 0..1 night factor, lerping top/bottom colors, sun/moon position, star alpha. Redraw each frame while transitioning (or every frame — 256x256 gradient each frame is fine).

Also window glow at night? At night add faint bluish moonlight. Add moon on sky canvas.

UI overlay: title "The Attic Studio", subtitle, hint "Click the desk lamp to toggle day / night", and a small badge showing DAY/NIGHT state. Styled nicely.

OrbitControls limits: minPolarAngle = maxPolarAngle = some iso angle ~ 0.9 rad? Isometric: camera direction equal components → polar angle = atan(√2) ≈ 54.7356° from vertical = ~0.9553 rad. Limit azimuth? "limited to horizontal rotation and zoom" — maybe allow full horizontal rotation. Allow full azimuth, fixed polar, enablePan=false, zoom via ortho zoom: controls.minZoom=0.6, maxZoom=2.2. enableDamping.

Ortho camera setup: frustum size ~ 11; aspect from window. camera.position set to direction (1, 0.82, 1)*distance. Let target (0, 1.6, 0).

Raycast on click: collect lamp meshes; toggle; also cursor pointer on hover.

Shadows: renderer.shadowMap.enabled = true; type PCFSoftShadowMap. Directional light casts shadow with shadow camera bounds covering scene (~ -10..10). Point light castShadow at night for lamp — shadow-casting point light is 6 faces, expensive but scene small; enable castShadow on point light maybe with low map size 512. Do it: lampMain point light castShadow = true. Might be fine.

Also a soft fill directional? Use hemisphere light.

Materials: MeshStandardMaterial mostly.

Wood base: color #6b4226 with slight roughness; add darker edge trim.

Floor: lighter wood #b5855a. Maybe plank lines via canvas texture? Keep simple solid colors with subtle roughness; could add plank stripes via thin boxes... Use canvas texture for floor planks — nice. Simple: canvas with horizontal planks and slight color variation, applied to floor top. Cheap to make.

Walls: warm cream #e8dcc4 with slight texture? solid fine. Add wainscot? skip.

Let me now write the sky canvas function:

```
function drawSky(night){ // night 0..1
  const c = skyCanvas, ctx = c.getContext('2d');
  const top = lerpColor([120,178,214],[9,14,38],night);
  const mid = lerpColor([178,214,232],[28,38,72],night);
  const bot = lerpColor([255,224,178],[54,58,96],night);
  gradient...
  // sun (day) alpha 1-night: circle at (0.68,0.3)
  // moon (night) alpha night: circle at (0.68,0.3) pale with crater
  // stars alpha night: random dots fixed seed
}
```
Fixed star positions array generated once.

Light shaft: from window, a quad extending into room toward floor/desk. Use PlaneGeometry(2.4, 5), positioned and rotated to match sun direction roughly; material transparent additive, depthWrite false, DoubleSide. Opacity tied to sun intensity (day only). Also add a "light pool" on floor? skip.

Sun position: place light at (8? ) Let's compute window at back wall (z=-4.35), opening x in [0.9,3.5]. Sun rays should come through: direction from upper front-right? Sun outside behind the back wall: position (2.2, 7.5, -10), target (-1, 0.3, 3) → rays going into room toward front-left. Good, light pool lands on floor/rug area. Shadow camera: left/right/top/bottom ±9, near 1 far 30.

Night: moonlight — keep same directional but intensity ~0.12 bluish (#93a7d8). Lamp main light: point light at shade position, color #ffb066, intensity target day ~0.6? Actually desk lamp should be visible in day too but subtle: day intensity 0.5, night 3.5 (with decay). Use physical lights: renderer.useLegacyLights? In r170, default is physically correct lights (useLegacyLights removed default false). Point light intensity in candela-ish; with decay=2, need high intensity like 30. Hmm. In modern three (r155+), default lighting units: intensity of point light means candela. For a small scene, intensity 20-60 with decay 2 works. Directional light intensity ~3 for sun. Hemisphere ~0.6. Let me use: sun 3.0 day, 0.25 night; hemi 0.55 day, 0.18 night; lamp point 8 day? Lamp in day should be subtle: 4. Night: 40. Bulb emissiveIntensity 0.5 day → 3 night. Also small ambient light 0.15.

I'll tune reasonably; can't run to check, so choose safe values. Actually with decay 2 and distance maybe set distance=0 (infinite) but decay 2: at 1.5m distance, intensity 40/(1.5^2)=17.8 — quite bright. Use night 25, day 5. Lamp light positioned at shade, target desk.

Lamp bulb glow: emissive material lerp.

Also add a tiny warm spotlight from lamp toward desk? Point light suffices.

Cat tail: TubeGeometry along CatmullRom curve — fine.

Plant: pot (cylinder), foliage: 3-4 spheres flattened green.

Frames on wall: box frame + inner plane colored (painting: small canvas gradient?). Use simple two-tone: frame brown, mat cream, inner art circle/mountains via canvas texture? Keep simple colored planes.

Pencil cup: cylinder + 3 thin cylinders tilted.

Papers: 3 thin white boxes slightly rotated on the tilted board. Mug: cylinder + torus handle.

Books on floor stack: 3 boxes rotated.

Cushion: rounded box? Use a scaled sphere or box with rounded — just a flattened cylinder colored.

OK. Base: add small feet? Base is a thick slab; maybe add felt bottom. Fine.

Also title text on base front? Could add a small brass plate: box + no text (no font loading... could draw text on canvas texture — allowed, code-generated). Simple plate with engraved look via canvas "THE ATTIC STUDIO". Nice touch — canvas texture on a thin box front. Let's do it, small.

Now OrbitControls import via 'three/addons/controls/OrbitControls.js'.

Raycaster with recursive intersect against lamp group children.

Handle resize.

Zoom: ortho camera — controls.enableZoom true; zoom via dolly modifies camera.zoom; set minZoom/maxZoom.

Let me write the full HTML now. Keep code organized, ~600 lines. Careful with syntax.

Sky canvas draw: use `srgb` colors lerp function.

Star random positions: generate 60 seeds.

drawSky(nightFactor) every frame (cheap at 256x256? gradient fill each frame OK).

Actually redraw only when |nightFactor - lastDrawn| > 0.001 to save perf. Fine.

Light shaft: quad from window: position center between window and floor pool. Window center ~ (2.2, 3.3, -4.3). Sun direction target (-1,0.3,3) from (2.2,7.5,-10): dir = target-pos = (-3.2,-7.2,13) normalized. Shaft plane: create plane of width 2.4 (along x-ish) and length 7; orient: place at midpoint, rotate to align length along sun dir. Simplest: use a stretched plane with lookAt? I'll create geometry, position at window center, then use quaternion to aim from window center toward floor pool point (-1,0.35,2.5). Shaft mesh: PlaneGeometry(2.6, 7.5); mesh.position = midpoint; orient: mesh.lookAt? Plane's local +y should align with direction. Use a helper: set mesh quaternion from rotationY then rotation... Simplest robust: use THREE.Object3D aligning +Y axis to direction via quaternion.setFromUnitVectors(new Vector3(0,1,0), dir.normalized). Plane local +y is vertical in its plane; plane should contain direction. So geometry translate so plane spans from origin along +y: geometry.translate(0, 3.75, 0) so it extends 0..7.5 in +y. Then position at window center, quaternion setFromUnitVectors(up, dir). Width 2.6 along x local — after quaternion rotation the width direction may twist; acceptable. Opacity 0.10 day → 0 night. Also additive blending.

Floor shadow pool from window: real shadows already handle.

Cat eyes closed: skip; ear lines skip.

Books leaning: rotate.z slightly and shift.

Ensure ≥30 books: count. Rows: bottom row 9, second 8, third 9, top 9 = 35. Track placement line: x start = shelfLeft + 0.15; while x < right-0.2 place book; leftover gap: place small gap then leaning book. Simpler: fixed segment: width per row random.

I'll write a helper fillRow(shelfY, rowHeight, x0, x1).

Book rotation: none except leaning at end.

Also top of shelf: small plant/clock/photo frame.

OK write code.

Camera: frustum: const D = 6.2; camera = new OrthographicCamera(-D*aspect, D*aspect, D, -D, -50, 100). Position: dir iso: (1, 0.9, 1) normalized * 30 → pos ≈ (17.7, 15.9, 17.7)? Length of (1,0.9,1) = sqrt(1+0.81+1)=1.678; *20 → (11.9, 10.7, 11.9). polar angle = acos(0.9/1.678)= acos(0.536)= 57.6°. Fine — set min/maxPolarAngle = that. target (0,1.8,0).

controls: enablePan false, enableDamping, rotateSpeed 0.6, minZoom 0.55, maxZoom 2.4.

Now code. Also cursor pointer hover via raycast each frame? On pointermove throttled; fine.

Also make lamp clickable: store lampGroup; on click, raycast.

Day/night state object:
```
const state = { night: 0, target: 0 };
```
each frame: state.night += (target - state.night)*0.06; apply.

Apply function each frame:
- sun.intensity = lerp(3.2, 0.28, n)
- sun.color lerp between #fff2d8 and #8fa3d8
- hemi.intensity = lerp(0.55, 0.16, n)
- ambient maybe included in hemi; separate ambient 0.12
- lampLight.intensity = lerp(5, 34, n)
- bulbMat.emissiveIntensity = lerp(0.6, 2.6, n)
- shaft.material.opacity = lerp(0.12, 0.0, n)
- drawSky(n)
- badge text update when crossing 0.5.

Also small glow plane in window at night? Moon handled in sky.

Shade interior emissive? shade material with emissive at night — set shadeMat.emissive lerp.

Text on badge: "DAY" / "NIGHT".

Write the HTML/CSS: fullscreen canvas, overlay top-left title card with serif font, hint bottom center pill. Google fonts via link (allowed CDN): 'DM Serif Display' + 'Inter'. Use them.

Now write everything carefully.

Geometry details:

Base: 
```
const base = new THREE.Mesh(new THREE.BoxGeometry(15.5, 1.2, 11.5), woodDark);
base.position.y = -0.6;
```
Add trim stripe: thin box slightly larger? Add a bevel trim: box 15.9 x 0.18 x 11.9 at y=-0.15 color darker. Nice.

Floor: BoxGeometry(13.4, 0.3, 9.4), top y=0.3? set center y=0.15 → top 0.3, from y=0 to 0.3. Hmm earlier I used walls starting at 0.3. Keep floor center y=0.15, top=0.3.

Floor texture: canvas 512x512, wood planks horizontal: base #c69a6b, per-plank shade variation, thin dark lines. rotate? map onto box top face — box maps all faces same; fine.

Walls: color #ead9bd, roughness 0.95. Back wall segments at z=-4.5+0.15=-4.35, depth 0.3. Left wall x=-6.5+0.15=-6.35, BoxGeometry(0.3, 5.5, 9.4), center y = 0.3+2.75=3.05, z=0.

Wall segments (back): thickness 0.3, depth 0.3, width etc:
- left: from x -6.5 to 0.9: w=7.4, cx=-2.8
- right: x 3.5..6.5: w=3.0, cx=5.0
- bottom: x 0.9..3.5 (w=2.6, cx=2.2), y 0.3..2.2 (h=1.9, cy=1.25)
- top: x same, y 4.4..5.8 (h=1.4, cy=5.1)
Wall top at 5.8.

Window assembly at z=-4.35 (wall center): frame: outer frame boxes around opening: top/bottom/left/right boxes (width 0.18). Mullions: vertical bar (0.09 wide) at x=2.2, horizontal bar (0.09) at y=3.3, depth 0.12, color white-ish #f3ead9. Sill: box (3.0, 0.12, 0.5) at y=2.2, z=-4.25.

Glass? Keep clear (no glass, or very subtle transparent plane opacity 0.08). Skip glass; maybe add faint blue glass with opacity 0.15, MeshPhysicalMaterial transmission? Keep simple transparent plane with opacity 0.06 for sheen. Skip to avoid sorting issues — actually a slight glass makes window read nicely: plane with MeshStandardMaterial transparent opacity 0.12, color #cfe6ee, roughness 0.1. Add it.

Sky plane at z=-5.0, size (26, 14), position (2.2, 3.2, -5.2)? Center it x=0 to cover whole back: size 30x16 center (0, 3.5, -5.5). Canvas texture.

Also outside "ground"? Not needed.

Desk: group at (2.3, 0.3, -1.6)? Window at x 0.9..3.5; desk under window slightly left: x=2.1, z=-1.7.

Desk top group:
```
deskTop = new THREE.Group();
deskTop.position.set(0, 1.62, 0);
deskTop.rotation.x = -0.46;
```
top mesh: Box(2.7, 0.12, 1.7) at local (0,0,0). Front lip? add thin rail at front edge. Child mesh cast/receive shadow.

Legs in desk group (not rotated): front legs at z=+0.55, back legs z=-0.55. Front leg height: compute top front edge y: deskTop.position.y + (rotated front edge offset). rotation -0.46: local (0,0,0.85) → y = z*sin(rot)? Rotation about x: y' = y cosθ - z sinθ. θ=-0.46: y' = 0 - 0.85*sin(-0.46)= 0.85*0.443=0.377 (front edge UP?). Wait sin(-0.46) = -0.443; y' = -0.85*(-0.443)=+0.377. Hmm that raises front edge. For drawing desk, front should be lower: use rotation.x = +0.46? Then y' = -0.85*sin(0.46) = -0.377 (front down). Back edge z=-0.85: y' = +0.377. Good: rotation.x = 0.46 (with viewer at +z). Hmm but then the top faces up toward viewer/front — yes like a drawing slope facing viewer. Lamp arm placed near back edge (z negative local) which is raised. Good.

Desk group children positions in desk-local coords; desk group at (2.1, 0.3, -1.7) with rotation.y maybe slight -0.06 for natural feel? Keep 0 for simplicity but a slight rotation adds charm: desk.rotation.y = -0.08. Lamp as child of top group then, fine.

Legs (in desk group, floor-relative y from 0.3): front edge world-ish y = 0.3 + 1.62 - 0.377 = 1.54? Wait desk group children: deskTop.position.y is within desk group whose y=0.3. Let's just put desk group at y=0.3 and do math with local floor 0: top center local y=1.55; front edge 1.55-0.377=1.17; back edge 1.93. Front legs: height 1.17 → box (0.14,1.17,0.14) center y=0.585, at z=+0.55 (approx front: top spans z ±0.85 rotated; leg z ~ +0.55 ok). Back legs height 1.93, center y=0.965, z=-0.55. Also side aprons? add crossbar between back legs. Fine.

Lamp (child of deskTop, local): local coords: top plane at y=0 local (its own group rotated). Lamp base at (1.05, 0.07, -0.45). Base cylinder r=0.20 h=0.07. Lower arm: cylinder r=0.045 len 0.7, pivot at base top; rotate z to lean toward desk center: arm direction rotate around z by -0.5 (leaning toward -x?). Desk center is -x direction from lamp (lamp at x=1.05 → lean toward -x). Arm pivot object at (1.05, 0.12, -0.45); lower arm mesh child with geometry translated so its base at origin, length 0.7 along +y; pivot.rotation.z = 0.6 (leaning left/-x? rotation.z positive rotates +y toward +x? Rotation about z by θ: x' = x cosθ - y sinθ; y' = x sinθ + y cosθ. A point at (0, 0.7, 0) with θ=0.6 → x' = -0.7*sin(0.6) = -0.395 → leans toward -x. Good.)
Upper arm pivot at end of lower arm: position local (0,0.7,0) within lower pivot; rotation.z = -1.05 (lean other way) → its +y direction: x' = -sin(-1.05)... point (0,0.62,0), θ=-1.05: x' = -0.62*sin(-1.05)?? x' = x cosθ - y sinθ = 0 - 0.62*(-0.867) = +0.537 → leans toward +x. Hmm we want shade to come back toward desk center (-x from lamp base? shade over desk center area). Lamp at x=1.05 (right side), shade should hang around x≈0.2. Lower arm leans -x by 0.395 → upper pivot at x ≈ 1.05-0.395+... base at 1.05, lower pivot position (1.05, .12, -0.45); after rotation, end at x = 1.05 - 0.395 = 0.655. Upper arm should lean... from 0.655 toward center 0.1 → lean -x further: rotation.z positive again ~0.9: x' = -0.62*sin(0.9) = -0.485 → shade at x ≈ 0.17, y = 1.62-ish + 0.12+0.7*cos(0.6)+0.62*cos(0.9)... fine, approximate. Then shade: cone cylinder (r1=0.14, r2=0.34, h=0.34) at upper pivot end, oriented downward-ish: rotation.z to match upper arm angle then perpendicular. Simplify: shade as child of upper pivot with rotation.z = -2.2? Getting fiddly. Alternative: make lamp fully simple: base + one curved-ish arm + shade; but iterating blind is risky.

Simpler robust lamp: 
- base cylinder
- vertical slim pole h=0.85
- angled arm: thin cylinder rotated to lean toward desk center (rotation.z = 0.75, length 0.85), pivot at top of pole
- shade: cylinder cone attached at arm end, child of arm pivot with rotation.z = -0.75 + π? We want shade opening facing down-ish toward desk. If arm leans -x at rotation.z=0.75, arm local +y direction points (-sin0.75? x' = -y sinθ with θ=0.75 → x' = -0.85*0.682 = -0.58). Shade should point down (toward desk normal). Attach shade as child of arm pivot at local (0, 0.85, 0), with rotation.z = -0.75 + something to make shade's axis vertical. Arm pivot rotated by 0.75; child with rotation.z = -0.75 makes world rotation 0 → shade vertical (axis along local +y = world up within deskTop group). Then shade cone opening downward: ConeGeometry opening? Use CylinderGeometry(0.10, 0.34, 0.36, 24, 1, true) — top radius 0.10, bottom radius 0.34, open-ended; position shade at child origin (0,0.85+... ) hmm place shade child at (0, 0.85, 0) of arm pivot, its center at that point — shade hangs around arm end. Opening down means radius 0.34 at bottom: CylinderGeometry(radiusTop, radiusBottom, height). radiusTop=0.10 (attach to arm), radiusBottom=0.34 (opening). Good.
- bulb: small sphere at (0, 0.72, 0) world-in-lamp coords, emissive.
- point light at bulb position — child of arm pivot at (0, 0.78, 0)? Light position world = lamp sits above desk; fine.

But arms/shade as children of deskTop group: within deskTop local coords (tilted), shade axis "vertical" in deskTop local = normal to tilted board. That's fine and correct physically (lamp stands normal to the tilted surface).

Lamp click targets: base, pole, arm, shade, bulb meshes.

Compute arm pivot heights: pole from base top (y=0.1) up 0.75 → pole center y=0.1+0.375. Arm pivot at (lampX, 0.1+0.75, lampZ) = local (1.05, 0.85, -0.45). Arm cylinder geometry translated y+0.425 (len 0.85). rotation.z = 0.75.

Shade world-ish (deskTop local): arm pivot (1.05, 0.85, -0.45) + end offset: local arm dir rotated: (0,0.85,0) rotated by 0.75: x = -0.85 sin(0.75) = -0.58, y = 0.85 cos(0.75) = 0.62. End at (0.47, 1.47, -0.45). Shade center at end: shade child of arm pivot at (0, 0.85, 0), rotation.z = -0.75 → world axis vertical. Shade glow light at child (0, 0.85-0.15, 0)? place light at (0, 0.62, 0) relative to arm pivot (just below shade mouth). Bulb sphere at (0, 0.68, 0). Good. Lamp overall height ~1.47 above board — at day tilt looks natural.

Lamp scale maybe 1.1. Fine.

Shadow casting: all meshes castShadow = true (set via traversal), floor/walls/base receiveShadow. Desk receives.

Bookshelf: group at (-3.5, 0.3, -3.75). Frame width 4.4, depth 0.72, height 3.6. Components:
- back panel: Box(4.4, 3.6, 0.08) at z=-0.32
- left/right sides: Box(0.09, 3.6, 0.72)
- top/bottom: Box(4.4, 0.09, 0.72) at y=0.045 and y=3.6-0.045
- 3 inner shelves: Box(4.22, 0.07, 0.66) at y = 1.0, 1.95, 2.9
Rows (book standing surfaces): y=0.09 (bottom board top ~0.09?), bottom board center 0.045 thickness 0.09 → surface at 0.09. Rows: surfaces at y=0.09, 1.035, 2.0 (shelf top = 1.95+0.035), 2.94. Row heights: 1.0-0.09=0.91? next surface 1.035 → row h 0.945. Row 3: 2.0-1.035=0.965; row 4: 2.94-2.0=0.94, top 3.6-2.94=0.66 limit. Books height ~0.62-0.82 fine.

Shelves color: walnut #7a4f2e; books palette.

Books generation loop: for each row, x from -2.05 to +2.05 (interior width 4.22 minus margins). while x < 1.95: w = rand(0.16, 0.30); h = rand(0.55, 0.78); d = rand(0.4, 0.58); create book box at (x + w/2, surfaceY + h/2, jitter z small); random color; ~12% chance gap (x += 0.12); last book per row leaning with rotation.z = -0.18 if gap left small. Count → ensures ~30+: interior width 4.1 / avg width 0.23 ≈ 17 per row? That's plenty; cap loop count ~ 18 per row. Good, 60+ books — requirement at least 30, fine. But visually too dense? Widths 0.16-0.3, ~16/row. Fine.

Add one horizontal stack on top of shelf + tiny clock: top surface y=3.6: small sphere clock? Add small plant pot or vase. Keep: stack of 2 horizontal books + small vase cylinder.

Cat: group at (0.2, 0.3, 1.7), rotation.y = -0.5.
- rug: CylinderGeometry(1.35, 1.35, 0.06, 40) at y=0.33; plus inner ring torus? add TorusGeometry flat ring on rug color lighter. Or second cylinder smaller lighter on top y=0.365 r=1.0.
- kitty body: TorusGeometry(0.40, 0.21, 16, 32) rotated x=π/2, at y=0.3+0.06+0.21 = approx 0.57 → in group local y=0.27? group at y=0.3: body y local 0.27.
- head: sphere r=0.23 at local (0.38, 0.30, 0.18)? Place at front of torus: position (0.15, 0.30, 0.42). Ears: cones r=0.075 h=0.14 at head top ±x.
- tail: TubeGeometry along curve from around body to front, radius 0.075.
Cat color #d8a05a? or gray #9a8f85, with darker stripes? Keep single color + darker ears maybe. Gray tabbby: #8f857b, ears pink inner skip.

Plant: at (5.6, 0.3, -3.4)? Right side near wall. Pot: CylinderGeometry(0.32, 0.24, 0.45) terracotta #b5654a; leaves: 5 spheres r 0.22-0.3 scaled, color #5d7f4e / #6d8f5a, positioned fanned.

Frames on back wall right of window? Back wall left section has bookshelf covering most; place frames on left wall instead: 3 frames (Box frame + inner plane art). Left wall x=-6.35, inner face at x=-6.2; frames at x=-6.15, facing +x, positions z=-1.5, 0.3, 2.1, y=3.6-4.2 varied. Inner art: canvas textures — draw simple: sun/mountain? Simple color blocks: gradient + circle. Use one small canvas texture reused with different hue? Create 3 mini canvases. Fine, or plain colors. I'll do tiny canvas art: sky gradient + circle sun + hill. Simple.

Floor stack of books at (4.6, 0.3, 1.8): 3 boxes rotated.

Mug on desk: cylinder r=0.12 h=0.22 color #d9c27a at desk top local? Place mug on desk board: child of deskTop at (-0.6, 0.17, 0.25)? deskTop local y ~0.11 (top at 0.06). Mug at local (-0.65, 0.11+0.11, 0.3). Its axes: mug upright within tilted plane — as child of deskTop, cylinder along local y = board normal: correct.

Papers: child of deskTop at (0, 0.075, 0.25): 3 thin boxes 0.62x0.02x0.8 rotated slightly. Wait lamp at x=1.05 and shade lands x~0.47 — papers centered at x=-0.2 width 0.62 → x range -0.51..0.11 ok.

Pencil cup: child of deskTop at (-0.95, 0.12, -0.35): cylinder r=0.11 h=0.24 + 3 pencils (thin cylinders r=0.025 len 0.5) tilted.

Cushion: at (-4.9, 0.32, 0.9): flattened cylinder r=0.55 h=0.22 color #c96f5e.

Yarn ball: sphere r=0.2 color #d97b8f with a line: small torus around? Add 2 torus rings radius 0.2 tube 0.03 tilted, same color darker. At (-4.4, 0.5, 1.9). Needle: thin cylinder lying nearby. Skip needle.

Wall hanging: small shelf? enough.

Dust motes: Points with 40 particles in room volume, size 0.04, color #ffe9c0, transparent opacity 0.5; drift: positions update y = base + sin(t+seed)*0.2. Additive blending.

Brass plate on base front: box (3.2, 0.5, 0.08) at (0, -0.35, 5.76)? base front at z=5.75. Plate at z=5.76, canvas texture text "THE ATTIC STUDIO". Base front face at z=5.75 (11.5/2=5.75). Plate z=5.77, y=-0.4.

Light shaft: created as described; also add a floor light pool? Real shadow handles.

Toggle day/night also toggles lamp "on" cursor? Also update hint text.

Let me now write the code. Also `renderer.outputColorSpace` default SRGB; set toneMapping ACESFilmic, exposure 1.05.

Sky canvas texture: `skyTex.colorSpace = THREE.SRGBColorSpace;` update each redraw, needsUpdate = true.

Sun disc in sky drawn day; moon at night; stars by night alpha.

drawSky(n):
```
const g = ctx.createLinearGradient(0,0,0,h);
top/mid/bot lerped
ctx.fillRect
// stars
if(n>0.02){ ctx.globalAlpha=n*0.9; for star: fillStyle white; fillRect(x,y,1.6,1.6) or arc }
ctx.globalAlpha=1
// sun
if(n<0.98){ alpha=1-n; radial gradient circle at (0.66w, 0.30h) r=26 color #fff6d8 }
// moon
if(n>0.02){ alpha=n; circle at (0.66w,0.28h) r=20 #e8ecf4; craters: few darker circles alpha n*0.5; also glow }
```

Lerp color helper: parse hex arrays.

Stars: precompute 70 {x: rand, y: rand*0.6, s: 0.5+rand*1.2}.

Light shaft texture: gradient alpha canvas? Use MeshBasicMaterial with color #ffedbe, transparent, opacity animated, blending additive, depthWrite false. Slight gradient would be nicer but fine; maybe use a canvas gradient texture (vertical fade). Do canvas 16x128 gradient white→transparent, use as alphaMap. Easy: create gradient texture, use as `map` with color tint and alpha? Use `alphaMap` + transparent. alphaMap uses green channel. Fine.

Also add subtle vignette? skip.

Hover cursor: pointermove raycast; set container style cursor.

Click handler: on 'pointerdown' + 'pointerup' delta small → treat click. Simpler: 'click' event with raycast; OrbitControls also uses pointer events but click still fires; if user drags, click fires after drag? Click fires after pointerup regardless; check movement: record pointerdown pos; on click, if moved > 6px, ignore.

Also toggle on shade/arm/base.

Now finalize numbers for lights:
- hemi = HemisphereLight(#cfe4ff, #8a6f4d, 0.55)
- sun = DirectionalLight(#ffe3b0, 3.0), pos (2.2, 8.5, -11), target (0.5, 0.4, 2.5). castShadow true; shadow.mapSize 2048; camera left -10 right 10 top 10 bottom -10, near 2 far 30, bias -0.0005, normalBias 0.02.
- ambient = AmbientLight(#ffffff, 0.12)? with hemi maybe enough; keep small 0.08.
- lamp = PointLight(#ffab5e, 5, 0, 2) decay 2. castShadow true; shadow.mapSize 512; bias -0.005.
- moon? sun handles night dim bluish.

At night lamp intensity 34: at distance 1m → 34/1=34 — very bright; with decay 2 at 0.5m → 136 too hot? Physical falloff: intensity/(d²). d=0.6 → 94; that's huge overexposure. Hmm. For night main light, maybe intensity 8, at 1m → 8 bright. Let's use night lamp intensity 14, distance to desk surface ~0.5m → 14/0.25 = 56 too hot? Wait physical: L = intensity/d² with decay 2: d=0.5, d²=0.25, 14/0.25=56. That's enormous. Actually three.js point light intensity with decay 2: color * intensity / (d^decay). So to get ~2-3 at 0.9m distance: intensity = 2.5 * 0.81 ≈ 2.0? Hmm: at d=1.0, intensity 3 → contributes 3. At 0.5m → 12. Bright but lamp very close to desk is expected warm hot spot. Nominally set lamp intensity day 1.5, night 9. At 2m: 9/4=2.25. Good.

Directional 3.0 renders nicely with ACES.

Point light shadow near 0.05 far 12.

Tone mapping exposure 1.1.

Now UI: 
```
<div class="hud">
  <h1>The Attic Studio</h1>
  <p>A miniature cutaway — illustrator's corner</p>
</div>
<div class="hint" id="hint">Click the desk lamp to toggle day / night</div>
<div class="badge" id="badge">☀ Day</div>
```
Use text badge "Day" / "Night" with dot.

Fonts: DM Serif Display + Inter via Google Fonts link.

Write it all. Also ensure controls: `controls.minPolarAngle = controls.maxPolarAngle = polar;` where polar = Math.atan2(Math.hypot(px,pz), py)? Camera offset (x,y,z) from target: polar = atan2(sqrt(x²+z²), y). offset = (11.5, 9.6, 11.5) → sqrt(2*132.25)=16.26, polar = atan2(16.26, 9.6) = 59.5° = 1.0386 rad.

Set min/maxAzimuth? "limited to horizontal rotation" implies no vertical orbit — that's the polar lock. Keep azimuth free.

minZoom 0.6 maxZoom 2.6.

Check imports: three, OrbitControls.

Write the final code now, being careful with syntax. Also `renderer.shadowMap.enabled`. For ortho camera shadows, directional light shadow camera independent — fine.

Floor receiveShadow; walls receiveShadow; base receive.

Wall art canvases: create function makeArt(c1,c2,shape) returns CanvasTexture. Simpler: 3 colors with circle.

Frame art: plane 0.5x0.62.

Also add a small rug outside? done.

Books palette array of hex strings.

Let me also add wall top caps? cutaway tops: walls have thickness; add trim caps (thin boxes) on top of walls color darker wood to finish the cutaway look. Nice: back wall cap Box(13, 0.14, 0.4) at y=5.85; left wall cap Box(0.4, 0.14, 9.4). 

Also floor side trim: base trim done.

Catafix: base top y=0; floor from y=0 to 0.3.

Let me write:

```html
<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8"/>
<meta name="viewport" content="width=device-width, initial-scale=1"/>
<title>The Attic Studio</title>
<link fonts...>
<style>...</style>
</head>
<body>
<div id="app"></div>
<div class="hud">...</div>
<div class="hint" id="hint">...</div>
<div class="badge" id="badge"><span class="dot"></span><span id="badgeText">Day</span></div>
<script type="importmap">...</script>
<script type="module">
import * as THREE from 'three';
import { OrbitControls } from 'three/addons/controls/OrbitControls.js';
...
</script>
</body>
</html>
```

Now full JS. Let me be methodical.

```js
const app = document.getElementById('app');
const scene = new THREE.Scene();
scene.background = new THREE.Color('#1a1d26'); // behind? Canvas has its own bg; we show a nice backdrop via CSS gradient behind canvas? Canvas covers all; background color should complement: warm dark studio vibe: #2b2f3a? Use #232733.

const renderer = new THREE.WebGLRenderer({antialias:true});
renderer.setPixelRatio(Math.min(devicePixelRatio,2));
renderer.setSize(innerWidth, innerHeight);
renderer.shadowMap.enabled = true;
renderer.shadowMap.type = THREE.PCFSoftShadowMap;
renderer.toneMapping = THREE.ACESFilmicToneMapping;
renderer.toneMappingExposure = 1.12;
app.appendChild(renderer.domElement);

const aspect = innerWidth/innerHeight;
const D = 6.4;
const camera = new THREE.OrthographicCamera(-D*aspect, D*aspect, D, -D, 0.1, 100);
camera.position.set(11.5, 9.6, 11.5);
const target = new THREE.Vector3(0, 2.0, 0);

const controls = new OrbitControls(camera, renderer.domElement);
controls.target.copy(target);
controls.enableDamping = true;
controls.dampingFactor = 0.08;
controls.enablePan = false;
controls.rotateSpeed = 0.55;
controls.minZoom = 0.55;
controls.maxZoom = 2.6;
const polar = Math.atan2(Math.hypot(11.5, 11.5), 9.6);
controls.minPolarAngle = polar; controls.maxPolarAngle = polar;
controls.update();
```
Camera offset y: camera.position relative to target; actual polar computed from offset (11.5, 7.6?, ...). Wait camera.position (11.5, 9.6, 11.5), target (0,2,0): offset = (11.5, 7.6, 11.5). polar = atan2(hypot(11.5,11.5)=16.26, 7.6) = atan2(16.26,7.6) ≈ 1.131 rad (64.8°). Set both min/max to that.

Hmm that's quite low-angle (more horizontal). Isometric classic: polar 54.7° (camera above equal axes). Let's set offset (10, 11.5, 10): polar = atan2(14.14, 11.5) = atan2(14.14,11.5) = 0.887 rad (50.8°). Eh. Classic iso: elevation angle = atan(1/√2) = 35.26° above horizon; polar = 54.74°. Then offset y = sqrt(2)*d... Let offset = (a, b, a) with elevation 35.26°: horizontal dist = a√2, vertical = b, tan(35.26)= b/(a√2) → b = a√2 * 0.7071 = a. So offset (a, a, a) with a=10 → (10,10,10): polar = atan2(√200, 10) = atan2(14.14,10) = 54.7°. Nice — camera.position = (10, 12, 10) (target y 2 → offset y 10). polar = atan2(14.142, 10) = 0.9553. 

Lights:

```js
const hemi = new THREE.HemisphereLight(0xd6e6ff, 0x8a6a44, 0.55);
const amb = new THREE.AmbientLight(0xffffff, 0.10);
const sun = new THREE.DirectionalLight(0xffe2b0, 3.0);
sun.position.set(2.0, 8.5, -11);
sun.target.position.set(1.2, 0.2, 3.5);
scene.add(sun.target);
sun.castShadow = true;
sun.shadow.mapSize.set(2048, 2048);
sun.shadow.camera.left=-10; right=10; top=10; bottom=-10; near=1; far=32;
sun.shadow.bias = -0.0004; sun.shadow.normalBias = 0.03;
```
Sun target inside room (1.2, 0.2, 3.5): rays from behind-top-center going toward front-left. Pool of light falls on floor front-left. Desk at x=2.1 under window: light shaft passes over/through? Window at x 0.9..3.5; rays go to target (1.2,0.2,3.5) direction (−0.8? ) from (2.0,8.5,-11): dir = (0.8? ) target - pos = (1.2-2.0, 0.2-8.5, 3.5+11) = (-0.8, -8.3, 14.5). Direction mostly forward-down. The desk at (2.1,~1.5,-1.7) — direction from window to desk roughly (0.1? ) — desk shadow region... fine, sun will splash across floor/rug. Shaft visual: from window center (2.2, 3.3, -4.3) toward floor pool (0.5, 0.35, 4)? Compute shaft dir = pool - windowCenter = (-1.7, -2.95, 8.3) normalized. Shaft length ~9. Plane width 2.5. Position at windowCenter. translate geometry +y half length. quaternion from up to dir... geometry along +y with direction dir: quaternion setFromUnitVectors((0,1,0), dir). Mesh position at windowCenter. The plane will be vertical-ish sheet; DoubleSide, additive. Slight offset along x to face camera-ish — fine as is. Width along local x; after quaternion the x-axis stays roughly global x? Quaternion from (0,1,0) to dir where dir has z and y components but small x: rotation axis is perpendicular (mostly z/x mix) — plane width axis roughly global x. 

Lamp light:
```js
const lampLight = new THREE.PointLight(0xffa95e, 1.5, 0, 2);
lampLight.castShadow = true;
lampLight.shadow.mapSize.set(512,512);
lampLight.shadow.bias = -0.01;
```
Attached as child of upperArm pivot at (0, 0.55, 0)? under shade: shade center at (0,0.85,0) (child of armPivot at its end), mouth at ~ (0, 0.85-0.18=0.67, 0). Light at (0, 0.6, 0). Good.

Bulb: sphere r=0.07 at (0, 0.66, 0) child of arm pivot, emissive material.

Materials via helper: `const M = (c, r=0.85, m=0) => new THREE.MeshStandardMaterial({color:c, roughness:r, metalness:m});`

Helper mesh maker:
```js
function box(w,h,d,mat,x,y,z,cast=true,recv=true){ const me=new THREE.Mesh(new THREE.BoxGeometry(w,h,d), mat); me.position.set(x,y,z); me.castShadow=cast; me.receiveShadow=recv; return me; }
```

Wood floor canvas texture:
```js
function makeFloorTexture(){
  const c = document.createElement('canvas'); c.width=c.height=512;
  const ctx=c.getContext('2d');
  const plankH=64;
  for(let y=0;y<8;y++){
    const shade = 0.9 + Math.random()*0.2;
    ctx.fillStyle = shadeColor('#c79a68', shade);
    ctx.fillRect(0,y*plankH,512,plankH);
    ctx.fillStyle='rgba(90,60,35,0.55)'; ctx.fillRect(0,y*plankH,512,2);
    // grain lines
    ctx.strokeStyle='rgba(120,80,45,0.25)';
    for(let i=0;i<4;i++){ ctx.beginPath(); const gy=y*plankH+10+Math.random()*(plankH-20); ctx.moveTo(0,gy); ctx.bezierCurveTo(170,gy+rand, 340,gy-rand,512,gy+rand); ctx.stroke(); }
    // plank end seams
    const sx=Math.random()*512; ctx.fillStyle='rgba(90,60,35,0.5)'; ctx.fillRect(sx,y*plankH,2,plankH);
  }
  const t=new THREE.CanvasTexture(c); t.colorSpace=THREE.SRGBColorSpace; t.wrapS=t.wrapT=THREE.RepeatWrapping; t.repeat.set(2,1.4); t.anisotropy=8; return t;
}
```
shadeColor helper: convert hex to rgb, multiply.

Base wood texture? plain color fine: #5d3d24, plus trim #4a2f1c.

Walls plain: #ecdfc6? slightly warm cream; maybe texture skip.

Sky canvas as described.

Brass plate text:
```js
function makePlateTexture(){ canvas 512x96; gradient gold; text 'THE ATTIC STUDIO' letterspaced dark engraved }
```

Wall art maker as described.

Now build everything in code sequentially. Track lampClickable array.

Dust motes:
```js
const moteCount=45; positions Float32Array; seed array;
const moteGeo=new THREE.BufferGeometry(); set attribute position;
const moteMat=new THREE.PointsMaterial({color:0xffe6b8,size:0.05,transparent:true,opacity:0.55,depthWrite:false, blending:AdditiveBlending, sizeAttenuation:false?});
```
sizeAttenuation false gives constant px size — with ortho fine: size 3? PointsMaterial size in px when sizeAttenuation false. Use size 3.

Animate: positions y = base + Math.sin(t*0.5 + seed)*0.25; x sway. update attribute each frame — 45 points fine.

State & toggle:

```js
const toggleState = { night: 0, target: 0 };
function toggleLamp(){ toggleState.target = toggleState.target > 0.5 ? 0 : 1; updateBadge(toggleState.target===1); }
```
Badge updates when target set (or when night crosses .5). Simpler update at toggle.

Per frame:
```js
toggleState.night += (toggleState.target - toggleState.night) * 0.055;
const n = toggleState.night;
sun.intensity = lerp(3.0, 0.22, n);
sun.color.lerpColors(new Color(0xffe2b0), new Color(0x91a6d6), n);
hemi.intensity = lerp(0.55, 0.16, n);
amb.intensity = lerp(0.10, 0.05, n);
lampLight.intensity = lerp(1.5, 10.0, n);
bulbMat.emissiveIntensity = lerp(0.7, 3.2, n);
shadeMat.emissiveIntensity = lerp(0.0, 0.55, n);
shaft.material.opacity = lerp(0.16, 0.0, n);
drawSky(n);
```
Pre-create Colors to avoid GC: const C_SUN_DAY etc.

Also badge style change: body class 'night' toggling CSS (badge color).

Cursor hover: raycast on pointermove.

Click: pointerdown store; pointerup: if dist<6 and raycast hits lamp → toggleLamp.

Resize handler.

Edge: OrbitControls with ortho: zoom handled.

Let me also double check bookshelf interior width: shelf frame width 4.4, sides 0.09 → interior ~4.22. Books x from -2.05..2.05.

Books lean: rotate around z; pivot at bottom: set geometry translated so origin at bottom center: geo.translate(0, h/2, 0) then mesh.position.y = surfaceY; leaning rotation.z=-0.2 with position adjusted x.

Compute per row surfaceY and maxH.

Write fillRow(surfaceY, maxH, count...) — put books z at -0.02 jitter.

Total books ~ (4.2 / ~0.21 avg per book) ≈ 20 per row × 4 rows = 80 — too many? Avg width (0.16+0.30)/2 = 0.23, plus gaps. ~18/row. 72 books. That's a lot of meshes but fine (<100 draw calls). Could merge but unnecessary. Actually drawing 72 boxes fine.

Hmm keep some rows sparser: probability of skip 0.15.

Top of shelf decor: stack: 2 flat boxes (0.9 x 0.12 x 0.65) + vase.

Frames on left wall: positions z = -2.2, -0.6, 1.0? Left wall is at x=-6.35; frames at x=-6.17 facing +x (rotation.y = π/2). y around 3.6, sizes ~0.7x0.9.

Walls also get a small clock? add round clock on back wall left of window: cylinder rotated facing viewer (z-), at (-0.6? ) wall inner face z=-4.2; clock at (-1.2, 4.3, -4.15)? back wall left segment spans -6.5..0.9, so x=-1.8, y=4.4. Clock: cylinder r=0.28 h=0.08 axis z, frame color, face white, hands thin boxes. Cute detail. Let's include simple clock.

Right wall absent (cutaway). Floor front-right area: floor books stack + a small stool? stool: cylinder seat + 3 legs near desk? Add simple stool: at (4.9,0.3,0.4): seat cylinder r=0.34 h=0.1 at y=1.0? plus legs. Fine.

OK writing final code. Also remember tone: warm, playful.

One more: "bulb" also small point light in front of lamp might blow shadows; castShadow true gives shade shadow — nice.

Point light shadows with many meshes fine.

Badge text: DAY / NIGHT with emoji-ish dot color.

CSS: overlay pointer-events none except none needed. Hint pill bottom center. HUD top-left with frosted card.

Write it. Also ensure no external images. Fonts via Google.

Potential pitfall: OrbitControls + click on lamp: controls listen on same domElement; our pointerdown/up on same element fine.

Let me write everything now, carefully checking syntax as I go.

For shadeMat emissive: MeshStandardMaterial({color:0x2f4a3a?}) Let's make lamp shade dark teal #2e5a4c with emissive #ffb26b low at night? Emissive on standard material with emissive color; animate emissiveIntensity.

Also shade interior: since open-ended cylinder with DoubleSide? Use side: THREE.DoubleSide so interior visible; add inner emissive disc? Add small emissive disc at shade mouth underside: circle r=0.30 at (0, -0.17, 0) relative to shade center rotated? Use a small sphere bulb only + point light; enough.

Set shade opening down: cylinder radiusTop 0.09 (attach), radiusBottom 0.32 (mouth), height 0.34, openEnded true, DoubleSide.

Lamp group assembly (child of deskTop at lampLocal):

```js
const lamp = new THREE.Group();
lamp.position.set(1.02, 0.06, -0.42); // on board top surface (board top local y=0.06)
```
Wait board top at local y=0.06 (box thickness 0.12 centered at 0). So lamp base center y = 0.06+0.035=0.095. Put lamp group origin at board surface: lamp.position.set(1.02, 0.06, -0.42).

base: cylinder(0.20, 0.24, 0.07) at y=0.035
pole: cylinder(0.045, 0.045, 0.78) at y=0.07+0.39=0.46
armPivot group at y=0.85; arm mesh cylinder(0.04,0.04,0.85) translated y+0.425, rotation? set armPivot.rotation.z = 0.75; arm mesh as child of armPivot.
shade assembly child of armPivot:
- joint sphere r=0.07 at (0,0.85,0)
- shade group at (0, 0.85, 0) rotation.z = -0.75: contains shade cylinder at y=0.02? shade center slightly below joint: shade at (0,-0.05,0)? Shade cone: center y=0; cylinder height 0.34 → spans -0.17..0.17. Place at (0, 0.02, 0). 
- bulb at shade-local (0, -0.10, 0) sphere r=0.075
- lampLight at shade-local (0, -0.16, 0) — wait light should be inside shade near mouth: (0, -0.12, 0).
- shade interior emissive disc? skip.

Click targets: base, pole, arm mesh, shade cone, bulb, joint. Push into array via traversal after build: lamp.traverse(o => o.isMesh && lampClickable.push(o)).

Lamp accent color: metal #3b3f46 with brass joints #c9a15a.

Desk color: warm wood #8a5a34 top (drawing board), legs darker.

Bookshelf color: #6e4630 wood.

Floor texture repeat 2.2 x 1.6.

Cat colors: body #b98a63? Let's do warm gray #a39688; ears same; tail same. Add a subtle chest patch? skip.

Cat ears: cone 0.08 h 0.16 at head top rotated slightly outward.

Head at local (0.30, 0.34, 0.28)? Body torus center local (0,0.27,0) radius 0.40 tube 0.21: outer extent 0.61. Head sphere r 0.22 at (0.34, 0.30, 0.30) — overlapping torus edge. Tail: curve points [(-0.45,0.18,0.25), (-0.15,0.14,0.55), (0.28,0.16,0.55), (0.52,0.20,0.28)]? Tail wraps front. Tube radius 0.065. CatmullRom through those. Cute.

Rug: colors #b5566a outer, #d9a05a inner ring.

Plant leaves: spheres flattened scale(1,1.3,0.8)? fine.

Clock: face canvas? plain white + black hands boxes: hour hand box (0.02,0.14,0.02) rotated z=... place on wall inner face. Simplify: cylinder white + frame torus? Use: cylinder(0.30,0.30,0.07) rotated x=π/2 at z=-4.18 (inner face -4.2) facing +z; face material white on +z side? cylinder side vs caps — caps get same material; make separate: frame cylinder dark wood, face circle mesh (CircleGeometry r=0.26) white at z=-4.14, hands: two thin boxes at z=-4.13. 

OK now write. Count books displayed in HUD? not needed.

Also desk papers: box(0.66,0.02,0.85, paperMat, x,y,z) slight rotations y.

Mug: cylinder(0.11,0.10,0.22) + handle torus(0.07,0.018, 8, 20, π) rotated.

Pencil cup & pencils: cup cylinder open? just cylinder. Pencils: cylinder(0.02,0.02,0.55) colored yellow/red/green tilted rotations.

Cushion: cylinder(0.55,0.60,0.24, 24) color #c96f5e at (-4.85, 0.42, 0.9).

Floor stack: 3 books flat rotated y various at (4.7,0.3,1.6): widths 0.9,0.75,0.85.

Plant at (5.35, 0.3, -3.3).

Stool at (4.85, 0.3, 0.9)? Might clutter with stack; move stool to (5.2, 0.3, -0.3) near desk. seat cylinder r 0.36 h 0.09 at y 0.95; legs 3 cylinders r0.045 h0.95 at radius 0.28 angles 0,120,240.

Frames left wall z -2.4, -0.8, 0.8, y 3.7, sizes alternating.

Wall clock at (-1.9, 4.35).

Total draw calls ~150, fine.

Now writing the actual final file. Also double-check `lerpColor` helper:

```js
function lerpHex(a, b, t){ const ca=parseInt(a.slice(1),16), cb=parseInt(b.slice(1),16);
 const r=Math.round(lerp((ca>>16)&255,(cb>>16)&255,t));
 const g=Math.round(lerp((ca>>8)&255,(cb>>8)&255,t));
 const bl=Math.round(lerp(ca&255,cb&255,t));
 return '#'+((1<<24)+(r<<16)+(g<<8)+bl).toString(16).slice(1); }
```
For sky gradient use rgb arrays directly.

drawSky(n):
```js
const skyC = document.createElement('canvas'); skyC.width=256; skyC.height=256;
const sctx = skyC.getContext('2d');
const skyTex = new THREE.CanvasTexture(skyC); skyTex.colorSpace=THREE.SRGBColorSpace;
function drawSky(n){
  const top = lerpRGB([86,148,205],[10,14,36],n);
  const mid = lerpRGB([168,203,228],[30,40,74],n);
  const bot = lerpRGB([255,214,160],[64,66,102],n);
  const g = sctx.createLinearGradient(0,0,0,256);
  g.addColorStop(0,rgb(top)); g.addColorStop(0.55,rgb(mid)); g.addColorStop(1,rgb(bot));
  sctx.fillStyle=g; sctx.fillRect(0,0,256,256);
  // stars
  if(n>0.03){ sctx.save(); for(const s of stars){ sctx.globalAlpha = n*(0.35+0.65*s.a); sctx.fillStyle='#ffffff'; sctx.beginPath(); sctx.arc(s.x*256, s.y*150, s.r, 0, 7); sctx.fill(); } sctx.restore(); }
  // sun
  if(n<0.97){ const a=1-n; sctx.save(); sctx.globalAlpha=a;
    const rg=sctx.createRadialGradient(168,74,4, 168,74,46); rg.addColorStop(0,'rgba(255,250,225,1)'); rg.addColorStop(0.35,'rgba(255,236,170,0.9)'); rg.addColorStop(1,'rgba(255,226,150,0)');
    sctx.fillStyle=rg; sctx.beginPath(); sctx.arc(168,74,46,0,7); sctx.fill();
    sctx.fillStyle='#fff7dd'; sctx.beginPath(); sctx.arc(168,74,17,0,7); sctx.fill(); sctx.restore(); }
  // moon
  if(n>0.03){ sctx.save(); sctx.globalAlpha=n;
    const rg=sctx.createRadialGradient(168,74,4, 168,74,44); rg.addColorStop(0,'rgba(235,240,252,0.9)'); rg.addColorStop(1,'rgba(235,240,252,0)');
    sctx.fillStyle=rg; sctx.beginPath(); sctx.arc(168,74,44,0,7); sctx.fill();
    sctx.fillStyle='#e9edf6'; sctx.beginPath(); sctx.arc(168,74,16,0,7); sctx.fill();
    sctx.fillStyle='#c9cfdc'; sctx.beginPath(); sctx.arc(162,70,4,0,7); sctx.fill(); sctx.beginPath(); sctx.arc(174,80,3,0,7); sctx.fill(); sctx.restore(); }
  skyTex.needsUpdate = true;
}
```
Stars: 70 {x:rand, y:rand, r:0.6+rand*1.3, a:rand}.

Only redraw when n changes by >0.002 — track lastN.

Sky mesh: PlaneGeometry(34, 18), material MeshBasicMaterial({map:skyTex}) — basic so unlit; position (0, 4.2, -6.2). Ensure it's outside wall far enough to avoid shadows — MeshBasicMaterial doesn't receive shadows anyway.

Shaft: gradient alphaMap canvas:
```js
const ac=document.createElement('canvas'); ac.width=4; ac.height=128; const actx=ac.getContext('2d');
const ag=actx.createLinearGradient(0,0,0,128); ag.addColorStop(0,'#ffffff'); ag.addColorStop(1,'#000000'); actx.fillStyle=ag; actx.fillRect(0,0,4,128);
const alphaTex=new THREE.CanvasTexture(ac);
```
Shaft geometry: PlaneGeometry(2.5, 9); translate(0, 4.5, 0) so top at 0 extending +y? We want from window downward into room: geometry translated y+4.5 means plane spans y 0..9. Direction from window to floor pool: d = pool - winC = (0.4-2.2, 0.35-3.3, 3.8-(-4.3)) = (-1.8, -2.95, 8.1). normalized. mesh.position = winC (2.2, 3.35, -4.35); quaternion setFromUnitVectors(up(0,1,0), dir). But plane extends along +y which aligns to dir (down into room). alpha: we want fade along length: alphaMap vertical gradient — plane's v: after translate geometry, uv unchanged: uv.y from 0 at bottom (y=0 local → window end) to 1 at y=9 (floor end). alphaMap gradient white at top (canvas y=0) — canvas y=0 corresponds to v=1? CanvasTexture v=0 at bottom of canvas. Gradient white at canvas top → v≈1 at far end → fades at window?? I want brightest at window (near, v=0) fading to floor. So canvas: white at bottom (v=0), black at top: gradient from (0,128) bottom white to (0,0) top black? In canvas coords y=128 bottom. addColorStop(0,'#000') at top (v=1, floor end), addColorStop(1,'#fff') bottom (v=0, window end). gradient from y=0 to y=128: stop0 black, stop1 white. Yes.

Shaft material: MeshBasicMaterial({color:0xffe9bd, transparent:true, opacity:0.16, alphaMap:alphaTex, blending:THREE.AdditiveBlending, depthWrite:false, side:THREE.DoubleSide, fog:false}). Don't cast/receive.

Also give the shaft slight x offset to match sun angle — window center x=2.2 matches opening center. Good.

Sun target & shaft consistent: pool at (0.4,0.35,3.8) inside room near rug. Sun position (1.0, 9.5, -12)? Direction sun→pool: (-0.6, -9.15, 15.8) normalized ≈ (-0.034, -0.5, 0.86) hmm vertical drop 9.15 over 15.8 → elevation ~30°, fine. Sun position = pool - dir*L: keep sun.position.set(0.4 - (-0.034)*20 ... simpler: sun.position.set(1.4, 9.0, -12); target (0.4, 0.3, 3.8). Dir = (-1.0, -8.7, 15.8). Slight leftward. OK.

Shadow camera should cover room: left -11 right 11 top 11 bottom -11. Distance from sun pos to room ~ sqrt((15.8)² + ...) fine with near 1 far 35.

Shaft dir: pool (0.4,0.3,3.8) - windowCenter (2.2, 3.35, -4.35) = (-1.8, -3.05, 8.15), len = sqrt(3.24+9.3+66.4)=sqrt(78.9)=8.88. Good, plane length 9.

Now code order: helpers, renderer, camera, controls, lights, textures, materials, builders, scene assembly, events, animate.

Also add subtle room ambience: baseboard? Add skirting boards along walls: thin boxes (13 x 0.22 x 0.06) at back wall bottom color #f2e8d5, and left wall. Nice detail.

Add bunting? no, enough.

I need to be careful: MeshStandardMaterial emissive for bulb: `new THREE.MeshStandardMaterial({color:0xfff2cf, emissive:0xffc37a, emissiveIntensity:0.7, roughness:0.4})`.

At night bump emissiveIntensity to 3.2.

Also lamp shade emissive: color #22463b, emissive #ff9a4d, emissiveIntensity animated 0→0.5.

Also a tiny warm glow sprite at bulb? Could add Sprite with radial gradient canvas texture — additive, opacity animated. Nice at night. Sprite scale 0.9. Use canvas radial gradient texture. Add as child of shade group at bulb pos. opacity = lerp(0.15, 0.9, n). Cheap & pretty.

Sprite material blending additive, depthWrite false.

OK. Time to write the final answer. I'll write carefully and double-check bracket balance.

One more consideration: performance of shadows with lamp point light — 512 map fine.

Also set renderer.setClearColor? scene.background = new Color('#20242e')? The page background CSS gradient nicer: make renderer alpha true and scene.background null with CSS gradient behind. Use alpha:true, setClearColor(0x000000,0). CSS: gradient dark warm studio backdrop: radial gradient from #2e3240 to #191c24. Good.

Font link: 
```
<link href="https://fonts.googleapis.com/css2?family=DM+Serif+Display&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
```

Now writing. Also the HUD badge: pill with colored dot (yellow day / indigo night).

Also hint text changes: "Click the desk lamp to toggle day / night".

Write code fully now.

Careful with `controls.update()` in animate with damping.

Raycaster: pointer NDC from event clientX/Y and canvas bounds.

Also for hover: on pointermove store mouse; in animate do hover raycast every few frames? Just do it directly in event handler (cheap enough with lamp subtree ~15 meshes).

Let me finalize number of shelves rows: surfaces:
bottom board surface y=0.10 (bottom board: center 0.055, thickness 0.09 → top at 0.10). Shelves (thickness 0.07): centers y = 1.02, 1.98, 2.94 → surfaces at 1.055, 2.015, 2.975. Top board under top cap: top board center y = 3.6-0.045=3.555 (thickness 0.09, from 3.51 to 3.60). Row max heights:
row1: 1.055-0.10 = 0.955 → maxH 0.80
row2: 2.015-1.055 = 0.96 → 0.80
row3: 2.975-2.015 = 0.96 → 0.80
row4: 3.51-2.975 = 0.535 → maxH 0.48 (top row shorter books? odd). Better: increase shelf count spacing: top at 3.75? Let's set shelf total height 3.75: sides 3.75, top center 3.705, bottom 0.055. Shelves at y=1.05, 2.05, 3.05 (thickness 0.07): surfaces 1.085, 2.085, 3.085. Row heights: 0.985, 0.985, 0.985, 3.66-3.085=0.575. Top row books max 0.5. Fine — or put rounder objects on top shelf (vase/clock). Actually make row4 smaller books: fine, or leave top row with fewer/taller container items: put tiny plant + small clock + stack. Simpler: fill top row with books height 0.42-0.5. OK.

Shelf overall: width 4.4 (x -2.2..2.2), centered at x=-3.5 world → spans -5.7..-1.3. Left wall at -6.2 inner face. Bookshelf from -5.7 leaves gap to left wall 0.5 — move to x=-3.6: spans -5.8..-1.4. gap 0.4 to left wall inner (-6.2). ok.

Position shelf group z: depth 0.72; want back against wall (inner face z=-4.2): shelf center z = -4.2 + 0.36 = -3.84. ok.

Books local x in [-2.0, 2.0], z jitter ±0.05, z base 0.

Book depth 0.4-0.58 with shelf depth 0.66 inner — fine.

Sheet: Add third tiny shelf? enough.

Now let me also handle: OrbitControls azimuth limits — none (full horizontal rotation). Fine.

Write the file. Also ensure no `OrbitControls` zoom panning: enablePan false.

Potential issue: ortho camera zoom limits minZoom/maxZoom — works with controls.

Alright, write final answer. Watch string escapes in template. Use CSS shapes. Done.