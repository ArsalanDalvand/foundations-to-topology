---
uid: MK-QWFH8Q
kind: concept
subtype: role_concept
slug: logical-equivalence
status: canonical
schema_version: 2.0.0
lang: en
title_fa: هم‌ارزی منطقی
title_en: Logical Equivalence
aliases: []
slogan_fa: هم‌ارزی منطقی
slogan_en: Logical Equivalence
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
- velleman-3e#Sec1.2:p18-20
- velleman-3e#Sec1.2:p22
authors:
- human:arsalan-dalvand
created: '2026-12-03T20:06:37Z'
updated: '2026-12-03T20:06:37Z'
rel_requires:
- truth-tables-and-tautologies
tags: []
---

:::abstract[Same truth table, same meaning]
Two formulas that look different may say the same thing. Equivalence lets us replace a complicated premise by a simpler one, as in Velleman's analysis of the "smart and lucky" argument.
:::

---

## 1. Definition

:::definition[Equivalent formulas]{#definition}
Two formulas are :cloze[equivalent]{hint="same truth value always"} if they have the same truth value no matter what statements the letters stand for and no matter what the truth values of those statements are. In truth-table terms, their columns are identical. We write $\equiv$.
:::

---

## 2. Example: reading off an equivalence

In Example 1.2.3(1), the formula $(\neg S \land L) \lor S$ is false when $S$ and $L$ are both false and true otherwise:

| $S$ | $L$ | $(\neg S \land L) \lor S$ | $L \lor S$ |
| :-: | :-: | :-: | :-: |
| F | F | F | F |
| F | T | T | T |
| T | F | T | T |
| T | T | T | T |

So $(\neg S \land L) \lor S \equiv L \lor S$. The premise says only that John is lucky or smart (or both). That explains why "John is smart, therefore he is not lucky" is invalid.

---

## 3. Substitution

Two consequences, stated by Velleman:

* Any letter in an equivalence may be replaced by a more complicated formula, and the result is still an equivalence.
* If two formulas are equivalent, one may be substituted for the other inside any expression, and the results are equivalent.

:::quick-check[Is the negation of a conjunction equivalent to the conjunction of the negations?]{answer="false"}
No. By Example 1.2.4, when $P$ is true and $Q$ is false, $\neg(P \land Q)$ is true while $\neg P \land \neg Q$ is false.
:::

See [[de-morgans-and-algebraic-logic-laws]] for the standard list.
