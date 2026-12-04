---
uid: MK-KJDY21
kind: pitfall
subtype: logical_fallacy
slug: pitfall-variable-reuse-and-proof-scope
status: canonical
schema_version: 2.0.0
lang: en
title_fa: تله استفاده مجدد از متغیر و دامنه برهان
title_en: Variable Reuse and Proof Scope Pitfall
aliases: []
slogan_fa: خطای به‌کارگیری نام متغیر تکراری یا بیرون از دامنه تعریف
slogan_en: Avoiding variable name collisions and out-of-scope references
msc_primary: '03B10'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: evaluate
bloom_knowledge: procedural
dok: 2
sources:
  - velleman-3e#Sec3.1:p91-92
  - velleman-3e#Sec3.2:p104
  - velleman-3e#Sec3.3:p113-114,p120-127
authors:
  - human:arsalan-dalvand
created: '2026-12-03T20:37:01Z'
updated: '2026-12-03T20:37:01Z'
rel_requires:
  - strategy-reexpressing-negations-and-contradiction
  - strategy-using-quantified-givens
tags:
  - proof-strategies
  - pitfall
  - variable-scope
  - stage1-english
---

:::pitfall[Misconception - Variable Collisions, Circular Assertions, and Misread Proof Scope]{#pitfall}
* **Common Mistake:** Reusing an already-bound variable name during existential instantiation or universal generalization, asserting the conclusion (or an unproven claim) as if it were a given, or misreading which assumption is discharged when a nested proof by contradiction reaches a contradiction.
* **Root Cause:** Ignoring variable freshness, confusing *assumptions* with *assertions*, and failing to track nested subproof indentation and scope (Velleman §3.1 pp. 91–92, §3.2 p. 104, §3.3 pp. 113–114, 120–127).
:::

---

## 1. Four Classic Proof-Scope Pitfalls (Velleman §§3.1–3.3)

| Pitfall | Faulty Proof Move | Why It Fails / Correct Rule | Source |
| :--- | :--- | :--- | :--- |
| **Variable reuse in existential instantiation** | In Theorem 3.3.7 ($a \mid b$ and $b \mid c$), instantiating $\exists k \in \mathbb{Z}\,(ka = b)$ and $\exists k \in \mathbb{Z}\,(kb = c)$ with the *same* $k$ | Forces two independent witnesses to be identical; introduce distinct fresh integers $m$ and $n$ so $ma = b$ and $nb = c$ (see [[strategy-using-quantified-givens]]) | §3.3, pp. 126–127 |
| **Reusing an in-use variable as arbitrary** | Letting $x$ be "arbitrary" when $x$ already names a fixed object in the givens | Violates arbitrariness by silently equating the new object with the old $x$; rename the bound variable to an unused letter $y$ (see [[strategy-proving-universal-goals]]) | §3.3, pp. 113–114 |
| **Assuming the conclusion (circular reasoning)** | Starting a proof of $P \to Q$ by supposing $Q$ and deriving $P$, or asserting a claim before justifying it | Confuses an assumption with an assertion and proves the converse $Q \to P$ instead of $P \to Q$; obey Velleman's motto: *"I shall make no assertion before its time"* | §3.1, pp. 91–92 |
| **Misreading nested contradiction scope** | Worrying that a contradiction inside a nested subproof might refute an outer hypothesis instead of the innermost assumption | In Example 3.2.2, under outer givens $x^2 + y = 13$ and $y \neq 4$, supposing $x = 3$ yields $y = 4$ (contradiction). Within the outer scope, if the outer givens hold, the culprit *must* be $x = 3$, validly discharging $x \neq 3$ | §3.2, p. 104 |

---

## 2. Why Nested Contradiction Scope Works (Velleman §3.2, p. 104)

In Example 3.2.2 (proving $(x^2 + y = 13 \land y \neq 4) \to x \neq 3$), the proof has two nested scopes:

1. **Outer conditional scope:** Suppose $x^2 + y = 13$ and $y \neq 4$. Everything inside this scope is proved *under* these hypotheses.
2. **Inner contradiction scope:** Suppose $x = 3$. Substituting yields $9 + y = 13$, so $y = 4$, contradicting $y \neq 4$.

When the contradiction arrives, we do **not** need to prove that the outer givens are true. We only need to show that *if* $x^2 + y = 13$ and $y \neq 4$ are both true, then $x = 3$ cannot also be true—which is precisely what discharges the inner scope to conclude $x \neq 3$ (see [[strategy-reexpressing-negations-and-contradiction]]).

---

## 3. Exam-Time Prevention Checklist

1. **Introduce before use:** Never write a statement with a free variable $x$ unless $x$ was already declared as a hypothesis, an arbitrary object ("Let $x$ be arbitrary"), an explicit witness ("Let $x = \dots$"), or a fresh existential constant (Velleman, p. 124).
2. **Freshness audit:** Every existential instantiation ($\exists x\, P(x)$) and every universal goal ($\forall x\, P(x)$) must use a variable letter not currently active in the givens list.
3. **Scope-closing audit:** Check that every "Suppose ..." assumption is closed by the matching conclusion (conditional, contradiction, or case closure) and never leaks outside its subproof.

:::quick-check[True or False: If a proof has two givens $\exists k \in \mathbb{Z}\,(a = 2k)$ and $\exists k \in \mathbb{Z}\,(b = 2k)$, it is valid to instantiate both with the same variable $k$ and write $a = 2k$ and $b = 2k$.]{answer="false"}
False. That would falsely force $a = b$; the two existential givens only guarantee potentially distinct integers $k_1, k_2 \in \mathbb{Z}$ with $a = 2k_1$ and $b = 2k_2$.
:::
