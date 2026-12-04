---
uid: MK-1XE18J
kind: assertion
subtype: identity
slug: de-morgans-and-algebraic-logic-laws
status: canonical
schema_version: 2.0.0
lang: en
title_fa: قوانین دمورگان و جبر منطق
title_en: De Morgan's and Algebraic Laws of Logic
aliases: []
slogan_fa: قوانین دمورگان و جبر منطق
slogan_en: De Morgan's and Algebraic Laws of Logic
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
- velleman-3e#Sec1.2:p20-23
authors:
- human:arsalan-dalvand
created: '2026-12-03T20:06:37Z'
updated: '2026-12-03T20:06:37Z'
rel_depends_sig:
- basic-logical-connectives
- logical-equivalence
rel_requires:
- logical-equivalence
tags: []
---

:::abstract[A toolkit of standard equivalences]
Velleman lists equivalences that recur constantly, many resembling rules of algebra. Combined with substitution, they simplify formulas without building a truth table. De Morgan's laws are named for Augustus De Morgan (1806–1871).
:::

---

## 1. Statement

:::theorem[Laws of sentential logic]{#statement}
For all formulas $P$, $Q$, $R$:

* De Morgan: $\neg(P \land Q) \equiv \neg P \lor \neg Q$ and $\neg(P \lor Q) \equiv \neg P \land \neg Q$.
* Commutative: $P \land Q \equiv Q \land P$ and $P \lor Q \equiv Q \lor P$.
* Associative: $P \land (Q \land R) \equiv (P \land Q) \land R$ and $P \lor (Q \lor R) \equiv (P \lor Q) \lor R$.
* Idempotent: $P \land P \equiv P$ and $P \lor P \equiv P$.
* Distributive: $P \land (Q \lor R) \equiv (P \land Q) \lor (P \land R)$ and $P \lor (Q \land R) \equiv (P \lor Q) \land (P \lor R)$.
* Absorption: $P \lor (P \land Q) \equiv P$ and $P \land (P \lor Q) \equiv P$.
* Double negation: $\neg\neg P \equiv P$.
:::

Because of associativity, $P \land Q \land R$ and $P \lor Q \lor R$ are unambiguous.

---

## 2. Tautology and contradiction laws

$P \land (\text{a tautology}) \equiv P$; $P \lor (\text{a tautology})$ is a tautology; $\neg(\text{a tautology})$ is a contradiction. Dually, $P \land (\text{a contradiction})$ is a contradiction; $P \lor (\text{a contradiction}) \equiv P$; $\neg(\text{a contradiction})$ is a tautology.

---

## 3. Worked simplification

Velleman's Example 1.2.5(2):

$$
\begin{aligned}
\neg(Q \land \neg P) \lor P &\equiv (\neg Q \lor \neg\neg P) \lor P && \text{(De Morgan)} \\
&\equiv (\neg Q \lor P) \lor P && \text{(double negation)} \\
&\equiv \neg Q \lor (P \lor P) && \text{(associative)} \\
&\equiv \neg Q \lor P && \text{(idempotent)}
\end{aligned}
$$

:::quick-check[Does the negation of a disjunction simplify to the conjunction of the negations?]{answer="true"}
Yes: by the second De Morgan law, $\neg(P \lor Q) \equiv \neg P \land \neg Q$.
:::
