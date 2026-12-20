---
uid: MK-T7TMD9
kind: visual_lab
subtype: geogebra_2d
slug: open-cover-and-bisection-visual-lab
status: canonical
schema_version: 2.0.0
lang: en
title_fa: آزمایشگاه بصری پوشش باز و دو نیم کردن کانتور-هاینه-بورل
title_en: Open Cover & Bisection Visual Lab (Heine-Borel and Finite Subcovers)
aliases:
  - Heine-Borel Visual Lab
  - Open Cover vs Bisection Lab
slogan_fa: مشاهدهٔ تفاوت پوشش باز بدون زیرپوشش متناهی روی $(0, 1)$ با مکانیسم دو نیم کردن پی‌درپی روی بازهٔ فشردهٔ $[0, 1]$
slogan_en: Interactive comparison between an infinite cover of (0, 1) without finite subcover and successive bisection on compact [0, 1]
msc_primary: '54D30'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: apply
bloom_knowledge: conceptual
dok: 2
visual_engine: "mathplot"
ggb_app: geometry
ggb_play_button: true
sources:
  - rudin-pma-3e#Sec2.31-2.41:p36-40
  - alcock-think-analysis#Sec2.9:p24-27
  - silvia-companion-1999#Thm3.3.50:p106-109
authors:
  - human:arsalan-dalvand
created: '2026-12-04T16:30:00Z'
updated: '2026-12-06T11:00:00Z'
rel_visualizes:
  - open-covers-and-compact-sets
  - theorem-k-cells-are-compact
  - theorem-heine-borel
rel_requires:
  - open-covers-and-compact-sets
  - theorem-k-cells-are-compact
tags:
  - visual-lab
  - geogebra
  - compactness
  - heine-borel
---

:::abstract[Lab Objective and POE Cycle]
Why does every open cover of $[0, 1]$ admit a finite subcover ([[theorem-k-cells-are-compact]], [[theorem-heine-borel]])? Why does $\mathcal{U} = \{(1/n, 1) : n \ge 2\}$ cover $(0, 1)$ with no finite subcover? This GeoGebra lab compares both mechanisms side by side: shrinking gaps near $0$ on $(0, 1)$ versus nested bisection on $[0, 1]$.
:::

**In plain terms:** On $(0, 1)$, open sets can crowd endlessly toward the missing endpoint $0$, leaving points uncovered for every finite cutoff $N$. On $[0, 1]$, adding the boundary endpoints closes that escape hatch, forcing nested halves to trap a shared point inside one open set.:sidenote[Alcock (§2.9, pp. 24–27) warns that a single picture shows only one finite N or k; always ask what happens for an arbitrary finite cutoff.]

---

## 1. Predict

:::question[Predict Before Adjusting the Controls]
Consider the open cover $G_n = (1/n, 1)$ ($n = 2, 3, \dots$) of $(0, 1)$. If you keep only the first $N$ sets $G_2, \dots, G_N$, which points of $(0, 1)$ stay uncovered? Why can that escape toward $0$ never survive on $[0, 1]$?
:::

---

## 2. Observe

::::split{ratio="45:55" sticky="left"}
:::pane
Step the open-cover index $N$ and bisection depth $k$ with the controls below:

1. Start at :param[Subcover $N = 3$]{lab="open-cover-lab" set="N=3"} — the union $(1/3, 1)$ leaves $(0, 1/3]$ completely uncovered.
2. Advance to :param[$N = 10$]{lab="open-cover-lab" set="N=10"} and :param[$N = 25$]{lab="open-cover-lab" set="N=25"}. The green covered segment $(1/N, 1)$ creeps toward $0$, yet $P = 1/(2N) \in (0, 1)$ escapes every finite subcollection.:sidenote[Because 0 does not belong to the open segment, no single cover set is forced to wrap around 0 and stop the sequence.]
3. Now inspect the bottom track (`k = 0..4`): start at :param[Bisection $k = 1$]{lab="open-cover-lab" set="k=1"} and step to :param[Bisection $k = 4$]{lab="open-cover-lab" set="k=4"}. If $[0, 1]$ lacked a finite subcover, one half $[a_k, b_k]$ of length $2^{-k}$ would resist finite covering at each stage. Their intersection $p \in [0, 1]$ lies in some open set $G_{\alpha_0}$ of radius $r$, which swallows $[a_k, b_k]$ once $2^{-k} < r$.
:::

