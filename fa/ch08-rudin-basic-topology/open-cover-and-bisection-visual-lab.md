---
uid: MK-T7TMD9
kind: visual_lab
subtype: geogebra_2d
slug: open-cover-and-bisection-visual-lab
status: canonical
schema_version: 2.0.0
lang: fa
translation_role: translation
translation_status: synced
source_lang: en
source_hash: "sha256:3481e03f188c"
translators:
  - process:ai-translator/2.0
title_fa: آزمایشگاه بصری پوشش باز و دو نیم کردن کانتور–هاینه–بورل
title_en: Open Cover & Bisection Visual Lab (Heine-Borel and Finite Subcovers)
aliases:
  - آزمایشگاه بصری هاینه بورل
  - آزمایشگاه پوشش باز و دو نیم کردن
slogan_fa: مشاهدهٔ تفاوت پوشش باز بدون زیرپوشش متناهی روی $(0, 1)$ با مکانیسم دو نیم کردن پی‌درپی روی بازهٔ فشردهٔ $[0, 1]$
slogan_en: Interactive comparison between an infinite cover of (0, 1) without finite subcover and successive bisection on compact [0, 1]
msc_primary: '54D30'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: apply
bloom_knowledge: conceptual
dok: 2
visual_engine: "mathplot"
ggb_app: geometry
ggb_play_button: true
sources:
  - rudin-pma-3e#Sec2.31-2.41:p36-40
  - alcock-think-analysis#Sec2.9:p24-27
  - silvia-companion-1999#Thm3.3.50:p106-109
authors:
  - human:arsalan-dalvand
created: '2026-12-04T16:30:00Z'
updated: '2026-12-06T11:00:00Z'
rel_visualizes:
  - open-covers-and-compact-sets
  - theorem-k-cells-are-compact
  - theorem-heine-borel
rel_requires:
  - open-covers-and-compact-sets
  - theorem-k-cells-are-compact
tags:
  - آزمایشگاه_بصری
  - جئوجبرا
  - فشردگی
  - هاینه_بورل
---

:::abstract[هدف آزمایشگاه و چرخهٔ پیش‌بینی–مشاهده–توضیح]
چرا هر پوشش باز از بازهٔ $[0, 1]$ زیرپوشش متناهی دارد ([[theorem-k-cells-are-compact]] و [[theorem-heine-borel]])، اما پوشش $\mathcal{U} = \{(1/n, 1) : n \ge 2\}$ برای $(0, 1)$ زیرپوشش متناهی ندارد؟ در این آزمایشگاه دو سازوکار کنار هم مقایسه می‌شوند: فرار نقطه‌ها به سوی شکاف $0$ در $(0, 1)$ و به دام افتادن بازه‌های تودرتوی دو نیم‌شده در $[0, 1]$.
:::

**به زبان ساده:** روی $(0, 1)$، بازه‌های پوشش می‌توانند تا ابد به سوی سرِ غایب $0$ پیش بروند و برای هر برش متناهی $N$ نقطه‌هایی را بیرون بگذارند. روی $[0, 1]$، بستن دو سر بازه این راه فرار را می‌بندد و دو نیم کردن پی‌درپی نقطه‌ای مشترک را درون یک تک‌مجموعهٔ باز گیر می‌اندازد.:sidenote[الکوک (بخش ۲.۹، صص ۲۴ تا ۲۷) هشدار می‌دهد که هر تصویر تنها یک N یا k متناهی را نشان می‌دهد؛ همیشه بپرسید برای هر برش متناهی دلخواه چه رخ می‌دهد.]

---

## ۱. پیش‌بینی

:::question[پیش از تغییر دادن لغزنده‌ها پاسخ دهید]
پوشش باز $G_n = (1/n, 1)$ ($n = 2, 3, \dots$) را روی $(0, 1)$ در نظر بگیرید. اگر تنها $N$ بازهٔ نخست $G_2, \dots, G_N$ را نگه داریم، کدام بخش از $(0, 1)$ بدون پوشش می‌ماند؟ چرا چنین فراری به سوی $0$ روی $[0, 1]$ ناممکن است؟
:::

---

## ۲. مشاهده

::::split{ratio="45:55" sticky="left"}
:::pane
اندیس پوشش $N$ و عمق دو نیم کردن $k$ را با کنترل‌های زیر گام‌به‌گام تغییر دهید:

