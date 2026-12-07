# LLM 创造力测试：题目

6 个主题，每个主题分三档：

- **T1 精确约束**：用 8 条编号要求规定内容、结构和交互，看模型在框架内的执行力和巧思。
- **T2 主题 + 风格**：给出主题、情绪和一两条必做项，其余由模型决定。
- **T3 一句话**：只给一句话，看模型自己的想象力。

每次生成都是单轮对话：系统消息用下面的公共前言（18 次完全相同），用户消息是题目本身。题目和页面文字全部用英文，排除语言对结果的影响。本文件的说明文字仍用中文，代码块里的内容才是发给模型的原文。

---

## 公共前言（系统消息）

```
You are a front-end / creative developer with a strong eye for visual design. Complete the design task the user gives you.

Technical requirements:
- Output exactly one complete HTML file inside a single ```html code block. Do not write anything outside the code block.
- Inline all CSS and JS. You may load JS libraries and web fonts from a CDN. Do not reference any external images, video, audio, or 3D model files; create every graphic with CSS, SVG, Canvas, or code.
- If you use Three.js, load it with exactly this import map (do not change the version):
  <script type="importmap">
  {"imports":{"three":"https://cdn.jsdelivr.net/npm/three@0.170.0/build/three.module.js","three/addons/":"https://cdn.jsdelivr.net/npm/three@0.170.0/examples/jsm/"}}
  </script>
- All visible text on the page must be in English.
- If anything on the page unfolds over time, it must fully play out within 5 minutes of the page being opened.
- The page must run as-is in a 1440×900 desktop browser window, with no errors in the console.
```

> 说明：
> - 前言只规定技术条件，不提任何审美要求，所以三档之间唯一的变量是题目本身。
> - Three.js 固定为 0.170.0，避免模型混用不同版本的 API 导致白屏，把“创意差”和“API 记错”分开。
> - “5 分钟内完成”这条是为了让会随时间变化的页面（主要是 F3 会衰老的网页）能在截图时间内看到完整过程。截图脚本另外用 Playwright 的时钟快进兜底。

---

## F1 只在雨天开门的地下书店（品牌落地页）

### T3
```
Design the homepage for an underground bookshop that only opens on rainy days.
```

### T2
```
Design the homepage for "Under the Eaves", a fictional bookshop hidden in the basement of an old building in the old town. It only opens on rainy days.

Mood: damp, quiet, dim warm lamps, the smell of old paper. The moment visitors land on the page they should feel it: it's raining outside, and in here you're safe.

The page must tell visitors two things: whether the shop is open today, and how to find it. Everything else, content and form, is up to you.
```

### T1
```
Design the homepage for "Under the Eaves", a fictional bookshop hidden in the basement of an old building in the old town. It only opens on rainy days.

Requirements:
1. Hero: full-screen rain drawn on a Canvas. The rain gets heavier the lower the mouse is on the screen.
2. The shop name and a tagline (write it yourself) centered in the hero.
3. An "Open today?" card showing either "Today: Rain — Open" or "Today: Clear — Closed", with a toggle that lets visitors switch between rain and clear. Switching changes the whole page: the rain stops, the colors brighten, and "Come back another day" appears next to the shop name.
4. A "Rainy-day picks this week" section with three book cards. Invent the titles and blurbs. Draw each cover with CSS or SVG, each in a clearly different style.
5. Hovering over a book card makes it look like the book is being opened.
6. A "Find us" section with a hand-drawn-style SVG map of the walking route from the subway exit to the basement stairs.
7. When this section scrolls into view, the route draws itself as if traced by a pen.
8. Colors: deep ink blue #1b2430 as the background, warm amber #e8a85a as the accent, off-white body text. Use a serif typeface for headings and a sans-serif for body text.
```

---

## F2 城市的一天（数据新闻 · 滚动叙事）

### T3
```
Make a data-journalism web page about one day in a city.
```

### T2
```
Make a scrollytelling data-journalism feature titled "24 Hours in a City".

Using simulated data for a fictional city called Lanmere, tell how the city changes from the small hours to late night in foot traffic, electricity use, and noise. Make up the data yourself, but keep it plausible, and define it in the code.

Take your cue from the best newspaper data journalism: restrained, clear, with a strong editorial sensibility. Include at least one finding that surprises the reader.
```

### T1
```
Make a scrollytelling data-journalism feature titled "24 Hours in a City", about one day in the fictional city of Lanmere.

Requirements:
1. Define three hourly datasets (hours 0–23, 24 points each) as JS arrays in the code: subway entries (riders), citywide electricity load (MW), and average ambient noise (dB). Values must be plausible, with morning and evening peaks, a smaller midday bump, and late-night lows.
2. Hide one anomaly in the data: a small electricity spike at 3 AM. Devote one chapter of the article to explaining it (invent the reason, e.g. a cold-storage warehouse or a data center).
3. Opening: a headline, a subtitle, a short standfirst, and a 24-hour radial "clock face" chart that draws the three datasets as concentric rings so the day's rhythm is visible at a glance.
4. The body has six chapters for 00:00, 05:00, 08:00, 12:00, 18:00, and 22:00.
5. Layout: text on the left, a main chart pinned (sticky) on the right.
6. As the reader scrolls into each chapter, the main chart highlights that hour and, where it fits the story, switches which metric it shows, with an animated transition.
7. Hovering over a data point shows that hour's exact value.
8. End with a "Methodology" note stating that the data is fictional and defining each metric.
```

---

## F3 一个会衰老的网页（实验性 UI）

### T3
```
Make a web page that ages.
```

### T2
```
Make a web page that "ages": the longer a visitor stays, the older the page gets. Aging could mean fading, rusting, growing moss, peeling, crumbling... the form is up to you.

