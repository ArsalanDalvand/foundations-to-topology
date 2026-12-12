---
uid: MK-60CDRF
kind: problem
subtype: university_proof
slug: rudin-ch2-ex-03
status: canonical
schema_version: 2.0.0
lang: en
title_fa: 'تمرین ۲.۳ رودین — وجود اعداد متعالی حقیقی'
title_en: 'Rudin Exercise 2.3 — Existence of Real Transcendental Numbers'
aliases:
  - Rudin Chapter 2 Exercise 3
slogan_fa: 'چون اعداد جبری شمارا و اعداد حقیقی ناشمارا هستند، ناگزیر اعداد متعالی حقیقی وجود دارند'
slogan_en: 'Because algebraic numbers are countable and R is uncountable, real transcendental numbers must exist.'
msc_primary: '03E10'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: apply
bloom_knowledge: procedural
dok: 2
answer_type: proof
sources:
  - 'rudin-pma-3e#Ch2.Ex3:p43'
authors:
  - 'human:arsalan-dalvand'
created: '2026-12-04T15:15:00Z'
updated: '2026-12-04T15:15:00Z'
rel_requires:
  - rudin-ch2-ex-02
  - theorem-uncountability-of-perfect-sets
  - countable-sets-and-infinite-subsets
rel_applies_theorem:
  - theorem-uncountability-of-perfect-sets
rel_uses_technique:
  - strategy-reexpressing-negations-and-contradiction
tags:
  - transcendental-numbers
  - algebraic-numbers
  - uncountability
  - cardinality
  - rudin
  - stage1-english
---

:::question[Exercise 2.3 — Existence of Real Transcendental Numbers]{#problem}
Prove that :goal[there exist real numbers which are not algebraic]{#G}.
:::

:::hint[Hint 1: Framing & Setup]{#tier-1 tier=1 foldable}
Let $\mathcal{A} \subseteq \mathbb{C}$ be the set of all algebraic complex numbers, and consider the subset $\mathcal{A}_{\mathbb{R}} = \mathcal{A} \cap \mathbb{R}$ of all real algebraic numbers. What cardinality does $\mathcal{A}_{\mathbb{R}}$ have?
:::

:::hint[Hint 2: Key Idea & Tools]{#tier-2 tier=2 foldable}
Combine the countability of $\mathcal{A}$ from [[rudin-ch2-ex-02]] (together with Rudin Theorem 2.8 on subsets of countable sets, [[countable-sets-and-infinite-subsets]]) with the uncountability of $\mathbb{R}$ from the Corollary to Rudin Theorem 2.43 ([[theorem-uncountability-of-perfect-sets]]).
:::

:::hint[Hint 3: Proof Skeleton]{#tier-3 tier=3 foldable}
1. Observe that $\mathcal{A}_{\mathbb{R}} \subseteq \mathcal{A}$ is countable (in particular, at most countable) by Exercise 2.2 and Rudin Theorem 2.8.
2. Recall that $\mathbb{R}$ is uncountable by the Corollary to Rudin Theorem 2.43.
3. Argue by contradiction: if $\mathbb{R} \setminus \mathcal{A}_{\mathbb{R}} = \emptyset$, then $\mathbb{R} = \mathcal{A}_{\mathbb{R}}$, making $\mathbb{R}$ countable—contradiction.
:::

:::::solution[Complete Rigorous Solution]{#solution foldable}

:::tip[Key Insight]
Real algebraic numbers form a countable subset of $\mathbb{R}$, whereas $\mathbb{R}$ itself is uncountable. Because a countable set cannot exhaust an uncountable one, non-algebraic real numbers must exist.
:::

::::proof[Cardinality Comparison Between Real Algebraic Numbers and R]

:::step[Step 1: Countability of Real Algebraic Numbers]{cites="rudin-ch2-ex-02,countable-sets-and-infinite-subsets"}
Let $\mathcal{A} \subseteq \mathbb{C}$ denote the set of all algebraic complex numbers, and let $\mathcal{A}_{\mathbb{R}} = \mathcal{A} \cap \mathbb{R}$ denote the set of all real algebraic numbers. By Exercise 2.2 ([[rudin-ch2-ex-02]]), $\mathcal{A}$ is countable. Since $\mathcal{A}_{\mathbb{R}} \subseteq \mathcal{A}$ and every subset of a countable set is at most countable (Rudin Theorem 2.8, [[countable-sets-and-infinite-subsets]]), $\mathcal{A}_{\mathbb{R}}$ is at most countable (in fact countable, because $\mathbb{Z} \subseteq \mathcal{A}_{\mathbb{R}}$).
:::

:::step[Step 2: Uncountability of R]{cites="theorem-uncountability-of-perfect-sets"}
By the Corollary to Rudin Theorem 2.43 ([[theorem-uncountability-of-perfect-sets]]), every nondegenerate closed interval $[a, b] \subseteq \mathbb{R}$ ($a < b$) is uncountable, and hence $\mathbb{R}$ itself is uncountable.
:::

:::step[Step 3: Contradiction Yields Existence of Non-Algebraic Reals]{proves="G" cites="strategy-reexpressing-negations-and-contradiction"}
Suppose for the sake of contradiction that every real number is algebraic; that is, $\mathbb{R} \setminus \mathcal{A}_{\mathbb{R}} = \emptyset$. Since $\mathcal{A}_{\mathbb{R}} \subseteq \mathbb{R}$ by definition, this implies
$$
\mathbb{R} = \mathcal{A}_{\mathbb{R}}.
$$
By Step 1, $\mathbb{R}$ would then be countable, contradicting Step 2. Therefore $\mathbb{R} \setminus \mathcal{A}_{\mathbb{R}} \neq \emptyset$: there exists at least one real number $x \in \mathbb{R}$ that is not algebraic, establishing ($G$). $\blacksquare$
:::

::::

:::::

:::pitfall[Common Pitfalls & Edge Cases]
1. **Concluding only that non-algebraic *complex* numbers exist:** The problem asks specifically for *real* numbers that are not algebraic. Because $\mathcal{A}_{\mathbb{R}} = \mathcal{A} \cap \mathbb{R}$ is the intersection with $\mathbb{R}$, comparing $\mathcal{A}_{\mathbb{R}}$ against $\mathbb{R}$ ensures the non-algebraic witness lies in $\mathbb{R}$ rather than merely in $\mathbb{C} \setminus \mathbb{R}$.
2. **Claiming this proof exhibits an explicit transcendental number:** This cardinality argument proves existence non-constructively. It does not name any specific transcendental number (such as $e$ or $\pi$, whose transcendence requires deep analytic proofs due to Hermite and Lindemann).
3. **Confusing "uncountable" with "nonempty complement" in general:** If $A \subseteq B$ and $A$ is countable while $B$ is uncountable, then not only is $B \setminus A$ nonempty, $B \setminus A$ is actually uncountable (otherwise $B = A \cup (B \setminus A)$ would be at most countable).
:::

:::remark[Big-Picture Insight & Connections]
Real (and complex) numbers that are not algebraic are called **transcendental numbers**. Joseph Liouville gave the first explicit construction of transcendental numbers in 1844 (such as $\sum_{k=1}^\infty 10^{-k!}$) using Diophantine approximation bounds. Thirty years later, Georg Cantor noticed the astonishingly short cardinality proof above: not only do real transcendental numbers exist, almost all real numbers (an uncountable set, whose complement is merely countable) are transcendental. See [[rudin-ch2-ex-04]] for the analogous argument applied to $\mathbb{R} \setminus \mathbb{Q}$.
:::
