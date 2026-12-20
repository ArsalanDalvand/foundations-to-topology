---
uid: MK-V0X4BS
kind: visual_lab
subtype: geogebra_2d
slug: supremum-and-nth-root-visual-lab
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:7009f0aa5757"
translators:
  - "process:ai-translator/2.0"
title_fa: آزمایشگاه بصری سوپریمم و وجود ریشهٔ nام
title_en: Supremum and nth-Root Binomial Margin Visual Lab
aliases:
  - آزمایشگاه اپسیلونی سوپریمم
  - آزمایشگاه بصری ریشه nام
slogan_fa: نمایش هندسی مشخصهٔ اپسیلونی سوپریمم روی $\{2 - 1/n\}$ و حاشیهٔ دوجمله‌ای $y + h$ در برهان قضیهٔ ۱.۲۱ رودین
slogan_en: Geometric visualization of the epsilon-characterization of sup E and the binomial nudge y + h in Rudin Theorem 1.21
msc_primary: '26A03'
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
ggb_play_button: false
sources:
  - rudin-pma-3e#Sec1.10,1.21:p4-11
  - silvia-companion-1999#Sec1.2-1.3.2:p15-32
  - tao-analysis1-2023#Sec5.5-5.6:p100-108
authors:
  - human:arsalan-dalvand
created: '2026-12-06T01:20:00Z'
updated: '2026-12-06T01:20:00Z'
rel_visualizes:
  - ordered-set-and-least-upper-bound-property
  - theorem-existence-of-nth-roots
  - proof-existence-of-nth-roots
rel_requires:
  - ordered-set-and-least-upper-bound-property
  - theorem-existence-of-nth-roots
tags:
  - سوپریمم
  - کوچک‌ترین_کران_بالا
  - ریشه_nام
  - تمامیت
  - آزمایشگاه_بصری
  - جئوجبرا
---

:::abstract[هدف آزمایشگاه و چرخهٔ پیش‌بینی، مشاهده و تبیین]
خاصیت کوچک‌ترین کران بالا ([[ordered-set-and-least-upper-bound-property|مجموعهٔ مرتب و خاصیت کوچک‌ترین کران بالا]]) چگونه یک مجموعهٔ کران‌دار از بالا را به عدد حقیقی دقیقی مانند $\sqrt{2}$ تبدیل می‌کند ([[theorem-existence-of-nth-roots|قضیهٔ وجود ریشهٔ nام]])؟ این آزمایشگاه دو نما را کنار هم می‌نهد: مشخصهٔ اپسیلونی $\sup E$ روی $E = \{2 - 1/m : m \in \mathbb{N}\}$، و گام دوجمله‌ای صریح $y + h$ از [[proof-existence-of-nth-roots|برهان وجود ریشهٔ nام]] که نشان می‌دهد $y^2 < 2$ همواره جایی برای پیش بردن $y$ درون $E$ باقی می‌گذارد.
:::

---

## ۱. پیش‌بینی

:::question[پیش از دست زدن به کنترل‌ها پیش‌بینی کنید]
1. برای $E = \{2 - 1/m : m \in \mathbb{N}\}$ با $\sup E = 2$، اگر رواداری را به $\varepsilon = 0.15$ کاهش دهید، $m$ دست‌کم چقدر باید باشد تا $2 - 1/m$ وارد پنجرهٔ $(2 - \varepsilon, 2)$ شود؟
2. برای $x = 2$ و $n = 2$، مقدار $y = 1.35$ (با $y^2 = 1.8225 < 2$) و گام صریح رودین $h = \frac{2 - y^2}{2(y + 1)}$ را در نظر بگیرید. پیش‌بینی کنید آیا $(y + h)^2$ از $2$ رد می‌شود یا همچنان اکیداً کمتر از $2$ می‌ماند؟
:::

---

## ۲. مشاهده

::::split{ratio="45:55" sticky="left"}
:::pane
با `mode` میان دو نما جابه‌جا شوید و `eps` (در حالت ۱) یا `y` (در حالت ۲) را تغییر دهید:

