---
uid: MK-NX9406
kind: problem
subtype: university_proof
slug: rudin-ch2-ex-04
status: canonical
schema_version: 2.0.0
lang: en
title_fa: 'تمرین ۲.۴ رودین — ناشمارا بودن مجموعهٔ اعداد گنگ'
title_en: 'Rudin Exercise 2.4 — Uncountability of the Set of Irrational Real Numbers'
aliases:
  - Rudin Chapter 2 Exercise 4
slogan_fa: 'مجموعهٔ اعداد گنگ حقیقی ناشمارا است، زیرا در غیر این صورت اجتماع آن با اعداد گویا مجموعهٔ اعداد حقیقی را شمارا می‌کرد'
slogan_en: 'The set of irrational real numbers is uncountable; otherwise R = Q U (R \ Q) would be countable.'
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
  - 'rudin-pma-3e#Ch2.Ex4:p43'
authors:
  - 'human:arsalan-dalvand'
created: '2026-12-04T15:15:00Z'
updated: '2026-12-04T15:15:00Z'
rel_requires:
  - countable-union-and-countability-of-q
  - theorem-uncountability-of-perfect-sets
  - rudin-countability-bridge
rel_applies_theorem:
  - theorem-uncountability-of-perfect-sets
rel_uses_technique:
  - strategy-reexpressing-negations-and-contradiction
tags:
  - irrational-numbers
  - uncountability
  - countable-union
  - cardinality
  - rudin
  - stage1-english
---

:::question[Exercise 2.4 — Uncountability of the Set of Irrational Real Numbers]{#problem}
:goal[Is the set of all irrational real numbers countable?]{#G}
:::

:::hint[Hint 1: Framing & Setup]{#tier-1 tier=1 foldable}
Every real number is either rational or irrational, so $\mathbb{R} = \mathbb{Q} \cup (\mathbb{R} \setminus \mathbb{Q})$. You already know the cardinality of $\mathbb{Q}$ and of $\mathbb{R}$.
:::

:::hint[Hint 2: Key Idea & Tools]{#tier-2 tier=2 foldable}
Use proof by contradiction ([[strategy-reexpressing-negations-and-contradiction]]): if $\mathbb{R} \setminus \mathbb{Q}$ were countable (or even finite), what would Rudin Theorem 2.12 ([[countable-union-and-countability-of-q]]) imply about $\mathbb{R} = \mathbb{Q} \cup (\mathbb{R} \setminus \mathbb{Q})$? Compare this with the Corollary to Rudin Theorem 2.43 ([[theorem-uncountability-of-perfect-sets]]).
:::

:::hint[Hint 3: Proof Skeleton]{#tier-3 tier=3 foldable}
1. State the answer clearly: **No**, the set $I = \mathbb{R} \setminus \mathbb{Q}$ of all irrational real numbers is **uncountable**.
2. Assume for contradiction that $I$ is countable (or finite, i.e., at most countable).
3. Since $\mathbb{Q}$ is countable (Rudin Corollary to 2.13), $\mathbb{R} = \mathbb{Q} \cup I$ is a union of two at most countable sets, hence at most countable by the Corollary to Rudin Theorem 2.12.
4. This contradicts the uncountability of $\mathbb{R}$ (Corollary to Rudin Theorem 2.43).
:::

:::::solution[Complete Rigorous Solution]{#solution foldable}

**Answer:** **No.** The set $I = \mathbb{R} \setminus \mathbb{Q}$ of all irrational real numbers is **uncountable**.

:::tip[Key Insight]
Since $\mathbb{R} = \mathbb{Q} \cup (\mathbb{R} \setminus \mathbb{Q})$ and $\mathbb{Q}$ is countable, countable irrationals would make $\mathbb{R}$ at most countable. That contradicts the uncountability of $\mathbb{R}$.
:::

::::proof[Proof by Contradiction via Countable Union]

:::step[Step 1: Partition R Into Rationals and Irrationals]{}
Let $I = \mathbb{R} \setminus \mathbb{Q}$ denote the set of all irrational real numbers. By definition of set difference, every real number belongs either to $\mathbb{Q}$ or to $I$, so
$$
\mathbb{R} = \mathbb{Q} \cup I.
$$
:::

:::step[Step 2: Assume I Is At Most Countable and Apply Theorem 2.12]{cites="countable-union-and-countability-of-q,rudin-countability-bridge,strategy-reexpressing-negations-and-contradiction"}
Suppose for the sake of contradiction that $I$ is countable (or, more generally, at most countable). By the Corollary to Rudin Theorem 2.13 ([[countable-union-and-countability-of-q]]), the set $\mathbb{Q}$ of rational numbers is countable.

View $\mathbb{Q} \cup I$ as the countable union $\bigcup_{n=1}^{\infty} E_n$ with $E_1 = \mathbb{Q}$ and $E_n = I$ for all $n \ge 2$. Since each $E_n$ is at most countable, the Corollary to Rudin Theorem 2.12 ([[countable-union-and-countability-of-q]], [[rudin-countability-bridge]]) implies that $\mathbb{R} = \mathbb{Q} \cup I$ is at most countable.
:::

:::step[Step 3: Contradict Uncountability of R]{proves="G" cites="theorem-uncountability-of-perfect-sets"}
By the Corollary to Rudin Theorem 2.43 ([[theorem-uncountability-of-perfect-sets]]), $\mathbb{R}$ is uncountable—meaning $\mathbb{R}$ is neither finite nor countable. This contradicts Step 2. Hence the assumption that $I$ is countable (or finite) is false, so $I = \mathbb{R} \setminus \mathbb{Q}$ is uncountable, answering ($G$). $\blacksquare$
:::

::::

:::::

:::pitfall[Common Pitfalls & Edge Cases]
1. **Forgetting to rule out finiteness of $I$:** Under Rudin's convention (Definition 2.4, [[rudin-countability-bridge]]), "not countable" literally allows a set to be either *finite* or *uncountable*. Testing "at most countable" (or noting $I$ contains $\{\sqrt{2} + n : n \in \mathbb{Z}\}$, which is infinite) rules out finiteness cleanly.
2. **Thinking $\mathbb{Q}$ and $\mathbb{R} \setminus \mathbb{Q}$ have the same size because both are dense in $\mathbb{R}$:** Both $\mathbb{Q}$ and $\mathbb{R} \setminus \mathbb{Q}$ are dense in $\mathbb{R}$, yet $\mathbb{Q}$ is countable while $\mathbb{R} \setminus \mathbb{Q}$ is uncountable. Topological density does not determine cardinality.
3. **Confusing "uncountable" with "contains all real numbers":** Removing a countable subset ($\mathbb{Q}$) from an uncountable set ($\mathbb{R}$) always leaves an uncountable remainder, even though infinitely many points were removed.
:::

:::remark[Big-Picture Insight & Connections]
This argument demonstrates a general cardinality principle: if $X$ is uncountable and $A \subseteq X$ is at most countable, then $X \setminus A$ must be uncountable. Both [[rudin-ch2-ex-03]] ($X = \mathbb{R}$, $A = \mathcal{A}_{\mathbb{R}}$) and the present exercise ($X = \mathbb{R}$, $A = \mathbb{Q}$) are instances of this exact mechanism. Later, in measure theory, this observation sharpens further: $\mathbb{Q}$ has Lebesgue measure $0$, so the irrationals carry the full length of every interval.
:::
