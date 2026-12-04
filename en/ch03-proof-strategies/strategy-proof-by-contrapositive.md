---
uid: MK-TYFK95
kind: technique
subtype: proof_strategy
slug: strategy-proof-by-contrapositive
status: canonical
schema_version: 2.0.0
lang: en
title_fa: استراتژی برهان به عکس نقیض
title_en: Proof by Contrapositive Strategy
aliases: []
slogan_fa: 'اثبات هدف شرطی از راه فرض نقیض تالی و استنتاج نقیض مقدم'
slogan_en: 'Proving a conditional goal by assuming the negated consequent and proving the negated antecedent'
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
- velleman-3e#Sec3.1:p96-98
authors:
- human:arsalan-dalvand
created: '2026-12-03T20:37:01Z'
updated: '2026-12-03T20:37:01Z'
rel_requires:
- givens-goal-proof-framework
- contrapositive-law
tags:
- proof-strategies
- contrapositive
- conditional-proof
- stage1-english
---

:::abstract[Core Idea and When to Use]
Because every conditional statement $P \to Q$ is logically equivalent to its contrapositive $\neg Q \to \neg P$ ([[contrapositive-law]]), you can prove a conditional goal $P \to Q$ by assuming $Q$ is false and proving that $P$ is false. Use this strategy whenever $\neg Q$ gives sharper algebraic or structural leverage than $P$ (Velleman §3.1, pp. 96–98).
:::

---

## 1. Trigger Cues and Execution Protocol

Consider switching from direct proof ([[givens-goal-proof-framework]]) to proof by contrapositive whenever:

1. **Trigger cue 1 (Usable negation):** The negated consequent $\neg Q$ simplifies cleanly into a positive condition (for instance, $\neg(c \le 0)$ becomes $c > 0$).
2. **Trigger cue 2 (Awkward antecedent):** Assuming $P$ directly forces unwanted case splits or offers no immediate algebraic step toward $Q$.
3. **Trial-and-error principle:** When multiple strategies apply to a goal of form $P \to Q$, mathematicians try one and switch to the other if it stalls (Velleman p. 98).

::::split{ratio="50:50"}
:::pane
**Before using strategy:**

* **Givens:** existing givens
* **Goal:** $P \to Q$
:::

:::pane
**After using strategy:**

* **Givens:** existing givens, $\neg Q$
* **Goal:** $\neg P$
:::
::::

:::note[Form of Final Proof (Velleman p. 97)]
We will prove the contrapositive. Suppose $Q$ is false.
[Proof of $\neg P$ goes here.]
Therefore $P \to Q$.
:::

Although logical symbols such as $\to$ and $\neg$ streamline scratch work, the final written proof should use ordinary English sentences whenever possible (Velleman p. 98).

---

## 2. Canonical Worked Demonstration

A complete textbook demonstration of this strategy—including both Givens–Goal scratch work and a step-by-step formal proof of *if $ac \le bc$ then $c \le 0$* under $a > b$ (Velleman §3.1, Example 3.1.3, p. 97)—is developed in [[theorem-contrapositive-real-inequality]] and [[proof-contrapositive-real-inequality]].

In that proof, assuming $ac \le bc$ directly makes division by $c$ hazardous because $c$ could be zero or negative, whereas assuming $\neg(c \le 0)$ immediately supplies $c > 0$ and multiplies $a > b$ in one step.

---

## 3. Scope Boundary and Common Pitfalls

:::warning[Do Not Prove the Converse Instead of the Contrapositive]
The contrapositive $\neg Q \to \neg P$ is equivalent to $P \to Q$, but the converse $Q \to P$ is not (see [[pitfall-affirming-the-consequent]]). If neither direct proof nor contrapositive makes headway, consider [[strategy-reexpressing-negations-and-contradiction]] to assume both $P$ and $\neg Q$ and seek a contradiction.
:::
