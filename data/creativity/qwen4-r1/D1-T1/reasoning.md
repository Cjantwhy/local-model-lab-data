Let me build a single HTML file with Three.js via importmap, Water addon from examples (examples/jsm/objects/Water.js requires normals texture — external images not allowed, so I need to procedurally generate the water normals texture using canvas). Alternative: custom ShaderMaterial for the lake. Water addon needs normals; can be generated with a DataTexture or canvas noise. That's doable and gives nice reflections including moon path if we have moon in scene reflected... Actually reflection would reflect the skydome/stars but not bloom. Simpler & more controllable: custom shader water plane with ripples, procedural normal perturbation, specular moon path via analytic calculation, plus click ripple rings passed as uniforms.

Let's do custom shader for lake: deep blue-violet base, fresnel, procedural wave normals from sin/noise, and moon glitter path computed by reflecting view dir about normal and comparing to moon direction — gives long shimmering path naturally (since normals vary). Add moon disk drawn on sky (a sprite/mesh circle) and reflected via the specular path. Also add explicit "moon road" brightening based on x proximity to moon's azimuth in screen? The analytic glitter should produce it.

Sky: large sphere or gradient background with fog color; stars as Points with custom shader for twinkle (1500+ points, upper hemisphere). Moon: circle mesh with emissive white + glow sprite, positioned upper-left far away; bloom picks it up.

Hills: 3 layers of silhouetted shapes — create via Shape/ExtrudeGeometry or simple plane geometry with a silhouette top edge built from sin functions; use MeshBasicMaterial dark blue-violet colors at different z depths with fog enabled (fog affects basic material yes). Place hills beyond lake, behind them the sky.

Reeds: InstancedMesh of thin tapered cylinders (or planes) — 300 instances, sway via custom shader injection using onBeforeCompile with instance-based phase, or use custom ShaderMaterial with instancing. Simpler: build reed geometry as a plane blade? Cylinder looks better in silhouette. Use MeshBasicMaterial dark color with onBeforeCompile adding wind bend based on world position y and time + per-instance random from instanceMatrix translation.

Fireflies: Points with additive glow texture generated procedurally (canvas radial gradient), animated positions drifting; bloom gives glow. Plus small point light? Not needed but maybe one warm point light. Bloom requires HDR-ish brightness — use renderer.toneMapping ACESFilmic and colors > 1 for moon/firefly to trigger bloom threshold.

Camera constraint: OrbitControls with maxPolarAngle < PI/2 so camera stays above water plane (target at y ~ 2, camera y min). Set target y=3, minDistance/maxDistance, maxPolarAngle = Math.PI/2 - 0.08 and also clamp in animation loop camera.position.y = max(y, 1.5).

Click ripples: raycast against lake plane; store up to e.g. 6 ripple (x,z,t) uniforms array of vec4 (x,z,startTime,strength); shader expands ring: radius = speed*(t-t0), amplitude gaussian around radius with fade.

Water fragment also needs the moon reflection glow: compute reflected direction R = reflect(viewDir, N), spec = pow(max(dot(R, moonDir),0), large) * glitter strength; plus a broader path using pow smaller exponent for the long shimmering road, modulated by wave normals so it shimmers. Also reflect sky gradient color by fresnel with moon-side brightening (add "moon road" via horizontal falloff around moon azimuth in world space). I'll combine: broad spec pow ~ 40 plus glitter sparkles pow ~ 800.

Bloom: EffectComposer, RenderPass, UnrealBloomPass, OutputPass. Need to import from addons.

Careful: renderer outputColorSpace default SRGB; with composer use OutputPass.

Let me write the code.

Water shader details:
- Plane geometry 400x400 rotated -PI/2 at y=0, positioned so it fills lower half view. Camera at z=+? Let's put camera at (0, 2.2, 18) looking toward moon at (-25, 30, -260)? Moon upper-left in screen means negative x, high y. Hills at z=-120 to -300.

Lake plane covers large area from shore forward. Shore: reeds near camera on a small ground strip? Reeds instanced along shoreline band between z = 5..25 and x spread, roots slightly below water so they appear at shore. Add a dark shoreline mesh (submerged bank) maybe simple curved shape with vertices to have land in foreground bottom. Simpler: reed bases near y=0 at various positions; foreground bottom will be lake anyway — but requirement says shore. Let's add a foreground land mass: a plane/curved geometry rising above water near camera, dark silhouette color, from z ~ 8 to 30 covering x wide, with height function giving bank shape. Reeds placed on it.

Hmm camera at y=2.2 z=18 — if land is there camera would be inside. Better: place shore/land in front-left/right of camera? Let's set camera at (6, 2.5, 24) looking at (-4, 4, -60). Land bank from z=30 to ... behind camera — not visible. Instead put the reed shoreline as a band across mid-distance: e.g., along z between -8 and -18, so reeds stand in shallow water/mid-frame, fireflies among them. But "starts low near the shoreline" — that's fine; reeds nearby at left/right edges of frame closer to camera too.

Alternative approach: make a shore promontory extending from bottom-left of screen into lake (jutting point), with reeds on it and along right side. That gives foreground interest and looks natural. Let's do: land = a ShapeGeometry-ish mesh built manually as a grid with height function h(x,z) forming a beach rising toward +z (toward camera/bottom) — i.e., shore occupies z > 10 region, rising above water for z>14. Camera at z=26, y=2.5: it's above the land then; ground height at z=26 maybe 3 → camera would be under? Set camera at (2, 4.5, 30)? Then lower near shoreline... Hmm "low near the shoreline" — a modest height like 1.6 above local ground is fine.

Simplify: shore strip occupies far side beyond lake? No—moon path on water needs open view.

Design layout (world coords): camera at origin-ish looking -Z.
- Lake plane large, y=0, from z=-400 to z=+15 roughly; we can just use a big plane and place land on top covering foreground.
- Land: a bank mesh spanning x ∈ [-60, 60], z ∈ [12, 60], with height rising from -0.5 at z=12 (under water edge) to +4 at z=40. Camera at (3, 5.0, 38)? Then camera is above the land at height ~4. Hmm but "low near shoreline" means low over water looking out — put camera on the bank: eye height ~1.7 above ground → y ≈ 6? That's not low relative to water.

Better: camera near water edge standing in shallow area: place camera at (2, 1.8, 14) where land height is about 0.3 — i.e., camera just above the water surface near shore behind it. Land rises toward camera so behind camera there's bank; visible reeds would be to the sides (x beyond ±?) and along edges of frame at z ~ 12-20 partially in view bottom corners? With FOV looking slightly up, foreground bottom shows... The land at z>12 is behind camera (camera z=14). Hmm.

Alternative: put reeds/land on both left and right banks framing the lake — like a cove. Land masses as two blobs: one on far left extending into view (x from -60 to -15, z from 5..40) and one on right (x 15..60). Camera at (0,1.8,22) looking toward (-10, 6, -200): the left bank fills lower-left foreground with reeds, fireflies among them; water in center/right; hills beyond. That's a nice composition and satisfies "shore" + camera near shoreline.

But moon must be upper-left; if left bank is tall it might occlude moon — keep banks low (height ~1.5-3) so moon above horizon at y=... moon at distance 400, elevation such that screen position upper-left: direction (-0.35, 0.28, -0.9)? Let's place moon mesh at world (-160, 120, -420), scaled radius ~22. Fog will hide distant things but fog affects hills mostly; ensure moon material has fog:false and stars too.

Water must be visible from camera: with left bank low (max y≈2.5) near camera it won't block much.

Let me instead do shoreline that curves across the bottom of frame at close distance — a beach in front of camera would occlude water... The composition I want: bottom ~ maybe 10% is dark shore silhouette, rest water and sky with hills between? But requirement says lake fills lower half of view; hills distant so horizon around middle. So: horizon (hill line) around y screen mid, water from horizon down to bottom. Shore reeds appear as silhouettes rising from the water near left/right/bottom edges. Good — keep shore minimal: a low bank across the very bottom-left corner with reeds, plus scattered reed clusters in shallow water in front of hills (mid-distance) to give depth and place fireflies there? Fireflies "among the reeds" so put main reed band where fireflies are.

Decision: 
- Reed clusters: instanced blades positioned along a curved shoreline arc in the foreground left-bottom, plus a band across mid-frame at z ≈ -20..-40 (near shore opposite side) — actually opposite shore with reeds near hills is nice and provides depth layering for fog. Put ~160 blades on opposite bank line (z=-35 to -45, x spread wide), and ~200 in foreground-left/foreground-bottom clusters close to camera, total 400+. Fireflies distributed around those cluster regions plus floating above water near shore: mainly around the foreground cluster and mid band.

Hmm fireflies among far reeds would be tiny; bloom helps. Let's put 60 fireflies spread over region x∈[-30,15], z∈[5,-40], y ∈ [0.3, 4] — visible in lower-left/mid area of frame. Fine.

Foreground left bank: mesh silhouette with height function; reeds on it near camera so they sway large in frame. Camera at (2, 2.6, 20). Let me define bank as a grid mesh over x∈[-70,-5]?? Actually make bank covering foreground-bottom across the whole width but dipping below water except bottom corners? That could block lake view.

Simplest robust: no big land mass; instead reeds grow directly out of shallow water near the shore in front of camera (like a marsh). Then "shore" = marshy shoreline, satisfied visually. Add a subtle dark underwater bank gradient in the water shader near camera? Could add slight darker area near bottom for grounding. Eh — keep it: reed clusters rising from water near bottom-left and bottom-right edges plus mid band; fireflies among them. That reads as a lakeshore at night. Also add a few small silhouette rocks maybe skip.

Actually to strengthen "shore", I'll add a thin dark land strip along the very bottom of the frame: an elongated low mound from x -60..60 at z ≈ 24..34 (behind camera? camera z=20 so it's behind). No. Put a low mound in front-bottom: at z ∈ [8,14], height peaking ~1.2, spanning x∈[-70,-25] and [20,70]? Two mounds left & right of center with water channel between; camera looks through the gap toward moon (moon is upper-left though...). Moon direction upper-left — if left mound exists it may overlap moon depending on heights: mound top y=1.2 at distance 30 → angle ~4° above horizon; moon elevation atan(120/450) ≈ 15°, so fine, no occlusion. Good, that works.

Let's do a shoreline mesh: custom function height(x,z) generating mounds:
shoreline: a curve z = f(x): shore at z_s(x) = 6 + 8*cos-ish; land where z > z_s(x). Height rises with (z - z_s). Build plane geometry grid x∈[-90,90], z∈[0,60], displaced by h = smoothstep(zs-3, zs+8, ...) * amplitude. Camera at y=2.4, z=18: is it over land? At x=0, let z_s(0) = 10 → camera at z=18 would be on land with height maybe 0.5*(smoothstep) — keep amplitudes such that near-camera region under camera is ~0.2 so water shows nearby and camera stands near shore edge. Hmm getting complicated; risk of visual mess.

Final simpler composition: Camera positioned over the water at (2, 3.0, 24) looking toward (-15, 8, -120). Shore/reeds occupy left foreground cluster (x∈[-25,-2], z∈[16,4]) and right edge (x∈[18,45], z∈[22,6]), plus mid-distance band. Add a low dark "bank" mesh under the reed clusters so they don't float — small elongated mounds. I'll generate mounds as flattened sphere-ish geometry? Use a simple grid-displaced plane for each mound region with height = amp * gaussian bumps, colored near-black blue. Good enough in silhouette at night.

Let me now just write it and keep parameters such that things look plausible; can't visually verify so favor safe: camera above water at y=3 (above constraint min 0.5), target (-12,6,-90)? OrbitControls polar limit maxPolarAngle ~ 1.48 rad (~85°) to prevent going below horizon-ish; plus clamp camera.position.y >= 1.2 each frame.

Wait — with OrbitControls and target far away at z=-90, distance huge; zoom range fine. Let's set target (0,3,-20), initial camera (4, 3.2, 22). Then maxPolarAngle = Math.PI/2 - 0.12 ensures camera stays above target's y=3 plane... Camera y = target.y + r*cos(polar); with polar < PI/2 - 0.12, cos > sin(0.12)≈0.12 → y ≥ 3 + 0.12*r; r ~ 42 → y ≥ 8? That's wrong — that means camera always well above water. Actually y = target.y + r*cos(polar), with polar near PI/2 cos≈0 → y ≈ target.y=3 > 0. Good, and constraint gives y ≥ 3+0.12r... no: cos(PI/2-0.12)=sin(0.12)=0.1197, so min y = 3 + r*0.1197 — that's the minimum for polar at max? cos decreasing in polar, so max polar → smallest cos → smallest y offset. So min camera y ≈ 3+5=8?? No wait: r*cos(polar) with polar=1.45 gives 42*0.12 = 5. So y≥8. Hmm that means camera cannot get close to water level given target height 3 and distance 42. To allow low camera, set target lower, e.g., target (0, 0.6, -20) with r≈42 → min y ≈ 0.6+5 = 5.6. Still above water by 5. That's acceptable ("never below water surface") — but "starts low near the shoreline". Let's reduce distance: camera initial (3, 2.2, 12), target (-6, 1.4, -30)? Then r ≈ sqrt(81+0.64+1764)≈43. Hmm.

Just set maxPolarAngle = Math.PI/2 + 0.05 but clamp camera.position.y >= 0.8 in the animate loop after controls.update(). That satisfies "camera can never go below water surface" robustly (the clamp does it). Plus target y small (1.0) so low angles give camera near y≈1-3. Use both: maxPolarAngle = PI/2 - 0.05 and per-frame clamp y>=1.0, minDistance/maxDistance set.

