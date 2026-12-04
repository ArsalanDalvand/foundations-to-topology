---
uid: MK-0XVM20
kind: assertion
subtype: theorem
slug: countable-union-and-countability-of-q
status: canonical
schema_version: 2.0.0
lang: en
title_fa: اجتماع شمارای مجموعه‌های شمارا و شمارش‌پذیری گویاها
title_en: Countable Unions and Countability of Q
aliases: []
slogan_fa: اجتماع شمارا از مجموعه‌های شمارا شماراست و مجموعهٔ اعداد گویا شماراست
slogan_en: A countable union of countable sets is countable, and the rationals are countable
msc_primary: '03E10'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: apply
bloom_knowledge: procedural
dok: 3
verification_tier: L0_schema
sources:
  - halmos-nst#Sec23
  - rudin-pma-3e#Sec2.9-2.13
authors:
  - human:arsalan-dalvand
created: '2026-12-03T21:45:01Z'
updated: '2026-12-03T21:45:01Z'
rel_requires:
  - countable-sets-and-infinite-subsets
  - axiom-of-choice
tags:
  - countable-union
  - rational-numbers
  - cartesian-product
  - diagonal-enumeration
  - halmos
  - rudin
  - stage1-english
---

:::abstract[Core Message and Intuition]
Countability is remarkably stable under set-theoretic operations. Combining diagonal enumeration with [[countable-sets-and-infinite-subsets]] shows that countable unions, finite Cartesian products $A^n$, and the dense set of rational numbers $\mathbb{Q}$ are all countable (Halmos §23; Rudin Theorems 2.12–2.13).
:::

---

## 1. Countable Union of Countable Sets (Rudin Theorem 2.12 & Halmos §23)

