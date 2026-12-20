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
height: 480
language: en
showToolBar: false
showAlgebraInput: false
showResetIcon: false
showZoomButtons: false
preventFocus: true
posterState: { N: 4, k: 4 }

commands:
  - "N = Slider(2, 30, 1)"
  - "SetValue(N, 3)"
  - "SetVisibleInView(N, 1, false)"
  - "k = Slider(0, 4, 1)"
  - "SetValue(k, 2)"
  - "SetVisibleInView(k, 1, false)"
  - "ShowAxes(false)"
  - "ShowGrid(false)"
  - "divLine = Segment((-0.12, 1.32), (1.10, 1.32))"
  - "SetColor(divLine, \"#cbd5e1\")"
  - "SetLineStyle(divLine, 1)"
  - "SetLineThickness(divLine, 2)"
  - "ShowLabel(divLine, false)"
  - "lblTop = Text(\"(0, 1): \\; \\mathcal{U} = \\{(1/n, 1) : n \\ge 2\\}\", (-0.11, 3.38), false, true)"
  - "SetColor(lblTop, \"#1e293b\")"
  - "escZone = Polygon((0, 1.56), (1/N, 1.56), (1/N, 2.62), (0, 2.62))"
  - "SetColor(escZone, \"#ef4444\")"
  - "SetFilling(escZone, 0.13)"
  - "SetLineThickness(escZone, 1)"
  - "ShowLabel(escZone, false)"
  - "covZone = Polygon((1/N, 1.88), (1, 1.88), (1, 2.08), (1/N, 2.08))"
  - "SetColor(covZone, \"#059669\")"
  - "SetFilling(covZone, 0.14)"
  - "SetLineThickness(covZone, 1)"
  - "ShowLabel(covZone, false)"
  - "Target = Segment((0, 2.52), (1, 2.52))"
  - "SetColor(Target, \"#475569\")"
  - "SetLineThickness(Target, 5)"
  - "ShowLabel(Target, false)"
  - "OpenL = (0, 2.52)"
  - "OpenR = (1, 2.52)"
  - "SetColor(OpenL, \"#475569\")"
  - "SetColor(OpenR, \"#475569\")"
  - "SetPointStyle(OpenL, 2)"
  - "SetPointStyle(OpenR, 2)"
  - "SetPointSize(OpenL, 6)"
  - "SetPointSize(OpenR, 6)"
  - "ShowLabel(OpenL, false)"
  - "ShowLabel(OpenR, false)"
  - "Covered = Segment((1/N, 1.98), (1, 1.98))"
  - "SetColor(Covered, \"#059669\")"
  - "SetLineThickness(Covered, 8)"
  - "ShowLabel(Covered, false)"
  - "CovL = (1/N, 1.98)"
  - "CovR = (1, 1.98)"
  - "SetColor(CovL, \"#059669\")"
  - "SetColor(CovR, \"#059669\")"
  - "SetPointStyle(CovL, 2)"
  - "SetPointStyle(CovR, 2)"
  - "SetPointSize(CovL, 6)"
  - "SetPointSize(CovR, 6)"
  - "ShowLabel(CovL, false)"
  - "ShowLabel(CovR, false)"
  - "Escaped = Segment((0, 1.66), (1/N, 1.66))"
  - "SetColor(Escaped, \"#dc2626\")"
  - "SetLineThickness(Escaped, 7)"
  - "ShowLabel(Escaped, false)"
  - "P = (1/(2*N), 2.52)"
  - "SetColor(P, \"#dc2626\")"
  - "SetPointSize(P, 7)"
  - "ShowLabel(P, false)"
  - "pDrop = Segment(P, (1/(2*N), 1.66))"
  - "SetColor(pDrop, \"#dc2626\")"
  - "SetLineStyle(pDrop, 1)"
  - "SetLineThickness(pDrop, 2)"
  - "ShowLabel(pDrop, false)"
  - "lblP = Text(\"P = 1/(2N)\", (Max(0.02, 1/(2*N) + 0.02), 2.94), false, true)"
  - "lblCov = Text(\"\\textstyle\\bigcup_{n=2}^{N} (1/n, 1) = (1/N, 1)\", (Max(0.34, 1/N + 0.04), 2.38), false, true)"
  - "lblEsc = Text(\"\\text{gap } (0, 1/N]\", (Min(0.44, 1/N + 0.04), 1.74), false, true)"
  - "SetColor(lblP, \"#b91c1c\")"
  - "SetColor(lblCov, \"#047857\")"
  - "SetColor(lblEsc, \"#b91c1c\")"
  - "lblBot = Text(\"[0, 1]: \\; I_0 \\supset I_1 \\supset \\dots \\supset I_k\", (-0.11, 1.18), false, true)"
  - "SetColor(lblBot, \"#1e293b\")"
  - "trapBand = Polygon((0.2533, -0.04), (0.4133, -0.04), (0.4133, 0.78), (0.2533, 0.78))"
  - "SetColor(trapBand, \"#7c3aed\")"
  - "SetFilling(trapBand, 0.14)"
  - "SetLineThickness(trapBand, 1)"
  - "ShowLabel(trapBand, false)"
  - "lblTrap = Text(\"G_{\\alpha_0} \\ni p\", (0.44, 0.98), false, true)"
  - "SetColor(lblTrap, \"#6d28d9\")"
  - "Box0 = Segment((0, 0.68), (1, 0.68))"
  - "SetColor(Box0, \"#1e293b\")"
  - "SetLineThickness(Box0, 6)"
  - "ShowLabel(Box0, false)"
  - "CloseL = (0, 0.68)"
  - "CloseR = (1, 0.68)"
  - "SetColor(CloseL, \"#1e293b\")"
  - "SetColor(CloseR, \"#1e293b\")"
  - "SetPointSize(CloseL, 6)"
  - "SetPointSize(CloseR, 6)"
  - "ShowLabel(CloseL, false)"
  - "ShowLabel(CloseR, false)"
  - "LimitP = (1/3, 0.68)"
  - "SetColor(LimitP, \"#7c3aed\")"
  - "SetPointSize(LimitP, 6)"
  - "ShowLabel(LimitP, false)"
  - "I1 = Segment((0, 0.51), (0.5, 0.51))"
  - "I2 = Segment((0.25, 0.35), (0.5, 0.35))"
  - "I3 = Segment((0.25, 0.19), (0.375, 0.19))"
  - "I4 = Segment((0.3125, 0.03), (0.375, 0.03))"
  - "SetColor(I1, \"#93c5fd\")"
  - "SetColor(I2, \"#93c5fd\")"
  - "SetColor(I3, \"#93c5fd\")"
  - "SetColor(I4, \"#93c5fd\")"
  - "SetLineThickness(I1, 5)"
  - "SetLineThickness(I2, 5)"
  - "SetLineThickness(I3, 5)"
  - "SetLineThickness(I4, 5)"
  - "ShowLabel(I1, false)"
  - "ShowLabel(I2, false)"
  - "ShowLabel(I3, false)"
  - "ShowLabel(I4, false)"
  - "SetConditionToShowObject(I1, k >= 1)"
  - "SetConditionToShowObject(I2, k >= 2)"
  - "SetConditionToShowObject(I3, k >= 3)"
  - "SetConditionToShowObject(I4, k >= 4)"
  - "a = If(k == 0, 0, If(k == 1, 0, If(k == 2, 0.25, If(k == 3, 0.25, 0.3125))))"
  - "b = a + 2^(-k)"
  - "yAct = If(k == 0, 0.68, If(k == 1, 0.51, If(k == 2, 0.35, If(k == 3, 0.19, 0.03))))"
  - "NestedBox = Segment((a, yAct), (b, yAct))"
  - "SetColor(NestedBox, \"#2563eb\")"
  - "SetLineThickness(NestedBox, 9)"
  - "ShowLabel(NestedBox, false)"
  - "lblI0 = Text(\"I_0\", (-0.085, 0.77), false, true)"
  - "lblI1 = Text(\"I_1\", (-0.085, 0.60), false, true)"
  - "lblI2 = Text(\"I_2\", (-0.085, 0.44), false, true)"
  - "lblI3 = Text(\"I_3\", (-0.085, 0.28), false, true)"
  - "lblI4 = Text(\"I_4\", (-0.085, 0.12), false, true)"
  - "SetColor(lblI1, \"#1d4ed8\")"
  - "SetColor(lblI2, \"#1d4ed8\")"
  - "SetColor(lblI3, \"#1d4ed8\")"
  - "SetColor(lblI4, \"#1d4ed8\")"
  - "SetConditionToShowObject(lblI1, k >= 1)"
  - "SetConditionToShowObject(lblI2, k >= 2)"
  - "SetConditionToShowObject(lblI3, k >= 3)"
  - "SetConditionToShowObject(lblI4, k >= 4)"
  - "ruler = Segment((0, -0.20), (1, -0.20))"
  - "SetColor(ruler, \"#475569\")"
  - "SetLineThickness(ruler, 2)"
  - "ShowLabel(ruler, false)"
  - "rTicks = Sequence(Segment((j/4, -0.26), (j/4, -0.14)), j, 0, 4)"
  - "SetColor(rTicks, \"#475569\")"
  - "ShowLabel(rTicks, false)"
  - "rt0 = Text(\"0\", (-0.015, -0.34), false, true)"
  - "rt1 = Text(\"1/4\", (0.222, -0.34), false, true)"
  - "rt2 = Text(\"1/2\", (0.472, -0.34), false, true)"
  - "rt3 = Text(\"3/4\", (0.722, -0.34), false, true)"
  - "rt4 = Text(\"1\", (0.985, -0.34), false, true)"

