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
  - metric-space
  - lp-metrics
  - unit-ball
  - visual-lab
  - geogebra
  - stage1-english
---

:::abstract[Lab Objective and POE Cycle]
*Supplementary geometric lab accompanying [[metric-spaces-and-standard-examples]].* On the same set $\mathbb{R}^2$, changing the metric reshapes the unit ball $B_d(\mathbf{0}, 1) = \{\mathbf{x} \in \mathbb{R}^2 : d(\mathbf{x}, \mathbf{0}) < 1\}$. Switching between $d_1$, $d_2$, and $d_\infty$ reveals how the diamond, disk, and square nest inside one another while remaining convex.

**In plain terms:** Changing how you measure distance changes what counts as "within one step of the origin," turning a circle into a tilted diamond or a square.:sidenote[Alcock (2014, §2.9, pp. 24–27) reminds readers that a single picture illustrates a specific case, while inequalities verify it for every point in R^2.]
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

1. Select :param[Taxicab metric $d_1$]{lab="lp-unit-balls-lab" set="m=1"} — notice the diamond $|x| + |y| < 1$ excludes both $P$ and $Q$.
2. Select :param[Euclidean metric $d_2$]{lab="lp-unit-balls-lab" set="m=2"} — notice the disk $\sqrt{x^2 + y^2} < 1$ captures $P$ ($d_2(P, \mathbf{0}) = \sqrt{0.98} < 1$) while excluding $Q$.
3. Select :param[Supremum metric $d_\infty$]{lab="lp-unit-balls-lab" set="m=3"} — notice the square $\max(|x|, |y|) < 1$ captures both $P$ and $Q$.
:::

