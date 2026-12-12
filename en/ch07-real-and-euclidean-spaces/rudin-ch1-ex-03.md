---
uid: MK-0637EH
kind: problem
subtype: university_proof
slug: rudin-ch1-ex-03
status: canonical
schema_version: 2.0.0
lang: en
title_fa: 'تمرین ۱.۳ رودین — اثبات گزارهٔ ۱.۱۵ (خواص ضربی میدان)'
title_en: 'Rudin Exercise 1.3 — Proof of Proposition 1.15 (Multiplicative Field Properties)'
aliases:
  - Rudin Chapter 1 Exercise 3
  - Proof of Rudin Proposition 1.15
slogan_fa: 'اثبات قانون حذف ضربی، یکتایی عضو همانی ۱، یکتایی وارون ضربی و خاصیت 1/(1/x) = x از اصول میدان'
slogan_en: 'Proving multiplicative cancellation, uniqueness of 1 and 1/x, and double reciprocals from axioms (M).'
msc_primary: '12J15'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: apply
bloom_knowledge: procedural
dok: 2
answer_type: proof
sources:
  - 'rudin-pma-3e#Ch1.Ex3:p22'
  - 'rudin-pma-3e#Sec1.15:p6'
authors:
  - 'human:arsalan-dalvand'
created: '2026-12-04T12:00:00Z'
updated: '2026-12-04T12:00:00Z'
rel_requires:
  - field-axioms-and-arithmetic-props
rel_applies_theorem:
  - field-axioms-and-arithmetic-props
tags:
  - field-axioms
  - cancellation-law
  - multiplicative-inverse
  - algebra
  - rudin
  - stage1-english
---

