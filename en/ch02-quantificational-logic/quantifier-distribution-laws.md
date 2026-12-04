---
uid: MK-E88G6E
kind: assertion
subtype: identity
slug: quantifier-distribution-laws
status: canonical
schema_version: 2.0.0
lang: en
title_fa: قوانین پخش‌پذیری سورها
title_en: Quantifier Distribution Laws
aliases: []
slogan_fa: 'پخش‌پذیری سور عمومی روی عطف و شکست پخش‌پذیری سور وجودی روی عطف'
slogan_en: 'Universal quantification distributes over conjunction, while existential quantification does not'
msc_primary: '03B10'
tracks:
- pure_university
- cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: apply
bloom_knowledge: procedural
dok: 2
verification_tier: L0_schema
sources:
- velleman-3e#Sec2.2:p74-75
authors:
- human:arsalan-dalvand
created: '2026-12-03T20:26:09Z'
updated: '2026-12-03T20:26:09Z'
rel_depends_sig:
- universal-quantifier
- existential-quantifier
- logical-equivalence
rel_requires:
- universal-quantifier
- existential-quantifier
- quantifier-negation-laws
tags:
- quantificational-logic
- quantifier-distribution
- logical-equivalence
- stage1-english
---

:::abstract[Core Message and Intuition]
Unlike sentential connectives, quantifier equivalences cannot be checked by truth tables, so care is required when distributing a quantifier across a connective. The universal quantifier distributes cleanly over conjunction, which directly justifies proving set equality by double inclusion, whereas distributing the existential quantifier over conjunction fails because two separate witnesses need not coincide (Velleman §2.2, pp. 74–75).
:::

---

## 1. Formal Statement

:::theorem[Universal Distribution Over Conjunction]{#statement}
For any :hyp[predicates $P(x)$ and $Q(x)$ on a universe of discourse $U$]{#H1}, the universal quantifier :goal[distributes over conjunction]{#G} (Velleman §2.2, p. 74):

$$
\forall x\,(P(x) \land Q(x)) \equiv \forall x\, P(x) \land \forall x\, Q(x).
$$
:::

---

## 2. Boundary of Validity: Why $\exists$ Does Not Distribute Over $\land$ (Velleman pp. 74–75)

The analogous identity **fails** for the existential quantifier:

$$
\exists x\,(P(x) \land Q(x)) \not\equiv \exists x\, P(x) \land \exists x\, Q(x).
$$

* **Intuitive counterexample (Velleman p. 74):** Let $E(x)$ mean "$x$ is bright-eyed" and $T(x)$ mean "$x$ is bushy-tailed." Then $\exists x\,(E(x) \land T(x))$ asserts that one person has *both* traits, whereas $\exists x\, E(x) \land \exists x\, T(x)$ allows the bright-eyed person and the bushy-tailed person to be different people.
* **Truth-set separation (Velleman pp. 74–75):** Let $A = \{x \in U \mid E(x)\}$ and $B = \{x \in U \mid T(x)\}$. Then $\exists x\, E(x) \land \exists x\, T(x)$ says $A \neq \emptyset \land B \neq \emptyset$, whereas $\exists x\,(E(x) \land T(x))$ says $A \cap B \neq \emptyset$ (i.e., $A$ and $B$ are not disjoint). See [[pitfall-quantifier-traps]].

---

## 3. Justification and Application to Set Equality (Velleman pp. 74–75)

:::proof[Informal Justification and Application to Set Equality]{foldable}
Saying "Everyone is bright-eyed and bushy-tailed" ($\forall x\,(E(x) \land T(x))$) means the same thing as "Everyone is bright-eyed, and also everyone is bushy-tailed" ($\forall x\, E(x) \land \forall x\, T(x)$), since both require every $x \in U$ to lie in both truth sets (Velleman p. 74).

As a direct application, for any sets $A$ and $B$, the equality $A = B$ means $\forall x\,(x \in A \leftrightarrow x \in B)$. Expanding the [[biconditional-connective]] and applying universal distribution over conjunction gives (Velleman p. 75):

$$
\begin{aligned}
A = B
&\iff \forall x\,(x \in A \leftrightarrow x \in B) \\
&\iff \forall x\,\bigl((x \in A \to x \in B) \land (x \in B \to x \in A)\bigr) \\
&\iff \forall x\,(x \in A \to x \in B) \land \forall x\,(x \in B \to x \in A) \\
&\iff A \subseteq B \land B \subseteq A.
\end{aligned}
$$
:::
