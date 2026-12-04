---
uid: MK-S78QNN
kind: pitfall
subtype: logical_fallacy
slug: pitfall-induction-base-and-step-errors
status: canonical
schema_version: 2.0.0
lang: en
title_fa: تله‌های پایه و گام استقرا
title_en: Pitfalls in Induction Base Cases and Inductive Steps
aliases: []
slogan_fa: خطاهای رایج در حذف پایه استقرا یا شکست گام استقرا در مقادیر کوچک
slogan_en: Common errors from omitting base cases or failing inductive steps at small n
msc_primary: '03B10'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: analyze
bloom_knowledge: conceptual
dok: 2
sources:
  - velleman-3e#Sec6.1:p273-278
  - velleman-3e#Sec6.4:p303-309
authors:
  - human:arsalan-dalvand
created: '2026-12-03T20:50:22Z'
updated: '2026-12-03T20:50:22Z'
rel_requires:
  - principle-of-mathematical-induction
  - strategy-strong-induction
tags:
  - induction
  - strong-induction
  - pitfall
  - stage1-english
---

:::pitfall[Misconception - Skipping the Base Case, Circular Hypotheses, and Broken Small-n Bridges]{#pitfall}
* **Common Mistake:** Proving only the inductive step $P(n) \to P(n+1)$ without checking the base case, treating the inductive hypothesis $P(n)$ as if $\forall n\, P(n)$ were already assumed, or writing an inductive step that silently fails for small values of $n$.
* **Root Cause:** Forgetting that induction works by launching a chain of modus ponens from a verified starting value (Velleman §6.1, pp. 273–278) and that every backward reference in [[strategy-strong-induction]] must stay inside the valid domain (Velleman §6.4, pp. 304, 309).
:::

---

## 1. Three Classic Induction Pitfalls (Velleman §§6.1–6.4)

| Pitfall | Faulty Proof Move | Why It Fails / Correct Rule | Source |
| :--- | :--- | :--- | :--- |
| **Skipping the base case** | Proving $\forall n \in \mathbb{N}_0\,(P(n) \to P(n+1))$ while omitting $P(0)$ (or the shifted base $P(n_0)$) | Modus ponens ([[rules-modus-ponens-and-modus-tollens]]) cannot fire without $P(0)$; an implication $P(n) \to P(n+1)$ can be valid even when $P(n)$ is false for every $n$ | §6.1, pp. 273–275 |
| **Circularly assuming $\forall n\, P(n)$** | Fixing arbitrary $n$, assuming $P(n)$, and claiming "since $n$ was arbitrary, $P$ holds for all natural numbers, so $P(n+1)$ holds" | The inductive hypothesis assumes $P(n)$ for **one fixed** $n$, not $\forall n\, P(n)$ (see [[pitfall-variable-reuse-and-proof-scope]]); claiming $\forall n\, P(n)$ inside the step begs the question | §6.1, pp. 274–276 |
| **Broken small-$n$ bridge** | Proving a step that secretly requires $n \ge 5$ or $n \ge 2$, then claiming the result for all $n \in \mathbb{N}_0$ without checking smaller values | In Example 6.1.3 ($2^n > n^2$), the step uses $n^2 \ge 5n > 2n+1$, which fails for $n < 5$ (and indeed $2^3 < 3^2$). In Theorem 6.4.3 ($F_n$), the recurrence needs $n \ge 2$, so $n=0$ and $n=1$ must be checked separately | §6.1, pp. 277–278; §6.4, pp. 307–309 |

---

## 2. The Strong Induction "No Base Case" Nuance (Velleman §6.4, pp. 304, 309)

Students sometimes misread Velleman's remark that [[strategy-strong-induction]] needs no separate base case as permission to ignore $n = 0$ or small values. In reality:

1. **At $n = 0$:** The statement $(\forall k < 0\, P(k)) \to P(0)$ has a vacuously true antecedent, so your proof of $P(n)$ **must** still succeed at $n = 0$ without assuming any $k < 0$ exists.
2. **At $n = 1$ or other threshold values:** Whenever your proof invokes $n - 1$, $n - 2$, or $n - m$, you must verify that those indices lie in $\mathbb{N}_0$ (or split off the initial cases explicitly, as in [[strong-induction-worked-examples]]).

---

## 3. Exam-Time Prevention Checklist

1. **Base-case audit:** Verify that the base value $n_0$ matches the exact starting point of the universal claim ($\forall n \ge n_0\, P(n)$).
2. **Quantifier-scope audit:** Write "Let $n \ge n_0$ be arbitrary and suppose $P(n)$ holds for this $n$"—never "Suppose $P(n)$ holds for all $n$."
3. **Bridge-threshold audit:** Check every inequality or index shift in the inductive step (such as $n \ge 5$ or $n - 2 \ge 0$) to confirm it holds starting at $n = n_0$.

:::quick-check[True or False: If you verify $P(0)$ and prove $P(n) \to P(n+1)$ using an algebraic step that is valid only for $n \ge 2$, then mathematical induction establishes $\forall n \in \mathbb{N}_0\, P(n)$.]{answer="false"}
False. The links $P(0) \to P(1)$ and $P(1) \to P(2)$ remain unproved; you must either check $P(1)$ and $P(2)$ directly as additional base cases or supply a step valid for all $n \ge 0$.
:::
