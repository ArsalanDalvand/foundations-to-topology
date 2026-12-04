---
uid: MK-1BQDVJ
kind: proof
subtype: rigorous
slug: proof-cantor-power-set
status: canonical
schema_version: 2.0.0
lang: en
title_fa: برهان قضیهٔ کانتور و استدلال قطری
title_en: Proof of Cantor's Theorem and Diagonal Argument
aliases: []
slogan_fa: برهان خلف با ساخت زیرمجموعهٔ قطری که در برد هیچ نگاشتی نیست
slogan_en: Proof by contradiction constructing the diagonal subset outside the range of any map
msc_primary: '03E10'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: analyze
bloom_knowledge: procedural
dok: 4
verification_tier: L0_schema
proof_methods:
  - direct
  - contradiction
sources:
  - halmos-nst#Sec23
  - rudin-pma-3e#Sec2.14
authors:
  - human:arsalan-dalvand
created: '2026-12-03T21:45:01Z'
updated: '2026-12-03T21:45:01Z'
rel_proves:
  - theorem-cantor-power-set
rel_requires:
  - theorem-cantor-power-set
tags:
  - cantors-theorem
  - diagonal-argument
  - proof-by-contradiction
  - halmos
  - rudin
  - stage1-english
---

:::abstract[Proof Roadmap and Motivation]
* **Primary strategy:** Direct injection for $X \precsim \mathcal{P}(X)$, followed by [[strategy-reexpressing-negations-and-contradiction]] via Cantor's diagonal subset (Halmos §23).
* **Three-line roadmap:** Inject $X$ into $\mathcal{P}(X)$ by $x \mapsto \{x\}$ $\leftarrow$ assume a surjection $f : X \to \mathcal{P}(X)$ exists and form the diagonal subset $A = \{x \in X \mid x \notin f(x)\}$ $\leftarrow$ evaluate $a \in A$ at any preimage $a$ with $f(a) = A$ to obtain $a \in A \iff a \notin A$.
* **Motivation:** Just like Russell's paradox ([[axiom-of-specification-and-russells-paradox]]), self-reference via $x \notin f(x)$ manufactures an element of $\mathcal{P}(X)$ guaranteed to disagree with every set $f(x)$ in the range of $f$.
:::

---

## 1. Interactive Formal Proof (Halmos §23)

:::::proof[Cantor's Diagonal Proof]

::::step[Step 1: Show X Is Dominated by Its Power Set]{uses="H1" cites="equipotence-and-dominance,power-set"}
Let $X$ be any set ($H1$). Consider the natural mapping $\iota : X \to \mathcal{P}(X)$ that associates with each element $x \in X$ the singleton $\{x\} \in \mathcal{P}(X)$. Since $\{x\} = \{y\}$ implies $x = y$, the map $\iota$ is one-to-one, which proves $X \precsim \mathcal{P}(X)$.
::::

::::step[Step 2: Assume a Bijection Exists and Define the Diagonal Set]{uses="H1" cites="strategy-reexpressing-negations-and-contradiction,axiom-of-specification-and-russells-paradox"}
It remains to prove that $X$ is not equivalent to $\mathcal{P}(X)$. Assume for contradiction that $f : X \to \mathcal{P}(X)$ is a one-to-one mapping from $X$ onto $\mathcal{P}(X)$ (in fact, surjectivity alone already leads to a contradiction). By Specification, define the subset
$$
A = \{\, x \in X \mid x \notin f(x) \,\}.
$$
In words, $A$ consists of those elements of $X$ that do not belong to their own image set $f(x)$.

:::warrant[Why is A a legitimate set in P(X)?]
Because $X$ is a given set ($H1$) and $x \notin f(x)$ is a well-defined condition on elements of $X$, the Axiom of Specification ([[axiom-of-specification-and-russells-paradox]]) guarantees that $A \subseteq X$ is a set, hence $A \in \mathcal{P}(X)$.
:::
::::

::::step[Step 3: Derive the Diagonal Contradiction]{uses="H1" proves="G"}
Since $A \in \mathcal{P}(X)$ and $f$ maps $X$ onto $\mathcal{P}(X)$, there exists an element $a \in X$ such that $f(a) = A$. Now either $a \in A$ or $a \notin A$:

* If $a \in A$, then by the definition of $A$ we must have $a \notin f(a)$; since $f(a) = A$, this gives $a \notin A$, a contradiction.
* If $a \notin A$, then since $f(a) = A$ we have $a \notin f(a)$, so by the definition of $A$ we must have $a \in A$, also a contradiction.

In both cases we reach a contradiction, so no surjection (and hence no bijection) from $X$ onto $\mathcal{P}(X)$ exists. Combining this with $X \precsim \mathcal{P}(X)$ gives $X \prec \mathcal{P}(X)$ ($G$). $\blacksquare$
::::

::::step[Distractor: Test Only Whether the Empty Set Is in the Range of f]{distractor reason="A function from X to its power set can easily hit the empty set, X itself, and every singleton while still failing to be surjective; only the diagonal set A is guaranteed to lie outside the range of every function."}
Define $A = \emptyset$ and argue that no element $a \in X$ can satisfy $f(a) = \emptyset$, contradicting surjectivity of $f$.
::::

:::::

---

## 2. Rudin's Binary-Sequence Diagonal Proof (Rudin Theorem 2.14, p. 30)

Rudin proves the uncountability of $A = \{0, 1\}^{\mathbb{N}}$ directly by the same diagonal mechanism:

1. Let $E \subseteq A$ be any countable subset of $A$, and enumerate $E$ as $s_1, s_2, s_3, \dots$, where each $s_n = (s_{n,1}, s_{n,2}, s_{n,3}, \dots)$ is a sequence of $0$'s and $1$'s.
2. Construct a new sequence $s = (d_1, d_2, d_3, \dots) \in A$ by flipping the $n$-th diagonal digit:
$$
d_n = \begin{cases}
0 & \text{if } s_{n,n} = 1, \\
1 & \text{if } s_{n,n} = 0.
\end{cases}
$$
3. For every $n \in \mathbb{N}$, $s$ differs from $s_n$ in the $n$-th coordinate, so $s \notin E$. Because $s \in A$, $E$ is a proper subset of $A$.
4. Thus every countable subset of $A$ is a proper subset of $A$. Consequently $A$ cannot be countable (otherwise $A$ would be a proper subset of itself, which is absurd), and since $A$ is clearly infinite, $A$ is uncountable. $\blacksquare$

---

* **Nature of proof:** Constructive diagonal witness (given any candidate surjection $f$ or enumeration $\{s_n\}$, the proof explicitly constructs a missed subset $A$ or missed sequence $s$).