# --- LAB-ENHANCED-START ---
bounds: [-0.16, 1.14, -0.68, 3.52]
summary: 'Two-panel contrast between an infinite open cover of (0, 1) without finite subcover and nested bisection on compact [0, 1]'
watch: ["N", "k"]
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
    ticks: [0, 1, 2, 3, 4]
    play: true
    playIntervalMs: 1000
readouts:
  - label: 'Escaped point in $(0, 1)$'
    vars: ["N"]
    formula: 'P = \frac{1}{{2*N:d}} \approx {1/(2*N):.3f} \notin (\frac{1}{{N:d}}, 1)'
    accent: '#dc2626'
  - label: 'Nested interval length $|I_k|$'
    vars: ["k"]
    formula: '2^{-{k:d}} = \frac{1}{{2^k:d}} \approx {2^(-k):.4f}'
    accent: '#2563eb'
  - label: 'Trapped in $G_{\alpha_0}$?'
    vars: ["k"]
    cases:
      - { when: 'k < 4', text: 'Still wider than the open ball around $p$' }
      - { when: 'k >= 4', text: '$I_k \subset G_{\alpha_0}$ — contradiction! ✓' }
presets:
  - id: small-cover
    label: 'Subcover $N=3$'
    set: { N: 3, k: 2 }
    note: 'The red gap $(0, 1/3]$ stays uncovered, missing $P=1/6$.'
  - id: large-cover
    label: 'Grow to $N=25$'
    set: { N: 25, k: 2 }
    note: 'Even with $25$ sets, $P=1/50$ still escapes!'
  - id: deep-bisection
    label: 'Bisection $k=4$ (Trapped)'
    set: { N: 10, k: 4 }
    note: '$I_4 = [0.3125, 0.375]$ falls completely inside the violet neighborhood $G_{\alpha_0}$.'
