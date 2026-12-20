---
uid: MK-V0X4BS
kind: visual_lab
subtype: geogebra_2d
slug: supremum-and-nth-root-visual-lab
status: canonical
schema_version: 2.0.0
lang: en
title_fa: آزمایشگاه بصری سوپریمم و وجود ریشهٔ nام
title_en: Supremum and nth-Root Binomial Margin Visual Lab
aliases:
  - Supremum Epsilon Lab
  - nth Root Visual Lab
slogan_fa: نمایش هندسی مشخصهٔ اپسیلونی سوپریمم روی $\{2 - 1/n\}$ و حاشیهٔ دوجمله‌ای $y + h$ در برهان قضیهٔ ۱.۲۱ رودین
slogan_en: Geometric visualization of the epsilon-characterization of sup E and the binomial nudge y + h in Rudin Theorem 1.21
msc_primary: '26A03'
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
  - rudin-pma-3e#Sec1.10,1.21:p4-11
  - silvia-companion-1999#Sec1.2-1.3.2:p15-32
  - tao-analysis1-2023#Sec5.5-5.6:p100-108
authors:
  - human:arsalan-dalvand
created: '2026-12-06T01:20:00Z'
updated: '2026-12-06T01:20:00Z'
rel_visualizes:
  - ordered-set-and-least-upper-bound-property
  - theorem-existence-of-nth-roots
  - proof-existence-of-nth-roots
rel_requires:
  - ordered-set-and-least-upper-bound-property
  - theorem-existence-of-nth-roots
tags:
  - supremum
  - least-upper-bound
  - nth-roots
  - completeness
  - visual-lab
  - geogebra
---

:::abstract[Lab Objective and POE Cycle]
How does the least-upper-bound property ([[ordered-set-and-least-upper-bound-property]]) convert a bounded-above set into an exact real number such as $\sqrt{2}$ ([[theorem-existence-of-nth-roots]])? This lab pairs two views: the $\varepsilon$-characterization of $\sup E$ on $E = \{2 - 1/m : m \in \mathbb{N}\}$, and the explicit binomial nudge $y + h$ from [[proof-existence-of-nth-roots]] showing why $y^2 < 2$ leaves room to push $y$ upward inside $E$.
:::

---

## 1. Predict

:::question[Predict Before Touching the Controls]
1. For $E = \{2 - 1/m : m \in \mathbb{N}\}$ with $\sup E = 2$, if you shrink the tolerance to $\varepsilon = 0.15$, how large must $m$ be so that $2 - 1/m$ enters the window $(2 - \varepsilon, 2)$?
2. For $x = 2$ and $n = 2$, take $y = 1.35$ (so $y^2 = 1.8225 < 2$) and Rudin's explicit step $h = \frac{2 - y^2}{2(y + 1)}$. Predict whether $(y + h)^2$ overshoots $2$ or remains strictly below $2$.
:::

---

## 2. Observe

::::split{ratio="45:55" sticky="left"}
:::pane
Toggle between the two views with `mode` and adjust `eps` (Mode 1) or `y` (Mode 2):

1. Start at :param[Mode 1: $\sup E$ ($\varepsilon = 0.40$)]{lab="supremum-nth-root-lab" set="mode=1,eps=0.4"} — the amber window $(2 - \varepsilon, 2)$ catches the green witness point $2 - 1/m_0 \in E$ strictly above $2 - \varepsilon$.
2. Shrink to :param[Mode 1: $\varepsilon = 0.15$]{lab="supremum-nth-root-lab" set="mode=1,eps=0.15"} — the witness point automatically advances along $E$ toward $2$, confirming no $\gamma < 2$ can remain an upper bound.
3. Switch to :param[Mode 2: Nudge from $y = 1.00$]{lab="supremum-nth-root-lab" set="mode=2,y0=1.0"} — on $t \mapsto t^2$, the red vertical segment marks the gap $(y^2, 2)$, the green horizontal segment marks $h = \frac{2 - y^2}{2(y + 1)}$, and the green point $(y + h, (y + h)^2)$ lands strictly below the target line $2$.
4. Tighten to :param[Mode 2: $y = 1.35$ (near $\sqrt{2}$)]{lab="supremum-nth-root-lab" set="mode=2,y0=1.35"} — the nudge $h$ shrinks proportionally to the remaining gap $2 - y^2$, keeping $(y + h)^2 < 2$ and ruling out $y^2 < 2$ for $y = \sup E$.
:::

