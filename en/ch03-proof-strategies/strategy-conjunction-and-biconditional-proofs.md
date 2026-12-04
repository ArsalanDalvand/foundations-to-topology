---
uid: MK-K7GCBY
kind: technique
subtype: proof_strategy
slug: strategy-conjunction-and-biconditional-proofs
status: canonical
schema_version: 2.0.0
lang: en
title_fa: استراتژی برهان عطف و دوشرطی
title_en: Conjunction and Biconditional Proof Strategies
aliases: []
slogan_fa: تفکیک هدف عطفی و اثبات دوشرطی در دو جهت
slogan_en: Splitting conjunctions and proving biconditionals in both directions
msc_primary: '03B05'
tracks:
- pure_university
- cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: apply
bloom_knowledge: procedural
dok: 2
sources:
- velleman-3e#Sec3.4:p130-139
authors:
- human:arsalan-dalvand
created: '2026-12-03T20:37:01Z'
updated: '2026-12-03T20:37:01Z'
rel_requires:
- biconditional-connective
- subset-and-set-equality
- strategy-proving-universal-goals
tags:
- proof-strategies
- conjunction
- biconditional
- set-equality
- stage1-english
---

:::abstract[Core Idea and When to Use]
Conjunctions and biconditionals decompose cleanly into independent subproblems (Velleman §3.4, pp. 130–139). A goal or given of the form $P \land Q$ splits into $P$ and $Q$ separately, while a biconditional $P \leftrightarrow Q$ splits into two conditional directions $P \to Q$ and $Q \to P$—or, when every step is reversible, collapses into a single string of equivalences.
:::

---

## 1. Conjunction, Biconditional, and Set Equality Protocols

### Conjunctions ($P \land Q$, Velleman §3.4, pp. 130–131)

* **To prove a goal $P \land Q$:** Prove $P$ and $Q$ separately as two goals.
* **To use a given $P \land Q$:** Treat it as two separate givens: $P$, and $Q$.

### Biconditionals ($P \leftrightarrow Q$, Velleman §3.4, pp. 132, 136)

Because $P \leftrightarrow Q \equiv (P \to Q) \land (Q \to P)$ ([[biconditional-connective]]):

* **To prove a goal $P \leftrightarrow Q$:** Prove $(\to)$ $P \to Q$ and $(\leftarrow)$ $Q \to P$ separately. If the steps for $Q \to P$ are the exact reverse of $P \to Q$, you may instead write a justified string of equivalences $P \iff R \iff Q$.
* **To use a given $P \leftrightarrow Q$:** Treat it as two separate givens: $P \to Q$ and $Q \to P$.

### Two Standard Strategies for Set Equality ($A = B$, Velleman §3.4, pp. 136–137)

By [[subset-and-set-equality]], $A = B$ can be proven in either of two canonical ways:

1. **Elementhood biconditional:** Let $x$ be arbitrary and prove $x \in A \leftrightarrow x \in B$ (often as a reversible string of `iff` steps).
2. **Double inclusion:** Prove the conjunction $(A \subseteq B) \land (B \subseteq A)$ by proving $A \subseteq B$ and $B \subseteq A$ separately.

---

## 2. Worked Examples from Velleman

### Example 3.4.1: Splitting a Conjunction Goal (Velleman §3.4, pp. 131–132)

**Theorem.** Suppose $A \subseteq B$, and $A$ and $C$ are disjoint. Then $A \subseteq B \setminus C$.

**Scratch work.** Let $x \in A$ be arbitrary; the goal $x \in B \setminus C$ means $x \in B \land x \notin C$, which splits into two separate goals. Reexpressing $A \cap C = \emptyset$ via [[quantifier-negation-laws]], [[de-morgans-and-algebraic-logic-laws]], and [[conditional-laws]] yields $\forall y\,(y \in A \to y \notin C)$:

::::split
:::pane[Givens]
* $A \subseteq B$
* $A \cap C = \emptyset$
* $x \in A$
:::

:::pane[Goals]
* $x \in B$
* $x \notin C$
:::
::::

