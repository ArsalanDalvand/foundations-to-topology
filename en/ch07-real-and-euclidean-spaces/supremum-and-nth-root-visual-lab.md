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
showResetIcon: true
showZoomButtons: true
preventFocus: true

commands:
  - "mode = Slider(1, 2, 1)"
  - "SetValue(mode, 1)"
  - "eps = Slider(0.05, 0.8, 0.05)"
  - "SetValue(eps, 0.4)"
  - "y0 = Slider(0.5, 1.4, 0.05)"
  - "SetValue(y0, 1.0)"
  - "ShowAxes(true)"
  - "ShowGrid(true)"
  - "ptsE = Sequence((2 - 1/k, 0), k, 1, 20)"
  - "SetColor(ptsE, \"#475569\")"
  - "SetPointSize(ptsE, 4)"
  - "SetConditionToShowObject(ptsE, mode == 1)"
  - "supPt = (2, 0)"
  - "SetColor(supPt, \"#2563eb\")"
  - "SetPointSize(supPt, 6)"
  - "SetConditionToShowObject(supPt, mode == 1)"
  - "winE = Segment((2 - eps, 0.15), (2, 0.15))"
  - "SetColor(winE, \"#d97706\")"
  - "SetLineThickness(winE, 7)"
  - "SetConditionToShowObject(winE, mode == 1)"
  - "thrLine = Segment((2 - eps, -0.15), (2 - eps, 1.2))"
  - "SetColor(thrLine, \"#d97706\")"
  - "SetLineStyle(thrLine, 1)"
  - "SetConditionToShowObject(thrLine, mode == 1)"
  - "W = (2 - 1 / (floor(1 / eps) + 1), 0)"
  - "SetColor(W, \"#059669\")"
  - "SetPointSize(W, 6)"
  - "SetConditionToShowObject(W, mode == 1)"
  - "curveF = Curve(t, t^2, t, 0, 1.65)"
  - "SetColor(curveF, \"#2563eb\")"
  - "SetLineThickness(curveF, 5)"
  - "SetConditionToShowObject(curveF, mode == 2)"
  - "targetLine = Segment((0, 2), (2.1, 2))"
  - "SetColor(targetLine, \"#dc2626\")"
  - "SetLineThickness(targetLine, 3)"
  - "SetLineStyle(targetLine, 1)"
  - "SetConditionToShowObject(targetLine, mode == 2)"
  - "h = (2 - y0^2) / (2 * (y0 + 1))"
  - "Py = (y0, y0^2)"
  - "SetColor(Py, \"#d97706\")"
  - "SetPointSize(Py, 6)"
  - "SetConditionToShowObject(Py, mode == 2)"
  - "Pstep = (y0 + h, (y0 + h)^2)"
  - "SetColor(Pstep, \"#059669\")"
  - "SetPointSize(Pstep, 6)"
  - "SetConditionToShowObject(Pstep, mode == 2)"
  - "Proot = (sqrt(2), 2)"
  - "SetColor(Proot, \"#7c3aed\")"
  - "SetPointSize(Proot, 5)"
  - "SetConditionToShowObject(Proot, mode == 2)"
  - "gapY = Segment((0, y0^2), (0, 2))"
  - "SetColor(gapY, \"#dc2626\")"
  - "SetLineThickness(gapY, 8)"
  - "SetConditionToShowObject(gapY, mode == 2)"
  - "stepX = Segment((y0, 0), (y0 + h, 0))"
  - "SetColor(stepX, \"#059669\")"
  - "SetLineThickness(stepX, 8)"
  - "SetConditionToShowObject(stepX, mode == 2)"
  - "drop1 = Segment((y0, 0), Py)"
  - "SetColor(drop1, \"#94a3b8\")"
  - "SetLineStyle(drop1, 1)"
  - "SetConditionToShowObject(drop1, mode == 2)"
  - "drop2 = Segment((y0 + h, 0), Pstep)"
  - "SetColor(drop2, \"#059669\")"
  - "SetLineStyle(drop2, 1)"
  - "SetConditionToShowObject(drop2, mode == 2)"
  - "ZoomIn(-0.25, -0.35, 2.35, 2.45)"

