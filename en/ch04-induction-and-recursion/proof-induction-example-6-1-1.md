---
uid: MK-YA1VVT
kind: proof
subtype: rigorous
slug: proof-induction-example-6-1-1
status: canonical
schema_version: 2.0.0
lang: en
title_fa: برهان مجموع توان‌های دو با استقرا
title_en: Proof of Sum of Powers of Two by Induction
aliases: []
slogan_fa: اثبات فرمول مجموع توان‌های دو با پایه و گام استقرای ریاضی
slogan_en: Inductive proof of the sum of powers of two formula
msc_primary: '11A05'
tracks:
- pure_university
- cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: apply
bloom_knowledge: procedural
dok: 2
verification_tier: L0_schema
proof_methods:
- induction
is_constructive: false
sources:
- velleman-3e#Sec6.1:p274-276
authors:
- human:arsalan-dalvand
created: '2026-12-03T20:50:22Z'
updated: '2026-12-03T20:50:22Z'
rel_proves:
- theorem-induction-example-6-1-1
rel_uses_technique:
- principle-of-mathematical-induction
tags:
- mathematical-induction
- powers-of-two
- rigorous-proof
- stage1-english
---

:::abstract[Proof Roadmap and Motivation]
* **Primary strategy:** Mathematical induction ([[principle-of-mathematical-induction]]).
* **Three-line roadmap:** Verify the base case $n = 0$ directly $\leftarrow$ assume the identity for an arbitrary $n \in \mathbb{N}_0$ $\leftarrow$ add $2^{n+1}$ to both sides and simplify $2 \cdot 2^{n+1} - 1 = 2^{n+2} - 1$.
* **Motivation:** The left side for $n + 1$ equals the left side for $n$ plus the single extra term $2^{n+1}$ (Velleman §6.1, Example 6.1.1, pp. 274–275).
:::

---

## 1. Givens–Goal Scratch Work (Velleman pp. 274–275)

Let $P(n)$ be the statement $2^0 + 2^1 + \cdots + 2^n = 2^{n+1} - 1$. After verifying $P(0)$, the induction step asks us to prove $\forall n \in \mathbb{N}_0\,(P(n) \to P(n + 1))$:

::::split{ratio="50:50"}
:::pane[Givens for Induction Step]
* $n \in \mathbb{N}_0$
* $2^0 + 2^1 + \cdots + 2^n = 2^{n+1} - 1$
:::

:::pane[Goal for Induction Step]
* $2^0 + 2^1 + \cdots + 2^{n+1} = 2^{n+2} - 1$
:::
::::

Comparing the two left-hand sides shows that adding $2^{n+1}$ to both sides of the inductive hypothesis turns the given equation directly into the goal.

---

## 2. Interactive Formal Proof

:::::proof[Complete Inductive Proof]

::::step[Step 1: Verify the Base Case at Zero]{uses="H1" cites="principle-of-mathematical-induction"}
We use [[principle-of-mathematical-induction]] over $\mathbb{N}_0$ ($H1$). Setting $n = 0$, we obtain

$$
2^0 = 1 = 2^1 - 1,
$$

so the base case $P(0)$ holds as required.

:::warrant[Why does the base case start at n = 0?]
By hypothesis $H1$, the domain is $\mathbb{N}_0 = \{0, 1, 2, \dots\}$. Checking the smallest element $n = 0$ anchors the chain of implications in [[principle-of-mathematical-induction]].
:::
::::

::::step[Step 2: State the Inductive Hypothesis for an Arbitrary Number]{uses="H1" cites="strategy-proving-universal-goals"}
For the induction step, let $n \in \mathbb{N}_0$ be an arbitrary natural number ($H1$) and suppose that

$$
2^0 + 2^1 + \cdots + 2^n = 2^{n+1} - 1.
$$

:::warrant[Why is assuming P(n) valid here?]
To prove $\forall n \in \mathbb{N}_0\,(P(n) \to P(n + 1))$, [[strategy-proving-universal-goals]] lets us fix an arbitrary $n \in \mathbb{N}_0$ and assume the antecedent $P(n)$ as a temporary given to deduce $P(n + 1)$.
:::
::::

::::step[Step 3: Extend the Sum to n + 1 and Conclude]{uses="H1" cites="principle-of-mathematical-induction" proves="G"}
Separating the final term $2^{n+1}$ and substituting the inductive hypothesis gives

$$
\begin{aligned}
2^0 + 2^1 + \cdots + 2^{n+1} &= (2^0 + 2^1 + \cdots + 2^n) + 2^{n+1} \\
&= (2^{n+1} - 1) + 2^{n+1} \\
&= 2 \cdot 2^{n+1} - 1 \\
&= 2^{n+2} - 1.
\end{aligned}
$$

Thus $P(n) \to P(n + 1)$ holds for every $n \in \mathbb{N}_0$ ($H1$). By [[principle-of-mathematical-induction]], $2^0 + 2^1 + \cdots + 2^n = 2^{n+1} - 1$ for every $n \in \mathbb{N}_0$. $\blacksquare$

:::warrant[Why do the base case and induction step establish the goal for all n?]
Together, $P(0)$ and $\forall n \in \mathbb{N}_0\,(P(n) \to P(n + 1))$ imply $P(1), P(2), P(3), \dots$ by repeated applications of modus ponens ([[rules-modus-ponens-and-modus-tollens]]).
:::
::::

::::step[Distractor: Assume the Formula Holds for Every Natural Number]{distractor reason="Assuming the formula for all natural numbers in the inductive step is circular because it presupposes the goal; the inductive hypothesis must hold only for one arbitrary fixed n."}
Suppose $2^0 + 2^1 + \cdots + 2^k = 2^{k+1} - 1$ holds for every $k \in \mathbb{N}_0$; in particular, setting $k = n + 1$ immediately yields $2^0 + 2^1 + \cdots + 2^{n+1} = 2^{n+2} - 1$.
::::

:::::

---

* **Nature of proof:** Non-constructive (establishes a universal algebraic identity via induction rather than constructing a new mathematical object).
