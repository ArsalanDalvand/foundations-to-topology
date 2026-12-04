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
authors:
  - human:arsalan-dalvand
created: '2026-12-04T16:30:00Z'
updated: '2026-12-04T16:30:00Z'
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
Why does every open cover of $[0, 1]$ admit a finite subcover ([[theorem-k-cells-are-compact]], [[theorem-heine-borel]]), whereas the cover $\mathcal{U} = \{(1/n, 1) : n \ge 2\}$ of $(0, 1)$ does not? This interactive GeoGebra lab illustrates both phenomena side by side: shrinking gaps near $x = 0$ on $(0, 1)$ and nested bisection halving $[a_k, b_k]$ toward a trap point $p \in [0, 1]$.
:::

---

## 1. Predict

:::question[Predict Before Adjusting the Controls]
Take the cover $G_n = (1/n, 1)$ for $n = 2, 3, \dots$ on $(0, 1)$. If you keep only the first $N$ open intervals $G_2, \dots, G_N$, which points of $(0, 1)$ remain uncovered? Why can that same escape to $0$ never survive on $[0, 1]$?
:::

---

## 2. Observe

::::split{ratio="45:55" sticky="left"}
:::pane
Step the open-cover index $N$ and bisection depth $k$ using the controls below:

1. Start at :param[Finite subcover N = 3]{lab="open-cover-lab" set="N=3"} — $(1/3, 1)$ misses $(0, 1/3]$ completely.
2. Expand to :param[N = 10]{lab="open-cover-lab" set="N=10"} and then :param[N = 25]{lab="open-cover-lab" set="N=25"} — the covered segment $(1/N, 1)$ creeps toward $0$, yet $x = 1/(2N) \in (0, 1)$ still escapes every finite collection!
3. Now look at the bottom track (`k = 0..4`): start at :param[Bisection stage k = 1]{lab="open-cover-lab" set="k=1"} and step to :param[k = 4]{lab="open-cover-lab" set="k=4"}. Assuming $[0, 1]$ had no finite subcover, at least one half $[a_k, b_k]$ of length $2^{-k}$ cannot be finitely covered; their Cantor intersection $p \in [0, 1]$ lands inside some $G_{\alpha_0}$ with radius $r$, trapping an entire small interval $[a_k, b_k] \subset G_{\alpha_0}$ once $2^{-k} < r$.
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

caption: 'Top: union (1/N, 1) always leaves (0, 1/N] uncovered in (0, 1). Bottom: nested bisection interval [a, b] shrinks inside a single open set.'
explain:
  - 'Green segment (top): union of G2..GN covers (1/N, 1), leaving red gap (0, 1/N].'
  - 'Red point P = 1/(2N) always lies in (0, 1) outside every finite subcollection.'
  - 'Blue interval (bottom): nested interval of length 2^(-k) eventually fits inside one open set covering its limit point.'
```
:::
::::

---

## 3. Explain

:::success[Mathematical Explanation]{foldable}
On the open set $(0, 1)$, the boundary point $0$ is missing, so the nested "escaped" intervals $(0, 1/N]$ intersect to $\bigcap_{N=2}^\infty (0, 1/N] = \emptyset$: no trap point exists inside $(0, 1)$. On the closed bounded interval $[0, 1]$, nested bisection forces $\bigcap_{k=0}^\infty I_k = \{p\} \subset [0, 1]$ ([[nested-intervals-and-k-cells]]); since $p$ belongs to at least one open cover element $G_{\alpha_0} \supseteq (p - r, p + r)$, choosing $2^{-k} < r$ puts $I_k \subseteq G_{\alpha_0}$, contradicting that $I_k$ had no finite subcover ([[proof-k-cells-are-compact]]).
:::
