---
uid: MK-K1S5ZG
kind: visual_lab
subtype: geogebra_2d
slug: tromino-tiling-visual-lab
status: canonical
schema_version: 2.0.0
lang: en
title_fa: آزمایشگاه کاشی‌کاری با ترومینو
title_en: Tromino Tiling Visual Lab
aliases: []
slogan_fa: کاوش تعاملی تقسیم بازگشتی جدول و چیدمان ترومینوها
slogan_en: Interactive exploration of recursive quadrant subdivision and tromino tiling
msc_primary: '05B45'
tracks:
- pure_university
- cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: apply
bloom_knowledge: conceptual
dok: 2
visual_engine: "microlab"
ggb_app: geometry
ggb_play_button: true
sources:
- velleman-3e#Sec6.2:p285-288
authors:
- human:arsalan-dalvand
created: '2026-12-03T20:50:22Z'
updated: '2026-12-03T20:50:22Z'
rel_visualizes:
- theorem-tromino-tiling
- proof-tromino-tiling
rel_requires:
- theorem-tromino-tiling
tags:
- mathematical-induction
- tromino-tiling
- visual-lab
- geogebra
- stage1-english
---

:::abstract[Lab Objective and POE Cycle]
This interactive GeoGebra lab visualizes the geometric heart of [[theorem-tromino-tiling]] (Velleman §6.2, Figs. 6.3–6.9, pp. 285–288). By stepping through grid sizes $n = 1, 2, 3$, you observe how bisecting a $2^n \times 2^n$ grid and placing one central L-shaped tile reduces the board into four identical half-sized subproblems.
:::

---

## 1. Predict

:::question[Predict Before Touching the Controls]
Suppose a $2^n \times 2^n$ grid is cut along its horizontal and vertical midlines into four $2^{n-1} \times 2^{n-1}$ quadrants, and the dark removed square lies in the upper-right quadrant. Where should a single L-shaped tile be placed so that *every* quadrant has exactly one square removed or covered?
:::

---

## 2. Observe

::::split{ratio="45:55" sticky="left"}
:::pane
Step through the three grid orders $n = 1, 2, 3$ and watch how the blue midlines and green central tile scale:

1. Start at :param[$n = 1$ ($2 \times 2$ base grid)]{lab="tromino-lab" set="n=1"} — notice that the single green tile already covers the entire board around the dark square.
2. Advance to :param[$n = 2$ ($4 \times 4$ grid)]{lab="tromino-lab" set="n=2"} — observe how the green tile straddles the center, covering one corner square in each of the three intact $2 \times 2$ quadrants.
3. Advance to :param[$n = 3$ ($8 \times 8$ grid)]{lab="tromino-lab" set="n=3"} — notice that each of the four $4 \times 4$ quadrants now has exactly one dark or green square, ready for recursive subdivision.
:::

:::pane
```microlab
id: tromino-lab
widget: tromino
width: 800
height: 480
posterState:
  n: 3
  depth: 3
pdfStates:
- label: '$2 \times 2$ ($n = 1$)'
  set:
    n: 1
    depth: 3
- label: '$4 \times 4$ ($n = 2$)'
  set:
    n: 2
    depth: 3
- label: '$8 \times 8$ ($n = 3$)'
  set:
    n: 3
    depth: 3
summary: Full recursive L-tromino tiling of a punctured 2^n x 2^n board across three inductive layers
watch:
- n
- depth
controls:
- name: n
  type: slider
  label: 'Board Exponent ($n$)'
  min: 1
  max: 3
  step: 1
  default: 2
  ticks:
  - 1
  - 2
  - 3
  play: true
  playIntervalMs: 1200
- name: depth
  type: segmented
  label: Recursion Layer
  default: 3
  visibleWhen: n >= 2
  options:
  - value: 1
    label: 'Level 1: Center'
  - value: 2
    label: 'Level 2: Quadrants'
  - value: 3
    label: 'Level 3: Complete'
readouts:
- label: Board Size
  vars:
  - n
  formula: '2^{n:d} \times 2^{n:d} = {2^n:d} \times {2^n:d}'
  accent: '#2563eb'
- label: Total L-Trominoes
  vars:
  - n
  formula: '\frac{4^{n:d} - 1}{3} = {(4^n - 1)/3:d}'
  unit: tiles
  accent: '#059669'
presets:
- id: base
  label: 'Base $n=1$ ($2\times 2$)'
  set:
    n: 1
    depth: 1
  note: 'Base case: $1$ emerald tile covers the 3 remaining cells.'
- id: step2
  label: 'Full $n=2$ ($4\times 4$)'
  set:
    n: 2
    depth: 3
  note: '1 center tile (emerald) + 4 quadrant tiles (amber) = $5$ disjoint tiles.'
- id: step3-cut
  label: '$n=3$ Inductive Cut'
  set:
    n: 3
    depth: 1
  note: 'The central tile turns all three intact quadrants into punctured $4\times 4$ subproblems.'
- id: step3
  label: 'Full $n=3$ (21 tiles)'
  set:
    n: 3
    depth: 3
  note: 'All $63$ remaining cells are tiled with $1+4+16=21$ non-overlapping L-trominoes.'
poe:
  prompt: 'How many L-trominoes are required to tile a punctured $8 \times 8$ board?'
  type: number
  expected: 21
  tolerance: 0
  revealNote: 'There are $64 - 1 = 63$ cells left, and $63 / 3 = 21$ tiles ($1 + 4 + 16 = 21$).'
missions:
- id: inductive-cut
  title: Inspect the Inductive Cut
  prompt: 'Set $n=3$ and switch Recursion Layer to "Level 1: Center".'
  check: n == 3 && depth == 1
  success: 'Exact! All four $4\times 4$ quadrants now have exactly one missing/covered corner.'
- id: full-8x8
  title: Complete the 21-Tile Proof
  prompt: 'Keep $n=3$ and switch to "Level 3: Complete" to tile all 63 remaining squares.'
  check: n == 3 && depth == 3
  success: Done! All 21 tiles (1 emerald + 4 amber + 16 blue/violet) fit with zero overlap.
caption: 'Recursive quadrant subdivision and complete L-tromino tiling of a punctured $2^n \times 2^n$ board'
explain:
- text: 'Dark square: the single removed cell in the top-right corner.'
  color: '#0f172a'
  style: square
  tag: Hole
- text: Emerald center tile covers one corner in each intact quadrant.
  color: '#059669'
  style: square
  tag: Level 1
  set:
    n: 3
    depth: 1
- text: 'Four amber tiles cover the centers of the four $4\times 4$ sub-boards.'
  color: '#d97706'
  style: square
  tag: Level 2
  set:
    n: 3
    depth: 2
- text: 'Sixteen blue/violet leaf tiles finish the complete $21$-tile covering.'
  color: '#2563eb'
  style: square
  tag: Level 3
  set:
    n: 3
    depth: 3
```
:::
::::

---

## 3. Explain

:::success[Mathematical Explanation]{foldable}
At every scale $n \ge 2$, the central junction $(m, m)$ where the four quadrants meet touches exactly one corner square of each quadrant. Orienting one L-shaped tile at that junction to avoid the quadrant containing the removed square turns all four quadrants into independent $2^{n-1} \times 2^{n-1}$ grids missing one square each. For the formal inductive justification and the full $8 \times 8$ recursive tile count, see [[proof-tromino-tiling]].
:::