# --- LAB-ENHANCED-START ---
bounds: [-0.25, 2.35, -0.35, 2.45]
summary: 'Interactive visualization of the epsilon-characterization of sup E and Rudin binomial step y + h'
watch: ["mode", "eps", "y0"]
controls:
  - name: mode
    type: segmented
    label: 'Lab View'
    default: 1
    options:
      - { value: 1, label: '1: $\sup E$' }
      - { value: 2, label: '2: Rudin $y + h$ nudge' }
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
    label: 'Chosen $y < \sqrt{2}$'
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
  - label: 'Witness index $m_0$'
    vars: ["eps"]
    visibleWhen: "mode == 1"
    formula: 'm_0 = {floor(1/eps)+1:d} \implies 2 - \frac{1}{m_0} = {2 - 1/(floor(1/eps)+1):.3f}'
    accent: '#059669'
  - label: 'Current $y$'
    vars: ["y0"]
    visibleWhen: "mode == 2"
    formula: 'y = {y0:.2f},\; y^2 = {y0*y0:.3f}'
    accent: '#d97706'
  - label: 'Binomial margin $h$'
    vars: ["y0"]
    visibleWhen: "mode == 2"
    formula: 'h = {(2-y0*y0)/(2*(y0+1)):.3f},\; (y+h)^2 = {(y0+(2-y0*y0)/(2*(y0+1)))^2:.3f} < 2'
    accent: '#059669'
presets:
  - id: wide-eps
    label: 'Wide window ($\varepsilon=0.40$)'
    set: { mode: 1, eps: 0.4 }
    note: 'The amber window $(1.60, 2)$ captures witness $2 - 1/m_0$ strictly above $2 - \varepsilon$.'
  - id: tight-eps
    label: 'Tight window ($\varepsilon=0.15$)'
    set: { mode: 1, eps: 0.15 }
    note: 'Shrinking $\varepsilon$ forces the witness closer to $2$.'
  - id: nudge-start
    label: 'Nudge from $y=1.00$'
    set: { mode: 2, y0: 1.0 }
    note: 'Even from $y = 1.0$, $(y + h)^2$ stays strictly below $2$.'
  - id: nudge-near
    label: 'Near $\sqrt{2}$ ($y=1.35$)'
    set: { mode: 2, y0: 1.35 }
    note: 'Step $h$ shrinks with $2 - y^2$, yet $(y + h)^2 < 2$ still holds.'
poe:
  prompt: 'For $\varepsilon = 0.15$, what is the smallest $m_0 \in \mathbb{N}$ such that $2 - 1/m_0 > 2 - \varepsilon$?'
  type: number
  expected: 7
  tolerance: 0
  revealNote: 'Since $1/0.15 \approx 6.67$, the first integer witness is $m_0 = 7$.'
missions:
  - id: eps-witness-m10
    title: 'Trap a witness for $\varepsilon \le 0.10$'
    prompt: 'In Mode 1, lower $\varepsilon$ to $\le 0.10$ so $m_0 \ge 11$.'
    check: "mode == 1 && eps <= 0.1001"
    success: 'Confirmed! No $\gamma < 2$ can stay an upper bound of $E$.'
  - id: binomial-tight
    title: 'Margin near $\sqrt{2}$'
    prompt: 'Switch to Mode 2 and pick $y$ so the gap $2 - y^2 < 0.20$.'
    check: "mode == 2 && (2 - y0*y0) < 0.20"
    success: 'Great! $(y+h)^2 < 2$ persists arbitrarily close to $\sqrt{2}$.'
# --- LAB-ENHANCED-END ---
caption: 'Mode 1: epsilon-witness inside $E = \{2 - 1/m\}$. Mode 2: Rudin Theorem 1.21 binomial margin $(y + h)^2 < 2$.'
explain:
  - text: 'Choosing $m_0 = \lfloor 1/\varepsilon \rfloor + 1$ guarantees $2 - 1/m_0 > 2 - \varepsilon$, proving $2 = \sup E$.'
    color: '#059669'
    style: dot
    tag: 'Mode 1'
    when: 'mode == 1'
    set: { mode: 1, eps: 0.15 }
  - text: 'The red vertical gap $(y^2, 2)$ sets the horizontal nudge $h = \frac{2 - y^2}{2(y + 1)} < 1$.'
    color: '#dc2626'
    style: line
    tag: 'Mode 2'
    when: 'mode == 2'
    set: { mode: 2, y0: 1.0 }
  - text: 'Because $(y + h)^2 - y^2 < 2h(y + 1) = 2 - y^2$, the green point $(y + h,\, (y + h)^2)$ stays strictly below $2$.'
    color: '#059669'
    style: dot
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
