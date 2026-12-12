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
visual_engine: geogebra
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
```geogebra
id: "open-cover-lab"
appName: geometry
width: 800
height: 440
language: en
showToolBar: false
showAlgebraInput: false
showResetIcon: true
showZoomButtons: true
preventFocus: true

commands:
  - "N = Slider(2, 25, 1)"
  - "SetValue(N, 3)"
  - "k = Slider(0, 4, 1)"
  - "SetValue(k, 2)"
  - "Target = Segment((0, 2.5), (1, 2.5))"
  - "Covered = Segment((1/N, 2.0), (1, 2.0))"
  - "Escaped = Segment((0, 1.6), (1/N, 1.6))"
  - "P = (1/(2*N), 2.5)"
  - "Box0 = Segment((0, 0.8), (1, 0.8))"
  - "a = If(k == 0, 0, If(k == 1, 0, If(k == 2, 0.25, If(k == 3, 0.25, 0.3125))))"
  - "b = a + 2^(-k)"
  - "NestedBox = Segment((a, 0.3), (b, 0.3))"
  - "SetColor(Target, \"#475569\")"
  - "SetColor(Covered, \"#059669\")"
  - "SetColor(Escaped, \"#dc2626\")"
  - "SetColor(P, \"#dc2626\")"
  - "SetColor(Box0, \"#1e293b\")"
  - "SetColor(NestedBox, \"#2563eb\")"
  - "SetLineThickness(Target, 6)"
  - "SetLineThickness(Covered, 8)"
  - "SetLineThickness(Escaped, 6)"
  - "SetLineThickness(Box0, 6)"
  - "SetLineThickness(NestedBox, 9)"
  - "ZoomIn(-0.08, -0.2, 1.08, 3.0)"

# --- LAB-ENHANCED-START ---
bounds: [-0.15, 1.15, -0.5, 1.4]
summary: 'Comparing a cover of (0, 1) with no finite subcover against nested bisection of [0, 1]'
watch: ["N", "k"]
controls:
  - name: N
    type: slider
    label: 'Finite Subcover Size $N$'
    min: 2
    max: 30
    step: 1
    default: 4
  - name: k
    type: slider
    label: 'Bisection Depth $k$'
    min: 0
    max: 4
    step: 1
    default: 2
    ticks: [0, 1, 2, 3, 4]
    play: true
    playIntervalMs: 1000
readouts:
  - label: 'Escaped witness in $(0, 1)$'
    vars: ["N"]
    formula: 'P = \frac{1}{{2*N:d}} \approx {1/(2*N):.3f} \notin (\frac{1}{{N:d}}, 1)'
    accent: '#dc2626'
  - label: 'Nested interval length'
    vars: ["k"]
    formula: '2^{-{k:d}} = \frac{1}{{2^k:d}} \approx {2^(-k):.4f}'
    accent: '#2563eb'
presets:
  - id: small-cover
    label: 'Subcover $N=3$'
    set: { N: 3, k: 2 }
    note: 'The red gap $(0, 1/3]$ remains uncovered around $P = 1/6$.'
  - id: large-cover
    label: 'Increase to $N=25$'
    set: { N: 25, k: 2 }
    note: 'Even $25$ open sets miss $P = 1/50$.'
  - id: deep-bisection
    label: 'Bisect $k=4$'
    set: { N: 10, k: 4 }
    note: 'Nested box length shrinks to $2^{-4} = 1/16$, fitting inside one open set.'
poe:
  prompt: 'As $N$ grows from $3$ to $25$ for $\{(1/n, 1)\}$, does the uncovered gap disappear?'
  type: choice
  expected: 'no'
  options:
    - { value: 'yes', label: 'Yes, $(0,1)$ is eventually covered' }
    - { value: 'no', label: 'No, $P = 1/(2N)$ always escapes' }
  revealNote: 'For every finite $N$, $(0, 1/N]$ remains outside the finite union.'
missions:
  - id: escape-n20
    title: 'Verify persistent gap'
    prompt: 'Increase $N$ to at least $20$ and verify $P$ stays uncovered.'
    check: "N >= 20"
    success: 'Confirmed! That non-vanishing gap witnesses non-compactness of $(0, 1)$.'
  - id: shrink-box
    title: 'Shrink nested box'
    prompt: 'Set bisection depth $k$ to $4$ so box length hits $2^{-4} = 0.0625$.'
    check: "k == 4"
    success: 'Great! Shrinking diameter is the engine of the Heine-Borel proof.'
# --- LAB-ENHANCED-END ---
caption: 'Top: finite union $(1/N, 1)$ always leaves red gap $(0, 1/N]$ uncovered in $(0, 1)$. Bottom: nested bisection interval $[a, b]$ shrinks inside a single open set.'
explain:
  - text: 'Green segment (top): union $G_2 \cup \dots \cup G_N$ covers $(1/N, 1)$, leaving gap $(0, 1/N]$ uncovered.'
    color: '#059669'
    style: line
    tag: 'Top'
  - text: 'Red point $P = 1/(2N)$ always lies in $(0, 1)$ outside every finite subcollection.'
    color: '#dc2626'
    style: dot
    tag: 'Witness'
  - text: 'Blue interval (bottom): nested interval of length $2^{-k}$ eventually fits inside one open set as $k$ grows.'
    color: '#2563eb'
    style: line
    tag: 'Bottom'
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
