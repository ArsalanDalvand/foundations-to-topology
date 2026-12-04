---
uid: MK-XFANM1
kind: visual_lab
subtype: geogebra_2d
slug: lp-unit-balls-visual-lab
status: canonical
schema_version: 2.0.0
lang: en
title_fa: آزمایشگاه بصری گوی‌های واحد متریک‌های lp
title_en: lp Unit Balls Visual Lab
aliases: []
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
authors:
  - human:arsalan-dalvand
created: '2026-12-03T23:03:30Z'
updated: '2026-12-03T23:03:30Z'
rel_visualizes:
  - metric-spaces-and-standard-examples
rel_requires:
  - metric-spaces-and-standard-examples
tags:
  - metric-space
  - lp-metrics
  - unit-ball
  - visual-lab
  - geogebra
  - stage1-english
---

:::abstract[Lab Objective and POE Cycle]
*Supplementary geometric lab (inspired by Pugh Ch. 2) accompanying [[metric-spaces-and-standard-examples]].* On the same set $\mathbb{R}^2$, changing the metric changes the shape of the unit ball $B_d(\mathbf{0}, 1) = \{\mathbf{x} \in \mathbb{R}^2 : d(\mathbf{x}, \mathbf{0}) < 1\}$. By switching between $d_1$, $d_2$, and $d_\infty$, you observe how the unit balls nest inside one another while remaining convex.
:::

---

## 1. Predict

:::question[Predict Before Touching the Controls]
Consider the two test points $P = (0.7, 0.7)$ and $Q = (0.8, 0.8)$ in $\mathbb{R}^2$. Without computing on paper first, predict which of the three unit balls—the $d_1$ diamond, the $d_2$ Euclidean disk, and the $d_\infty$ square—contain $P$, and which contain $Q$.
:::

---

## 2. Observe

::::split{ratio="45:55" sticky="left"}
:::pane
Toggle the metric selector `m` across the three standard metrics on $\mathbb{R}^2$ and watch the shaded unit ball against the faint nested outlines:

1. Select :param[Taxicab metric d1 (m = 1)]{lab="lp-unit-balls-lab" set="m=1"} — notice the diamond $|x| + |y| < 1$ excludes both $P$ and $Q$.
2. Select :param[Euclidean metric d2 (m = 2)]{lab="lp-unit-balls-lab" set="m=2"} — notice the disk $\sqrt{x^2 + y^2} < 1$ captures $P$ ($d_2(P, \mathbf{0}) = \sqrt{0.98} < 1$) while still excluding $Q$.
3. Select :param[Supremum metric d-infinity (m = 3)]{lab="lp-unit-balls-lab" set="m=3"} — notice the square $\max(|x|, |y|) < 1$ captures both $P$ and $Q$.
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

caption: 'Nested unit balls in R^2 for the d1 diamond, d2 Euclidean disk, and d-infinity square'
explain:
  - 'All three unit balls touch the coordinate axes at $(1, 0)$, $(0, 1)$, $(-1, 0)$, and $(0, -1)$.'
  - 'The diamond sits inside the disk, which sits inside the square: $B_1(\mathbf{0}, 1) \subset B_2(\mathbf{0}, 1) \subset B_\infty(\mathbf{0}, 1)$.'
  - 'Test point $P = (0.7, 0.7)$ lies in $B_2$ and $B_\infty$ but outside $B_1$; $Q = (0.8, 0.8)$ lies only in $B_\infty$.'
```
:::
::::

---

## 3. Explain

:::success[Mathematical Explanation]{foldable}
For every $\mathbf{x} = (x_1, x_2) \in \mathbb{R}^2$, the three distances from the origin satisfy the chain of inequalities
$$
\begin{aligned}
d_\infty(\mathbf{x}, \mathbf{0}) &\le d_2(\mathbf{x}, \mathbf{0}) \le d_1(\mathbf{x}, \mathbf{0}) \\
&\le \sqrt{2}\,d_2(\mathbf{x}, \mathbf{0}) \le 2\,d_\infty(\mathbf{x}, \mathbf{0}).
\end{aligned}
$$
Because smaller distance means a larger unit ball, the unit balls nest in reverse order:
$$
B_{d_1}(\mathbf{0}, 1) \subsetneq B_{d_2}(\mathbf{0}, 1) \subsetneq B_{d_\infty}(\mathbf{0}, 1).
$$
Yet every ball in one metric contains a smaller ball of each of the other two metrics (by scaling by $\frac{1}{2}$ or $\frac{1}{\sqrt{2}}$), so $d_1$, $d_2$, and $d_\infty$ generate the exact same open sets in $\mathbb{R}^2$ (see [[neighborhoods-limit-points-and-open-closed-sets]]).
:::
