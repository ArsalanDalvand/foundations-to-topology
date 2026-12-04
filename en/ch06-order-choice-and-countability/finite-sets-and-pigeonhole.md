---
uid: MK-PPZFVT
kind: concept
subtype: structure
slug: finite-sets-and-pigeonhole
status: canonical
schema_version: 2.0.0
lang: en
title_fa: مجموعه‌های متناهی و اصل لانه‌کبوتری
title_en: Finite Sets and the Pigeonhole Principle
aliases: []
slogan_fa: تعریف متناهی بودن با تناظر یک‌به‌یک با یک عدد طبیعی و نبود تزریق به زیرمجموعهٔ سره‌تر
slogan_en: Finiteness via bijection with a natural number and impossibility of injection into a proper subset
msc_primary: '03E10'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: understand
bloom_knowledge: conceptual
dok: 2
sources:
  - halmos-nst#Sec13
  - rudin-pma-3e#Sec2.1-2.4
authors:
  - human:arsalan-dalvand
created: '2026-12-03T21:45:01Z'
updated: '2026-12-03T21:45:01Z'
rel_requires:
  - recursion-theorem
  - injections-surjections-and-bijections
tags:
  - set-theory
  - finite-sets
  - infinite-sets
  - pigeonhole-principle
  - halmos
  - rudin
  - stage1-english
---

:::abstract[Motivation and Core Intuition]
Counting a finite set means matching its elements one-to-one with an initial block of natural numbers. Halmos (§13) and Rudin (2.4, 2.6) formalize finiteness via bijections with natural numbers and prove the set-theoretic Pigeonhole Principle: a finite set can never be put in one-to-one correspondence with a proper subset of itself.
:::

---

## 1. Formal Definitions

Two sets $E$ and $F$ are called **equivalent** (written $E \sim F$) if there exists a bijection (one-to-one correspondence) between $E$ and $F$ (Halmos §13, Rudin 2.3; see [[equipotence-and-dominance]]).

