---
uid: MK-HDT9H4
kind: visual_lab
subtype: geogebra_2d
slug: countability-and-hilbert-hotel-visual-lab
status: canonical
schema_version: 2.0.0
lang: en
title_fa: آزمایشگاه بصری شمارایی، زیگزاگ کانتور و هتل هیلبرت
title_en: Countability, Cantor Zigzag, and Hilbert's Hotel Visual Lab
aliases:
  - Cantor Zigzag Visual Lab
  - Countability of Q Lab
slogan_fa: پیمایش زیگزاگی شبکهٔ اعداد طبیعی، تفکیک کسرهای تحویل‌ناپذیر از تکراری و شهود جابه‌جایی هتل هیلبرت
slogan_en: Interactive Cantor zigzag traversal of N x N separating reduced rationals from duplicates alongside Hilbert's Hotel shifts
msc_primary: '03E10'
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
  - rudin-pma-3e#Sec2.1-2.14:p24-30
  - tao-analysis1-2023#Sec8.1:p159-165
  - cummings-real-analysis#Ch2:p39-50
authors:
  - human:arsalan-dalvand
created: '2026-12-06T01:20:00Z'
updated: '2026-12-06T01:20:00Z'
rel_visualizes:
  - countable-union-and-countability-of-q
rel_requires:
  - countable-union-and-countability-of-q
  - countable-sets-and-infinite-subsets
tags:
  - countability
  - rational-numbers
  - diagonal-enumeration
  - hilbert-hotel
  - visual-lab
  - geogebra
---

:::abstract[Lab Objective and POE Cycle]
How can a dense set like $\mathbb{Q}^+$ have the exact same cardinality as $\mathbb{N}$, and how can an infinite hotel accommodate infinitely many new guests when every room is already full? In this lab, you trace Cantor's diagonal zigzag across the lattice $\mathbb{N} \times \mathbb{N}$ (representing fractions $p/q$), separate reduced fractions ($\gcd(p, q) = 1$) from redundant copies, and connect the diagonal traversal to [[countable-union-and-countability-of-q]] and Hilbert's Hotel shifts.
:::

---

## 1. Predict

:::question[Predict Before Touching the Controls]
Consider the lattice points $(p, q)$ with $1 \le p, q \le 6$ representing $p/q \in \mathbb{Q}^+$, traversed along antidiagonals $p + q = s$ for $s = 2, 3, 4, \dots$.
1. On which diagonal $s = p + q$ does the zigzag first hit a **redundant** fraction equal to a previously visited value?
2. If you want to place **countably infinitely many** guests from an infinite bus into an already full Hilbert's Hotel (rooms $1, 2, 3, \dots$), why does shifting $n \mapsto n + 1$ fail while $n \mapsto 2n$ succeeds?
:::

---

## 2. Observe

::::split{ratio="45:55" sticky="left"}
:::pane
Step the traversal index `step` ($1$ to $36$) along the antidiagonals $p + q = s$ of the $6 \times 6$ lattice (blue points satisfy $\gcd(p, q) = 1$; amber points are redundant fractions with $\gcd(p, q) > 1$):

1. Inspect :param[step $3$ (diagonals $s = 2, 3$)]{lab="countability-zigzag-lab" set="step=3"} — the path visits $(1, 1) \to (1, 2) \to (2, 1)$, all reduced ($1/1, 1/2, 2/1$).
2. Advance to :param[step $6$ (complete diagonal $s = 4$)]{lab="countability-zigzag-lab" set="step=6"} — after $(3, 1)$, the zigzag hits the first amber point $(2, 2)$ representing $2/2 = 1/1$, which must be skipped to obtain an injection into $\mathbb{N}$.
3. Jump to :param[step $15$ (through diagonal $s = 6$)]{lab="countability-zigzag-lab" set="step=15"} — diagonal $s = 6$ contains three redundant points $(4, 2), (3, 3), (2, 4)$ between the two reduced fractions $5/1$ and $1/5$.
4. Advance to :param[step $28$ (deep in $6 \times 6$ grid)]{lab="countability-zigzag-lab" set="step=28"} — every finite pair $(p, q)$ sits on a finite diagonal $s = p + q$, so no positive rational number is left waiting at infinity.
:::

