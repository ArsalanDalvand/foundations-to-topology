---
uid: MK-3JE9EC
kind: axiom
subtype: foundational
slug: axiom-of-pairing
status: canonical
schema_version: 2.0.0
lang: en
title_fa: اصل موضوع جفت‌سازی
title_en: Axiom of Pairing
aliases: []
slogan_fa: برای هر دو مجموعه، مجموعه‌ای شامل دقیقاً آن دو وجود دارد
slogan_en: For any two sets there exists a set containing exactly those two elements
msc_primary: '03E30'
tracks:
- pure_university
- cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: understand
bloom_knowledge: conceptual
dok: 2
sources:
- halmos-nst#Sec3
authors:
- human:arsalan-dalvand
created: '2026-12-03T21:28:44Z'
updated: '2026-12-03T21:28:44Z'
rel_requires:
- axiom-of-extension
- axiom-of-specification-and-russells-paradox
tags:
- set-theory
- axiom-of-pairing
- empty-set
- halmos
- stage1-english
---

:::abstract[Foundational Role of the Axiom of Pairing]
Even if we assume that at least one set exists, the [[axiom-of-specification-and-russells-paradox]] guarantees only the empty set $\emptyset$. The Axiom of Pairing supplies a set containing any two given sets, allowing us to construct unordered pairs $\{a, b\}$, singletons $\{a\}$, and an infinite hierarchy of sets (Halmos §3).
:::

---

## 1. The Empty Set from Specification

To avoid operating in a vacuum, Halmos temporarily assumes that *there exists a set* (a deeper existential axiom replaces this later; Halmos §3). Given any set $A$, applying the [[axiom-of-specification-and-russells-paradox]] with the universally false condition $x \neq x$ yields

$$
\emptyset = \{x \in A : x \neq x\}.
$$

This set has no elements, and the [[axiom-of-extension]] implies that it is unique; it is called the **empty set**.

For every set $A$, we have $\emptyset \subseteq A$ (Halmos writes $\emptyset \subset A$). Because $\emptyset$ has no elements, the condition "every element of $\emptyset$ belongs to $A$" holds vacuously (see [[pitfall-vacuous-truth]]).

Halmos offers a practical rule for reasoning about $\emptyset$: *to prove that something is true about the empty set, prove that it cannot be false*. For $\emptyset \subseteq A$ to be false, $\emptyset$ would need an element not belonging to $A$, which is absurd since $\emptyset$ has no elements at all.

---

## 2. Formal Statement of the Axiom

:::axiom[Axiom of Pairing]{#axiom}
For any two sets there exists a set that they both belong to (Halmos §3):

$$
\forall a\,\forall b\,\exists A\,(a \in A \land b \in A).
$$
:::

Halmos notes that words like "two" here are ordinary linguistic abbreviations rather than defined numbers: the axiom simply says that if $a$ and $b$ are sets, some set $A$ contains both $a$ and $b$.

---

## 3. Unordered Pairs, Singletons, and Pseudo-Special Cases

An equivalent consequence of the Axiom of Pairing is that for any sets $a$ and $b$, there exists a unique set containing $a$ and $b$ and nothing else (Halmos §3). Given $A$ with $a \in A$ and $b \in A$, Specification with $x = a \lor x = b$ yields

$$
\{a, b\} = \{x \in A : x = a \lor x = b\},
$$

uniquely determined by the [[axiom-of-extension]] and called the **unordered pair** formed by $a$ and $b$.

Taking $b = a$ produces the **singleton** $\{a\} = \{a, a\}$, whose sole element is $a$. Thus $\emptyset$ (zero elements) and $\{\emptyset\}$ (one element, $\emptyset$) are distinct sets, and for any $a$ and $A$,

$$
a \in A \iff \{a\} \subseteq A.
$$

Halmos points out a recurring pattern: Pairing gives a set $B$ with $x \in B \iff S(x)$ for $S(x) \equiv (x = a \lor x = b)$, whereas Specification gives $x \in B \iff (x \in A \land S(x))$. All remaining set-construction axioms are *pseudo-special cases* of Specification in this sense: once an ambient container $A$ is guaranteed, Specification trims it to the exact elements desired.

From $\emptyset$ and Pairing alone we already generate arbitrarily many sets: $\emptyset$, $\{\emptyset\}$, $\{\{\emptyset\}\}$, $\{\{\{\emptyset\}\}\}$, pairs such as $\{\emptyset, \{\emptyset\}\}$, pairs of pairs, and mixed pairs of singletons and pairs (Halmos §3).

---

## 4. Permissible Set-Builder Notation and Classes

Whenever a condition $S(x)$ is already known to specify a set, Halmos permits omitting the ambient domain and writing $\{x : S(x)\}$ (Halmos §3). Valid examples include:

$$
\begin{aligned}
\{x : x \in A\} &= A, & \{x : x \neq x\} &= \emptyset, \\
\{x : x = a\} &= \{a\}, & \{x : x = a \lor x = b\} &= \{a, b\}.
\end{aligned}
$$

By contrast, when $S(x)$ is $x \notin x$ or $x = x$, the specified objects do *not* constitute a set. Some axiomatic approaches handle such extensions by calling them *classes* rather than sets (Halmos §3).