:::definition[Finite and Infinite Sets (Halmos Section 13 and Rudin 2.4)]{#definition}
A set $E$ is called :cloze[finite]{hint="bijective with a natural number"} if $E$ is equivalent to some natural number $n \in \omega = \mathbb{N}_0$; otherwise $E$ is called :cloze[infinite]{hint="not finite"}.

$$
E \text{ is finite} \iff \exists n \in \omega,\; E \sim n.
$$

If $E$ is finite, the unique natural number $n \in \omega$ with $E \sim n$ is called the **number of elements** in $E$ and is denoted $\#(E)$.
:::

::::tabs
:::tab[Halmos Convention on Omega]
In Halmos (§13), each $n \in \omega = \mathbb{N}_0 = \{0, 1, 2, \dots\}$ is literally the $n$-element set $\{0, 1, \dots, n - 1\}$ (with $0 = \emptyset$). Thus $E$ is finite iff $E \sim n$ for some $n \in \omega$, covering $\emptyset$ automatically at $n = 0$.
:::

:::tab[Rudin Convention on Positive Integers]
In Rudin (Definition 2.4), $J = \mathbb{N} = \{1, 2, 3, \dots\}$ and $J_n = \{1, 2, \dots, n\}$ for $n \in \mathbb{N}$. A set $A$ is **finite** if $A \sim J_n$ for some $n \in \mathbb{N}$ (with $\emptyset$ declared finite), and **infinite** otherwise.
:::
::::

---

## 2. The Pigeonhole Principle and Well-Definedness of Counting

Before $\#(E)$ is well-defined, we must know that no set is equivalent to two distinct natural numbers. Halmos (§13) proves this via two inductive facts, using the order on $\omega$ where $m < n \iff m \in n \iff m \subsetneq n$.

1. **Proper subsets of $n$:** Every proper subset of a natural number $n \in \omega$ is equivalent to some smaller natural number $k \in n$.
2. **No bijection with a proper subset (Pigeonhole Principle):** No natural number $n \in \omega$ is equivalent to a proper subset of $n$.

:::::proof[Proof of the Finite Proper-Subset Theorem (Halmos Section 13)]{foldable}

::::step[Prove Every Proper Subset of n Is Equivalent to a Smaller Number]
We proceed by induction on $n \in \omega$. For $n = 0 = \emptyset$, there are no proper subsets, so the claim holds vacuously.

Suppose the claim holds for $n$, and let $E \subsetneq n^+$. If $E \subsetneq n$, the induction hypothesis applies; if $E = n$, then $E \sim n \in n^+$.

Otherwise $n \in E$. Since $E \subsetneq n^+$, pick $k \in n \setminus E$ and define $f : E \to n$ by $f(i) = i$ for $i \neq n$ and $f(n) = k$. Then $f$ is injective, so $E \sim f(E) \subseteq n$; either $f(E) = n$ or $f(E) \sim m \in n$ by the induction hypothesis.
::::

::::step[Prove No Natural Number Is Equivalent to a Proper Subset]
Again induct on $n \in \omega$. For $n = 0$, the claim is vacuous. Suppose no bijection exists from $n$ onto a proper subset of $n$, and suppose for contradiction that $f : n^+ \to E$ is a bijection onto $E \subsetneq n^+$.

If $n \notin E$, then $E \subseteq n$, so restricting $f$ to $n$ maps $n$ bijectively onto $E \setminus \{f(n)\} \subsetneq n$, contradicting the induction hypothesis. If $n \in E$, swapping values if needed (or noting $n \sim E \setminus \{n\} \subseteq n$) yields $n = E \setminus \{n\}$ by the induction hypothesis, forcing $E = n^+$, a contradiction. $\blacksquare$
::::

:::::

From this result Halmos (§13) and Rudin (Remark 2.6) draw four immediate consequences:

* **Unique cardinality:** Two distinct natural numbers cannot be equivalent (one is a proper subset of the other), so $\#(E)$ is uniquely determined.
* **Pigeonhole Principle:** A finite set is never equivalent to a proper subset of itself. Equivalently, if $E$ and $F$ are finite with $\#(E) > \#(F)$, no injection exists from $E$ into $F$.
* **Subsets:** Every subset $E$ of a finite set $F$ is finite, with $\#(E) \le \#(F)$.
* **Finite operations:** If $E$ and $F$ are finite, then $E \cup F$, $E \times F$, and $E^F$ are finite, with $\#(E \cup F) = \#(E) + \#(F)$ when $E \cap F = \emptyset$, $\#(E \times F) = \#(E) \cdot \#(F)$, and $\#(E^F) = \#(E)^{\#(F)}$.

---

## 3. Quick Litmus Test

1. Can you exhibit a bijection $f : E \to n$ (or $E \to J_n$) for a specific natural number $n$?
2. Is $E$ a subset of a set already known to be finite?
3. Does $E$ admit a bijection onto a proper subset $E' \subsetneq E$? If yes, $E$ is guaranteed to be infinite.

---

## 4. Examples, Non-Examples, and Comparison

* **Canonical finite examples:** $\emptyset$ ($\#(\emptyset) = 0$), singletons $\{x\}$ ($\# = 1$), and $J_n = \{1, \dots, n\}$ ($\# = n$).
* **Canonical infinite non-example (Halmos §13):** The successor map $f : \omega \to \omega \setminus \{0\}$ given by $f(n) = n^+$ is a bijection from $\omega$ onto a proper subset of itself.
* **Canonical infinite non-example (Rudin 2.5–2.6):** The positive integers $J = \mathbb{N}$ form a proper subset of $\mathbb{Z}$, yet $J \sim \mathbb{Z}$ via $0, 1, -1, 2, -2, \dots$.

:::question[Learner-Generated Example Challenge]
Construct an explicit bijection from the set of even positive integers onto a proper subset of itself, demonstrating that it cannot be finite.
:::

| Criterion | Finite Set | Infinite Set |
| :--- | :--- | :--- |
| Bijection with some $n \in \omega$ | Exists and is unique ($n = \#(E)$) | Does not exist |
| Bijection with a proper subset | Impossible (Pigeonhole Principle) | Always possible (via [[axiom-of-choice]]) |
| Canonical witness | $\{0, 1, \dots, n - 1\}$ or $J_n$ | $\omega = \mathbb{N}_0$, $\mathbb{N}$, $\mathbb{Z}$ |
