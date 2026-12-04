---
uid: MK-FJ6AN2
kind: technique
subtype: proof_strategy
slug: givens-goal-proof-framework
status: canonical
schema_version: 2.0.0
lang: en
title_fa: چارچوب داده‌ها و هدف در برهان
title_en: Givens-Goal Proof Framework
aliases: []
slogan_fa: 'ساختاربندی برهان با ردیابی داده‌ها و هدف و روش اثبات مستقیم شرطی'
slogan_en: 'Structuring proofs by tracking givens and goals, with direct conditional proof'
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
- velleman-3e#Sec3.1:p89-96
authors:
- human:arsalan-dalvand
created: '2026-12-03T20:37:01Z'
updated: '2026-12-03T20:37:01Z'
rel_requires:
- conditional-connective
- deductive-validity-and-logical-form
tags:
- proof-strategies
- givens-and-goal
- direct-proof
- stage1-english
---

:::abstract[Core Idea and When to Use]
Every mathematical theorem asserts that if its hypotheses hold, then its conclusion must hold for every instance of its free variables. Tracking **givens** (statements currently known or assumed) and the **goal** (the statement remaining to be proved) turns proof discovery into a disciplined sequence of problem transformations, starting with the direct strategy for proving a conditional goal $P \to Q$ (Velleman §3.1, pp. 89–96).
:::

---

## 1. Theorems, Instances, and Counterexamples

A theorem states that whenever its **hypotheses** are true for an assignment of values to its free variables—an **instance** of the theorem—its **conclusion** is also true. Checking one or more instances never proves a theorem, whereas a single instance where the hypotheses hold and the conclusion fails is a **counterexample** that disproves it (Velleman pp. 90–91).

:::example[Instance vs. Counterexample (Velleman, Example 3.1.1, pp. 90–91)]
Consider the theorem: *Suppose $x > 3$ and $y < 2$. Then $x^2 - 2y > 5$.*

1. **Instance check:** Choosing $x = 5$ and $y = 1$ satisfies both hypotheses and yields $x^2 - 2y = 25 - 2 = 23 > 5$. This confirms one instance but is not a proof.
2. **Counterexample to a weakened claim:** Dropping $y < 2$ gives the incorrect theorem *Suppose $x > 3$. Then $x^2 - 2y > 5$.* Taking $x = 4$ and $y = 6$ satisfies $x > 3$, yet $x^2 - 2y = 16 - 12 = 4 \not> 5$.
:::

A proof is a valid [[deductive-validity-and-logical-form|deductive argument]] treating free variables as particular but unspecified elements so that the reasoning covers all instances simultaneously (Velleman p. 91).

---

## 2. Assertions, Assumptions, and Givens–Goal Tracking

Proof strategies split into two families: rules that draw **inferences** from hypotheses, and transformations that rewrite the **conclusion** into an equivalent, easier subproblem (Velleman pp. 91–92).

1. **No premature assertions:** Never assert a statement until it is completely justified by the hypotheses or earlier justified steps (*"I shall make no assertion before its time"*, Velleman p. 91).
2. **Assuming vs. asserting:** Assuming $P$ for the sake of argument does not claim $P$ is true; it only lets you discover what follows if $P$ holds. Any conclusion $Q$ reached under that assumption establishes $P \to Q$, not $Q$ alone (Velleman p. 92).
3. **Givens and Goal:** At any stage of scratch work, the **givens** are all statements currently known or assumed, and the **goal** is the statement that still remains to be proved (Velleman p. 93).

Scratch work records your thought process (psychology), whereas the final write-up records only the logical justifications (mathematics). Readers see the transformations and inferences, not the Givens–Goal scratch tables (Velleman pp. 94–95).

---

## 3. Direct Strategy for a Conditional Goal

To prove a goal of the form $P \to Q$ (see [[conditional-connective]]), assume $P$ is true and prove $Q$ (Velleman pp. 92–96).

::::split{ratio="50:50"}
:::pane
**Before using strategy:**

* **Givens:** existing givens
* **Goal:** $P \to Q$
:::

:::pane
**After using strategy:**

* **Givens:** existing givens, $P$
* **Goal:** $Q$
:::
::::

:::note[Form of Final Proof (Velleman p. 96)]
Suppose $P$.
[Proof of $Q$ goes here.]
Therefore $P \to Q$.
:::

---

## 4. Worked Example (Velleman, Example 3.1.2, pp. 93–94)

:::::example[Direct Conditional Proof of a Real Inequality]
**Theorem.** Suppose $a$ and $b$ are real numbers. If $0 < a < b$, then $a^2 < b^2$.

::::split{ratio="50:50"}
:::pane
**Initial Scratch Work:**

* **Givens:** $a, b \in \mathbb{R}$
* **Goal:** $(0 < a < b) \to (a^2 < b^2)$
:::

:::pane
**After Direct Strategy:**

* **Givens:** $a, b \in \mathbb{R}$, $0 < a < b$
* **Goal:** $a^2 < b^2$
:::
::::

**Proof (Velleman p. 94).** Suppose $0 < a < b$. Multiplying the inequality $a < b$ by the positive number $a$ gives $a^2 < ab$, and similarly multiplying by the positive number $b$ gives $ab < b^2$. Therefore $a^2 < ab < b^2$, so $a^2 < b^2$, as required. Thus, if $0 < a < b$ then $a^2 < b^2$. $\blacksquare$
:::::

---

## 5. Scope Boundary and Common Pitfalls

:::warning[When Direct Conditional Proof Stalls]
Assuming $P$ does not always yield a direct path to $Q$, especially when $P$ is harder to manipulate than $\neg Q$. In that situation, switch to [[strategy-proof-by-contrapositive]] or [[strategy-reexpressing-negations-and-contradiction]]. Never treat an unproved assumption $P$ as an unconditional assertion outside the conditional scope.
:::