:::pane
```geogebra
id: "supremum-nth-root-lab"
appName: geometry
width: 800
height: 480
language: en
showToolBar: false
showAlgebraInput: false
showResetIcon: false
showZoomButtons: false
preventFocus: true
posterState: { mode: 2, y0: 1.0, eps: 0.4 }

commands:
  - "mode = Slider(1, 2, 1)"
  - "SetValue(mode, 1)"
  - "SetVisibleInView(mode, 1, false)"
  - "eps = Slider(0.05, 0.8, 0.05)"
  - "SetValue(eps, 0.4)"
  - "SetVisibleInView(eps, 1, false)"
  - "y0 = Slider(0.5, 1.4, 0.05)"
  - "SetValue(y0, 1.0)"
  - "SetVisibleInView(y0, 1, false)"
  - "ShowAxes(true)"
  - "ShowGrid(true)"
  - "epsBand: (x >= 2 - eps) && (x <= 2) && (y >= -0.15) && (y <= 1.95)"
  - "SetColor(epsBand, \"#f59e0b\")"
  - "SetFilling(epsBand, 0.13)"
  - "SetLineThickness(epsBand, 1)"
  - "ShowLabel(epsBand, false)"
  - "supWall = Segment((2, -0.15), (2, 1.95))"
  - "SetColor(supWall, \"#2563eb\")"
  - "SetLineThickness(supWall, 3)"
  - "ShowLabel(supWall, false)"
  - "baseLine = Segment((0, 0), (2.22, 0))"
  - "SetColor(baseLine, \"#475569\")"
  - "SetLineThickness(baseLine, 3)"
  - "ShowLabel(baseLine, false)"
  - "ptsE = Sequence((2 - 1/k, 0), k, 1, 24)"
  - "SetColor(ptsE, \"#334155\")"
  - "SetPointSize(ptsE, 4)"
  - "ShowLabel(ptsE, false)"
  - "SupPt = (2, 0)"
  - "SetColor(SupPt, \"#2563eb\")"
  - "SetPointSize(SupPt, 7)"
  - "ShowLabel(SupPt, false)"
  - "lblSup = Text(\"\\sup E = 2\", (1.76, 2.22), false, true)"
  - "SetColor(lblSup, \"#1d4ed8\")"
  - "winE = Segment((2 - eps, 0.85), (2, 0.85))"
  - "SetColor(winE, \"#d97706\")"
  - "SetLineThickness(winE, 6)"
  - "ShowLabel(winE, false)"
  - "thrLine = Segment((2 - eps, -0.15), (2 - eps, 1.95))"
  - "SetColor(thrLine, \"#d97706\")"
  - "SetLineStyle(thrLine, 1)"
  - "SetLineThickness(thrLine, 3)"
  - "ShowLabel(thrLine, false)"
  - "W = (2 - 1 / (floor(1 / eps) + 1), 0)"
  - "SetColor(W, \"#059669\")"
  - "SetPointSize(W, 8)"
  - "SetCaption(W, \"w\")"
  - "SetLabelMode(W, 3)"
  - "wStem = Segment(W, (x(W), 0.85))"
  - "SetColor(wStem, \"#059669\")"
  - "SetLineStyle(wStem, 1)"
  - "SetLineThickness(wStem, 3)"
  - "ShowLabel(wStem, false)"
  - "lblE = Text(\"E = \\{2 - 1/m : m \\in \\mathbb{N}\\}\", (0.08, 2.08), false, true)"
  - "lblThr = Text(\"2 - \\varepsilon\", (2 - eps - 0.34, 1.62), false, true)"
  - "SetColor(lblE, \"#1e293b\")"
  - "SetColor(lblThr, \"#b45309\")"
  - "SetConditionToShowObject(epsBand, mode == 1)"
  - "SetConditionToShowObject(supWall, mode == 1)"
  - "SetConditionToShowObject(baseLine, mode == 1)"
  - "SetConditionToShowObject(ptsE, mode == 1)"
  - "SetConditionToShowObject(SupPt, mode == 1)"
  - "SetConditionToShowObject(winE, mode == 1)"
  - "SetConditionToShowObject(thrLine, mode == 1)"
  - "SetConditionToShowObject(W, mode == 1)"
  - "SetConditionToShowObject(wStem, mode == 1)"
  - "SetConditionToShowObject(lblE, mode == 1)"
  - "SetConditionToShowObject(lblThr, mode == 1)"
  - "SetConditionToShowObject(lblSup, mode == 1)"
  - "curveF = Curve(t, t^2, t, 0, 1.62)"
  - "SetColor(curveF, \"#2563eb\")"
  - "SetLineThickness(curveF, 5)"
  - "ShowLabel(curveF, false)"
  - "targetLine = Segment((0, 2), (2.2, 2))"
  - "SetColor(targetLine, \"#dc2626\")"
  - "SetLineThickness(targetLine, 3)"
  - "SetLineStyle(targetLine, 1)"
  - "ShowLabel(targetLine, false)"
  - "h = (2 - y0^2) / (2 * (y0 + 1))"
  - "Py = (y0, y0^2)"
  - "SetColor(Py, \"#d97706\")"
  - "SetPointSize(Py, 7)"
  - "ShowLabel(Py, false)"
  - "lblPy = Text(\"(y, y^2)\", (y0 + 0.06, y0^2 - 0.04), false, true)"
  - "SetColor(lblPy, \"#b45309\")"
  - "Pstep = (y0 + h, (y0 + h)^2)"
  - "SetColor(Pstep, \"#059669\")"
  - "SetPointSize(Pstep, 7)"
  - "ShowLabel(Pstep, false)"
  - "lblPstep = Text(\"(y+h, (y+h)^2)\", (y0 + h + 0.06, (y0 + h)^2 - 0.04), false, true)"
  - "SetColor(lblPstep, \"#047857\")"
  - "Proot = (sqrt(2), 2)"
  - "SetColor(Proot, \"#7c3aed\")"
  - "SetPointSize(Proot, 6)"
  - "ShowLabel(Proot, false)"
  - "lblProot = Text(\"(\\sqrt{2}, 2)\", (sqrt(2) - 0.38, 2.24), false, true)"
  - "SetColor(lblProot, \"#6d28d9\")"
  - "boundSeg = Segment(Py, (y0 + h, 2))"
  - "SetColor(boundSeg, \"#d97706\")"
  - "SetLineStyle(boundSeg, 1)"
  - "SetLineThickness(boundSeg, 3)"
  - "ShowLabel(boundSeg, false)"
  - "gapY = Segment((0, y0^2), (0, 2))"
  - "SetColor(gapY, \"#dc2626\")"
  - "SetLineThickness(gapY, 7)"
  - "ShowLabel(gapY, false)"
  - "stepX = Segment((y0, 0), (y0 + h, 0))"
  - "SetColor(stepX, \"#059669\")"
  - "SetLineThickness(stepX, 7)"
  - "ShowLabel(stepX, false)"
  - "drop1 = Segment((y0, 0), Py)"
  - "SetColor(drop1, \"#94a3b8\")"
  - "SetLineStyle(drop1, 1)"
  - "ShowLabel(drop1, false)"
  - "drop2 = Segment((y0 + h, 0), Pstep)"
  - "SetColor(drop2, \"#059669\")"
  - "SetLineStyle(drop2, 1)"
  - "ShowLabel(drop2, false)"
  - "lblM2 = Text(\"h = \\frac{2 - y^2}{2(y + 1)} \\implies (y + h)^2 < 2\", (0.08, 2.46), false, true)"
  - "lblF = Text(\"f(t) = t^2\", (1.66, 2.42), false, true)"
  - "SetColor(lblM2, \"#1e293b\")"
  - "SetColor(lblF, \"#1d4ed8\")"
  - "SetConditionToShowObject(curveF, mode == 2)"
  - "SetConditionToShowObject(targetLine, mode == 2)"
  - "SetConditionToShowObject(Py, mode == 2)"
  - "SetConditionToShowObject(Pstep, mode == 2)"
  - "SetConditionToShowObject(Proot, mode == 2)"
  - "SetConditionToShowObject(boundSeg, mode == 2)"
  - "SetConditionToShowObject(gapY, mode == 2)"
  - "SetConditionToShowObject(stepX, mode == 2)"
  - "SetConditionToShowObject(drop1, mode == 2)"
  - "SetConditionToShowObject(drop2, mode == 2)"
  - "SetConditionToShowObject(lblM2, mode == 2)"
  - "SetConditionToShowObject(lblF, mode == 2)"
  - "SetConditionToShowObject(lblPy, mode == 2)"
  - "SetConditionToShowObject(lblPstep, mode == 2)"
  - "SetConditionToShowObject(lblProot, mode == 2)"

# --- LAB-ENHANCED-START ---
bounds: [-0.22, 2.32, -0.32, 2.90]
summary: 'Interactive epsilon-characterization of sup E and Rudin Theorem 1.21 binomial margin y + h'
watch: ["mode", "eps", "y0"]
controls:
  - name: mode
    type: segmented
    label: 'Lab View'
    default: 1
    options:
      - { value: 1, label: '1: $\sup E$' }
      - { value: 2, label: '2: Rudin nudge $y + h$' }
  - name: eps
    type: slider
    label: 'Tolerance $\varepsilon$'
    min: 0.05
    max: 0.8
    step: 0.05
    default: 0.4
    visibleWhen: "mode == 1"
  - name: y0
    type: slider
    label: 'Value $y < \sqrt{2}$'
    min: 0.5
    max: 1.4
    step: 0.05
    default: 1.0
    visibleWhen: "mode == 2"
readouts:
  - label: 'Tolerance'
    vars: ["eps"]
    visibleWhen: "mode == 1"
    formula: '\varepsilon = {eps:.2f}'
    accent: '#d97706'
  - label: 'Witness $m_0$'
    vars: ["eps"]
    visibleWhen: "mode == 1"
    formula: 'm_0 = {floor(1/eps)+1:d} \implies 2 - \frac{1}{m_0} = {2 - 1/(floor(1/eps)+1):.3f}'
    accent: '#059669'
  - label: 'Current $y$'
    vars: ["y0"]
    visibleWhen: "mode == 2"
    formula: 'y = {y0:.2f},\; y^2 = {y0*y0:.3f}'
    accent: '#d97706'
  - label: 'Binomial Nudge $h$'
    vars: ["y0"]
    visibleWhen: "mode == 2"
    formula: 'h = {(2-y0*y0)/(2*(y0+1)):.3f},\; (y+h)^2 = {(y0+(2-y0*y0)/(2*(y0+1)))^2:.3f} < 2'
    accent: '#059669'
presets:
  - id: wide-eps
    label: 'Wide ($\varepsilon=0.40$)'
    set: { mode: 1, eps: 0.4 }
    note: 'The amber band $(1.60, 2)$ captures an emerald witness in $E$.'
  - id: tight-eps
    label: 'Tight ($\varepsilon=0.15$)'
    set: { mode: 1, eps: 0.15 }
    note: 'Shrinking $\varepsilon$ pushes the witness $2 - 1/m_0$ closer to $2$.'
  - id: nudge-start
    label: 'Nudge from $y=1.00$'
    set: { mode: 2, y0: 1.0 }
    note: 'The linear upper-bound chord of slope $2(y+1)$ keeps $(y+h)^2 < 2$.'
  - id: nudge-near
    label: 'Near $\sqrt{2}$ ($y=1.35$)'
    set: { mode: 2, y0: 1.35 }
    note: 'Step $h$ shrinks with $2-y^2$, yet $(y+h)^2 < 2$ still holds strictly.'
poe:
  prompt: 'For $\varepsilon = 0.15$, what is the smallest $m_0 \in \mathbb{N}$ such that $2 - 1/m_0 > 2 - \varepsilon$?'
  type: number
  expected: 7
  tolerance: 0
  revealNote: 'Since $1/0.15 \approx 6.67$, the first integer is $m_0 = 7$ ($2 - 1/7 \approx 1.857 > 1.85$).'
missions:
  - id: eps-witness-m10
    title: 'Capture Witness for $\varepsilon \le 0.10$'
    prompt: 'In mode 1, reduce $\varepsilon \le 0.10$ so the witness jumps to $m_0 \ge 11$.'
    check: "mode == 1 && eps <= 0.1001"
    success: 'Exact! No $\gamma < 2$ can remain an upper bound of $E$.'
  - id: binomial-tight
    title: 'Margin Near $\sqrt{2}$'
    prompt: 'Switch to mode 2 and set $y$ so the vertical gap $2 - y^2 < 0.20$.'
    check: "mode == 2 && (2 - y0*y0) < 0.20"
    success: 'Nice! Even right below $\sqrt{2}$, $(y+h)^2 < 2$ still holds.'
# --- LAB-ENHANCED-END ---
caption: 'Mode 1: epsilon band and witness in $E = \{2 - 1/m\}$. Mode 2: binomial margin $(y+h)^2 < 2$ and upper-bound chord in Rudin Theorem 1.21.'
explain:
  - text: 'The amber band $(2-\varepsilon, 2)$ always traps an emerald witness $w = 2 - 1/m_0 \in E$.'
    color: '#059669'
    style: dot
    tag: 'Mode 1'
    when: 'mode == 1'
    set: { mode: 1, eps: 0.15 }
  - text: 'Vertical red gap $(y^2, 2)$ drives the horizontal step $h = \frac{2 - y^2}{2(y + 1)} < 1$.'
    color: '#dc2626'
    style: line
    tag: 'Gap'
    when: 'mode == 2'
    set: { mode: 2, y0: 1.0 }
  - text: 'Dashed amber chord of slope $2(y+1)$ shows why $(y+h)^2$ lands strictly below $2$.'
    color: '#d97706'
    style: dashed
    tag: 'Bound'
    when: 'mode == 2'
    set: { mode: 2, y0: 1.35 }
```
:::
::::

