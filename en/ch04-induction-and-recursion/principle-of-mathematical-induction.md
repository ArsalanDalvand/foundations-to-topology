---
uid: MK-7TR55Y
kind: technique
subtype: proof_strategy
slug: principle-of-mathematical-induction
status: canonical
schema_version: 2.0.0
lang: en
title_fa: اصل استقرای ریاضی
title_en: Principle of Mathematical Induction
aliases: []
slogan_fa: اثبات گزاره‌های سوری روی اعداد طبیعی با پایه و گام استقرا
slogan_en: Proving universal statements over natural numbers via base case and inductive step
msc_primary: '03B10'
tracks:
- pure_university
- cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: apply
bloom_knowledge: procedural
dok: 2
sources:
- velleman-3e#Sec6.1:p273-279
authors:
- human:arsalan-dalvand
created: '2026-12-03T20:50:22Z'
updated: '2026-12-03T20:50:22Z'
rel_requires:
- strategy-proving-universal-goals
- givens-goal-proof-framework
tags:
- mathematical-induction
- proof-strategies
- base-case
- inductive-step
- stage1-english
---

:::abstract[Core Idea and When to Use]
Mathematical induction proves universal statements over the natural numbers by exploiting how the natural numbers are generated: start at a base value and repeatedly add $1$ (Velleman §6.1, p. 273). Rather than checking infinitely many cases individually, you verify the starting value and prove that truth always passes from $n$ to $n + 1$.
:::

---

## 1. Convention Note on the Natural Numbers

Under our course convention (positive-integers convention), $\mathbb{N} = \{1, 2, 3, \dots\}$ denotes the positive integers. Velleman includes $0$ in the natural numbers; we write $\mathbb{N}_0 = \{0, 1, 2, \dots\}$ whenever $0$ is included (Velleman §6.1, p. 273).

Accordingly, an induction over $\mathbb{N}_0$ uses base case $n = 0$, whereas an induction over $\mathbb{N}$ uses base case $n = 1$. More generally, to prove $\forall n \ge n_0\, P(n)$, start the base case at $n = n_0$ (see [[induction-inequalities-and-shifted-base]]).

---

## 2. Trigger Cues and Execution Protocol

Use mathematical induction when the goal has the form $\forall n \in \mathbb{N}_0\, P(n)$ (or $\forall n \in \mathbb{N}\, P(n)$). Instead of proving $P(n)$ directly for an arbitrary $n$, split the proof into two subgoals (Velleman §6.1, p. 273):

1. **Base case:** Prove $P(0)$ (or $P(1)$ when the domain is $\mathbb{N}$).
2. **Induction step:** Prove $\forall n \in \mathbb{N}_0\,(P(n) \to P(n + 1))$.

To execute the induction step, combine [[strategy-proving-universal-goals]] with [[givens-goal-proof-framework]] (Velleman §6.1, p. 276): let $n \in \mathbb{N}_0$ be arbitrary, assume $P(n)$ (called the **inductive hypothesis**), and prove $P(n + 1)$.

::::split{ratio="50:50"}
:::pane[Before Induction Strategy]
* **Givens:** —
* **Goal:** $\forall n \in \mathbb{N}_0\, P(n)$
:::

:::pane[After Strategy for Induction Step]
* **Givens:** $n \in \mathbb{N}_0$, $P(n)$ *(inductive hypothesis)*
* **Goal:** $P(n + 1)$
:::
::::

**Form of final proof (Velleman §6.1, p. 273):**

> **Base case:** *[Proof of $P(0)$ goes here.]*
> **Induction step:** *[Proof of $\forall n \in \mathbb{N}_0\,(P(n) \to P(n + 1))$ goes here.]*

### Why Induction Works

Once $P(0)$ and $\forall n \in \mathbb{N}_0\,(P(n) \to P(n + 1))$ are proved, instantiating the induction step at $n = 0$ gives $P(0) \to P(1)$, so modus ponens ([[rules-modus-ponens-and-modus-tollens]]) yields $P(1)$. Repeating modus ponens at $n = 1, 2, 3, \dots$ forces $P(n)$ to hold for every $n \in \mathbb{N}_0$ (Velleman §6.1, p. 275).

---

## 3. Worked Example: Divisibility by 3 (Velleman Example 6.1.2, pp. 276–277)

**Theorem.** For every $n \in \mathbb{N}_0$, $3 \mid (n^3 - n)$.

**Scratch work.** The base case $n = 0$ is immediate. For the induction step, let $n \in \mathbb{N}_0$ be arbitrary, assume $3 \mid (n^3 - n)$, and unpack the definition of divisibility (using [[strategy-using-quantified-givens]] and [[strategy-proving-existential-goals]]):

::::split{ratio="50:50"}
:::pane[Givens]
* $n \in \mathbb{N}_0$
* $\exists k \in \mathbb{Z}\,(3k = n^3 - n)$
:::

:::pane[Goal]
* $\exists j \in \mathbb{Z}\,(3j = (n + 1)^3 - (n + 1))$
:::
::::

Expanding $(n + 1)^3 - (n + 1)$ reveals $n^3 - n$ inside the expression, letting us substitute $3k$ and set $j = k + n^2 + n$.

**Proof.** We use mathematical induction.

* **Base case:** If $n = 0$, then $n^3 - n = 0 = 3 \cdot 0$, so $3 \mid (n^3 - n)$.
* **Induction step:** Let $n \in \mathbb{N}_0$ be arbitrary and suppose $3 \mid (n^3 - n)$. Choose $k \in \mathbb{Z}$ with $3k = n^3 - n$. Then

$$
\begin{aligned}
(n + 1)^3 - (n + 1) &= n^3 + 3n^2 + 3n + 1 - n - 1 \\
&= (n^3 - n) + 3n^2 + 3n \\
&= 3k + 3n^2 + 3n \\
&= 3(k + n^2 + n).
\end{aligned}
$$

Therefore $3 \mid ((n + 1)^3 - (n + 1))$, as required. $\blacksquare$

For the canonical summation example, see [[theorem-induction-example-6-1-1]]. For shifted base cases and inequalities, see [[induction-inequalities-and-shifted-base]].

---

## 4. Scope Boundaries and Common Pitfalls

:::warning[When Ordinary Induction Fails or Breaks Down]
* **Never skip the base case:** A valid induction step alone does not establish $P(n)$ for any $n$; the chain never starts (see [[pitfall-induction-base-and-step-errors]]).
* **Do not assume the goal for all $n$:** In the induction step, $P(n)$ is assumed only for one fixed arbitrary $n$, never for every natural number at once.
* **When $P(n + 1)$ needs earlier values:** If proving the next case requires $P(k)$ for values $k < n$ rather than only $P(n)$, switch to [[strategy-strong-induction]].
:::
