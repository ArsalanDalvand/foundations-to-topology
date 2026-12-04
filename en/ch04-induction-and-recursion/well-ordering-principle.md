---
uid: MK-83N402
kind: assertion
subtype: theorem
slug: well-ordering-principle
status: canonical
schema_version: 2.0.0
lang: en
title_fa: اصل خوش‌ترتیبی
title_en: Well-Ordering Principle
aliases: []
slogan_fa: هر زیرمجموعه ناتهی از اعداد طبیعی دارای کوچکترین عضو است
slogan_en: Every nonempty subset of the natural numbers has a smallest element
msc_primary: '03B10'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: understand
bloom_knowledge: conceptual
dok: 3
verification_tier: L0_schema
sources:
  - velleman-3e#Sec6.4:p309-311
authors:
  - human:arsalan-dalvand
created: '2026-12-03T20:50:22Z'
updated: '2026-12-03T20:50:22Z'
rel_requires:
  - strategy-strong-induction
  - strategy-reexpressing-negations-and-contradiction
tags:
  - well-ordering
  - strong-induction
  - theorem
  - stage1-english
---

:::abstract[Core Message and Intuition]
The Well-Ordering Principle captures a fundamental order property of the nonnegative integers $\mathbb{N}_0$ (and positive integers $\mathbb{N}$): no nonempty subset can descend indefinitely. Velleman proves it directly from [[strategy-strong-induction]] via the contrapositive, and then applies it in contradiction proofs to select a **minimal counterexample** (Velleman §6.4, Theorem 6.4.4, p. 309).
:::

---

## 1. Formal Statement

Honoring our locked course convention (positive-integers convention in [[theory-foundations-to-topology]]), we write $\mathbb{N}_0 = \{0, 1, 2, \dots\}$ for Velleman's natural numbers and $\mathbb{N} = \{1, 2, 3, \dots\}$ for the positive integers.

:::theorem[Well-Ordering Principle (Velleman Theorem 6.4.4)]{#statement}
Suppose :hyp[$S \subseteq \mathbb{N}_0$]{#H1} and :hyp[$S \neq \emptyset$]{#H2}. Then :goal[$S$ has a smallest element]{#G}:

$$
\exists m \in S\,\forall x \in S\,(m \le x).
$$
:::

Because $\mathbb{N} = \{1, 2, 3, \dots\} \subseteq \mathbb{N}_0$, the exact same conclusion holds verbatim for every nonempty subset $S \subseteq \mathbb{N}$ (which Velleman uses directly when applying the principle to $S \subseteq \mathbb{Z}^+ = \mathbb{N}$ in Theorem 6.4.5, p. 310).

---

## 2. Boundary Analysis and Necessity of Hypotheses

* **Converse status:** If a set $S \subseteq \mathbb{N}_0$ has a smallest element $m \in S$, then trivially $S \neq \emptyset$. Thus, for subsets of $\mathbb{N}_0$ (or $\mathbb{N}$), having a smallest element is equivalent to being nonempty.
* **Necessity of `#H2` ($S \neq \emptyset$):** The empty set $\emptyset \subseteq \mathbb{N}_0$ has no elements and therefore no smallest element.
* **Necessity of `#H1` ($S \subseteq \mathbb{N}_0$):** The principle fails on $\mathbb{Z}$ (the set $\mathbb{Z}$ itself has no smallest element) and on the positive rationals $\mathbb{Q}^+ = \{q \in \mathbb{Q} \mid q > 0\}$ (for any $q \in \mathbb{Q}^+$, $q/2 \in \mathbb{Q}^+$ is strictly smaller).

---

## 3. Relationship to Strong Induction and Formal Proof

In Velleman §6.4 (p. 309), the Well-Ordering Principle is proved from [[strategy-strong-induction]] by taking the contrapositive ([[strategy-proof-by-contrapositive]]): assume $S \subseteq \mathbb{N}_0$ has no smallest element, and prove $S = \emptyset$ by showing $\forall n \in \mathbb{N}_0\,(n \notin S)$ via strong induction.

:::proof[Proof of the Well-Ordering Principle (Velleman Theorem 6.4.4)]{foldable}
Suppose $S \subseteq \mathbb{N}_0$ and $S$ does not have a smallest element. We prove that $\forall n \in \mathbb{N}_0\,(n \notin S)$, so $S = \emptyset$; by contrapositive, if $S \neq \emptyset$ then $S$ must have a smallest element.

To prove $\forall n \in \mathbb{N}_0\,(n \notin S)$, we use strong induction. Let $n \in \mathbb{N}_0$ be arbitrary and suppose that $\forall k < n\,(k \notin S)$. If $n \in S$, then $n$ would be the smallest element of $S$, contradicting our assumption that $S$ has no smallest element. Therefore $n \notin S$. $\blacksquare$
:::

In practice, many proofs that could use strong induction are phrased more concisely as contradiction proofs ([[strategy-reexpressing-negations-and-contradiction]]) using the Well-Ordering Principle: form the set $S \subseteq \mathbb{N}$ of counterexamples, choose its smallest element, and construct a strictly smaller element of $S$ (see Theorem 6.4.5 in [[strong-induction-worked-examples]]).
