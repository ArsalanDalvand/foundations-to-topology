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
visual_engine: geogebra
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
```geogebra
id: "lp-unit-balls-lab"
appName: geometry
width: 800
height: 480
language: en
showToolBar: false
showAlgebraInput: false
showResetIcon: true
showZoomButtons: true
preventFocus: true

commands:
  - "m = Slider(1, 3, 1)"
  - "SetValue(m, 2)"
  - "ShowAxes(true)"
  - "ShowGrid(true)"
  - "ref1 = Polygon((1, 0), (0, 1), (-1, 0), (0, -1))"
  - "SetColor(ref1, \"#94a3b8\")"
  - "SetFilling(ref1, 0)"
  - "SetLineThickness(ref1, 2)"
  - "ref2 = Circle((0, 0), 1)"
  - "SetColor(ref2, \"#94a3b8\")"
  - "SetFilling(ref2, 0)"
  - "SetLineThickness(ref2, 2)"
  - "refMax = Polygon((1, 1), (-1, 1), (-1, -1), (1, -1))"
  - "SetColor(refMax, \"#94a3b8\")"
  - "SetFilling(refMax, 0)"
  - "SetLineThickness(refMax, 2)"
  - "ball1 = Polygon((1, 0), (0, 1), (-1, 0), (0, -1))"
  - "SetColor(ball1, \"#d97706\")"
  - "SetFilling(ball1, 0.35)"
  - "SetLineThickness(ball1, 5)"
  - "SetConditionToShowObject(ball1, m == 1)"
  - "ball2 = Circle((0, 0), 1)"
  - "SetColor(ball2, \"#2563eb\")"
  - "SetFilling(ball2, 0.30)"
  - "SetLineThickness(ball2, 5)"
  - "SetConditionToShowObject(ball2, m == 2)"
  - "ballMax = Polygon((1, 1), (-1, 1), (-1, -1), (1, -1))"
  - "SetColor(ballMax, \"#059669\")"
  - "SetFilling(ballMax, 0.25)"
  - "SetLineThickness(ballMax, 5)"
  - "SetConditionToShowObject(ballMax, m == 3)"
  - "P = (0.7, 0.7)"
  - "SetColor(P, \"#dc2626\")"
  - "Q = (0.8, 0.8)"
  - "SetColor(Q, \"#7c3aed\")"
  - "ZoomIn(-1.6, -1.6, 1.6, 1.6)"

# --- LAB-ENHANCED-START ---
bounds: [-1.45, 1.45, -1.45, 1.45]
summary: 'مقایسهٔ توپولوژیک گوی‌های واحد د1 (لوزی)، د2 (قرص اقلیدسی) و دی‌بی‌نهایت (مربع) در R^2'
watch: ["m"]
controls:
  - name: m
    type: segmented
    label: 'هنج صفحه'
    default: 2
    options:
      - { value: 1, label: '$\ell^1$ (لوزی)' }
      - { value: 2, label: '$\ell^2$ (اقلیدسی)' }
      - { value: 3, label: '$\ell^\infty$ (مربع)' }
readouts:
  - label: 'هنج و گوی واحد فعال'
    vars: ["m"]
    cases:
      - { value: 1, text: 'تاکسی $\ell^1$: $|x|+|y|<1$ (لوزی)' }
      - { value: 2, text: 'اقلیدسی $\ell^2$: $\sqrt{x^2+y^2}<1$ (قرص)' }
      - { value: 3, text: 'سوپریمم $\ell^\infty$: $\max(|x|,|y|)<1$ (مربع)' }
  - label: 'وضعیت نقاط آزمون'
    vars: ["m"]
    cases:
      - { value: 1, text: '$P=(0.7,0.7) \notin B_1$ و $Q=(0.8,0.8) \notin B_1$' }
      - { value: 2, text: '$P \in B_2$ ($\sqrt{0.98}<1$)، اما $Q \notin B_2$' }
      - { value: 3, text: 'هر دو نقطهٔ $P$ و $Q$ درون $B_\infty$ هستند' }
presets:
  - id: l1
    label: 'گوی واحد $\ell^1$'
    set: { m: 1 }
    note: 'لوزی $|x|+|y|<1$ کوچک‌ترین است و هر دو نقطهٔ $P, Q$ را بیرون می‌گذارد.'
  - id: l2
    label: 'گوی واحد $\ell^2$'
    set: { m: 2 }
    note: 'قرص اقلیدسی نقطهٔ $P=(0.7,0.7)$ را در بر می‌گیرد اما $Q=(0.8,0.8)$ بیرون می‌ماند.'
  - id: linf
    label: 'گوی واحد $\ell^\infty$'
    set: { m: 3 }
    note: 'مربع سوپریمم هر دو گوی دیگر را در بر می‌گیرد.'
# --- LAB-ENHANCED-END ---
caption: 'گوی‌های واحد تودرتو در صفحهٔ $\mathbb{R}^2$ برای لوزی متریک $d_1$، قرص اقلیدسی $d_2$ و مربع متریک $d_\infty$'
explain:
  - text: 'گوی واحد $\ell^1$ (لوزی کهربایی): $|x| + |y| < 1$؛ کوچک‌ترین گوی که از $P$ و $Q$ نمی‌گذرد.'
    color: '#d97706'
    style: line
    tag: '$\ell^1$'
    when: 'm == 1'
    set: { m: 1 }
  - text: 'گوی واحد اقلیدسی $\ell^2$ (قرص آبی): $B_1(\mathbf{0}, 1) \subset B_2(\mathbf{0}, 1) \subset B_\infty(\mathbf{0}, 1)$.'
    color: '#2563eb'
    style: line
    tag: '$\ell^2$'
    when: 'm == 2'
    set: { m: 2 }
  - text: 'گوی واحد سوپریمم $\ell^\infty$ (مربع سبز): $\max(|x|, |y|) < 1$ که هر دو نقطهٔ آزمون را در بر می‌گیرد.'
    color: '#059669'
    style: line
    tag: '$\ell^\infty$'
    when: 'm == 3'
    set: { m: 3 }
  - text: 'نقطهٔ آزمون $P = (0.7, 0.7)$ (قرمز) درون $B_2$ و $B_\infty$ اما بیرون $B_1$ است؛ نقطهٔ $Q = (0.8, 0.8)$ (بنفش) تنها درون $B_\infty$ جای دارد.'
    color: '#dc2626'
    style: dot
    tag: '$P, Q$'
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
