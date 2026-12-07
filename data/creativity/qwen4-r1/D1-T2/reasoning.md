Let me build a single HTML file containing a Three.js scene: night lake, moon, starry sky, water reflection shader (or simple mirror-like plane with animated ripples), reeds/grass along the shore, fireflies, fog, subtle interaction (camera orbit + click to create ripple / drag).

Key elements:
- Custom shader material for water plane that reflects moonlight streaks and stars — can use reflections from a render target (Reflector) or fake it. Simplest and most robust is: custom shader with normal perturbation plus a bright reflection streak toward the moon, fading star specular via noise. Or use three's Reflector addon with distortion? The Reflector addon exists but there's no built-in ripple distortion. Custom ShaderMaterial water is fine: gradient from deep blue to horizon, moon path (elongated highlight along the direction of moon projection), sparkle noise, plus a fresnel-ish look.

Actually good approach: use THREE.Reflector for real mirror reflection of sky/moon/plants, overlaying an animated ripple normal map computed in shader on top — customizing Reflector is complex. Easier: fake it by duplicating scene objects mirrored below the water plane and rendering with reduced opacity? Classic trick: place a copy of moon, plants inverted below y=0, make water semi-transparent dark blue on top. Works well and gives real reflections of reeds and moon.

Plan:
- Water at y = 0 (large plane), color around #0a1626 with transparency ~0.85 so the mirrored objects show through faintly. Add ripples via a shader on a thin overlay, or animate UV noise... simpler: put custom shader water in front of reflections with slight sine distortion? Reflection is scene geometry beneath plane, not screen space, so distortion isn't possible. Still looks decent — reed reflection sways as actual reeds sway in wind.

Actually better: use Reflector addon to get a real mirror texture and composite ripples. The Reflector shader can be modified via `shader` option when creating custom material... in three 0.170, does the Water from examples/jsm/objects/Water.js need external water texture? No — Water takes textures as params; without them we'd need to provide a normals texture. We could generate a normal map on canvas at runtime (allowed since it's code-generated). Hmm, doable but adds complexity.

Let me go with the mirrored-copy trick: simple, reliable, pretty. Add gentle sway animation on reeds; reflection moves too — feels alive. Overlay on the water plane a subtle shader with slowly moving ripple highlights + moon streaks so it shimmers. Combine both.

Simpler alternative: use Reflector addon — three/addons/objects/Reflector.js exists and requires no external textures. We could pass `color` to darken. But no ripples; mirror-perfect water is actually fine for "still lake" vibe! The prompt says still, cool. Mirror reflection + a thin shader plane with animated faint ripple sparkle above? Overlapping transparent planes cause z-fighting concerns but manageable (place sparkle plane slightly above the reflector). Hmm, Reflector renders the entire scene including the sparkle plane... fine.