:::pane
```mathplot
id: open-cover-lab
width: 800
height: 480
bounds:
- -0.16
- 1.14
- -0.58
- 3.45
equalAxes: false
showAxes: false
showGrid: false
posterState:
  N: 4
  k: 4
pdfStates:
- label: '$N = 3, k = 1$'
  set:
    N: 3
    k: 1
- label: '$N = 25, k = 4$'
  set:
    N: 25
    k: 4
regions:
- x1: 0
  x2: 1/N
  y1: 1.56
  y2: 2.66
  color: '#ef4444'
  opacity: 0.14
  stroke: '#dc2626'
  dashed: true
- x1: 1/N
  x2: 1
  y1: 1.86
  y2: 2.12
  color: '#059669'
  opacity: 0.14
- x1: 0.2533
  x2: 0.4133
  y1: -0.04
  y2: 0.78
  color: '#7c3aed'
  opacity: 0.15
  stroke: '#7c3aed'
  dashed: true
intervals:
- from: 0
  to: 1
  y: 2.52
  color: '#475569'
  openLeft: true
  openRight: true
  strokeWidth: 5
- from: 1/N
  to: 1
  y: 1.99
  color: '#059669'
  openLeft: true
  openRight: true
  strokeWidth: 7.5
- from: 0
  to: 1/N
  y: 1.66
  color: '#dc2626'
  openLeft: true
  openRight: false
  strokeWidth: 6.5
- from: 0
  to: 1
  y: 0.68
  color: '#1e293b'
  strokeWidth: 5.5
- from: 0
  to: 0.5
  y: 0.51
  color: '#93c5fd'
  strokeWidth: 4.5
  visibleWhen: k >= 1
- from: 0.25
  to: 0.5
  y: 0.35
  color: '#93c5fd'
  strokeWidth: 4.5
  visibleWhen: k >= 2
- from: 0.25
  to: 0.375
  y: 0.19
  color: '#93c5fd'
  strokeWidth: 4.5
  visibleWhen: k >= 3
- from: 0.3125
  to: 0.375
  y: 0.03
  color: '#93c5fd'
  strokeWidth: 4.5
  visibleWhen: k >= 4
segments:
- x1: -0.12
  y1: 1.32
  x2: 1.1
  y2: 1.32
  color: '#cbd5e1'
  dashed: true
  strokeWidth: 2
- x1: 1/(2*N)
  y1: 2.52
  x2: 1/(2*N)
  y2: 1.66
  color: '#dc2626'
  dashed: true
  strokeWidth: 2
- x1: 0
  y1: -0.22
  x2: 1
  y2: -0.22
  color: '#475569'
  strokeWidth: 2
repeat:
- var: j
  from: 0
  to: 4
  step: 1
  maxCount: 5
  segments:
  - x1: j/4
    y1: -0.28
    x2: j/4
    y2: -0.16
    color: '#475569'
    strokeWidth: 1.8
points:
- x: 1/(2*N)
  y: 2.52
  color: '#dc2626'
  r: 6.5
- x: 0.3333
  y: 0.68
  color: '#7c3aed'
  r: 6
labels:
- x: -0.11
  y: 3.16
  text: '$(0, 1):\; \mathcal{U} = \{(1/n, 1) : n \ge 2\}$'
  align: left
  color: '#0f172a'
  fontSize: 14
- x: max(0.08, 1/(2*N))
  y: 2.86
  text: '$P = 1/(2N)$'
  color: '#b91c1c'
  bg: true
  fontSize: 13
- x: max(0.54, 1/N + 0.25)
  y: 2.26
  text: '$\bigcup_{n=2}^{N}(1/n,1) = (1/N, 1)$'
  color: '#047857'
  bg: true
  fontSize: 13
- x: min(0.45, 1/N + 0.16)
  y: 1.56
  text: 'gap $(0, 1/N]$'
  color: '#b91c1c'
  bg: true
  fontSize: 12.5
- x: -0.11
  y: 1.08
  text: '$[0, 1]:\; I_0 \supset I_1 \supset \dots \supset I_k$'
  align: left
  color: '#0f172a'
  fontSize: 14
- x: 0.45
  y: 0.9
  text: '$G_{\alpha_0} \ni p$'
  align: left
  color: '#6d28d9'
  bg: true
  fontSize: 13
- x: -0.07
  y: 0.68
  text: '$I_0$'
  color: '#1e293b'
  fontSize: 12.5
- x: -0.07
  y: 0.51
  text: '$I_1$'
  color: '#1d4ed8'
  fontSize: 12.5
  visibleWhen: k >= 1
- x: -0.07
  y: 0.35
  text: '$I_2$'
  color: '#1d4ed8'
  fontSize: 12.5
  visibleWhen: k >= 2
- x: -0.07
  y: 0.19
  text: '$I_3$'
  color: '#1d4ed8'
  fontSize: 12.5
  visibleWhen: k >= 3
- x: -0.07
  y: 0.03
  text: '$I_4$'
  color: '#1d4ed8'
  fontSize: 12.5
  visibleWhen: k >= 4
- x: 0
  y: -0.4
  text: '$0$'
  color: '#475569'
  fontSize: 12
- x: 0.25
  y: -0.4
  text: '$1/4$'
  color: '#475569'
  fontSize: 12
- x: 0.5
  y: -0.4
  text: '$1/2$'
  color: '#475569'
  fontSize: 12
- x: 0.75
  y: -0.4
  text: '$3/4$'
  color: '#475569'
  fontSize: 12
- x: 1
  y: -0.4
  text: '$1$'
  color: '#475569'
  fontSize: 12
summary: Two-panel contrast between an infinite open cover of (0, 1) without finite subcover and nested bisection on compact [0, 1]
watch:
- N
- k
controls:
- name: N
  type: slider
  label: 'Finite subcover size $N$'
  min: 2
  max: 30
  step: 1
  default: 4
- name: k
  type: slider
  label: 'Bisection depth $k$'
  min: 0
  max: 4
  step: 1
  default: 2
  ticks:
  - 0
  - 1
  - 2
  - 3
  - 4
  play: true
  playIntervalMs: 1000
readouts:
- label: 'Escaped point in $(0, 1)$'
  vars:
  - N
  formula: 'P = \frac{1}{{2*N:d}} \approx {1/(2*N):.3f} \notin (\frac{1}{{N:d}}, 1)'
  accent: '#dc2626'
- label: 'Nested interval length $|I_k|$'
  vars:
  - k
  formula: '2^{-{k:d}} = \frac{1}{{2^k:d}} \approx {2^(-k):.4f}'
  accent: '#2563eb'
- label: 'Trapped in $G_{\alpha_0}$?'
  vars:
  - k
  cases:
  - when: k < 4
    text: 'Still wider than the open ball around $p$'
  - when: k >= 4
    text: '$I_k \subset G_{\alpha_0}$ — contradiction! ✓'
presets:
- id: small-cover
  label: 'Subcover $N=3$'
  set:
    N: 3
    k: 2
  note: 'The red gap $(0, 1/3]$ stays uncovered, missing $P=1/6$.'
- id: large-cover
  label: 'Grow to $N=25$'
  set:
    N: 25
    k: 2
  note: 'Even with $25$ sets, $P=1/50$ still escapes!'
- id: deep-bisection
  label: 'Bisection $k=4$ (Trapped)'
  set:
    N: 10
    k: 4
  note: '$I_4 = [0.3125, 0.375]$ falls completely inside the violet neighborhood $G_{\alpha_0}$.'
poe:
  prompt: 'As $N$ grows from $3$ to $25$ in the cover $\{(1/n, 1)\}$, does the escaped point $P=1/(2N)$ vanish?'
  type: choice
  expected: 'no'
  options:
  - value: 'yes'
    label: 'Yes, eventually all of $(0,1)$ is covered'
  - value: 'no'
    label: 'No, $0 < 1/(2N) < 1/N$ always escapes'
  revealNote: 'For every finite $N$, the interval $(0, 1/N]$ remains uncovered.'
missions:
- id: escape-n20
  title: Test the Unclosable Gap
  prompt: 'Increase $N$ to at least $20$ and confirm the red gap shrinks without disappearing.'
  check: N >= 20
  success: 'Exact! The persistent gap proves $(0, 1)$ is not compact.'
- id: shrink-box
  title: 'Trap $I_4$ Inside $G_{\alpha_0}$'
  prompt: 'Advance bisection depth to $k = 4$ until the blue interval fits inside the violet band.'
  check: k == 4
  success: 'Great! Shrinking diameter forces a single open set to swallow $I_k$.'
caption: 'Top: finite union $(1/N, 1)$ always leaves the red gap $(0, 1/N]$ and $P=1/(2N)$ uncovered. Bottom: nested bisection traps $I_k$ inside $G_{\alpha_0} \ni p$.'
explain:
- text: 'Emerald bar (top): finite union $(1/N, 1)$, leaving red $(0, 1/N]$ uncovered.'
  color: '#059669'
  style: line
  tag: Cover
- text: 'Red point $P = 1/(2N)$ stays inside $(0, 1)$ and outside the finite subcover.'
  color: '#dc2626'
  style: dot
  tag: Escaped
- text: 'Nested blue intervals $I_0 \supset I_1 \supset \dots \supset I_k$ of length $2^{-k}$ on $[0, 1]$.'
  color: '#2563eb'
  style: line
  tag: Bisection
- text: 'Violet band $G_{\alpha_0}$ contains the common limit point $p = 1/3$ and swallows $I_4$.'
  color: '#7c3aed'
  style: square
  tag: Trap
  set:
    N: 10
    k: 4
```
:::
::::

