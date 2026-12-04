---
uid: MK-XT9K4H
kind: technique
subtype: proof_strategy
slug: strategy-strong-induction
status: canonical
schema_version: 2.0.0
lang: en
title_fa: راهبرد استقرای قوی
title_en: Strategy of Strong Induction
aliases: []
slogan_fa: استفاده از درستی گزاره برای تمام مقادیر کوچکتر در گام استقرا
slogan_en: Assuming P(k) for all k < n in the inductive step
msc_primary: '03B10'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: apply
bloom_knowledge: procedural
dok: 3
sources:
  - velleman-3e#Sec6.4:p303-309
authors:
  - human:arsalan-dalvand
created: '2026-12-03T20:50:22Z'
updated: '2026-12-03T20:50:22Z'
rel_requires:
  - principle-of-mathematical-induction
tags:
  - strong-induction
  - proof-strategy
  - induction
  - stage1-english
---

:::abstract[Core Idea and Golden Trigger]
In ordinary induction ([[principle-of-mathematical-induction]]), the inductive step assumes only $P(n)$ to prove $P(n+1)$. When establishing $P(n)$ requires the property for smaller numbers other than $n-1$—such as $n-m$, proper divisors $a, b < n$, or both $n-2$ and $n-1$—**strong induction** lets us assume $\forall k < n\, P(k)$ as our inductive hypothesis (Velleman §6.4, pp. 303–304).
:::

---

## 1. Trigger Cues and Execution Procedure (Velleman §6.4, pp. 303–304)

Following [[theory-foundations-to-topology]], $\mathbb{N}_0 = \{0, 1, 2, \dots\}$ denotes Velleman's set of natural numbers (while $\mathbb{N} = \{1, 2, 3, \dots\}$).

:::definition[Strong Induction Proof Strategy]{#strategy}
To prove a goal of the form $\forall n \in \mathbb{N}_0\, P(n)$:

Prove the single universal conditional statement

$$
\forall n \in \mathbb{N}_0\,[(\forall k < n\, P(k)) \to P(n)],
$$

where both $n$ and $k$ range over $\mathbb{N}_0$. Most directly: let $n \in \mathbb{N}_0$ be arbitrary, assume the **inductive hypothesis** $\forall k < n\, P(k)$, and prove $P(n)$.
:::

1. **Trigger cue 1 (Non-unit step backward):** The problem reduces $n$ to $n - m$ (for $m \ge 1$) or to proper factors $1 < a, b < n$, rather than to $n - 1$.
2. **Trigger cue 2 (Strong recursion):** A sequence is defined using two or more previous terms, such as the Fibonacci recurrence $F_n = F_{n-2} + F_{n-1}$ for $n \ge 2$ (Velleman, p. 307).
3. **Execution steps:** Introduce arbitrary $n \in \mathbb{N}_0$, assume $\forall k < n\, P(k)$, split into cases whenever small values of $n$ cannot use the general backward step, and apply universal instantiation ([[strategy-using-quantified-givens]]) to whichever $k < n$ is needed.

---

## 2. Why Strong Induction Works and the Base-Case Subtlety

Velleman (§6.4, p. 304) explains why no separate base case is logically required in the formal statement of strong induction:

1. **At $n = 0$:** Instantiating $\forall n\,[(\forall k < n\, P(k)) \to P(n)]$ at $n = 0$ yields $(\forall k < 0\, P(k)) \to P(0)$. Because no $k \in \mathbb{N}_0$ satisfies $k < 0$, the antecedent $\forall k < 0\, P(k)$ is **vacuously true** (see [[pitfall-vacuous-truth]]). By modus ponens ([[rules-modus-ponens-and-modus-tollens]]), $P(0)$ holds.
2. **At $n = 1$:** The only $k \in \mathbb{N}_0$ with $k < 1$ is $k = 0$. Since $P(0)$ is true, $\forall k < 1\, P(k)$ holds, so modus ponens yields $P(1)$.
3. **Continuing for $n = 2, 3, \dots$:** Once $P(0), P(1), \dots, P(n-1)$ are established, $\forall k < n\, P(k)$ holds, yielding $P(n)$ for every $n \in \mathbb{N}_0$.

| Aspect | Ordinary Induction | Strong Induction |
| :--- | :--- | :--- |
| **Inductive hypothesis** | $P(n)$ for the single predecessor | $\forall k < n\, P(k)$ for *all* smaller $k \in \mathbb{N}_0$ |
| **Base case in form** | Explicit proof of $P(0)$ (or $P(n_0)$) | Built into $n = 0$ via vacuous truth, or split as initial cases |
| **Canonical examples** | Sum of powers of $2$, $n! > 2^n$ | Division algorithm, prime factorization, Fibonacci formula ([[strong-induction-worked-examples]]) |

---

## 3. Validity Boundary and Common Traps

:::warning[The Initial-Cases Subtlety (Velleman §6.4, p. 309)]
Although the formal template of strong induction omits a separate base-case header, any proof whose general argument invokes $k = n - 2$ (or $k = n - m$) **must** treat small values of $n$ in separate cases so that $k \in \mathbb{N}_0$ is guaranteed! For example, the Fibonacci proof checks $n = 0$ and $n = 1$ separately before applying $F_n = F_{n-2} + F_{n-1}$ for $n \ge 2$. Failing to isolate small-$n$ cases breaks the proof (see [[pitfall-induction-base-and-step-errors]]). When a contradiction proof naturally searches for a minimal counterexample, consider [[well-ordering-principle]] instead.
:::
