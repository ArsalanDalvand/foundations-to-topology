---
uid: MK-Y6P2HV
kind: assertion
subtype: identity
slug: quantifier-negation-laws
status: canonical
schema_version: 2.0.0
lang: en
title_fa: قوانین نقیض سورها
title_en: Quantifier Negation Laws
aliases: []
slogan_fa: 'تبدیل نقیض یک سور به سور دوگان آن همراه با نقیض گزارهٔ درونی'
slogan_en: 'Pushing negation across a quantifier flips it to its dual quantifier'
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
- velleman-3e#Sec2.2:p68-70
- velleman-3e#Sec2.2:p73-74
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
- logical-equivalence
- de-morgans-and-algebraic-logic-laws
- conditional-laws
tags:
- quantificational-logic
- quantifier-negation
- logical-equivalence
- stage1-english
---

:::abstract[Core Message and Intuition]
In mathematical proofs, negative statements are far easier to use once rewritten in positive form. The quantifier negation laws play the same role for $\forall$ and $\exists$ that De Morgan's laws play for $\land$ and $\lor$: pushing $\neg$ past a quantifier flips $\forall$ to $\exists$ and $\exists$ to $\forall$, preserving bounded domains (Velleman §2.2, pp. 68–70, 73).
:::

---

## 1. Formal Statement

:::theorem[Quantifier Negation Laws]{#statement}
For any :hyp[predicate $P(x)$ on a universe of discourse $U$]{#H1} and any :hyp[subset $A \subseteq U$]{#H2}, the following :goal[logical equivalences]{#G} hold (Velleman §2.2, pp. 68, 73):

$$
\begin{aligned}
\neg \exists x\, P(x) &\equiv \forall x\, \neg P(x), &
\neg \forall x\, P(x) &\equiv \exists x\, \neg P(x), \\
\neg \forall x \in A\, P(x) &\equiv \exists x \in A\, \neg P(x), &
\neg \exists x \in A\, P(x) &\equiv \forall x \in A\, \neg P(x).
\end{aligned}
$$
:::

---

## 2. Justification and Bounded Derivation (Velleman pp. 68, 73)

:::proof[Semantic Justification and Bounded Universal Negation]{foldable}
For the unbounded laws, $\neg \exists x\, P(x)$ states that no $x \in U$ makes $P(x)$ true, which means every $x \in U$ makes $P(x)$ false—that is, $\forall x\, \neg P(x)$. Similarly, $\neg \forall x\, P(x)$ states that $P(x)$ does not hold for all $x \in U$, which means at least one $x \in U$ makes $P(x)$ false—that is, $\exists x\, \neg P(x)$ (Velleman p. 68).

For the bounded universal negation law, expanding the bounded quantifier abbreviation and applying [[conditional-laws]] and [[de-morgans-and-algebraic-logic-laws]] yields (Velleman p. 73):

$$
\begin{aligned}
\neg \forall x \in A\, P(x)
&\equiv \neg \forall x\,(x \in A \to P(x)) && \text{(expanding abbreviation)} \\
&\equiv \exists x\,\neg(x \in A \to P(x)) && \text{(quantifier negation law)} \\
&\equiv \exists x\,\neg(x \notin A \lor P(x)) && \text{(conditional law)} \\
&\equiv \exists x\,(x \in A \land \neg P(x)) && \text{(De Morgan's law)} \\
&\equiv \exists x \in A\,\neg P(x) && \text{(abbreviation)}.
\end{aligned}
$$
:::

---

## 3. Worked Negations (Velleman, Example 2.2.1 & p. 70, pp. 68–70)

1. **Negating $A \subseteq B$ (Example 2.2.1(1)):** Since $A \subseteq B$ means $\forall x\,(x \in A \to x \in B)$,
   $$
   \begin{aligned}
   \neg \forall x\,(x \in A \to x \in B)
   &\equiv \exists x\,\neg(x \in A \to x \in B) \\
   &\equiv \exists x\,\neg(x \notin A \lor x \in B)
   \equiv \exists x\,(x \in A \land x \notin B).
   \end{aligned}
   $$
   Hence $A \not\subseteq B$ means there is an element in $A$ that is not in $B$.
2. **Negating a nested quantifier (Example 2.2.1(2)):** "Everyone has a relative he or she doesn't like" is $\forall x \exists y\,(R(x, y) \land \neg L(x, y))$. Negating step by step gives $\exists x \forall y\,(R(x, y) \to L(x, y))$: "There is someone who likes all his or her relatives."
3. **Rewriting an implication as a negated existential (p. 70):** $\forall x\,(L(p, x) \to \neg L(s, x)) \equiv \neg \exists x\,(L(p, x) \land L(s, x))$ ("Everyone Patricia likes, Sue doesn't like" $\equiv$ "No one is liked by both Patricia and Sue").
4. **Vacuous truth check (p. 73):** $\forall x \in A\, P(x) \equiv \neg\neg \forall x \in A\, P(x) \equiv \neg \exists x \in A\,\neg P(x)$, which is automatically true whenever $A = \emptyset$.
