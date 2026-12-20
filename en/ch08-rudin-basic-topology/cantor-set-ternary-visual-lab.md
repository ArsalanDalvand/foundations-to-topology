---
uid: MK-YBAM4G
kind: visual_lab
subtype: geogebra_2d
slug: cantor-set-ternary-visual-lab
status: canonical
schema_version: 2.0.0
lang: en
title_fa: آزمایشگاه بصری مجموعهٔ کانتور و نمایش مبنای سه
title_en: Cantor Set Ternary Visual Lab
aliases: []
slogan_fa: نمایش تعاملی مراحل حذف ثلث میانی و ارتباط نقطه‌های باقی‌مانده با نمایش سه‌تایی بدون رقم یک
slogan_en: Interactive visualization of middle-thirds removal and base-3 representations without digit 1
msc_primary: '54D30'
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
ggb_play_button: true
sources:
  - rudin-pma-3e#Sec2.44:p41-42
  - abbott-ua-2e#Sec3.1:p81-83
  - cummings-real-analysis#AppB.1:p327-328
  - steen-seebach-topology#Ex29:p57-58
authors:
  - human:arsalan-dalvand
created: '2026-12-03T23:03:31Z'
updated: '2026-12-06T10:45:00Z'
rel_visualizes:
  - cantor-set-construction-and-properties
rel_requires:
  - cantor-set-construction-and-properties
tags:
  - cantor-set
  - ternary-expansion
  - visual-lab
  - geogebra
  - stage1-english
---

:::abstract[Lab Objective and POE Cycle]
This interactive GeoGebra lab visualizes the nested stages $E_0, E_1, E_2, E_3, E_4$ of [[cantor-set-construction-and-properties]] (Rudin 2.44, pp. 41–42). Stepping through the stage slider reveals how the interval count doubles ($2^n$) while each interval length shrinks to one third ($3^{-n}$). Thus the total remaining length $(2/3)^n$ drops toward zero while every boundary endpoint stays intact.
:::

**In plain terms:** Watch each closed bar split into two outer thirds at every tick of the slider $n$, exposing the self-similar Cantor dust left behind as $n$ grows.:sidenote[Notice how every left endpoint in row $y = 4 - k$ lines up vertically with endpoints in all lower rows, showing directly why endpoints never vanish.]

---

## 1. Predict

:::question[Predict Before Touching the Controls]
At stage $E_4$, how many disjoint closed intervals remain, what is the length of each individual interval, and what fraction of the original interval $[0, 1]$ is still covered? Does the point $x = 1/3$ ever disappear as $n$ increases?
:::

---

## 2. Observe

::::split{ratio="45:55" sticky="left"}
:::pane
Step through the five stages $E_0$ through $E_4$ and track the interval count $2^n$, individual length $3^{-n}$, and total length $(2/3)^n$:

1. Start at :param[Stage $n = 0$ ($E_0 = [0, 1]$)]{lab="cantor-lab" set="n=0"} — $1$ interval of length $1$ (total length $1$).
2. Advance to :param[Stage $n = 1$ ($E_1$)]{lab="cantor-lab" set="n=1"} — removing $(1/3, 2/3)$ leaves $2$ intervals of length $1/3$ (total length $2/3$).
3. Advance to :param[Stage $n = 2$ ($E_2$)]{lab="cantor-lab" set="n=2"} — $4$ intervals of length $1/9$ (total length $4/9$).
4. Advance to :param[Stage $n = 3$ ($E_3$)]{lab="cantor-lab" set="n=3"} — $8$ intervals of length $1/27$ (total length $8/27$).
5. Advance to :param[Stage $n = 4$ ($E_4$)]{lab="cantor-lab" set="n=4"} — $16$ intervals of length $1/81$ (total length $16/81 \approx 0.1975$). Notice that $E_n$ consists of two scaled copies of $E_{n-1}$ inside $[0, 1/3]$ and $[2/3, 1]$.:sidenote[That self-similarity explains why $1/3 = 0.0222\ldots_3$ persists at the right tip of the left copy, while $2/3 = 0.2000\ldots_3$ starts the right copy.]
:::

