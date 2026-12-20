---
uid: MK-GZFSNZ
kind: visual_lab
subtype: geogebra_2d
slug: quantifier-order-interactive-lab
status: canonical
schema_version: 2.0.0
lang: en
title_fa: آزمایشگاه تعاملی ترتیب سورها
title_en: Quantifier Order Interactive Lab
aliases: []
slogan_fa: 'مقایسهٔ هندسی ∀x∃y(x+y=5) در برابر ∃y∀x(x+y=5) در صفحهٔ مختصات'
slogan_en: 'Geometric comparison of universal-existential versus existential-universal order on the line x + y = 5'
msc_primary: '03B10'
tracks:
- pure_university
- cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: analyze
bloom_knowledge: conceptual
dok: 3
visual_engine: "mathplot"
ggb_app: graphing
ggb_play_button: true
sources:
- velleman-3e#Sec2.1:p63-65
authors:
- human:arsalan-dalvand
created: '2026-12-03T20:26:09Z'
updated: '2026-12-03T20:26:09Z'
rel_visualizes:
- nested-quantifiers-and-order
- pitfall-quantifier-traps
rel_requires:
- nested-quantifiers-and-order
tags:
- quantificational-logic
- visual-lab
- quantifier-order
- stage1-english
---

:::abstract[Lab Objective and POE Cycle]
In Velleman §2.1 (pp. 63–65), the real-number statements $\forall x \exists y\,(x + y = 5)$ and $\exists y \forall x\,(x + y = 5)$ have opposite truth values. Plotting the relation $x + y = 5$ in the $xy$-plane turns this logical distinction into a concrete geometric test: vertical slices versus horizontal slices.
:::

---

## 1. Predict

:::question[Predict Before Touching the Controls]
Consider the line $x + y = 5$ in $\mathbb{R}^2$. Does every vertical line $x = x_0$ intersect $x + y = 5$ in at least one point? Conversely, is there any horizontal line $y = y_0$ that lies *completely* on $x + y = 5$?
:::

---

## 2. Observe

::::split{ratio="45:55" sticky="left"}
:::pane
Use the presets below to step through Velleman's exact test values (pp. 64–65):

1. In Mode 1 ($\forall x \exists y$), test :param[$x_0 = 2$ (witness $y = 3$)]{lab="quantifier-lab" set="mode=1,x0=2"}.
2. Move to :param[$x_0 = 7$ (witness $y = -2$)]{lab="quantifier-lab" set="mode=1,x0=7"} and drag $x_0$ freely.
3. Switch to Mode 2 ($\exists y \forall x$) at :param[$y_0 = 4$ (only $x = 1$ works)]{lab="quantifier-lab" set="mode=2,y0=4"}.
4. Test :param[$y_0 = 9$ (only $x = -4$ works)]{lab="quantifier-lab" set="mode=2,y0=9"} and drag $y_0$ freely.
:::

