---
uid: MK-WDPZZG
kind: concept
subtype: type_concept
slug: universal-quantifier
status: canonical
schema_version: 2.0.0
lang: en
title_fa: سور عمومی
title_en: Universal Quantifier
aliases: []
slogan_fa: 'بیان درستی یک گزاره برای تمام اعضای دامنهٔ بحث با نماد ∀'
slogan_en: 'Expressing that a predicate holds for every element in the universe of discourse'
msc_primary: '03B10'
tracks:
- pure_university
- cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: understand
bloom_knowledge: conceptual
dok: 2
sources:
- velleman-3e#Sec2.1:p58-61
- velleman-3e#Sec2.2:p72-74
authors:
- human:arsalan-dalvand
created: '2026-12-03T20:26:09Z'
updated: '2026-12-03T20:26:09Z'
rel_requires:
- free-and-bound-variables
- truth-sets-and-elementhood-test
- conditional-connective
tags:
- quantificational-logic
- universal-quantifier
- stage1-english
---

:::abstract[Motivation and Intuition]
A statement $P(x)$ containing a free variable $x$ may be true for some values of $x$ and false for others. To assert that $P(x)$ holds without exception across an entire universe of discourse $U$, mathematics introduces the universal quantifier $\forall$, whose upside-down "A" stands for *all* (Velleman §2.1, p. 58).
:::

---

## 1. Formal Definition

:::definition[Universal Quantifier and Bounded Form]{#definition}
Let $U$ be a universe of discourse and let $P(x)$ be a statement with free variable $x$. The :cloze[universal quantifier]{hint="asserts P(x) holds for every x in U"} $\forall$ forms the statement $\forall x\, P(x)$, read "For all $x$, $P(x)$," which is true if and only if $P(x)$ is true for every value of $x$ in $U$. Equivalently, the truth set of $P(x)$ equals the whole universe:

$$
\forall x\, P(x) \iff \{x \in U \mid P(x)\} = U.
$$

For any subset $A \subseteq U$, the **bounded universal quantifier** restricts $x$ to $A$ (Velleman §2.2, pp. 72–73):

$$
\forall x \in A\, P(x) \iff \forall x\,(x \in A \to P(x)).
$$
:::

As with [[free-and-bound-variables]], the quantifier $\forall x$ binds $x$: even when $x$ is free in $P(x)$, $x$ is bound in $\forall x\, P(x)$ and may be renamed to any fresh letter (e.g., $\forall w\, P(w)$) without changing meaning (Velleman p. 60). By scope convention, $\forall x$ applies only to the statement immediately following it, so $\forall x\, P(x) \to Q(x)$ means $(\forall x\, P(x)) \to Q(x)$, not $\forall x\,(P(x) \to Q(x))$.

---

## 2. Quick Litmus Test

1. **Truth-set check:** Does the truth set $\{x \in U \mid P(x)\}$ equal all of $U$? If even one element fails $P(x)$, then $\forall x\, P(x)$ is false.
2. **Restricted-domain form:** Phrases like "all men have brown hair" or "everything in that store is overpriced or poorly made" translate as a universal quantifier applied to a [[conditional-connective]], $\forall x\,(S(x) \to R(x))$.
3. **Vacuous truth on $\emptyset$:** If $A = \emptyset$, then $\forall x \in A\, P(x)$ is vacuously true for every predicate $P(x)$ because no $x$ satisfies $x \in \emptyset$ (Velleman §2.2, pp. 73–74; see [[pitfall-vacuous-truth]]).

---

## 3. Canonical Examples and Learner Challenge

* **Canonical examples (Velleman, Examples 2.1.1 and 2.1.2, pp. 58–61):**
  * $\forall x\,(x^2 \ge 0)$ over $\mathbb{R}$ is **true**; its truth set is all of $\mathbb{R}$.
  * $\forall x\,(x > 2 \to x^2 > 4)$ over $\mathbb{R}$ is **true**; no real number satisfies $x > 2$ with $x^2 \le 4$.
  * $\forall x\,(M(x) \to B(x))$ over all people ("All men have brown hair") is **false**, since some man does not have brown hair.
  * $A \subseteq B$ has logical form $\forall x\,(x \in A \to x \in B)$, or $\forall x \in A\,(x \in B)$ (p. 61, p. 73).
  * Over all people, $\forall x\, L(x, y)$ ("Everyone likes $y$") has $x$ bound and $y$ free; its truth value depends on $y$.
* **Vacuous example (Velleman p. 74):** $\forall x \in \emptyset\,(x \in B)$ is vacuously true, showing $\emptyset \subseteq B$ for every set $B$.

:::question[Learner-Generated Example]
Choose a predicate $P(x)$ such that $\forall x \in \mathbb{N}\, P(x)$ is true (with $\mathbb{N} = \{1, 2, 3, \dots\}$) while $\forall x \in \mathbb{R}\, P(x)$ is false.
:::
