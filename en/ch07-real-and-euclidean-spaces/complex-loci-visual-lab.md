---
uid: MK-699GH9
kind: visual_lab
subtype: geogebra_2d
slug: complex-loci-visual-lab
status: canonical
schema_version: 2.0.0
lang: en
title_fa: آزمایشگاه بصری مکان‌های هندسی در صفحهٔ مختلط
title_en: Complex Loci Visual Lab (Circles, Bisectors, Ellipses, and Apollonius Circles)
aliases:
  - Complex Loci Lab
  - Apollonius Circle Visual Lab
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
  - complex-numbers
  - modulus
  - apollonius-circle
  - complex-loci
  - visual-lab
  - geogebra
---

:::abstract[Lab Objective and POE Cycle]
Identifying $\mathbb{C}$ with $\mathbb{R}^2$ via [[complex-field-and-modulus]] turns equations in the modulus $|z - a|$ into concrete geometric loci: circles, perpendicular bisectors, ellipses, and Apollonius circles ([[rudin-ch1-ex-19]]). This lab lets you switch across all four families between fixed foci $A = (-2, 0)$ and $B = (2, 0)$ and observe the singular transition of $|z - A| = k|z - B|$ as $k$ passes through $1$.
:::

---

## 1. Predict

:::question[Predict Before Touching the Controls]
Fix $A = (-2, 0)$ and $B = (2, 0)$ in $\mathbb{C}$, and consider the ratio locus $|z - A| = k|z - B|$ for $k > 0$.
1. When $k = 2$, is the center of the resulting circle closer to $A$ or to $B$?
2. What happens geometrically to both the center and the radius as $k \to 1^+$ and $k \to 1^-$, and what shape remains at $k = 1$?
:::

---

## 2. Observe

::::split{ratio="45:55" sticky="left"}
:::pane
Switch the locus selector `mode` ($1$ to $4$) and adjust the ratio/radius parameter `k` ($0.3$ to $3.0$):

1. Select :param[Mode 1: Circle $|z - A| = 2$]{lab="complex-loci-lab" set="mode=1,k=2"} — the locus is the circle centered at $A = (-2, 0)$ with radius $k$.
2. Select :param[Mode 2: Bisector $|z - A| = |z - B|$]{lab="complex-loci-lab" set="mode=2,k=1"} — equidistant points form the vertical perpendicular bisector $\operatorname{Re}(z) = 0$.
3. Select :param[Mode 3: Ellipse $|z - A| + |z - B| = 6$]{lab="complex-loci-lab" set="mode=3,k=1"} — with foci $A, B$ at distance $4$ apart and constant sum $2a = 6$, the semi-axes are $a = 3$ and $b = \sqrt{5}$.
4. Select :param[Mode 4: Apollonius ($k = 2$)]{lab="complex-loci-lab" set="mode=4,k=2"} — the circle surrounds $B$ with center $(10/3, 0)$ and radius $8/3$.
5. Snap to :param[Mode 4: Transition ($k = 1$)]{lab="complex-loci-lab" set="mode=4,k=1"} — the Apollonius circle flattens into the perpendicular bisector, then flips around $A$ at :param[Mode 4: Flipped circle ($k = 0.5$)]{lab="complex-loci-lab" set="mode=4,k=0.5"}.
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
summary: 'Four fundamental complex-plane loci with a draggable probe point z measuring |z-A| and |z-B|'
watch: ["mode", "k", "dA", "dB"]
controls:
  - name: mode
    type: segmented
    label: 'Locus Family'
    default: 4
    options:
      - { value: 1, label: '1: Circle' }
      - { value: 2, label: '2: Bisector' }
      - { value: 3, label: '3: Ellipse' }
      - { value: 4, label: '4: Apollonius' }
  - name: k
    type: slider
    label: 'Ratio / Radius $k$'
    min: 0.4
    max: 3.5
    step: 0.1
    default: 2.0
    visibleWhen: "mode == 1 || mode == 4"
readouts:
  - label: 'Distances from probe $z$'
    vars: ["dA", "dB"]
    formula: '|z-A|={dA:.2f},\; |z-B|={dB:.2f}'
    accent: '#7c3aed'
  - label: 'Live Distance Ratio'
    vars: ["dA", "dB"]
    visibleWhen: "mode == 4"
    formula: '\frac{|z-A|}{|z-B|} \approx {dA/max(dB,0.001):.2f}'
    accent: '#d97706'
  - label: 'Apollonius Center & Radius'
    vars: ["k"]
    visibleWhen: "mode == 4 && abs(k - 1) > 0.01"
    formula: 'c={(-2-2*k^2)/(1-k^2):.2f},\; r={abs(4*k/(1-k^2)):.2f}'
    accent: '#b45309'
  - label: 'Singular Transition'
    vars: ["mode", "k"]
    visibleWhen: "mode == 4 && abs(k - 1) <= 0.01"
    cases:
      - { when: 'abs(k - 1) <= 0.01', text: 'Perpendicular bisector $\operatorname{Re}(z) = 0$' }
