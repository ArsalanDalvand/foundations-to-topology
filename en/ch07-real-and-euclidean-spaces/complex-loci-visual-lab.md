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
showToolBar: false
showAlgebraInput: false
showResetIcon: true
showZoomButtons: true
preventFocus: true

commands:
  - "mode = Slider(1, 4, 1)"
  - "SetValue(mode, 4)"
  - "k = Slider(0.3, 3, 0.1)"
  - "SetValue(k, 2)"
  - "ShowAxes(true)"
  - "ShowGrid(true)"
  - "A = (-2, 0)"
  - "B = (2, 0)"
  - "SetColor(A, \"#dc2626\")"
  - "SetColor(B, \"#2563eb\")"
  - "SetPointSize(A, 6)"
  - "SetPointSize(B, 6)"
  - "c1 = Circle(A, k)"
  - "SetColor(c1, \"#2563eb\")"
  - "SetLineThickness(c1, 5)"
  - "SetFilling(c1, 0.12)"
  - "SetConditionToShowObject(c1, mode == 1)"
  - "bisector = Line((0, -1), (0, 1))"
  - "SetColor(bisector, \"#059669\")"
  - "SetLineThickness(bisector, 5)"
  - "SetConditionToShowObject(bisector, mode == 2 || (mode == 4 && abs(k - 1) <= 0.01))"
  - "ell = Ellipse(A, B, 3)"
  - "SetColor(ell, \"#7c3aed\")"
  - "SetLineThickness(ell, 5)"
  - "SetFilling(ell, 0.12)"
  - "SetConditionToShowObject(ell, mode == 3)"
  - "apollonius = If(abs(k - 1) > 0.01, Circle(((-2 - 2 * k^2) / (1 - k^2), 0), abs(4 * k / (1 - k^2))))"
  - "SetColor(apollonius, \"#d97706\")"
  - "SetLineThickness(apollonius, 5)"
  - "SetFilling(apollonius, 0.12)"
  - "SetConditionToShowObject(apollonius, mode == 4 && abs(k - 1) > 0.01)"
  - "C4 = If(abs(k - 1) > 0.01, ((-2 - 2 * k^2) / (1 - k^2), 0))"
  - "SetColor(C4, \"#d97706\")"
  - "SetPointSize(C4, 5)"
  - "SetConditionToShowObject(C4, mode == 4 && abs(k - 1) > 0.01)"
  - "ZoomIn(-7, -5.5, 9, 5.5)"

# --- LAB-ENHANCED-START ---
bounds: [-7, 9, -5.5, 5.5]
summary: 'Four classic complex-plane loci defined by |z - A| and |z - B|'
watch: ["mode", "k"]
controls:
  - name: mode
    type: segmented
    label: 'Locus Mode'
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
  - label: 'Active locus'
    vars: ["mode"]
    cases:
      - { value: 1, text: 'Circle $|z - A| = k$' }
      - { value: 2, text: 'Bisector $|z - A| = |z - B|$' }
      - { value: 3, text: 'Ellipse $|z - A| + |z - B| = 6$' }
      - { value: 4, text: 'Apollonius $|z - A| = k\,|z - B|$' }
  - label: 'Parameter $k$'
    vars: ["k"]
    visibleWhen: "mode == 1 || mode == 4"
    formula: 'k = {k:.1f}'
    accent: '#d97706'
  - label: 'Focus side'
    vars: ["mode", "k"]
    visibleWhen: "mode == 4"
    cases:
      - { when: 'k > 1.001', text: 'Circle enclosing $B$ ($k > 1$)' }
      - { when: 'k < 0.999', text: 'Circle enclosing $A$ ($k < 1$)' }
      - { when: 'abs(k - 1) <= 0.001', text: 'Degenerates to bisector ($k = 1$)' }
presets:
  - id: circle-k2
    label: 'Circle $|z-A|=2$'
    set: { mode: 1, k: 2.0 }
    note: 'Constant distance from focus $A = (-2, 0)$ yields a circle.'
  - id: perp
    label: 'Bisector $|z-A|=|z-B|$'
    set: { mode: 2, k: 1.0 }
    note: 'The imaginary axis $\operatorname{Re}(z) = 0$ equates distances to $A$ and $B$.'
  - id: ellipse
    label: 'Focal ellipse'
    set: { mode: 3, k: 1.0 }
    note: 'Sum of distances $|z - A| + |z - B| = 6$ stays constant.'
  - id: apol-2
    label: 'Apollonius ($k=2$)'
    set: { mode: 4, k: 2.0 }
    note: 'For $k > 1$, the locus encloses $B$.'
  - id: apol-trans
    label: 'Circle-to-line ($k=1$)'
    set: { mode: 4, k: 1.0 }
    note: 'At $k = 1$, curvature vanishes into the perpendicular bisector.'
poe:
  prompt: 'In $|z - A| = k\,|z - B|$, when $k$ changes from $2$ to $0.5$, where does the circle sit?'
  type: choice
  expected: 'circleA'
  options:
    - { value: 'circleA', label: 'A circle enclosing $A$' }
    - { value: 'line', label: 'The vertical line $\operatorname{Re}(z)=0$' }
    - { value: 'point', label: 'A single midpoint' }
  revealNote: 'With $k < 1$, $|z - A| < |z - B|$ holds, shifting the circle around $A$.'
# --- LAB-ENHANCED-END ---
caption: 'Four modulus-defined loci in $\mathbb{C}$ for foci $A = (-2, 0)$ and $B = (2, 0)$'
explain:
  - text: 'Metric circle $|z - A| = k$ centered at focus $A = (-2, 0)$.'
    color: '#2563eb'
    style: line
    tag: 'Mode 1'
    when: 'mode == 1'
    set: { mode: 1, k: 2.0 }
  - text: 'Perpendicular bisector $|z - A| = |z - B|$ along the imaginary axis $x = 0$.'
    color: '#059669'
    style: line
    tag: 'Mode 2'
    when: 'mode == 2 || (mode == 4 && abs(k - 1) <= 0.01)'
    set: { mode: 2, k: 1.0 }
  - text: 'Ellipse $|z - A| + |z - B| = 6$ with foci $A, B$ and semimajor axis $a = 3$.'
    color: '#7c3aed'
    style: line
    tag: 'Mode 3'
    when: 'mode == 3'
    set: { mode: 3, k: 1.0 }
  - text: 'Apollonius locus $|z - A| = k\,|z - B|$, enclosing $B$ for $k > 1$, $A$ for $k < 1$, and line $x = 0$ at $k = 1$.'
    color: '#d97706'
    style: line
    tag: 'Mode 4'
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
