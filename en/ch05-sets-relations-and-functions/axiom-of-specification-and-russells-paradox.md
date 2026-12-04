---
uid: MK-74YT08
kind: axiom
subtype: foundational
slug: axiom-of-specification-and-russells-paradox
status: canonical
schema_version: 2.0.0
lang: en
title_fa: اصل موضوع تصریح و پارادوکس راسل
title_en: Axiom of Specification and Russell's Paradox
aliases: []
slogan_fa: ساخت زیرمجموعه با شرط روی یک مجموعهٔ موجود و پرهیز از مجموعهٔ همهٔ مجموعه‌ها
slogan_en: Separating a subset from an existing set via a condition avoids Russell's paradox
msc_primary: '03E30'
tracks:
- pure_university
- cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: analyze
bloom_knowledge: conceptual
dok: 3
sources:
- halmos-nst#Sec2
authors:
- human:arsalan-dalvand
created: '2026-12-03T21:28:44Z'
updated: '2026-12-03T21:28:44Z'
rel_requires:
- axiom-of-extension
- truth-sets-and-elementhood-test
tags:
- set-theory
- axiom-of-specification
- russells-paradox
- halmos
- stage1-english
---

:::abstract[Foundational Role of the Axiom of Specification]
Every basic principle of set theory except the [[axiom-of-extension]] constructs new sets from existing ones (Halmos §2). The Axiom of Specification (*Aussonderungsaxiom*) forms a subset of a given set $A$ by filtering its elements through a logical condition $S(x)$, turning Russell's paradox into a proof that no universal set exists.
:::

---

## 1. Heuristic Examples and Formal Sentences

Let $A$ be the set of all men. Assertions about elements $x \in A$ specify subsets of $A$, such as $\{x \in A : x \text{ is married}\}$, $\{x \in A : x \text{ is not married}\}$, and $\{x \in A : x \text{ is the father of Abel}\}$ (Halmos §2).

Halmos warns that a box containing a hat and nothing else is not the same thing as the hat. Likewise, the set $\{x \in A : x \text{ is the father of Abel}\}$—whose sole element is Adam—must not be confused with Adam himself.

To formulate the axiom precisely, Halmos defines *sentences* starting from two types of **atomic sentences**: assertions of belonging ($x \in A$) and assertions of equality ($A = B$). All other sentences are built from atomic sentences using parentheses and seven logical operators (Halmos §2):

* *and* ($\land$), *or* (inclusive, $\lor$), *not* ($\neg$), *if—then—* ($\to$), *if and only if* ($\leftrightarrow$),
* *for some* ($\exists$), and *for all* ($\forall$).

A **condition** $S(x)$ is a sentence in which the variable $x$ is *free*, meaning $x$ occurs at least once without being bound by "for some $x$" or "for all $x$" (see [[free-and-bound-variables]] and [[truth-sets-and-elementhood-test]]).

---

## 2. Formal Statement of the Axiom

:::axiom[Axiom of Specification]{#axiom}
To every set $A$ and to every condition $S(x)$ corresponds a set $B$ whose elements are exactly those elements $x$ of $A$ for which $S(x)$ holds (Halmos §2):

$$
B = \{x \in A : S(x)\}, \qquad \forall y\,\big(y \in B \iff (y \in A \land S(y))\big).
$$
:::

By the [[axiom-of-extension]], the set $B$ is uniquely determined by $A$ and $S(x)$. Note that the condition alone never creates a set from thin air: it always separates a subset from an already given set $A$.

---

## 3. Halmos's Proof of Russell's Paradox: There Is No Universe

Write $x \notin A$ as an abbreviation for $\neg(x \in A)$, and take the condition $S(x)$ to be $x \notin x$ (Halmos §2). For any given set $A$, the Axiom of Specification produces the set

$$
B = \{x \in A : x \notin x\},
$$

so that for every $y$,

$$
y \in B \iff (y \in A \land y \notin y).
$$

:::::proof[Halmos's Proof That Nothing Contains Everything]{foldable}

::::step[Assume for contradiction that B belongs to A]
Let $A$ be an arbitrary set and let $B = \{x \in A : x \notin x\}$. Suppose that $B \in A$. Then either $B \in B$ or $B \notin B$.
::::

::::step[Eliminate both cases via the defining biconditional]
Case 1: Suppose $B \in B$. By the defining condition of $B$ with $y = B$, $B \in B$ implies $B \notin B$, a contradiction.

Case 2: Suppose $B \notin B$. Together with our assumption $B \in A$, the defining condition of $B$ with $y = B$ yields $B \in B$, again a contradiction.

:::warrant[Why Assuming B Belongs to A Triggers Both Contradictions]
The biconditional $B \in B \iff (B \in A \land B \notin B)$ simplifies to $B \in B \iff B \notin B$ once $B \in A$ is assumed true.
:::
::::

::::step[Conclude that no universal set exists]
Since both cases are impossible, we must have $B \notin A$. Because $A$ was an arbitrary set, for every set $A$ there exists a set $B$ that does not belong to $A$ (Halmos §2). $\blacksquare$
::::

:::::

Halmos summarizes this conclusion in two famous slogans:

$$
\text{nothing contains everything}, \qquad \text{there is no universe}.
$$

Here "universe" means a set containing all the objects that enter into a discussion.

---

## 4. Moral and Contrast with Pre-Axiomatic Set Theory

In older, pre-axiomatic approaches to set theory, the existence of a universal set was taken for granted, turning the argument above into a genuine contradiction known as **Russell's paradox** (Halmos §2).

Halmos's moral is that one cannot get something for nothing: pronouncing a condition such as $x \notin x$ is never enough to specify a set; one must also supply an existing set $A$ to whose elements the condition applies (see [[pitfall-unrestricted-comprehension-and-empty-intersection]]).
