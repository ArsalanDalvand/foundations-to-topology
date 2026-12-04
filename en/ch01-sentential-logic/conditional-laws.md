---
uid: MK-CZ3WHW
kind: assertion
subtype: identity
slug: conditional-laws
status: canonical
schema_version: 2.0.0
lang: en
title_fa: قوانین شرطی
title_en: Conditional Laws
aliases: []
slogan_fa: 'بازنویسی گزارهٔ شرطی بر حسب فصل، عطف و نقیض'
slogan_en: 'Rewriting a conditional using disjunction, conjunction, and negation'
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
  - velleman-3e#Sec1.5:p48-49
authors:
  - human:arsalan-dalvand
created: '2026-12-03T20:06:37Z'
updated: '2026-12-03T20:06:37Z'
rel_depends_sig:
  - conditional-connective
  - logical-equivalence
rel_requires:
  - conditional-connective
  - de-morgans-and-algebraic-logic-laws
tags:
  - sentential-logic
  - conditional-laws
  - stage1-english
---

:::abstract[Core Message and Intuition]
The conditional laws express $P \to Q$ purely in terms of $\neg$, $\lor$, and $\land$. They allow every conditional formula to be simplified algebraically using De Morgan's and distributive laws, and they clarify how conditionals are negated in proofs.
:::

---

## 1. Formal Statement

:::theorem[Conditional Laws]{#statement}
For any statements :hyp[$P$ and $Q$]{#H1}, the conditional $P \to Q$ satisfies the following :goal[logical equivalences]{#G} (Velleman pp. 48–49):

$$
P \to Q \equiv \neg P \lor Q, \qquad P \to Q \equiv \neg(P \land \neg Q).
$$
:::

---

## 2. Everyday-Language Interpretations (Velleman pp. 48–49)

* **Disjunctive form ($\neg P \lor Q$):** A teacher warning "You won't neglect your homework, or you'll fail the course" has form $\neg P \lor Q$, conveying the conditional "If you neglect your homework, then you'll fail the course" ($P \to Q$). Substituting $\neg P$ for $P$ likewise yields $\neg P \to Q \equiv P \lor Q$ ("Either John went to the store, or we're out of eggs").
* **Negated-conjunction form ($\neg(P \land \neg Q)$):** "If it's going to rain, then I'll take my umbrella" declares that I will not be caught in the rain without my umbrella, namely $\neg(P \land \neg Q)$.

---

## 3. Proof

:::proof[Truth-Table and Algebraic Proof]{foldable}
First, Velleman's Figure 1.18 computes the truth table of $\neg P \lor Q$:

| $P$ | $Q$ | $\neg P \lor Q$ |
| :---: | :---: | :---: |
| F | F | T |
| F | T | T |
| T | F | F |
| T | T | T |

This column matches the truth table of $P \to Q$ in [[conditional-connective]] (Figure 1.17) on every row, establishing $P \to Q \equiv \neg P \lor Q$.

Second, applying the algebraic laws from [[de-morgans-and-algebraic-logic-laws]] (Velleman p. 48):

$$
\begin{aligned}
P \to Q &\equiv \neg P \lor Q && \text{(first conditional law)} \\
&\equiv \neg P \lor \neg\neg Q && \text{(double negation law)} \\
&\equiv \neg(P \land \neg Q) && \text{(De Morgan's law)}.
\end{aligned}
$$
:::