1. با :param[حالت ۱: $\sup E$ با $\varepsilon = 0.40$]{lab="supremum-nth-root-lab" set="mode=1,eps=0.4"} آغاز کنید — پنجرهٔ کهربایی $(2 - \varepsilon, 2)$ نقطهٔ شاهد سبز $2 - 1/m_0 \in E$ را اکیداً بالای $2 - \varepsilon$ شکار می‌کند.
2. پنجره را به :param[حالت ۱: $\varepsilon = 0.15$]{lab="supremum-nth-root-lab" set="mode=1,eps=0.15"} تنگ‌تر کنید — نقطهٔ شاهد به‌طور خودکار در امتداد $E$ به سوی $2$ پیش می‌رود و نشان می‌دهد هیچ $\gamma < 2$ نمی‌تواند کران بالا بماند.
3. به :param[حالت ۲: گام از $y = 1.00$]{lab="supremum-nth-root-lab" set="mode=2,y0=1.0"} بروید — روی منحنی $t \mapsto t^2$، پاره‌خط قرمز عمودی شکاف $(y^2, 2)$ و پاره‌خط سبز افقی گام $h = \frac{2 - y^2}{2(y + 1)}$ را نشان می‌دهد؛ نقطهٔ سبز $(y + h, (y + h)^2)$ اکیداً زیر خط هدف $2$ فرود می‌آید.
4. مقدار را به :param[حالت ۲: $y = 1.35$ (نزدیک $\sqrt{2}$)]{lab="supremum-nth-root-lab" set="mode=2,y0=1.35"} برسانید — گام $h$ متناسب با شکاف باقیماندهٔ $2 - y^2$ کوچک می‌شود، اما همچنان $(y + h)^2 < 2$ برقرار می‌ماند و فرض $y^2 < 2$ را برای $y = \sup E$ رد می‌کند.
:::

