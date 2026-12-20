---
uid: MK-XFANM1
kind: visual_lab
subtype: geogebra_2d
slug: lp-unit-balls-visual-lab
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:d63da3529eb6"
translators:
  - "process:ai-translator/2.0"
title_fa: آزمایشگاه بصری گوی‌های واحد متریک‌های lp
title_en: lp Unit Balls Visual Lab
aliases:
  - آزمایشگاه بصری گوی‌های واحد
slogan_fa: مقایسهٔ هندسی گوی‌های واحد در صفحه برای مقادیر مختلف p از یک تا بی‌نهایت
slogan_en: Interactive geometric comparison of unit balls in R^2 across lp metrics
msc_primary: '54E35'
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
  - rudin-pma-3e#Sec2.15-2.18:p30-32
  - alcock-think-analysis#Sec2.9:p24-27
  - silvia-companion-1999#Remark3.2.3:p78
authors:
  - human:arsalan-dalvand
created: '2026-12-03T23:03:30Z'
updated: '2026-12-06T12:00:00Z'
rel_visualizes:
  - metric-spaces-and-standard-examples
rel_requires:
  - metric-spaces-and-standard-examples
tags:
  - فضای_متری
  - متریک_lp
  - گوی_واحد
  - آزمایشگاه_بصری
  - جئوجبرا
---

:::abstract[هدف آزمایشگاه و چرخهٔ پیش‌بینی، مشاهده و تبیین]
*آزمایشگاه هندسی تکمیلی همراه با [[metric-spaces-and-standard-examples|فضای متری و مثال‌های استاندارد]].* روی همان مجموعهٔ $\mathbb{R}^2$، تغییر متریک شکل **گوی واحد** $B_d(\mathbf{0}, 1) = \{\mathbf{x} \in \mathbb{R}^2 : d(\mathbf{x}, \mathbf{0}) < 1\}$ را دگرگون می‌کند. با جابه‌جایی میان $d_1$، $d_2$ و $d_\infty$ می‌بینید که لوزی، قرص و مربع چگونه درون هم می‌نشینند و محدب می‌مانند.

**به زبان ساده:** تغییر شیوهٔ سنجش فاصله، معنای «یک قدم فاصله تا مبدأ» را عوض می‌کند و دایره را به لوزیِ چرخیده یا مربع تبدیل می‌کند.:sidenote[الکوک (۲۰۱۴، بخش ۲.۹، ص ۲۴ تا ۲۷) یادآور می‌شود که یک شکل تنها حالتی خاص را نشان می‌دهد، حال آنکه نامساوی‌ها درستی رابطه را برای کل صفحه اثبات می‌کنند.]
:::

---

## ۱. پیش‌بینی

:::question[پیش از دست زدن به کنترل‌ها پیش‌بینی کنید]
دو نقطهٔ آزمون $P = (0.7, 0.7)$ و $Q = (0.8, 0.8)$ را در $\mathbb{R}^2$ در نظر بگیرید. بی‌آنکه روی کاغذ محاسبه کنید، پیش‌بینی کنید کدام‌یک از سه گوی واحد — لوزیِ $d_1$، قرص اقلیدسیِ $d_2$ و مربعِ $d_\infty$ — نقطهٔ $P$ را در بر می‌گیرند و کدام‌یک $Q$ را شامل می‌شوند.
:::

---

## ۲. مشاهده

::::split{ratio="45:55" sticky="left"}
:::pane
انتخابگر متریک `m` را میان سه متریک استاندارد روی $\mathbb{R}^2$ جابه‌جا کنید و گوی واحد رنگ‌شده را در برابر خطوط تودرتوی مرجع ببینید:

1. :param[متریک تاکسی $\ell^1$]{lab="lp-unit-balls-lab" set="m=1"} را برگزینید — ببینید که لوزی $|x| + |y| < 1$ هر دو نقطهٔ $P$ و $Q$ را بیرون می‌گذارد.
2. :param[متریک اقلیدسی $\ell^2$]{lab="lp-unit-balls-lab" set="m=2"} را برگزینید — ببینید که قرص $\sqrt{x^2 + y^2} < 1$ نقطهٔ $P$ را در بر می‌گیرد ($d_2(P, \mathbf{0}) = \sqrt{0.98} < 1$) اما $Q$ را بیرون می‌گذارد.
3. :param[متریک سوپریمم $\ell^\infty$]{lab="lp-unit-balls-lab" set="m=3"} را برگزینید — ببینید که مربع $\max(|x|, |y|) < 1$ هر دو نقطهٔ $P$ و $Q$ را در بر می‌گیرد.
:::

