---
uid: MK-3TF4HA
kind: theory
subtype: foundation
slug: theory-foundations-to-topology
status: canonical
schema_version: 2.0.0
lang: en
title_fa: چارچوب نظری و قراردادهای دوره
title_en: Foundational Theory and Conventions
aliases: []
slogan_fa: 'قراردادهای یکدست منطق، نظریهٔ مجموعه‌ها و توپولوژی متری در سراسر دوره'
slogan_en: 'Unified conventions across Velleman, Halmos, and Rudin Chapters 1-2'
msc_primary: 00-01
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: understand
bloom_knowledge: conceptual
dok: 2
conv_nat: positive_only
conv_compact: open_cover_only
conv_composition_order: right_to_left
sources:
  - velleman-3e#Preface
  - halmos-nst#Preface
  - rudin-pma-3e#Ch1-2
authors:
  - human:arsalan-dalvand
created: '2026-12-03T19:20:01Z'
updated: '2026-12-03T19:20:01Z'
tags:
  - conventions
  - foundations
  - stage1-english
---

:::abstract[Scope and Standing Conventions]
Because different mathematics textbooks use slightly different notations (for example, whether $0$ is included in $\mathbb{N}$), this page sets one consistent standard used across both *Foundations* and *Principles of Mathematical Analysis (Rudin)*.
:::

---

## 1. Unified Mathematical Conventions

Three conventions vary across the core textbooks and are fixed consistently across all chapters:

| Convention | Standard Used Here | Relation to Core Textbooks |
| :--- | :--- | :--- |
| Natural numbers | Strictly positive integers: $\mathbb{N} = \{1, 2, 3, \dots\}$ | Matches Rudin's index set $J$. Whenever zero is needed (as in Velleman or Halmos's $\omega$), we write $\mathbb{N}_0 = \{0, 1, 2, \dots\}$. |
| Compactness | Every open cover admits a finite subcover | Follows Rudin Definition 2.31 directly; Hausdorffness is proved as a property of metric spaces rather than assumed in the definition. |
| Function composition | Right-to-left evaluation: $(g \circ f)(x) = g(f(x))$ | Matches Halmos (§10) and Rudin: $f$ acts first, then $g$. |
| Subset notation | $A \subseteq B$ vs. $A \subsetneq B$ | We write $A \subseteq B$ for general subsets and $A \subsetneq B$ for proper subsets to avoid any ambiguity with $\subset$. |

---

## 2. Primary Textbooks and Scope

1. **Foundations — Chapters 1–4 (Logic, Proofs & Induction):** Based on *How to Prove It* (Velleman, 3rd ed., 2019) for sentential and quantificational logic, proof strategies, and mathematical induction.
2. **Foundations — Chapters 5–6 (Sets, Functions & Countability):** Based on *Naive Set Theory* (Halmos) for set axioms, relations, functions, the Axiom of Choice, and cardinality.
3. **Principles of Mathematical Analysis (Rudin, Chapters 1–2+):** Based on Walter Rudin's *Principles of Mathematical Analysis* (3rd ed., 1976) as the main syllabus reference, enriched with intuition, counterexamples, visual labs, and solved exercise banks.

For the full chapter-by-chapter study guides, see [[overview]] and [[rudin-overview]].