presets:
  - id: circle-k2
    label: 'Circle $|z-A|=2$'
    set: { mode: 1, k: 2.0 }
    note: 'Constant distance from focus $A=(-2,0)$ gives a circle.'
  - id: perp
    label: 'Bisector $|z-A|=|z-B|$'
    set: { mode: 2, k: 1.0 }
    note: 'Equidistant points form the imaginary axis $\operatorname{Re}(z) = 0$.'
  - id: ellipse
    label: 'Focal Ellipse'
    set: { mode: 3, k: 1.0 }
    note: 'Sum of distances to $A$ and $B$ equals $2a = 6$.'
  - id: apol-2
    label: 'Apollonius ($k=2$)'
    set: { mode: 4, k: 2.0 }
    note: 'For $k > 1$, points lie closer to $B$, so the circle wraps around $B$.'
  - id: apol-trans
    label: 'Circle → Line ($k=1$)'
    set: { mode: 4, k: 1.0 }
    note: 'At $k = 1$, curvature vanishes and the locus flattens into the bisector.'
poe:
  prompt: 'In the Apollonius locus $|z - A| = k\,|z - B|$, when $k$ drops from $2$ to $0.5$, where does the circle center move?'
  type: choice
  expected: 'circleA'
  options:
    - { value: 'circleA', label: 'A circle enclosing $A$' }
    - { value: 'line', label: 'The perpendicular bisector $\operatorname{Re}(z)=0$' }
    - { value: 'point', label: 'A single midpoint' }
  revealNote: 'For $k < 1$, $|z - A| < |z - B|$ so the locus wraps around $A$.'
missions:
  - id: apollonius-line
    title: 'Flatten Circle into a Line'
    prompt: 'In Apollonius mode, set $k = 1$ to witness the singular transition to the bisector.'
    check: "mode == 4 && abs(k - 1) <= 0.01"
    success: 'Exact! As $k \to 1$, the radius diverges and only $\operatorname{Re}(z) = 0$ remains.'
  - id: apollonius-flip
    title: 'Flip the Circle Around $A$'
    prompt: 'Keep Apollonius mode and lower $k \le 0.6$ so the circle encloses $A = -2$.'
    check: "mode == 4 && k <= 0.601"
    success: 'Great! Points with $k < 1$ are strictly closer to $A$ than to $B$.'
# --- LAB-ENHANCED-END ---
caption: 'Four modulus loci in $\mathbb{C}$ with foci $A = (-2, 0)$, $B = (2, 0)$, and draggable probe $z$'
explain:
  - text: 'Metric circle $|z - A| = k$ centered at $A = (-2, 0)$.'
    color: '#2563eb'
    style: line
    tag: 'Circle'
    when: 'mode == 1'
    set: { mode: 1, k: 2.0 }
  - text: 'Perpendicular bisector $|z - A| = |z - B|$ along $\operatorname{Re}(z) = 0$.'
    color: '#059669'
    style: line
    tag: 'Bisector'
    when: 'mode == 2 || (mode == 4 && abs(k - 1) <= 0.01)'
    set: { mode: 2, k: 1.0 }
  - text: 'Ellipse $|z - A| + |z - B| = 6$ with foci $A, B$ and semi-major axis $a = 3$.'
    color: '#7c3aed'
    style: line
    tag: 'Ellipse'
    when: 'mode == 3'
    set: { mode: 3, k: 1.0 }
  - text: 'Apollonius circle $|z - A| = k\,|z - B|$ enclosing $B$ ($k>1$) or $A$ ($k<1$).'
    color: '#d97706'
    style: line
    tag: 'Apollonius'
    when: 'mode == 4'
    set: { mode: 4, k: 2.0 }
```
:::
::::

---

## 3. Explain

:::success[Mathematical Explanation]{foldable}
Writing $z = (x, y)$, $A = (-2, 0)$, and $B = (2, 0)$ in $\mathbb{C} \cong \mathbb{R}^2$, squaring $|z - A| = k|z - B|$ gives
$$
(x + 2)^2 + y^2 = k^2\bigl((x - 2)^2 + y^2\bigr).
$$
Rearranging terms yields
$$
(1 - k^2)(x^2 + y^2) + 4(1 + k^2)x + 4(1 - k^2) = 0.
$$
* **Case $k = 1$:** The quadratic terms vanish, leaving $8x = 0$, the perpendicular bisector $\operatorname{Re}(z) = 0$ (Mode 2).
* **Case $k \neq 1$:** Dividing by $1 - k^2$ and completing the square ([[rudin-ch1-ex-19]]) gives a circle with center and radius
  $$
  c = \left(-\frac{2(1 + k^2)}{1 - k^2},\, 0\right), \qquad r = \left|\frac{4k}{1 - k^2}\right|.
  $$
As $k \to 1$, both $|c| \to \infty$ and $r \to \infty$ while the circle passes near $(0, 0)$, turning the circle smoothly into the vertical line $x = 0$.
:::
