---
uid: MK-FPKDY1
kind: pitfall
subtype: misconception
slug: pitfall-exclusive-vs-inclusive-or
status: canonical
schema_version: 2.0.0
lang: en
title_fa: دام یای شمولی و یای طردی
title_en: Pitfall - Exclusive vs Inclusive Or
aliases: []
slogan_fa: دام یای شمولی و یای طردی
slogan_en: Pitfall - Exclusive vs Inclusive Or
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
- velleman-3e#Sec1.1:p10-13
- velleman-3e#Sec1.2:p15-16
- velleman-3e#Sec1.2:p20
- velleman-3e#Sec1.2:p24
authors:
- human:arsalan-dalvand
created: '2026-12-03T20:06:37Z'
updated: '2026-12-03T20:06:37Z'
rel_requires:
- basic-logical-connectives
- de-morgans-and-algebraic-logic-laws
tags: []
---

:::pitfall[Reading "or" as "but not both"]{#pitfall}
* **Common wrong reading:** English *or* sometimes excludes the case where both statements hold, so $P \lor Q$ must be false when $P$ and $Q$ are both true.
* **Root of the error:** two meanings of *or* exist. In mathematics, *or* always means inclusive or unless specified otherwise, so $\lor$ is inclusive.
:::

---

## 1. The two meanings

The *inclusive or* means "$P$ or $Q$, or both". The *exclusive or* means "$P$ or $Q$ but not both". They differ only in the last row of the truth table, where $P$ and $Q$ are both true:

| $P$ | $Q$ | $P \lor Q$ (inclusive) | $P + Q$ (exclusive) |
| :-: | :-: | :-: | :-: |
| F | F | F | F |
| F | T | T | T |
| T | F | T | T |
| T | T | T | F |

An exclusive or needs more symbols. Velleman's Exercise 3 of §1.2 defines $P + Q$ to mean "$P$ or $Q$, but not both" and asks for an equivalent formula using only $\land$, $\lor$, $\neg$. In Example 1.2.3(1), $L \lor S$ means "John is either lucky or smart (or both)", so knowing $S$ does not force $\neg L$.

---

## 2. Safeguard

1. When you read *or* in mathematics, assume "or both" unless told otherwise.
2. When you need "but not both", write it out explicitly, as in $(B \land \neg J) \lor (J \land \neg B)$ (Example 1.1.2(3)).
3. Always check the row where both statements are true.

:::quick-check[In mathematics, is a disjunction true when both of its component statements are true?]{answer="true"}
Yes. Unless specified otherwise, mathematical *or* is inclusive, so $P \lor Q$ is true when $P$ and $Q$ are both true (Figure 1.4).
:::

See [[basic-logical-connectives]] and [[de-morgans-and-algebraic-logic-laws]].
