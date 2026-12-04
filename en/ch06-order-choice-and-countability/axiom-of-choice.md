---
uid: MK-Q3V8Y8
kind: axiom
subtype: foundational
slug: axiom-of-choice
status: canonical
schema_version: 2.0.0
lang: en
title_fa: اصل موضوع انتخاب
title_en: The Axiom of Choice
aliases: []
slogan_fa: حاصل‌ضرب دکارتی هر خانوادهٔ ناتهی از مجموعه‌های ناتهی، ناتهی است و تابع انتخاب وجود دارد
slogan_en: Every nonempty family of nonempty sets admits a choice function
msc_primary: '03E25'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: understand
bloom_knowledge: conceptual
dok: 3
sources:
  - halmos-nst#Sec15
  - rudin-pma-3e#Sec2.12
authors:
  - human:arsalan-dalvand
created: '2026-12-03T21:45:01Z'
updated: '2026-12-03T21:45:01Z'
rel_requires:
  - bounds-supremum-and-well-ordered-sets
  - indexed-families-and-general-cartesian-products
  - recursion-theorem
tags:
  - set-theory
  - axiom-of-choice
  - choice-function
  - countable-choice
  - halmos
  - stage1-english
---

:::abstract[Foundational Role of the Axiom of Choice]
If $X_1, \dots, X_n$ is a finite family of non-empty sets, mathematical induction proves without any new axiom that their Cartesian product is non-empty. For an arbitrary infinite family, however, no earlier axiom guarantees a simultaneous selection of one element from each set. Halmos (§15) introduces the Axiom of Choice to supply this principle.
:::

---

## 1. Formal Statement of the Axiom

:::axiom[Axiom of Choice (Halmos Section 15)]{#axiom}
The Cartesian product of a non-empty family of non-empty sets is non-empty (Halmos §15; see [[indexed-families-and-general-cartesian-products]]):

$$
I \neq \emptyset \;\land\; \bigl(\forall i \in I,\; X_i \neq \emptyset\bigr)
\implies
\prod_{i \in I} X_i \neq \emptyset.
$$

Equivalently, if $\{X_i\}_{i \in I}$ is a family of non-empty sets indexed by a non-empty set $I$, then there exists a family $\{x_i\}_{i \in I}$ such that $x_i \in X_i$ for every $i \in I$.
:::

---

## 2. Choice Functions and Equivalent Formulations

Given a non-empty collection $\mathcal{C}$ of non-empty sets, we may index $\mathcal{C}$ by itself using the identity map (Halmos §15). The Axiom of Choice then yields a function $f$ with domain $\mathcal{C}$ such that $f(A) \in A$ for every $A \in \mathcal{C}$.

In particular, taking $\mathcal{C} = \mathcal{P}(X) \setminus \{\emptyset\}$ for a non-empty set $X$ yields a **choice function** for $X$: a function $f : \mathcal{P}(X) \setminus \{\emptyset\} \to X$ satisfying $f(A) \in A$ for every non-empty $A \subseteq X$.

Halmos (§15) notes that both of these choice-function principles—as well as the following two statements—are equivalent to the Axiom of Choice:

* **Relation selection:** Every relation includes a function with the same domain.
* **Disjoint transversal:** If $\mathcal{C}$ is a collection of pairwise disjoint non-empty sets, then there exists a set $A$ such that $A \cap C$ is a singleton for every $C \in \mathcal{C}$.

---

## 3. Application: Every Infinite Set Contains a Copy of Omega

Halmos (§15) illustrates the proper, rigorous use of the Axiom of Choice by proving that every infinite set $X$ contains a subset equivalent to $\omega = \mathbb{N}_0$, and deducing Dedekind's characterization of infinity: *a set is infinite if and only if it is equivalent to a proper subset of itself* (compare [[finite-sets-and-pigeonhole]]).

:::::proof[Rigorous Construction via Choice and Recursion (Halmos Section 15)]{foldable}

::::step[Define the Step Map on Finite Subsets]
Let $X$ be an infinite set, let $f : \mathcal{P}(X) \setminus \{\emptyset\} \to X$ be a choice function for $X$, and let $\mathcal{C}$ be the collection of all finite subsets of $X$.

Since $X$ is infinite, $X \setminus A \neq \emptyset$ for every $A \in \mathcal{C}$, so $f(X \setminus A)$ is defined. Define $g : \mathcal{C} \to \mathcal{C}$ by $g(A) = A \cup \{f(X \setminus A)\}$.
::::

::::step[Apply the Recursion Theorem to Build the Sequence]
By the [[recursion-theorem]] applied to $\emptyset \in \mathcal{C}$ and $g : \mathcal{C} \to \mathcal{C}$, there exists $U : \omega \to \mathcal{C}$ such that $U(0) = \emptyset$ and $U(n^+) = U(n) \cup \{f(X \setminus U(n))\}$ for all $n \in \omega$.

Define $v : \omega \to X$ by $v(n) = f(X \setminus U(n))$. For all $n, m \in \omega$: (1) $v(n) \notin U(n)$; (2) $v(n) \in U(n^+)$; (3) $n \le m \implies U(n) \subseteq U(m)$. Thus $n < m$ implies $v(n) \in U(m)$ while $v(m) \notin U(m)$, so $v(n) \neq v(m)$. Hence $v$ is injective and $\omega \sim v(\omega) \subseteq X$.
::::

::::step[Deduce Dedekind's Characterization of Infinity]
If $X$ is equivalent to a proper subset, then $X$ is infinite by [[finite-sets-and-pigeonhole]]. Conversely, if $X$ is infinite, take the injection $v : \omega \to X$ above and define $h : X \to X$ by $h(v(n)) = v(n^+)$ on $v(\omega)$ and $h(x) = x$ for $x \notin v(\omega)$.

Then $h$ is a bijection from $X$ onto $X \setminus \{v(0)\}$, which is a proper subset of $X$. $\blacksquare$
::::

:::::

---

## 4. Countable Choice, Dependent Choice, and Bridge to Analysis

:::remark[Countable Choice and Dependent Choice]
Many results in analysis do not require the full Axiom of Choice over arbitrary index sets $I$:

* **Axiom of Countable Choice ($\mathsf{AC}_\omega$):** Restricts the Axiom of Choice to countable index sets ($I = \mathbb{N}$), guaranteeing a simultaneous choice $\{x_n\}_{n=1}^\infty$ from a sequence of non-empty sets $\{X_n\}_{n=1}^\infty$.
* **Axiom of Dependent Choice ($\mathsf{DC}$):** Allows choosing a sequence $x_0, x_1, x_2, \dots$ where each choice $x_{n+1}$ depends on $x_n$ via an entire relation. $\mathsf{DC}$ is strictly stronger than $\mathsf{AC}_\omega$ and strictly weaker than full Choice.
:::

:::note[Bridge to Countable Unions and Metric Topology]
Countable Choice underpins the theorem that a countable union of countable sets is countable (Halmos §23, Rudin 2.12; see [[countable-union-and-countability-of-q]]), because one must simultaneously select an enumeration $f_n$ for each set $E_n$. Similarly, sequential constructions in metric spaces—including Rudin's proof of Theorem 2.43 (uncountability of non-empty perfect sets in $\mathbb{R}^k$) and extracting convergent subsequences—rely on Dependent or Countable Choice (see [[pitfall-countability-and-choice-misconceptions]]).
:::