With target (-6, 1.0, -30), r ~ sqrt(81+1.44+ (12+30)^2 )≈ 42.2; polar limit cos ≥ sin(0.05)=0.05 → y ≥ 1+2.1=3.1. Initial camera position: I'll set camera at (-4, 2.6, 8) — distance to target ≈ sqrt(4+2.56+1444)=38. Then initial polar: dy=1.6, horizontal dist = sqrt(4+ (38)^2)... roughly fine; controls will keep as set (OrbitControls doesn't force current position within limits on first update? It clamps: min/maxPolarAngle applied in update() — it computes spherical from offset and clamps phi to [minPolar,maxPolar], so camera would snap up to y≈2.9). Set initial polar within range by choosing camera y accordingly: target y=1, r=38 → need cos(phi) ≥ 0.05 → dy ≥ 1.9 → camera.y ≥ 2.9. Let's set camera at (-4, 3.4, 10): offset from target = (2, 2.4, 40), r=40.07, cos φ = 0.06 > 0.05 ✓. Good: camera low-ish at y=3.4 near shore looking out toward moon direction (moon should be in view upper-left when looking from (-4,3.4,10) toward target (-6,1,-30): forward dir ≈ (-2,-2.4,-40)/40 → mostly -Z with slight -X and downward pitch; then look up? The camera looks at target which is below horizon slightly — moon high in sky might be out of frame if FOV small... Use fov 60, aspect 1.6: vertical half-angle ~ 35°? For 1440x900, fov 60 vertical → ±30°, and the camera's pitch is downward by atan(2.4/40)=3.4°. Moon at elevation ~13-16° above horizon from camera: relative to view center (which points -3.4°) moon at +17° → within 30° half-vertical ✓, near top of frame. And moon azimuth left: place moon direction with x-component negative and larger: put moon at (-190, 150, -430) from camera → dir elevation atan(150/ sqrt(190²+440²)) = atan(150/479)=17.4°; azimuth: the view forward is nearly -Z with slight left, moon azimuth left by atan(186/430)? Let's compute: forward ≈ (-0.05, ?, -1). Moon horizontal dir from camera = (-186, -440) normalized → azimuth offset relative to -Z axis = atan(186/440)=22.9° left. Horizontal half-FOV for fov 60 vertical & aspect 1.6: tan(h)=1.6*tan(30°)=0.924 → h=42.7°. So moon at 23° left, 17° up → upper-left quadrant ✓ nicely placed (about 55% out horizontally). Good.

Stars: distribute on a large sphere radius ~800? Fog far plane should not kill stars — set fog as THREE.FogExp2 or linear Fog near 60 far 420; sky/stars/moon materials fog:false. Sky dome radius 900 with ShaderMaterial gradient, fog false. Camera far = 3000.

Water shader: I need reflection of moon glow. Analytic glitter is fine. Also fake reflected stars? Could add subtle vertical streak brightening near horizon (sky sheen). Add sky-color fresnel mix.

Let me write water fragment:

varying world pos vWorld, and use uniforms: time, moonDir(vec3 normalized from origin), ripple arrays vec4 ripples[8], cameraPosition builtin.

Normals: sum of a few sine waves with derivative analytic + a couple of "fine ripples" high frequency low amplitude. Compute normal via gradient:
h(x,z,t) = Σ Ai * sin(dot(Di,(x,z))*Fi + t*Wi)
dh/dx, dh/dz; N = normalize(vec3(-dhdx, 1, -dhdz)).

Fine ripples: high frequency, small amplitude → gives shimmer.

Color: 
vec3 deep = vec3(0.02,0.03,0.07); sky reflection color mix based on fresnel: base reflect color = mix(vec3(0.05,0.06,0.14) (sky), moonlight white...).
fres = pow(1-dot(N,V),5) → 0.02..1 scaled.
Broad specular: R=reflect(-V,N); s = max(dot(R, moonDir),0); path = pow(s, 60)*something + pow(s,8)*0.06 gives long glow road (since low exponent yields broad but the geometry stretches it into a vertical road naturally... actually low exponent gives wide blob; combined with high-frequency normals across the lake, the elongation emerges because near-horizon direction compresses). Also multiply by distance attenuation and add sparkle: pow(s, 900)*4 for glitter dots.

Also fade water detail far away to avoid aliasing: reduce normal amplitude by distance factor (mix to flat) — helps and yields smooth moon path near horizon. Good trick.

Ripples: for each active ripple, d = length(p - center); age; radius = age*speed(6 units/s); ringAmp = exp(-((d-radius)^2)/(2*width^2)) * exp(-age*0.5) * ; add to normal gradient in radial direction and add bright crest color. Simple: compute rippleHeight contribution and derivative numerically via analytic formula: 
h_r = A * sin(k*(d - radius))? Better use Gaussian ring pulse: h = A*exp(-((d-radius)/w)^2)*cos(...)? Keep simple: normal perturbation = radial dir * dH/dd where H = A*exp(-u^2) with u=(d-radius)/w, dA/dd = A*(-2u/w)*exp(-u²). Also add brightness = |...|. Plus vertical crest highlight color for visible ring.

Implement loop over uniform array with count int; use `for (int i=0;i<8;i++) if(i>=uCount) break;` — GLSL ES 1.0 in WebGL2? three uses GLSL3 for RawShaderMaterial only... ShaderMaterial defaults to GLSL1 unless glslVersion set; loops with constant bound and break on uniform condition are fine.