:::pane
```geogebra
id: "countability-zigzag-lab"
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
  - "step = Slider(1, 36, 1)"
  - "SetValue(step, 10)"
  - "ShowAxes(true)"
  - "ShowGrid(true)"
  - "px = {1, 1, 2, 3, 2, 1, 1, 2, 3, 4, 5, 4, 3, 2, 1, 1, 2, 3, 4, 5, 6, 6, 5, 4, 3, 2, 3, 4, 5, 6, 6, 5, 4, 5, 6, 6}"
  - "qy = {1, 2, 1, 1, 2, 3, 4, 3, 2, 1, 1, 2, 3, 4, 5, 6, 5, 4, 3, 2, 1, 2, 3, 4, 5, 6, 6, 5, 4, 3, 4, 5, 6, 6, 5, 6}"
  - "diagLines = Sequence(Segment((Max(1, s - 6), s - Max(1, s - 6)), (s - Max(1, s - 6), Max(1, s - 6))), s, 3, 11)"
  - "SetColor(diagLines, \"#cbd5e1\")"
  - "SetLineStyle(diagLines, 1)"
  - "redPts = {(1, 1), (1, 2), (1, 3), (1, 4), (1, 5), (1, 6), (2, 1), (2, 3), (2, 5), (3, 1), (3, 2), (3, 4), (3, 5), (4, 1), (4, 3), (4, 5), (5, 1), (5, 2), (5, 3), (5, 4), (5, 6), (6, 1), (6, 5)}"
  - "SetColor(redPts, \"#2563eb\")"
  - "SetPointSize(redPts, 5)"
  - "dupPts = {(2, 2), (2, 4), (2, 6), (3, 3), (3, 6), (4, 2), (4, 4), (4, 6), (5, 5), (6, 2), (6, 3), (6, 4), (6, 6)}"
  - "SetColor(dupPts, \"#d97706\")"
  - "SetPointSize(dupPts, 4)"
  - "pathSegs = If(step >= 2, Sequence(Segment((Element(px, k), Element(qy, k)), (Element(px, k + 1), Element(qy, k + 1))), k, 1, step - 1))"
  - "SetColor(pathSegs, \"#059669\")"
  - "SetLineThickness(pathSegs, 5)"
  - "visitedPts = Sequence((Element(px, k), Element(qy, k)), k, 1, step)"
  - "SetColor(visitedPts, \"#059669\")"
  - "SetPointSize(visitedPts, 6)"
  - "headPt = (Element(px, step), Element(qy, step))"
  - "SetColor(headPt, \"#dc2626\")"
  - "SetPointSize(headPt, 8)"
  - "ZoomIn(0.3, 0.3, 6.7, 6.7)"

# --- LAB-ENHANCED-START ---
bounds: [0.3, 6.7, 0.3, 6.7]
summary: 'Cantor antidiagonal enumeration of N x N separating reduced rationals from duplicates'
watch: ["step"]
controls:
  - name: step
    type: slider
    label: 'Traversal Step (`step`)'
    min: 1
    max: 36
    step: 1
    default: 10
    play: true
    playIntervalMs: 550
readouts:
  - label: 'Traversal progress'
    vars: ["step"]
    formula: '{step:d} / 36'
    unit: 'steps'
    accent: '#dc2626'
presets:
  - id: diag3
    label: 'Step $3$ ($1/1,\, 1/2,\, 2/1$)'
    set: { step: 3 }
    note: 'The first two antidiagonals ($s = 2, 3$) contain only reduced fractions.'
  - id: dup6
    label: 'Step $6$ (First repeat $2/2$)'
    set: { step: 6 }
    note: 'Amber point $(2, 2)$ repeats $1/1$ and is skipped when extracting $\mathbb{Q}^+$.'
  - id: diag15
    label: 'Step $15$ (End of $s = 6$)'
    set: { step: 15 }
    note: 'All pairs with $p + q \le 6$ are reached in finitely many steps.'
  - id: deep28
    label: 'Step $28$ (Deep in grid)'
    set: { step: 28 }
    note: 'Every lattice coordinate $(p, q)$ sits on a finite diagonal $p + q$.'
# --- LAB-ENHANCED-END ---
caption: 'Cantor antidiagonal zigzag over $\mathbb{N} \times \mathbb{N}$ separating reduced fractions (blue) from redundant fractions (amber)'
explain:
  - text: 'Dashed lines mark finite antidiagonals $p + q = s$; every grid point $(p, q)$ lies on a finite diagonal.'
    color: '#94a3b8'
    style: dashed
    tag: 'Diagonal'
  - text: 'Blue points satisfy $\gcd(p, q) = 1$ (new positive rationals).'
    color: '#2563eb'
    style: dot
    tag: 'Reduced'
  - text: 'Amber points satisfy $\gcd(p, q) > 1$ (repeats of earlier fractions).'
    color: '#d97706'
    style: dot
    tag: 'Repeat'
  - text: 'The green zigzag path reaches index `step` in finite time; red marks the active lattice point $(p, q)$.'
    color: '#059669'
    style: line
    tag: 'Path'
```
:::
::::

---

## 3. Explain

:::success[Mathematical Explanation]{foldable}
1. **Why naive row-by-row counting fails, and why antidiagonals work:** Listing row $q = 1$ ($1/1, 2/1, 3/1, \dots$) exhausts $\mathbb{N}$ before ever reaching $1/2$. Grouping $\mathbb{N} \times \mathbb{N}$ by finite antidiagonals $p + q = s$ ($s \ge 2$) ensures each diagonal contains only $s - 1$ pairs, so every pair $(p, q)$ is reached in finite time. Skipping redundant pairs ($\gcd(p, q) > 1$) embeds $\mathbb{Q}^+$ into $\mathbb{N}$ ([[countable-sets-and-infinite-subsets]], [[countable-union-and-countability-of-q]]).
2. **Hilbert's Hotel and countable unions:** In a full infinite hotel with rooms $1, 2, 3, \dots$:
   * Shifting guest $n \mapsto n + 1$ frees room $1$ for **one** new arrival (and finitely many arrivals via $n \mapsto n + k$).
   * Shifting guest $n \mapsto 2n$ moves all existing guests into the even rooms, freeing the infinite set $\{1, 3, 5, \dots\}$ for an entire countable bus of new guests.
   * For countably infinitely many buses (an $\mathbb{N} \times \mathbb{N}$ array of guests), the exact same Cantor zigzag (or prime-power map $(p, q) \mapsto 2^p 3^q$) assigns every guest a unique positive room number.
:::
