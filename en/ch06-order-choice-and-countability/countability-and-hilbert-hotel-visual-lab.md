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
equalAxes: true
showToolBar: false
showAlgebraInput: false
showResetIcon: false
showZoomButtons: false
preventFocus: true
posterState: { step: 12, showRays: 1 }

commands:
  - "step = Slider(1, 36, 1)"
  - "SetValue(step, 10)"
  - "SetVisibleInView(step, 1, false)"
  - "showRays = Slider(0, 1, 1)"
  - "SetValue(showRays, 1)"
  - "SetVisibleInView(showRays, 1, false)"
  - "ShowAxes(false)"
  - "ShowGrid(false)"
  - "px = {1, 1, 2, 3, 2, 1, 1, 2, 3, 4, 5, 4, 3, 2, 1, 1, 2, 3, 4, 5, 6, 6, 5, 4, 3, 2, 3, 4, 5, 6, 6, 5, 4, 5, 6, 6}"
  - "qy = {1, 2, 1, 1, 2, 3, 4, 3, 2, 1, 1, 2, 3, 4, 5, 6, 5, 4, 3, 2, 1, 2, 3, 4, 5, 6, 6, 5, 4, 3, 4, 5, 6, 6, 5, 6}"
  - "isRedList = {1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 0, 1, 0, 1, 0, 0, 1, 1, 0, 0, 0, 0, 1, 1, 0}"
  - "uniqList = {1, 2, 3, 4, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10, 11, 12, 13, 14, 15, 16, 17, 17, 18, 18, 19, 19, 19, 20, 21, 21, 21, 21, 21, 22, 23, 23}"
  - "curP = Element(px, step)"
  - "curQ = Element(qy, step)"
  - "curRed = Element(isRedList, step)"
  - "uniqCnt = Element(uniqList, step)"
  - "vLat = Sequence(Segment((k, 1), (k, 6)), k, 1, 6)"
  - "hLat = Sequence(Segment((1, k), (6, k)), k, 1, 6)"
  - "SetColor(vLat, \"#e2e8f0\")"
  - "SetColor(hLat, \"#e2e8f0\")"
  - "SetLineThickness(vLat, 2)"
  - "SetLineThickness(hLat, 2)"
  - "ShowLabel(vLat, false)"
  - "ShowLabel(hLat, false)"
  - "ray1 = Segment((0.6, 0.6), (6.3, 6.3))"
  - "ray2 = Segment((0.6, 1.2), (3.15, 6.3))"
  - "ray3 = Segment((1.2, 0.6), (6.3, 3.15))"
  - "ray4 = Segment((0.6, 1.8), (2.1, 6.3))"
  - "ray5 = Segment((1.8, 0.6), (6.3, 2.1))"
  - "SetColor(ray1, \"#f59e0b\")"
  - "SetColor(ray2, \"#fbbf24\")"
  - "SetColor(ray3, \"#fbbf24\")"
  - "SetColor(ray4, \"#fcd34d\")"
  - "SetColor(ray5, \"#fcd34d\")"
  - "SetLineStyle(ray1, 1)"
  - "SetLineStyle(ray2, 1)"
  - "SetLineStyle(ray3, 1)"
  - "SetLineStyle(ray4, 1)"
  - "SetLineStyle(ray5, 1)"
  - "SetLineThickness(ray1, 2)"
  - "SetLineThickness(ray2, 2)"
  - "SetLineThickness(ray3, 2)"
  - "SetLineThickness(ray4, 2)"
  - "SetLineThickness(ray5, 2)"
  - "ShowLabel(ray1, false)"
  - "ShowLabel(ray2, false)"
  - "ShowLabel(ray3, false)"
  - "ShowLabel(ray4, false)"
  - "ShowLabel(ray5, false)"
  - "SetConditionToShowObject(ray1, showRays == 1)"
  - "SetConditionToShowObject(ray2, showRays == 1)"
  - "SetConditionToShowObject(ray3, showRays == 1)"
  - "SetConditionToShowObject(ray4, showRays == 1)"
  - "SetConditionToShowObject(ray5, showRays == 1)"
  - "diagLines = Sequence(Segment((Max(1, s - 6), s - Max(1, s - 6)), (s - Max(1, s - 6), Max(1, s - 6))), s, 3, 11)"
  - "SetColor(diagLines, \"#cbd5e1\")"
  - "SetLineStyle(diagLines, 1)"
  - "SetLineThickness(diagLines, 2)"
  - "ShowLabel(diagLines, false)"
  - "pathSegs = If(step >= 2, Sequence(Segment((Element(px, k), Element(qy, k)), (Element(px, k + 1), Element(qy, k + 1))), k, 1, step - 1))"
  - "SetColor(pathSegs, \"#059669\")"
  - "SetLineThickness(pathSegs, 5)"
  - "ShowLabel(pathSegs, false)"
  - "redPts = {(1, 1), (1, 2), (1, 3), (1, 4), (1, 5), (1, 6), (2, 1), (2, 3), (2, 5), (3, 1), (3, 2), (3, 4), (3, 5), (4, 1), (4, 3), (4, 5), (5, 1), (5, 2), (5, 3), (5, 4), (5, 6), (6, 1), (6, 5)}"
  - "SetColor(redPts, \"#2563eb\")"
  - "SetPointSize(redPts, 6)"
  - "ShowLabel(redPts, false)"
  - "dupPts = {(2, 2), (2, 4), (2, 6), (3, 3), (3, 6), (4, 2), (4, 4), (4, 6), (5, 5), (6, 2), (6, 3), (6, 4), (6, 6)}"
  - "SetColor(dupPts, \"#d97706\")"
  - "SetPointStyle(dupPts, 2)"
  - "SetPointSize(dupPts, 6)"
  - "ShowLabel(dupPts, false)"
  - "HeadPt = (curP, curQ)"
  - "SetColor(HeadPt, \"#dc2626\")"
  - "SetPointSize(HeadPt, 9)"
  - "ShowLabel(HeadPt, false)"
  - "xNums = Sequence(Text(\"\" + k, (k - 0.08, 0.56), false, false), k, 1, 6)"
  - "yNums = Sequence(Text(\"\" + k, (0.58, k - 0.08), false, false), k, 1, 6)"
  - "SetColor(xNums, \"#475569\")"
  - "SetColor(yNums, \"#475569\")"
  - "lblP = Text(\"p\", (6.52, 0.54), false, true)"
  - "lblQ = Text(\"q\", (0.56, 6.52), false, true)"
  - "SetColor(lblP, \"#1e293b\")"
  - "SetColor(lblQ, \"#1e293b\")"

