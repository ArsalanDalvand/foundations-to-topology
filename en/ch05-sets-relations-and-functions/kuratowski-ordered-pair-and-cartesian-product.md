---
uid: MK-4M5AEV
kind: concept
subtype: structure
slug: kuratowski-ordered-pair-and-cartesian-product
status: canonical
schema_version: 2.0.0
lang: en
title_fa: زوج مرتب کوراتوفسکی و ضرب دکارتی
title_en: Kuratowski Ordered Pair and Cartesian Product
aliases: []
slogan_fa: ساخت مجموعه‌نظری زوج مرتب و تعریف ضرب دکارتی دو مجموعه
slogan_en: Set-theoretic construction of ordered pairs and Cartesian products
msc_primary: '03E02'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: understand
bloom_knowledge: conceptual
dok: 2
sources:
  - halmos-nst#Sec6
authors:
  - human:arsalan-dalvand
created: '2026-12-03T21:28:44Z'
updated: '2026-12-03T21:28:44Z'
rel_requires:
  - axiom-of-pairing
  - complements-de-morgan-and-axiom-of-powers
tags:
  - set-theory
  - ordered-pair
  - cartesian-product
  - stage1-english
---

:::abstract[Motivation and Intuition]
Unordered sets ignore the order of their elements: $\{a, b\} = \{b, a\}$. Following Halmos (§6), we encode an ordering of elements by collecting all initial segments into a plain set—for example, the quadruple order $c\,b\,d\,a$ is uniquely recaptured from $\mathcal{C} = \{\{a, b, c, d\}, \{b, c\}, \{b, c, d\}, \{c\}\}$. For two elements, this collapses to Kuratowski's ordered pair.
:::

---

## 1. Formal Definitions

:::definition[Kuratowski Ordered Pair and Cartesian Product]{#definition}
Let $a$ and $b$ be sets (Halmos §6). The :cloze[ordered pair]{hint="Kuratowski set {{a}, {a, b}}"} of $a$ and $b$, with *first coordinate* $a$ and *second coordinate* $b$, is the set $(a, b)$ defined by

$$
(a, b) = \{\{a\}, \{a, b\}\}.
$$

For any sets $A$ and $B$, the :cloze[Cartesian product]{hint="set of all ordered pairs (a, b) with a in A and b in B"} of $A$ and $B$, denoted $A \times B$, is the unique set characterized by

$$
A \times B = \{x : x = (a, b) \text{ for some } a \in A \text{ and for some } b \in B\}.
$$
:::

Halmos (§6) verifies that $A \times B$ exists as a set using [[axiom-of-pairing]], [[axiom-of-unions-and-arbitrary-intersections]], [[complements-de-morgan-and-axiom-of-powers]], [[axiom-of-specification-and-russells-paradox]], and [[axiom-of-extension]]: if $a \in A$ and $b \in B$, then $\{a\} \subseteq A \cup B$ and $\{a, b\} \subseteq A \cup B$, so both belong to $\mathcal{P}(A \cup B)$. Hence $(a, b) \subseteq \mathcal{P}(A \cup B)$, which means $(a, b) \in \mathcal{P}(\mathcal{P}(A \cup B))$, allowing Specification to carve out $A \times B$.

---

## 2. Defining Property of Ordered Pairs

An explicit construction of $(a, b)$ deserves the name *ordered pair* only if pairs are uniquely determined by their coordinates:

$$
(a, b) = (x, y) \iff a = x \land b = y.
$$

:::proof[Proof of Coordinate Uniqueness (Halmos Section 6)]{foldable}
The converse ($\Leftarrow$) is immediate. For ($\Rightarrow$), note first that if $a = b$, then $(a, b) = \{\{a\}\}$ is a singleton; conversely, if $(a, b)$ is a singleton, then $\{a\} = \{a, b\}$, so $b \in \{a\}$ and hence $a = b$.

Now suppose $(a, b) = (x, y)$. If $a = b$, then both $(a, b)$ and $(x, y)$ are singletons, so $x = y$; since $\{x\} \in (a, b)$ and $\{a\} \in (x, y)$, it follows that $a = b = x = y$.

If $a \neq b$, then both $(a, b)$ and $(x, y)$ contain exactly one singleton, namely $\{a\}$ and $\{x\}$ respectively, so $a = x$. Both also contain exactly one non-singleton unordered pair, namely $\{a, b\}$ and $\{x, y\}$, so $\{a, b\} = \{x, y\}$ and thus $b \in \{x, y\}$. Since $b \neq x$ (otherwise $a = x = b$), we must have $b = y$. $\blacksquare$
:::

---

## 3. Sets of Ordered Pairs, Projections, and Conceptual Economy

Every subset of $A \times B$ is a set of ordered pairs. Halmos (§6) proves the converse: if $R$ is any set each of whose elements is an ordered pair, then $R \subseteq A \times B$ for some sets $A$ and $B$. Indeed, for any $x = \{\{a\}, \{a, b\}\} \in R$, we have $\{a, b\} \in \bigcup R$ and therefore $a, b \in \bigcup\bigcup R$, so we may take $A = B = \bigcup\bigcup R$.

Applying Specification yields the smallest such sets, called the *projections* of $R$ onto the first and second coordinates:

$$
A = \{a : \text{for some } b\,((a, b) \in R)\}, \qquad B = \{b : \text{for some } a\,((a, b) \in R)\}.
$$

Halmos remarks that Kuratowski's definition carries accidental properties—such as $\{a, b\} \in (a, b)$—that are artifacts of the encoding rather than intrinsic features of pairs. That artificiality is the modest price of conceptual economy: once coordinate uniqueness, Cartesian products, and projections are established, the explicit braces are never needed again.

:::question[Learner-Generated Example]
Write out the elements of $(a, b)$ and $(b, a)$ explicitly for $a = \emptyset$ and $b = \{\emptyset\}$, and verify that $(a, b) \neq (b, a)$.
:::
