---
uid: MK-XYNYN4
kind: assertion
subtype: identity
slug: contrapositive-law
status: canonical
schema_version: 2.0.0
lang: en
title_fa: قانون عکس نقیض
title_en: Contrapositive Law
aliases: []
slogan_fa: 'هم‌ارزی گزارهٔ شرطی با عکس نقیض و تمایز آن از عکس'
slogan_en: 'Equivalence of a conditional with its contrapositive, contrasted with its converse'
msc_primary: 03B05
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: understand
bloom_knowledge: conceptual
dok: 2
verification_tier: L0_schema
sources:
  - velleman-3e#Sec1.5:p51-52
authors:
  - human:arsalan-dalvand
created: '2026-12-03T20:06:37Z'
updated: '2026-12-03T20:06:37Z'
rel_depends_sig:
  - conditional-connective
  - logical-equivalence
rel_requires:
  - conditional-connective
  - conditional-laws
tags:
  - sentential-logic
  - contrapositive
  - stage1-english
---

:::abstract[Core Message and Intuition]
Reversing a conditional $P \to Q$ to form its converse $Q \to P$ changes its meaning, but reversing and negating both components yields the contrapositive $\neg Q \to \neg P$, which is logically equivalent to $P \to Q$. This equivalence underpins proof by contrapositive.
:::

---

## 1. Formal Statement

:::theorem[Contrapositive Law]{#statement}
For any statements :hyp[$P$ and $Q$]{#H1}, the conditional $P \to Q$ is :goal[logically equivalent to its contrapositive]{#G} $\neg Q \to \neg P$ (Velleman p. 51):

$$
P \to Q \equiv \neg Q \to \neg P.
$$
:::

---

## 2. Contrapositive Versus Converse

* **Contrapositive ($\neg Q \to \neg P$):** Equivalent to $P \to Q$. For example (Velleman p. 51), "If John cashed the check I wrote then my bank account is overdrawn" means the exact same thing as "If my bank account isn't overdrawn then John hasn't cashed the check I wrote."
* **Converse ($Q \to P$):** Not equivalent to $P \to Q$. Confusing a conditional with its converse leads directly to the fallacy examined in [[pitfall-affirming-the-consequent]].

---

## 3. Proof

:::proof[Algebraic Verification]{foldable}
Using [[conditional-laws]] and [[de-morgans-and-algebraic-logic-laws]]:

$$
\begin{aligned}
\neg Q \to \neg P &\equiv \neg\neg Q \lor \neg P && \text{(conditional law)} \\
&\equiv Q \lor \neg P && \text{(double negation law)} \\
&\equiv \neg P \lor Q && \text{(commutative law)} \\
&\equiv P \to Q && \text{(conditional law)}.
\end{aligned}
$$
:::

---

## 4. Check Your Understanding (Velleman Example 1.5.2)

```quiz
prompt: 'In Velleman Example 1.5.2, let $R$ be "It is raining," $S$ be "It is snowing," and $C$ be "The game has been canceled." Which statement is NOT logically equivalent to Statement 1: $(R \lor S) \to C$?'
options:
  - text: 'Statement 2: $\neg C \to (\neg R \land \neg S)$ ("If the game has not been canceled, then it is not raining and it is not snowing.")'
    correct: false
    feedback: 'By De Morgan''s law this equals $\neg C \to \neg(R \lor S)$, which is the contrapositive of Statement 1 and therefore equivalent to it.'
  - text: 'Statement 3: $C \to (R \lor S)$ ("If the game has been canceled, then it is either raining or snowing.")'
    correct: true
    feedback: 'Correct! Statement 3 is the converse of Statement 1, which is not equivalent to it (its own contrapositive is Statement 5, $\neg(R \lor S) \to \neg C$).'
  - text: 'Statement 4: $(R \to C) \land (S \to C)$ ("If it is raining then the game has been canceled, and if it is snowing then the game has been canceled.")'
    correct: false
    feedback: 'By the conditional, distributive, and De Morgan''s laws, $(R \to C) \land (S \to C) \equiv (\neg R \land \neg S) \lor C \equiv (R \lor S) \to C$.'
```
