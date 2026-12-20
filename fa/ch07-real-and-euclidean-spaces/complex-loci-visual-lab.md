---
uid: MK-699GH9
kind: visual_lab
subtype: geogebra_2d
slug: complex-loci-visual-lab
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:16dc5084684e"
translators:
  - "process:ai-translator/2.0"
title_fa: آزمایشگاه بصری مکان‌های هندسی در صفحهٔ مختلط
title_en: Complex Loci Visual Lab (Circles, Bisectors, Ellipses, and Apollonius Circles)
aliases:
  - آزمایشگاه مکان‌های هندسی مختلط
  - آزمایشگاه دایره آپولونیوس
slogan_fa: مشاهدهٔ مکان‌های هندسی $|z - a| = k$، عمودمنصف، بیضی و دایرهٔ آپولونیوس و تبدیل پیوستهٔ دایره به خط در $k = 1$
slogan_en: Interactive complex-plane loci for |z - a| = k, perpendicular bisector, ellipse, and the Apollonius transition at k = 1
msc_primary: '30A10'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: apply
bloom_knowledge: conceptual
dok: 2
visual_engine: geogebra
ggb_app: geometry
ggb_play_button: false
sources:
  - rudin-pma-3e#Sec1.24-1.33:p12-14
  - silvia-companion-1999#Sec1.4:p34-42
authors:
  - human:arsalan-dalvand
created: '2026-12-06T01:20:00Z'
updated: '2026-12-06T01:20:00Z'
rel_visualizes:
  - complex-field-and-modulus
  - rudin-ch1-ex-19
rel_requires:
  - complex-field-and-modulus
tags:
  - اعداد_مختلط
  - قدر_مطلق
  - دایره_آپولونیوس
  - مکان_هندسی
  - آزمایشگاه_بصری
  - جئوجبرا
---

:::abstract[هدف آزمایشگاه و چرخهٔ پیش‌بینی، مشاهده و تبیین]
یکسان‌انگاری $\mathbb{C}$ با $\mathbb{R}^2$ از رهگذر [[complex-field-and-modulus|میدان اعداد مختلط و قدر مطلق]]، معادله‌های شامل قدر مطلق $|z - a|$ را به مکان‌های هندسی ملموس تبدیل می‌کند: دایره، عمودمنصف، بیضی و دایرهٔ آپولونیوس ([[rudin-ch1-ex-19|تمرین ۱.۱۹ رودین]]). در این آزمایشگاه می‌توانید میان چهار خانواده روی دو کانون ثابت $A = (-2, 0)$ و $B = (2, 0)$ جابه‌جا شوید و گذار تکین $|z - A| = k|z - B|$ را هنگام عبور $k$ از $1$ ببینید.
:::

---

## ۱. پیش‌بینی

:::question[پیش از دست زدن به کنترل‌ها پیش‌بینی کنید]
دو کانون $A = (-2, 0)$ و $B = (2, 0)$ را در $\mathbb{C}$ ثابت بگیرید و مکان هندسی نسبتی $|z - A| = k|z - B|$ را برای $k > 0$ بررسی کنید.
1. هنگامی که $k = 2$ است، مرکز دایرهٔ پدیدآمده به $A$ نزدیک‌تر است یا به $B$؟
2. هنگام $k \to 1^+$ و $k \to 1^-$ چه بر سر مرکز و شعاع دایره می‌آید، و در خود $k = 1$ چه شکلی بر جای می‌ماند؟
:::

---

## ۲. مشاهده

::::split{ratio="45:55" sticky="left"}
:::pane
انتخابگر مکان هندسی `mode` ($1$ تا $4$) و پارامتر نسبت/شعاع `k` ($0.3$ تا $3.0$) را تغییر دهید:

1. :param[حالت ۱: دایره $|z - A| = 2$]{lab="complex-loci-lab" set="mode=1,k=2"} را برگزینید — مکان هندسی، دایره‌ای به مرکز $A = (-2, 0)$ و شعاع $k$ است.
2. :param[حالت ۲: عمودمنصف $|z - A| = |z - B|$]{lab="complex-loci-lab" set="mode=2,k=1"} را برگزینید — نقطه‌های هم‌فاصله از $A$ و $B$ خط عمودمنصف قائم $\operatorname{Re}(z) = 0$ را می‌سازند.
3. :param[حالت ۳: بیضی $|z - A| + |z - B| = 6$]{lab="complex-loci-lab" set="mode=3,k=1"} را برگزینید — با فاصلهٔ کانونی $4$ و مجموع ثابت $2a = 6$، نیم‌قطرهای بیضی $a = 3$ و $b = \sqrt{5}$ هستند.
4. :param[حالت ۴: آپولونیوس ($k = 2$)]{lab="complex-loci-lab" set="mode=4,k=2"} را برگزینید — دایره پیرامون $B$ به مرکز $(10/3, 0)$ و شعاع $8/3$ شکل می‌گیرد.
5. به :param[حالت ۴: گذار در $k = 1$]{lab="complex-loci-lab" set="mode=4,k=1"} بروید — دایرهٔ آپولونیوس به خط عمودمنصف صاف می‌شود و در :param[حالت ۴: دایرهٔ معکوس ($k = 0.5$)]{lab="complex-loci-lab" set="mode=4,k=0.5"} به سوی $A$ برمی‌گردد.
:::

