---
uid: MK-KPY1J3
kind: technique
subtype: proof_strategy
slug: strategy-proving-universal-goals
status: canonical
schema_version: 2.0.0
lang: en
title_fa: استراتژی اثبات هدف‌های عمومی
title_en: Proving Universal Goals Strategy
aliases: []
slogan_fa: انتخاب شیء دلخواه برای اثبات گزاره‌های دارای سور عمومی
slogan_en: Proving universal goals by introducing an arbitrary object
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
- velleman-3e#Sec3.3:p113-118
authors:
- human:arsalan-dalvand
created: '2026-12-03T20:37:01Z'
updated: '2026-12-03T20:37:01Z'
rel_requires:
- universal-quantifier
- givens-goal-proof-framework
tags:
- proof-strategies
- universal-quantifier
- arbitrary-element
- stage1-english
---

:::abstract[Core Idea and When to Use]
To prove a universal statement $\forall x\, P(x)$, you do not check every object in the universe one by one. Instead, you reason about a **single arbitrary object** $x$ with no extra assumptions and prove $P(x)$ (Velleman §3.3, pp. 113–116). Because the reasoning works no matter which value $x$ represents, the statement holds for all $x$.
:::

---

## 1. Trigger Cues and Execution Protocol

### Unbounded Universal Goal

When your goal has the form $\forall x\, P(x)$ (see [[universal-quantifier]]), introduce a **fresh** variable $x$ to stand for an arbitrary object and replace the goal with $P(x)$ (Velleman §3.3, p. 114).

::::split
:::pane[Before Strategy]
* **Givens:** —
* **Goal:** $\forall x\, P(x)$
:::

:::pane[After Strategy]
* **Givens:** — *(no assumptions on $x$)*
* **Goal:** $P(x)$
:::
::::

**Form of final proof:**

> Let $x$ be arbitrary.
> *[Proof of $P(x)$ goes here.]*
> Since $x$ was arbitrary, we can conclude that $\forall x\, P(x)$.

If the letter $x$ is already in use as a free variable in the proof, choose an unused variable such as $y$, rewrite the goal as $\forall y\, P(y)$, let $y$ be arbitrary, and prove $P(y)$ ([[free-and-bound-variables]], Velleman §3.3, p. 114).

### Universal-Conditional and Bounded Universal Goals

Many mathematical goals have the form $\forall x\,(P(x) \to Q(x))$ or the bounded form $\forall x \in A\, P(x)$, which means $\forall x\,(x \in A \to P(x))$ ([[universal-quantifier]]). Combine this strategy with [[givens-goal-proof-framework]] (Velleman §3.3, p. 116):

1. Let $x$ be an arbitrary object (often left implicit when introducing $x$).
2. Assume $P(x)$ (or $x \in A$) as a new given.
3. Prove $Q(x)$ (or $P(x)$).

Mathematicians often write simply "Suppose $x \in A$" and condense or omit the closing summary sentences once the structure is clear (Velleman §3.3, p. 116).

---

## 2. Worked Examples from Velleman

### Example 3.3.1: Proving a Set Inclusion (Velleman §3.3, pp. 114–115)

**Theorem.** Suppose $A, B$, and $C$ are sets, and $A \setminus B \subseteq C$. Then $A \setminus C \subseteq B$.

**Scratch work.** Unpacking the definition of subset ([[subset-and-set-equality]]) reveals that the goal $A \setminus C \subseteq B$ means $\forall x\,(x \in A \setminus C \to x \in B)$. Letting $x$ be arbitrary reduces the problem directly to [[theorem-set-difference-contradiction]]:

::::split
:::pane[Givens]
* $A \setminus B \subseteq C$
:::

:::pane[Goal Transformation]
* $A \setminus C \subseteq B$
* $\forall x\,(x \in A \setminus C \to x \in B)$
* $x \in A \setminus C \to x \in B$ *(with $x$ arbitrary)*
:::
::::

**Proof.** Let $x$ be arbitrary. Suppose $x \in A \setminus C$. This means that $x \in A$ and $x \notin C$. Suppose $x \notin B$. Then $x \in A \setminus B$, so since $A \setminus B \subseteq C$, $x \in C$. But this contradicts the fact that $x \notin C$. Therefore $x \in B$. Thus, if $x \in A \setminus C$ then $x \in B$. Since $x$ was arbitrary, we can conclude that $\forall x\,(x \in A \setminus C \to x \in B)$, so $A \setminus C \subseteq B$. $\blacksquare$

### Example 3.3.2: Conditional Leading to a Bounded Universal Goal (Velleman §3.3, pp. 116–117)

**Theorem.** Suppose $A$ and $B$ are sets. If $A \cap B = A$ then $A \subseteq B$.

**Scratch work.** First assume the antecedent $A \cap B = A$. The remaining goal $A \subseteq B$ means $\forall x\,(x \in A \to x \in B)$, so we let $x$ be arbitrary, assume $x \in A$, and aim for $x \in B$:

::::split
:::pane[Givens]
* $A \cap B = A$
* $x \in A$
:::

:::pane[Goal]
* $x \in B$
:::
::::

**Proof.** Suppose $A \cap B = A$, and suppose $x \in A$. Then since $A \cap B = A$, $x \in A \cap B$, so $x \in B$. Since $x$ was an arbitrary element of $A$, we can conclude that $A \subseteq B$. $\blacksquare$

---

## 3. Scope Boundaries and Common Pitfalls

:::warning[Keep the Arbitrary Variable Truly Arbitrary and Fresh]
* **Never plug in a specific example:** Verifying $P(3)$ does not prove $\forall x\, P(x)$; you may make *no* assumptions about $x$ beyond those explicitly stated in the bounded quantifier or antecedent.
* **Never reuse an active variable:** If $x$ already stands for a fixed object in the proof, reusing $x$ silently forces the new object to equal the old one (see [[pitfall-variable-reuse-and-proof-scope]]).
* **Avoid reasoning about "all $x$'s" at once:** If your draft repeats phrases like "every element of $A \setminus C$", you are bypassing this strategy and making the proof harder than necessary (Velleman §3.3, pp. 115–116).
:::