1. با :param[زیرپوشش $N = 3$]{lab="open-cover-lab" set="N=3"} آغاز کنید — اجتماع $(1/3, 1)$ بخش $(0, 1/3]$ را کاملاً جا می‌گذارد.
2. مقدار را به :param[$N = 10$]{lab="open-cover-lab" set="N=10"} و :param[$N = 25$]{lab="open-cover-lab" set="N=25"} ببرید. بازهٔ سبز پوشیده‌شده به $0$ نزدیک می‌شود، اما نقطهٔ $P = 1/(2N) \in (0, 1)$ بیرون از هر زیرخانوادهٔ متناهی باقی می‌ماند.:sidenote[چون عدد صفر درون قطعهٔ باز نیست، هیچ مجموعهٔ پوشش مجبور نیست آن را در بر بگیرد و دنباله را متوقف کند.]
3. اکنون در ردیف پایین (`k = 0..4`) از :param[دوتکهٔ $k = 1$]{lab="open-cover-lab" set="k=1"} تا :param[دوتکهٔ $k = 4$]{lab="open-cover-lab" set="k=4"} پیش بروید. اگر $[0, 1]$ زیرپوشش متناهی نداشت، در هر گام یک نیمهٔ $[a_k, b_k]$ به طول $2^{-k}$ ناپوشیدنی می‌ماند. نقطهٔ مشترک $p \in [0, 1]$ درون یک مجموعهٔ باز $G_{\alpha_0}$ به شعاع $r$ می‌افتد و با $2^{-k} < r$ کل $[a_k, b_k]$ را در بر می‌گیرد.
:::

