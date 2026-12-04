---
uid: MK-QDCCQ0
kind: technique
subtype: proof_strategy
slug: strategy-reexpressing-negations-and-contradiction
status: canonical
schema_version: 2.0.0
lang: en
title_fa: استراتژی بازنویسی نقیض و برهان خلف
title_en: Reexpressing Negations and Proof by Contradiction
aliases: []
slogan_fa: 'بازنویسی هدف یا دادهٔ منفی به صورت مثبت و به‌کارگیری برهان خلف برای رسیدن به تناقض'
slogan_en: 'Reexpressing negative statements into positive form and proving by contradiction'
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
- velleman-3e#Sec3.2:p100-108
authors:
- human:arsalan-dalvand
created: '2026-12-03T20:37:01Z'
updated: '2026-12-03T20:37:01Z'
rel_requires:
- givens-goal-proof-framework
- conditional-laws
- de-morgans-and-algebraic-logic-laws
tags:
- proof-strategies
- negation
- proof-by-contradiction
- stage1-english
---

:::abstract[Core Idea and When to Use]
Positive statements are generally easier to prove and use than negative ones. When a goal has the form $\neg P$, first try reexpressing it as an equivalent positive statement using logical equivalences; if no positive reexpression is available, assume $P$ and derive a contradiction (Velleman §3.2, pp. 100–108).
:::

---

## 1. Reexpressing a Goal of the Form Not-P

To prove a goal of the form $\neg P$, reexpress it in an equivalent positive form whenever possible (using [[de-morgans-and-algebraic-logic-laws]], [[conditional-laws]], or [[quantifier-negation-laws]]) and apply a strategy for the new form (Velleman p. 101).

:::::example[Reexpressing a Negative Set-Difference Goal (Velleman, Example 3.2.1, pp. 101–102)]
**Theorem.** Suppose $A \cap C \subseteq B$ and $a \in C$. Then $a \notin A \setminus B$.

By the definition of [[set-intersection-union-and-difference|set difference]], De Morgan's law, and the conditional law:

$$
\begin{aligned}
a \notin A \setminus B
&\equiv \neg(a \in A \land a \notin B) \\
&\equiv a \notin A \lor a \in B \\
&\equiv (a \in A \to a \in B).
\end{aligned}
$$

::::split{ratio="50:50"}
:::pane
**After Reexpressing Goal:**

* **Givens:** $A \cap C \subseteq B$, $a \in C$
* **Goal:** $a \in A \to a \in B$
:::

:::pane
**After Direct Conditional Strategy:**

* **Givens:** $A \cap C \subseteq B$, $a \in C$, $a \in A$
* **Goal:** $a \in B$
:::
::::

**Proof (Velleman p. 102).** Suppose $a \in A$. Then since $a \in C$, $a \in A \cap C$. But then since $A \cap C \subseteq B$, it follows that $a \in B$. Thus, it cannot be the case that $a$ is an element of $A$ but not $B$, so $a \notin A \setminus B$. $\blacksquare$
:::::

---

## 2. Proof by Contradiction for a Goal of the Form Not-P

When $\neg P$ cannot be rewritten as a positive statement (for example, $x \neq 3$), assume $P$ is true and deduce a contradiction—typically by contradicting an existing given (Velleman p. 102).

::::split{ratio="50:50"}
:::pane
**Before using strategy:**

* **Givens:** existing givens
* **Goal:** $\neg P$
:::

:::pane
**After using strategy:**

* **Givens:** existing givens, $P$
* **Goal:** Contradiction
:::
::::

:::note[Form of Final Proof (Velleman p. 102)]
Suppose $P$ is true.
[Proof of contradiction goes here.]
Thus, $P$ is false.
:::

:::::example[Nested Conditional and Contradiction (Velleman, Example 3.2.2, pp. 102–104)]
**Theorem.** If $x^2 + y = 13$ and $y \neq 4$, then $x \neq 3$.

::::split{ratio="50:50"}
:::pane
**After Direct Conditional Strategy:**

* **Givens:** $x^2 + y = 13$, $y \neq 4$
* **Goal:** $x \neq 3$
:::

:::pane
**After Contradiction Strategy:**

* **Givens:** $x^2 + y = 13$, $y \neq 4$, $x = 3$
* **Goal:** Contradiction
:::
::::

**Proof (Velleman p. 104).** Suppose $x^2 + y = 13$ and $y \neq 4$. Suppose $x = 3$. Substituting this into $x^2 + y = 13$ gives $9 + y = 13$, so $y = 4$. This contradicts $y \neq 4$. Therefore $x \neq 3$. Thus, if $x^2 + y = 13$ and $y \neq 4$, then $x \neq 3$. $\blacksquare$
:::::

Because the inner contradiction proof takes place while the outer assumptions $x^2 + y = 13$ and $y \neq 4$ are in force, reaching a contradiction guarantees that under those assumptions the inner assumption $x = 3$ must be false (Velleman p. 104; see [[pitfall-variable-reuse-and-proof-scope]]).

---

## 3. Using a Negative Given and Arbitrary-Goal Contradiction

1. **Using a given $\neg P$ inside a proof by contradiction (Velleman p. 105):** Make $P$ your new goal. Proving $P$ directly contradicts the given $\neg P$ and completes the proof.
2. **Using a given $\neg P$ outside contradiction (Velleman p. 108):** Reexpress $\neg P$ into an equivalent positive statement whenever possible.
3. **Contradiction for any goal $Q$ (Velleman p. 105):** Even when the goal $Q$ is not negated, you may assume $\neg Q$ and derive a contradiction if direct strategies fail. A full worked demonstration (Velleman Example 3.2.3, pp. 106–107) appears in [[theorem-set-difference-contradiction]] and [[proof-set-difference-contradiction]].

::::split{ratio="50:50"}
:::pane
**Using Given $\neg P$ (Before):**

* **Givens:** $\neg P$, other givens
* **Goal:** Contradiction
:::

:::pane
**Using Given $\neg P$ (After):**

* **Givens:** $\neg P$, other givens
* **Goal:** $P$
:::
::::

---

## 4. Scope Boundary and Common Pitfalls

:::warning[Avoiding Circular Contradiction Loops]
Proof by contradiction gives you an extra assumption, but leaves the vague goal "Contradiction." If you assumed $\neg Q$ to prove $Q$ by contradiction, do not immediately apply the negative-given rule to $\neg Q$ by setting $Q$ as your goal—that merely returns you to the starting problem (Velleman p. 106). Unpack definitions in the other givens first, or prefer [[givens-goal-proof-framework]] and [[strategy-proof-by-contrapositive]] when they apply.
:::