**Proof.** Suppose $x \in A$. Since $A \subseteq B$, it follows that $x \in B$, and since $A$ and $C$ are disjoint, we must have $x \notin C$. Thus $x \in B \setminus C$. Since $x$ was an arbitrary element of $A$, we can conclude that $A \subseteq B \setminus C$. $\blacksquare$

### Definition 3.4.2 & Example 3.4.3: Two-Direction Biconditional (Velleman §3.4, pp. 132–134)

An integer $x$ is **even** if $\exists k \in \mathbb{Z}\,(x = 2k)$, and **odd** if $\exists k \in \mathbb{Z}\,(x = 2k + 1)$. Every integer is either even or odd, but not both.

**Theorem.** Suppose $x$ is an integer. Then $x$ is even iff $x^2$ is even.

**Proof.** $(\to)$ Suppose $x$ is even. Then for some integer $k$, $x = 2k$. Therefore $x^2 = 4k^2 = 2(2k^2)$, so since $2k^2$ is an integer, $x^2$ is even. Thus, if $x$ is even then $x^2$ is even.

$(\leftarrow)$ We prove the contrapositive ([[strategy-proof-by-contrapositive]]). Suppose $x$ is odd. Then $x = 2k + 1$ for some integer $k$. Therefore $x^2 = (2k + 1)^2 = 4k^2 + 4k + 1 = 2(2k^2 + 2k) + 1$, so since $2k^2 + 2k$ is an integer, $x^2$ is odd. Thus, if $x^2$ is even then $x$ is even. $\blacksquare$

### Example 3.4.5: Set Equality via String of Equivalences (Velleman §3.4, pp. 136–137)

**Theorem.** Suppose $A, B$, and $C$ are sets. Then $A \cap (B \setminus C) = (A \cap B) \setminus C$.

**Proof.** Let $x$ be arbitrary. Then

$$
\begin{aligned}
x \in A \cap (B \setminus C) &\iff x \in A \land x \in B \setminus C \\
                             &\iff x \in A \land x \in B \land x \notin C \\
                             &\iff x \in (A \cap B) \land x \notin C \\
                             &\iff x \in (A \cap B) \setminus C.
\end{aligned}
$$

Thus $\forall x\,(x \in A \cap (B \setminus C) \leftrightarrow x \in (A \cap B) \setminus C)$, so $A \cap (B \setminus C) = (A \cap B) \setminus C$. $\blacksquare$

### Theorem 3.4.7: Combining Biconditional and Conjunction (Velleman §3.4, p. 139)

**Theorem 3.4.7.** For every integer $n$, $6 \mid n$ iff $2 \mid n$ and $3 \mid n$.

**Proof.** Let $n$ be an arbitrary integer. $(\to)$ Suppose $6 \mid n$. Then we can choose an integer $k$ such that $6k = n$. Therefore $n = 6k = 2(3k)$, so $2 \mid n$, and similarly $n = 6k = 3(2k)$, so $3 \mid n$.

$(\leftarrow)$ Suppose $2 \mid n$ and $3 \mid n$. Then we can choose integers $j$ and $k$ such that $n = 2j$ and $n = 3k$. Therefore $6(j - k) = 6j - 6k = 3(2j) - 2(3k) = 3n - 2n = n$, so $6 \mid n$. $\blacksquare$

---

## 3. Scope Boundaries and Common Pitfalls

:::warning[Never Assume the Biconditional or Equation You Are Trying to Prove]
* **Order of justification matters (Velleman §3.4, p. 138):** To prove $P \leftrightarrow Q$ (or an algebraic identity such as $(a+b)^2 - 4(a-b)^2 = (3b-a)(3a-b)$ in Example 3.4.6), never start by asserting $P \leftrightarrow Q$ and simplifying both sides until they match. Instead, start from $P$ and chain justified equivalences forward to $Q$.
* **Verify reversibility:** Only use a single string of `iff` steps when every step holds in both directions. When the two directions need different techniques (as in Example 3.4.3), prove $(\to)$ and $(\leftarrow)$ separately.
:::
