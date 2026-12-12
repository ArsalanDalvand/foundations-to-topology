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
visual_engine: geogebra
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
```geogebra
id: "quantifier-lab"
appName: graphing
width: 800
height: 480
language: en
showToolBar: false
showAlgebraInput: false
showResetIcon: true
showZoomButtons: true
preventFocus: true

commands:
  - "mode = Slider(1, 2, 1)"
  - "SetValue(mode, 1)"
  - "x0 = Slider(-4, 8, 1)"
  - "SetValue(x0, 2)"
  - "y0 = Slider(-2, 10, 1)"
  - "SetValue(y0, 4)"
  - "rel: x + y = 5"
  - "SetColor(rel, \"#2563eb\")"
  - "SetLineThickness(rel, 4)"
  - "vLine: x = x0"
  - "SetColor(vLine, \"#0d9488\")"
  - "SetLineStyle(vLine, 1)"
  - "P = (x0, 5 - x0)"
  - "SetColor(P, \"#059669\")"
  - "SetPointSize(P, 6)"
  - "SetConditionToShowObject(vLine, mode == 1)"
  - "SetConditionToShowObject(P, mode == 1)"
  - "hLine: y = y0"
  - "SetColor(hLine, \"#dc2626\")"
  - "SetLineStyle(hLine, 1)"
  - "Q = (5 - y0, y0)"
  - "SetColor(Q, \"#d97706\")"
  - "SetPointSize(Q, 6)"
  - "SetConditionToShowObject(hLine, mode == 2)"
  - "SetConditionToShowObject(Q, mode == 2)"
  - "ZoomIn(-6, -4, 10, 11)"

# --- LAB-ENHANCED-START ---
bounds: [-3, 12, -5, 11]
summary: 'Geometric comparison of forall x exists y vs exists y forall x along the line x + y = 5'
watch: ["mode", "x0", "y0"]
controls:
  - name: mode
    type: segmented
    label: 'Quantifier Order'
    default: 1
    options:
      - { value: 1, label: '$\forall x\,\exists y$' }
      - { value: 2, label: '$\exists y\,\forall x$' }
  - name: x0
    type: slider
    label: 'Chosen $x_0$'
    min: -1
    max: 10
    step: 1
    default: 2
    visibleWhen: "mode == 1"
  - name: y0
    type: slider
    label: 'Fixed $y_0$'
    min: -2
    max: 10
    step: 1
    default: 4
    visibleWhen: "mode == 2"
readouts:
  - label: 'Logical truth'
    vars: ["mode"]
    cases:
      - { value: 1, text: '$\forall x\,\exists y\;(x+y=5)$ — True' }
      - { value: 2, text: '$\exists y\,\forall x\;(x+y=5)$ — False' }
  - label: 'Witness on $x+y=5$'
    vars: ["x0"]
    visibleWhen: "mode == 1"
    formula: 'x_0 = {x0:d} \implies y = 5 - x_0 = {5-x0:d}'
    accent: '#059669'
  - label: 'Unique hit on $x+y=5$'
    vars: ["y0"]
    visibleWhen: "mode == 2"
    formula: 'y_0 = {y0:d} \implies x = 5 - y_0 = {5-y0:d}'
    accent: '#d97706'
presets:
  - id: ax-1
    label: '$x_0 = 2$'
    set: { mode: 1, x0: 2 }
    note: 'At $x_0 = 2$, choosing $y = 3$ satisfies $x_0 + y = 5$.'
  - id: ax-2
    label: '$x_0 = 7$'
    set: { mode: 1, x0: 7 }
    note: 'Shifting $x_0$ to $7$ moves the witness smoothly to $y = -2$.'
  - id: ex-1
    label: '$y_0 = 4$'
    set: { mode: 2, y0: 4 }
    note: 'Horizontal line $y = 4$ intersects $x + y = 5$ at $x = 1$ alone.'
  - id: ex-2
    label: '$y_0 = 9$'
    set: { mode: 2, y0: 9 }
    note: 'No single fixed $y_0$ works across all $x \in \mathbb{R}$.'
# --- LAB-ENHANCED-END ---
caption: 'Geometric test of quantifier order on the relation $x + y = 5$ in $\mathbb{R}^2$'
explain:
  - text: 'Tests $\forall x\,\exists y$: every vertical line $x = x_0$ hits $x + y = 5$ at point $P = (x_0,\, 5 - x_0)$.'
    color: '#0d9488'
    style: line
    tag: 'Mode 1'
    when: 'mode == 1'
    set: { mode: 1, x0: 2 }
  - text: 'Tests $\exists y\,\forall x$: every horizontal line $y = y_0$ hits $x + y = 5$ at only one point $Q = (5 - y_0,\, y_0)$, failing the universal claim.'
    color: '#dc2626'
    style: line
    tag: 'Mode 2'
    when: 'mode == 2'
    set: { mode: 2, y0: 4 }
```
:::
::::

---

## 3. Explain

:::success[Mathematical Explanation]{foldable}
In Mode 1, choosing $x = x_0$ first allows the witness $y = 5 - x_0$ to depend on $x_0$, so every vertical line intersects the relation $x + y = 5$ and $\forall x \exists y\,(x + y = 5)$ is **true**. In Mode 2, fixing $y = y_0$ first demands that the entire horizontal line $y = y_0$ satisfy $x + y_0 = 5$, yet only $x = 5 - y_0$ works; hence no horizontal line is contained in the relation, and $\exists y \forall x\,(x + y = 5)$ is **false** (see [[nested-quantifiers-and-order]] and [[pitfall-quantifier-traps]]).
:::