Design the page's own content too, so that aging means something for this particular page rather than being a filter laid on top. The whole aging process should play out within a few minutes.
```

### T1
```
Make a web page that "ages" over 3 minutes.

Requirements:
1. The page is a 1990s-style personal homepage called "Ada's Balcony Garden", with: a title bar, a short self-introduction, a CSS/SVG drawing of the balcony plants, a "Blooming this month" list, a hit counter, and a guestbook with a few made-up entries.
2. At 0:00 it looks brand new: bright colors, crisp text. By 0:45 it has faded and yellowed, with a paper or old-CRT texture showing through.
3. By 1:30, moss and vines drawn with Canvas or SVG have grown out from the page corners and crept along the edges of the elements.
4. By 2:15, individual characters of text work loose and fall, piling up at the bottom of the page.
5. By 3:00 the page is a ruin: the layout tilts and elements slip out of place, leaving fragments. Finally, a new line of small text fades in at the center of the page (write it yourself; it should echo the page's theme).
6. Every stage blends smoothly into the next; nothing changes abruptly.
7. Wherever the mouse passes, it briefly "wipes" a small patch back to its brand-new look, which ages again after a few seconds.
8. The bottom-right corner shows "This page is X years old", where one real second equals one year.
```

---

## D1 月夜湖畔（自然环境）

### T3
```
Use Three.js to make a 3D scene of a lakeside on a moonlit night.
```

### T2
```
Use Three.js to make a 3D scene of a lakeside on a moonlit night: still, cool, a little lonely. Night sky, moon, reflections on the water, plants along the shore... the composition and details are up to you.

Visitors should be able to interact with the scene in some way.
```

### T1
```
Use Three.js to make a 3D scene of a lakeside on a moonlit night.

Requirements:
1. Night sky: a full moon in the upper left, and at least 1,000 stars that twinkle gently.
2. Lake: fills the lower half of the view, with fine ripples and a long, shimmering path of moonlight reflected beneath the moon. Use a custom shader or the Water addon from three/addons.
3. Distant hills: 2–3 layers of silhouetted hills, separated in depth with Fog.
4. Shore: at least 200 reeds rendered with InstancedMesh, swaying in the wind.
5. Fireflies: at least 50 small warm yellow-green lights drifting slowly among the reeds.
6. Camera: starts low near the shoreline, looking toward the moon. Use OrbitControls, limited so the camera can never go below the water surface.
7. Clicking on the lake sends a ring of ripples spreading outward from the click point.
8. Use UnrealBloomPass to give the moon and fireflies a soft glow. Overall palette: deep blue-violet, cold white moonlight, warm fireflies.
```

---

## D2 桌上的微缩工作室（建筑 / 微缩世界）

### T3
```
Use Three.js to make a miniature studio sitting on a desk.
```

### T2
```
Use Three.js to make a "miniature studio on a desk": a small room cut open like a dollhouse cross-section, containing the workspace of some kind of creative person. You decide what they do.

Use an isometric or near-isometric view. The richer the details the better; it should make people want to lean in for a closer look. Visitors can rotate the view, and there is at least one thing in the scene they can interact with.
```

### T1
```
Use Three.js to make a "miniature studio on a desk": an illustrator's attic studio, shown as a cutaway room. Build everything from geometry in code; do not load external models. Beyond the items below, add any other props you like.

Requirements:
1. Structure: only the floor and two walls remain (the other two walls and the ceiling are cut away), sitting on a thick wooden base.
2. A tilted drawing desk with a desk lamp.
3. A bookshelf holding at least 30 books of varied heights and colors.
4. A cat curled up asleep (a combination of simple shapes is fine).
5. A window, with the color of the sky visible outside.
6. Lighting: sunlight coming through the window plus the warm light of the desk lamp, with shadows enabled.
7. Camera: an OrthographicCamera with an isometric view. Use OrbitControls limited to horizontal rotation and zoom.
8. Clicking the desk lamp toggles between day and night. At night the sky outside the window darkens and the desk lamp becomes the main light source.
```

---

## D3 点击生长的树（可交互装置）

### T3
```
Use Three.js to make a scene where clicking the ground makes a tree grow there.
```

### T2
```
Use Three.js to make an interactive scene: an empty patch of ground where a tree grows wherever you click.

The trees must be procedurally generated so no two are alike, and the growing process must be visible. The scene can switch between seasons, and the season affects both the trees and the environment. The overall style is up to you.
```

### T1
```
Use Three.js to make an interactive scene where visitors plant trees by clicking on a floating island of grass.

Requirements:
1. Ground: a circular floating island of grass about 20 units across, with irregular soil and rock underneath.
2. Clicking the grass grows a tree at the click point.
3. Trees are built by recursive branching or an L-system, with randomized parameters (branch angle, 4–6 levels of branching, how quickly branches thin out) so every tree is different.
4. Growth takes 3–5 seconds and is staged: first the trunk, then each level of branches extends in turn, and finally the leaves appear.
5. At most 30 trees. When a 31st is planted, the oldest tree withers first and then disappears. The scene must stay smooth with 30 trees.
6. Four buttons at the bottom of the screen: Spring / Summer / Autumn / Winter. Switching seasons blends over 2 seconds: fresh green leaves with a few pink blossoms in spring, dense dark green in summer, orange-red-yellow in autumn, bare branches in winter. The lighting's color temperature shifts with the season.
7. In autumn, leaves drift down and pile up on the ground. In winter, snow settles on the branches, the ground turns white, and snow falls.
8. Low-poly style with flat shading, and all branches and leaves sway gently in the wind.
```
