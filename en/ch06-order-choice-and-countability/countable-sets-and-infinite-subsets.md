---
uid: MK-FHZM2E
kind: assertion
subtype: theorem
slug: countable-sets-and-infinite-subsets
status: canonical
schema_version: 2.0.0
lang: en
title_fa: مجموعه‌های شمارا و زیرمجموعه‌های نامتناهی
title_en: Countable Sets and Infinite Subsets
aliases: []
slogan_fa: هر زیرمجموعهٔ نامتناهی از یک مجموعهٔ شمارا، شماراست
slogan_en: Every infinite subset of a countable set is countable
msc_primary: '03E10'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: apply
bloom_knowledge: conceptual
dok: 3
verification_tier: L0_schema
sources:
  - halmos-nst#Sec23
  - rudin-pma-3e#Sec2.4-2.8
authors:
  - human:arsalan-dalvand
created: '2026-12-03T21:45:01Z'
updated: '2026-12-03T21:45:01Z'
rel_requires:
  - equipotence-and-dominance
  - well-ordering-principle
tags:
  - countable-sets
  - infinite-subsets
  - sequences
  - halmos
  - rudin
  - stage1-english
---

:::abstract[Core Message and Intuition]
Countable sets represent the smallest level of infinity. Aligning Rudin Definition 2.4 and Halmos §23 clarifies the terminology across textbooks, while Rudin Theorem 2.8 proves that passing to an infinite subset of a countable set never drops below countability or escapes it.
:::

---

## 1. Terminology Alignment (Rudin 2.4 vs. Halmos §23)

Under our standing positive-integers convention in [[theory-foundations-to-topology]], let $\mathbb{N} = \{1, 2, 3, \dots\}$ (Rudin's $J$) and $J_n = \{1, 2, \dots, n\}$ for $n \in \mathbb{N}$. Halmos uses $\omega = \mathbb{N}_0 = \{0, 1, 2, \dots\}$; since $\mathbb{N} \sim \mathbb{N}_0$ via $n \mapsto n - 1$, both index sets define the exact same infinite size.

:::definition[Finite, Countable, Uncountable, and At Most Countable Sets]{#definition}
Following Rudin Definition 2.4 (p. 25), for any set $A$:

1. $A$ is **finite** if $A \sim J_n$ for some $n \in \mathbb{N}$, or $A = \emptyset$.
2. $A$ is **infinite** if $A$ is not finite.
3. $A$ is **countable** (also *denumerable* or *enumerable*) if $A \sim \mathbb{N}$.
4. $A$ is **uncountable** if $A$ is neither finite nor countable.
5. $A$ is **at most countable** if $A$ is finite or countable.
:::

| Term | Rudin 2.4 (PMA 3e) | Halmos §23 (Naive Set Theory) | Dominance Form |
| :--- | :--- | :--- | :--- |
| Finite | $A = \emptyset$ or $A \sim J_n$ | $A \sim n$ for some $n \in \omega$ | $A \prec \mathbb{N}$ |
| Countably infinite | **countable** ($A \sim J$) | **countably infinite** ($A \sim \omega$) | $A \sim \mathbb{N}$ |
| Finite or countably infinite | **at most countable** | **countable** ($A \precsim \omega$) | $A \precsim \mathbb{N}$ |
| Neither finite nor countable | **uncountable** | **uncountable** | $\mathbb{N} \prec A$ |

:::remark[Sequences and Canonical Examples]{foldable}
By Rudin Definition 2.7 (p. 26), a **sequence** in $A$ is a function $f : \mathbb{N} \to A$, written $\{x_n\}$ with $x_n = f(n)$ (terms need not be distinct). A countable set is the range of a sequence of *distinct* terms. As a canonical example (Rudin Example 2.5, pp. 25–26), the set $\mathbb{Z}$ of all integers is countable via the explicit bijection $f : \mathbb{N} \to \mathbb{Z}$:
$$
f(n) = \begin{cases}
\dfrac{n}{2} & (n \text{ even}), \\[6pt]
-\dfrac{n - 1}{2} & (n \text{ odd}),
\end{cases}
$$
listing $\mathbb{Z}$ as $0, 1, -1, 2, -2, 3, -3, \dots$.
:::

---

## 2. Infinite Subsets of Countable Sets (Rudin Theorem 2.8)

:::theorem[Infinite Subset of a Countable Set]{#statement}
Suppose :hyp[$A$ is a countable set ($A \sim \mathbb{N}$)]{#H1} and :hyp[$E \subseteq A$ is an infinite subset]{#H2}. Then :goal[$E$ is countable ($E \sim \mathbb{N}$)]{#G} (Rudin Theorem 2.8, p. 26).
:::

* **Consequence for strict dominance (Halmos §23):** Every subset of an at-most-countable set is at most countable. No uncountable set can be a subset of a countable set, so countability is the smallest infinite cardinality.
* **Halmos's surjection criterion (§23):** If there exists a surjection $f : \mathbb{N}_0 \to X$, then $X$ is at most countable ($X \precsim \mathbb{N}_0$). Using [[well-ordering-principle]], choosing $g(x) = \min f^{-1}(\{x\})$ gives an injection $g : X \to \mathbb{N}_0$ without even needing [[axiom-of-choice]].

---

## 3. Formal Proof (Rudin Theorem 2.8)

:::::proof[Well-Ordering Enumeration Proof]{foldable}

::::step[Step 1: Arrange A as a Sequence of Distinct Elements]{uses="H1"}
Since $A$ is countable ($H1$), there is a bijection from $\mathbb{N}$ onto $A$, so we can arrange the elements of $A$ in a sequence $\{x_n\}_{n=1}^\infty$ of distinct elements.
::::

::::step[Step 2: Recursively Select Indices of Elements in E]{uses="H1,H2" cites="well-ordering-principle"}
Construct a strictly increasing sequence of positive integers $\{n_k\}_{k=1}^\infty$ as follows:

* Let $n_1$ be the smallest positive integer such that $x_{n_1} \in E$.
* Having chosen $n_1, \dots, n_{k-1}$ ($k = 2, 3, 4, \dots$), let $n_k$ be the smallest integer greater than $n_{k-1}$ such that $x_{n_k} \in E$.

:::warrant[Why Does Each Smallest Index Exist]
Because $E \subseteq A$ is infinite ($H2$), the set $E \setminus \{x_{n_1}, \dots, x_{n_{k-1}}\}$ is always nonempty, so the set of indices $\{n \in \mathbb{N} \mid n > n_{k-1} \text{ and } x_n \in E\}$ is a nonempty subset of $\mathbb{N}$ and has a least element by [[well-ordering-principle]].
:::
::::

::::step[Step 3: Verify the Bijection Between N and E]{uses="H1,H2" proves="G"}
Define $f : \mathbb{N} \to E$ by $f(k) = x_{n_k}$ for $k = 1, 2, 3, \dots$. Since $n_1 < n_2 < \dots$ and the terms $\{x_n\}$ are distinct, $f$ is one-to-one.

Moreover, for any $y \in E$, we have $y = x_m$ for some $m \in \mathbb{N}$; at most $m - 1$ elements of $E$ have smaller indices, so $m = n_k$ for some $k \le m$, showing $f$ maps $\mathbb{N}$ onto $E$. Thus $E \sim \mathbb{N}$, so $E$ is countable ($G$). $\blacksquare$
::::

:::::
