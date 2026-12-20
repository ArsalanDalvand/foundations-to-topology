---
uid: MK-1S19AR
kind: visual_lab
subtype: geogebra_2d
slug: venn-diagram-set-operations-lab
status: canonical
schema_version: 2.0.0
lang: en
title_fa: آزمایشگاه نمودار ون عملیات مجموعه‌ای
title_en: Venn Diagram Set Operations Lab
aliases: []
slogan_fa: کاوش دیداری اشتراک، اجتماع، تفاضل و تفاضل متقارن در نمودار ون
slogan_en: Interactive visual exploration of intersection, union, difference, and symmetric difference
msc_primary: '03E02'
tracks:
- pure_university
- cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: understand
bloom_knowledge: conceptual
dok: 2
visual_engine: geogebra
ggb_app: geometry
ggb_play_button: true
sources:
- velleman-3e#Sec1.4:p36-41
authors:
- human:arsalan-dalvand
created: '2026-12-03T20:06:37Z'
updated: '2026-12-03T20:06:37Z'
rel_visualizes:
- set-intersection-union-and-difference
- set-algebra-laws
rel_requires:
- set-intersection-union-and-difference
tags: []
---

:::abstract[Lab Objective and POE Cycle]
Venn diagrams represent the universe of discourse $U$ as a rectangle and sets $A$ and $B$ as overlapping circles (Velleman, Figures 1.7–1.11). In this interactive lab, you will predict which regions get shaded for each basic set operation, verify your prediction live, and connect the shaded geometry back to logical connectives.
:::

---

## 1. Predict

:::question[Predict Before Touching the Controls]
Before toggling the operation modes, sketch two overlapping circles $A$ and $B$ inside a universe rectangle $U$. Which regions will disappear when you switch from $A \cup B$ to $A \triangle B$, and how does $A \setminus B$ compare to $A \triangle B$?
:::

---

## 2. Observe

::::split{ratio="45:55" sticky="left"}
:::pane
Use the preset controls below to inspect all four operations from Velleman §1.4:

1. Start with :param[Intersection ($A \cap B$)]{lab="venn-lab" set="mode=1"} to see $A \cap B$.
2. Switch to :param[Union ($A \cup B$)]{lab="venn-lab" set="mode=2"} to see $A \cup B$ (inclusive or).
3. Inspect :param[Difference ($A \setminus B$)]{lab="venn-lab" set="mode=3"} to see $A \setminus B$.
4. Compare with :param[Symmetric Difference ($A \triangle B$)]{lab="venn-lab" set="mode=4"} to see $A \triangle B$.
:::