:::pane
```mathplot
id: open-cover-lab
width: 800
height: 480
bounds:
- -0.16
- 1.14
- -0.58
- 3.45
equalAxes: false
showAxes: false
showGrid: false
posterState:
  N: 4
  k: 4
pdfStates:
- label: '$N = 3, k = 1$'
  set:
    N: 3
    k: 1
- label: '$N = 25, k = 4$'
  set:
    N: 25
    k: 4
regions:
- x1: 0
  x2: 1/N
  y1: 1.56
  y2: 2.66
  color: '#ef4444'
  opacity: 0.14
  stroke: '#dc2626'
  dashed: true
- x1: 1/N
  x2: 1
  y1: 1.86
  y2: 2.12
  color: '#059669'
  opacity: 0.14
- x1: 0.2533
  x2: 0.4133
  y1: -0.04
  y2: 0.78
  color: '#7c3aed'
  opacity: 0.15
  stroke: '#7c3aed'
  dashed: true
intervals:
- from: 0
  to: 1
  y: 2.52
  color: '#475569'
  openLeft: true
  openRight: true
  strokeWidth: 5
- from: 1/N
  to: 1
  y: 1.99
  color: '#059669'
  openLeft: true
  openRight: true
  strokeWidth: 7.5
- from: 0
  to: 1/N
  y: 1.66
  color: '#dc2626'
  openLeft: true
  openRight: false
  strokeWidth: 6.5
- from: 0
  to: 1
  y: 0.68
  color: '#1e293b'
  strokeWidth: 5.5
- from: 0
  to: 0.5
  y: 0.51
  color: '#93c5fd'
  strokeWidth: 4.5
  visibleWhen: k >= 1
- from: 0.25
  to: 0.5
  y: 0.35
  color: '#93c5fd'
  strokeWidth: 4.5
  visibleWhen: k >= 2
- from: 0.25
  to: 0.375
  y: 0.19
  color: '#93c5fd'
  strokeWidth: 4.5
  visibleWhen: k >= 3
- from: 0.3125
  to: 0.375
  y: 0.03
  color: '#93c5fd'
  strokeWidth: 4.5
  visibleWhen: k >= 4
segments:
- x1: -0.12
  y1: 1.32
  x2: 1.1
  y2: 1.32
  color: '#cbd5e1'
  dashed: true
  strokeWidth: 2
- x1: 1/(2*N)
  y1: 2.52
  x2: 1/(2*N)
  y2: 1.66
  color: '#dc2626'
  dashed: true
  strokeWidth: 2
- x1: 0
  y1: -0.22
  x2: 1
  y2: -0.22
  color: '#475569'
  strokeWidth: 2
repeat:
- var: j
  from: 0
  to: 4
  step: 1
  maxCount: 5
  segments:
  - x1: j/4
    y1: -0.28
    x2: j/4
    y2: -0.16
    color: '#475569'
    strokeWidth: 1.8
points:
- x: 1/(2*N)
  y: 2.52
  color: '#dc2626'
  r: 6.5
- x: 0.3333
  y: 0.68
  color: '#7c3aed'
  r: 6
labels:
- x: -0.11
  y: 3.16
  text: '$(0, 1):\; \mathcal{U} = \{(1/n, 1) : n \ge 2\}$'
  align: left
  color: '#0f172a'
  fontSize: 14
- x: max(0.08, 1/(2*N))
  y: 2.86
  text: '$P = 1/(2N)$'
  color: '#b91c1c'
  bg: true
  fontSize: 13
- x: max(0.54, 1/N + 0.25)
  y: 2.26
  text: '$\bigcup_{n=2}^{N}(1/n,1) = (1/N, 1)$'
  color: '#047857'
  bg: true
  fontSize: 13
- x: min(0.45, 1/N + 0.16)
  y: 1.56
  text: 'gap $(0, 1/N]$'
  color: '#b91c1c'
  bg: true
  fontSize: 12.5
- x: -0.11
  y: 1.08
  text: '$[0, 1]:\; I_0 \supset I_1 \supset \dots \supset I_k$'
  align: left
  color: '#0f172a'
  fontSize: 14
- x: 0.45
  y: 0.9
  text: '$G_{\alpha_0} \ni p$'
  align: left
  color: '#6d28d9'
  bg: true
  fontSize: 13
- x: -0.07
  y: 0.68
  text: '$I_0$'
  color: '#1e293b'
  fontSize: 12.5
- x: -0.07
  y: 0.51
  text: '$I_1$'
  color: '#1d4ed8'
  fontSize: 12.5
  visibleWhen: k >= 1
- x: -0.07
  y: 0.35
  text: '$I_2$'
  color: '#1d4ed8'
  fontSize: 12.5
  visibleWhen: k >= 2
- x: -0.07
  y: 0.19
  text: '$I_3$'
  color: '#1d4ed8'
  fontSize: 12.5
  visibleWhen: k >= 3
- x: -0.07
  y: 0.03
  text: '$I_4$'
  color: '#1d4ed8'
  fontSize: 12.5
  visibleWhen: k >= 4
- x: 0
  y: -0.4
  text: '$0$'
  color: '#475569'
  fontSize: 12
- x: 0.25
  y: -0.4
  text: '$1/4$'
  color: '#475569'
  fontSize: 12
- x: 0.5
  y: -0.4
  text: '$1/2$'
  color: '#475569'
  fontSize: 12
- x: 0.75
  y: -0.4
  text: '$3/4$'
  color: '#475569'
  fontSize: 12
- x: 1
  y: -0.4
  text: '$1$'
  color: '#475569'
  fontSize: 12
summary: مقایسهٔ دوپنلی پوشش باز بدون زیرپوشش متناهی روی (0, 1) با دوتکه‌سازی تودرتوی فشرده روی [0, 1]
watch:
- N
- k
controls:
- name: N
  type: slider
  label: 'اندازهٔ زیرپوشش متناهی $N$'
  min: 2
  max: 30
  step: 1
  default: 4
- name: k
  type: slider
  label: 'عمق دوتکه‌کردن $k$'
  min: 0
  max: 4
  step: 1
  default: 2
  ticks:
  - 0
  - 1
  - 2
  - 3
  - 4
  play: true
  playIntervalMs: 1000
readouts:
- label: 'نقطهٔ جامانده در $(0, 1)$'
  vars:
  - N
  formula: 'P = \frac{1}{{2*N:d}} \approx {1/(2*N):.3f} \notin (\frac{1}{{N:d}}, 1)'
  accent: '#dc2626'
- label: 'طول بازهٔ تودرتوی $I_k$'
  vars:
  - k
  formula: '2^{-{k:d}} = \frac{1}{{2^k:d}} \approx {2^(-k):.4f}'
  accent: '#2563eb'
- label: 'دام افتادن در $G_{\alpha_0}$'
  vars:
  - k
  cases:
  - when: k < 4
    text: 'هنوز بزرگ‌تر از شعاع همسایگی $p$'
  - when: k >= 4
    text: '$I_k \subset G_{\alpha_0}$ — تناقض ✓'
presets:
- id: small-cover
  label: 'زیرپوشش $N=3$'
  set:
    N: 3
    k: 2
  note: 'شکاف قرمز $(0, 1/3]$ بیرون می‌ماند و نقطهٔ $P=1/6$ پوشش ندارد.'
- id: large-cover
  label: 'افزایش به $N=25$'
  set:
    N: 25
    k: 2
  note: 'حتی با $25$ مجموعه هم $P=1/50$ جا می‌ماند!'
- id: deep-bisection
  label: 'دوتکهٔ $k=4$ (به دام افتادن)'
  set:
    N: 10
    k: 4
  note: 'بازهٔ $I_4 = [0.3125, 0.375]$ به‌طور کامل درون نوار بنفش $G_{\alpha_0}$ می‌افتد!'
poe:
  prompt: 'با افزایش $N$ از $3$ به $25$ در پوشش $\{(1/n, 1)\}$، آیا نقطهٔ جاماندهٔ $P=1/(2N)$ از بین می‌رود؟'
  type: choice
  expected: 'no'
  options:
  - value: 'yes'
    label: 'بله، بالاخره کل $(0,1)$ پوشیده می‌شود'
  - value: 'no'
    label: 'خیر، همواره $0 < 1/(2N) < 1/N$ جامانده است'
  revealNote: 'برای هر $N$ متناهی، بخش $(0, 1/N]$ بیرون از اجتماع متناهی می‌ماند.'
missions:
- id: escape-n20
  title: آزمون شکاف غیرقابل‌پرشدن
  prompt: 'مقدار $N$ را به دست‌کم $20$ برسانید تا ببینید شکاف قرمز کوچک می‌شود ولی ناپدید نمی‌شود.'
  check: N >= 20
  success: 'درست! ناپدید نشدن این شکاف دلیل نافشرده‌بودن $(0, 1)$ است.'
- id: shrink-box
  title: 'به دام انداختن $I_4$ درون $G_{\alpha_0}$'
  prompt: 'عمق دوتکه‌کردن $k$ را به $4$ برسانید تا بازهٔ آبی کاملاً درون نوار بنفش قرار گیرد.'
  check: k == 4
  success: عالی! در هاینه–بورل دقیقاً همین کوچک‌شدن طول، وجود زیرپوشش تک‌عضوی را می‌سازد.
caption: 'بالا: اجتماع متناهی $(1/N, 1)$ همیشه شکاف قرمز $(0, 1/N]$ و نقطهٔ $P=1/(2N)$ را رها می‌کند. پایین: بازهٔ تودرتوی $I_k$ درون همسایگی بنفش $G_{\alpha_0} \ni p$ به دام می‌افتد.'
explain:
- text: 'پاره‌خط سبز (بالا): اجتماع متناهی $(1/N, 1)$ که بخش قرمز $(0, 1/N]$ را بی‌سرپوش می‌گذارد.'
  color: '#059669'
  style: line
  tag: پوشش متناهی
- text: 'نقطهٔ قرمز $P = 1/(2N)$ همواره درون $(0, 1)$ و بیرون از هر زیرپوشش متناهی است.'
  color: '#dc2626'
  style: dot
  tag: شاهد فرار
- text: 'بازه‌های آبی تودرتوی $I_0 \supset I_1 \supset \dots \supset I_k$ با طول $2^{-k}$ روی $[0, 1]$.'
  color: '#2563eb'
  style: line
  tag: دوتکه‌سازی
- text: 'نوار بنفش $G_{\alpha_0}$ همسایگی بازی است که نقطهٔ مشترک $p = 1/3$ و سرانجام کل $I_4$ را در بر می‌گیرد.'
  color: '#7c3aed'
  style: square
  tag: دام فشردگی
  set:
    N: 10
    k: 4
```
:::
::::