:::pane
```mathplot
id: supremum-nth-root-lab
width: 800
height: 480
bounds:
- -0.22
- 2.32
- -0.32
- 2.75
equalAxes: false
showAxes: true
showGrid: true
posterState:
  mode: 2
  y0: 1.0
  eps: 0.4
pdfStates:
- label: 'سوپریمم $E$ ($\varepsilon = 0.20$)'
  set:
    mode: 1
    eps: 0.2
- label: 'گام $y + h$ در $y = 1.0$'
  set:
    mode: 2
    y0: 1.0
regions:
- x1: 2 - eps
  x2: 2
  y1: -0.15
  y2: 1.95
  color: '#f59e0b'
  opacity: 0.14
  stroke: '#d97706'
  dashed: true
  visibleWhen: mode == 1
plots:
- expr: x*x
  domain:
  - 0
  - 1.62
  color: '#2563eb'
  strokeWidth: 3
  visibleWhen: mode == 2
segments:
- x1: 2
  y1: -0.15
  x2: 2
  y2: 1.95
  color: '#2563eb'
  strokeWidth: 2.6
  visibleWhen: mode == 1
- x1: 0
  y1: 0
  x2: 2.22
  y2: 0
  color: '#475569'
  strokeWidth: 2.2
  visibleWhen: mode == 1
- x1: 2 - eps
  y1: 0.85
  x2: 2
  y2: 0.85
  color: '#d97706'
  strokeWidth: 5
  visibleWhen: mode == 1
- x1: 2 - eps
  y1: -0.15
  x2: 2 - eps
  y2: 1.95
  color: '#d97706'
  dashed: true
  strokeWidth: 2
  visibleWhen: mode == 1
- x1: 2 - 1/(floor(1/eps)+1)
  y1: 0
  x2: 2 - 1/(floor(1/eps)+1)
  y2: 0.85
  color: '#059669'
  dashed: true
  strokeWidth: 2
  visibleWhen: mode == 1
- x1: 0
  y1: 2
  x2: 2.22
  y2: 2
  color: '#dc2626'
  dashed: true
  strokeWidth: 2.2
  visibleWhen: mode == 2
- x1: 0
  y1: y0*y0
  x2: 0
  y2: 2
  color: '#dc2626'
  strokeWidth: 5
  visibleWhen: mode == 2
- x1: y0
  y1: 0
  x2: y0 + (2-y0*y0)/(2*(y0+1))
  y2: 0
  color: '#059669'
  strokeWidth: 5
  visibleWhen: mode == 2
- x1: y0
  y1: 0
  x2: y0
  y2: y0*y0
  color: '#94a3b8'
  dashed: true
  strokeWidth: 1.8
  visibleWhen: mode == 2
- x1: y0 + (2-y0*y0)/(2*(y0+1))
  y1: 0
  x2: y0 + (2-y0*y0)/(2*(y0+1))
  y2: (y0+(2-y0*y0)/(2*(y0+1)))^2
  color: '#059669'
  dashed: true
  strokeWidth: 1.8
  visibleWhen: mode == 2
- x1: y0
  y1: y0*y0
  x2: y0 + (2-y0*y0)/(2*(y0+1))
  y2: 2
  color: '#d97706'
  dashed: true
  strokeWidth: 2
  visibleWhen: mode == 2
repeat:
- var: m
  from: 1
  to: 24
  step: 1
  maxCount: 24
  visibleWhen: mode == 1
  points:
  - x: 2 - 1/m
    y: 0
    color: '#334155'
    r: 3.2
points:
- x: 2
  y: 0
  color: '#2563eb'
  r: 6.5
  visibleWhen: mode == 1
- x: 2 - 1/(floor(1/eps)+1)
  y: 0
  color: '#059669'
  r: 7
  visibleWhen: mode == 1
- x: 2 - eps
  y: 0.85
  color: '#d97706'
  r: 6.5
  visibleWhen: mode == 1
- x: y0
  y: y0*y0
  color: '#d97706'
  r: 7
  draggable:
    xVar: y0
    clampX:
    - 0.5
    - 1.4
    snap: 0.05
  visibleWhen: mode == 2
- x: y0 + (2-y0*y0)/(2*(y0+1))
  y: (y0+(2-y0*y0)/(2*(y0+1)))^2
  color: '#059669'
  r: 6.5
  visibleWhen: mode == 2
- x: sqrt(2)
  y: 2
  color: '#7c3aed'
  r: 5.5
  visibleWhen: mode == 2
labels:
- x: 0.65
  y: 2.25
  text: '$E = \{2 - 1/m : m \in \mathbb{N}\}$'
  color: '#1e293b'
  bg: true
  fontSize: 14
  visibleWhen: mode == 1
- x: 1.98
  y: 2.25
  text: '$\sup E = 2$'
  color: '#1d4ed8'
  bg: true
  fontSize: 14
  visibleWhen: mode == 1
- x: 2 - eps
  y: 1.55
  text: '$2 - \varepsilon$'
  color: '#b45309'
  align: right
  dx: -8
  bg: true
  fontSize: 13
  visibleWhen: mode == 1
- x: 2 - 1/(floor(1/eps)+1)
  y: 0.35
  text: '$w$'
  color: '#047857'
  dx: 10
  bg: true
  fontSize: 13
  visibleWhen: mode == 1
- x: 0.85
  y: 2.48
  text: '$h = \frac{2 - y^2}{2(y + 1)} \implies (y+h)^2 < 2$'
  color: '#0f172a'
  bg: true
  fontSize: 13.5
  visibleWhen: mode == 2
- x: 1.88
  y: 2.38
  text: '$f(t) = t^2$'
  color: '#1d4ed8'
  bg: true
  fontSize: 13
  visibleWhen: mode == 2
- x: sqrt(2)
  y: 2.18
  text: '$(\sqrt{2}, 2)$'
  color: '#6d28d9'
  bg: true
  fontSize: 12.5
  visibleWhen: mode == 2
- x: y0
  y: y0*y0
  text: '$(y, y^2)$'
  color: '#b45309'
  align: right
  dx: -12
  dy: 4
  bg: true
  fontSize: 12.5
  visibleWhen: mode == 2
- x: y0 + (2-y0*y0)/(2*(y0+1))
  y: (y0+(2-y0*y0)/(2*(y0+1)))^2
  text: '$y+h$'
  color: '#047857'
  align: left
  dx: 12
  dy: 6
  bg: true
  fontSize: 12.5
  visibleWhen: mode == 2
summary: 'نمایش تعاملی مشخصهٔ اپسیلونی سوپریمم روی {2 - 1/m} و گام دوجمله‌ای y + h در قضیهٔ ۱.۲۱ رودین'
watch:
- mode
- eps
- y0
controls:
- name: mode
  type: segmented
  label: نمای آزمایشگاه
  default: 1
  options:
  - value: 1
    label: '۱: سوپریمم $E$'
  - value: 2
    label: '۲: گام $y + h$ رودین'
- name: eps
  type: slider
  label: 'رواداری $\varepsilon$'
  min: 0.05
  max: 0.8
  step: 0.05
  default: 0.4
  visibleWhen: mode == 1
- name: y0
  type: slider
  label: 'مقدار $y < \sqrt{2}$'
  min: 0.5
  max: 1.4
  step: 0.05
  default: 1.0
  visibleWhen: mode == 2
readouts:
- label: رواداری
  vars:
  - eps
  visibleWhen: mode == 1
  formula: '\varepsilon = {eps:.2f}'
  accent: '#d97706'
- label: 'شاهد اپسیلونی $m_0$'
  vars:
  - eps
  visibleWhen: mode == 1
  formula: 'm_0 = {floor(1/eps)+1:d} \implies 2 - \frac{1}{m_0} = {2 - 1/(floor(1/eps)+1):.3f}'
  accent: '#059669'
- label: 'مقدار کنونی $y$'
  vars:
  - y0
  visibleWhen: mode == 2
  formula: 'y = {y0:.2f},\; y^2 = {y0*y0:.3f}'
  accent: '#d97706'
- label: 'گام دوجمله‌ای $h$'
  vars:
  - y0
  visibleWhen: mode == 2
  formula: 'h = {(2-y0*y0)/(2*(y0+1)):.3f},\; (y+h)^2 = {(y0+(2-y0*y0)/(2*(y0+1)))^2:.3f} < 2'
  accent: '#059669'
presets:
- id: wide-eps
  label: 'پنجرهٔ باز ($\varepsilon=0.40$)'
  set:
    mode: 1
    eps: 0.4
  note: 'پنجرهٔ $(1.60, 2)$ به‌آسانی نقطهٔ شاهد سبز را در $E$ شکار می‌کند.'
- id: tight-eps
  label: 'پنجرهٔ تنگ ($\varepsilon=0.15$)'
  set:
    mode: 1
    eps: 0.15
  note: 'با کوچک‌شدن $\varepsilon$ نقطهٔ شاهد $2 - 1/m_0$ به $2$ نزدیک‌تر می‌شود.'
- id: nudge-start
  label: 'گام از $y=1.00$'
  set:
    mode: 2
    y0: 1.0
  note: 'وتر خطی به شیب $2(y+1)$ بالای سهمی می‌ماند و $(y + h)^2 < 2$ را تضمین می‌کند.'
- id: nudge-near
  label: 'نزدیک $\sqrt{2}$ ($y=1.35$)'
  set:
    mode: 2
    y0: 1.35
  note: 'گام $h$ متناسب با $2 - y^2$ کوچک می‌شود اما $(y + h)^2 < 2$ برقرار می‌ماند.'
poe:
  prompt: 'برای $\varepsilon = 0.15$ کوچک‌ترین $m_0 \in \mathbb{N}$ چند است تا $2 - 1/m_0 > 2 - \varepsilon$ شود؟'
  type: number
  expected: 7
  tolerance: 0
  revealNote: 'چون $1/0.15 \approx 6.67$، نخستین عدد طبیعی $m_0 = 7$ است ($2 - 1/7 \approx 1.857 > 1.85$).'
missions:
- id: eps-witness-m10
  title: 'شکار شاهد برای $\varepsilon \le 0.10$'
  prompt: 'در حالت ۱ مقدار $\varepsilon$ را به $\le 0.10$ کاهش دهید تا شاهد با $m_0 \ge 11$ جلو برود.'
  check: mode == 1 && eps <= 0.1001
  success: 'درست! هیچ $\gamma < 2$ نمی‌تواند کران بالا بماند زیرا شاهدهای $2 - 1/m$ از هر مرزی می‌گذرند.'
- id: binomial-tight
  title: 'حاشیهٔ نزدیک به $\sqrt{2}$'
  prompt: 'به حالت ۲ بروید و $y$ را طوری برگزینید که شکاف $2 - y^2 < 0.20$ شود.'
  check: mode == 2 && (2 - y0*y0) < 0.20
  success: 'عالی! حتی در آستانهٔ $\sqrt{2}$ نیز کران $(y+h)^2 < 2$ حفظ می‌شود.'
caption: 'حالت ۱: باند اپسیلونی و شاهد درون $E = \{2 - 1/m\}$. حالت ۲: حاشیهٔ دوجمله‌ای $(y + h)^2 < 2$ و وتر کران‌دار در قضیهٔ ۱.۲۱ رودین.'
explain:
- text: 'نوار کهربایی $(2-\varepsilon, 2)$ همواره شاهد سبز $w = 2 - 1/m_0 \in E$ را شکار می‌کند.'
  color: '#059669'
  style: dot
  tag: حالت ۱
  when: mode == 1
  set:
    mode: 1
    eps: 0.15
- text: 'شکاف قرمز عمودی $(y^2, 2)$ اندازهٔ گام افقی $h = \frac{2 - y^2}{2(y + 1)} < 1$ را تعیین می‌کند.'
  color: '#dc2626'
  style: line
  tag: شکاف
  when: mode == 2
  set:
    mode: 2
    y0: 1.0
- text: 'وتر خط‌چین کهربایی به شیب $2(y+1)$ نشان می‌دهد چرا $(y+h)^2$ اکیداً زیر خط $2$ می‌ماند.'
  color: '#d97706'
  style: dashed
  tag: کران خطی
  when: mode == 2
  set:
    mode: 2
    y0: 1.35
```
:::
::::

