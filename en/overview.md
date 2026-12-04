---
uid: MK-V7QF7D
kind: collection
subtype: roadmap
slug: overview
status: canonical
schema_version: 2.0.0
lang: en
title_fa: نقشهٔ راه کتاب مبانی منطق، برهان و نظریهٔ مجموعه‌ها
title_en: Foundations Overview - Logic, Proof Strategies, and Set Theory
aliases: []
slogan_fa: 'مسیر خودبسندهٔ منطق، استراتژی‌های برهان و نظریهٔ مجموعه‌ها (وِلمن و هالموس، فصل‌های ۱ تا ۶) به‌عنوان پیش‌نیاز کتاب رودین'
slogan_en: 'Self-contained Foundations curriculum (Velleman and Halmos, Chapters 1-6) leading into Principles of Mathematical Analysis (Rudin)'
msc_primary: '00-01'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: understand
bloom_knowledge: metacognitive
dok: 2
sources:
  - velleman-3e#Ch1-3,6
  - halmos-nst#Sec1-15,22-23
  - rudin-pma-3e#Ch1-2
authors:
  - human:arsalan-dalvand
created: '2026-12-03T19:20:01Z'
updated: '2026-12-03T19:20:01Z'
rel_requires:
  - theory-foundations-to-topology
tags:
  - overview
  - roadmap
  - stage1-english
---

:::abstract[About This Foundations Curriculum]
This 6-chapter volume builds the complete prerequisite foundation needed for rigorous Real Analysis—from sentential and quantificational logic and proof strategies (Velleman) to axiomatic set theory, functions, the Axiom of Choice, and countability (Halmos). Use the interactive chapter checklist above to study chapter by chapter and track your progress. Unified notation rules live in [[theory-foundations-to-topology]].
:::

---

## 1. Learning Path and Prerequisite Flow

```mermaid
flowchart TD
    T["Notation & Conventions"] --> C123["Chapters 1–3: Logic & Proof Strategies (Velleman)"]
    C123 --> C4["Chapter 4: Mathematical Induction & Recursion"]
    C123 --> C5["Chapter 5: Sets, Relations & Functions (Halmos)"]
    C4 --> C6["Chapter 6: Order, Choice & Countability"]
    C5 --> C6
    C4 --> R["Principles of Mathematical Analysis (Rudin Ch 1–2)"]
    C6 --> R
```

---

## 2. How to Use Foundations Based on Your Goal

::::tabs
:::tab[Full Sequential Study]
Start from Chapter 1 or jump to your current class topic using the expandable chapter cards above. Each section ends with a **Mark Read & Go to Next Section** button (or press `[` / `]`) so you can progress linearly without flipping through external books.
:::

:::tab[Proof-Writing Practice]
Focus on **Chapter 3 (Proof Strategies)** and **Chapter 4 (Induction)**. Use the **Exam Drill** button on theorems to hide the proof steps and work out the Givens/Goal scratch-work yourself before checking the formal proof.
:::

:::tab[Visual Labs & Pitfalls]
Use the **Interactive Labs** and **Exam & Pitfalls** filter chips above to revisit Venn diagrams, quantifier order labs, tromino tilings, and common logical fallacies quickly.
:::
::::

---

## 3. Ready for Real Analysis?

Once you finish Chapter 6 (countability, the Schröder–Bernstein theorem, and Cantor's theorem), move directly to our standalone Rudin volume: [[rudin-overview]].
