---
uid: MK-405TD5
kind: technique
subtype: proof_strategy
slug: strategy-proving-existential-goals
status: canonical
schema_version: 2.0.0
lang: en
title_fa: استراتژی اثبات هدف‌های وجودی
title_en: Proving Existential Goals Strategy
aliases: []
slogan_fa: یافتن و معرفی شاهد مشخص برای اثبات گزاره‌های وجودی
slogan_en: Proving existential goals by exhibiting a witness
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
- velleman-3e#Sec3.3:p117-120,p124-125
authors:
- human:arsalan-dalvand
created: '2026-12-03T20:37:01Z'
updated: '2026-12-03T20:37:01Z'
rel_requires:
- existential-quantifier
- givens-goal-proof-framework
tags:
- proof-strategies
- existential-quantifier
- witness
- stage1-english
---

:::abstract[Core Idea and When to Use]
To prove an existential goal $\exists x\, P(x)$, you only need to show that $P(x)$ holds for **at least one** object. Unlike universal goals where $x$ must be arbitrary, here you **choose a specific witness** for $x$ and verify that $P(x)$ is true for that choice (Velleman §3.3, pp. 117–120).
:::

---

## 1. Trigger Cues and Execution Protocol

When your goal has the form $\exists x\, P(x)$ (see [[existential-quantifier]]), select a particular value for $x$ that makes $P(x)$ true, add that assignment to your givens, and prove $P(x)$ (Velleman §3.3, p. 118).

::::split
:::pane[Before Strategy]
* **Givens:** —
* **Goal:** $\exists x\, P(x)$
:::

:::pane[After Strategy]
* **Givens:** —, $x = \text{(chosen value)}$
* **Goal:** $P(x)$
:::
::::

**Form of final proof:**

> Let $x = \text{(the value you decided on)}$.
> *[Proof of $P(x)$ goes here.]*
> Thus, $\exists x\, P(x)$.

If $x$ is already in use for another purpose in the proof, pick an unused variable $y$, rewrite the goal as $\exists y\, P(y)$, set $y = \text{(chosen value)}$, and prove $P(y)$ ([[free-and-bound-variables]], Velleman §3.3, p. 118).

### Finding the Witness: Scratch Work vs. Final Proof

In scratch work, you may discover the witness by any method—solving an equation $P(x)$ for $x$, guessing, or trial and error. **Do not include this discovery work in the final proof** (Velleman §3.3, p. 118). A proof justifies only why the chosen witness satisfies $P(x)$, not how you thought of it.

For a bounded existential goal $\exists x \in A\, P(x)$, you must verify **both** that your chosen witness belongs to $A$ and that $P(x)$ holds.

---

## 2. Worked Examples from Velleman

### Example 3.3.3: Finding a Real Witness by Solving an Equation (Velleman §3.3, pp. 119–120)

**Theorem.** For every real number $x$, if $x > 0$ then there is a real number $y$ such that $y(y + 1) = x$.

**Scratch work.** In symbols, the goal is $\forall x\,(x > 0 \to \exists y\,[y(y + 1) = x])$ over $\mathbb{R}$. Letting $x$ be arbitrary and assuming $x > 0$ leaves the existential goal $\exists y\,[y(y + 1) = x]$. Solving $y^2 + y - x = 0$ via the quadratic formula in scratch work gives

$$
y = \frac{-1 \pm \sqrt{1 + 4x}}{2}.
$$

Because $x > 0$, we have $1 + 4x > 0$, so $\sqrt{1 + 4x}$ is a well-defined real number. Either root works; we choose the plus sign:

::::split
:::pane[Givens]
* $x \in \mathbb{R}$, $x > 0$
* $y = \dfrac{-1 + \sqrt{1 + 4x}}{2}$
:::

:::pane[Goal]
* $y(y + 1) = x$
:::
::::

**Proof.** Let $x$ be an arbitrary real number, and suppose $x > 0$. Let

$$
y = \frac{-1 + \sqrt{1 + 4x}}{2},
$$

which is defined since $x > 0$. Then

$$
\begin{aligned}
y(y + 1) &= \left(\frac{-1 + \sqrt{1 + 4x}}{2}\right) \cdot \left(\frac{-1 + \sqrt{1 + 4x}}{2} + 1\right) \\
         &= \left(\frac{\sqrt{1 + 4x} - 1}{2}\right) \cdot \left(\frac{\sqrt{1 + 4x} + 1}{2}\right) \\
         &= \frac{(1 + 4x) - 1}{4} = \frac{4x}{4} = x. \quad \blacksquare
\end{aligned}
$$

### Example 3.3.5: Selecting a Witness from Existing Givens (Velleman §3.3, pp. 124–125)

**Theorem.** Suppose $B$ is a set and $\mathcal{F}$ is a family of sets. If $\bigcup \mathcal{F} \subseteq B$ then $\mathcal{F} \subseteq \mathcal{P}(B)$.

**Scratch work.** Assuming $\bigcup \mathcal{F} \subseteq B$, let $x \in \mathcal{F}$ be arbitrary (a set) and $y \in x$ be arbitrary (via [[power-set]] and [[strategy-proving-universal-goals]]). To reach $y \in B$ from $\bigcup \mathcal{F} \subseteq B$, it suffices to prove the subgoal $y \in \bigcup \mathcal{F}$, which means $\exists A \in \mathcal{F}\,(y \in A)$ ([[union-and-intersection-of-a-family]]). The given set $x$ satisfies both $x \in \mathcal{F}$ and $y \in x$, so $A = x$ is our witness.

**Proof.** Suppose $\bigcup \mathcal{F} \subseteq B$. Let $x$ be an arbitrary element of $\mathcal{F}$, and let $y$ be an arbitrary element of $x$. Since $y \in x$ and $x \in \mathcal{F}$, by the definition of $\bigcup \mathcal{F}$ we have $y \in \bigcup \mathcal{F}$. Then since $\bigcup \mathcal{F} \subseteq B$, $y \in B$. Since $y$ was an arbitrary element of $x$, $x \subseteq B$, so $x \in \mathcal{P}(B)$. Because $x$ was an arbitrary element of $\mathcal{F}$, $\mathcal{F} \subseteq \mathcal{P}(B)$. $\blacksquare$

---

## 3. Scope Boundaries and Common Pitfalls

:::warning[Verify Domain Membership and Quantifier Dependence]
* **Do not present backward algebra as the proof:** Assuming $y(y + 1) = x$ and deriving $y = (-1 + \sqrt{1 + 4x})/2$ assumes the conclusion; the final proof must substitute the witness and verify the equation forward.
* **Respect quantifier order:** Your witness may depend *only* on variables already introduced before the existential quantifier ([[nested-quantifiers-and-order]]). Never define a witness in terms of a variable introduced *later*.
* **When no witness is obvious:** Inspect your existential givens using [[strategy-using-quantified-givens]]—a named object from an existential given often supplies or builds the witness you need.
:::