# --- LAB-ENHANCED-START ---
bounds: [0.22, 6.82, 0.22, 6.82]
summary: 'Cantor anti-diagonal zigzag traversal on N x N with equal-ratio rays separating reduced rationals from duplicates'
watch: ["step", "showRays", "curP", "curQ", "curRed", "uniqCnt"]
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
  - name: showRays
    type: toggle
    label: 'Show equal-ratio rays ($p/q$ constant)'
    default: 1
readouts:
  - label: 'Current Pair & Fraction'
    vars: ["curP", "curQ"]
    formula: '({curP:d}, {curQ:d}) \mapsto \frac{{curP:d}}{{curQ:d}}'
    accent: '#dc2626'
  - label: 'Status'
    vars: ["curRed"]
    cases:
      - { value: 1, text: 'Reduced ($\gcd = 1$) ✓' }
      - { value: 0, text: 'Duplicate ($\gcd > 1$ — skip) ✗' }
  - label: 'Unique Rationals Seen'
    vars: ["uniqCnt", "step"]
    formula: '{uniqCnt:d} / {step:d}'
    unit: 'unique'
    accent: '#2563eb'
presets:
  - id: diag3
    label: 'Step $3$ ($1/1,\, 1/2,\, 2/1$)'
    set: { step: 3 }
    note: 'The first two anti-diagonals ($s = 2, 3$) contain only reduced fractions.'
  - id: dup5
    label: 'Step $5$ (First dup $2/2$)'
    set: { step: 5 }
    note: 'Hollow amber $(2, 2)$ equals $2/2 = 1/1$ along the ray $q = p$ and is skipped.'
  - id: diag15
    label: 'Step $15$ (End of $s = 6$)'
    set: { step: 15 }
    note: 'The first five anti-diagonals finish in finitely many steps.'
  - id: deep28
    label: 'Step $28$ (Deep in $6\times 6$)'
    set: { step: 28 }
    note: 'Every finite pair $(p, q)$ receives a concrete finite index.'
poe:
  prompt: 'On which anti-diagonal $s = p + q$ does the zigzag encounter its very first duplicate fraction?'
  type: number
  expected: 4
  tolerance: 0
  revealNote: 'At $s = 4$, $(2, 2)$ represents $2/2 = 1/1$, the first duplicate (reached at step 5).'
missions:
  - id: first-dup
    title: 'Catch the First Duplicate'
    prompt: 'Set `step` to $5$ so the red marker lands on $(2, 2)$.'
    check: "step == 5"
    success: 'Exact! $2/2$ shares the ray of $1/1$ and is skipped when enumerating $\mathbb{Q}^+$.'
  - id: deep-scan
    title: 'Reach Deep into the Grid'
    prompt: 'Advance the traversal to at least step $28$.'
    check: "step >= 28"
    success: 'Nice! Every positive rational lies on some finite anti-diagonal.'
# --- LAB-ENHANCED-END ---
caption: 'Cantor anti-diagonal zigzag on $\mathbb{N} \times \mathbb{N}$ separating reduced rationals (solid blue) from duplicates (hollow amber)'
explain:
  - text: 'Solid blue dots have $\gcd(p, q) = 1$ (new reduced rationals).'
    color: '#2563eb'
    style: dot
    tag: 'Reduced'
  - text: 'Hollow amber dots have $\gcd(p, q) > 1$ and lie along radial equal-ratio rays.'
    color: '#d97706'
    style: dot
    tag: 'Duplicate'
  - text: 'Emerald zigzag sweeps finite anti-diagonals $p + q = s$.'
    color: '#059669'
    style: line
    tag: 'Zigzag'
  - text: 'Large red dot marks the current pair $(p, q)$ at index `step`.'
    color: '#dc2626'
    style: dot
    tag: 'Current'
    set: { step: 5 }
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