Fog in custom shader: include fog manually (use THREE.ShaderChunk / #include <fog_pars_fragment> etc.) — simpler: apply exponential-ish fog manually: mix(color, fogColor, smoothstep(fogNear,fogFar,dist)). But requirement says hills separated with Fog; water can use its own matching fog. I'll implement manual fog uniform to keep the horizon consistent (water fading into distant haze). Hills use MeshBasicMaterial with scene.fog (linear Fog) — fine.

Actually simpler: enable scene.fog = new THREE.Fog(0x0a0a1e, 40, 380) and for water include fog chunks in shader with `fog: true` in ShaderMaterial and add #include <fog_pars_vertex> etc. But manual is more predictable... I'll use three's fog includes properly — it works if material.fog = true and defines added automatically? For ShaderMaterial, three adds USE_FOG define when material.fog && scene.fog. Yes: WebGLProgram sets fog defines based on parameters (USE_FOG) which come from material.fog & scene.fog present in programCacheKey/parameters — `fog: !!fog` in parameters, and `useFog: material.fog`. In shader it checks `#ifdef USE_FOG`. Parameters include useFog = material.fog === true? Let me recall WebGLPrograms.getParameters: `useFog: !! fog`, `fog: !! fog`. And defines: parameters.useFog && parameters.fog ? '#define USE_FOG' : ''. So yes, setting fog:true on ShaderMaterial plus including fog chunks works. I'll do that to be safe (include fog_pars_vertex/fog_fragment and fog_vertex after setting gl_Position... need `vFogDepth` handled by chunk; requires #include <common>? fog_vertex uses -mvPosition.z so needs variable mvPosition defined. I'll write my own vertex ending with:
```
vec4 mvPosition = modelViewMatrix * vec4(pos,1.0);
gl_Position = projectionMatrix * mvPosition;
#include <fog_vertex>
```
That works since fog_vertex uses `mvPosition`.

Hmm but if the include fails to compile due to missing chunk names... They're standard: fog_pars_fragment, fog_fragment, fog_pars_vertex, fog_vertex. Fine. To reduce risk I'll just do manual fog — fewer moving parts. Decision: manual fog with uniforms uFogColor/uFogNear/uFogFar, applied in water and skip for others (hills use scene.fog). Wait then hills use scene.fog while water manual — consistent if I use same color/near/far values. OK.

Actually simplest of all: give hills MeshBasicMaterial with fog:true and scene.fog set; sky/stars/moon/fireflies materials fog:false. Water manual matching. Good.

Hills geometry: create for each layer a Shape (2D silhouette) extruded? Easier: build custom BufferGeometry strip: for x from -600..600, top y = h(x), bottom y = -30; triangle strip → gives flat silhouette facing camera-ish. Since it's flat plane facing +Z, place at z=-140/-200/-280 with widths large enough to fill FOV. With fog they'd fade uniformly — layers separated by depth give different fog amounts ✓. Colors: darker for nearer? Silhouette should be darkest nearest? Typically distant hills lighter (atmospheric). So near layer color darker (#0a0c1a), far layer slightly bluer (#171b38) and fog washes it. Use MeshBasicMaterial with vertexColors? Just plain colors + fog blending toward fogColor for far layers naturally lightens them ✓.

Silhouette function: combination of sines to make ridge lines, deterministic per layer via seed. Also add pine tree spikes on nearest layer? Nice touch but optional; maybe small triangle teeth for the near layer — I can add spiky modulation with abs(sin) high frequency low amplitude at a fine resolution (segments 800). Let's keep smooth-ish ridges plus tiny jaggedness.

Reeds: geometry = tapered blade made from a thin box? Use CylinderGeometry(0.02, 0.05, height=1, radialSegments=3) with translate so base at y=0, then per-instance scale via matrix (scale y varying). Sway in vertex shader: use onBeforeCompile on MeshBasicMaterial... but silhouette reeds need dark color; wind bend based on local y and instance random. Implement custom ShaderMaterial (simplest & full control):

```
attribute vec3? no — instanced uses instanceMatrix built-in when using InstancedMesh with ShaderMaterial? 
```
For InstancedMesh + ShaderMaterial, three provides `instanceMatrix` attribute automatically if material is used with InstancedMesh — need `#ifdef USE_INSTANCING` ... Actually the define USE_INSTANCING is added by WebGLPrograms based on object.isInstancedMesh, and then in shader you use `#include <begin_vertex>`/`project_vertex` chunks which handle instancing. With a fully custom vertex shader I must apply instanceMatrix manually:
```
#ifdef USE_INSTANCING
  mat4 im = instanceMatrix;
#endif
vec3 transformed = position * scale?...
```
I can do: `vec4 mvPosition = modelViewMatrix * instanceMatrix * vec4(pos,1.0);` guarded by #ifdef. That works since the attribute is declared in prefixVertex when USE_INSTANCING defined (three declares `attribute mat4 instanceMatrix;`). Yes: WebGLProgram adds instancing attributes in vertex prefix. So safe with my own shader using it inside ifdef.

Reed sway: bend proportional to (localY)^2 * windAmt, offset x/z by sin(time*speed + phase) where phase from instance translation (derived from instanceMatrix[3].xz). Compute world-ish position first:
```
vec4 wp = instanceMatrix * vec4(pos,1.0);  // model space-ish
float bend = pow(max(wp.y,0.0)/1.6? 
```
Let me just compute in reed-local terms: after scaling by instance matrix, y is height (0..H). wind phase from wp.xz. displacement d = vec2(sin(t*1.3+phase), cos(t*1.1+phase))*amp*(wp.y/H)^2 * gustFactor(x,z,t). Then final position = modelMatrix * wp + displaced in world x/z.

Also reed color: near-black with slight rim from moonlight? Add small top highlight based on... keep simple: dark color vec3(0.02,0.025,0.05) and a faint vertical gradient (slightly lighter at tips) — actually silhouettes against bright water look best pure dark. Also add thin seed head? Skip.

Add reed reflections in water? Nice-to-have: skip; or cheap: nothing.

Fireflies: Points with ShaderMaterial additive, size attenuation, procedural glow via gl_PointCoord radial falloff with warm color (1.0, 0.95, 0.45) times intensity ~2-3 for bloom. Animate drift in shader using per-point attributes (seed, base position) — do animation in JS updating positions? 60 points, fine either way; shader-based is cleaner: pos = base + sin/cos wander; brightness pulsing with flicker (soft blink). gl_PointSize computed with perspective scale.

Also add tiny "firefly" halo sprites? Points with large soft size ~ enough.

Bloom params: strength 0.9, radius 0.6, threshold 0.55. Moon material color like vec3(1.4) white-ish (MeshBasicMaterial color can't exceed 1 via Color... set color to white and use a shader with multiplier, or set color (1,1,1) then bloom threshold below that luminance → will bloom. To get strong glow, make moon mesh with custom ShaderMaterial outputting vec3(2.2)*moonTint. Fireflies output up to ~3. Use HalfFloatType render target default in composer (three uses HalfFloat by default now). Set renderer.toneMapping = ACESFilmic? With bloom then OutputPass applies tone mapping+colorspace conversion. Actually OutputPass does toneMapping and colorspace conversion; so keep renderer.toneMapping = NoToneMapping? OutputPass reads renderer.toneMapping value for its own... Let me recall: OutputPass has `toneMapping` uniform set from renderer? In three's OutputPass, the shader uses defines based on renderer's toneMapping at render time (it sets material define TONE_MAPPING and parameters). Yes, OutputPass checks renderer.toneMapping and outputColorSpace each frame. So set renderer.toneMapping = THREE.ACESFilmicToneMapping and add RenderPass + BloomPass + OutputPass; bloom works in linear HDR before tone mapping ✓.

Moon: disk with slight limb darkening/maria? Use shader: circle geometry, radial gradient with soft edge, subtle noise-free craters via smoothstep rings — keep gentle: base white 2.0, plus slight warm-cool variance. Add a halo: larger plane/circle behind with additive radial falloff (blue-white), fog false, depthWrite false, and it will bloom too. Position moon in front of sky dome, both renderOrder set: sky renderOrder -1, stars, then moon.

Sky dome shader: vertical gradient from horizon deep blue-violet (#141335-ish) up to zenith near-black violet, plus a subtle glow around the moon direction (moon halo in atmosphere). Use vertex direction; mix by y and add exp(-angle to moonDir)*0.25 bluish-white.

Also add mist layer above water near horizon: a few transparent planes with soft gradient? Optional — adds depth with fog. Maybe one horizontal "mist" band quad with additive faint blue at z=-90, low alpha. Let's include a subtle fog band: use a plane facing camera at z≈-70 with vertical gradient alpha (transparent normal blending, color #2a3050) sitting just above water line — gives atmospheric depth. Might look off if hills are behind... Actually mist in front of hills softens them nicely ✓. I'll add two thin mist bands at different depths using canvas-generated texture? Procedural: shader with vertical alpha gradient + noise-free; fine, use ShaderMaterial transparent, depthWrite false.

Also water horizon: since water plane extends to z=-400 and fog fades it, hills behind will be visible above the water line ✓.

Click ripple raycast: create invisible flat Plane mesh (or raycast against a math plane). Use THREE.Plane(new Vector3(0,1,0), 0) with raycaster.ray.intersectPlane → point. Then push ripple; ensure clicking only counts when pointing at lake region (z < shoreline...). Just accept if intersect z<20 and within radius; fine.

Also show a cursor hint? Add small UI text overlay: "Click the lake to send ripples · Drag to look around" — text in English ✓, minimal styling.

Twinkle stars: Points ShaderMaterial with attributes size, phase; alpha = 0.5+0.5*sin(t*speed+phase); color slight variation (white/pale blue/warm). fog false? Stars behind sky dome—place at radius 800 with depthWrite false and skydome radius 900 so stars in front ✓ (renderOrder: sky first, then stars additive).

Also make sure bloom threshold doesn't blow out everything.

Performance: water plane 400x400 units with 256x256 segments? Normal computed per-fragment analytically so geometry can be flat (PlaneGeometry 1 segment) — but for large plane, fragment-based is fine and cheap-ish; use PlaneGeometry(1200, 900) rotated. But water must fill "lower half of view" — with camera at y=3.4 the horizon line is where plane's far edge... A finite plane will end at some distance; beyond it, sky visible below horizon → bad. Solution: make plane huge (e.g., 6000x6000) and fade to fog color well before its edge with manual fog far ~ 400 so far water = fog color = same as hills' distant color/horizon haze ✓. Sky dome gradient near horizon should match fog color for seamlessness.

Let me pick palette:
- fogColor / horizon: #191a3c? Deep blue-violet with a bit of moon glow. Let's use vec3(0.086, 0.094, 0.22) (~#16173... compute: 0.086*255=22, 0.094*255=24, 0.22*255=56 → #161838). Sky zenith: vec3(0.02,0.02,0.07) with slight violet (0.03,0.02,0.08).
- Hills: near vec3(0.020,0.024,0.055), mid (0.035,0.042,0.09), far (0.06,0.07,0.15) — plus fog.

Let me write the HTML now.

Details for star twinkle & sizes: 1800 stars. Distribute on upper hemisphere (y > -0.02 to slightly below horizon hidden by hills/water anyway; restrict y>0.02). Sizes 1..3 px scaled by distance? Use gl_PointSize = size * (300/-mvPosition.z)? For far sphere points, use fixed pixel sizes with mild attenuation: size* (600/ -mvPosition.z) → at radius 800 gives factor 0.75. Fine.

Add moon glitter also from reflected "moon road" — plus I might add a broad brightening along the reflection column: compute in fragment the horizontal world-x of the mirrored point... The analytic spec with pow(s, 20-60) already yields elongated path because as we move away in -z, incidence/reflection geometry stretches. Let's include also a low-exponent term multiplied by wave-noise to create shimmering streaks: `road = pow(s, 12.0) * (0.35 + 0.65*noiseStreak)` where noiseStreak uses fine normal-based sparkle. Should be OK visually.

Also I want the path aligned beneath moon azimuth — with a flat plane and directional spec it is automatically ✓.

Water base color also should include reflected hills? Not needed (dark).

Write the ripple uniform: `uniform vec4 uRipples[8]; // xz = center, y? use xy as center in world x,z; z = startTime; w = strength`. I'll store x=px, y=pz, z=t0, w=amp. And uniform float uTime.

Now code:

```html
<!DOCTYPE html>
<html lang="en">
<head><meta charset="utf-8"><title>Moonlit Lake</title>
<style>...</style></head>
<body>
<div id="info">…</div>
<script type="importmap">…</script>
<script type="module">
import * as THREE from 'three';
import {OrbitControls} from 'three/addons/controls/OrbitControls.js';
import {EffectComposer} from 'three/addons/postprocessing/EffectComposer.js';
import {RenderPass} from 'three/addons/postprocessing/RenderPass.js';
import {UnrealBloomPass} from 'three/addons/postprocessing/UnrealBloomPass.js';
import {OutputPass} from 'three/addons/postprocessing/OutputPass.js';
...
</script>
```

Water shader code (GLSL):

vertex:
```
varying vec3 vWorld;
void main(){
  vec4 wp = modelMatrix * vec4(position,1.0);
  vWorld = wp.xyz;
  gl_Position = projectionMatrix * viewMatrix * wp;
}
```

fragment:
```
precision highp float; // three adds precision anyway
uniform float uTime; uniform vec3 uMoonDir; uniform vec3 uCamPos?... use cameraPosition builtin (available in fragment? cameraPosition is provided in both vertex and fragment by three ✓).
uniform vec4 uRipples[8];
uniform int uRippleCount;
varying vec3 vWorld;

// wave helper
vec2 grad; float h;

float waveH(vec2 p){...}
```
Let me write waves: 
```
float hashish... not needed.
vec3 waveNormal(vec2 p, float t, float distFade){
  // sum of directional sines
  vec2 g = vec2(0.0);
  // define via loop over array const mat? Use explicit terms with a macro-ish approach:
}
```
I'll write function addWave(g, dirx, diry, freq, amp, speed): 
g += dir * cos(dot(dir,p)*freq + t*speed) * amp * freq;
Then h gradient = that. Implement inline as several lines to keep GLSL simple (avoid array-of-const issues — actually const arrays fine but let's be explicit).

Terms: 
w1: dir(0.8,0.6) f 0.35 a 0.9 s 0.7
w2: dir(-0.5,0.85) f 0.7 a 0.45 s 1.1
w3: dir(0.9,-0.3) f 1.6 a 0.16 s 1.7
w4 (fine): dir(-0.2,0.98) f 4.5 a 0.05 s 2.6
w5 (finest): dir(0.66,0.75) f 9.0 a 0.018 s 3.4

Gradient contributions: g += dir * (a*f*cos(dot(dir,p)*f + t*s)).
Normal = normalize(vec3(-g.x*fadeScale, 1.0, -g.y*fadeScale)) — note gradient magnitude scales with f*a; total magnitudes: w1: .9*.35=.315, w2:.45*.7=.315, w3:.16*1.6=.256, w4:.05*4.5=.225, w5:.018*9=.162 → total up to ~1.27 slope → too steep maybe; scale down overall by 0.35 → max slope .44 reasonable-ish for gentle ripples (angles up to 24°, gives nice glitter spread). Fade with distance: fade = exp(-dist*0.006) roughly, and also reduce fine waves far away (to avoid aliasing): compute two gradient sums? Simpler: multiply whole g by fade where fade = clamp(1.0 - dist/500, 0.05, 1). Hmm for long smooth moon path near horizon we want flattening ✓.

Also apply distance-based extra smoothing: keep separate coarse gradient for far field? Single fade is fine.

Ripples added to normal as described in radial direction.

Fragment main:
```
vec3 N = waveNormal(vWorld.xz);
// ripples
float crest=0.0;
for(int i=0;i<8;i++){
  if(i>=uRippleCount) break;
  vec4 r = uRipples[i];
  float age = uTime - r.z;
  if(age<=0.0||age>6.0) continue? -- 'continue' in loop with condition fine in GLSL1? yes but safer use if-blocks.
  vec2 d = vWorld.xz - r.xy;
  float dist = length(d)+1e-4;
  float rad = age*7.0;
  float u = (dist-rad)/0.9;
  float env = exp(-u*u) * exp(-age*0.55) * r.w;
  // derivative of -u^2 gaussian: dH/dd = env*(-2u/0.9)
  g_radial += (d/dist) * (env * (-2.0*u/0.9));
  crest += abs(env)*?  
}
N = normalize(vec3(-totalGrad.x, 1.0, -totalGrad.y))
crest highlight: col += vec3(0.5,0.6,0.8) * crestTerm;
```
Careful: ripple normal contribution scale — amplitude env ~ up to r.w (say 0.25); derivative magnitude = env*2u/0.9 which peaks near |u|~1 → 0.55*... times overall gradient scale? Apply same 0.35-ish scaling? Let's just tune: add ripple grad then multiply by waveScale as part of total.

View & specular:
```
vec3 V = normalize(cameraPosition - vWorld);
float dist = length(cameraPosition - vWorld);
vec3 R = reflect(-V, N);
float md = max(dot(R, uMoonDir), 0.0);
float road = pow(md, 18.0)*0.5 + pow(md,90.0)*1.6;
// sparkle: high exponent modulated by fine detail already in normals
vec3 moonCol = vec3(0.78,0.85,1.0);
float fres = pow(clamp(1.0 - dot(V,N), 0.0,1.0), 4.0)*0.9 + 0.03;
// sky reflection color: brighter toward moon side
vec3 skyRef = mix(vec3(0.05,0.06,0.16), vec3(0.10,0.12,0.30), ...);
vec3 base = vec3(0.008,0.012,0.035); // deep water
col = mix(base, skyRef, clamp(fres,0.,1.));
col += moonCol * road * (fade-ish? no) ;
```
Also add slight ambient star sheen: + vec3(0.02)*fres.

Then fog: 
```
float fogF = smoothstep(uFogNear, uFogFar, dist);
col = mix(col, uFogColor, fogF*? ) — but careful not to kill moon path entirely near horizon; using same fog as hills is realistic (water far away fades into haze) ✓. But moon road typically visible from shore all the way to viewer; with plane fading it will still show in mid-distance. Set uFogNear=120, uFogFar=520 while scene.fog for hills near=60 far=420... mismatch could look odd where water meets hills: at hill distance ~200-380, fog factor for hills 0.4-0.9; water there fog factor with (120,520): at 250 → 0.28 → water darker than base of hills? Hills' bottoms are behind water line so not adjacent visually much... The horizon line: where does the huge water plane visually end? Its far edge is beyond camera.far maybe; it fades to fog color (0.28-ish?) — mismatch could create visible seam against sky at horizon. Let's make water fog use same near/far as scene fog so at large distance both → uFogColor and sky near-horizon = uFogColor → seamless ✓. So use identical values: fogNear=90, fogFar=430 (linear). Water fades to haze color by 430 units; hills at z=-150..-320 are within 90..430 distance so they're partially hazed but still silhouetted ✓. Sky gradient bottom = uFogColor, matching where water ends... but the water plane's edge: place plane radius ~4000 so its visual horizon (where it meets sky) is at true geometric horizon; since camera y=3.4 and plane extends 4000 units, the far edge appears just below the actual horizon line by a tiny amount — fine, with fog everything there is uFogColor anyway = sky bottom color ✓ seamless.

But careful: hills at z=-150 means distance ~ 175 from camera; scene.fog near=90 → factor (175-90)/340=0.25 — hills only slightly hazed, good silhouette. Far layer at -330 → dist 355 → factor 0.78 → very hazy ✓ layered look. Good: fog near 60, far 420 maybe better contrast. I'll use Fog(color, 70, 420) and water matching manual with same numbers... but then water fully hazed at 420 while the actual horizon (geometric) is at ~ sqrt(2*3.4*R)... For flat plane infinite extent, horizon appears where distance → ∞ (angle→0). With plane edge at 4000 distance and fog complete by 420, everything beyond 420 shows pure fogColor ✓ no seam issue at all since sky bottom = fog color.

Hmm, but then hills at 175..380 are in front of that haze region ✓ fine.

Moon path visible across mid water: from ~20 to ~400 units — with the flattening fade and fog it'll be a nice long road ✓.

Also water should reflect moon as an actual mirror-ish image? The spec approach suffices.

Let me also add gentle vertical shimmer streaks near horizon: not necessary.

Now shore bank meshes (dark mounds): create function makeBank(cx, cz, sx, sz, amp, seed) building a plane grid and displacing y = amp*exp(-((x-cx)^2/(sx^2)+(z-cz)^2/(sz^2))) plus noise-ish; color near-black material MeshBasicMaterial({color:0x05060f}) with fog true. Actually to look like land silhouette, the mound top should rise above water: amp ~1.2. Under water it dips negative — fine since underwater part invisible... actually it will be visible as dark blob under shallow-ish water? Water is opaque shader (no transparency), so submerged geometry hidden ✓ (water renders over it if depth test; both opaque, depth handles).

Reeds placement: pick cluster centers along shoreline arcs. Let's define clusters:
- Left foreground: center (-16, 14), radius spread x∈[-30,-6], z∈[8,22] — but camera at (-4,3.4,10) looking toward -Z; reeds behind/beside camera partially visible at frame edges. Might mostly be out of view. Hmm, better to have reeds in front-left: cluster center (-18, 2) extending z from 6 down to -6, i.e., left of the moon path? Moon path is at azimuth ~23° left... it would cross that region! Reeds in front of moon path could occlude the glitter — actually reeds silhouetted against the shimmering path look great. But keep them not too tall: heights 1-2.5 units, at distance 20-35 they occupy small screen height ✓ nice.

Let's define three reed bands:
A) near-left shore: x∈[-34,-8], z∈[6,-2] (dist from camera ~ 10..45), 150 blades, taller (1.6-3).
B) mid-left & center shallow: x∈[-30,25], z∈[-25,-60], 130 blades, medium — near opposite shore; will be smaller and hazed... but reeds material has fog? Custom shader—apply manual fog to reeds too for consistency (yes add fog to reed shader, matching).
C) right foreground edge: x∈[20,46], z∈[10,-4], 90 blades.

Total ~370 ✓ >200.

Bank mounds under bands A and C, plus maybe a low island line for band B at z≈-55 (opposite shore) — that could conflict with hills; skip or add thin mound to ground the reeds: yes add long flat mound at z=-58 spanning x -60..60 with amp 1.0 — gives an opposite bank silhouette ✓ nice depth. Reeds on it.

Fireflies: distribute near clusters A and C plus over water z∈[-30,5], x∈[-25,20], y∈[0.4,3.5]; 70 fireflies. Color warm yellow-green (1.0, 0.95, 0.35) * intensity pulsing; also flicker on/off softly.

Now let's write all the code carefully.

Reed shader:
```
vertexShader:
uniform float uTime;
varying float vH; // normalized height along blade
varying vec3 vWorld2? not needed
void main(){
  vec4 ip = instanceMatrix * vec4(position,1.0); // in object space of reed mesh (which is at origin)
  float H = max(ip.y, 0.001); // approximate blade height (since geometry unit height scaled)
```
Careful: cylinder translated so base at y=0 then scaled by sy → ip.y ranges 0..H ✓ where H ≈ instance scale y. But I need per-instance total height for normalization — derive from matrix: use `float instH = length(vec3(instanceMatrix[1].xyz))` if uniform-ish scaling with only y scaled → gives scale y times geometry height(1) ✓ (geometry height 1 after translate? CylinderGeometry(…,1,…) has height 1 centered; after translate +0.5 base at 0, still height 1 → length of column1 = scaleY). Good: normalize vH = ip.y / instH... but bending displacement applied after would change y slightly — fine.

Wind:
```
float phase = instanceMatrix[3].x*0.6 + instanceMatrix[3].z*0.4;
float t = uTime;
float gust = 0.55 + 0.45*sin(t*0.35 + instanceMatrix[3].x*0.08);
vec2 sway = vec2(sin(t*1.6+phase), cos(t*1.15+phase*1.7)) ;
float bendAmt = pow(clamp(ip.y/instH,0.,1.), 2.0) * (0.35*gust + 0.2);
vec3 disp = vec3(sway.x*bendAmt*0.9, -bendAmt*0.25, sway.y*bendAmt*0.6);
ip.xyz += disp;
vec4 mvPosition = modelViewMatrix * ip;
gl_Position = projectionMatrix * mvPosition;
vFogDepth stuff manual: vDist = -mvPosition.z? Use length? I'll pass vDist = length(mvPosition.xyz).
```
fragment: color = mix(vec3(0.012,0.016,0.04), vec3(0.05,0.07,0.13), pow(vH,3.)*?) plus fog mix with uFogColor by smoothstep(near,far,vDist). Also add faint moon-side rim? skip.

Hmm reeds dark against water — good. Maybe give tips a subtle cool tint from moonlight for readability: tipColor = vec3(0.12,0.16,0.28)*smoothstep(0.7,1.0,vH)? That makes tips glow slightly (nice, like backlit) but shouldn't bloom much (below threshold 0.55 ✓).

Reed geometry: use CylinderGeometry(0.03, 0.06, 1, 4, 3) — tapering; translate y +0.5. Slight curve? Instances rotated slightly randomly (tilt) via matrix for variety ✓, and rotate about Y random irrelevant (radial symmetry). Add a few "seed heads": could add second InstancedMesh with small ellipsoid at top of ~40% reeds... adds complexity; maybe include as one more InstancedMesh of stretched spheres placed at 60% instance positions? Skip for simplicity — or cheap: make some instances thin & tall (grass) and others shorter thicker. Fine.

Fireflies shader:
attributes: position(base), aSeed, aSize, aSpeed... 
```
vec3 p = position;
float s = aSeed*6.2831;
p.x += sin(uTime*aSpeed + s)*1.6 + sin(uTime*aSpeed*0.53+s*2.1)*0.9;
p.y += sin(uTime*aSpeed*0.8+s*1.7)*0.45;
p.z += cos(uTime*aSpeed*0.9+s*1.3)*1.6 + ...;
float blink = 0.35+0.65*pow(0.5+0.5*sin(uTime*(aBlink)+s*3.0), 2.0);
gl_PointSize = aSize * blink-ish... 
vAlpha = blink;
```
Fragment: radial falloff: d = length(gl_PointCoord-0.5); core = smoothstep(0.5,0.0,d); alpha = pow(core, 3.0); color = mix(vec3(0.6,1.0,0.2), vec3(1.0,0.92,0.4), ...) times (1.0 + something) * vAlpha → output for bloom: gl_FragColor = vec4(color*intensity*alpha, alpha) with blending Additive & depthWrite false ✓ additive so color scaled by alpha anyway; use premultiplied via `vec4(col*a, a)` with AdditiveBlending (src alpha ignored? Additive uses src*1 + dst → fine).

Also fireflies need fog dimming: multiply intensity by (1-fogFactor) — nice for depth.

Stars shader similar.

Moon shader: circle geometry radius 20 at distance ~ -Z 470 with y=150, position (-190,150,-430)? Distance from origin = sqrt(190²+150²+430²)=~486. Camera far 4000 ✓. Moon direction normalized for shader: normalize(moonPos - cameraStart) ≈ use uMoonDir = normalize(moonPos) roughly (water spec uses directional light dir from origin — good approximation).

Moon fragment: 
```
varying vec2 vUv; // circle geometry uv? CircleGeometry uvs are 0..1 across bounding square ✓ center .5,.5
float r = length(vUv-0.5)*2.0;
float disk = smoothstep(1.0, 0.97, r);
// subtle maria: use a few radial gradients
float shade = 0.86 + 0.14*... ; 
vec3 col = vec3(0.92,0.95,1.0) * (2.2*disk) ... 
```
Plus limb darkening near edge: *(1.0 - 0.25*r^3). Plus a soft glow ring outside via separate halo mesh (CircleGeometry radius 70 with additive radial falloff, opacity low, color bluish white) — bloom adds more ✓.

Also add moon reflection glint on water guaranteed visible? The spec path handles it. But note: pow(md,90) may be extremely tight; ensure the moon appears as a bright streak. I'll include terms: pow(md,8)*0.35 (broad), pow(md,60)*1.2, pow(md,600)*3.0.

Hmm broad term 0.35*moonCol over a wide area might wash the water — but modulated by nothing else... The reflected moon direction with flat-ish normal far away: near horizon, R points toward sky near moon → md high across a band ✓ that's realistic (broad glow). OK.

Add subtle "wave streak" modulation to road so it shimmers: multiply broad term by (0.6 + 0.4 * something from fine gradient) e.g. `float shimmer = 0.55+0.45*sin(vWorld.x*3.0+vWorld.z*7.0+uTime*2.0)`? That creates artificial bands... Instead modulate by high-frequency normal component: use g.y (z-gradient of fine waves) — cheap: `float sh = clamp(0.6 + 8.0*Nz, ...)`. Let's do: sparkleTerm uses N already ✓ since R depends on N; the pow(md,60) term with perturbed normals yields streaky broken path naturally ✓ good enough.

Also add a soft "moon disc reflection" elongation: not needed.

Now UI overlay text minimal + maybe legend of controls. Also loading? no assets to load besides modules.

Renderer setup: antialias true, powerPreference high-performance, pixelRatio min(devicePixelRatio,1.75). Composer with same size; bloom pass resolution vec2(w,h), strength 0.85, radius 0.55, threshold 0.6.

Also renderer.setSize etc.; resize handler updates composer and camera.

Click handling: pointerdown/pointerup distinguishing drag (compare positions / time) to avoid ripples on orbit drags ✓. Use 'click' event with check if pointer moved < 5px between down and up.

Ripple management: array of {x,z,t}; keep last 8; update uniform array each frame (set values from list, removing expired). Also add a "ripple" spawn cap.

Also nice: continuous subtle random ripples? Skip or occasional tiny raindrop-like ripples for life — could add gentle random small ripples every ~2s with low amplitude (adds realism). I'll add optional faint ripples occasionally (strength 0.08) in far water; but user might confuse with clicks. Keep small and infrequent... Actually requirement is only click ripples; adding ambient ones is fine but let's skip to keep it clean. Hmm, some subtle life is nice — I'll add very faint distant ripples every ~3 s at random spots 60-200 units away, amplitude low. Eh, risk of visual noise on moon path... skip.

Camera controls: enableDamping true, dampingFactor .05, target(-6,1.0,-30)?? Let's re-evaluate composition with camera (-4,3.4,10): looking at target gives forward ≈ normalize((-2,-2.4,-40)) → mostly -Z ✓, pitch down 3.4°, yaw left by atan(2/40)=2.9°. Moon azimuth ~ -22.9° relative to world -Z from camera position... wait moon pos (-190,150,-430), camera at (-4,3.4,10) → delta = (-186, 146.6, -440). Horizontal: azimuth left angle = atan2(186, 440) = 22.9°; elevation = atan(146.6/sqrt(186²+440²)=atan(146.6/477.8)=17.1°. Relative to camera forward (yaw -2.9°, pitch -3.4°): moon at yaw offset ~ 20° left, pitch +20.5° up. Vertical half-FOV=30° → within but close to top edge; and bloom glow radius fine. Hmm, moon near top edge — user asked "full moon in the upper left" ✓ okay but let's center a bit better: lower moon elevation slightly (y=120) → delta y = 116.6 → elevation 13.7°, relative +17° from view center → ~57% up toward top edge... With fov 55 vertical (half 27.5): moon at 17/27.5=0.62 of half-height above center → nice upper-left placement ✓. Set target maybe slightly lower to give more sky: target(-8, 2.2, -30) pitch = atan((3.4-2.2)/~40)= +1.7° up? Let's set camera y=3.4, target y=2.6 → slight downward... whatever; choose target (-10, 2.0, -40): delta from camera = (-6,-1.4,-50) → pitch down 1.6°, yaw left 6.8°. Then moon relative: yaw 22.9-6.8=16.1° left, elevation 13.7+1.6=15.3° up. Nice upper-left ✓ (about 40% out horizontally with h-half-FOV ~44°, and 55% up vertically).

OrbitControls constraints: minDistance 8, maxDistance 90, maxPolarAngle = Math.PI/2 - 0.10 (camera above target plane by 0.1*r ≈ at r=50 → 5 units → y ≥ 7?). Wait again: y = target.y + r cosφ. max φ = π/2-0.1 → cos φ ≤ sin(0.1)=0.0998 → the MAXIMUM of camera height offset is... no. cosφ decreases as φ increases toward π/2. So at φ=π/2 (horizontal), y = target.y exactly = 2.0 > 0 ✓ above water. At max polar π/2-0.1, cos=+0.0998 → y = target.y + 0.0998r ≥ 2.0 ✓ always above water since r>0 gives positive offset. Good: with target.y = 2.0 and maxPolarAngle < π/2, camera y > 2.0 always ✓ never below water (y=0). And min polar angle default 0 → top-down view allowed; limit minPolarAngle to like 0.35 rad? Actually looking down at the lake from above is pretty — allow minPolarAngle = 0.15π? Let's set min 0.4 (rad ~23°) so users can look down a bit but not straight down. Fine. Also azimuth limits to keep facing the lake: minAzimuth -0.6, maxAzimuth +0.6 rad around initial. Initial azimuth = atan2(dx,dz)... OrbitControls azimuth measured from +Z axis: offset = camera - target = (6, 1.4, 50) → azimuth = atan2(x,z)=atan2(6,50)=0.12 rad. Limit ±0.75 rad → users stay looking roughly at the lake ✓. Plus clamp per frame y ≥ 1.0 for safety.

Also enablePan false to avoid weirdness? Allow pan maybe; disable pan to keep composition (controls.enablePan = false). Also set controls.target and update.

Water plane: PlaneGeometry(6000,6000) rotated -PI/2 → covers everywhere including under camera ✓ 1 segment... With only 4 vertices the world position interpolation is exact for a flat plane anyway ✓ fine (no need for subdivision since normals computed per fragment). Yes use segments=1. But frustum culling with big bounding sphere — set frustumCulled = false maybe; large enough that it's fine either way.

Sky dome: SphereGeometry(2000, 32, 24) with side: BackSide, depthWrite false, fog false? Custom shader ignores fog unless I add ✓. renderOrder -10. Since camera far=5000 include ✓ (set far 6000).

Stars at radius 1500 (< dome 2000) ✓ inside dome, rendered after with depthTest true but dome has depthWrite false so stars pass ✓. Moon at distance ~486 — well in front of stars ✓ (moon should be in front: yes depth test; moon drawn... order irrelevant since depth-tested properly).

Careful: stars radius 1500 must be < camera.far=6000 ✓ and > fog? star material custom no fog ✓. But hills at z=-330 with fog color; stars behind them fine (hills opaque cover). Hills need to extend wide enough: width 3000 each, positioned x-centered near camera's view direction — set hill layer plane centered at x=0, spanning x ±1500 ✓.

Hill silhouette generation:
```
function makeHill(z, width, baseY, amp, seed, color, seg){
 positions... top y = baseY + amp*(0.6*sin(x*0.004+seed) + 0.3*sin(x*0.011+seed*2) + 0.15*sin(x*0.027+seed*3)) 
 plus jaggedness: for near layer add 0.03*amp*abs(sin(x*0.4)) small spikes
 bottom y = -20
}
```
Build as triangle strip geometry with x from -width/2..width/2, segments ~600.

Also maybe add a few pine trees on nearest ridge: skip (fog + silhouette fine). Actually simple tree line adds a lot of charm; I could add tiny triangles along the near hill top... Let's implement optional jagged spikes with higher frequency for near layer only: `amp*0.12*pow(abs(sin(x*0.9)),6.0)` gives sparse pointed bumps resembling trees ✓ cheap and effective.

Mist bands: plane facing camera-ish; since camera rotates, use a large horizontal-ish? Better approach: two long thin boxes? Let's do: PlaneGeometry(1600, 26) positioned at (0, 8, -330) with vertical alpha gradient shader, rotated to face +Z, transparent, depthWrite false, color pale violet-blue, blending Normal with low alpha or Additive faint. Since camera stays near center facing -Z mostly ✓ ok. Also one closer at z=-140 lower height y=2..8 with even lower alpha (mist over water) — this softens the base of hills and adds depth ✓.

Ensure mist doesn't wash out moon path: keep alpha ≤ 0.15, additive-ish; place far band behind? Order fine.

Let me write the code now in full.

Also handle WebGL context loss? no.

Time: use clock.getElapsedTime(). Animation must "fully play out within 5 minutes" — it's a continuous ambient scene; loops are fine (twinkle etc.). No timeline needed... The requirement means if there is any unfolding animation, complete within 5 min. Ambient loop OK. Maybe add a gentle intro camera move? Could add slow initial drift but conflicts with OrbitControls; skip.

Let me write final code.

```js
// ---------- palette
const FOG_COLOR = new THREE.Color(0x14163a); // rgb .078,.086,.227 -> use for shader as vec3 in linear? 
```
Note: colors specified via hex are converted to linear-srgb by three when ColorManagement enabled (renderer default). For my custom shaders I need linear values. To keep simple, disable color management? Simpler: define fog color in the shader as a raw vec3 and set scene.fog color with the same numeric value converted appropriately... Risk of mismatch: three's `new THREE.Color(0x14163a)` with ColorManagement enabled converts sRGB→linear when assigned to material.color, but fog.color is used directly in shader uniforms (Fog uniform = fog.color converted? In WebGLRenderer refreshFogUniforms uses fog.color.toArray into uniform — color values as stored; since setHex applied sRGB->linear conversion at construction if ColorManagement.enabled (default true), the stored value IS linear ✓. So the shader receives linear values. My custom shader constants: I should write them in linear too. Easiest: define my palette vec3s by converting manually using THREE.Color and passing as uniforms! Yes — pass fog color, sky colors etc. as uniforms created from THREE.Color(0x...) which handles conversion ✓. Do that for key shared values (fog). For internal artistic constants I'll just pick numbers; approximate linear vs sRGB differences are only aesthetic tuning anyway.

Let me choose fog color 0x1a1c42 → sRGB (26,28,66)/255 = (0.102,0.11,0.259) → linear ≈ (0.0103,0.0116,0.0578)? That's fairly dark. Hmm horizon should be a soft glow-ish deep violet-blue: use 0x2a2f5e maybe. Let's think about final look: night scene with ACES tone mapping; horizon haze moderately bright relative to sky so hills read as silhouettes. I'll pick fog/horizon color = #262b57 (38,43,87) → linear ≈ (0.0195,0.0241,0.0975). Hmm linear values quite dark; after tone mapping+output conversion they map back to roughly the sRGB value ✓ consistent.

Sky: zenith #0a0a20 (linear ~ (0.0033,0.0033,0.0144)), horizon = fog color-ish with slight moon glow added near moon azimuth. Hills colors: near #05060f? Let's use near hill base color 0x0b0d22, mid 0x171a3a, far 0x2b3160 and let fog wash the far ones ✓ (fog applied per-fragment based on distance: at 355 dist with fog(70,420) factor .84 → nearly all fog color = bright-ish horizon color... hmm that means distant hills become brighter than mid hills — correct for atmospheric perspective ✓).

Water base deep color: #060a1c? plus reflection skyRef using something like mix of zenith/horizon colors. I'll pass uSkyHorizon and uSkyZenith uniforms into water shader as well for reflections: skyRef = mix(horizon, zenith, based on reflected ray's y) → use R.y: skyRefl = mix(uHorizonCol, uZenithCol, clamp(R.y*2.5,0,1)) plus moonGlow near moon dir. That gives coherent reflection ✓ then multiply by fresnel.

Good, that's a physically-plausible-ish approach: 
```
vec3 R = reflect(-V,N);
float up = clamp(R.y, 0.0, 1.0);
vec3 reflSky = mix(uHorizon, uZenith, pow(up, 0.6));
// moon glow in reflected sky
reflSky += uMoonCol * pow(max(dot(R,uMoonDir),0.),8.) * 0.25; // broad halo
col = base*... 
float fres = 0.02 + 0.98*pow(1-max(dot(N,V),0.),5.);
vec3 col = mix(uDeep, reflSky, fres);
// specular glitter/streaks
col += uMoonCol * (pow(md,60.)*1.4 + pow(md,600.)*2.6) * something;
```
Note with reflection-based sky, the long moon road arises mainly from the spec terms + broad halo term which is smooth. The "shimmering path" needs variation — provide via a streaky modulation: use `float streak = 0.5+0.5*sin( (vWorld.x*? ) ...` Hmm realistic shimmer comes from normals breaking md; pow(md,60) with normal slope up to ~0.4 rad changes md by large amounts → creates broken bright band ✓ should work since md is a dot product with high exponent — sensitive. Good.

Additionally, I can add an explicit "moon road" column: compute the horizontal position of mirror-reflection of moon direction onto plane? A common trick: brightness = exp(-((x - xMoonLine)^2)/w^2) where xMoonLine = point where reflected view hits moon... For flat water, the specular condition is satisfied along a curve; our pow(md,...) handles it. Fine.

Also to make path long and reaching viewer, add term with anisotropic normal only in z? Let's just also add: `col += uMoonCol * pow(max(dot(normalize(vec3(R.x*0.15, R.y, R.z)), uMoonDir),0.), 24.) * 0.35;` — squashing x makes a vertical (along-z) streak ✓ nice long road! That's the classic trick to elongate reflection along view direction. Let me include: 
```
vec3 Re = normalize(vec3(R.x*0.18, R.y, R.z));
float mde = max(dot(Re,uMoonDir),0.);
col += uMoonCol * pow(mde, 30.) * 0.5;   // elongated road
```
Hmm does squashing x work as intended? If R.x small contribution... Think: near the moon's azimuth line on water, R points toward moon → dot high ✓ and off to the sides R.x differs but we compressed it so still counts → yes broadens horizontally less?? Actually compressing x makes function vary more slowly with x → wider in x. That's opposite of elongation goal? Let's think again: the reflection of a point light source on water appears as an elongated streak extending along the view direction (toward viewer) because normals tilt toward/away; for a directional light (moon at infinity), specular condition with varying normals gives... it's easier to just include both terms and tune constants modestly. I'll add the x-compressed version with exponent 25 and factor 0.35 which broadens horizontally slightly — combined with pow(md,60) tight term gives a bright core plus soft glow ✓ good enough visually; shimmer from normals breaks it up.

Alternatively use "road" analytic: road = exp(-pow((vWorld.x - moonXline(z))/width(z),2)) * fade... too artificial.

Go with spec terms. Fine. Also I'll boost road brightness near mid distance so path is prominent, and add slight vertical stretch by reducing pow exponent for far distances? Nah.

Let me now finalize numbers and write code. Time to write it out fully; careful with GLSL correctness (no `continue`/dynamic indexing issues). Uniform array loop: use `for(int i=0;i<8;i++){ if(i>=uRippleCount){break;} vec4 r=uRipples[i]; ...}` — dynamic indexing of uniform array with loop index is allowed in ES 1.00 for uniforms? GLSL ES 1.0 spec: indexing of arrays must be "constant-index-expression" except for uniform arrays... Actually the restriction applies to samplers; for non-opaque uniforms, dynamic indexing within loops is generally supported (loop index counts as constant-index-expression per Appendix A). Yes, loop indices are allowed ✓.

Alternatively pass fixed 8 slots with amp=0 when unused and always loop 8 — simpler & safe: uRipples array of 8 vec4, amp 0 → contribution zero (crest uses env which is 0) ✓ no need for count. Do that. But `if(age<=0)` etc fine.

Let me write ripple code:
```
vec2 g = gWaves; float crest = 0.0;
for(int i=0;i<8;i++){
  vec4 r = uRipples[i];
  if(r.w <= 0.0) continue;   // 'continue' inside for loop — allowed in GLSL ES1? 
```
`continue` is supported in GLSL ES 1.00 loops ✓ (yes, jump statements are part of the language). To be safe use nested ifs instead:
```
for(int i=0;i<8;i++){
  vec4 r=uRipples[i];
  float age = uTime - r.z;
  if(r.w>0.0 && age>0.0 && age<7.0){
    ...
  }
}
```
✓ safe.

Now fireflies also should cast a subtle warm light on nearby water? Skip; but maybe add small glow sprites at water level reflecting — skip.

Let me write everything.

Star generation: 
```
const STAR_COUNT = 2000;
positions on sphere radius 1500 with y>0.03*... also random sizes and phases, colors (white/blue/warm-white).
attribute float aSize; attribute float aPhase; attribute float aSpeed; attribute vec3 aColor? use color attr name 'color' might conflict—use aColor custom ✓ but careful: three's prefix defines `attribute vec3 color` if vertexColors true; we don't enable → safe to use aColor.
```

Star fragment: 
```
float d = length(gl_PointCoord-0.5);
float core = smoothstep(0.5, 0.06, d);
float tw = vTwinkle; // computed in vertex from sin
vec3 c = vColor * (core*core) ;
gl_FragColor = vec4(c*tw*1.2, core*tw);
```
Additive blending, depthWrite false ✓. Some stars slightly bright to bloom mildly? Keep mostly below threshold: multiply max ~0.9 → little bloom; a few bigger ones brighter for glow (size + brightness variance) ✓.

Point size must be > 1 px to see; with pixelRatio scaling: gl_PointSize = aSize * uPixelRatio * (some attenuation). At radius 1500 no need attenuation; sizes 1.2..3.5 px times pixelRatio.

Now the intro/instruction overlay styling: bottom-left small text, monospace-ish, subtle. Plus title "Moonlit Lake" maybe top-left with elegant font? Use Google Fonts? Could load 'Cormorant Garamond' from CDN for elegance ✓ allowed (fonts CDN). Keep minimal: use system serif fallback to avoid network dependency issues... CDN fonts are allowed; I'll load Cormorant Garamond + Inter? Let's just include one: 'Cormorant Garamond' for title. If it fails, falls back gracefully.

Write the HTML.

Details on InstancedMesh reeds setup:
```
const bladeGeo = new THREE.CylinderGeometry(0.012, 0.05, 1, 4, 6); // radialSegments 4? use 3 for cheap; height segments 6 so bending looks curved? bending is per-vertex displacement based on y — but we displace in vertex shader using bend ∝ y² which curves the blade ✓ smooth with more height segments.
bladeGeo.translate(0, 0.5, 0);
```
Note: since I apply instanceMatrix in my own shader, CylinderGeometry fine.

Instance matrices: for each i: position (x, baseY, z), rotation slight tilt (random up to 0.25 rad around random axis), scale (sx=0.7-1.4, sy=height, sz same as sx). Use dummy Object3D.

Reed material shader with fog uniforms uFogColor/uFogNear/uFogFar and manual:
```
float f = smoothstep(uFogNear, uFogFar, vDist);
vec3 col = mix(col, uFogColor, f*0.85); // reeds partially hazed (they're closer)
```
Since near reeds dist ~10-45 → f=0 ✓; far band at z=-60 (dist ~72) → slight.

Also reed color: base vec3(0.010,0.013,0.030) tip mix to vec3(0.09,0.12,0.24)*? Let's do col = mix(vec3(0.008,0.010,0.026), vec3(0.055,0.075,0.145), pow(vH,2.5)) giving tips faint moonlit ✓.

Bank mounds material: MeshBasicMaterial({color:0x0a0c1e? fog:true}) — but they're near camera so fog negligible; want near-black silhouette with slight top rim... use color 0x070914 fine, plus maybe a subtle emissive-less standard material? Basic is fine.

Let me make the bank geometry: 
```
function makeBank(cx,cz,sx,sz,amp){
  const g = new THREE.PlaneGeometry(sx*4, sz*4, 60, 60); rotate -PI/2; translate to cx,cz; displace y = amp * exp(-r²) ... plus wobble sin.
```
Plane rotated: after rotateX(-PI/2), local x→world x, local z→ world -z? Let's instead build positions manually via BufferGeometry loop for clarity... Simpler: create PlaneGeometry(w,d,64,64), geo.rotateX(-Math.PI/2) so vertices in XZ plane; then loop over position attribute setting y = h(x,z) using world coords (x + cx etc.), then mesh.position.set(cx,0,cz)? If I displace before translate using local x,z and set height, then move mesh to (cx,0,cz), heights computed from local coords → fine with center at 0 ✓.

h(localX, localZ) = amp * exp(-((lx/(sx*0.5))² + (lz/(sz*0.5))²)*1.2) — gaussian mound; plus small ridges: +amp*0.15*sin(lx*0.4)*exp(...). Then also flatten below water: y = max? Let's not clamp so it merges under water smoothly ✓.

Bands:
- Left near bank: cx=-20, cz=4, sx=34, sz=16, amp=1.5 → mounds; reeds A placed on top region z∈[-4,8], x∈[-34,-8] with baseY = mound height at that point (approx compute same function) — I'll write a helper `moundHeight(list)` and reuse. Simpler: place reed bases slightly below the surface: baseY = h(x,z) - 0.15 where h computed from same gaussian functions used for banks ✓ consistent.
- Right near bank: cx=34, cz=6, sx=30, sz=18, amp=1.2.
- Far opposite bank: cx=0, cz=-62, sx=170, sz=14, amp=1.6 (wide low ridge) — with reeds B along z∈[-58,-66], x∈[-60,60].

Hmm the far band at -62 will be in front of hills (nearest hill at -150) ✓ good depth layering; its fog factor ~0 (dist 72 < near 70?) close to it. Fog near=70: dist from camera (-4,3.4,10) to (0,?, -62) ≈ 72 → tiny haze ✓ fine.

Also maybe mid-distance small island with reeds for extra depth? Enough.

Firefly distribution: around left bank cluster region and right; y between mound height+0.5 and +3. Let's just place random points in boxes above banks and adjacent water, y from 0.6 to 4.

Let me now write out the code text carefully, complete.

Additional detail: `renderer.outputColorSpace` default SRGB ✓ OutputPass handles. Set composer render targets type HalfFloat (default for EffectComposer in recent three? It uses HalfFloatType by default since r152ish ✓).

Also `bloomPass.threshold = 0.6; strength = 0.9; radius = 0.5`.

Careful with UnrealBloomPass and tone mapping: bloom computed on linear HDR values ✓ (moon at 2.4 exceeds threshold ✓ fireflies up to ~2.5 ✓).

Write code:

```js
const clock = new THREE.Clock();
let uTimeShared = []; // uniform objects to update
```
I'll keep an array `tickables` of materials with uniforms.time.

Now writing final answer. I'll be careful about GLSL syntax and JS correctness.

Water shader vertex/fragment code:

```glsl
// vertex
varying vec3 vWorld;
void main(){
  vec4 wp = modelMatrix * vec4(position, 1.0);
  vWorld = wp.xyz;
  gl_Position = projectionMatrix * viewMatrix * wp;
}
```

Fragment:
```glsl
uniform float uTime;
uniform vec3 uMoonDir;
uniform vec3 uDeep;
uniform vec3 uZenith;
uniform vec3 uHorizon;
uniform vec3 uMoonCol;
uniform vec3 uFogColor;
uniform float uFogNear, uFogFar;
uniform vec4 uRipples[8];
varying vec3 vWorld;

void main(){
  vec2 p = vWorld.xz;
  float camDist = distance(vWorld, cameraPosition);
  // detail fades with distance (anti-alias / smooth far water)
  float det = exp(-camDist * 0.010);          // ~0.37 at 100u, 0.05 at 300u
  vec2 g = vec2(0.0);
  vec2 d; float c;

  d = normalize(vec2(0.86,0.60)); g += d * (cos(dot(d,p)*0.34 + uTime*0.75) * 0.95 * 0.34);
  ...
```
Careful: `d` as vec2 direction; note using normalize(vec2(...)) fine.

Add ripples then normal, etc.

Let me define amplitude constants so total gradient scale reasonable then multiply by `uWaveScale`.

Write it concretely:

```glsl
vec2 g = vec2(0.0);
{
  vec2 k; float ph;
  // wave 1 : long swell
  k = normalize(vec2(0.85, 0.62)); g += k * cos(dot(k,p)*0.33 + uTime*0.70) * (0.95*0.33);
  // wave 2
  k = normalize(vec2(-0.45, 0.89)); g += k * cos(dot(k,p)*0.71 + uTime*1.05) * (0.46*0.71);
  // wave 3
  k = normalize(vec2(0.93,-0.37)); g += k * cos(dot(k,p)*1.55 + uTime*1.60) * (0.20*1.55);
  // fine ripples
  k = normalize(vec2(-0.25, 0.97)); g += k * cos(dot(k,p)*4.30 + uTime*2.70) * (0.06*4.30);
  // finest ripples
  k = normalize(vec2(0.68, 0.73)); g += k * cos(dot(k,p)*9.10 + uTime*3.60) * (0.028*9.10);
}
g *= det;   // fade detail far away
```
Slope magnitude: w1 .314, w2 .327, w3 .31, w4 .258, w5 .255 → sum up to 1.46 → too steep? Real water slope ~0.05-0.3. Multiply by 0.25 → max 0.36 (typical combined) ✓ use g *= 0.22.

Ripples:
```glsl
float crest = 0.0;
for(int i=0;i<8;i++){
  vec4 r = uRipples[i];
  float age = uTime - r.z;
  if(r.w > 0.0 && age > 0.0 && age < 8.0){
    vec2 dv = p - r.xy;
    float dl = length(dv) + 1e-3;
    float rad = age * 6.5;
    float w = 1.1 + age*0.35;      // ring widens
    float u = (dl - rad)/w;
    float env = exp(-u*u) * exp(-age*0.42) * r.w / w;
    g += (dv/dl) * (-2.0*u/w * env) * 6.0;   // tune
    crest += env * (0.5+0.5*cos(u*3.14159));  
  }
}
```
Hmm let me define cleanly: ripple height field H(d) = A * exp(-u²), with derivative dH/dd = A*(-2u/w)*exp(-u²). Add to gradient g (which represents dh/dx,dh/dz): `g += dirRadial * A * (-2.0*u/w) * exp(-u*u);` with A scaled and decaying: A = r.w * exp(-age*0.5) / sqrt(w)... Let me choose A = r.w * exp(-age*0.45), and note u gradient scale 1/w. With w ≈1.2, derivative amplitude = A*2/1.2 ≈ 1.7A → with A=0.25 → 0.4 ✓ comparable to waves; but multiplied later by the same wave scale 0.22 → 0.09 slope — too subtle. So handle ripple gradient separately after scaling: 

Plan: compute `vec2 gW = g * 0.22;` (waves), then ripples contribute `gR`, and final `N = normalize(vec3(-(gW.x + gR.x), 1.0, -(gW.y + gR.y)))`. Set ripple amplitude so slope visible: A_eff such that derivative ~0.5-1.0 → strong visible ring ✓. Also ripple normal only matters near viewer where det fade... use no fade for ripples (they're clicks anywhere).

crest brightness: `col += uMoonCol * crest * 0.25` plus slight blue-white. Let's set crest = sum of exp(-u²)*exp(-age*0.5) normalized-ish; then col += vec3(0.35,0.42,0.65)*crest*1.2 for a glowing ring — maybe too strong with bloom; use 0.5 factor. I'll use modest values: crest visual = exp(-u*u)*exp(-age*0.6); col += vec3(0.22,0.28,0.5) * crestVisual * r.w * 1.5 (r.w ~ 0.9?) Let's set click strength w=1.0 and tune multipliers: ringGlow = exp(-u²)*exp(-age*0.55); col += vec3(0.18,0.24,0.46) * ringGlow * 0.7;

Fine. Also fade ripple glow with distance? no.

Now final water color composition:
```glsl
vec3 N = normalize(vec3(-(gW.x+gR.x), 1.0, -(gW.y+gR.y)));
vec3 V = normalize(cameraPosition - vWorld);
float ndv = clamp(dot(N,V), 0.0, 1.0);
float fres = 0.02 + 0.98*pow(1.0-ndv, 5.0);
vec3 R = reflect(-V, N);
vec3 Rd = normalize(vec3(R.x*0.35, max(R.y, 0.0), R.z)); // slight vertical compression? 
float skyMix = pow(clamp(R.y,0.0,1.0), 0.55);
vec3 reflSky = mix(uHorizon, uZenith, skyMix);
vec3 md_dir = max(dot(normalize(vec3(R.x, R.y*0.45, R.z)), normalize(uMoonDir)), 0.0); // compress y? 
```
Hmm which compression creates the vertical (depth) elongation? The streak extends toward viewer along z at moon azimuth. In screen terms it's a column below the moon. Reflection math with directional light: specular highlight forms where normal reflects view to moon. Along the line directly "under" the moon direction, all points roughly satisfy... whatever. Practical approach used in shader demos (e.g., "moon path on water"): brightness = pow(max(dot(reflect(-V,N), L),0), n) and it naturally produces a streak. I'll trust it plus add a broad low-exponent term for the glow, plus multiply by an analytic column envelope to guarantee a nice long road:

Envelope approach: compute where the specular "column" should be. For a flat mirror, the reflection of the moon appears at points where the reflected view ray direction equals moon dir — that's a single point (or none). The streak comes from wave slopes allowing it over a region elongated toward viewer. Since we have det fading far away to nearly flat water... near-flat far water kills the road? At large distance, R ≈ reflect of V about up = mirror image: for points at the horizon the reflected ray goes upward slightly; moon elevation 17° so reflection needs normal tilt ~ ... Let's estimate: point at distance D on plane, camera height h=3.4 → view dir to that point has vertical component -h/D. Reflected direction R has y = +h/D (small). For specular we need R ≈ moonDir with elevation 17° i.e. sin=0.29. So we need normal tilted so reflection raises by ~17°: requires slope such that N tilts the reflected ray... Reflecting a nearly-horizontal incoming ray about a tilted normal can send it up to any elevation if normal is steep (~8°? Let's compute: incoming direction I (from camera to point) with elevation -α where sinα = h/D. Reflection off normal N: R = I - 2(I·N)N. If we want R elevation +17°, the mirror must rotate direction by (α+17°), requiring normal tilted by half that = (α+17)/2 degrees from horizontal-ish plane. With α small, needed tilt ≈ 8.5° → slope tan(8.5°)=0.15 ✓ our waves reach slope up to ~0.36 → specular points exist within the mid-distance band where wave slopes align ✓ giving a scattered glittering path whose extent grows with D (α shrinks). Since det fades with distance, far water is flat and won't produce spec — road will end around 150-250 units which is roughly where hills start... Acceptable? The classic look wants the moon road to stretch from horizon toward viewer. To be safe, don't fade detail so aggressively: use `det = mix(1.0, 0.35, smoothstep(60.,400.,camDist))` — keeps some slope far away while reducing high-frequency aliasing? Aliasing risk for fine waves at distance; mitigate by fading only the two highest-frequency terms with distance and keeping mid/low frequency further:

```
float fadeFine = exp(-camDist*0.02);   // kills freq 9 & 4.3 far away
float fadeMid  = mix(1.0, 0.5, smoothstep(80., 400., camDist)); 
g = gLow*fadeMid + gHigh*fadeFine;
```
Implement: accumulate low waves (freq ≤1.6) scaled by mix factor, and high (≥4.3) scaled by exp fade ✓.

Then far water retains slope ~0.2 max → some spec near horizon where geometry favors it ✓ plus fog washes it out beyond 70-420 anyway... Hmm fog would kill the road at distance: with fogNear=70,far=420, water at 300 has fog 0.69 → mostly haze. The moon path then only visible in near-mid region (0-150). Is that OK? Visually plausible (haze over distant lake) but the classic image wants a long bright road to the horizon. Solution: apply water fog with reduced influence on specular: i.e., after computing col, do `col = mix(col, uFogColor, fogAmt*0.85)` for base but add spec after fog? Physically fog scatters; but artistic: compute road, then apply fog to it partially (e.g., road*(1-0.6*fog)) so a faint path persists into the haze ✓ nice. Let me do:
```
float f = smoothstep(uFogNear, uFogFar, camDist);
col = mix(col, uFogColor, f*0.9);   // base + sky reflection hazed (matches hills & sky)
// then add moon glitter attenuated less strongly
vec3 spec = uMoonCol * (pow(md,55.)*1.6 + pow(md,700.)*2.4) + uMoonCol*pow(mdBroad, 9.)*0.35;
col += spec * (1.0 - f*0.55);
```
Good.

Also water should show reflection darkening of hills? skip.

Now the horizon seam: beyond fogFar=420 water = uFogColor exactly ✓ and sky bottom = uHorizon color; set uHorizon == uFogColor value (maybe slightly brighter due to moon glow) — I'll make sky bottom = fog color + tiny glow, so near-horizon sky is a bit brighter than the water haze: acceptable/atmospheric.

Also mist bands add gradient ✓.

Now write star twinkle "gently": amplitude 0.25-0.4 variation, speeds 0.3-1.2.

Fireflies count 70 ✓ ≥50. Their motion slow (speeds 0.15-0.5).

Let me also add a faint warm PointLight? Not needed as materials are unlit/custom/basic. Skip lights entirely (all custom/basic shaders) — but bank mounds use MeshBasicMaterial → no light needed ✓. Good, avoids lighting setup. Maybe make banks slightly nicer with vertical gradient via vertexColors? Keep basic dark.

Let me write the code fully now, then re-read for errors.

One more: click ripple raycast plane intersection — use THREE.Plane(new THREE.Vector3(0,1,0), 0) and `raycaster.setFromCamera(ndc, camera); const pt = new THREE.Vector3(); if(raycaster.ray.intersectPlane(plane, pt))` ✓ then check pt.z < 25 && |pt| reasonable → push ripple at (pt.x, pt.z). If click is on land/hills region it would still create a ripple under the land — restrict to pt.z between -400 and 30 and dist from camera > 6.

Also give visual feedback ring? The shader handles it ✓.

Code for hills: 

```js
function ridge(x, seed, sharp){
  let y = 0;
  y += Math.sin(x*0.0045 + seed)*1.0;
  y += Math.sin(x*0.0107 + seed*2.3)*0.45;
  y += Math.sin(x*0.026 + seed*4.1)*0.18;
  if(sharp>0){ y += sharp*Math.pow(Math.abs(Math.sin(x*0.55+seed)),8.0)*1.2; }
  return y;
}
function makeHillLayer({z, width, baseY, amp, seed, color, spikes}){
  const seg = 700;
  const pos = new Float32Array((seg+1)*2*3);
  const idx = [];
  for(let i=0;i<=seg;i++){
    const x = -width/2 + width*i/seg;
    const topY = baseY + amp*ridge(x, seed, spikes);
    // vertex A top, vertex B bottom
    pos[(i*2+0)*3+0]=x; pos[(i*2+0)*3+1]=topY; pos[(i*2+0)*3+2]=z;
    pos[(i*2+1)*3+0]=x; pos[(i*2+1)*3+1]=-40;   pos[(i*2+1)*3+2]=z;
    if(i<seg){ const a=i*2, b=a+1, c=a+2, d=a+3; idx.push(a,b,c, b,d,c); }
  }
  geometry setIndex(idx), computeVertexNormals not needed (basic material).
```
Winding: ensure faces visible from +Z. Vertices in XY plane at z fixed; camera at +Z side → need counter-clockwise when viewed from +Z. Triangle (a=left-bottom? ) Let's define a = top-left(x_i), b = bottom-left, c = top-right(x_{i+1}), d = bottom-right. Viewed from +Z with x right and y up: triangle a(top-left) → b(bottom-left) → c(top-right): going down then right-up — that's counter-clockwise? Points: a=(0,1), b=(0,0), c=(1,1). Cross product (b-a)=(0,-1), (c-a)=(1,0); z of cross = 0*0 - (-1)*1 = 1 >0 → CCW ✓ front-facing with default side FrontSide ✓. Good: idx.push(a,b,c) and for second triangle (b,d,c): b=(0,0), d=(1,0), c=(1,1): (d-b)=(1,0),(c-b)=(1,1) cross z = 1*1-0*1=1>0 ✓ CCW. 

Set material side: THREE.FrontSide default; but for safety use DoubleSide? Use FrontSide fine, or BackSide+FrontSide... I'll set `side: THREE.DoubleSide` to be immune. Slight cost, no problem.

Hill layers:
- L1 (far): z=-340, width 2600, baseY=8, amp=16, color 0x2b3160
- L2: z=-235, width 2200, baseY=2, amp=14, spikes .12, color 0x191d3f
- L3 (near): z=-160, width 1800, baseY=-2, amp=11, spikes 0.5?, color 0x0c0e24

Wait near hills at z=-160 with dist ~175 → fog factor .31; mid -235 → dist 249 → .53; far -340 → 358 → .85 ✓ nice layering. Amplitudes: at distance, height amp*? Screen size: hill top y≈ (baseY+amp) e.g., near layer top ~9 units above water at dist 175 → angular ~3° up → small; hills should be more prominent: increase amp to 20-30 and base so tops reach ~ 8-14% of screen height. Let's compute vertical FOV half = 27.5°, camera pitch down ~1.6°, horizon at center-ish (actually horizon slightly above view center). Hills should rise a few degrees: near layer amp=22 + spikes; mid amp=26; far amp=34 (distant mountains higher? typically distant range appears taller) ✓ Let's set: near z=-150 amp 18 base -3 → top ~15+spikes; mid z=-240 amp 26 base 0 → top 26 at dist 250 → angle atan(26/250)=5.9° ✓; far z=-350 amp 40 base 2 → atan(42/360)=6.7°. Good, and near layer lower so it doesn't hide the others... but nearer objects appear larger: at dist 160 with top y=15 → 5.3° ✓ less than far's 6.7? Then distant mountains peek above near ridge ✓ nice silhouette stacking.

Sky dome: gradient plus moon glow. Colors uniform: uZenith 0x080a20, uHorizon = fog color 0x24294f... let me choose fog 0x232a55 (35,42,85) and horizon slightly brighter version for sky bottom? I'll pass separate uniforms: fogColor = 0x1e2450, horizonColor = 0x2a3164. Hmm mismatch at seam: water far → fogColor(0x1e2450); sky just above horizon → horizonColor slightly brighter (0x2a3164) which reads as atmospheric glow band ✓ intentional and pretty.

Zenith 0x090a1c.

Moon color cold white-blue: uMoonCol = new THREE.Color(0xdce8ff)? Linear-ish ~ (0.72,0.85,1.0)*... fine — but for HDR brightness multiply in shader by factors ✓.

Firefly warm yellow-green: 0xcfff6a / (1.0,0.98,0.5). Use color = mix(vec3(0.55,1.0,0.25), vec3(1.0,0.92,0.45), seedVar) * intensity up to 2.6 ✓.

Now write final code. Also add subtle vignette? Could add via CSS radial gradient overlay on top of canvas (pointer-events none) ✓ cheap and classy. Yes: `.vignette{position:fixed;inset:0;background:radial-gradient(ellipse at 50% 45%, transparent 45%, rgba(3,4,12,0.55) 100%);pointer-events:none}`.

Also maybe a film grain? skip.

Let me write it all out.

For OrbitControls import path: 'three/addons/controls/OrbitControls.js' ✓; postprocessing paths ✓.

Write code with care about `THREE.SRGBColorSpace` etc not needed.

Final check on requirement 3 "Fog": scene.fog set and hills use fogged materials ✓. Water manual matching, reeds/manual — mention nothing needed.

Requirement: lake fills lower half of view ✓ (camera low above water). 

Now write.

One risk: ShaderMaterial + InstancedMesh: need `defines`? three adds USE_INSTANCING automatically for instanced objects regardless of material type? In WebGLPrograms.getParameters: `instancing: IS_INSTANCEDMESH` and prefixVertex includes '#define USE_INSTANCING' plus attribute declarations when parameters.instancing ✓. It's independent of material class ✓ good.

Another risk: For ShaderMaterial, three does NOT auto-add `#include <common>`; my shader is self-contained so fine. Also attributes position/normal auto-declared in prefixVertex for ShaderMaterial? The default vertex prefix includes 'attribute vec3 position;' etc. via getShaderParameter? In WebGLProgram, when material.isRawShaderMaterial is false, the prefix includes default attribute declarations: 'attribute vec3 position; attribute vec3 normal; attribute vec2 uv;' ✓ yes (non-raw shader materials get those). So don't redeclare them.

For my custom BufferGeometry with only position attribute + custom attributes, declaring `attribute float aSize;` myself is fine ✓ and `position` used without declaration? For non-raw ShaderMaterial the prefix declares position/normal/uv ✓ so I must NOT declare them (redeclaring causes error). Right — do not redeclare.

Careful: for hills/hills geometry only position needed ✓.

Stars/fireflies Points with ShaderMaterial: 'position' declared by prefix ✓; gl_PointSize set in vertex ✓.

Let me write out the code now, final.

Firefly animation must be slow drift ✓.

Also requirement 5 says lights drifting among reeds — my shader-based motion approximates. Good enough. Maybe also add per-firefly tiny PointLight? No (perf). Could add 3 warm point lights... all materials unlit so pointless. Instead, to sell "lights", make their glow larger with soft halo and maybe a subtle reflection on water: add mirrored fireflies below the water plane? Nice trick: render fireflies again at y → -y with lower alpha for reflections! Easy: create second Points with same geometry but positions.y negated... The shader computes motion from base position; I can pass uniform uMirror = 1.0 flipping y and multiply intensity by 0.35 ✓ cheap and gorgeous. Do it: same material clone? Need separate uniforms object for mirror — write a factory function makeFireflies(mirror). Reflection appears below water line but water is opaque and drawn... reflection points at negative y are UNDER the water plane → hidden by depth (water is closer to camera than the mirrored point? For a point under the surface, the water surface in front is closer along view ray → yes occluded ✓ invisible!). So instead mirror trick must be done in water shader. Alternative: skip reflections; OR render fireflies twice with mirrored y AND make the non-mirrored water not occlude — no. Skip firefly reflections (fine).

Hmm, but a "shimmering" reflection would be lovely... Could add fake glow quads on the water surface beneath each firefly: additive small sprites lying flat just above water at (x, 0.02, z) with soft radial gradient — cheap fake reflection ✓ nice touch! Add for each firefly a flat plane? Simpler: include them in the same Points system as extra points positioned at y=0.03 with reduced intensity and larger size (only for fireflies whose x,z... they'd be under reeds maybe). Let's do it: build a second Points geometry "glow puddles" with positions = firefly base x, y=0.04, z; size ~ 25px * pulse; color warm dim. Additive; visible on dark water ✓. Nice. Keep modest so not weird: intensity 0.35, and fade if too far? Fine.

OK writing now. Also the mist bands: 

```js
function makeMist(z, height, y, opacity){
  const g = new THREE.PlaneGeometry(2600, height, 1, 1);
  mat = new THREE.ShaderMaterial({transparent:true, depthWrite:false, uniforms:{uOpacity:{value:opacity}, uColor:{...}}, vertexShader: `varying vec2 vUv; void main(){vUv=uv; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}`, fragmentShader:`uniform float uOpacity; uniform vec3 uColor; varying vec2 vUv; void main(){float a = smoothstep(0.0,0.5,vUv.y)*smoothstep(1.0,0.45,vUv.y); // band shape
   ...`});
```
Band alpha: strongest at bottom fading up: a = pow(1.0-vUv.y, 2.0) with soft top edge; plus horizontal variation using sin to break uniformity: `a *= 0.7+0.3*sin(vUv.x*40.0)`? That's regular stripes — use smooth noise-ish sum of sines with random phases... keep subtle: a *= (0.75 + 0.25*sin(vUv.x*23.0)+0.1*sin(vUv.x*57.0+1.7)). Fine, gentle variation.

Blending: NormalBlending with the haze color reads as fog layer ✓; or Additive gives glow — use normal blending (fog-like) with low opacity 0.18 & depthWrite false. Place at z=-300 (in front of far hills at -350, behind mid? put at -260 to soften mid/far). And a lower one at z=-110 y from 0 to 6 opacity 0.12.

Order/transparency sorting: transparent objects sorted by distance ✓ fine.

Alright — write it.

Also I should double check `renderer.setPixelRatio` and composer setPixelRatio... EffectComposer uses renderer's pixel ratio for its render targets via setSize; call composer.setSize(w,h) after setPixelRatio? Standard practice: renderer.setPixelRatio(pr); renderer.setSize(w,h); composer.setPixelRatio? There's no setPixelRatio on composer in newer versions... Actually EffectComposer has setPixelRatio(value) method ✓ (it exists). I'll use it and also bloomPass.resolution.set? UnrealBloomPass.setSize is called by composer.setSize ✓.

Write final code. Length will be substantial but fine.

Let me draft the full JS.

```js
import * as THREE from 'three';
import { OrbitControls } from 'three/addons/controls/OrbitControls.js';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { UnrealBloomPass } from 'three/addons/postprocessing/UnrealBloomPass.js';
import { OutputPass } from 'three/addons/postprocessing/OutputPass.js';

// ---------- constants / palette
const FOG_NEAR = 70, FOG_FAR = 430;
const colFog = new THREE.Color(0x1e2450);
const colHorizon = new THREE.Color(0x2b3266);
const colZenith = new THREE.Color(0x080a1c);
const colMoonLight = new THREE.Color(0xd7e4ff);

const renderer = new THREE.WebGLRenderer({antialias:true, powerPreference:'high-performance'});
renderer.setPixelRatio(Math.min(devicePixelRatio, 2));
renderer.setSize(innerWidth, innerHeight);
renderer.toneMapping = THREE.ACESFilmicToneMapping;
renderer.toneMappingExposure = 1.05;
document.body.appendChild(renderer.domElement);

const scene = new THREE.Scene();
scene.fog = new THREE.Fog(colFog, FOG_NEAR, FOG_FAR);

const camera = new THREE.PerspectiveCamera(56, innerWidth/innerHeight, 0.1, 8000);
camera.position.set(-4, 3.4, 12);
```
Check polar: target set later (-10, 2.0, -40). offset = camera-target = (6, 1.4, 52) r=52.4, cosφ = 1.4/52.4=0.0267 → φ=88.5° > maxPolar(π/2-0.1=84.3°) → will clamp, snapping camera up to y = 2+52*sin? at φ=84.3°, cosφ=.0993 → y = 2+5.2=7.2 — too high! Problem: with target far away (-Z), a low camera is nearly horizontal from the target's perspective... Right: to keep camera near water level while target is distant, we need maxPolarAngle close to π/2 and target.y small. Options: set target y = 0.4 and maxPolarAngle = Math.PI/2 + 0.06? Then camera could go slightly below target plane (y down to 0.4 - r*0.06 = 0.4-3 = negative) — clamp per-frame fixes it: `if(camera.position.y < 1.2){camera.position.y=1.2; }` but modifying position after controls.update fights damping causing jitter... Standard approach: keep maxPolarAngle = Math.PI/2 - small and accept camera height ≥ target.y + r*sin(small)... To allow low camera, use a NEARER target so r is smaller. E.g., target (-8, 0.6, -35) with camera at (-4,1.6,10)? offset=(4,1,-45)? Let's reconsider: I want initial view direction toward the moon (up-left). If target is close and low, the camera looks slightly down... 

Alternative approach: skip OrbitControls' polar math worry by setting maxPolarAngle = Math.PI/2 - 0.02 and choosing target.y such that the minimum camera height is fine: min y = target.y + r*cos(maxφ) = target.y + r*0.02 → always ≥ target.y ✓ above water as long as target.y > 0. With maxφ = π/2-0.02, cos = sin(0.02)=0.02 → min y ≈ target.y + 1.05 (r=52) ✓ nice — camera can be at ~y=3 when target.y=2. And initial camera y must satisfy: its polar within [minPolar, maxφ] → need cos φ_init ≥ ... wait constraint is φ ≤ maxφ i.e. cos φ_init ≥ cos(maxφ)=0.02 → offset_y/r ≥ 0.02 → offset_y ≥ 1.05 for r=52. Set initial camera y = target.y + 2.6 = 4.6? Slightly higher than I wanted but still low over water (3.4 vs 4.6 barely different visually).

Hmm but then max polar 88.8° and camera height ≥ ~3 — fine, "low near the shoreline" ✓ y≈4.6 at 52 units from target: elevation angle above water as seen looking down... it's fine, still a low viewpoint over the lake (the horizon will be roughly at eye level).

Let me simply do: minPolarAngle = 0.30 rad, maxPolarAngle = Math.PI/2 - 0.02, target (-10, 2.6, -40), camera initial (-4, 5.0, 12) → offset (6, 2.4, 52): r=52.3, cosφ=0.0459 ≥ 0.02 ✓ azimuth = atan2(6,52)=0.115 rad within [-0.75,0.85] ✓.

Camera height 5 over water: horizon visible; fine and avoids clipping into waves. Actually with target.y=2.6 and camera y=5, initial pitch is downward by atan(2.4/52)=2.6° — moon at elevation 17° relative → +19.6 above center; vertical half-FOV = 28° (fov 56) ✓ inside upper area ✓.

Also clamp per frame camera.position.y ≥ 1.0 as belt & braces ✓ (never triggers).

Let me finalize FOV: 56, aspect from window. At 1440x900 (1.6), horizontal half-FOV = atan(1.6*tan(28°))=atan(1.6*0.5317)=atan(0.851)=40.4°. Moon azimuth offset ~ 22.9 - 6.6(yaw of forward: atan2(-6? ) hmm camera→target x delta = -6 → yaw left by atan(6/52)=6.6°) = 16.3° left ✓ and vertical +19.6° up with half-height 28° → moon at (0.40 left, 0.70 up) of frame extents — nicely in upper-left region ✓.

Moon position: place at distance ~ 500 along direction from camera... but water shader uses directional uMoonDir; compute once as normalize(moonPos - cameraStart). Let's define moonDir = new THREE.Vector3(-186, 147, -440).normalize() and moon mesh position = camera.position.clone().addScaledVector(moonDir, 520)? Then it moves with nothing (static) ✓ but if the user orbits, parallax is negligible anyway. Better: fix moon in world at a big distance so orbiting keeps it roughly consistent: place moon mesh at (-380, 300, -900), |.| = sqrt(144400+90000+810000)= ~1020 → within camera far ✓ but sky dome radius must be larger: set dome 2600 and stars at 2000. Then uMoonDir = normalize(moonPos) from origin ✓ approximate for shader (fine).

Check moon elevation from camera (−4,5,12): delta = (-376, 295, -912); horizontal dist = sqrt(141376+831744)=987; elevation = atan(295/987) = 16.6° ✓ matches earlier plan; azimuth left = atan(372? (=-376 vs forward -Z)) horizontal direction (-376,-912): azimuth from -Z axis = atan(376/912)=22.4° ✓ 

Moon apparent size: radius r at distance 1020 → choose angular diameter ~ 2.5° (moon is 0.5°; slightly larger looks better in art): set moon mesh radius = tan(1.25°)*1020 ≈ 22.3 → use 24 with halo radius 90. Good: bright disk of ~2.8% of screen height... Vertical half-FOV 28°, so 2.4° diameter ≈ 4.3% of half-height ✓ visible full moon, not huge ✓ nice with bloom.

Now stars inside dome at 2000 radius; but the moon at 1020 is in front ✓ fine (depth test). Stars near the moon should be occluded by moon disk? Moon depthWrite true and opaque → yes if drawn before/after with depth test ✓ correct occlusion either way.

Ok, sky dome radius 2600 < far 8000 ✓.

Now write code for real. I'll produce final file.

Let me carefully write the water fragment shader fully:

```glsl
uniform float uTime;
uniform vec3 uMoonDir;
uniform vec3 uDeep;
uniform vec3 uZenith;
uniform vec3 uHorizon;
uniform vec3 uMoonCol;
uniform vec3 uFogColor;
uniform float uFogNear;
uniform float uFogFar;
uniform vec4 uRipples[8];   // xy=center(xz), z=startTime, w=strength(0 = unused)
varying vec3 vWorld;

void main() {
  vec2 p = vWorld.xz;
  vec3 toCam = cameraPosition - vWorld;
  float camDist = length(toCam);

  // ---- waves: gradient of a sum of directional sines
  float fadeMid = mix(1.0, 0.45, smoothstep(70.0, 420.0, camDist));
  float fadeFine = exp(-camDist * 0.03);

  vec2 gLow = vec2(0.0), gHigh = vec2(0.0);
  vec2 k;
  k = normalize(vec2(0.86, 0.61));
  gLow += k * (cos(dot(k,p)*0.34 + uTime*0.70) * (0.95*0.34));
  k = normalize(vec2(-0.44, 0.90));
  gLow += k * (cos(dot(k,p)*0.72 + uTime*1.05) * (0.46*0.72));
  k = normalize(vec2(0.93,-0.37));
  gLow += k * (cos(dot(k,p)*1.55 + uTime*1.60) * (0.20*1.55));
  k = normalize(vec2(-0.24, 0.97));
  gHigh += k * (cos(dot(k,p)*4.30 + uTime*2.70) * (0.062*4.30));
  k = normalize(vec2(0.68, 0.73));
  gHigh += k * (cos(dot(k,p)*9.10 + uTime*3.60) * (0.030*9.10));

  vec2 gradW = (gLow * fadeMid + gHigh * fadeFine) * 0.24;
```
Wait fadeMid multiplies low waves — but near water we want full detail ✓ at camDist<70 factor=1 ✓.

Hmm careful: multiplying gLow by fadeMid also flattens far water so the moon road weakens far away, offset by adding spec after fog etc. Compromise ok; use fadeMid min 0.45 (keeps some slope) ✓ plus fog reduction of spec only partial ✓ long faint road persists ✓.

```glsl
  // ---- click ripples
  vec2 gradR = vec2(0.0);
  float glow = 0.0;
  for (int i=0;i<8;i++){
    vec4 r = uRipples[i];
    float age = uTime - r.z;
    if (r.w > 0.0 && age > 0.0 && age < 9.0) {
      vec2 dv = p - r.xy;
      float dl = length(dv) + 0.001;
      float rad = age * 7.0;                 // spreading speed
      float wdt = 0.9 + age*0.45;            // ring gets wider
      float u = (dl - rad)/wdt;
      float env = exp(-u*u);
      gradR += (dv/dl) * (-2.0*u/wdt) * env * r.w * 1.6 * exp(-age*0.35);
      glow += env * r.w * exp(-age*0.55);
    }
  }

  vec3 N = normalize(vec3(-(gradW.x + gradR.x), 1.0, -(gradW.y + gradR.y)));
  vec3 V = normalize(toCam);
  float ndv = clamp(dot(N,V), 0.0, 1.0);
  float fres = 0.025 + 0.975*pow(1.0 - ndv, 4.0);

  vec3 R = reflect(-V, N);
  vec3 reflSky = mix(uHorizon, uZenith, pow(clamp(R.y,0.0,1.0), 0.55));

  vec3 col = mix(uDeep, reflSky, clamp(fres,0.0,1.0));

  // ---- moon: broad halo + streak + glitter
  float mdTight = max(dot(R, uMoonDir), 0.0);
  float mdBroad = max(dot(normalize(vec3(R.x*0.6, R.y, R.z)), normalize(uMoonDir)), 0.0);
  vec3 moonSpec = uMoonCol * (pow(mdTight, 70.0)*2.2 + pow(mdTight, 900.0)*3.5 + pow(mdBroad, 14.0)*0.55);

  float fogAmt = smoothstep(uFogNear, uFogFar, camDist);
  col = mix(col, uFogColor, fogAmt*0.92);
  col += moonSpec * (1.0 - fogAmt*0.5) + glow * vec3(0.16,0.22,0.44);

  // subtle haze near horizon already handled; done
  gl_FragColor = vec4(col, 1.0);
}
```
`normalize(uMoonDir)` recomputed per fragment — hoist? minor; keep (compiler may hoist). Fine.

uDeep: deep water color linear ~ new THREE.Color(0x05081c) → fine.

Also the `fres` with pow(...,4): at grazing angles fres→1 → far water shows reflSky ≈ horizon color ✓ consistent with fog blending anyway ✓ good.

Now sky dome shader:
```glsl
varying vec3 vDir;  // normalized direction from camera? use world position - fine since sphere huge & camera near center-ish (camera up to ~90 away vs radius 2600) — acceptable, but slight shift as user orbits; better compute direction relative to camera: in vertex: vDir = normalize((modelMatrix*vec4(position,1)).xyz - cameraPosition); ✓
fragment: 
float h = clamp(vDir.y, -1., 1.);
vec3 col = mix(uHorizon, uZenith, pow(clamp(h*1.25,0.,1.), 0.6)); // above horizon gradient
// below horizon fade to fog color (hidden behind water anyway)
col = mix(uFogColor, col, smoothstep(-0.02, 0.12, h));
// moon glow in atmosphere
float md = max(dot(vDir, normalize(uMoonDir)), 0.0);
col += uMoonCol * pow(md, 45.0)*0.30 + uMoonCol*pow(md, 6.0)*0.045;
gl_FragColor = vec4(col,1.0);
```
depthWrite false, side BackSide ✓.

Note tone mapping in OutputPass will compress; fine.

Stars: distribute with more density near zenith? uniform on sphere is fine but cluster slightly to upper region for looks; use y random^0.7 mapping to bias toward... For uniform hemisphere: u=random, y = u^? Standard: y = Math.random() (uniform in [0,1]) gives concentration near horizon? Uniform over sphere surface with y∈[0,1] → y uniform ✓ that's fine.

Star sizes and brightness random; a few "bright" stars get bigger size & higher intensity to bloom subtly.

Now compose final HTML. I'll write it now in one go, being careful.

Reeds count: A 150 + B 130 + C 90 = 370 ✓ single InstancedMesh (requirement ≥200 via InstancedMesh ✓).

Let me write the reed placement with heights based on bank function:

```js
const banks = [
  {cx:-21, cz:4, sx:40, sz:20, amp:1.6},
  {cx:35, cz:8, sx:34, sz:20, amp:1.3},
  {cx:0, cz:-64, sx:200, sz:16, amp:2.0}
];
function bankHeight(x,z){
  let h=0;
  for(const b of banks){
    const lx=x-b.cx, lz=z-b.cz;
    const q = (lx*lx)/(b.sx*b.sx) + (lz*lz)/(b.sz*b.sz);
    if(q<6){ h += b.amp*Math.exp(-q*1.3) * (0.85+0.15*Math.sin(lx*0.25+lz*0.4)); }
  }
  return h - 0.9;   // banks sit partly submerged: subtract so edges dip below water
}
```
With amp 1.6 and offset -0.9, the mound top = 0.7 above water ✓ (silhouette low bank). Good. For far bank amp 2.0 → top 1.1.

Reed base y = bankHeight(x,z) + random(-0.1,0.05), i.e., mostly slightly submerged. If reeds land where bankHeight ≈ -0.9 (outside mound), bases under water — fine (roots underwater). Ensure enough reeds on the mounds: sample positions within the mound radius ranges ✓ choose x,z sampling from cluster boxes that overlap the mounds, and compute base y so blades emerge near water line at least partially.

Reed heights: 1.2-3.0 for near clusters, 1.5-3.5 for far bank (farther → appear smaller anyway).

Also add a second reed type variation? Keep one.

Camera at (-4,5,12): left bank center (-21,4) with sx 40 → spans x -41..-1; so reeds to the camera's front-left ✓ good, visible bottom-left. Right bank at (35,8) spans x 18..52 → front-right edge ✓. Both may be near/behind camera plane partially — visible in lower corners as camera looks toward -Z with ±40° horizontal FOV: a point at (-21, y, 4) relative to camera = (-17, ?, -8) → azimuth atan(17/8)=65° left of forward... that's outside the 40° half-FOV! So those reeds are off-screen. Need to shift clusters into view: objects must lie within ~±40° azimuth of forward direction (which is (-6,-2.4,-52) → mostly -Z, slightly left).

So visible region for z from 4 to -60 spans x roughly camera.x + tan(az)*distLeft... Let's place near-left cluster centered at around (-18, ?, -2): relative (-14, ?, -14) → azimuth atan(14/14)=45° left — still outside. Hmm the horizontal FOV is wide (40° each side) but these near objects are far to the side... Because camera x=-4 and forward yaw left 6.6°, so left frame edge direction is -Z rotated 40-6.6=33.4° further left → slope dx/dz = tan(33.4°)=0.66 → at Δz=-14 (z=-2), the left visible x ≈ -4 - 0.66*14 = -13.2. So near-left reeds should be around x ∈ [-13, -2] to be in frame at that depth, extending to more negative for nearer depths? At Δz = -5 (z=7), visible left edge x ≈ -4-0.66*5=-7.3 → so reeds near camera must be within x>-7 to appear... they'd be very close and huge.

So foreground shoreline in frame is limited: put a bank strip across the bottom-left of the view at moderate distance, e.g., centered (-14, -8) with sx 26 sz 12 — relative center Δ=(-10,-20): azimuth atan(10/20)=26.6° left ✓ within frame; its extent x from -27..-1: at x=-27 (Δx=-23, Δz=-20) → azimuth 49° → off-frame ✓ fine (extends past edge).

Also a right bank at (14,-14): relative (18,-26) → azimuth atan(18/26)=34.7° right; frame right edge: yaw +40-(-?)... forward yaw is 6.6° LEFT, so right edge is at 40+6.6=46.6° right of -Z? Let me recompute: forward direction azimuth = 6.6° left (i.e., -6.6 relative to -Z). Frame half-width 40.4°. So visible azimuth range from -6.6-40.4=-47° (right side, i.e., +X) ... careful sign: define azimuth positive toward +X (right). Forward = -6.6 (slightly left). Range: [-47, +33.8]. Hmm so right extent covers up to +33.8 from -Z axis → object at (14,-14): azimuth = atan(18/26)=+34.7° — just outside; shift right bank center to (10,-20) → Δ=(14,-32)→ 23.6° ✓ visible.

Alternatively simply place both near banks symmetric-ish in the mid-foreground: left cluster centered (-13, -6), right cluster centered (12, -18). Let's design shore layout in view space:

View: camera at (-4,5,12) looking mostly -Z slightly left. Frame bottom shows water from Δz ≈ ... The bottom of frame is pitch -28° from center → absolute pitch = -28-2.6 = -30.6° below horizontal → hits water at distance h/tan(30.6)=5/0.591= 8.5 units along ground → so water visible starting ~8.5 units in front of camera (z ≈ 12-8.5 = 3.5 for straight ahead). So near shore features must be beyond z≈3 to be visible; at bottom corners slightly closer/laterally different, whatever.

So the shoreline should be around z from 0 down to -30 in the foreground region → banks:
- Bank L: center (-14, 2), sx 30, sz 14, amp 1.5 → occupies x -29..1, z -5..9; parts within frame ✓ (left-bottom area). Reeds cluster A over x∈[-26,-4], z∈[-3,7] with density weighted toward x<-8 for left edge framing.
- Bank R: center (16, 0), sx 26, sz 14, amp 1.2 → x 3..29; reeds cluster C over x∈[4,26], z∈[-5,5]. But that puts land right in the middle bottom blocking water/moon path? Moon road is at azimuth ~ -22° (left), so right-side bank doesn't block it ✓ and left bank blocks part of it — reeds silhouetted against glitter ✓ pretty.
- Far bank: center (0,-64) wide; but check frame: at z=-64, Δz=-76, visible x range = -4 + tan(-47°..33.8)*76 → [-87, 47]... roughly x∈[-87,+47]?? using per-direction slope: left edge x = -4 - 0.66*? wait recompute properly: for azimuth θ (from -Z axis toward +X), the ground point at forward distance d has x = cam.x + tan(θ)*d where d = distance along -Z-ish. Left edge θ=-33.8° → hmm I defined range [-47, +33.8] in azimuth terms meaning right edge is larger positive? Let me define: θ measured such that increasing θ goes toward... ugh. Simplify: compute frame edges as directions and check a few sample points numerically in my head — too error-prone. Instead make banks wide (spanning ±60) so whichever parts are visible, they cover the shore band across the whole frame bottom ✓. That's actually simplest: one continuous shoreline across the foreground with gentle undulation, from x=-80 to +80, at z around 0-4 varying (shoreline curve), plus the far bank at -64.

But a continuous foreground bank across the bottom means the water region begins farther away → still fine since lake fills middle/lower view ✓ and reeds line the shore ✓ good composition: shore strip along bottom with reed silhouettes, moon path visible in the gap where shoreline dips? Hmm the shore band would block part of the lower water but "lake fills lower half" mostly holds (water occupies from horizon down to ~bottom 20%).

Let me define shoreline function z_shore(x) = -2 + 4*sin(x*0.06) + 2*sin(x*0.13+1.2) → land for z > z_shore(x). Build a big mesh grid x∈[-90,90], z∈[z_min?] ... Construct as: PlaneGeometry(180, 40, 120, 60) rotated so it lies in XZ covering z from -5 to 35 (center z=15), displaced height = amp * smoothstep(z_shore(x)-1.5, z_shore(x)+10, z)? i.e., rises as we go behind the shoreline line toward camera; and for z < shore dips below water: h = -1.2 + 2.6*smoothstep(...). Camera at z=12 must be above ground or in a gap... At x=-4, shore z_shore(-4) ≈ -2+4*sin(-0.24)+2*sin(0.68)= -2-0.95+1.26 = -1.7 → camera at z=12 is well "behind" the shoreline (on land side) with height 2.6*smoothstep((-3.2,8.3), 12)≈2.6 → ground y≈1.4 and camera at y=5 → floating 3.6 above the shore ✓ fine (camera above terrain — no clipping issues since we don't collide).

Wait but then the land mass fills the entire bottom of frame in front? No: land is BEHIND camera (z from -2 to 35 covers z=12 where camera is, and camera looks toward -Z so it sees only z<12 region → the strip from z=-5..-2 where terrain dips underwater). Visible: water beyond shore line ✓ plus maybe tiny sliver of bank at bottom edge? At z slightly less than shore (~-2 to 0) we might see a thin dark shoreline band across the very bottom of the frame if within view... The nearest visible ground point straight ahead was ~8.5 units in front (z=3.5) which is land side → so looking down you'd see terrain, meaning terrain occupies the bottom portion of frame up to the horizon-of-terrain line. Hmm: since camera is 3.6 above the local ground and ground rises behind camera... Let me just compute where the terrain surface (height ~2.0 flat-ish for z>8) intersects view rays: a ray with pitch -5° from y=5 hits y=2 at distance 3/0.0875 = 34 units → so the bottom of frame shows ground starting... Actually any downward ray hits ground within some distance, meaning all lower-frame pixels show land?! Only if the land extends that far toward -Z. Land occupies z > shore(x) ≈ -2; a downward ray from camera (z=12) travels toward -Z, so it crosses into z<-2 after ~14+ units of horizontal travel and then is over water... but before reaching z=-2 at distance 14, has the ray dropped below ground height (~2.0)? pitch needed to drop 3 units in 14 horizontal = -12°. So rays steeper than -12° pitch hit land