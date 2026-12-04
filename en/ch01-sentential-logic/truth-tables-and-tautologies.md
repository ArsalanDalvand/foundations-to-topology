---
uid: MK-PT6F7Q
kind: concept
subtype: type_concept
slug: truth-tables-and-tautologies
status: canonical
schema_version: 2.0.0
lang: en
title_fa: جدول‌های ارزش و راست‌گوهرها
title_en: Truth Tables and Tautologies
aliases: []
slogan_fa: جدول‌های ارزش و راست‌گوهرها
slogan_en: Truth Tables and Tautologies
msc_primary: 03B05
tracks:
- pure_university
- cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: understand
bloom_knowledge: conceptual
dok: 2
sources:
- velleman-3e#Sec1.2:p15-19
- velleman-3e#Sec1.2:p22-23
authors:
- human:arsalan-dalvand
created: '2026-12-03T20:06:37Z'
updated: '2026-12-03T20:06:37Z'
rel_requires:
- basic-logical-connectives
tags: []
---

:::abstract[Computing truth values mechanically]
A truth table lists every combination of truth values of the letters in a formula and computes the formula's value row by row. It turns the validity question of [[deductive-validity-and-logical-form]] into a finite check.
:::

---

## 1. Definition

:::definition[Truth value and truth table]{#definition}
The label *true* or *false* assigned to a statement is its :cloze[truth value]{hint="T or F"}. A :cloze[truth table]{hint="all rows"} for a formula lists, in each row, one combination of truth values of its letters and the resulting value of the formula.
:::

Basic tables (Figures 1.1, 1.2, 1.4), with $F$ and $T$ listed systematically:

| $P$ | $Q$ | $P \land Q$ | $P \lor Q$ | $\neg P$ |
| :-: | :-: | :-: | :-: | :-: |
| F | F | F | F | T |
| F | T | F | T | T |
| T | F | F | T | F |
| T | T | T | T | F |

---

## 2. Tautologies and contradictions

Formulas that are always true, such as $P \lor \neg P$, are called *tautologies*. Formulas that are always false, such as $P \land \neg P$, are called *contradictions*.

In Example 1.2.6, $P \lor (Q \lor \neg P)$ is a tautology, $P \land \neg(Q \lor \neg Q)$ is a contradiction, and $P \lor \neg(Q \lor \neg Q)$ is neither.

---

## 3. Using tables

Example 1.2.1 builds $\neg(P \lor \neg Q)$ column by column; only row two ($P$ false, $Q$ true) gives true. A formula with three letters needs eight rows.

To test an argument, tabulate premises and conclusion. It is valid if every row making all premises true makes the conclusion true. For $P \lor Q$, $\neg Q$, $\therefore P$, only row three has both premises true, and there $P$ is true: valid.

:::quick-check[A formula has 3 distinct letters. Does its truth table have 8 rows?]{answer="true"}
Yes: each letter doubles the number of combinations, giving $2^3 = 8$.
:::

Next: [[logical-equivalence]].