:::theorem[Countable Union of Countable Sets]{#statement}
Let :hyp[$\{E_n\}_{n=1}^\infty$ be a sequence of countable sets]{#H1}, and put :hyp[$S = \bigcup_{n=1}^\infty E_n$]{#H2}. Then :goal[$S$ is countable]{#G} (Rudin Theorem 2.12, p. 29; Halmos §23).
:::

:::corollary[At Most Countable Unions]{#cor-at-most-countable}
Suppose $A$ is at most countable, and for every $\alpha \in A$, $B_\alpha$ is at most countable. Then $T = \bigcup_{\alpha \in A} B_\alpha$ is at most countable (Rudin Corollary to 2.12, p. 29), because $T$ is equivalent to a subset of a countable union $\bigcup_{n=1}^\infty E_n$.
:::

:::remark[Hidden Use of Countable Choice]{foldable}
Arranging *every* $E_n$ simultaneously into a sequence $\{x_{nk}\}_{k=1}^\infty$ selects one bijection $f_n : \mathbb{N} \to E_n$ for each $n \in \mathbb{N}$, which uses countable [[axiom-of-choice]] unless explicit enumerations are already given (Halmos §23 notes this subtlety explicitly).
:::

---

## 2. Formal Proof of the Countable Union Theorem

:::::proof[Diagonal Enumeration Proof]{foldable}

::::step[Step 1: Arrange Each Set in a Row of an Infinite Array]{uses="H1,H2" cites="axiom-of-choice"}
Since each $E_n$ is countable ($H1$), arrange the elements of $E_n$ in a sequence $\{x_{nk}\}_{k=1}^\infty$ and form the infinite array (Rudin (16), p. 29):
$$
\begin{array}{ccccc}
x_{11} & x_{12} & x_{13} & x_{14} & \cdots \\
x_{21} & x_{22} & x_{23} & x_{24} & \cdots \\
x_{31} & x_{32} & x_{33} & x_{34} & \cdots \\
x_{41} & x_{42} & x_{43} & x_{44} & \cdots \\
\vdots & \vdots & \vdots & \vdots & \ddots
\end{array}
$$
Every element of $S = \bigcup_{n=1}^\infty E_n$ ($H2$) appears in at least one row of this array.
::::

::::step[Step 2: Traverse the Array Along Finite Antidiagonals]{uses="H1,H2"}
List all entries of the array along diagonals of constant index sum $n + k = 2, 3, 4, 5, \dots$ (Rudin (17), p. 29):
$$
x_{11};\; x_{21}, x_{12};\; x_{31}, x_{22}, x_{13};\; x_{41}, x_{32}, x_{23}, x_{14};\; \dots
$$
Every entry $x_{nk}$ appears at a finite position in this sequence (specifically at index $\frac{(n+k-2)(n+k-1)}{2} + k$).
::::

::::step[Step 3: Remove Duplicates and Conclude Countability]{uses="H1,H2" cites="countable-sets-and-infinite-subsets" proves="G"}
If any two sets $E_n$ share elements, those elements appear more than once in the list. Keeping only the first occurrence of each element yields a subset $T \subseteq \mathbb{N}$ such that $S \sim T$, so $S$ is at most countable by [[countable-sets-and-infinite-subsets]]. Because $E_1 \subseteq S$ and $E_1$ is infinite ($H1$), $S$ is infinite and hence countable ($G$). $\blacksquare$

:::warrant[How Does Halmos Prove the Same Theorem in Section 23]
Halmos partitions $\omega = \mathbb{N}_0$ into pairwise disjoint infinite subsets $\{A_n\}_{n \in \omega}$ (for instance via diagonal rows, or by setting $A_0 = \{0\} \cup \{2m+1 \mid m \in \omega\}$, $A_1 = 2(A_0 \setminus \{0\})$ by doubling each non-zero element of $A_0$, and $A_{n+1} = 2A_n$ for $n \ge 1$), chooses surjections $f_n : A_n \to X_n$, and merges them into a surjection $f : \omega \to \bigcup_n X_n$.
:::
::::

:::::

---

## 3. Finite Tuples and Countability of the Rationals (Rudin 2.13 & Halmos §23)

:::theorem[Finite Tuples Over a Countable Set]{#thm-tuples}
Let $A$ be a countable set, and let $B_n = A^n$ be the set of all $n$-tuples $(a_1, \dots, a_n)$ with $a_k \in A$ ($k = 1, \dots, n$), where entries need not be distinct. Then $B_n$ is countable for every $n \in \mathbb{N}$ (Rudin Theorem 2.13, p. 29; Halmos §23 for $X \times Y$).
:::

:::proof[Inductive Proof of Rudin Theorem 2.13]{foldable}
For $n = 1$, $B_1 = A$ is countable. Assume $B_{n-1}$ is countable ($n \ge 2$). Every element of $B_n$ has the form $(b, a)$ with $b \in B_{n-1}$ and $a \in A$, so
$$
B_n = \bigcup_{b \in B_{n-1}} (\{b\} \times A).
$$
For each fixed $b \in B_{n-1}$, the set $\{b\} \times A$ is equivalent to $A$ via $a \mapsto (b, a)$ and is therefore countable. Thus $B_n$ is a countable union of countable sets, hence countable by Theorem 2.12. By [[principle-of-mathematical-induction]], $B_n$ is countable for every $n \in \mathbb{N}$. $\blacksquare$
:::

:::corollary[Countability of the Rational Numbers]{#cor-q-countable}
The set $\mathbb{Q}$ of all rational numbers is countable (Rudin Corollary to 2.13, p. 30).
:::

:::proof[Proof of the Countability of Q]{foldable}
Since $\mathbb{Z}$ is countable ([[countable-sets-and-infinite-subsets]]) and $\mathbb{Z} \setminus \{0\}$ is an infinite subset of $\mathbb{Z}$, both are countable. By Theorem 2.13 with $n = 2$, $\mathbb{Z} \times \mathbb{Z}$ and $\mathbb{Z} \times (\mathbb{Z} \setminus \{0\})$ are countable.

Every rational $r \in \mathbb{Q}$ has the form $b / a$ with $(b, a) \in \mathbb{Z} \times (\mathbb{Z} \setminus \{0\})$, yielding a surjection onto $\mathbb{Q}$, so $\mathbb{Q}$ is at most countable. Because $\mathbb{N} \subseteq \mathbb{Q}$ is infinite, $\mathbb{Q}$ is countable. $\blacksquare$
:::

* **Further remark (Rudin p. 30):** In particular, $\mathbb{N} \times \mathbb{N}$ is countable ($A = \mathbb{N}$, $n = 2$). Rudin also notes that even the set of all algebraic numbers is countable (left as Rudin Ch. 2, Exercise 2).