:::pane
```geogebra
id: "cantor-lab"
appName: geometry
width: 800
height: 480
language: en
showToolBar: false
showAlgebraInput: false
showResetIcon: false
showZoomButtons: false
preventFocus: true
posterState: { n: 4 }

commands:
  - "n = Slider(0, 4, 1)"
  - "SetValue(n, 2)"
  - "SetVisibleInView(n, 1, false)"
  - "ShowAxes(false)"
  - "ShowGrid(false)"
  - "remMid = Polygon((1/3, -0.32), (2/3, -0.32), (2/3, 3.65), (1/3, 3.65))"
  - "SetColor(remMid, \"#ef4444\")"
  - "SetFilling(remMid, 0.08)"
  - "SetLineThickness(remMid, 1)"
  - "ShowLabel(remMid, false)"
  - "SetConditionToShowObject(remMid, n >= 1)"
  - "g0 = Segment((0, -0.45), (0, 4.15))"
  - "g1 = Segment((1/3, -0.45), (1/3, 4.15))"
  - "g2 = Segment((2/3, -0.45), (2/3, 4.15))"
  - "g3 = Segment((1, -0.45), (1, 4.15))"
  - "SetColor(g0, \"#cbd5e1\")"
  - "SetColor(g1, \"#cbd5e1\")"
  - "SetColor(g2, \"#cbd5e1\")"
  - "SetColor(g3, \"#cbd5e1\")"
  - "SetLineStyle(g0, 1)"
  - "SetLineStyle(g1, 1)"
  - "SetLineStyle(g2, 1)"
  - "SetLineStyle(g3, 1)"
  - "ShowLabel(g0, false)"
  - "ShowLabel(g1, false)"
  - "ShowLabel(g2, false)"
  - "ShowLabel(g3, false)"
  - "L0 = {0}"
  - "L1 = {0, 2/3}"
  - "L2 = {0, 2/9, 6/9, 8/9}"
  - "L3 = {0, 2/27, 6/27, 8/27, 18/27, 20/27, 24/27, 26/27}"
  - "L4 = {0, 2/81, 6/81, 8/81, 18/81, 20/81, 24/81, 26/81, 54/81, 56/81, 60/81, 62/81, 72/81, 74/81, 78/81, 80/81}"
  - "E0 = Sequence(Segment((Element(L0, k), 4), (Element(L0, k) + 1, 4)), k, 1, 1)"
  - "E1 = Sequence(Segment((Element(L1, k), 3), (Element(L1, k) + 1/3, 3)), k, 1, 2)"
  - "E2 = Sequence(Segment((Element(L2, k), 2), (Element(L2, k) + 1/9, 2)), k, 1, 4)"
  - "E3 = Sequence(Segment((Element(L3, k), 1), (Element(L3, k) + 1/27, 1)), k, 1, 8)"
  - "E4 = Sequence(Segment((Element(L4, k), 0), (Element(L4, k) + 1/81, 0)), k, 1, 16)"
  - "SetColor(E0, \"#1e293b\")"
  - "SetColor(E1, \"#2563eb\")"
  - "SetColor(E2, \"#0284c7\")"
  - "SetColor(E3, \"#059669\")"
  - "SetColor(E4, \"#7c3aed\")"
  - "SetLineThickness(E0, 8)"
  - "SetLineThickness(E1, 8)"
  - "SetLineThickness(E2, 8)"
  - "SetLineThickness(E3, 8)"
  - "SetLineThickness(E4, 8)"
  - "ShowLabel(E0, false)"
  - "ShowLabel(E1, false)"
  - "ShowLabel(E2, false)"
  - "ShowLabel(E3, false)"
  - "ShowLabel(E4, false)"
  - "SetConditionToShowObject(E1, n >= 1)"
  - "SetConditionToShowObject(E2, n >= 2)"
  - "SetConditionToShowObject(E3, n >= 3)"
  - "SetConditionToShowObject(E4, n >= 4)"
  - "tE0 = Text(\"E_0\", (-0.11, 4.10), false, true)"
  - "tE1 = Text(\"E_1\", (-0.11, 3.10), false, true)"
  - "tE2 = Text(\"E_2\", (-0.11, 2.10), false, true)"
  - "tE3 = Text(\"E_3\", (-0.11, 1.10), false, true)"
  - "tE4 = Text(\"E_4\", (-0.11, 0.10), false, true)"
  - "tL0 = Text(\"1\", (1.04, 4.10), false, true)"
  - "tL1 = Text(\"\\frac{2}{3}\", (1.04, 3.22), false, true)"
  - "tL2 = Text(\"\\frac{4}{9}\", (1.04, 2.22), false, true)"
  - "tL3 = Text(\"\\frac{8}{27}\", (1.04, 1.22), false, true)"
  - "tL4 = Text(\"\\frac{16}{81}\", (1.04, 0.22), false, true)"
  - "tRem = Text(\"\\small (1/3,\\, 2/3)\", (0.405, 3.45), false, true)"
  - "SetColor(tRem, \"#b91c1c\")"
  - "SetConditionToShowObject(tE1, n >= 1)"
  - "SetConditionToShowObject(tE2, n >= 2)"
  - "SetConditionToShowObject(tE3, n >= 3)"
  - "SetConditionToShowObject(tE4, n >= 4)"
  - "SetConditionToShowObject(tL1, n >= 1)"
  - "SetConditionToShowObject(tL2, n >= 2)"
  - "SetConditionToShowObject(tL3, n >= 3)"
  - "SetConditionToShowObject(tL4, n >= 4)"
  - "SetConditionToShowObject(tRem, n >= 1)"
  - "ruler = Segment((0, -0.46), (1, -0.46))"
  - "SetColor(ruler, \"#475569\")"
  - "SetLineThickness(ruler, 3)"
  - "ShowLabel(ruler, false)"
  - "rTicks = Sequence(Segment((k/9, -0.53), (k/9, -0.39)), k, 0, 9)"
  - "SetColor(rTicks, \"#475569\")"
  - "ShowLabel(rTicks, false)"
  - "rl0 = Text(\"\\small 0\", (-0.015, -0.62), false, true)"
  - "rl1 = Text(\"\\small 1/9\", (0.078, -0.62), false, true)"
  - "rl2 = Text(\"\\small 2/9\", (0.188, -0.62), false, true)"
  - "rl3 = Text(\"\\small 1/3\", (0.302, -0.62), false, true)"
  - "rl6 = Text(\"\\small 2/3\", (0.635, -0.62), false, true)"
  - "rl7 = Text(\"\\small 7/9\", (0.745, -0.62), false, true)"
  - "rl8 = Text(\"\\small 8/9\", (0.855, -0.62), false, true)"
  - "rl9 = Text(\"\\small 1\", (0.985, -0.62), false, true)"

# --- LAB-ENHANCED-START ---
bounds: [-0.16, 1.15, -1.05, 4.55]
summary: 'Interactive middle-thirds Cantor set construction E0 to E4 with ternary ruler and remaining total length'
watch: ["n"]
controls:
  - name: n
    type: slider
    label: 'Removal Stage ($n$)'
    min: 0
    max: 4
    step: 1
    default: 2
    ticks: [0, 1, 2, 3, 4]
    play: true
    playIntervalMs: 950
readouts:
  - label: 'Interval Count'
    vars: ["n"]
    formula: '2^{n:d} = {2^n:d}'
    unit: 'intervals'
    accent: '#2563eb'
  - label: 'Each Interval Length'
    vars: ["n"]
    formula: '3^{-{n:d}} = \frac{1}{{3^n:d}}'
    accent: '#059669'
  - label: 'Total Remaining Length'
    vars: ["n"]
    formula: '\left(\frac{2}{3}\right)^{n:d} \approx {(2/3)^n:.4f}'
    accent: '#7c3aed'
presets:
  - id: step-0
    label: 'Start $n=0$'
    set: { n: 0 }
    note: 'Initial interval $E_0 = [0, 1]$ with total length $1$.'
  - id: step-1
    label: 'Stage $n=1$'
    set: { n: 1 }
    note: 'Removing $(1/3, 2/3)$ leaves $2$ closed intervals of length $1/3$.'
  - id: step-2
    label: 'Stage $n=2$'
    set: { n: 2 }
    note: '$4$ intervals of length $1/9$, total length $4/9$.'
  - id: step-3
    label: 'Stage $n=3$'
    set: { n: 3 }
    note: '$8$ intervals of length $1/27$, total length $8/27 \approx 0.2963$.'
  - id: step-4
    label: 'Stage $n=4$'
    set: { n: 4 }
    note: '$16$ intervals of length $1/81$, total length $16/81 \approx 0.1975$.'
poe:
  prompt: 'At stage $E_4$, how many disjoint closed intervals remain in the Cantor set construction?'
  type: number
  expected: 16
  tolerance: 0
  revealNote: 'Each step doubles the number of intervals, leaving $2^4 = 16$ closed intervals of length $1/81$.'
missions:
  - id: stage-1
    title: 'First Middle-Third Removal'
    prompt: 'Move the slider to $n = 1$ to inspect the removal of $(1/3, 2/3)$.'
    check: "n == 1"
    success: 'Exact! The closed endpoints $1/3$ and $2/3$ remain on the vertical guides.'
  - id: stage-4
    title: 'Reach Stage $E_4$'
    prompt: 'Advance to $n = 4$ to display all 16 intervals of length $1/81$.'
    check: "n == 4"
    success: 'Great! Total length drops to $16/81 \approx 0.1975$, yet every endpoint survives.'
# --- LAB-ENHANCED-END ---
caption: 'Nested middle-thirds Cantor construction $E_0$–$E_4$ with base-3 ruler and total length readout'
explain:
  - text: 'Row $E_k$ holds $2^k$ closed intervals of length $3^{-k}$; the right column shows total length $(2/3)^k$.'
    color: '#1e293b'
    style: line
    tag: 'Row $E_k$'
    set: { n: 2 }
  - text: 'Translucent red band marks the removed open middle third $(1/3, 2/3)$.'
    color: '#ef4444'
    style: square
    tag: 'Removed'
    set: { n: 1 }
  - text: 'Dashed vertical guides highlight endpoints $0, 1/3, 2/3, 1$ preserved at every stage.'
    color: '#059669'
    style: dashed
    tag: 'Endpoints'
    set: { n: 4 }
```
:::
::::

---

## 3. Explain

:::success[Mathematical Explanation]{foldable}
At stage $n$, the surviving set $E_n$ consists of $2^n$ closed intervals of length $3^{-n}$. Its total length is $(2/3)^n \to 0$, so no open segment longer than $3^{-n}$ fits inside $E_n$. Yet every endpoint of $E_n$ lies on the boundary of a removed open middle third and is never deleted later. These endpoints accumulate at every point of $P = \bigcap_{n=1}^\infty E_n$, making $P$ compact, perfect, and uncountable ([[cantor-set-construction-and-properties]]).
:::