:::pane
```geogebra
id: "venn-lab"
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
posterState: { mode: 4 }

commands:
  - "mode = Slider(1, 4, 1)"
  - "SetValue(mode, 1)"
  - "SetVisibleInView(mode, 1, false)"
  - "ShowAxes(false)"
  - "ShowGrid(false)"
  - "U = Polygon((-4.5, -2.85), (4.5, -2.85), (4.5, 2.85), (-4.5, 2.85))"
  - "SetColor(U, \"#64748b\")"
  - "SetFilling(U, 0.03)"
  - "SetLineThickness(U, 3)"
  - "ShowLabel(U, false)"
  - "SetFixed(U, true, false)"
  - "cA = Circle((-1.1, 0.22), 1.95)"
  - "cB = Circle((1.1, 0.22), 1.95)"
  - "SetColor(cA, \"#2563eb\")"
  - "SetColor(cB, \"#dc2626\")"
  - "SetLineThickness(cA, 4)"
  - "SetLineThickness(cB, 4)"
  - "ShowLabel(cA, false)"
  - "ShowLabel(cB, false)"
  - "SetFixed(cA, true, false)"
  - "SetFixed(cB, true, false)"
  - "rInter: (x + 1.1)^2 + (y - 0.22)^2 <= 3.8025 && (x - 1.1)^2 + (y - 0.22)^2 <= 3.8025"
  - "rUnion: (x + 1.1)^2 + (y - 0.22)^2 <= 3.8025 || (x - 1.1)^2 + (y - 0.22)^2 <= 3.8025"
  - "rDiff: (x + 1.1)^2 + (y - 0.22)^2 <= 3.8025 && (x - 1.1)^2 + (y - 0.22)^2 >= 3.8025"
  - "rSym: ((x + 1.1)^2 + (y - 0.22)^2 <= 3.8025 && (x - 1.1)^2 + (y - 0.22)^2 >= 3.8025) || ((x - 1.1)^2 + (y - 0.22)^2 <= 3.8025 && (x + 1.1)^2 + (y - 0.22)^2 >= 3.8025)"
  - "SetColor(rInter, \"#2563eb\")"
  - "SetColor(rUnion, \"#0d9488\")"
  - "SetColor(rDiff, \"#d97706\")"
  - "SetColor(rSym, \"#7c3aed\")"
  - "SetFilling(rInter, 0.34)"
  - "SetFilling(rUnion, 0.28)"
  - "SetFilling(rDiff, 0.34)"
  - "SetFilling(rSym, 0.32)"
  - "ShowLabel(rInter, false)"
  - "ShowLabel(rUnion, false)"
  - "ShowLabel(rDiff, false)"
  - "ShowLabel(rSym, false)"
  - "SetConditionToShowObject(rInter, mode == 1)"
  - "SetConditionToShowObject(rUnion, mode == 2)"
  - "SetConditionToShowObject(rDiff, mode == 3)"
  - "SetConditionToShowObject(rSym, mode == 4)"
  - "X = (0, 0.22)"
  - "inA = If((x(X) + 1.1)^2 + (y(X) - 0.22)^2 <= 3.8025, 1, 0)"
  - "inB = If((x(X) - 1.1)^2 + (y(X) - 0.22)^2 <= 3.8025, 1, 0)"
  - "inRes = If(mode == 1, If(inA == 1 && inB == 1, 1, 0), If(mode == 2, If(inA == 1 || inB == 1, 1, 0), If(mode == 3, If(inA == 1 && inB == 0, 1, 0), If(inA + inB == 1, 1, 0))))"
  - "XHalo = Circle(X, 0.25)"
  - "SetDynamicColor(XHalo, If(inRes == 1, 0.02, 0.86), If(inRes == 1, 0.59, 0.15), If(inRes == 1, 0.41, 0.15))"
  - "SetFilling(XHalo, 0.22)"
  - "SetLineThickness(XHalo, 3)"
  - "ShowLabel(XHalo, false)"
  - "SetDynamicColor(X, If(inRes == 1, 0.02, 0.86), If(inRes == 1, 0.59, 0.15), If(inRes == 1, 0.41, 0.15))"
  - "SetPointSize(X, 7)"
  - "SetCaption(X, \"x\")"
  - "SetLabelMode(X, 3)"
  - "lblU = Text(\"U\", (-4.22, 2.38), false, true)"
  - "lblA = Text(\"A\", (-2.75, 1.98), false, true)"
  - "lblB = Text(\"B\", (2.42, 1.98), false, true)"
  - "lblM1 = Text(\"A \\cap B\", (-0.55, -2.08), false, true)"
  - "lblM2 = Text(\"A \\cup B\", (-0.55, -2.08), false, true)"
  - "lblM3 = Text(\"A \\setminus B\", (-0.72, -2.08), false, true)"
  - "lblM4 = Text(\"A \\triangle B\", (-0.65, -2.08), false, true)"
  - "SetColor(lblU, \"#475569\")"
  - "SetColor(lblA, \"#1d4ed8\")"
  - "SetColor(lblB, \"#b91c1c\")"
  - "SetColor(lblM1, \"#1d4ed8\")"
  - "SetColor(lblM2, \"#0f766e\")"
  - "SetColor(lblM3, \"#b45309\")"
  - "SetColor(lblM4, \"#6d28d9\")"
  - "SetConditionToShowObject(lblM1, mode == 1)"
  - "SetConditionToShowObject(lblM2, mode == 2)"
  - "SetConditionToShowObject(lblM3, mode == 3)"
  - "SetConditionToShowObject(lblM4, mode == 4)"

# --- LAB-ENHANCED-START ---
bounds: [-4.9, 4.9, -3.25, 3.25]
summary: 'Interactive Venn diagram with draggable probe point x for intersection, union, difference, and symmetric difference'
watch: ["mode", "inA", "inB", "inRes"]
controls:
  - name: mode
    type: segmented
    label: 'Set Operation'
    default: 1
    options:
      - { value: 1, label: '$A \cap B$' }
      - { value: 2, label: '$A \cup B$' }
      - { value: 3, label: '$A \setminus B$' }
      - { value: 4, label: '$A \triangle B$' }
readouts:
  - label: 'Selected Region'
    vars: ["mode"]
    cases:
      - { value: 1, text: 'Intersection $A \cap B$' }
      - { value: 2, text: 'Union $A \cup B$' }
      - { value: 3, text: 'Difference $A \setminus B$' }
      - { value: 4, text: 'Symmetric difference $A \triangle B$' }
  - label: 'Probe Membership ($x$)'
    vars: ["inA", "inB", "inRes"]
    cases:
      - { when: 'inA == 1 && inB == 1 && inRes == 1', text: '$x \in A, x \in B \implies x \in$ result ✓' }
      - { when: 'inA == 1 && inB == 1 && inRes == 0', text: '$x \in A, x \in B \implies x \notin$ result ✗' }
      - { when: 'inA == 1 && inB == 0 && inRes == 1', text: '$x \in A, x \notin B \implies x \in$ result ✓' }
      - { when: 'inA == 1 && inB == 0 && inRes == 0', text: '$x \in A, x \notin B \implies x \notin$ result ✗' }
      - { when: 'inA == 0 && inB == 1 && inRes == 1', text: '$x \notin A, x \in B \implies x \in$ result ✓' }
      - { when: 'inA == 0 && inB == 1 && inRes == 0', text: '$x \notin A, x \in B \implies x \notin$ result ✗' }
      - { when: 'inA == 0 && inB == 0 && inRes == 0', text: '$x \notin A, x \notin B \implies x \notin$ result ✗' }
  - label: 'Logical Test'
    vars: ["mode"]
    cases:
      - { value: 1, text: '$x \in A \;\land\; x \in B$' }
      - { value: 2, text: '$x \in A \;\lor\; x \in B$' }
      - { value: 3, text: '$x \in A \;\land\; x \notin B$' }
      - { value: 4, text: '$(x \in A) \oplus (x \in B)$' }
presets:
  - id: inter
    label: '$A \cap B$'
    set: { mode: 1 }
    note: 'Only the overlap common to both $A$ and $B$ is shaded.'
  - id: union
    label: '$A \cup B$'
    set: { mode: 2 }
    note: 'Both disks combined, matching inclusive logical OR.'
  - id: diff
    label: '$A \setminus B$'
    set: { mode: 3 }
    note: 'Elements inside $A$ that are excluded from $B$.'
  - id: sym
    label: '$A \triangle B$'
    set: { mode: 4 }
    note: 'Elements in exactly one of $A$ or $B$ (overlap removed).'
poe:
  prompt: 'When switching from union $A \cup B$ to symmetric difference $A \triangle B$, which region disappears?'
  type: choice
  expected: 'inter'
  options:
    - { value: 'inter', label: 'Only the overlap $A \cap B$' }
    - { value: 'diffA', label: 'The crescent $A \setminus B$' }
    - { value: 'both', label: 'Both outer crescents' }
  revealNote: '$A \triangle B = (A \cup B) \setminus (A \cap B)$, so points inside the intersection leave the shaded set.'
missions:
  - id: sym-check
    title: 'Inspect Overlap Removal'
    prompt: 'Switch to symmetric difference ($A \triangle B$) and observe the halo around $x$ inside $A \cap B$ turn red.'
    check: "mode == 4"
    success: 'Correct! A point in $A \cap B$ is excluded from $A \triangle B$.'
  - id: drag-diff
    title: 'Locate $A \setminus B$'
    prompt: 'Select $A \setminus B$ and drag the probe point $x$ into the left crescent until its halo turns green.'
    check: "mode == 3 && inRes == 1"
    success: 'Nice! Inside the left crescent, $x \in A \land x \notin B$ holds.'
# --- LAB-ENHANCED-END ---
caption: 'Interactive Venn diagram with draggable probe point $x$ for $A \cap B$, $A \cup B$, $A \setminus B$, and $A \triangle B$'
explain:
  - text: 'Overlap region where both $x \in A$ and $x \in B$ hold.'
    color: '#2563eb'
    style: square
    tag: 'Inter'
    when: 'mode == 1'
    set: { mode: 1 }
  - text: 'All points in $A$, in $B$, or in both.'
    color: '#0d9488'
    style: square
    tag: 'Union'
    when: 'mode == 2'
    set: { mode: 2 }
  - text: 'Points of $A$ outside $B$ ($x \in A \land x \notin B$).'
    color: '#d97706'
    style: square
    tag: 'Diff'
    when: 'mode == 3'
    set: { mode: 3 }
  - text: 'Points in exactly one set: $(A \setminus B) \cup (B \setminus A)$.'
    color: '#7c3aed'
    style: square
    tag: 'Sym'
    when: 'mode == 4'
    set: { mode: 4 }
```
:::
::::

---

## 3. Explain

:::success[Mathematical Explanation]{foldable}
Each shaded region corresponds directly to an elementhood test in [[set-intersection-union-and-difference]]: $A \cap B$ requires $x \in A \land x \in B$, $A \cup B$ requires $x \in A \lor x \in B$, and $A \setminus B$ requires $x \in A \land x \notin B$. Switching between Mode 2, Mode 1, and Mode 4 visually confirms why [[symmetric-difference]] satisfies $(A \cup B) \setminus (A \cap B) = (A \setminus B) \cup (B \setminus A)$, while formal proofs of general identities are carried out via logical equivalences in [[set-algebra-laws]].
:::