:::pane
```mathplot
id: lp-unit-balls-lab
width: 800
height: 480
bounds:
- -1.85
- 2.35
- -1.26
- 1.26
equalAxes: true
showAxes: true
showGrid: true
posterState:
  m: 2
  showEquiv: 1
pdfStates:
- label: 'گوی $\ell^2$ ($P \in B_2, Q \notin B_2$)'
  set:
    m: 2
    showEquiv: 0
- label: 'هم‌ارزی هنج‌ها ($B_\infty$ محاط)'
  set:
    m: 2
    showEquiv: 1
regions:
- polygon:
  - - 1
    - 0
  - - 0
    - 1
  - - -1
    - 0
  - - 0
    - -1
  color: '#d97706'
  opacity: 0.3
  stroke: '#d97706'
  strokeWidth: 3
  visibleWhen: m == 1
- polygon:
  - - 1
    - 1
  - - -1
    - 1
  - - -1
    - -1
  - - 1
    - -1
  color: '#059669'
  opacity: 0.22
  stroke: '#059669'
  strokeWidth: 3
  visibleWhen: m == 3
- polygon:
  - - 1
    - 0
  - - 0
    - 1
  - - -1
    - 0
  - - 0
    - -1
  color: '#0f766e'
  opacity: 0.08
  stroke: '#0f766e'
  strokeWidth: 2.4
  dashed: true
  visibleWhen: showEquiv == 1 && m == 3
- polygon:
  - - 0.7071
    - 0.7071
  - - -0.7071
    - 0.7071
  - - -0.7071
    - -0.7071
  - - 0.7071
    - -0.7071
  color: '#0f766e'
  opacity: 0.08
  stroke: '#0f766e'
  strokeWidth: 2.4
  dashed: true
  visibleWhen: showEquiv == 1 && m == 2
- polygon:
  - - 1
    - 0
  - - 0
    - 1
  - - -1
    - 0
  - - 0
    - -1
  color: '#94a3b8'
  opacity: 0
  stroke: '#94a3b8'
  strokeWidth: 1.4
- polygon:
  - - 1
    - 1
  - - -1
    - 1
  - - -1
    - -1
  - - 1
    - -1
  color: '#94a3b8'
  opacity: 0
  stroke: '#94a3b8'
  strokeWidth: 1.4
plots:
- xExpr: cos(t)
  yExpr: sin(t)
  tMin: 0
  tMax: 6.283185
  steps: 180
  closed: true
  color: '#94a3b8'
  strokeWidth: 1.4
- xExpr: cos(t)
  yExpr: sin(t)
  tMin: 0
  tMax: 6.283185
  steps: 180
  closed: true
  color: '#2563eb'
  strokeWidth: 3
  fill: '#2563eb'
  fillOpacity: 0.24
  visibleWhen: m == 2
- xExpr: 0.7071*cos(t)
  yExpr: 0.7071*sin(t)
  tMin: 0
  tMax: 6.283185
  steps: 180
  closed: true
  color: '#0f766e'
  strokeWidth: 2.4
  dashed: true
  fill: '#0f766e'
  fillOpacity: 0.08
  visibleWhen: showEquiv == 1 && m == 1
segments:
- x1: 0.7
  y1: 0.7
  x2: 1.15
  y2: 0.56
  color: '#dc2626'
  dashed: true
  strokeWidth: 1.6
- x1: 0.8
  y1: 0.8
  x2: 1.15
  y2: 0.88
  color: '#7c3aed'
  dashed: true
  strokeWidth: 1.6
points:
- x: 0.7
  y: 0.7
  color: '#dc2626'
  r: 6.5
- x: 0.8
  y: 0.8
  color: '#7c3aed'
  r: 6.5
labels:
- x: -0.48
  y: 0.52
  text: '$B_1$'
  color: '#b45309'
  bg: true
  fontSize: 13.5
- x: -0.88
  y: 0.78
  text: '$B_2$'
  color: '#1d4ed8'
  bg: true
  fontSize: 13.5
- x: -1.24
  y: 1.05
  text: '$B_\infty$'
  color: '#047857'
  bg: true
  fontSize: 13.5
- x: 1.18
  y: 0.56
  text: '$P(0.7, 0.7)$'
  color: '#b91c1c'
  align: left
  bg: true
  fontSize: 12.5
- x: 1.18
  y: 0.88
  text: '$Q(0.8, 0.8)$'
  color: '#6d28d9'
  align: left
  bg: true
  fontSize: 12.5
summary: مقایسهٔ توپولوژیک گوی‌های واحد هم‌مقیاس l1، l2 و l-infinity در R^2 با نمایش هم‌ارزی هنج‌ها
watch:
- m
- showEquiv
controls:
- name: m
  type: segmented
  label: هنج صفحه
  default: 2
  options:
  - value: 1
    label: '$\ell^1$ (لوزی)'
  - value: 2
    label: '$\ell^2$ (دایره)'
  - value: 3
    label: '$\ell^\infty$ (مربع)'
- name: showEquiv
  type: toggle
  label: نمایش گوی محاطی هم‌ارزی توپولوژیک
  default: 0
readouts:
- label: هنج و گوی واحد فعال
  vars:
  - m
  cases:
  - value: 1
    text: 'تاکسی $\ell^1$: $|x|+|y|<1$ (لوزی)'
  - value: 2
    text: 'اقلیدسی $\ell^2$: $\sqrt{x^2+y^2}<1$ (قرص)'
  - value: 3
    text: 'سوپریمم $\ell^\infty$: $\max(|x|,|y|)<1$ (مربع)'
- label: وضعیت نقاط آزمون
  vars:
  - m
  cases:
  - value: 1
    text: '$P=(0.7,0.7) \notin B_1$ و $Q=(0.8,0.8) \notin B_1$'
  - value: 2
    text: '$P \in B_2$ ($\sqrt{0.98}<1$)، اما $Q \notin B_2$'
  - value: 3
    text: 'هر دو نقطهٔ $P$ و $Q$ درون $B_\infty$ هستند'
- label: شمول محاطی (هم‌ارزی)
  vars:
  - m
  - showEquiv
  visibleWhen: showEquiv == 1
  cases:
  - value: 1
    text: '$B_2(0, 1/\sqrt{2}) \subset B_1(0, 1)$'
  - value: 2
    text: '$B_\infty(0, 1/\sqrt{2}) \subset B_2(0, 1)$'
  - value: 3
    text: '$B_1(0, 1) \subset B_\infty(0, 1)$'
presets:
- id: l1
  label: 'گوی واحد $\ell^1$'
  set:
    m: 1
  note: 'لوزی $|x|+|y|<1$ کوچک‌ترین است و هر دو نقطهٔ $P, Q$ را بیرون می‌گذارد.'
- id: l2
  label: 'گوی واحد $\ell^2$'
  set:
    m: 2
  note: 'قرص اقلیدسی نقطهٔ $P=(0.7,0.7)$ را در بر می‌گیرد اما $Q=(0.8,0.8)$ بیرون می‌ماند.'
- id: linf
  label: 'گوی واحد $\ell^\infty$'
  set:
    m: 3
  note: مربع سوپریمم هر دو گوی دیگر را در بر می‌گیرد.
poe:
  prompt: 'کدام گوی واحد نقطهٔ $P = (0.7, 0.7)$ را در بر می‌گیرد اما نقطهٔ $Q = (0.8, 0.8)$ را بیرون می‌گذارد؟'
  type: choice
  expected: l2
  options:
  - value: l1
    label: 'فقط لوزی $\ell^1$'
  - value: l2
    label: 'قرص اقلیدسی $\ell^2$'
  - value: linf
    label: 'مربع سوپریمم $\ell^\infty$'
  revealNote: '$d_2(P, 0) = \sqrt{0.98} \approx 0.99 < 1$ و $d_2(Q, 0) = \sqrt{1.28} \approx 1.13 > 1$.'
missions:
- id: sep-l2
  title: 'تفکیک $P$ از $Q$'
  prompt: 'هنج صفحه را روی $\ell^2$ بگذارید تا دایره دقیقاً از میان $P$ و $Q$ عبور کند.'
  check: m == 2
  success: 'درست! تنها گوی اقلیدسی $P$ را می‌پوشاند و $Q$ را بیرون می‌گذارد.'
- id: equiv-check
  title: شهود هم‌ارزی توپولوژیک
  prompt: کلید «نمایش گوی محاطی هم‌ارزی توپولوژیک» را روشن کنید.
  check: showEquiv == 1
  success: عالی! هر گوی یک گوی مقیاس‌شده از هنج دیگر را در خود جای می‌دهد؛ پس توپولوژی هر سه یکسان است.
caption: 'گوی‌های واحد تودرتو با تناسب دقیق ۱:۱ در $\mathbb{R}^2$: لوزی $d_1$، قرص اقلیدسی $d_2$ و مربع $d_\infty$'
explain:
- text: 'گوی واحد $\ell^1$ (لوزی کهربایی): $|x| + |y| < 1$؛ هر دو نقطهٔ $P$ و $Q$ بیرون آن‌اند.'
  color: '#d97706'
  style: line
  tag: '$\ell^1$'
  when: m == 1
  set:
    m: 1
- text: 'گوی واحد اقلیدسی $\ell^2$ (قرص آبی): $B_1 \subset B_2 \subset B_\infty$ که دقیقاً $P$ را از $Q$ جدا می‌کند.'
  color: '#2563eb'
  style: line
  tag: '$\ell^2$'
  when: m == 2
  set:
    m: 2
- text: 'گوی واحد سوپریمم $\ell^\infty$ (مربع سبز): $\max(|x|, |y|) < 1$ که هر دو نقطهٔ آزمون را می‌پوشاند.'
  color: '#059669'
  style: line
  tag: '$\ell^\infty$'
  when: m == 3
  set:
    m: 3
- text: خط‌چین فیروزه‌ای گوی مقیاس‌شدهٔ محاطی را نشان می‌دهد (اثبات هندسی هم‌ارزی هنج‌ها).
  color: '#0f766e'
  style: dashed
  tag: هم‌ارزی
  when: showEquiv == 1
  set:
    m: 2
    showEquiv: 1
```
:::
::::

