The user wants a Three.js moonlit lakeside 3D scene. Let me design it thoroughly as a creative director — concept, palette, typography, composition, copy, interactions, animation timing. No code, just spec.

Let me think about what makes this special. "Still, cool, a little lonely." Lakeside at night, moonlight. Key emotional content: solitude, vastness, quiet. Interaction should reinforce that — not flashy fireworks. Something slow and responsive: ripples on the water where you touch, a lone figure or an empty rowboat, drifting fog, fireflies/late moths, distant single window across the lake... Actually "a little lonely" — maybe the visitor's cursor becomes something meaningful.

Idea: The visitor is not a camera-flyer but a witness standing on a wooden jetty/dock. Fixed-ish composition with limited orbit (constrained). Interaction: touch the water → ripples spread + the reflection of moon breaks and reforms; drag to look around slightly; scroll pushes/pulls dolly along jetty. Plus a "listen" toggle? No audio files allowed — but we could synthesize with WebAudio (allowed since it's code, no external audio files). A soft synthesized water/wind drone is legitimate and adds stillness. Should be off by default with an explicit toggle labeled in English.

Another idea: the moon reflection path shimmers; a lone rowboat tethered sways gently; a single wooden post with rope; far shore has one lit window that flickers on at some point (loneliness — someone else awake). That's a nice emotional beat: after ~40 seconds, a distant window lights up across the lake. And maybe a small text caption appears: "Someone else is awake." Keep copy sparse and English.

Also reeds along the shore swaying with instanced geometry, mist planes, stars as Points shader, moon as sprite/disc with bloom-ish glow via additive plane (no postprocessing libs unless bundled — Three 0.170 addons via CDN are fine but let's keep it simple: use UnrealBloomPass? That requires importing addons; ESM import from unpkg is feasible. I'll specify using EffectComposer + UnrealBloomPass from the three/addons path, since developer can build with importmap. But to reduce risk, maybe allow a fake bloom via layered additive sprites and note optional bloom. I'll specify: primary approach = additively-blended glow sprites; bloom pass as an enhancement if reliable. Hmm — spec should be concrete for two devs to build the same thing. Choose one: use EffectComposer + UnrealBloomPass (strength 0.7, radius 0.5, threshold 0.6) with importmap "three/addons/". That's standard and works in 1440x900. I'll make it required but include fallback note... Better to be decisive: require bloom via addons; mention that if composer fails, render direct (graceful). Actually "two developers build the same thing" — decide on bloom ON.

Let me structure spec sections:

1. Concept
2. Mood & palette (hex)
3. Typography (fonts from Google Fonts CDN): display serif for title — "Cormorant Garamond" italic; UI sans — "Inter" or letterspaced uppercase small caps in Inter. Maybe use "EB Garamond". I'll pick Cormorant Garamond 300/400 + Inter 300/500.
4. Scene composition: camera, layers A–G with dimensions and positions (in world units). Define coordinate system: water plane at y=0, jetty extending along -Z into the lake, moon low over far shore. Camera at eye height ~1.6 standing on jetty near end, looking toward far shore.
5. Sky & stars: gradient dome shader (ShaderMaterial with vertical gradient from #0a1424 horizon-ish to #040813 zenith), 2,200 star Points with custom shader for twinkle, sizes vary; a faint Milky Way band via additive noise sprite? Could be a large plane rotated with soft canvas-generated gradient — but no external images; procedural Canvas texture is fine. Good: generate textures procedurally in code (canvas gradients) — allowed since it's code.
6. Moon: disc geometry radius ~5 world units at distance, with limb darkening via shader or MeshBasicMaterial + additive halo sprites; craters via canvas-generated noise texture (procedural). Slight vertical bob? No — stillness. Maybe extremely slow cloud wisp drifting across the moon every 90s (thin alpha plane) — a beautiful beat.
7. Water: custom ShaderMaterial on a PlaneGeometry 600x600 with subdivided grid; gerstner-ish sum of sines for vertex displacement (amplitude tiny, ~0.02), plus analytic normal from derivative for specular moon glitter path; reflection: either THREE.Reflector-like mirror via render target — decide: use a real planar reflection using WebGLRenderTarget + mirrored camera clip? Simplest robust approach: use `THREE.Reflector` addon from three/addons/objects/Reflector.js with custom shader combining ripple normal distortion and fresnel. Reflector supports custom shaders (options.shader). That gives true reflections of moon/stars/jetty/boat — very strong for this scene. Specify: Reflector 2048x2048 with a custom fragment that samples reflection texture UV + normal-based offset, mixes with deep water color #061020 by Fresnel (power 3), adds moon glitter specular via Blinn-Phong toward moon direction with high shininess for the sparkle path.
   Plus interactive ripples: uniform array of up to 8 ripple origins {x,z,t} — displacement ring sin, feeding both normal and vertex displacement so reflection warps. Ripple expands at ~2.4 units/sec, fades over 6s, amplitude 0.05 decaying.
8. Shore & plants: near shore bank on left/right? Composition: jetty goes into lake from bottom center-left; shoreline of reeds occupies foreground left and right edges, framing; far shore silhouette low hills with tree line as extruded/curve shape in flat #02060d at z=-180. Reeds: instanced tapered blades (custom lathe or plane strips) — 900 instances across two clusters using a bent-quad geometry, vertex shader sway with per-instance phase; color near-black blue #071018 with rim light from moon (#5a7fa8) on edges. Also cattail heads on ~40 of them (small capsule dark brown #241b16). Water lilies / a few floating leaves? Keep minimal: 7 flat ellipse pads near shore, dark teal #0c2a2e with faint rim.
9. Jetty/dock: planks 8 units long x 1.6 wide at y=0.35, weathered wood color via procedural canvas texture (#2a2f3a tinted), 4 posts, rope coil? Keep clean. A single lantern on a post — but "moonlit" cool; a small warm light would add lonely warmth: maybe an unlit lantern (glass, brass #6b5a3a) — the loneliness is that it's not lit... or let visitor light it by clicking it! That's a lovely interaction: click the lantern → warm amber #ffb761 glow blooms, reflection appears in water, reeds pick up warm rim, and after some time... Hmm but cool stillness theme. I think lighting the lantern is a beautiful interactive gift: "the scene responds". Let me include it as secondary interaction with slow 3s fade-in of a warm PointLight + additive flame sprite + emissive glow; toggleable off by clicking again (2s fade out).
10. Rowboat: small wooden rowboat tethered beyond jetty end, gentle bob/roll on sine waves, silhouette dark #1a1f28 with faint moon rim, plus its reflection in the Reflector automatically. Rope from post to boat as a thin catenary (TubeGeometry along CatmullRomCurve3).
11. Mist: 3 large soft-edged additive planes near water surface, drifting slowly at different speeds; opacity 0.05–0.1; color #6f8fb5. Plus a low fog via scene.fog = FogExp2(#070e1a, 0.0075) to fade far shore.
12. Fireflies / late moths? On a cool moonlit lake, maybe 14 fireflies near reeds with warm faint green-amber #b9d67a, wandering — adds life without breaking mood. Or "star-motes" rising from water. I'll do 18 slow motes: they pulse and drift upward slowly; on click of water they scatter. Keep subtle. Actually fireflies at night by a lake are plausible (late summer). Include small count, low opacity.
13. Distant window beat: far shore has a tiny warm rectangle that fades in at t=45s, flickers softly, stays. Ties to copy line.

UI/overlay layout on 1440×900:
- Top-left title block: "Still Water" (Cormorant Garamond italic 300, 68px, #dbe6f2), subtitle in Inter uppercase letterspacing 0.28em, 11px, #7d94ad: "A LAKESIDE AT MOONRISE". Fades in over 1.6s at load with slight upward drift; remains at reduced opacity (0.5) after interaction starts? Keep persistent but subtle.
- Bottom-left hint lines, Inter 300 12px #6f88a1: "Drag to look · Click the water for ripples · Click the lantern"
- Bottom-right time/status readout: a small vertical stack showing "MOONRISE — 21:47" and elapsed? Maybe better: bottom right shows "N 03 / WIND 0.4 KNOTS"? Hmm, invented data may be odd but it's fine as an atmospheric instrument panel: "LAKE VELEN — NORTH SHORE", "WIND 0.6 KT", "AIR 11 °C". Gives quiet documentary feel and loneliness. Keep in Inter 300 11px letterspaced with thin divider lines #1b2a3c.
- Center-bottom caption line that changes at beats: e.g., at t=45s: "Someone else is awake." fades in for 8s then out (opacity transition 2.4s). Cormorant Garamond italic 26px, centered, bottom 96px. Nice.
- Loading veil: full-screen #050a12 with the word "..." or a small moon dot and text "the lake is still" fading out after first frame; ensure it auto-clears within ~2s regardless (must play out under 5 min — fine).

Interactions summary:
- Drag / pointer move: constrained look (yaw ±18°, pitch −6°..+8°) with damping 0.08; also subtle parallax when not dragging based on cursor position (±3°).
- Wheel: dolly along jetty from t=0 to end, 0–4 units, clamped, eased; changes view slightly toward boat.
- Click water: spawn ripple (up to 12 in ring buffer), plus a tiny expanding white ring mesh? The shader rings are enough. Also spawns 3 droplet sparkles that rise and fall — maybe skip. Ripple + soft "plink" via WebAudio if sound on (short sine at 660Hz decaying, plus filtered noise). Sound default OFF, toggle button bottom-right labeled "SOUND OFF / SOUND ON" in Inter 11px; when on: low wind/water drone from two detuned oscillators + brown noise through lowpass ~400Hz with slow LFO, gain ramp 2s.
- Click lantern: as described. Cursor becomes pointer when hovering interactives (raycast against water plane and lantern). Hovering the water shows a very faint target ring following cursor on the surface (a soft additive circle, radius 0.5) — nice affordance; it should not appear off-water.
- Keyboard? Optional arrow keys for look. Keep: not required. Maybe mention 'L' toggles lantern and 'S' sound? Adds accessibility; include briefly.
- Idle behavior: after 20s no input, camera slowly drifts (auto sway) and a caption "You could stay as long as you like." appears at t=... Hmm careful not to spam captions. Sequence of captions:
  - 6s: "Nothing happens here for hours." fade in/out over ~9s? Let's define timeline table with times, all within first ~2 minutes and then loop-free quiet.

Timeline (page open):
- 0.0–1.2s black veil; text "the lake is still" centered bottom, fades out by 2.6s.
- 1.5s title/subtitle fade+rise in (1.4s duration).
- 2.2s hint row and readout panel fade in (1.2s staggered).
- Moon cloud wisp drifts across moon at t=10s→38s (opacity peaks mid).
- Caption A at 16–28s: "Nothing happens here for hours."
- Window lights at 45s; Caption B 47–60s: "Someone else is awake."
- At 90s: a single fish rise near far shore — concentric ripple ring set of 3 spawned automatically + tiny V wake? A fish jump might be too lively; do a quiet "rise": three expanding rings at random point with slight sparkle. Caption C optional at 150s: "The night is longer than it looks." Hmm, maybe end caption at 2.5 min and stop. Good — everything resolves well under 5 minutes.
- Fireflies from t=8s onward continuously; reeds sway continuous; water shimmer continuous; camera micro-drift continuous (period 37s) unless user interacted recently.

Palette hex: zenith #040a16, mid sky #0a1a2e, horizon glow #16324c, faint dawn-side #1d3f57? keep cool. Moon core #fdfbf3, halo #cfe0f5. Water deep #050c18, water shallow/edge #0a1c2c, glitter path #b9d3ee, foam/rim #4e6f92. Reeds #07121a with rim #55748f. Wood #232a33 / #2e3742 highlights. Warm accents: lantern #ffb96b, window #ffcf9a, glow rgba amber. Text: primary #dce7f3, secondary #7b93ab, hairline #1c2b3d. Mist #8aa8c8 at low alpha.

Numbers/composition: camera FOV 55, near 0.1, far 900, position (0.0, 1.62, 6.2), lookAt (−1.5, 1.1, −40) so moon sits upper-left third; jetty extends from z=8 to z=−2.5 → wait if camera is on the jetty looking out, jetty occupies foreground bottom center, vanishing under camera. Better: camera stands at shore end? Let me set composition clearly:

World axes: water plane y=0 covering x∈[−300,300], z from +60 (near) to −240 (far). Far shoreline hills at z≈−150..−175. Jetty runs along −Z direction from shore at z=+9 out to z=−3.0 (length 12), width 1.8, centered x = −2.2, deck top y = 0.42. Camera stands on the jetty near its landward end: position (−1.6, 1.75, 7.0) looking toward (−3.5, 0.9, −60). Then foreground shows the deck receding to lower-left, with reeds at both bottom corners and the far shore + moon in upper area. Hmm the jetty receding away from camera under camera is odd — if camera is on the deck looking along it, we'd see planks leading into frame toward the lake end which is *away*. That's the classic shot: deck vanishing point at horizon-ish? No—jetty would extend forward and down toward water, its far end near center-bottom. Actually yes: standing on shore-end of jetty and looking outward along it means we see the deck ahead sloping to its end ~12 m away in front of us with the boat beyond. That's a lovely composition: leading line from bottom edge into frame center where the boat sits, moon high-left over far hills, reeds framing both sides. Camera at (−2.2, 1.70, 8.6) looking at (−2.6, 0.6, −30); jetty end z=−3.4; boat moored at x≈1.4, z≈−9 (slightly right of jetty end so the leading line points near it). Far hills at z=−165 with tree line silhouette height ~10–18 units. Moon at (−38, 46, −240), radius 9 → angular size a bit large but fine; moon glitter path on water runs from far shore toward camera slightly left of center: set moon direction so the specular path lands around x≈−18..+? The path is under the moon's azimuth. Moon azimuth: from camera, direction to moon normalized ≈ (−36, 45, −247) → horizontal angle atan(−36/247) ≈ −8° left. So glitter column appears near center-left going toward bottom-center-left. Good — jetty is at x=−2.2 slightly left; keep moon a bit more left: (−70, 52, −240), radius 11 → azimuth −16°. Glitter path lands around center-left, partly over the reed/water boundary left of jetty. Fine.

Reeds clusters: cluster A foreground right: x∈[1.8,7], z∈[−2,10]; cluster B left: x∈[−9,−3.5], z∈[4,12]; plus a thin band along far shore? Keep distant band of grass silhouette as flat shapes at water edge near hills (dark strip). Reeds heights 1.6–3.2 for near clusters (they're close to camera → appear tall in frame). Ensure they don't block the moon: keep right cluster height ≤2.4 and left ≤2.0; place a gap x∈[−1,1] so no reed crosses center.

Also add: 3 stepping stones / a few dark rocks at shoreline behind camera? Not visible much. Add fallen branch floating? A single drifting leaf on the water that slowly crosses frame — lovely detail: one small leaf mesh that drifts with current over 60s loops. Keep.

Bloom params + tone mapping ACESFilmic, exposure 1.0; renderer antialias true, pixelRatio min(devicePixelRatio,2). Fog exp2 density 0.006 color #060d19 so far hills fade but moon (drawn as sprite/mesh with fog disabled) stays crisp — note: set moon material.fog = false and stars material.fog=false; also sky dome unaffected.

Reflector specifics: Reflector from three/addons/objects/Reflector.js on PlaneGeometry(600,600) rotated −90°, textureWidth/Height 1024 (perf), with custom shader uniforms: color tDeep, moonDir, time, ripple data array; vertex passes reflection coords. Note Reflector doesn't include the sky dome? It will reflect everything including the sky dome and stars — good, star reflections in water are gorgeous but faint due to Fresnel; ensure minimum reflection mix ~0.35 so stars visible on still water at grazing angles (physically correct anyway).

Also add: "water surface micro-normal" via two scrolling procedural noise textures generated on canvas (256², soft blobs) → sample twice with different scroll speeds for normal perturbation. Fine.

Perf budget: total triangles modest; instanced reeds 900 blades × 12 tris ≈ 11k; fine at 60fps in 1440×900.

Cursor affordance details, hover states on text buttons (letter-spacing shift + color to #cfe0f5), focus ring for keyboard.

Accessibility/robustness: reduced motion? If prefers-reduced-motion, cut camera drift and slow amplitudes by half; caption timings unchanged. Nice detail. Also handle window resize (fixed 1440×900 but responsive anyway).

Also mention "every visible text English" — ensure. Copy list final:

Overlay copy:
- Veil: "the lake is still"
- Title: "Still Water" ; subtitle: "A LAKESIDE AT MOONRISE"
- Hints (bottom-left): "Drag to look around", "Click the water for ripples", "Click the lantern on the post", each with a thin bullet? Use 3 lines separated by hairline dots. Keep as separate lines, left aligned at 56px from left, bottom 48px, line-height 20px.
- Readout (bottom-right):
  "LAKE VELEN · NORTH SHORE"
  "WIND  0.6 KT"
  "AIR  11°C"
  "MOON  WAXING GIBBOUS 82%"
  then sound toggle button: "SOUND OFF".
- Captions: A/B/C as above. Also caption on lantern lit? e.g., when lantern lit show a small line near it? Avoid text; keep visual. Maybe when lantern is lit, hint's third line changes to "Click the lantern again to put it out." Good dynamic detail.

Check the requirement list from user: night sky ✓ (dome + stars), moon ✓ (disc, halo, craters, wisp), reflections on water ✓ (Reflector + glitter + ripples), plants along shore ✓ (reeds clusters, cattails, lily pads, distant grass band), composition/details free ✓, interaction ✓ (drag look, wheel dolly, click water ripples, lantern toggle, sound toggle, hover ring).

Word count target 800–1500. Let me write it tight but complete with sections and tables. Aim ~1350 words.

Let me be careful about the moon reflection: with a planar Reflector, the moon mesh reflects automatically → gives real glitter column. Good; plus shader specular enhances.

Write now. Include dimensions in world units (1 unit = 1 meter).

Also detail the ripple uniform spec concretely:
uniform vec4 uRipples[8]; // xy = center xz, z = startTime seconds, w = strength(0..1, unused→1)
Ring: r = length(p - c); age = t - start; wave = sin((r - speed*age)*3.2) * exp(-abs(r-speed*age)*1.6) * exp(-age*0.55) * smoothstep... plus discard if age>8 or strength<=0. Amplitude 0.045 m, speed 2.4 m/s → radius ~19m after 8s; decay makes it invisible by then. Good.

Star shader: attribute size, phase; twinkle sin(t*rate+phase) modulating alpha between 0.35 and 1.0; sizes 0.6–2.2 px (pointsize with attenuation off since far dome radius 480). Milky Way band: procedural CanvasTexture 512×256 soft noise streak, mapped on the dome as second additive layer? Simpler: bake faint band into the dome's fragment shader using a cheap value-noise along a rotated axis — but no external textures needed; code-generated is fine. I'll say: Milky Way = additive canvas texture (512×256) drawn procedurally with soft noise blobs, applied to a partial sphere segment tilted 60° crossing upper right of the sky opposite-ish? Keep it in upper-right so moon left has clear contrast.

Ok write.

Section order: Concept; Mood & Palette; Typography; Scene composition (camera + objects); Sky; Moon; Water; Shore & plants; Jetty/lantern/boat/mist/fireflies; Overlay layout & copy; Interaction map; Timeline table; Finishing details; Requirement check.

Be concrete with sizes and positions. Let's write ~1400 words.