---

## ۳. تبیین

:::success[تحلیل ریاضی آزمایشگاه]{foldable}
در مجموعهٔ باز $(0, 1)$ نقطهٔ مرزی $0$ حضور ندارد؛ به همین دلیل اشتراک بازه‌های باقی‌مانده برابر $\bigcap_{N=2}^\infty (0, 1/N] = \emptyset$ است و هیچ نقطهٔ دامی درون $(0, 1)$ ساخته نمی‌شود.

اما روی بازهٔ بسته و کران‌دار $[0, 1]$، بنابر [[nested-intervals-and-k-cells|قضیهٔ بازه‌های تودرتو]] اشتراک بازه‌های دو نیم‌شده برابر $\{p\} \subset [0, 1]$ است. نقطهٔ $p$ درون یک مجموعهٔ باز $G_{\alpha_0} \supseteq (p - r, p + r)$ قرار دارد. پس انتخاب $2^{-k} < r$ کل $I_k$ را در $G_{\alpha_0}$ جا می‌دهد و با فرض نبود زیرپوشش متناهی در [[proof-k-cells-are-compact|برهان فشردگی حجره‌ها]] تناقض می‌دهد.:sidenote[دقت کنید که غیبت نقطهٔ صفر در ردیف بالا دقیقاً همان شکست قضیهٔ ۲.۳۸ هنگام بسته نبودن بازه‌هاست.]
:::

:::tip[جمع‌بندی ۳۰ ثانیه‌ای]
هر زیرخانوادهٔ متناهی از $\{(1/n, 1)\}$ بازهٔ $(0, 1/N]$ را بیرون می‌گذارد زیرا $0$ در $(0, 1)$ نیست. بستن بازه به $[0, 1]$ نقطه‌های مرزی را نگه می‌دارد؛ در نتیجه دو نیم کردن پی‌درپی یک نقطهٔ مشترک را در یک مجموعهٔ باز به دام می‌اندازد و فرض پوشش نامتناهیِ بی‌زیرپوشش را نقض می‌کند.
:::
