---
uid: MK-EF2JXK
kind: pitfall
subtype: logical_fallacy
slug: pitfall-quantifier-traps
status: canonical
schema_version: 2.0.0
lang: en
title_fa: دام‌های رایج در سورها
title_en: Common Quantifier Traps
aliases: []
slogan_fa: 'پنج خطای پرتکرار در دامنهٔ سور، متغیر آزاد، ترتیب سورها، متمایز بودن متغیرها و پخش‌پذیری'
slogan_en: 'Five recurring traps in quantifier scope, free variables, order, distinctness, and distribution'
msc_primary: '03B10'
tracks:
- pure_university
- cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: evaluate
bloom_knowledge: conceptual
dok: 3
sources:
- velleman-3e#Sec2.1:p60-65
- velleman-3e#Sec2.2:p71-75
authors:
- human:arsalan-dalvand
created: '2026-12-03T20:26:09Z'
updated: '2026-12-03T20:26:09Z'
rel_requires:
- nested-quantifiers-and-order
- quantifier-negation-laws
- quantifier-distribution-laws
tags:
- quantificational-logic
- pitfall
- quantifier-traps
- stage1-english
---

:::pitfall[Misconception - Treating Quantifiers Like Informal English Modifiers]{#pitfall}
* **Common Mistake:** Dropping parentheses around a quantifier's scope, omitting existential quantifiers on hidden relations, reversing $\forall$ and $\exists$, assuming distinct variable letters force distinct objects, or distributing $\exists$ across $\land$.
* **Root Cause:** Translating English phrasing word-for-word instead of checking binding scope, free variables, witness dependence, and truth sets (Velleman §§2.1–2.2, pp. 60–65, 71–75).
:::

---

## 1. Five Classic Quantifier Traps (Velleman §§2.1–2.2)

| Trap | Faulty Formula | Correct Form / Separation | Source |
| :--- | :--- | :--- | :--- |
| **Missing scope parentheses** | $\forall x\, P(x) \to Q(x)$ | Means $(\forall x\, P(x)) \to Q(x)$, leaving the second $x$ free; write $\forall x\,(P(x) \to Q(x))$ | p. 60 |
| **Omitting quantifiers** | $\forall x\,(P(x, y) \to M(x, z))$ for "All parents are married" | Leaves $y, z$ free ("Everyone who is a parent of $y$ is married to $z$"); write $\forall x\,(\exists y\, P(x, y) \to \exists z\, M(x, z))$ | p. 62 |
| **Swapping $\forall$ and $\exists$** | Treating $\exists y \forall x\,(x + y = 5)$ as equivalent to $\forall x \exists y\,(x + y = 5)$ | Over $\mathbb{R}$, $\forall x \exists y$ is **true** ($y = 5 - x$) while $\exists y \forall x$ is **false** | pp. 63–65 |
| **Assuming $y \neq z$ automatically** | $\exists y \exists z\,(M(x, y) \land M(x, z))$ for "$x$ is a bigamist" | Allows $y = z$; must add $y \neq z$: $\exists y \exists z\,(M(x, y) \land M(x, z) \land y \neq z)$ | p. 71 |
| **Distributing $\exists$ over $\land$** | Equating $\exists x\,(E(x) \land T(x))$ with $\exists x\, E(x) \land \exists x\, T(x)$ | Disjoint nonempty truth sets $A, B$ make the right side true and the left side false | pp. 74–75 |

---

## 2. Exam-Time Prevention Checklist

1. **Free-variable audit:** After translating an English sentence into symbols, check every variable letter; if the original sentence is not about $y$ or $z$, no free $y$ or $z$ may remain (see [[free-and-bound-variables]]).
2. **Scope and connective audit:** Always parenthesize the full scope of $\forall x$ and $\exists x$; pair bounded $\forall$ with $\to$ and bounded $\exists$ with $\land$.
3. **Distinctness audit:** Whenever a statement requires "at least two" or "exactly one" object, explicitly write $y \neq z$ (see [[existential-quantifier]]).

:::quick-check[True or False: For every pair of predicates $E(x)$ and $T(x)$, the statement $\exists x\, E(x) \land \exists x\, T(x)$ is logically equivalent to $\exists x\,(E(x) \land T(x))$.]{answer="false"}
False. Over $\mathbb{Z}$, take $E(x)$ to mean "$x > 0$" and $T(x)$ to mean "$x < 0$": both $\exists x\, E(x)$ and $\exists x\, T(x)$ are true, yet $\exists x\,(x > 0 \land x < 0)$ is false.
:::