poe:
  prompt: 'As $N$ grows from $3$ to $25$ in the cover $\{(1/n, 1)\}$, does the escaped point $P=1/(2N)$ vanish?'
  type: choice
  expected: 'no'
  options:
    - { value: 'yes', label: 'Yes, eventually all of $(0,1)$ is covered' }
    - { value: 'no', label: 'No, $0 < 1/(2N) < 1/N$ always escapes' }
  revealNote: 'For every finite $N$, the interval $(0, 1/N]$ remains uncovered.'
missions:
  - id: escape-n20
    title: 'Test the Unclosable Gap'
    prompt: 'Increase $N$ to at least $20$ and confirm the red gap shrinks without disappearing.'
    check: "N >= 20"
    success: 'Exact! The persistent gap proves $(0, 1)$ is not compact.'
  - id: shrink-box
    title: 'Trap $I_4$ Inside $G_{\alpha_0}$'
    prompt: 'Advance bisection depth to $k = 4$ until the blue interval fits inside the violet band.'
    check: "k == 4"
    success: 'Great! Shrinking diameter forces a single open set to swallow $I_k$.'
# --- LAB-ENHANCED-END ---
caption: 'Top: finite union $(1/N, 1)$ always leaves the red gap $(0, 1/N]$ and $P=1/(2N)$ uncovered. Bottom: nested bisection traps $I_k$ inside $G_{\alpha_0} \ni p$.'
explain:
  - text: 'Emerald bar (top): finite union $(1/N, 1)$, leaving red $(0, 1/N]$ uncovered.'
    color: '#059669'
    style: line
    tag: 'Cover'
  - text: 'Red point $P = 1/(2N)$ stays inside $(0, 1)$ and outside the finite subcover.'
    color: '#dc2626'
    style: dot
    tag: 'Escaped'
  - text: 'Nested blue intervals $I_0 \supset I_1 \supset \dots \supset I_k$ of length $2^{-k}$ on $[0, 1]$.'
    color: '#2563eb'
    style: line
    tag: 'Bisection'
  - text: 'Violet band $G_{\alpha_0}$ contains the common limit point $p = 1/3$ and swallows $I_4$.'
    color: '#7c3aed'
    style: square
    tag: 'Trap'
    set: { N: 10, k: 4 }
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