---

## ۳. تبیین

:::success[تبیین ریاضی]{foldable}
هر دو بخش این آزمایشگاه، تمامیت را به یک حاشیهٔ سازندهٔ صریح ترجمه می‌کنند:
1. **مشخصهٔ اپسیلونی $\sup E$ (حالت ۱):** کران بالای $s$ از مجموعهٔ $E$ برابر $\sup E$ است اگر و تنها اگر برای هر $\varepsilon > 0$ عضوی $e \in E$ با $s - \varepsilon < e \le s$ یافت شود. برای $E = \{2 - 1/m : m \in \mathbb{N}\}$ و $s = 2$، انتخاب $m_0 = \lfloor 1/\varepsilon \rfloor + 1$ نامساوی $1/m_0 < \varepsilon$ را برقرار می‌کند و $2 - 1/m_0$ را درون $(2 - \varepsilon, 2)$ می‌نشاند.
2. **حاشیهٔ دوجمله‌ای در قضیهٔ ۱.۲۱ رودین (حالت ۲):** برای $E = \{t > 0 : t^n < x\}$ و $y = \sup E$، فرض کنید $y^n < x$. انتخاب $0 < h < 1$ با ضابطهٔ
   $$
   h = \frac{x - y^n}{n(y + 1)^{n-1}}
   $$
   شرط $y + h < y + 1$ را برقرار می‌سازد و با کران تلسکوپی $b^n - a^n < (b - a)n b^{n-1}$ داریم:
   $$
   (y + h)^n - y^n < h n (y + h)^{n-1} < h n (y + 1)^{n-1} = x - y^n.
   $$
   پس $(y + h)^n < x$ است و $y + h \in E$ اکیداً بزرگ‌تر از $y = \sup E$ می‌شود که تناقض است ([[proof-existence-of-nth-roots|برهان وجود ریشهٔ nام]]).
:::