---

## 3. Explain

:::success[Mathematical Explanation]{foldable}
Both parts of the lab translate completeness into an explicit constructive margin:
1. **$\varepsilon$-Characterization of $\sup E$ (Mode 1):** An upper bound $s$ of $E$ equals $\sup E$ if and only if for every $\varepsilon > 0$ there exists $e \in E$ with $s - \varepsilon < e \le s$. For $E = \{2 - 1/m : m \in \mathbb{N}\}$ and $s = 2$, taking $m_0 = \lfloor 1/\varepsilon \rfloor + 1$ satisfies $1/m_0 < \varepsilon$, placing $2 - 1/m_0$ inside $(2 - \varepsilon, 2)$.
2. **Binomial Margin in Rudin Theorem 1.21 (Mode 2):** For $E = \{t > 0 : t^n < x\}$ and $y = \sup E$, suppose $y^n < x$. Choosing $0 < h < 1$ with
   $$
   h = \frac{x - y^n}{n(y + 1)^{n-1}}
   $$
   ensures $y + h < y + 1$, so the telescoping bound $b^n - a^n < (b - a)n b^{n-1}$ gives
   $$
   (y + h)^n - y^n < h n (y + h)^{n-1} < h n (y + 1)^{n-1} = x - y^n.
   $$
   Hence $(y + h)^n < x$, placing $y + h \in E$ strictly above $y = \sup E$, a contradiction ([[proof-existence-of-nth-roots]]).
:::