:::pane
```geogebra
id: "complex-loci-lab"
appName: geometry
width: 800
height: 480
language: en
equalAxes: true
showToolBar: false
showAlgebraInput: false
showResetIcon: false
showZoomButtons: false
preventFocus: true
posterState: { mode: 4, k: 2.0 }

commands:
  - "mode = Slider(1, 4, 1)"
  - "SetValue(mode, 4)"
  - "SetVisibleInView(mode, 1, false)"
  - "k = Slider(0.3, 3.5, 0.1)"
  - "SetValue(k, 2)"
  - "SetVisibleInView(k, 1, false)"
  - "ShowAxes(true)"
  - "ShowGrid(true)"
  - "A = (-2, 0)"
  - "B = (2, 0)"
  - "SetColor(A, \"#dc2626\")"
  - "SetColor(B, \"#2563eb\")"
  - "SetPointSize(A, 6)"
  - "SetPointSize(B, 6)"
  - "ShowLabel(A, false)"
  - "ShowLabel(B, false)"
  - "lblA = Text(\"A = -2\", (-2.65, -0.32), false, true)"
  - "lblB = Text(\"B = 2\", (1.42, -0.32), false, true)"
  - "SetColor(lblA, \"#dc2626\")"
  - "SetColor(lblB, \"#2563eb\")"
  - "SetFixed(A, true, false)"
  - "SetFixed(B, true, false)"
  - "c1 = Circle(A, k)"
  - "SetColor(c1, \"#2563eb\")"
  - "SetLineThickness(c1, 5)"
  - "SetFilling(c1, 0.11)"
  - "ShowLabel(c1, false)"
  - "SetConditionToShowObject(c1, mode == 1)"
  - "bisector = Line((0, -1), (0, 1))"
  - "SetColor(bisector, \"#059669\")"
  - "SetLineThickness(bisector, 5)"
  - "ShowLabel(bisector, false)"
  - "SetConditionToShowObject(bisector, mode == 2 || (mode == 4 && abs(k - 1) <= 0.01))"
  - "ell = Ellipse(A, B, 3)"
  - "SetColor(ell, \"#7c3aed\")"
  - "SetLineThickness(ell, 5)"
  - "SetFilling(ell, 0.11)"
  - "ShowLabel(ell, false)"
  - "SetConditionToShowObject(ell, mode == 3)"
  - "apollonius = If(abs(k - 1) > 0.01, Circle(((-2 - 2 * k^2) / (1 - k^2), 0), abs(4 * k / (1 - k^2))))"
  - "SetColor(apollonius, \"#d97706\")"
  - "SetLineThickness(apollonius, 5)"
  - "SetFilling(apollonius, 0.12)"
  - "ShowLabel(apollonius, false)"
  - "SetConditionToShowObject(apollonius, mode == 4 && abs(k - 1) > 0.01)"
  - "C4 = If(abs(k - 1) > 0.01, ((-2 - 2 * k^2) / (1 - k^2), 0))"
  - "SetColor(C4, \"#d97706\")"
  - "SetPointSize(C4, 5)"
  - "ShowLabel(C4, false)"
  - "SetConditionToShowObject(C4, mode == 4 && abs(k - 1) > 0.01)"
  - "lblC4 = Text(\"C\", (If(abs(k - 1) > 0.01, (-2 - 2 * k^2) / (1 - k^2) - 0.16, 0), -0.32), false, true)"
  - "SetColor(lblC4, \"#b45309\")"
  - "SetConditionToShowObject(lblC4, mode == 4 && abs(k - 1) > 0.01)"
  - "Z = (2, 2.66)"
  - "SetColor(Z, \"#7c3aed\")"
  - "SetPointSize(Z, 7)"
  - "SetCaption(Z, \"z\")"
  - "SetLabelMode(Z, 3)"
  - "segZA = Segment(Z, A)"
  - "segZB = Segment(Z, B)"
  - "SetColor(segZA, \"#dc2626\")"
  - "SetColor(segZB, \"#2563eb\")"
  - "SetLineStyle(segZA, 1)"
  - "SetLineStyle(segZB, 1)"
  - "SetLineThickness(segZA, 3)"
  - "SetLineThickness(segZB, 3)"
  - "ShowLabel(segZA, false)"
  - "ShowLabel(segZB, false)"
  - "dA = Distance(Z, A)"
  - "dB = Distance(Z, B)"
  - "lblRe = Text(\"\\operatorname{Re}(z)\", (6.7, -0.32), false, true)"
  - "lblIm = Text(\"\\operatorname{Im}(z)\", (0.38, 4.25), false, true)"
  - "SetColor(lblRe, \"#334155\")"
  - "SetColor(lblIm, \"#334155\")"
  - "lblEq1 = Text(\"|z - A| = k\", (-6.2, 4.15), false, true)"
  - "lblEq2 = Text(\"|z - A| = |z - B|\", (-6.2, 4.15), false, true)"
  - "lblEq3 = Text(\"|z - A| + |z - B| = 6\", (-6.2, 4.15), false, true)"
  - "lblEq4 = Text(\"|z - A| = k\\,|z - B|\", (-6.2, 4.15), false, true)"
  - "SetColor(lblEq1, \"#1d4ed8\")"
  - "SetColor(lblEq2, \"#047857\")"
  - "SetColor(lblEq3, \"#6d28d9\")"
  - "SetColor(lblEq4, \"#b45309\")"
  - "SetConditionToShowObject(lblEq1, mode == 1)"
  - "SetConditionToShowObject(lblEq2, mode == 2)"
  - "SetConditionToShowObject(lblEq3, mode == 3)"
  - "SetConditionToShowObject(lblEq4, mode == 4)"

# --- LAB-ENHANCED-START ---
bounds: [-6.6, 8.4, -4.5, 4.5]
summary: 'مقایسهٔ چهار مکان هندسی پایه در صفحهٔ مختلط C همراه با نقطهٔ کاوشگر قابل‌جابه‌جایی z'
watch: ["mode", "k", "dA", "dB"]
controls:
  - name: mode
    type: segmented
    label: 'نوع مکان هندسی'
    default: 4
    options:
      - { value: 1, label: '۱: دایره' }
      - { value: 2, label: '۲: عمودمنصف' }
      - { value: 3, label: '۳: بیضی' }
      - { value: 4, label: '۴: آپولونیوس' }
  - name: k
    type: slider
    label: 'نسبت / شعاع $k$'
    min: 0.4
    max: 3.5
    step: 0.1
    default: 2.0
    visibleWhen: "mode == 1 || mode == 4"
readouts:
  - label: 'فاصله تا کانون‌ها ($z$ قابل‌جابه‌جایی)'
    vars: ["dA", "dB"]
    formula: '|z-A|={dA:.2f},\; |z-B|={dB:.2f}'
    accent: '#7c3aed'
  - label: 'نسبت فواصل'
    vars: ["dA", "dB"]
    visibleWhen: "mode == 4"
    formula: '\frac{|z-A|}{|z-B|} \approx {dA/max(dB,0.001):.2f}'
    accent: '#d97706'
  - label: 'مرکز و شعاع آپولونیوس'
    vars: ["k"]
    visibleWhen: "mode == 4 && abs(k - 1) > 0.01"
    formula: 'c={(-2-2*k^2)/(1-k^2):.2f},\; r={abs(4*k/(1-k^2)):.2f}'
    accent: '#b45309'
  - label: 'گذار تکین'
    vars: ["mode", "k"]
    visibleWhen: "mode == 4 && abs(k - 1) <= 0.01"
    cases:
      - { when: 'abs(k - 1) <= 0.01', text: 'خط عمودمنصف $\operatorname{Re}(z) = 0$' }
presets:
  - id: circle-k2
    label: 'دایره $|z-A|=2$'
    set: { mode: 1, k: 2.0 }
    note: 'فاصلهٔ ثابت از کانون $A=(-2,0)$ دایره می‌سازد.'
  - id: perp
    label: 'عمودمنصف $|z-A|=|z-B|$'
    set: { mode: 2, k: 1.0 }
    note: 'محور موهومی $\operatorname{Re}(z) = 0$ دقیقاً محل تساوی فاصله از $A$ و $B$ است.'
  - id: ellipse
    label: 'بیضی کانونی'
    set: { mode: 3, k: 1.0 }
    note: 'مجموع فواصل تا دو کانون $A, B$ برابر $2a = 6$ ثابت است.'
  - id: apol-2
    label: 'آپولونیوس ($k=2$)'
    set: { mode: 4, k: 2.0 }
    note: 'وقتی $k > 1$، نقاط به $B$ نزدیک‌تر از $A$ هستند و دایره پیرامون $B$ بسته می‌شود.'
  - id: apol-trans
    label: 'گذار دایره به خط ($k=1$)'
    set: { mode: 4, k: 1.0 }
    note: 'در آستانهٔ $k = 1$ انحنای دایره صفر می‌شود و دقیقاً خط عمودمنصف پدید می‌آید.'
poe:
  prompt: 'در مکان آپولونیوس $|z - A| = k\,|z - B|$ وقتی مقدار $k$ از $2$ به $0.5$ تغییر کند، مرکز دایره کجا می‌افتد؟'
  type: choice
  expected: 'circleA'
  options:
    - { value: 'circleA', label: 'دایره‌ای پیرامون $A$' }
    - { value: 'line', label: 'خط راست عمودمنصف $\operatorname{Re}(z)=0$' }
    - { value: 'point', label: 'تک‌نقطهٔ میانی' }
  revealNote: 'برای $k < 1$ داریم $|z - A| < |z - B|$ پس مکان هندسی گرداگرد $A$ بسته می‌شود.'
missions:
  - id: apollonius-line
    title: 'گذار تکین دایره به خط'
    prompt: 'در حالت آپولونیوس مقدار $k$ را دقیقاً روی $1$ بگذارید تا دایره به عمودمنصف صاف شود.'
    check: "mode == 4 && abs(k - 1) <= 0.01"
    success: 'درست! در $k = 1$ مرکز به بی‌نهایت می‌رود و فقط $\operatorname{Re}(z) = 0$ می‌ماند.'
  - id: apollonius-flip
    title: 'برگشت دایره به سوی $A$'
    prompt: 'در حالت آپولونیوس $k \le 0.6$ را امتحان کنید تا دایره گرداگرد $A = -2$ بسته شود.'
    check: "mode == 4 && k <= 0.601"
    success: 'عالی! با کوچک شدن $k$ نسبت $|z-A|/|z-B|$ کوچک می‌شود و نقاط به $A$ نزدیک‌ترند.'
# --- LAB-ENHANCED-END ---
caption: 'چهار مکان هندسی در $\mathbb{C}$ با کانون‌های $A = (-2, 0)$، $B = (2, 0)$ و نقطهٔ کاوشگر قابل‌جابه‌جایی $z$'
explain:
  - text: 'دایرهٔ متری $|z - A| = k$ به مرکز کانون $A = (-2, 0)$ و شعاع $k$.'
    color: '#2563eb'
    style: line
    tag: 'دایره'
    when: 'mode == 1'
    set: { mode: 1, k: 2.0 }
  - text: 'عمودمنصف $|z - A| = |z - B|$ منطبق بر محور موهومی $x = 0$.'
    color: '#059669'
    style: line
    tag: 'عمودمنصف'
    when: 'mode == 2 || (mode == 4 && abs(k - 1) <= 0.01)'
    set: { mode: 2, k: 1.0 }
  - text: 'بیضی $|z - A| + |z - B| = 6$ با کانون‌های $A, B$ و نیم‌قطر بزرگ $a = 3$.'
    color: '#7c3aed'
    style: line
    tag: 'بیضی'
    when: 'mode == 3'
    set: { mode: 3, k: 1.0 }
  - text: 'دایرهٔ آپولونیوس $|z - A| = k\,|z - B|$؛ برای $k>1$ حول $B$ و برای $k<1$ حول $A$.'
    color: '#d97706'
    style: line
    tag: 'آپولونیوس'
    when: 'mode == 4'
    set: { mode: 4, k: 2.0 }
```
:::
::::