:::pane
```mathplot
id: quantifier-lab
width: 800
height: 480
bounds:
- -6.0
- 14.0
- -3.0
- 9.6
equalAxes: true
showAxes: true
showGrid: true
posterState:
  mode: 1
  x0: 2
  y0: 4
pdfStates:
- label: '$\forall x\,\exists y$ (true)'
  set:
    mode: 1
    x0: 2
- label: '$\exists y\,\forall x$ (false)'
  set:
    mode: 2
    y0: 4
plots:
- expr: 5 - x
  color: '#2563eb'
  strokeWidth: 3
segments:
- x1: x0
  y1: -3
  x2: x0
  y2: 9.6
  color: '#0d9488'
  dashed: true
  strokeWidth: 2.2
  visibleWhen: mode == 1
- x1: 0
  y1: 5 - x0
  x2: x0
  y2: 5 - x0
  color: '#059669'
  dashed: true
  strokeWidth: 2
  visibleWhen: mode == 1
- x1: -6
  y1: y0
  x2: 14
  y2: y0
  color: '#dc2626'
  dashed: true
  strokeWidth: 2.2
  visibleWhen: mode == 2
- x1: min(5 - y0 + 3, 11)
  y1: y0
  x2: min(5 - y0 + 3, 11)
  y2: 5 - min(5 - y0 + 3, 11)
  color: '#dc2626'
  dashed: true
  strokeWidth: 2.2
  visibleWhen: mode == 2
points:
- x: x0
  y: 5 - x0
  color: '#059669'
  r: 7.5
  visibleWhen: mode == 1
- x: x0
  y: 0
  color: '#0d9488'
  r: 6.5
  draggable:
    xVar: x0
    clampX:
    - -1
    - 10
    snap: 1
  visibleWhen: mode == 1
- x: 5 - y0
  y: y0
  color: '#d97706'
  r: 7
  draggable:
    yVar: y0
    clampY:
    - -2
    - 10
    snap: 1
  visibleWhen: mode == 2
- x: min(5 - y0 + 3, 11)
  y: y0
  color: '#dc2626'
  r: 7
  hollow: true
  visibleWhen: mode == 2
labels:
- x: 8.0
  y: -1.35
  text: '$x + y = 5$'
  color: '#1d4ed8'
  bg: true
  fontSize: 13.5
- x: 7.2
  y: 8.2
  text: '$\forall x\,\exists y:\; y = 5 - x_0$'
  color: '#0f766e'
  bg: true
  fontSize: 14
  visibleWhen: mode == 1
- x: x0
  y: 5 - x0
  text: '$P({x0:d}, {5-x0:d})$'
  color: '#047857'
  align: left
  dx: 12
  dy: -12
  bg: true
  fontSize: 12.5
  visibleWhen: mode == 1
- x: 7.2
  y: 8.2
  text: '$\exists y\,\forall x:\; x'' + y_0 \neq 5$'
  color: '#b91c1c'
  bg: true
  fontSize: 14
  visibleWhen: mode == 2
- x: 5 - y0
  y: y0
  text: '$Q$'
  color: '#b45309'
  dy: -16
  bg: true
  fontSize: 12.5
  visibleWhen: mode == 2
- x: min(5 - y0 + 3, 11)
  y: y0
  text: '$x''$'
  color: '#b91c1c'
  dy: -16
  bg: true
  fontSize: 12.5
  visibleWhen: mode == 2
summary: Geometric test of quantifier order on x + y = 5 with vertical witnesses and horizontal counterexamples
watch:
- mode
- x0
- y0
controls:
- name: mode
  type: segmented
  label: Quantifier Order
  default: 1
  options:
  - value: 1
    label: '$\forall x\,\exists y$'
  - value: 2
    label: '$\exists y\,\forall x$'
- name: x0
  type: slider
  label: 'Value of $x_0$'
  min: -1
  max: 10
  step: 1
  default: 2
  visibleWhen: mode == 1
- name: y0
  type: slider
  label: 'Value of $y_0$'
  min: -2
  max: 10
  step: 1
  default: 4
  visibleWhen: mode == 2
readouts:
- label: Truth Value
  vars:
  - mode
  cases:
  - value: 1
    text: '$\forall x\,\exists y\;(x+y=5)$ — True ✓'
  - value: 2
    text: '$\exists y\,\forall x\;(x+y=5)$ — False ✗'
- label: 'Witness on $x+y=5$'
  vars:
  - x0
  visibleWhen: mode == 1
  formula: 'x_0 = {x0:d} \implies y = 5 - x_0 = {5-x0:d}'
  accent: '#059669'
- label: Single Hit & Counterexample
  vars:
  - y0
  visibleWhen: mode == 2
  formula: 'y_0 = {y0:d} \implies x = {5-y0:d} \;(\text{only!})'
  accent: '#dc2626'
presets:
- id: ax-1
  label: '$x_0 = 2$'
  set:
    mode: 1
    x0: 2
  note: 'At $x_0=2$, the witness $y=3$ lies on the line.'
- id: ax-2
  label: '$x_0 = 7$'
  set:
    mode: 1
    x0: 7
  note: 'Moving to $x_0=7$ adapts the witness to $y=-2$.'
- id: ex-1
  label: '$y_0 = 4$'
  set:
    mode: 2
    y0: 4
  note: 'The horizontal line $y=4$ hits only $x=1$ and misses at $x''=4$.'
- id: ex-2
  label: '$y_0 = 9$'
  set:
    mode: 2
    y0: 9
  note: 'No fixed $y_0$ works simultaneously for all $x \in \mathbb{R}$.'
poe:
  prompt: 'Which statement over $\mathbb{R}$ is true?'
  type: choice
  expected: ae
  options:
  - value: ae
    label: 'Only $\forall x\,\exists y\,(x+y=5)$'
  - value: ea
    label: 'Only $\exists y\,\forall x\,(x+y=5)$'
  - value: both
    label: Both are true
  revealNote: 'When $y$ depends on $x$, $y=5-x$ always works; no single fixed $y_0$ satisfies every $x$.'
missions:
- id: neg-witness
  title: Find a Negative Witness
  prompt: 'In mode 1, move $x_0 \ge 7$ so the witness $y = 5 - x_0$ drops below zero.'
  check: mode == 1 && x0 >= 7
  success: 'Correct! Even for $x_0 \ge 7$, the witness $y \le -2$ exists.'
- id: fail-horiz
  title: Test a High Horizontal Slice
  prompt: 'Switch to mode 2 and set $y_0 \ge 8$ to verify the counterexample gap persists.'
  check: mode == 2 && y0 >= 8
  success: 'Great! Every horizontal line meets $x+y=5$ at only a single point.'
caption: 'Geometric comparison of quantifier order on $x + y = 5$ in $\mathbb{R}^2$'
explain:
- text: 'In $\forall x\,\exists y$, every vertical line $x=x_0$ meets the blue line at emerald witness $P=(x_0, 5-x_0)$.'
  color: '#059669'
  style: line
  tag: Mode 1
  when: mode == 1
  set:
    mode: 1
    x0: 2
- text: 'In $\exists y\,\forall x$, the horizontal line $y=y_0$ hits the blue line only at $Q$.'
  color: '#d97706'
  style: dot
  tag: Single hit
  when: mode == 2
  set:
    mode: 2
    y0: 4
- text: 'The hollow red point $x''$ and dashed gap prove $x'' + y_0 \neq 5$.'
  color: '#dc2626'
  style: dashed
  tag: Fails
  when: mode == 2
  set:
    mode: 2
    y0: 9
```
:::
::::

---

## 3. Explain

:::success[Mathematical Explanation]{foldable}
In Mode 1, choosing $x = x_0$ first allows the witness $y = 5 - x_0$ to depend on $x_0$, so every vertical line intersects the relation $x + y = 5$ and $\forall x \exists y\,(x + y = 5)$ is **true**. In Mode 2, fixing $y = y_0$ first demands that the entire horizontal line $y = y_0$ satisfy $x + y_0 = 5$, yet only $x = 5 - y_0$ works; hence no horizontal line is contained in the relation, and $\exists y \forall x\,(x + y = 5)$ is **false** (see [[nested-quantifiers-and-order]] and [[pitfall-quantifier-traps]]).
:::
