---
uid: MK-VC0KHQ
kind: problem
subtype: university_proof
slug: rudin-ch2-ex-01
status: canonical
schema_version: 2.0.0
lang: en
title_fa: 'تمرین ۲.۱ رودین — زیرمجموعه بودن مجموعهٔ تهی برای هر مجموعه'
title_en: 'Rudin Exercise 2.1 — The Empty Set Is a Subset of Every Set'
aliases:
  - Rudin Chapter 2 Exercise 1
slogan_fa: 'مجموعهٔ تهی به صورت تهی (بی‌موضوع) زیرمجموعهٔ هر مجموعهٔ دلخواه است'
slogan_en: 'The empty set is vacuously a subset of every set.'
msc_primary: '03E20'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: understand
bloom_knowledge: procedural
dok: 2
answer_type: proof
sources:
  - 'rudin-pma-3e#Ch2.Ex1:p43'
authors:
  - 'human:arsalan-dalvand'
created: '2026-12-04T15:15:00Z'
updated: '2026-12-04T15:15:00Z'
rel_requires:
  - subset-and-set-equality
  - pitfall-vacuous-truth
rel_uses_technique:
  - strategy-proving-universal-goals
  - strategy-reexpressing-negations-and-contradiction
tags:
  - empty-set
  - subset
  - vacuous-truth
  - set-theory
  - rudin
  - stage1-english
---

:::question[Exercise 2.1 — The Empty Set Is a Subset of Every Set]{#problem}
Prove that :goal[the empty set is a subset of every set]{#G}.
:::

:::hint[Hint 1: Framing & Setup]{#tier-1 tier=1 foldable}
Unpack the universal definition of set inclusion ([[subset-and-set-equality]]). For an arbitrary set $A$, the statement $\emptyset \subseteq A$ translates into the universally quantified implication $\forall x\,(x \in \emptyset \to x \in A)$.
:::

:::hint[Hint 2: Key Idea & Tools]{#tier-2 tier=2 foldable}
How does a conditional statement $P \to Q$ behave when its antecedent $P$ is always false ([[conditional-connective]], [[pitfall-vacuous-truth]])? Alternatively, negate $\emptyset \subseteq A$ and seek an element inside $\emptyset$ ([[strategy-reexpressing-negations-and-contradiction]]).
:::

:::hint[Hint 3: Proof Skeleton]{#tier-3 tier=3 foldable}
1. Fix an arbitrary set $A$ ([[strategy-proving-universal-goals]]).
2. Directly verify $\forall x\,(x \in \emptyset \to x \in A)$ using vacuous truth, since $x \in \emptyset$ is false for every $x$.
3. Verify the equivalent formulation by contradiction: if $\emptyset \not\subseteq A$, there would exist $x \in \emptyset$ with $x \notin A$, contradicting the defining property of $\emptyset$.
:::

:::::solution[Complete Rigorous Solution]{#solution foldable}

:::tip[Key Insight]
The inclusion $\emptyset \subseteq A$ means "every element of $\emptyset$ lies in $A$." Because $\emptyset$ has no elements, this implication cannot have a counterexample, so it holds vacuously.
:::

::::proof[Direct Vacuous-Implication Proof and Contradiction Check]

:::step[Step 1: Unpack the Goal for an Arbitrary Set]{cites="subset-and-set-equality,strategy-proving-universal-goals"}
Let $A$ be an arbitrary set. By the definition of subset inclusion ([[subset-and-set-equality]]), $\emptyset \subseteq A$ holds if and only if
$$
\forall x\, (x \in \emptyset \implies x \in A).
$$
Let $x$ be an arbitrary object in the universe of discourse.
:::

:::step[Step 2: Establish Vacuous Truth of the Implication]{cites="conditional-connective,pitfall-vacuous-truth"}
By the defining property of the empty set $\emptyset$, it has no elements; thus the proposition $x \in \emptyset$ has truth value False for every $x$. A conditional proposition $P \to Q$ with a false antecedent $P$ is true regardless of the truth value of $Q$ ([[conditional-connective]]). Hence $x \in \emptyset \implies x \in A$ holds vacuously for every $x$, which establishes $\emptyset \subseteq A$.
:::

:::step[Step 3: Equivalent Verification by Contradiction]{proves="G" cites="strategy-reexpressing-negations-and-contradiction"}
Equivalently, assume for the sake of contradiction that $\emptyset \not\subseteq A$. By negating the universal conditional $\forall x\,(x \in \emptyset \to x \in A)$, there must exist an element $x$ such that $x \in \emptyset$ and $x \notin A$. In particular, $x \in \emptyset$, contradicting the fact that $\emptyset$ contains no elements. Therefore $\emptyset \subseteq A$ for every set $A$, establishing ($G$). $\blacksquare$
:::

::::

:::::

:::pitfall[Common Pitfalls & Edge Cases]
1. **Confusing $\emptyset \subseteq A$ with $\emptyset \in A$:** Subset inclusion $\emptyset \subseteq A$ holds for **every** set $A$ (including $A = \emptyset$). Elementhood $\emptyset \in A$ holds only when $\emptyset$ is explicitly a member of $A$. For example, $\emptyset \subseteq \{1, 2\}$ is true, while $\emptyset \in \{1, 2\}$ is false; by contrast, $\emptyset \in \{\emptyset\}$ and $\emptyset \subseteq \{\emptyset\}$ are both true.
2. **Thinking $\emptyset \subseteq \emptyset$ fails:** Setting $A = \emptyset$ gives $\emptyset \subseteq \emptyset$, which is true both because every set is a subset of itself and by the vacuous implication above.
3. **Confusing $\emptyset$ with $\{\emptyset\}$:** The set $\emptyset$ has $0$ elements, whereas $\{\emptyset\}$ has $1$ element (namely $\emptyset$). Thus $\{\emptyset\} \subseteq \{1, 2\}$ is false because $\emptyset \notin \{1, 2\}$.
:::

:::remark[Big-Picture Insight & Connections]
This result also guarantees that the empty set is **unique**: if $\emptyset_1$ and $\emptyset_2$ are both sets with no elements, then $\emptyset_1 \subseteq \emptyset_2$ and $\emptyset_2 \subseteq \emptyset_1$, so $\emptyset_1 = \emptyset_2$ by the axiom of extension ([[axiom-of-extension]]). In the lattice of subsets $\mathcal{P}(A)$, $\emptyset$ is therefore the unique bottom (least) element under $\subseteq$.
:::