:::pane
```geogebra
id: "lp-unit-balls-lab"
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
posterState: { m: 2, showEquiv: 1 }

commands:
  - "m = Slider(1, 3, 1)"
  - "SetValue(m, 2)"
  - "SetVisibleInView(m, 1, false)"
  - "showEquiv = Slider(0, 1, 1)"
  - "SetValue(showEquiv, 0)"
  - "SetVisibleInView(showEquiv, 1, false)"
  - "ShowAxes(true)"
  - "ShowGrid(true)"
  - "ref1 = Polygon((1, 0), (0, 1), (-1, 0), (0, -1))"
  - "SetColor(ref1, \"#94a3b8\")"
  - "SetFilling(ref1, 0)"
  - "SetLineThickness(ref1, 2)"
  - "ShowLabel(ref1, false)"
  - "ref2 = Circle((0, 0), 1)"
  - "SetColor(ref2, \"#94a3b8\")"
  - "SetFilling(ref2, 0)"
  - "SetLineThickness(ref2, 2)"
  - "ShowLabel(ref2, false)"
  - "refMax = Polygon((1, 1), (-1, 1), (-1, -1), (1, -1))"
  - "SetColor(refMax, \"#94a3b8\")"
  - "SetFilling(refMax, 0)"
  - "SetLineThickness(refMax, 2)"
  - "ShowLabel(refMax, false)"
  - "ball1 = Polygon((1, 0), (0, 1), (-1, 0), (0, -1))"
  - "SetColor(ball1, \"#d97706\")"
  - "SetFilling(ball1, 0.34)"
  - "SetLineThickness(ball1, 5)"
  - "ShowLabel(ball1, false)"
  - "SetConditionToShowObject(ball1, m == 1)"
  - "ball2 = Circle((0, 0), 1)"
  - "SetColor(ball2, \"#2563eb\")"
  - "SetFilling(ball2, 0.28)"
  - "SetLineThickness(ball2, 5)"
  - "ShowLabel(ball2, false)"
  - "SetConditionToShowObject(ball2, m == 2)"
  - "ballMax = Polygon((1, 1), (-1, 1), (-1, -1), (1, -1))"
  - "SetColor(ballMax, \"#059669\")"
  - "SetFilling(ballMax, 0.24)"
  - "SetLineThickness(ballMax, 5)"
  - "ShowLabel(ballMax, false)"
  - "SetConditionToShowObject(ballMax, m == 3)"
  - "eq1 = Circle((0, 0), 1/sqrt(2))"
  - "SetColor(eq1, \"#0f766e\")"
  - "SetLineStyle(eq1, 1)"
  - "SetLineThickness(eq1, 4)"
  - "SetFilling(eq1, 0.08)"
  - "ShowLabel(eq1, false)"
  - "SetConditionToShowObject(eq1, showEquiv == 1 && m == 1)"
  - "eq2 = Polygon((1/sqrt(2), 1/sqrt(2)), (-1/sqrt(2), 1/sqrt(2)), (-1/sqrt(2), -1/sqrt(2)), (1/sqrt(2), -1/sqrt(2)))"
  - "SetColor(eq2, \"#0f766e\")"
  - "SetLineStyle(eq2, 1)"
  - "SetLineThickness(eq2, 4)"
  - "SetFilling(eq2, 0.08)"
  - "ShowLabel(eq2, false)"
  - "SetConditionToShowObject(eq2, showEquiv == 1 && m == 2)"
  - "eq3 = Polygon((1, 0), (0, 1), (-1, 0), (0, -1))"
  - "SetColor(eq3, \"#0f766e\")"
  - "SetLineStyle(eq3, 1)"
  - "SetLineThickness(eq3, 4)"
  - "SetFilling(eq3, 0.08)"
  - "ShowLabel(eq3, false)"
  - "SetConditionToShowObject(eq3, showEquiv == 1 && m == 3)"
  - "P = (0.7, 0.7)"
  - "SetColor(P, \"#dc2626\")"
  - "SetPointSize(P, 7)"
  - "ShowLabel(P, false)"
  - "SetFixed(P, true, false)"
  - "Q = (0.8, 0.8)"
  - "SetColor(Q, \"#7c3aed\")"
  - "SetPointSize(Q, 7)"
  - "ShowLabel(Q, false)"
  - "SetFixed(Q, true, false)"
  - "lblB1 = Text(\"B_1\", (-0.46, 0.62), false, true)"
  - "lblB2 = Text(\"B_2\", (-0.94, 0.86), false, true)"
  - "lblBi = Text(\"B_\\infty\", (-1.32, 1.12), false, true)"
  - "SetColor(lblB1, \"#b45309\")"
  - "SetColor(lblB2, \"#1d4ed8\")"
  - "SetColor(lblBi, \"#047857\")"
  - "pLead = Segment(P, (1.06, 0.56))"
  - "SetColor(pLead, \"#dc2626\")"
  - "SetLineStyle(pLead, 1)"
  - "SetLineThickness(pLead, 2)"
  - "ShowLabel(pLead, false)"
  - "qLead = Segment(Q, (1.06, 0.88))"
  - "SetColor(qLead, \"#7c3aed\")"
  - "SetLineStyle(qLead, 1)"
  - "SetLineThickness(qLead, 2)"
  - "ShowLabel(qLead, false)"
  - "lblP = Text(\"P(0.7, 0.7)\", (1.10, 0.64), false, true)"
  - "lblQ = Text(\"Q(0.8, 0.8)\", (1.10, 0.96), false, true)"
  - "SetColor(lblP, \"#b91c1c\")"
  - "SetColor(lblQ, \"#6d28d9\")"

# --- LAB-ENHANCED-START ---
bounds: [-1.85, 2.35, -1.26, 1.26]
summary: 'True-aspect geometric comparison of l1, l2, and l-infinity unit balls in R^2 with inscribed equivalence ball'
watch: ["m", "showEquiv"]
controls:
  - name: m
    type: segmented
    label: 'Planar Norm'
    default: 2
    options:
      - { value: 1, label: '$\ell^1$ (Diamond)' }
      - { value: 2, label: '$\ell^2$ (Disk)' }
      - { value: 3, label: '$\ell^\infty$ (Square)' }
  - name: showEquiv
    type: toggle
    label: 'Show inscribed equivalence ball'
    default: 0
readouts:
  - label: 'Active Norm & Unit Ball'
    vars: ["m"]
    cases:
      - { value: 1, text: 'Taxicab $\ell^1$: $|x|+|y|<1$ (diamond)' }
      - { value: 2, text: 'Euclidean $\ell^2$: $\sqrt{x^2+y^2}<1$ (disk)' }
      - { value: 3, text: 'Supremum $\ell^\infty$: $\max(|x|,|y|)<1$ (square)' }
  - label: 'Probe Points Status'
    vars: ["m"]
    cases:
      - { value: 1, text: '$P=(0.7,0.7) \notin B_1$ and $Q=(0.8,0.8) \notin B_1$' }
      - { value: 2, text: '$P \in B_2$ ($\sqrt{0.98}<1$), while $Q \notin B_2$' }
      - { value: 3, text: 'Both $P$ and $Q$ lie inside $B_\infty$' }
  - label: 'Inscribed Inclusion'
    vars: ["m", "showEquiv"]
    visibleWhen: "showEquiv == 1"
    cases:
      - { value: 1, text: '$B_2(0, 1/\sqrt{2}) \subset B_1(0, 1)$' }
      - { value: 2, text: '$B_\infty(0, 1/\sqrt{2}) \subset B_2(0, 1)$' }
      - { value: 3, text: '$B_1(0, 1) \subset B_\infty(0, 1)$' }
presets:
  - id: l1
    label: '$\ell^1$ Unit Ball'
    set: { m: 1 }
    note: 'The diamond $|x|+|y|<1$ is smallest and excludes both $P$ and $Q$.'
  - id: l2
    label: '$\ell^2$ Unit Ball'
    set: { m: 2 }
    note: 'The Euclidean disk contains $P=(0.7,0.7)$ while excluding $Q=(0.8,0.8)$.'
  - id: linf
    label: '$\ell^\infty$ Unit Ball'
    set: { m: 3 }
    note: 'The supremum square encloses both of the other unit balls.'
poe:
  prompt: 'Which unit ball contains $P = (0.7, 0.7)$ while excluding $Q = (0.8, 0.8)$?'
  type: choice
  expected: 'l2'
  options:
    - { value: 'l1', label: 'Only the $\ell^1$ diamond' }
    - { value: 'l2', label: 'The Euclidean $\ell^2$ disk' }
    - { value: 'linf', label: 'The $\ell^\infty$ square' }
  revealNote: '$d_2(P, 0) = \sqrt{0.98} \approx 0.99 < 1$ while $d_2(Q, 0) = \sqrt{1.28} \approx 1.13 > 1$.'
missions:
  - id: sep-l2
    title: 'Separate $P$ from $Q$'
    prompt: 'Select $\ell^2$ so the boundary circle passes cleanly between $P$ and $Q$.'
    check: "m == 2"
    success: 'Exact! Only the Euclidean disk includes $P$ and excludes $Q$.'
  - id: equiv-check
    title: 'Topological Equivalence'
    prompt: 'Turn on "Show inscribed equivalence ball".'
    check: "showEquiv == 1"
    success: 'Great! Every unit ball contains a scaled ball of another norm, proving identical topology.'
# --- LAB-ENHANCED-END ---
caption: 'Nested true-aspect unit balls in $\mathbb{R}^2$ for taxicab $d_1$, Euclidean $d_2$, and supremum $d_\infty$'
explain:
  - text: '$\ell^1$ diamond (amber): $|x| + |y| < 1$, excluding both $P$ and $Q$.'
    color: '#d97706'
    style: line
    tag: '$\ell^1$'
    when: 'm == 1'
    set: { m: 1 }
  - text: 'Euclidean $\ell^2$ disk (blue): $B_1 \subset B_2 \subset B_\infty$, separating $P$ from $Q$.'
    color: '#2563eb'
    style: line
    tag: '$\ell^2$'
    when: 'm == 2'
    set: { m: 2 }
  - text: 'Supremum $\ell^\infty$ square (emerald): $\max(|x|, |y|) < 1$, enclosing both points.'
    color: '#059669'
    style: line
    tag: '$\ell^\infty$'
    when: 'm == 3'
    set: { m: 3 }
  - text: 'Dashed teal inscribed ball illustrates topological equivalence of the three norms.'
    color: '#0f766e'
    style: dashed
    tag: 'Equiv'
    when: 'showEquiv == 1'
    set: { m: 2, showEquiv: 1 }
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
Because a smaller distance forces a larger unit ball, the inclusions reverse order:
$$
B_{d_1}(\mathbf{0}, 1) \subsetneq B_{d_2}(\mathbf{0}, 1) \subsetneq B_{d_\infty}(\mathbf{0}, 1).
$$
Yet every ball in one metric contains a scaled ball (by $\frac{1}{2}$ or $\frac{1}{\sqrt{2}}$) of each other metric.:sidenote[Silvia (Remark 3.2.3 & Excursion 3.2.4, p. 78) checks these exact inscribed and circumscribed squares and circles in R^2.] Consequently, $d_1$, $d_2$, and $d_\infty$ generate the exact same open sets in $\mathbb{R}^2$ (see [[neighborhoods-limit-points-and-open-closed-sets]]).
:::

:::tip[30-Second Takeaway]
Although $d_1$, $d_2$, and $d_\infty$ give three distinct unit balls—diamond, disk, and square—scaling any ball by $1/2$ nests them inside one another, so all three metrics define the exact same topology on $\mathbb{R}^2$.
:::
