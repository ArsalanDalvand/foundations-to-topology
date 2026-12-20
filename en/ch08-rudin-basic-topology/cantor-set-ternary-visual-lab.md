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
visual_engine: "microlab"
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
```microlab
id: cantor-lab
widget: cantor
width: 800
height: 480
posterState:
  n: 4
pdfStates:
- label: '$n = 1$ (measure $2/3$)'
  set:
    n: 1
- label: '$n = 2$ (measure $4/9$)'
  set:
    n: 2
- label: '$n = 4$ (measure $16/81$)'
  set:
    n: 4
summary: Interactive middle-thirds Cantor set construction E0 to E4 with ternary ruler and remaining total length
watch:
- n
controls:
- name: n
  type: slider
  label: 'Removal Stage ($n$)'
  min: 0
  max: 5
  step: 1
  default: 2
  ticks:
  - 0
  - 1
  - 2
  - 3
  - 4
  - 5
  play: true
  playIntervalMs: 950
readouts:
- label: Interval Count
  vars:
  - n
  formula: '2^{n:d} = {2^n:d}'
  unit: intervals
  accent: '#2563eb'
- label: Each Interval Length
  vars:
  - n
  formula: '3^{-{n:d}} = \frac{1}{{3^n:d}}'
  accent: '#059669'
- label: Total Remaining Length
  vars:
  - n
  formula: '\left(\frac{2}{3}\right)^{n:d} \approx {(2/3)^n:.4f}'
  accent: '#7c3aed'
presets:
- id: step-0
  label: 'Start $n=0$'
  set:
    n: 0
  note: 'Initial interval $E_0 = [0, 1]$ with total length $1$.'
- id: step-1
  label: 'Stage $n=1$'
  set:
    n: 1
  note: 'Removing $(1/3, 2/3)$ leaves $2$ closed intervals of length $1/3$.'
- id: step-2
  label: 'Stage $n=2$'
  set:
    n: 2
  note: '$4$ intervals of length $1/9$, total length $4/9$.'
- id: step-3
  label: 'Stage $n=3$'
  set:
    n: 3
  note: '$8$ intervals of length $1/27$, total length $8/27 \approx 0.2963$.'
- id: step-4
  label: 'Stage $n=4$'
  set:
    n: 4
  note: '$16$ intervals of length $1/81$, total length $16/81 \approx 0.1975$.'
poe:
  prompt: 'At stage $E_4$, how many disjoint closed intervals remain in the Cantor set construction?'
  type: number
  expected: 16
  tolerance: 0
  revealNote: 'Each step doubles the number of intervals, leaving $2^4 = 16$ closed intervals of length $1/81$.'
missions:
- id: stage-1
  title: First Middle-Third Removal
  prompt: 'Move the slider to $n = 1$ to inspect the removal of $(1/3, 2/3)$.'
  check: n == 1
  success: 'Exact! The closed endpoints $1/3$ and $2/3$ remain on the vertical guides.'
- id: stage-4
  title: 'Reach Stage $E_4$'
  prompt: 'Advance to $n = 4$ to display all 16 intervals of length $1/81$.'
  check: n == 4
  success: 'Great! Total length drops to $16/81 \approx 0.1975$, yet every endpoint survives.'
caption: 'Nested middle-thirds Cantor construction $E_0$–$E_4$ with base-3 ruler and total length readout'
explain:
- text: 'Row $E_k$ holds $2^k$ closed intervals of length $3^{-k}$; the right column shows total length $(2/3)^k$.'
  color: '#1e293b'
  style: line
  tag: 'Row $E_k$'
  set:
    n: 2
- text: 'Translucent red band marks the removed open middle third $(1/3, 2/3)$.'
  color: '#ef4444'
  style: square
  tag: Removed
  set:
    n: 1
- text: 'Dashed vertical guides highlight endpoints $0, 1/3, 2/3, 1$ preserved at every stage.'
  color: '#059669'
  style: dashed
  tag: Endpoints
  set:
    n: 4
```
:::
::::

---

## 3. Explain

:::success[Mathematical Explanation]{foldable}
At stage $n$, the surviving set $E_n$ consists of $2^n$ closed intervals of length $3^{-n}$. Its total length is $(2/3)^n \to 0$, so no open segment longer than $3^{-n}$ fits inside $E_n$. Yet every endpoint of $E_n$ lies on the boundary of a removed open middle third and is never deleted later. These endpoints accumulate at every point of $P = \bigcap_{n=1}^\infty E_n$, making $P$ compact, perfect, and uncountable ([[cantor-set-construction-and-properties]]).
:::
