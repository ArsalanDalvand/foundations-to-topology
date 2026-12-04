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

1. Start with :param[Intersection (mode 1)]{lab="venn-lab" set="mode=1"} to see $A \cap B$.
2. Switch to :param[Union (mode 2)]{lab="venn-lab" set="mode=2"} to see $A \cup B$ (inclusive or).
3. Inspect :param[Difference (mode 3)]{lab="venn-lab" set="mode=3"} to see $A \setminus B$.
4. Compare with :param[Symmetric Difference (mode 4)]{lab="venn-lab" set="mode=4"} to see $A \triangle B$.
:::

:::pane
```geogebra
id: "venn-lab"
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
  - "mode = Slider(1, 4, 1)"
  - "SetValue(mode, 1)"
  - "U = Polygon((-4.5, -3), (4.5, -3), (4.5, 3), (-4.5, 3))"
  - "SetColor(U, \"#64748b\")"
  - "SetFilling(U, 0.03)"
  - "cA = Circle((-1, 0), 2)"
  - "cB = Circle((1, 0), 2)"
  - "SetColor(cA, \"#2563eb\")"
  - "SetColor(cB, \"#dc2626\")"
  - "SetLineThickness(cA, 4)"
  - "SetLineThickness(cB, 4)"
  - "rInter: (x + 1)^2 + y^2 <= 4 && (x - 1)^2 + y^2 <= 4"
  - "rUnion: (x + 1)^2 + y^2 <= 4 || (x - 1)^2 + y^2 <= 4"
  - "rDiff: (x + 1)^2 + y^2 <= 4 && (x - 1)^2 + y^2 >= 4"
  - "rSym: ((x + 1)^2 + y^2 <= 4 && (x - 1)^2 + y^2 >= 4) || ((x - 1)^2 + y^2 <= 4 && (x + 1)^2 + y^2 >= 4)"
  - "SetColor(rInter, \"#2563eb\")"
  - "SetColor(rUnion, \"#0d9488\")"
  - "SetColor(rDiff, \"#d97706\")"
  - "SetColor(rSym, \"#7c3aed\")"
  - "SetFilling(rInter, 0.35)"
  - "SetFilling(rUnion, 0.30)"
  - "SetFilling(rDiff, 0.35)"
  - "SetFilling(rSym, 0.35)"
  - "SetConditionToShowObject(rInter, mode == 1)"
  - "SetConditionToShowObject(rUnion, mode == 2)"
  - "SetConditionToShowObject(rDiff, mode == 3)"
  - "SetConditionToShowObject(rSym, mode == 4)"
  - "Text(\"A\", (-2.3, 2.2))"
  - "Text(\"B\", (2.0, 2.2))"
  - "Text(\"U\", (-4.2, 2.5))"
  - "ZoomIn(-5, -3.5, 5, 3.5)"

caption: 'Interactive Venn diagram for intersection, union, difference, and symmetric difference'
explain:
  - 'Mode 1 shades the overlap where both conditions x in A and x in B hold.'
  - 'Mode 2 shades every point inside A, inside B, or inside both circles.'
  - 'Mode 3 removes the overlap from circle A, leaving only A \ B.'
  - 'Mode 4 removes the overlap from A union B, matching (A \ B) union (B \ A).'
```
:::
::::

---

## 3. Explain

:::success[Mathematical Explanation]{foldable}
Each shaded region corresponds directly to an elementhood test in [[set-intersection-union-and-difference]]: $A \cap B$ requires $x \in A \land x \in B$, $A \cup B$ requires $x \in A \lor x \in B$, and $A \setminus B$ requires $x \in A \land x \notin B$. Switching between Mode 2, Mode 1, and Mode 4 visually confirms why [[symmetric-difference]] satisfies $(A \cup B) \setminus (A \cap B) = (A \setminus B) \cup (B \setminus A)$, while formal proofs of general identities are carried out via logical equivalences in [[set-algebra-laws]].
:::
