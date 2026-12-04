---
uid: MK-XGXBFB
kind: assertion
subtype: theorem
slug: closure-of-a-set-and-supremum-membership
status: canonical
schema_version: 2.0.0
lang: en
title_fa: ۲.۲۶–۲.۲۸ — بستار مجموعه و عضویت سوپریمم در بستار
title_en: 2.26–2.28 — Closure of a Set and Supremum Membership
aliases: []
slogan_fa: بستار هر مجموعه کوچک‌ترین مجموعهٔ بستهٔ دربرگیرندهٔ آن است و سوپریمم مجموعهٔ کراندار از بالا در بستار آن قرار دارد
slogan_en: The closure is the smallest closed superset and the supremum of a bounded-above set in R lies in its closure
msc_primary: '54E35'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: analyze
bloom_knowledge: conceptual
dok: 3
verification_tier: L0_schema
sources:
  - rudin-pma-3e#Sec2.26-2.28:p35
authors:
  - human:arsalan-dalvand
created: '2026-12-03T23:03:30Z'
updated: '2026-12-03T23:03:30Z'
rel_requires:
  - open-closed-duality-and-arbitrary-unions
  - ordered-set-and-least-upper-bound-property
tags:
  - closure
  - limit-point
  - supremum
  - closed-set
  - rudin
  - stage1-english
---

:::abstract[Core Message and Intuition]
Adjoining all limit points $E'$ to a subset $E$ produces its closure $\overline{E} = E \cup E'$. Rudin proves that one pass of adjoining limit points already finishes the job: $\overline{E}$ is closed and is the smallest closed set containing $E$. In $\mathbb{R}$, this links order completeness directly to topology: the supremum of any nonempty bounded-above set always belongs to its closure, and therefore to the set itself whenever the set is closed.
:::

---

## 1. Definition of Closure and Minimality Theorem (Rudin 2.26–2.27)

:::definition[Closure of a Set]{#definition}
(Rudin 2.26, p. 35.) If $X$ is a metric space, if $E \subseteq X$, and if $E'$ denotes the set of all limit points of $E$ in $X$, then the :cloze[closure]{hint="union of E and its limit points"} of $E$ is the set
$$
\overline{E} = E \cup E'.
$$
:::

:::theorem[Characterization of the Closure]{#statement}
(Rudin Theorem 2.27, p. 35.) If :hyp[$X$ is a metric space and $E \subseteq X$]{#H1}, then:

* **(a)** :goal[$\overline{E}$ is closed]{#G1};
* **(b)** :goal[$E = \overline{E}$ if and only if $E$ is closed]{#G2};
* **(c)** :goal[$\overline{E} \subseteq F$ for every closed set $F \subseteq X$ such that $E \subseteq F$]{#G3}.

By (a) and (c), $\overline{E}$ is the **smallest closed subset of $X$ that contains $E$**.
:::

:::proof[Proof of Rudin Theorem 2.27]{foldable}
**(a)** If $p \in X$ and $p \notin \overline{E}$, then $p$ is neither a point of $E$ nor a limit point of $E$. Hence $p$ has a neighborhood $N$ which does not intersect $E$. Since $N$ is open (Theorem 2.19), every point $q \in N$ has a neighborhood $M \subseteq N$ disjoint from $E$, so $q \notin E'$ either; hence $N \cap \overline{E} = \emptyset$. The complement of $\overline{E}$ is therefore open. Hence $\overline{E}$ is closed (by Theorem 2.23).

**(b)** If $E = \overline{E}$, then (a) implies that $E$ is closed. Conversely, if $E$ is closed, then $E' \subseteq E$ by Definitions 2.18(d) and 2.26, hence $\overline{E} = E$.

**(c)** If $F$ is closed and $F \supseteq E$, then every limit point of $E$ is also a limit point of $F$, so $F \supseteq F' \supseteq E'$. Thus $F \supseteq E \cup E' = \overline{E}$.
:::

:::remark[Bergman Clarification on Part (a)]{foldable}
*Supplementary note (Bergman, Errata to p. 35):* Rudin's condensed text jumps directly from "$p$ has a neighborhood disjoint from $E$" to "$(\overline{E})^c$ is open." As expanded in the proof above (or via Bergman's equivalent limit-point argument), Theorem 2.19 guarantees that an open neighborhood disjoint from $E$ is automatically disjoint from $E'$ as well.
:::

---

## 2. Supremum Membership in the Closure (Rudin 2.28)

:::theorem[Supremum Lies in the Closure]{#theorem-2-28}
(Rudin Theorem 2.28, p. 35.) Let :hyp[$E$ be a nonempty set of real numbers which is bounded above]{#H2}, and let $y = \sup E$. Then :goal[$y \in \overline{E}$, and hence $y \in E$ if $E$ is closed]{#G4}.
:::

:::proof[Proof of Rudin Theorem 2.28]{foldable}
If $y \in E$, then $y \in \overline{E}$ immediately.

Assume $y \notin E$. For every $h > 0$, there exists a point $x \in E$ such that $y - h < x < y$, for otherwise $y - h$ would be an upper bound of $E$, contradicting $y = \sup E$. Thus every neighborhood of $y$ contains a point $x \in E$ with $x \neq y$, so $y$ is a limit point of $E$. Hence $y \in \overline{E}$.

If $E$ is closed, then $\overline{E} = E$ by Theorem 2.27(b), so $y \in E$.
:::

Compare this with [[pitfall-supremum-vs-maximum]]: an open interval $(a, b)$ has supremum $b \notin (a, b)$, yet $b \in \overline{(a, b)} = [a, b]$. When $E \subseteq \mathbb{R}$ is closed, nonempty, and bounded above, $\sup E$ is guaranteed to be a genuine **maximum** of $E$.

:::tip[Exercises Solvable Up to This Point]
Having finished open/closed duality, limit points, interior, and closure (`Sec 2.18–2.28`), you can now complete Exercises 5–9: [[rudin-ch2-ex-05]], [[rudin-ch2-ex-06]], [[rudin-ch2-ex-07]], [[rudin-ch2-ex-08]], and [[rudin-ch2-ex-09]].
:::