---

## ۳. تبیین

:::success[تبیین ریاضی]{foldable}
با نوشتن $z = (x, y)$، $A = (-2, 0)$ و $B = (2, 0)$ در $\mathbb{C} \cong \mathbb{R}^2$، به توان رساندن دو سوی $|z - A| = k|z - B|$ می‌دهد:
$$
(x + 2)^2 + y^2 = k^2\bigl((x - 2)^2 + y^2\bigr).
$$
با مرتب‌سازی جمله‌ها به معادلهٔ زیر می‌رسیم:
$$
(1 - k^2)(x^2 + y^2) + 4(1 + k^2)x + 4(1 - k^2) = 0.
$$
* **حالت $k = 1$:** جمله‌های درجهٔ دوم حذف می‌شوند و تنها $8x = 0$ یعنی عمودمنصف $\operatorname{Re}(z) = 0$ (حالت ۲) می‌ماند.
* **حالت $k \neq 1$:** با تقسیم بر $1 - k^2$ و تکمیل مربع ([[rudin-ch1-ex-19|تمرین ۱.۱۹ رودین]])، دایره‌ای با مرکز و شعاع زیر پدید می‌آید:
  $$
  c = \left(-\frac{2(1 + k^2)}{1 - k^2},\, 0\right), \qquad r = \left|\frac{4k}{1 - k^2}\right|.
  $$
هنگامی که $k \to 1$، هم $|c| \to \infty$ و هم $r \to \infty$ در حالی که دایره از نزدیکی $(0, 0)$ می‌گذرد؛ بنابراین دایره به‌صورت پیوسته به خط قائم $x = 0$ تبدیل می‌شود.
:::
