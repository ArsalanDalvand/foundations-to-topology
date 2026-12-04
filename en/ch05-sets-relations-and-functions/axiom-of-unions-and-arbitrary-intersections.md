---
uid: MK-YQ0WX3
kind: axiom
subtype: foundational
slug: axiom-of-unions-and-arbitrary-intersections
status: canonical
schema_version: 2.0.0
lang: en
title_fa: اصل موضوع اجتماع و اشتراک دلخواه
title_en: Axiom of Unions and Arbitrary Intersections
aliases: []
slogan_fa: اجتماع و اشتراک خانواده‌های دلخواه مجموعه‌ها با اصل موضوع اجتماع
slogan_en: Unions and intersections of arbitrary collections of sets via the Axiom of Unions
msc_primary: '03E30'
tracks:
- pure_university
- cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: apply
bloom_knowledge: conceptual
dok: 2
sources:
- halmos-nst#Sec4
authors:
- human:arsalan-dalvand
created: '2026-12-03T21:28:44Z'
updated: '2026-12-03T21:28:44Z'
rel_requires:
- axiom-of-pairing
- union-and-intersection-of-a-family
tags:
- set-theory
- axiom-of-unions
- arbitrary-intersections
- halmos
- stage1-english
---

:::abstract[Foundational Role of the Axiom of Unions]
The [[axiom-of-pairing]] forms two-element collections $\{A, B\}$, but cannot merge their elements into a single set. The Axiom of Unions guarantees a set containing all elements of the sets in any collection $\mathcal{C}$, enabling arbitrary unions, finite lists of elements, and—combined with Specification—arbitrary intersections of non-empty collections (Halmos §4).
:::

---

## 1. Formal Statement of the Axiom of Unions

:::axiom[Axiom of Unions]{#axiom}
For every collection of sets there exists a set that contains all the elements that belong to at least one set of the given collection (Halmos §4):

$$
\forall \mathcal{C}\,\exists U\,\forall x\,\big(\exists X \in \mathcal{C}\,(x \in X) \implies x \in U\big).
$$
:::

Because $U$ may contain extraneous elements, we apply the [[axiom-of-specification-and-russells-paradox]] to form the exact **union** of $\mathcal{C}$ (unique by the [[axiom-of-extension]]; see [[union-and-intersection-of-a-family]]):

$$
\begin{aligned}
\bigcup \mathcal{C} &= \bigcup \{X : X \in \mathcal{C}\} = \bigcup_{X \in \mathcal{C}} X \\
&= \{x : \exists X \in \mathcal{C}\,(x \in X)\}.
\end{aligned}
$$

---

## 2. Basic Cases, Binary Unions, and Unordered Triples

Two immediate consequences of the definition are $\bigcup \emptyset = \emptyset$ and $\bigcup \{A\} = A$ (Halmos §4). For a pair $\{A, B\}$, we write the **binary union** as

$$
A \cup B = \bigcup \{A, B\} = \{x : x \in A \lor x \in B\}.
$$

Halmos records five foundational identities for binary unions (using our $\subseteq$ where Halmos writes $\subset$):

$$
\begin{aligned}
A \cup \emptyset &= A, & A \cup B &= B \cup A, & A \cup (B \cup C) &= (A \cup B) \cup C, \\
A \cup A &= A, & A \subseteq B &\iff A \cup B = B.
\end{aligned}
$$

Because $\{a\} \cup \{b\} = \{a, b\}$, unions generalize pairs to **unordered triples** $\{a, b, c\} = \{a\} \cup \{b\} \cup \{c\}$ (parentheses are omitted by associativity), quadruples, and finite sets of any size (Halmos §4).

---

## 3. Binary Intersections, Disjointness, and Distributive Laws

Unlike unions, binary intersections require no new axiom beyond Specification (Halmos §4):

$$
A \cap B = \{x \in A : x \in B\} = \{x : x \in A \land x \in B\}.
$$

Intersections satisfy parallel basic laws: $A \cap \emptyset = \emptyset$, commutativity, associativity, idempotence ($A \cap A = A$), and $A \subseteq B \iff A \cap B = A$. Two sets are **disjoint** if $A \cap B = \emptyset$; a collection is **pairwise disjoint** if any two distinct sets in it are disjoint.

Unions and intersections interact via the **distributive laws** (Halmos §4):

$$
A \cap (B \cup C) = (A \cap B) \cup (A \cap C), \qquad A \cup (B \cap C) = (A \cup B) \cap (A \cup C).
$$

:::::proof[Halmos's Sample Proof of the Second Distributive Law]{foldable}

::::step[Show left-to-right inclusion]
Let $x \in A \cup (B \cap C)$. Then either $x \in A$, or $x \in B \cap C$. If $x \in A$, then $x \in A \cup B$ and $x \in A \cup C$. If $x \in B \cap C$, then $x \in B$ and $x \in C$, so again $x \in A \cup B$ and $x \in A \cup C$. Hence $A \cup (B \cap C) \subseteq (A \cup B) \cap (A \cup C)$.
::::

::::step[Show right-to-left inclusion]
Let $x \in (A \cup B) \cap (A \cup C)$. If $x \in A$, then $x \in A \cup (B \cap C)$.

If $x \notin A$, then $x \in A \cup B$ forces $x \in B$ and $x \in A \cup C$ forces $x \in C$, so $x \in B \cap C \subseteq A \cup (B \cap C)$. Hence $(A \cup B) \cap (A \cup C) \subseteq A \cup (B \cap C)$, and equality follows by the [[axiom-of-extension]] (Halmos §4). $\blacksquare$
::::

:::::

---

## 4. Arbitrary Intersections of Non-Empty Collections

For any **non-empty** collection $\mathcal{C} \neq \emptyset$, pick a particular set $A \in \mathcal{C}$ and apply Specification to define (Halmos §4):

$$
\begin{aligned}
\bigcap \mathcal{C} &= \bigcap \{X : X \in \mathcal{C}\} = \bigcap_{X \in \mathcal{C}} X \\
&= \{x \in A : \forall X \in \mathcal{C}\,(x \in X)\}.
\end{aligned}
$$

The dependence on $A$ is illusory: $x \in \bigcap \mathcal{C}$ if and only if $x \in X$ for every $X \in \mathcal{C}$, and the [[axiom-of-extension]] guarantees uniqueness.

:::warning[Non-Empty Collection Required]
The hypothesis $\mathcal{C} \neq \emptyset$ is essential: without an ambient set $E$, the condition $\forall X \in \emptyset\,(x \in X)$ holds for every $x$ and therefore fails to define a set (see [[pitfall-unrestricted-comprehension-and-empty-intersection]]).
:::