:::question[Exercise 1.3 — Proof of Proposition 1.15]{#problem}
Prove Rudin Proposition 1.15 ([[field-axioms-and-arithmetic-props]]): The axioms for multiplication in a field $F$ imply the following statements for all $x, y, z \in F$:

* **(a)** If :hyp[$x \neq 0$ and $xy = xz$]{#H1}, then :goal[$y = z$]{#G1}.
* **(b)** If :hyp[$x \neq 0$ and $xy = x$]{#H2}, then :goal[$y = 1$]{#G2}.
* **(c)** If :hyp[$x \neq 0$ and $xy = 1$]{#H3}, then :goal[$y = 1/x$]{#G3}.
* **(d)** If :hyp[$x \neq 0$]{#H4}, then :goal[$1/(1/x) = x$]{#G4}.
:::

:::hint[Hint 1: Framing & Setup]{#tier-1 tier=1 foldable}
Compare Proposition 1.15 with its additive counterpart, Proposition 1.14 ([[field-axioms-and-arithmetic-props]]). Replace addition $+$ by multiplication $\cdot$, $0$ by $1$, and $-x$ by $1/x$—making sure to cite $x \neq 0$ whenever invoking axiom (M5).
:::

:::hint[Hint 2: Key Idea & Tools]{#tier-2 tier=2 foldable}
Prove **(a)** first using axioms (M2)–(M5), and then deduce **(b)** and **(c)** as special cases of **(a)** by choosing $z = 1$ and $z = 1/x$. For **(d)**, verify that $1/x \neq 0$ and apply **(c)** to $1/x$ in place of $x$.
:::

:::hint[Hint 3: Proof Skeleton]{#tier-3 tier=3 foldable}
1. For (a), start from $y = 1 \cdot y$, rewrite $1 = (1/x) \cdot x$ via (M5) and (M2), reassociate with (M3), substitute $xy = xz$, and reverse the steps to reach $z$.
2. For (b), write $xy = x = x \cdot 1$ using (M4) and (M2), then apply (a).
3. For (c), write $xy = 1 = x \cdot (1/x)$ using (M5), then apply (a).
4. For (d), note $1/x \neq 0$ (since $x \cdot 0 = 0 \neq 1$), note $(1/x) \cdot x = 1$ by (M2) and (M5), and apply (c).
:::

:::::solution[Complete Rigorous Solution]{#solution foldable}

:::tip[Key Insight]
Prove multiplicative cancellation (a) first by sandwiching $xy = xz$ with $1/x$ via associativity, then deduce uniqueness of $1$ and $1/x$ as one-line instantiations of (a).
:::

::::proof[Axiom-by-Axiom Proof of Rudin Proposition 1.15]

:::step[Step 1: Prove Part (a) — Multiplicative Cancellation]{uses="H1" proves="G1" cites="field-axioms-and-arithmetic-props"}
Suppose $x \neq 0$ and $xy = xz$ ($H1$). By axiom (M5), there exists an element $1/x \in F$ such that $x \cdot (1/x) = 1$, and by commutativity (M2), $(1/x) \cdot x = 1$. Using (M4), (M2), (M3), and the hypothesis $xy = xz$, we compute:
$$
\begin{aligned}
y &= 1 \cdot y && \text{by (M4)} \\
  &= \left(\frac{1}{x} \cdot x\right) y && \text{by (M5) and (M2)} \\
  &= \frac{1}{x}(xy) && \text{by (M3)} \\
  &= \frac{1}{x}(xz) && \text{since } xy = xz \\
  &= \left(\frac{1}{x} \cdot x\right) z && \text{by (M3)} \\
  &= 1 \cdot z && \text{by (M5) and (M2)} \\
  &= z && \text{by (M4)}.
\end{aligned}
$$
This establishes ($G1$).
:::

:::step[Step 2: Prove Part (b) — Uniqueness of the Multiplicative Identity]{uses="H2" proves="G2"}
Suppose $x \neq 0$ and $xy = x$ ($H2$). By axioms (M4) and (M2), we have
$$
x = 1 \cdot x = x \cdot 1,
$$
so $xy = x \cdot 1$. Applying part (a) with $z = 1$ yields $y = 1$, proving ($G2$).
:::

:::step[Step 3: Prove Part (c) — Uniqueness of the Multiplicative Inverse]{uses="H3" proves="G3"}
Suppose $x \neq 0$ and $xy = 1$ ($H3$). By axiom (M5), $x \cdot (1/x) = 1$, so $xy = x \cdot (1/x)$. Applying part (a) with $z = 1/x$ yields $y = 1/x$, proving ($G3$).
:::

:::step[Step 4: Prove Part (d) — Double Reciprocal]{uses="H4" proves="G4" cites="field-axioms-and-arithmetic-props"}
Suppose $x \neq 0$ ($H4$). By axiom (M5), $1/x \in F$ exists and satisfies $x \cdot (1/x) = 1$. First, observe that $1/x \neq 0$: if $1/x$ were equal to $0$, then $1 = x \cdot (1/x) = x \cdot 0 = 0$ (by Proposition 1.16(a) of [[field-axioms-and-arithmetic-props]]), contradicting $1 \neq 0$ in axiom (M4). Hence $1/(1/x)$ is defined by (M5).

By commutativity (M2) and (M5), we have
$$
\left(\frac{1}{x}\right) \cdot x = x \cdot \left(\frac{1}{x}\right) = 1.
$$
Applying part (c) with $1/x$ in place of $x$ and $x$ in place of $y$ gives $1/(1/x) = x$, proving ($G4$). $\blacksquare$
:::

::::

:::::

:::pitfall[Common Pitfalls & Edge Cases]
1. **Cancelling zero:** Unlike Proposition 1.14(a) (where $x + y = x + z$ always implies $y = z$), Proposition 1.15(a) requires $x \neq 0$. Indeed, $0 \cdot 2 = 0 = 0 \cdot 3$ holds in every field, yet $2 \neq 3$ (assuming $2 \neq 3$ in $\mathbb{R}$).
2. **Applying (c) to $1/x$ without checking $1/x \neq 0$:** Before writing $1/(1/x)$ or invoking part (c) for $1/x$, one must verify $1/x \neq 0$, which follows from $x \cdot (1/x) = 1 \neq 0$ and $x \cdot 0 = 0$.
3. **Skipping (M2) commutativity:** Axiom (M4) states $1x = x$ and axiom (M5) states $x \cdot (1/x) = 1$, both in a single order; switching to $x \cdot 1 = x$ or $(1/x) \cdot x = 1$ explicitly uses (M2).
:::

:::remark[Big-Picture Insight & Connections]
Axioms (M1)–(M5) say precisely that $F \setminus \{0\}$ forms an abelian group under multiplication, just as axioms (A1)–(A5) say that $F$ forms an abelian group under addition. Propositions 1.14 and 1.15 are therefore the same abstract group-theoretic facts—cancellation, uniqueness of the identity, uniqueness of inverses, and $(a^{-1})^{-1} = a$—written additively in $F$ and multiplicatively in $F \setminus \{0\}$.

Notice that $1/x \neq 0$ is the only step in Proposition 1.15 that reaches outside (M1)–(M5) into Proposition 1.16(a) (which uses (D) and (A)) to connect $0$ with multiplication.
:::