---

## ۳. تبیین

:::success[تبیین ریاضی]{foldable}
برای هر $\mathbf{x} = (x_1, x_2) \in \mathbb{R}^2$، سه فاصله از مبدأ زنجیرهٔ نامساوی‌های زیر را برآورده می‌کنند:
$$
\begin{aligned}
d_\infty(\mathbf{x}, \mathbf{0}) &\le d_2(\mathbf{x}, \mathbf{0}) \le d_1(\mathbf{x}, \mathbf{0}) \\
&\le \sqrt{2}\,d_2(\mathbf{x}, \mathbf{0}) \le 2\,d_\infty(\mathbf{x}, \mathbf{0}).
\end{aligned}
$$
چون فاصلهٔ کوچک‌تر گوی واحد بزرگ‌تری می‌سازد، شمول‌ها ترتیب معکوس می‌گیرند:
$$
B_{d_1}(\mathbf{0}, 1) \subsetneq B_{d_2}(\mathbf{0}, 1) \subsetneq B_{d_\infty}(\mathbf{0}, 1).
$$
با این همه، هر گوی در یک متریک گویِ مقیاس‌شده‌ای (با ضریب $\frac{1}{2}$ یا $\frac{1}{\sqrt{2}}$) از هر دو متریک دیگر را در بر می‌گیرد.:sidenote[سیلویا (تذکر ۳.۲.۳ و تکلیف ۳.۲.۴، ص ۷۸) دقیقاً همین مربع‌ها و دایره‌های محاطی و محیطی را در صفحهٔ اقلیدسی بررسی می‌کند.] بنابراین $d_1$، $d_2$ و $d_\infty$ دقیقاً همان مجموعه‌های باز یکسان را در $\mathbb{R}^2$ می‌سازند (بنگرید به [[neighborhoods-limit-points-and-open-closed-sets|همسایگی، نقطهٔ حدی و مجموعه‌های باز و بسته]]).
:::

:::tip[جمع‌بندی ۳۰ ثانیه‌ای]
هرچند متریک‌های $d_1$، $d_2$ و $d_\infty$ سه گوی واحد متمایز (لوزی، قرص و مربع) می‌سازند، مقیاس‌گذاری به ضریب $1/2$ آن‌ها را درون هم جای می‌دهد؛ به همین دلیل هر سه متریک توپولوژی یکسانی بر $\mathbb{R}^2$ پدید می‌آورند.
:::