Let me do this: mirror water via Reflector (color ~#1a2f45 to darken), then a transparent shader plane just above for ripple glimmers and moon streak shimmer. Actually the reflection already includes the bright moon in sky sphere? If we have the sky as a large gradient dome + moon mesh, yes, Reflector reflects them — beautiful moon path on water automatically? Moon reflection would appear mirrored position on vertical surface... mirror plane is horizontal so reflection looks correct: moon high in sky → reflected below horizon, visible from camera. Yes! Real reflections work geometrically.

Risk: Reflector performance at 1440x900 fine. Set clipBias etc. Add faint distortion? Keep it still.

Add ripple interactivity: click on water — raycast to plane, spawn an expanding ring mesh (shader or fading opacity torus/ring). Nice interaction: "Touch the lake" — each click sends out ripples and a soft chime sound too... audio is optional; skip or use WebAudio synth blip. Small WebAudio plink would be nice but requires user gesture — clicks are gestures so it's fine. Keep simple.

Also camera controls: OrbitControls with damping, limited polar angle, slow auto-rotation when idle. Fireflies (points) drifting near shore. Stars as Points in sky dome shader or separate points. Moon: emissive circle sprite + glow via shader/plane; positioned to create a path of reflection.

Scene elements:
1. Sky: large sphere with gradient shader (deep navy → darker at horizon), stars via ShaderMaterial on same dome using hash noise, subtle twinkle.
2. Moon: mesh circle (CircleGeometry) with emissive white + glow sprite (canvas radial-gradient texture generated). Placed above water toward -z for reflection path. Also DirectionalLight from moon direction, pale blue.
3. Water: Reflector plane 400x400 at y=0; textureWidth/Height ~1024. Plus faint ripple overlay shader plane slightly higher (additive, very subtle moving sparkle). Hmm might be too busy; skip or keep extremely subtle. Actually add gentle "ripple ring" interactive effect and ambient shimmer on Reflector is not possible... leave it.
4. Shore: ground geometry — a low-poly bank with several hills on one side/corner. Make the lake occupy part of scene: e.g., shore curving along +x side. Use PlaneGeometry displaced, dark blue-green color, positioned so edge meets waterline y=0. Simpler: circular island arc: a plane at slightly below? Let's make terrain: large plane with vertex heights = f(distance to some center line), forming shore on right and behind camera... For composition: viewer looks toward moon over lake; small bank in lower-left foreground with reeds, distant tree silhouettes across the water.

Simplify layout:
- Lake is infinite-ish (Reflector 600x600).
- Foreground shore: a strip of low terrain on left/bottom edge where camera looks slightly right. Camera at (0, 2.5, 18) looking toward moon at (-30, 25, -120)? Let's place shore to the foreground: bank extending across near bottom and to sides — like standing on a bank looking out into lake. Use PlaneGeometry(60, 40, 64, 48) rotated horizontal placed under camera z=10..30 with heights rising toward camera (z+) so waterline cuts cleanly at z ≈ 8 or so; heights go negative underwater but that's ok since reflector will render below surface — actually reflections of underwater terrain would appear as dark shapes under surface, which is realistic! But Reflector reflects everything above... it clips at plane. Underwater stuff doesn't get reflected (clip). Fine.

Terrain: PlaneGeometry(120, 60, 96, 48), rotate -PI/2, position z=35 so covers z 5..65? Want waterline around z ~6-12 with irregular edge: height(x,z) = smoothstep of (z - edge(x)) * slope + noise. Height >0 on land side. Add small mounds, maybe rocks. Color dark desaturated blue-green (#1e2a26?) using MeshStandardMaterial flat-shaded? Lighting is faint.

- Reeds/cattails: instanced thin cones or planes... make simple reeds: CylinderGeometry with taper (or PlaneGeometry strips). Use InstancedMesh of a bent blade — simpler: cone geometry (radius 0.03, height ~1.5) instances near waterline clustered on shore; plus some cattails (thin cylinder + small brown capsule tip). Sway in wind via shader? With InstancedMesh custom material is hard; use subtle rotation animation on the whole cluster group (cheap: sway few groups). Alternative: merge reeds into BufferGeometry with vertex-shader sway via onBeforeCompile injecting sin(time + position) offset. Let me make reed material MeshStandard-like... simpler MeshLambert dark green, and use onBeforeCompile to add wind sway based on world y. Nice touch and cheap.

- Grass tufts: small cones in scattered clusters similarly.
- Rocks: a few dodecahedron geometries partially submerged near waterline, dark.
- Distant shore/treeline: across the lake at z ≈ -150: a strip of low hill silhouette (a black shape) with some cone "trees" — pure dark silhouette color #060b12, no lighting. Place behind fog. Good depth cue.

- Fog: scene.fog = FogExp2(0x070d18, 0.0055). Does Reflector respect fog? Material of the reflector shader — Reflector's default material doesn't include fog; fine.

- Fireflies: ~40 points with additive glow texture, drifting in sinusoidal paths near shore, warm-ish pale color... moonlit night — perhaps cool greenish #bfe8a0 faintly, or keep them subtle. Lonely vibe — sparse fireflies are good.

- Occasional shooting star? Small extra detail; maybe skip to reduce complexity... cheap: every ~20s a streak line across sky. Optional. Add simple one.

Interactions:
1. Drag to orbit (OrbitControls, damping, autoRotate very slow when idle).
2. Click/tap on water → ripple ring expands + soft plink sound (WebAudio sine with decay). Ripple: ring geometry mesh or circle shader; use a ShaderMaterial disc that draws expanding ring and fades — several managed in pool. Since we don't distort reflection... the rings are just glowing arcs on surface, acceptable stylization. Ring mesh slightly above water, additive faint blue-white, radius grows 0→6, opacity fade.
3. Hover: fireflies scatter? Overkill. Maybe moving mouse tilts camera subtly — OrbitControls handles it. Also press-and-hold "moon behind cloud" toggle? Keep interactions to orbit + click ripples, plus key hint UI text.

UI overlay: title "Moonlit Lake — drag to look around · click the water". English text. Faint serif font via Google Fonts CDN allowed (or system serif). Use Cormorant Garamond from fonts.googleapis.

Reflector details in 0.170: `import { Reflector } from 'three/addons/objects/Reflector.js';` Options: {clipBias, textureWidth, textureHeight, color}. Color multiplies the reflection — use around #5c6f8a for slightly darker blue tone... actually to make water dark and cool: color 0x404e63 or so? Reflector's fragment: blend? In recent versions does Reflector output vec4(blendOverlay(...),1)? Let me recall: three r170's Reflector fragment shader:

```
vec4 base = texture2DProj( tDiffuse, vUv );
gl_FragColor = vec4( blendOverlay( base.rgb, color ), 1.0 );
```
blendOverlay — if color is dark, it darkens. Choose color around #3a4a63? With overlay, mid-gray (0.5) is unchanged... blendOverlay(base, blend): if blend<0.5 result = 2*base*blend. So dark blue-grey would multiply reflection by ~0.5 in channels below half. Use color new THREE.Color(0x394a66)? That gives bluish tint and darker. Good; also set transparent? No, opaque. But terrain under water won't show — fine, it's still lake at night.

Concern: Reflector reflects sky dome stars (yes), moon (yes) — reflection path automatically. Waterline of shore will reflect reeds — beautiful.

Fireflies will be reflected too. Trees silhouette across water also reflected. Nice.

Performance: textureWidth 1024 fine; devicePixelRatio capped at 2... maybe cap at 1.5 for reflector rendering (Reflector renders entire scene per frame). Use 1024x1024 fixed — resolution low → soft reflections which fits "still" mood.

Sky dome: SphereGeometry(480, 32, 16), ShaderMaterial side BackSide, gradient + stars computed via hash on direction vector. Include subtle twinkle with time uniform. Moon glow also handled separately. Fog shouldn't affect sky material (fog:false default for ShaderMaterial — yes, unless included).

Moon: place at (-70, 90, -260) normalized-ish within dome radius. Circle mesh facing camera? Use a small sphere or billboard circle; with bloom-less approach, add glow sprite behind it via canvas radial-gradient texture (generated in code, allowed). Also DirectionalLight color #9fb8d8 intensity ~0.5 from moon direction; AmbientLight/hemisphere very low (#243a55 / ground #0a0f14, 0.35).

Reeds sway: onBeforeCompile injecting:
```
shader.vertexShader = shader.vertexShader.replace('#include <begin_vertex>', `#include <begin_vertex>
 float swayW = max(transformed.y,0.0); ... transformed.x += sin(uTime*1.2 + instance worldpos) * 0.08 * swayW...`)
```
For InstancedMesh need instance matrix position for phase: use `instanceMatrix[3].xz`. Guard by USE_INSTANCING define. Implement uniform uTime updated in onBeforeCompile via shared object.

Rocks: DodecahedronGeometry(r,0) flattened, MeshStandardMaterial dark #131a20 roughness 1.

Distant treeline: create silhouette group at z=-170: long low hill (scaled sphere or plane with noise) color #05090f basic material; plus cones of varying heights as trees along it. MeshBasicMaterial (unlit, near-black blue). Fog applies? Basic material respects fog by default — at density 0.0055 and distance 170: exp(-(170*0.0055)^2)? FogExp2 factor = 1-exp(-d^2*density^2)... d=190, density .0055 → (1.045)^2≈1.09 → e^-1.09 ≈ 0.336 visible... heavily fogged to fog color; treeline becomes faint silhouette — actually good and moody. Maybe reduce density to 0.004 so trees are visible but hazy: (170*0.004)=0.68, squared .46, e^-.46=.63 → ~63% object. ok use 0.0042.

But FogExp2 and Reflector: reflections of fogged objects are consistent — fine. Distant shore in reflection gets fogged twice (distance from reflected camera) — acceptable.

Fireflies: Points with generated sprite texture, additive blending, size attenuation; update positions each frame with sin wander + blink via shader? Simpler: use small ShaderMaterial? Use PointsMaterial and animate opacity globally... per-point blinking needs a shader. Simple custom ShaderMaterial for fireflies with attribute phase: size pulse and alpha twinkle. Fine — moderate code.

Ripple rings on click: raycast to water plane (invisible large plane at y=0 or Reflector mesh itself). On hit, spawn ring: RingGeometry(0.1..) scaled up over time with ShaderMaterial? Easier: Mesh of CircleGeometry(1) with shader drawing an annular gradient where inner radius = progress; opacity fade. One shared ShaderMaterial clone per ripple (uniform uP). Additive blending, color pale blue-white #bcd6ff, depthWrite false. Lifetime ~3s expanding to scale 5. Also a second smaller delayed ring for realism — optional, spawn two offset in time.

Audio plink: WebAudio, create on first click; sine oscillator frequency random around 700–1200 with quick decay + lowpass... gentle. Volume low. Also faint ambient? Maybe soft wind noise (filtered noise) toggleable, but might be annoying/complex — skip ambience or add very quiet brown noise loop that starts after first interaction. Include a small mute note... keep scope: just click plink sound, plus maybe subtle drone. Skip drone to reduce risk; actually gentle wind greatly enhances loneliness. Implement: on first user gesture (click), start AudioContext with a slowly-modulated filtered-noise loop at low gain + occasional... Keep minimal: noise through 400Hz lowpass, gain 0.02, slow LFO on filter frequency. Safe enough.

Idle auto-rotation: controls.autoRotate = true speed 0.15; disable on interaction ('start' event), re-enable after 8s idle? Nice touch. Implement with a timer.

Intro: fade from black over 3 seconds via overlay div CSS transition. Title fades in then dims.

Let me set up camera composition: moon at (-60, 70, -240). Camera start (2, 3, 16), target (0, 2, -40)? Ensure shore waterline is near bottom of view. Terrain plane: PlaneGeometry(140, 50, 90, 40) rotated flat, centered at z=38 → covers z from 13 to 63... want shoreline closer so foreground visible in lower frame: center z=27 covers 2..52. Waterline where height crosses 0 near z≈?. Height function: h = smoothstep( (z - edge(x)) *0.35 ) * amp + noise*..., edge(x) ≈ 4 + sin(x*0.15)*3. So near camera shore rises from z ~4 toward land. Camera at y=3 above ground? Ground height under camera: (16-edge~4)*0.35≈4.2 → smoothstep( clamp?) Let's define h = A * smoothstep(0,1,(z - edge)/8) + n(x,z); A ≈ 2.5. So z=16: t=(12)/8=1→h=2.5+noise ~2.4..2.7. Camera y 3.4 is fine. OrbitControls target (0,1.5,-30), minPolarAngle .9? Limit: maxPolarAngle = 1.52 (just below horizontal) to prevent going underwater; minDistance 6 maxDistance 60; enablePan false. Also constrain camera above water y>0.8 via controls change clamp... OrbitControls with polar limit around target keeps reasonable since target is low over water: polar 1.52 near-horizontal, camera height ≈ target.y + dist*cos(polar) ≈1.5+60*0.05≈4.5 ok; when looking up minPolar .35? Let's set min 0.6 (so can see sky/moon), max 1.54. Azimuth free-ish but limit to face lake: camera should mostly look -z; azimuth limits might annoy — allow full 360, shore surrounds... actually shore only one side; from behind we'd see lake and terrain backside (plane is single-sided → invisible from below). Terrain PlaneGeometry rotated -PI/2 faces up; viewed from land side it's fine. From far side across lake toward +z direction: we'd see terrain top surface — ok, just a dark bank with reeds. Acceptable to let orbit be free. But moon fixed in one direction — still pretty. Fine, full azimuth allowed but autoRotate slow.

Reed placement: sample along waterline: for i positions x in [-45,45] step ~1.2 + jitter, z = edge(x)+jitter(0..3), skip some; y=ground height there. Instance count ~ 600 reeds (cone) — use one InstancedMesh of thin cones with slight bend? Straight cone fine for distance. Plus cattails ~40: cylinder stem + ellipse tip as two instanced meshes with same transform, or merged geometry per instance... Simplify: cattail = small capsule at top; skip separate stems and just do "grass clumps": use 3 materials.

Grass: InstancedMesh cone(0.05, 0.6) dark, scattered on land area (z from edge+2 to +20). Count 800.

Sway shader applies via onBeforeCompile to reed material and grass material with different amplitudes; also rocks no sway.

Star shader for dome: hash-based starfield:
dir = normalize(vWorldPosition); use spherical coords → grid cells; if hash > threshold, dot distance... Standard approach:
```
vec3 p = dir*  ... 
float stars via 3D cell noise: 
vec3 sp = dir * 200.0; vec3 id=floor(sp); hash per cell → star position in cell; brightness by distance.
```
Simplify with 2 layers of 2D hash using direction.xz/(y+..) distortion near zenith — acceptable if dome covers all directions? Camera mostly looks up ~<60° so planar projection dir.xz/dir.y works for upper hemisphere. Use uv from position: vec2 suv = dir.xz / (abs(dir.y)+0.4); grid cell size 0.35; random point in cell; if dist<radius → star with twinkle. Multiply by smoothstep on y to fade near horizon. Good enough and cheap.

Shooting star: skip? Add simple: every 12–25s, a line segment that animates across the sky over ~0.8s. Implementation: THREE.Line or stretched plane additive; parametric start/end. Moderate code (~30 lines). Adds charm — include.

Moon glow sprite: canvas radial gradient white→transparent, Sprite scale ~60. Moon disc: Mesh CircleGeometry(9) basic #f4f7ff with slight... use ShaderMaterial for slight crater noise? Keep it as circle + glow; plus a subtle halo ring via second larger fainter sprite. Good.

Also add a soft "moon path" glimmer on water? Reflector already reflects moon disk, elongated? Mirror of disk is circular not streaky — real lake has streaks from waves; stillness → sharp reflection is fine ("still"). To suggest subtle movement, maybe animate small ripple overlay... skip.

Let me also handle resize, clock, and ensure no console errors: import map exact as given. Use module script. OrbitControls imported from three/addons/controls/OrbitControls.js, Reflector from three/addons/objects/Reflector.js.

WebAudio plink:
```
function ping(){ if(!actx) return; const t=actx.currentTime; const o=actx.createOscillator(); ... freq 520+random*380; gain env exponential decay 1.2s; also second harmonic quieter. }
```
Start ambient wind after first pointerdown: bufferSource of noise (2s loop) → lowpass 300 + gain 0.015, LFO 0.07Hz depth 120 on filter freq.

Ripple raycast: Raycaster against Reflector mesh? Mesh with plane geometry — intersectObject(reflector). Plane is huge; compute point, only spawn if distance from shore > some (basically any hit where y≈0 by definition, but could hit behind terrain...). Check that hit's z < edge(x)+1 i.e., over water. Or just require distance from camera... Simpler: if (point.z < edgeAt(point.x) + 1) spawn ripple else ignore/terrain click also fine anywhere below? Only allow water hits. Need JS function edgeAt matching terrain height def — write shared function shoreEdge(x).

Terrain vertex heights must use same function to align waterline. Terrain is displaced in code: for each vertex compute world x,z, set y = h(x,z). Plane rotated; easier: create geometry, then iterate position attribute before rotation? Create geometry, rotateX(-PI/2) first so positions are (x, 0, z), and edit y directly using x,z relative to mesh offset. Mesh placed at origin, vertices baked in absolute coords — simplest: no mesh transform, bake everything.

h(x,z): t = clamp((z - shoreEdge(x))/9, 0,1); base = smoothstep(t)*2.6; plus gentle mounds: n = (noise via sin combos) *0.5*t ; underwater part: if z < edge: slope down: h -= min(0,(edge - z))*0.15? Underwater terrain not visible anyway and Reflector clips below plane — but geometry under water won't be reflected so fine, though camera might see through opaque reflector... reflector is opaque so underwater hidden. Keep simple clamp >= small negative.

Also ensure camera collision above terrain: with maxPolarAngle 1.5 and minDistance ... camera could go inside hill when orbiting toward +z at low angles. Add per-frame clamp: if (camera.position.y < h(x,z)+0.8 && on land) raise? Simplest: camera.position.y = Math.max(camera.position.y, getTerrainHeight(cam.x,cam.z)+1.0). Implement JS height function mirroring shader-independent computation — same formula, deterministic sin noise. OK.

Fireflies positions near shore x∈[-20,20], z∈[shoreEdge-2 .. +8], y 0.6..3 with wander; blink in alpha via shader with uTime and phase attribute. Color #d8f0b8? Moonlit cool: maybe pale cyan-green rgba(190,230,170). Size ~ (14 / -mvPosition.z) attenuation... use gl_PointSize = size*(300/ -mvPosition.z) * pulse.

Fog color 0x0a1220; sky horizon similar for seamlessness. Sky gradient: zenith #050912, mid #0b1626, horizon #16283c with slight glow near moon direction? Add faint bluish radial glow around moon in sky shader using dot(dir, moonDir). Nice — halo integrated into dome; plus sprite maybe redundant but keep small sprite for core brightness.

Tone mapping: renderer.toneMapping = ACESFilmic, exposure 1.0; outputColorSpace default sRGB.

Lights: Hemisphere(#2a4368 sky, #0b0f13 ground, 0.5); DirectionalLight #cfe0ff 0.9 from moon position normalized*100 → terrain/reeds subtly lit cool. Maybe faint rim too. Fine.

Material colors chosen dark so night reads: reed #223428? Under blue light they'll read as silhouettes with edges — good, lonely.

Treeline silhouette material basic 0x050a12... with fog will fade toward fog color; ensure it doesn't become lighter than sky near horizon — close enough.

Also add some floating leaves/lights on lake? Skip.

Structure the code cleanly. Estimate ~450 lines. Write final HTML now.

Details of star shader:
```
varying vec3 vDir; // world direction = normalize(worldPosition) since dome centered at origin... camera moves inside dome near center — okay, use position (object space) normalized.
vertexShader: vDir = normalize(position); standard mv.
fragment:
 float y = clamp(vDir.y, 0.0, 1.0);
 vec3 col = mix(uHorizon, uZenith, pow(smoothstep(0.0,0.55,vDir.y),0.8));
 // moon halo
 float m = max(dot(normalize(vDir), uMoonDir),0.0);
 col += uHaloColor * (pow(m, 180.0)*0.9 + pow(m, 8.0)*0.12);
 // stars: planar projection for upper hemisphere
 vec2 suv = vDir.xz/(vDir.y+0.35) * ? 
```
Hmm when y small denom .35 → coordinates huge; fade star brightness by smoothstep(0.05,0.2,y). Star cells:
```
vec2 g = suv*40.0? 
float sc = 30.0; vec2 cell=floor(suv*sc); vec2 f=fract(suv*sc)-0.5;
float h=hash(cell); if h> .96 ... random offset in cell: vec2 o = (vec2(hash(cell+1.),hash(cell+2.))-0.5)*0.8; float d=length(f-o); float tw = 0.6+0.4*sin(uTime*(1.+3.*h)+h*40.);
star intensity smoothstep(0.05,0.0,d) * step... plus size variance by h2.
col += starColor*intensity*fade(y);
```
Need 2 scales for depth: layers with different thresholds. Keep one layer + second sparser brighter layer. Write compactly with hash function fract(sin(dot)) form.

Ripple shader:
uniform uP (0..1 progress), color, maybe secondary ring. Fragment on CircleGeometry(1): r=length(vUv-0.5)*2; ring radius R = uP*0.9; intensity = smoothstep(w,0.,abs(r-R)) * (1-uP); plus inner fainter ring at R*0.6 for double ripple. Additive.

Manage array of ripples with start time; update uniform and scale? Scale is constant 8 units via geometry radius 4 scaled by... fix circle radius=5, animate uP in shader. Opacity handled by (1-uP)^2. Remove after complete.

Shooting star: object = plane stretched or use Line2? Simplest: THREE.Mesh(PlaneGeometry(6,0.08)) additive gradient texture via canvas linear... generate small canvas with gradient streak; orient along direction of travel; animate position over sky dome area; fade in/out. Random start point within view region (x -150..150, y 90..160, z=-320), velocity toward another random nearby. Duration .9s, cooldown random 9–22s. Also faint reflection? Nah.

Reeds via InstancedMesh + wind: material MeshLambertMaterial color 0x1c2b22... onBeforeCompile:
```
shader.uniforms.uTime = timeUniform; 
replace '#include <begin_vertex>' with begin_vertex + sway using instance phase:
#ifdef USE_INSTANCING
vec3 iw = vec3(instanceMatrix[3]); // translation
float ph = iw.x*0.7 + iw.z*1.3;
#else float ph=0.;
#endif
float sW = max(transformed.y,0.); // cone local y in 0..height? Cone is centered — set geometry translate so base at 0.
transformed.x += sin(uTime*1.6+ph)*0.5*sW*sW * uAmp; ... 
```
Cone height h: sway amplitude ~ sW^2/h scaling for tip displacement max .12*h? For reed height 1.4, tip displacement want ≈ .15 → coefficient sin*... transformed.x += sin(...)*uAmp*pow(sW/ uH,2.) with uAmp .35? Just: pow(clamp(transformed.y/uH,0.,1.),1.7) * uAmp * (sin+small second harmonic). uAmp≈0.28 for reeds, 0.12 for grass. Direction mostly x with slight z via cos of another phase.

Cattails: skip separate; use reed cones with some instances having tip sphere? Adds two extra InstancedMeshes sharing same sway trick — include cattail head only on ~35% subset: create a second InstancedMesh (small stretched spheres) count = subset, transform matching parent + height offset. Wind sway must match or heads detach; compute same displacement in shader for heads using same phase from instanceMatrix translation — but head's matrix is translated at tip position → phase slightly different (z same x same? Head placed exactly above stem: iw.x,iw.z equal! So ph identical if we use only x,z. And transformed.y local differs; but sway depends on world... in shader for head, sW relative formula: displacement should equal the tip's displacement = f(uTime, ph)*full amplitude. Compute directly d = amp * sin(uTime*1.6+ph) etc without y factor (heads are always at max). But stem's transform uses pow(y/uH)... tip is y=uH → equals full amount. Match formula exactly: stemDisp(t)=amp*pow(clamp(t/H,0,1),1.7)*(sin(a)*ex + ...). Head applies disp(1)= same vector but its local origin at (0,H,0) with instance rotation? Instance for head has identity rotation and position = stem base*(rotation?) — we set matrices: stem matrix pos=(x,y,z), random slight tilt rotZ; head pos = (x + sin(tilt)*H? ...). Simplify: no tilt on stems (vertical reeds fine, stylized). Head at exactly (x, y+H*0.92, z). Phase same → sway vectors equal since function of x,z only.

But instance rotation: identity for both; ok vertical reeds acceptable — add slight random scale/lean via... skip lean.

Grass color slightly different 0x18241d. Reeds darker with brighter tips? Fine.

Rocks near waterline: ~7 dodecahedra randomly scaled (1..3), y positioned partially submerged at z ≈ edge(x)-0.5, dark #16202a standard material roughness .95. Reflections in reflector — good.

Dock too? "Lonely" vibe might be nice with a broken small wooden pier going into lake! Adds composition focus and loneliness. Cheap: box planks + posts as cylinders, dark wood #241d18... under moonlight greyish #3a3f47? Use standard material color 0x2b2622 roughness 1. Pier from shore (z≈ edge) extending into water toward moon side -z direction, x ≈ -4: posts 5 pairs of cylinders radius .12 height ~2 into ground; planks boxes width 1.6 length .3 spaced. Length ~7. Slight rotation. Add reflection — nice. Include; code moderate (loop). Maybe a tiny lantern on last post with warm flickering point light? Warm light conflicts with "cool" but a lone warm lantern = poignant lonely, adds focal point and beautiful water reflections... prompt said cool still. A very faint warm flicker could be charming but risks looking like error. Skip lantern; keep pure moonlight.

Camera: position (6, 3.2, 17), target (-4, 1.2, -30). Auto-rotate 0.12 speed... autoRotate rotates around target; slow drift fine. Disable when user interacts; resume after idle 10s? Implement with time since 'start' event.

Intro fade: #fade overlay div background black → opacity 0 over 4s via JS transition triggered on load. Title bottom-left small caps serif: "the quiet lake" hmm English text requirement — ok English: "Moonlit Lake". Subtitle: "drag to look · click the water". Opacity .55.

Also subtle vignette CSS overlay radial-gradient pointer-events none. Adds mood cheaply. Yes.

Fog vs Reflector mismatch: reflector reflection is rendered with same fog, consistent. OK.

Sky dome radius 460 < far (set far 1200). Moon at direction dir (-0.35, .48, -0.8) normalized * 420 → position within dome. Dome must be centered on camera? If static near origin and camera orbits up to 60 away from origin, parallax minimal compared to radius 460 — fine.

Reflector renders scene each frame: includes sky dome, sprites, points, terrain, reeds (instanced with uTime updates fine).

One more: Reflector ignores layers? Fine by default. Set reflector's frustumCulled default; matrixAutoUpdate ok. Add reflector.renderOrder maybe 1 and ripple on top of it renderOrder 2 depthTest true depthWrite false; ripple placed at y=0.02 to avoid z-fight (reflector is exactly y=0). Slight offset fine for grazing angles? At long distances, 2cm offset with camera distance ~30-60 could cause visible mismatch... acceptable; use additive blending so minor artifacts negligible. Also polygonOffset maybe on reflector. Use offsets of 0.03 and slight depthWrite false.

Antialias true, pixel ratio min(devicePixelRatio, 2).

Now let me write the file. Careful with GLSL strings.

Terrain height function JS:
```
function shoreEdge(x){ return 6 + Math.sin(x*0.14)*2.5 + Math.sin(x*0.053+2.0)*3.0; }
function terrainH(x,z){
  const t = clamp((z - shoreEdge(x))/9,0,1);
  let h = smooth(t)*2.6;
  const n = (Math.sin(x*0.31+z*0.21)+Math.sin(x*0.83-z*0.47+1.7))*0.5;
  h += n*0.45*t + Math.max(0, t- .6)* (1+Math.sin(x*.11)*... ) // distant hill rising:
  if(z>26) h += (z-26)*0.09 * (0.7+0.3*Math.sin(x*0.1)); // gentle rise behind camera? keep small.
  return Math.max(h, -0.4);
}
```
Camera clamp uses terrainH + 1.2 when y is low; but this shouldn't override user control aggressively... apply after controls.update: if(cam.y < h+0.9) cam.y = h+0.9 — slight push ok.

Terrain geometry size: width 260 (x -130..130), depth from z=shoreEdge(~min 0.5).. let's use plane x∈[-130,130], z∈[0? ...]. Use PlaneGeometry(260, 70, 130, 48); after rotateX bake vertices with world coordinates: create plane and set mesh.position.set(0, 0, 38) so z covers 3..73? shoreEdge range ~ 6±5.5 → min ≈ .5-... edge max =6+2.5+3=11.5, min=0.5. Terrain should start below minimum edge: z from -1 to 73. mesh.position.z=36 with plane depth 74 (z 36±37 → -1..73). Vertices local: iterate pos attr before rotation? Do rotateX(-Math.PI/2) on geometry, then positions are (x,0,z_local); set world = z_local + 36; compute y via terrainH(x, z_world); assign. Then leave mesh at origin with baked absolute coords: easier — after rotation add offset to each z, and set y from function. Yes bake fully into attribute and leave mesh at identity... but need position.needsUpdate + computeVertexNormals.

Water covers everywhere else; distant shore visible only near edge region. Behind camera (z>40) terrain rises slightly. Good.

Reed placement: sample x from -60 to 60 random, z = shoreEdge(x)+rand(-1.2, 3.5), y=terrainH; if y<0 skip? Reeds prefer waterline: allow y>=-0.1. Cluster with probability density noise. Grass: z offset +2..+18, more land-side.

Counts: reed cones ~700 (cone geometry radialSegments 4, height var via scale), grass ~900 tiny. InstancedMesh fine.

Reed geometry: ConeGeometry(0.035, 1, 3) translated +0.5 to base at 0; per-instance scale y 0.8..2.1 (world heights .8-2.1m), slight x/z scale variation. Matrix compose with quaternion identity and random yaw? Yaw on cone irrelevant. Use dummy Object3D.

Cattails: stem same as reed (use another InstancedMesh count ~60, taller 1.6-2.2) + head capsule: CapsuleGeometry(0.05,0.22) translated so center at local y = H... instance position (x, y+H*..., z), scale same as stem? Head doesn't need to scale except fixed .9-1.2. Compute per cattail; save arrays for shader sway: both use ph from iw.xz — head x,z equal stem → matches. But stem sway uses pow(t/H_world...). We defined stemDisp depends on normalized transformed.y/uH where uH=1 (base geometry height). World tip height varies with instance scale sY, but shader operates in local space before instance matrix! In 'begin_vertex', `transformed` is pre-instance-space. Displacement in local units then scaled by instanceMatrix → displacement scales with sY too — actually good: taller reeds sway more at tips proportionally. So use transformed.y (local 0..1) directly: disp = uAmp*pow(transformed.y,2.0)*sin(uTime*1.5+ph). For heads, they have their own instance matrix without scale... set head instance matrix with scale sY too and position at base + then head's local origin? Head geometry is offset by local y ~ stem height... place head geometry translated (0, 1.0?,...) — messy with uniform scaling since we translate geometry in units before scale sY → world offset = sY*1.0*scaleZ? If capsule geometry translated to (0,1.55,...) hmm head should be near top of stem ~ local y .92..? Stem height 1 scaled by sY gives world H; place head at world y + H*sY? Set head position = base + (0, stemLen*0.86, 0), with stemLen=worldHeight... compute in JS: pos=(x, y+ hWorld*0.88, z) where hWorld=sY (geometry height 1 * scale). Head own sway: disp(uTime,ph)*full — full tip displacement = uAmp*pow(1,2)=uAmp local units scaled by head's instanceMatrix scale (set to same sY? then world disp matches stem tip since both are pre-instance space... wait head geometry vertices near y≈0 (centered capsule), translated? For matching just use formula on normalized: give head the same expression multiplied by sY via matrix — but its local y≈0 → pow(0,2)=0 displacement! So for heads we need constant full amp regardless of local y. Write different shader chunk: detect via material flag uIsHead: disp = uAmp*(sin(...)). Since head scale matches stem sY... hmm wait tip world offset from stem = disp_local * sY? Instance matrix scales geometry then... In InstancedMesh, final = instanceMatrix * transformed; instance matrix contains scale → yes displacement is scaled by sY in world. Head with same sY and constant uAmp local → world equal.

So two materials (stem/grass shared sway material; head variant) — or one shader uniformed `float uMode` 0/1: dispFactor = mix(pow(transformed.y,2.0), 1.0, uMode). Two material instances with separate onBeforeCompile sharing timeUniform. Implement helper makeSwayMaterial(color, amp, mode).

Wind direction variation: phase from iw.x*0.8+iw.z*1.7; wave: sin(uTime*1.4+ph) * 0.6 + sin(uTime*2.3+ph*1.7)*0.25? Combine and clamp.

Also gusts: global multiplier (0.6+0.4*sin(uTime*0.23)). Include as uniform computed CPU-side per frame in shared uniforms object → but onBeforeCompile assigns reference to same uniform object; simplest: shader.uniforms.uTime = uTimeUniform where const uTimeUniform={value:0}. Update .value each frame — affects all materials. Good, single clock uniform + also gust via sin of it in shader.

Firefly shader:
```
attributes: aPhase, aSize... use BufferGeometry position base; in vertex compute drift? Do CPU update positions (40 points cheap) and shader for blinking alpha+size: 
vertex: gl_PointSize = aSize*(200/-mv.z)*(0.5+0.7*bright); varying vB = pulse.
pulse = smooth pattern: p = sin(uTime*sp + phase); float b = pow(max(p,0.),3.);
fragment: circular soft sprite via distance from gl_PointCoord; alpha = b * falloff; color mix white-green.
additive, depthWrite false, transparent.
```
CPU drift: pos.x = bx + sin(t*0.3+ph)*2 etc, y bobbing.

Reflection of fireflies in water — additive points render into reflector texture fine.

Audio plink function + wind ambience on first pointerdown (once). Resume context too.

Raycast target for click: create invisible plane mesh at y=0 large (visible=false) but does raycaster still intersect invisible? Raycaster respects object.visible? Yes, by default skips invisibles in intersectObject... Actually THREE.Mesh.raycast doesn't check visible; the intersectObjects helper checks layers not visibility? Recall: Object3D.raycast called regardless of visible; but Raycaster.intersectObject → intersects invisible objects too (visible only checked when rendering). Hmm I think raycaster ignores invisible? To be safe use `material.visible=false` mesh or just raycast against Reflector directly. Use reflector itself — it's a Mesh with plane geometry so raycast works. Check point over water: point.z < shoreEdge(point.x)+0.5 → spawn ripple, else maybe small splash on land (skip).

Also only trigger ripple if pointerup is close to pointerdown position (avoid orbit-drag triggering ripples): track downXY, if moved >6px ignore.

Shooting star implementation:
```
const streakTex = canvas gradient line; mesh plane 10x0.5 additive... orientation: build from direction: use quaternion setFromUnitVectors(+X → dir). Animate offset from A to B over life with opacity envelope. Schedule next in rand(8,20)s. Also random skip sometimes.
```

Title and hint HTML + vignette + fade overlay. Loading? All procedural so instant; start RAF immediately; fade div transitions out after first frame.

Renderer clear color = fog color (sky dome covers anyway).

Write code carefully. GLSL hash: `float h21(vec2 p){ return fract(sin(dot(p, vec2(127.1,311.7)))*43758.5453);}`

Stars in sky shader (two layers):
```
float starLayer(vec2 uvv, float sc, float thr, float t){
  vec2 cell = floor(uvv*sc); vec2 f = fract(uvv*sc)-0.5;
  float h = h21(cell);
  if(h < thr) return 0.;
  vec2 o = (vec2(h21(cell+7.1), h21(cell+3.7))-0.5)*0.7;
  float d = length(f-o);
  float tw = 0.55+0.45*sin(t*(0.6+h*3.) + h*90.);
  return smoothstep(0.08, 0.0, d) * tw * (h-thr)/(1.-thr);
}
main: 
vec2 sp = vDir.xz/(vDir.y+0.4)*? scale factor ~ pick sc to give good density. Try s = vec2 projection * 6...; use uv coordinates u = vDir.xz / (vDir.y + 0.35); starLayer(u, 8., .93..) hmm tune: with sc=10 and thr=.94 for layer1, bright sparse stars; sc=16 thr=.90 fainter many... but density near horizon increases weirdly from projection — fade by smoothstep(0.02,0.25,vDir.y).
```
Fine; visual tuning blind so pick reasonable.

Moon halo in sky uses uMoonDir. Moon sprite also? Skip extra sprites maybe keep just one glow sprite for close-up softness: yes add Sprite with radial texture scale 90 at moon position*0.98 — will be nicely reflected.

Reflector color choice: overlay blend; want cool dark blue water: color ~ (0.23,0.31,0.45) → hex 0x3b4f73? If base is bright moon reflection 0.9 then: result=2*0.9*c = for b 1.8*0.45 clamps to .81; mid sky .06*.4≈... too dark maybe but night. Use 0x4a5d7a? Let's pick new Color(0.30,0.38,0.52). ok.

Also `clipBias: 0.003`.

Edge cases: Reflector and camera near plane fine.

Now write it all out. Watch string escaping in template literals — use plain strings with backticks for shaders.

Grass geometry cone(0.06,0.55,3) base translate .275? Translate +height/2. Reeds: cone(0.04,1,3).translate(0,0.5,0). Head capsule: CapsuleGeometry(0.045,0.2,2,6) → total length .29; leave at origin and position via matrix.

Pier (optional but include): base position x=-5, shore edge there ≈ shoreEdge(-5)= 6+sin(-0.7)*2.5 + sin(1.735)*3 = 6 -1.61+2.96=7.35 → waterline z≈7.35 near x=-5. Pier extends from z=8 (on land) to z=-4 over water: length ~12? Long enough, width 1.5, deck y = 0.9 above water. Posts pairs at z= 6,3.5,1,-1.5,-4... cylinders radius .1, from y=0.? Deck planks boxes (1.5, .08, .42) each ~ every .48 → 25 plank instances; use InstancedMesh with wood material and sway off. Two beams under deck along length? Add 2 stringers box(0.1,0.12,len). Post heights: underwater part fine (hidden by reflector opacity). Deck y .9 constant; add slight unevenness rotZ random ±.02 per plank.

Pier reflection → beautiful in still water. Yes include. Wood color 0x35323a? Weathered greywood under moonlight: base albedo low warm 0x4a4038 and lights blueish give cool tone. roughness .9.

Camera initial: position (7,3.4,16); target (-3,1.0,-20). autoRotate speed .15? Direction sign whatever. Idle resume: on 'start' set userInteracting true & lastActive=now; in loop if now-lastActive>12s → autoRotate=true else false (also disable autorotate on start immediately? Keep during idle only.) Actually simpler: controls.autoRotate = (performance.now()-lastActive > 12000). Update each frame.

OK also clamp camera y and keep above terrain when over land; also if camera goes inside... enough with maxPolarAngle 1.53, minDistance 5, maxDistance 70, target fixed-ish (no pan) → mostly safe + height clamp.

FogExp2(0x0a1322, 0.004). Sky material unaffected. Reflector: its shader has no fog... reflected scene rendered with fog — fine but the water surface itself lacks fog darkening at distance; distant water will mirror sky color anyway ≈ horizon color; slight mismatch acceptable.

Let me write now. Also handle WebGL fail? Not necessary.

Line count fine. Compose final answer: single html code block only.