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
visual_engine: geogebra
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
```geogebra
id: "tromino-lab"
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
  - "n = Slider(1, 3, 1)"
  - "SetValue(n, 2)"
  - "N = 2^n"
  - "m = N / 2"
  - "vGrid = Sequence(Segment((k, 0), (k, N)), k, 0, N)"
  - "hGrid = Sequence(Segment((0, k), (N, k)), k, 0, N)"
  - "SetColor(vGrid, \"#94a3b8\")"
  - "SetColor(hGrid, \"#94a3b8\")"
  - "midV = Segment((m, 0), (m, N))"
  - "midH = Segment((0, m), (N, m))"
  - "SetColor(midV, \"#2563eb\")"
  - "SetColor(midH, \"#2563eb\")"
  - "SetLineThickness(midV, 5)"
  - "SetLineThickness(midH, 5)"
  - "hole = Polygon((N - 1, N - 1), (N, N - 1), (N, N), (N - 1, N))"
  - "SetColor(hole, \"#1e293b\")"
  - "SetFilling(hole, 0.85)"
  - "centerTile = Polygon((m - 1, m - 1), (m + 1, m - 1), (m + 1, m), (m, m), (m, m + 1), (m - 1, m + 1))"
  - "SetColor(centerTile, \"#059669\")"
  - "SetFilling(centerTile, 0.45)"
  - "SetLineThickness(centerTile, 4)"
  - "ZoomIn(-1, -1, 9, 9)"

# --- LAB-ENHANCED-START ---
bounds: [-0.5, 8.5, -0.5, 8.5]
summary: 'Inductive quadrant split and central L-tromino placement on a 2^n by 2^n grid'
watch: ["n"]
controls:
  - name: n
    type: slider
    label: 'Grid Exponent $n$'
    min: 1
    max: 3
    step: 1
    default: 2
    ticks: [1, 2, 3]
    play: true
    playIntervalMs: 1100
readouts:
  - label: 'Board dimensions'
    vars: ["n"]
    formula: '2^{{n:d}} \times 2^{{n:d}} = {2^n:d} \times {2^n:d}'
    accent: '#2563eb'
  - label: 'L-tromino count'
    vars: ["n"]
    formula: '\frac{4^{{n:d}} - 1}{3} = {(4^n - 1)/3:d}'
    unit: 'tiles'
    accent: '#059669'
presets:
  - id: base
    label: 'Base $n=1$ ($2\times 2$)'
    set: { n: 1 }
    note: 'Induction base: one L-tromino covers the three remaining squares.'
  - id: step2
    label: 'Step $n=2$ ($4\times 4$)'
    set: { n: 2 }
    note: 'Midlines create four $2\times 2$ subgrids; the central tromino prepares all three untouched quadrants.'
  - id: step3
    label: 'Step $n=3$ ($8\times 8$)'
    set: { n: 3 }
    note: 'Each $4\times 4$ quadrant now has a single missing square for the recursive hypothesis.'
# --- LAB-ENHANCED-END ---
caption: 'Quadrant subdivision and central L-shaped tromino placement on a $2^n \times 2^n$ grid'
explain:
  - text: 'The dark square marks the removed cell in the upper-right quadrant.'
    color: '#1e293b'
    style: square
    tag: 'Defect'
  - text: 'The blue midlines split the $2^n \times 2^n$ board into four $2^{n-1} \times 2^{n-1}$ subgrids.'
    color: '#2563eb'
    style: line
    tag: 'Split'
  - text: 'The green central L-tromino covers one corner square in each of the three remaining quadrants.'
    color: '#059669'
    style: square
    tag: 'Center tile'
```
:::
::::

---

## 3. Explain

:::success[Mathematical Explanation]{foldable}
At every scale $n \ge 2$, the central junction $(m, m)$ where the four quadrants meet touches exactly one corner square of each quadrant. Orienting one L-shaped tile at that junction to avoid the quadrant containing the removed square turns all four quadrants into independent $2^{n-1} \times 2^{n-1}$ grids missing one square each. For the formal inductive justification and the full $8 \times 8$ recursive tile count, see [[proof-tromino-tiling]].
:::
