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
visual_engine: "microlab"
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
```microlab
id: venn-lab
widget: venn
width: 800
height: 480
posterState:
  mode: 4
pdfStates:
- label: 'Intersection $A \cap B$'
  set:
    mode: 1
- label: 'Symmetric diff $A \triangle B$'
  set:
    mode: 4
summary: Interactive Venn diagram with draggable probe point x for intersection, union, difference, and symmetric difference
watch:
- mode
- inA
- inB
- inRes
controls:
- name: mode
  type: segmented
  label: Set Operation
  default: 1
  options:
  - value: 1
    label: '$A \cap B$'
  - value: 2
    label: '$A \cup B$'
  - value: 3
    label: '$A \setminus B$'
  - value: 4
    label: '$A \triangle B$'
readouts:
- label: Selected Region
  vars:
  - mode
  cases:
  - value: 1
    text: 'Intersection $A \cap B$'
  - value: 2
    text: 'Union $A \cup B$'
  - value: 3
    text: 'Difference $A \setminus B$'
  - value: 4
    text: 'Symmetric difference $A \triangle B$'
- label: 'Probe Membership ($x$)'
  vars:
  - inA
  - inB
  - inRes
  cases:
  - when: inA == 1 && inB == 1 && inRes == 1
    text: '$x \in A, x \in B \implies x \in$ result ✓'
  - when: inA == 1 && inB == 1 && inRes == 0
    text: '$x \in A, x \in B \implies x \notin$ result ✗'
  - when: inA == 1 && inB == 0 && inRes == 1
    text: '$x \in A, x \notin B \implies x \in$ result ✓'
  - when: inA == 1 && inB == 0 && inRes == 0
    text: '$x \in A, x \notin B \implies x \notin$ result ✗'
  - when: inA == 0 && inB == 1 && inRes == 1
    text: '$x \notin A, x \in B \implies x \in$ result ✓'
  - when: inA == 0 && inB == 1 && inRes == 0
    text: '$x \notin A, x \in B \implies x \notin$ result ✗'
  - when: inA == 0 && inB == 0 && inRes == 0
    text: '$x \notin A, x \notin B \implies x \notin$ result ✗'
- label: Logical Test
  vars:
  - mode
  cases:
  - value: 1
    text: '$x \in A \;\land\; x \in B$'
  - value: 2
    text: '$x \in A \;\lor\; x \in B$'
  - value: 3
    text: '$x \in A \;\land\; x \notin B$'
  - value: 4
    text: '$(x \in A) \oplus (x \in B)$'
presets:
- id: inter
  label: '$A \cap B$'
  set:
    mode: 1
  note: 'Only the overlap common to both $A$ and $B$ is shaded.'
- id: union
  label: '$A \cup B$'
  set:
    mode: 2
  note: Both disks combined, matching inclusive logical OR.
- id: diff
  label: '$A \setminus B$'
  set:
    mode: 3
  note: 'Elements inside $A$ that are excluded from $B$.'
- id: sym
  label: '$A \triangle B$'
  set:
    mode: 4
  note: 'Elements in exactly one of $A$ or $B$ (overlap removed).'
poe:
  prompt: 'When switching from union $A \cup B$ to symmetric difference $A \triangle B$, which region disappears?'
  type: choice
  expected: inter
  options:
  - value: inter
    label: 'Only the overlap $A \cap B$'
  - value: diffA
    label: 'The crescent $A \setminus B$'
  - value: both
    label: Both outer crescents
  revealNote: '$A \triangle B = (A \cup B) \setminus (A \cap B)$, so points inside the intersection leave the shaded set.'
missions:
- id: sym-check
  title: Inspect Overlap Removal
  prompt: 'Switch to symmetric difference ($A \triangle B$) and observe the halo around $x$ inside $A \cap B$ turn red.'
  check: mode == 4
  success: 'Correct! A point in $A \cap B$ is excluded from $A \triangle B$.'
- id: drag-diff
  title: 'Locate $A \setminus B$'
  prompt: 'Select $A \setminus B$ and drag the probe point $x$ into the left crescent until its halo turns green.'
  check: mode == 3 && inRes == 1
  success: 'Nice! Inside the left crescent, $x \in A \land x \notin B$ holds.'
caption: 'Interactive Venn diagram with draggable probe point $x$ for $A \cap B$, $A \cup B$, $A \setminus B$, and $A \triangle B$'
explain:
- text: 'Overlap region where both $x \in A$ and $x \in B$ hold.'
  color: '#2563eb'
  style: square
  tag: Inter
  when: mode == 1
  set:
    mode: 1
- text: 'All points in $A$, in $B$, or in both.'
  color: '#0d9488'
  style: square
  tag: Union
  when: mode == 2
  set:
    mode: 2
- text: 'Points of $A$ outside $B$ ($x \in A \land x \notin B$).'
  color: '#d97706'
  style: square
  tag: Diff
  when: mode == 3
  set:
    mode: 3
- text: 'Points in exactly one set: $(A \setminus B) \cup (B \setminus A)$.'
  color: '#7c3aed'
  style: square
  tag: Sym
  when: mode == 4
  set:
    mode: 4
```
:::
::::

---

## 3. Explain

:::success[Mathematical Explanation]{foldable}
Each shaded region corresponds directly to an elementhood test in [[set-intersection-union-and-difference]]: $A \cap B$ requires $x \in A \land x \in B$, $A \cup B$ requires $x \in A \lor x \in B$, and $A \setminus B$ requires $x \in A \land x \notin B$. Switching between Mode 2, Mode 1, and Mode 4 visually confirms why [[symmetric-difference]] satisfies $(A \cup B) \setminus (A \cap B) = (A \setminus B) \cup (B \setminus A)$, while formal proofs of general identities are carried out via logical equivalences in [[set-algebra-laws]].
:::