---

## 3. Explain

:::success[Mathematical Explanation]{foldable}
On $(0, 1)$, the boundary point $0$ is absent, so the escaped intervals $(0, 1/N]$ intersect to $\bigcap_{N=2}^\infty (0, 1/N] = \emptyset$: no trap point survives inside $(0, 1)$.

On the closed bounded interval $[0, 1]$, nested bisection forces $\bigcap_{k=0}^\infty I_k = \{p\} \subset [0, 1]$ ([[nested-intervals-and-k-cells]]). Since $p$ lies in some cover set $G_{\alpha_0} \supseteq (p - r, p + r)$, taking $2^{-k} < r$ places all of $I_k$ inside $G_{\alpha_0}$, contradicting that $I_k$ had no finite subcover ([[proof-k-cells-are-compact]]).:sidenote[Notice how the missing boundary point 0 in the top track mirrors the exact failure of Theorem 2.38 when intervals are not closed.]
:::

:::tip[30-Second Takeaway]
Every finite subcollection of $\{(1/n, 1)\}$ leaves $(0, 1/N]$ uncovered because $0$ lies outside $(0, 1)$. Closing the interval to $[0, 1]$ captures all endpoints, so nested bisection forces a shared point inside one open set—turning an impossible infinite cover into a contradiction.
:::
