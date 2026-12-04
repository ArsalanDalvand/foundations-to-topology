---
uid: MK-9NS35R
kind: technique
subtype: proof_strategy
slug: rules-modus-ponens-and-modus-tollens
status: canonical
schema_version: 2.0.0
lang: en
title_fa: قواعد وضع مقدم و رفع تالی
title_en: Modus Ponens and Modus Tollens Rules
aliases: []
slogan_fa: 'استنتاج از داده‌های شرطی با قواعد وضع مقدم، رفع تالی و حرکت رو به عقب'
slogan_en: 'Drawing inferences from conditional givens via modus ponens, modus tollens, and working backward'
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
- velleman-3e#Sec3.2:p108-111
authors:
- human:arsalan-dalvand
created: '2026-12-03T20:37:01Z'
updated: '2026-12-03T20:37:01Z'
rel_requires:
- conditional-connective
- contrapositive-law
- strategy-reexpressing-negations-and-contradiction
tags:
- proof-strategies
- modus-ponens
- modus-tollens
- rules-of-inference
- stage1-english
---

:::abstract[Core Idea and When to Use]
Strategies that derive new statements from existing givens are called **rules of inference**. Given a conditional statement $P \to Q$, **modus ponens** infers $Q$ once $P$ is known, and **modus tollens** infers $\neg P$ once $\neg Q$ is known. You can also apply modus ponens in reverse to work backward from a goal $Q$ to the subgoal $P$ (Velleman §3.2, pp. 108–111).
:::

---

## 1. Rules of Inference for a Conditional Given

A conditional given $P \to Q$ is rarely usable on its own until you establish either $P$ or $\neg Q$; as soon as either appears in your givens, apply the corresponding rule immediately (Velleman p. 108).

| Rule of Inference | Required Givens | Inferred Conclusion | Logical Basis |
| :--- | :--- | :--- | :--- |
| **Modus Ponens** | $P \to Q$ and $P$ | $Q$ | Truth table of [[conditional-connective]] |
| **Modus Tollens** | $P \to Q$ and $\neg Q$ | $\neg P$ | Equivalence $P \to Q \equiv \neg Q \to \neg P$ ([[contrapositive-law]]) |

---

## 2. Worked Example: Chaining Both Rules (Velleman, Example 3.2.4, pp. 109–110)

:::::example[Proving a Nested Conditional with Modus Ponens and Modus Tollens]
**Theorem.** Suppose $P \to (Q \to R)$. Then $\neg R \to (P \to \neg Q)$.

::::split{ratio="50:50"}
:::pane
**After Two Direct Conditional Steps:**

* **Givens:** $P \to (Q \to R)$, $\neg R$, $P$
* **Goal:** $\neg Q$
:::

:::pane
**After Modus Ponens on First and Third Givens:**

* **Givens:** $P \to (Q \to R)$, $\neg R$, $P$, $Q \to R$
* **Goal:** $\neg Q$
:::
::::

Now $Q \to R$ and $\neg R$ yield $\neg Q$ by modus tollens.

**Proof (Velleman p. 110).** Suppose $\neg R$. Suppose $P$. Since $P$ and $P \to (Q \to R)$, it follows that $Q \to R$. But then, since $\neg R$, we can conclude $\neg Q$. Thus, $P \to \neg Q$. Therefore $\neg R \to (P \to \neg Q)$. $\blacksquare$
:::::

---

## 3. Working Backward with Rules of Inference

When you have a given $P \to Q$ and your goal is $Q$, you can **work backward**: temporarily replace the goal $Q$ by the subgoal $P$. Once $P$ is proved, one application of modus ponens recovers $Q$ (Velleman pp. 110–111).

:::::example[Reexpressing a Negative Given and Working Backward (Velleman, Example 3.2.5, p. 111)]
**Theorem.** Suppose $A \subseteq B$, $a \in A$, and $a \notin B \setminus C$. Then $a \in C$.

First reexpress the negative given $a \notin B \setminus C$ using [[set-intersection-union-and-difference|set difference]], [[de-morgans-and-algebraic-logic-laws]], and [[conditional-laws]]:

$$
\begin{aligned}
a \notin B \setminus C
&\equiv \neg(a \in B \land a \notin C) \\
&\equiv a \notin B \lor a \in C \\
&\equiv (a \in B \to a \in C).
\end{aligned}
$$

::::split{ratio="50:50"}
:::pane
**After Reexpressing Negative Given:**

* **Givens:** $A \subseteq B$, $a \in A$, $a \in B \to a \in C$
* **Goal:** $a \in C$
:::

:::pane
**After Working Backward via Modus Ponens:**

* **Givens:** $A \subseteq B$, $a \in A$, $a \in B \to a \in C$
* **Goal:** $a \in B$
:::
::::

**Proof (Velleman p. 111).** Since $a \in A$ and $A \subseteq B$, we can conclude that $a \in B$. But $a \notin B \setminus C$, so it follows that $a \in C$. $\blacksquare$
:::::

---

## 4. Scope Boundary and Common Pitfalls

:::warning[Invalid Reversals of Modus Ponens and Modus Tollens]
From $P \to Q$ and $Q$, you **cannot** infer $P$ ([[pitfall-affirming-the-consequent]]). Likewise, from $P \to Q$ and $\neg P$, you **cannot** infer $\neg Q$. Always verify that your given matches the antecedent $P$ (for modus ponens) or the negated consequent $\neg Q$ (for modus tollens).
:::
