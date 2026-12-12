---
uid: MK-6KD1MA
kind: problem
subtype: university_proof
slug: rudin-ch2-ex-07
status: canonical
schema_version: 2.0.0
lang: en
title_fa: 'تمرین ۲.۷ رودین — بستار اجتماع متناهی و اجتماع شمارای مجموعه‌ها'
title_en: 'Rudin Exercise 2.7 — Closures of Finite and Countable Unions'
aliases:
  - Rudin Chapter 2 Exercise 7
slogan_fa: 'بستار با اجتماع متناهی جابه‌جا می‌شود، اما برای اجتماع شمارا تنها شمول ⊇ برقرار است و می‌تواند اکید باشد'
slogan_en: 'Closure commutes with finite unions, whereas for infinite unions only closure(U A_i) ⊇ U closure(A_i) holds and inclusion can be proper.'
msc_primary: '54E35'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: analyze
bloom_knowledge: procedural
dok: 3
answer_type: proof
sources:
  - 'rudin-pma-3e#Ch2.Ex7:p43'
authors:
  - 'human:arsalan-dalvand'
created: '2026-12-04T15:15:00Z'
updated: '2026-12-04T15:15:00Z'
rel_requires:
  - closure-of-a-set-and-supremum-membership
  - open-closed-duality-and-arbitrary-unions
  - archimedean-property-and-density-of-q
  - countable-union-and-countability-of-q
rel_applies_theorem:
  - closure-of-a-set-and-supremum-membership
  - open-closed-duality-and-arbitrary-unions
rel_uses_technique:
  - strategy-proving-universal-goals
tags:
  - closure
  - finite-union
  - infinite-union
  - counterexample
  - rudin
  - stage1-english
---

:::question[Exercise 2.7 — Closures of Finite and Countable Unions]{#problem}
Let :hyp[$A_1, A_2, A_3, \dots$ be subsets of a metric space $X$]{#H1}.
* **(a)** If $B_n = \bigcup_{i=1}^n A_i$, prove that :goal[$\overline{B_n} = \bigcup_{i=1}^n \overline{A_i}$, for $n = 1, 2, 3, \dots$]{#G1}.
* **(b)** If $B = \bigcup_{i=1}^\infty A_i$, prove that :goal[$\overline{B} \supseteq \bigcup_{i=1}^\infty \overline{A_i}$]{#G2}. Show, by an example, that :goal[this inclusion can be proper]{#G3}.
:::

:::hint[Hint 1: Framing & Setup]{#tier-1 tier=1 foldable}
Use Rudin Theorem 2.27 ([[closure-of-a-set-and-supremum-membership]]): $\overline{E}$ is closed, and $\overline{E}$ is contained in *every* closed superset of $E$. First deduce that closure is order-preserving: $A \subseteq C \implies \overline{A} \subseteq \overline{C}$.
:::

:::hint[Hint 2: Key Idea & Tools]{#tier-2 tier=2 foldable}
Why does Part (a) give equality while Part (b) only gives inclusion? Because a *finite* union of closed sets $\bigcup_{i=1}^n \overline{A_i}$ is closed by Rudin Theorem 2.24(d) ([[open-closed-duality-and-arbitrary-unions]]), whereas an *infinite* union of closed sets need not be closed! For counterexamples to equality in (b), try enumerating $\mathbb{Q}$ as singletons $A_i = \{q_i\}$, or taking nested closed intervals $A_n = [1/n, 1]$.
:::

:::hint[Hint 3: Proof Skeleton]{#tier-3 tier=3 foldable}
1. Prove the monotonicity lemma: $A \subseteq C \implies \overline{A} \subseteq \overline{C}$.
2. For (a), deduce $\bigcup_{i=1}^n \overline{A_i} \subseteq \overline{B_n}$ from $A_i \subseteq B_n$; for the reverse inclusion, note $F = \bigcup_{i=1}^n \overline{A_i}$ is closed (Theorem 2.24(d)) and contains $B_n$, so $\overline{B_n} \subseteq F$ (Theorem 2.27(c)).
3. For (b), $A_i \subseteq B$ implies $\overline{A_i} \subseteq \overline{B}$ for all $i \ge 1$, giving $\bigcup_{i=1}^\infty \overline{A_i} \subseteq \overline{B}$.
4. Exhibit explicit proper-inclusion examples: $A_i = \{q_i\}$ enumerating $\mathbb{Q}$ in $\mathbb{R}$, and $A_n = [1/n, 1]$ in $\mathbb{R}$.
:::

:::::solution[Complete Rigorous Solution]{#solution foldable}

:::tip[Key Insight]
Closure commutes with finite unions because a finite union of closed sets $\bigcup_{i=1}^n \overline{A_i}$ remains closed. For countable unions, $\bigcup_{i=1}^\infty \overline{A_i}$ can fail to be closed, leaving extra limit points in $\overline{B}$.
:::

::::proof[Closure Laws for Finite vs. Infinite Unions and Proper-Inclusion Examples]

:::step[Step 1: Monotonicity of Closure]{uses="H1" cites="closure-of-a-set-and-supremum-membership"}
We first record a basic property: if $A \subseteq C \subseteq X$, then $\overline{A} \subseteq \overline{C}$. Indeed, by Rudin Theorem 2.27(a) ([[closure-of-a-set-and-supremum-membership]]), $\overline{C}$ is closed, and $A \subseteq C \subseteq \overline{C}$. By Theorem 2.27(c), $\overline{A}$ is contained in every closed set containing $A$, so $\overline{A} \subseteq \overline{C}$.
:::

:::step[Step 2: Prove Part (a) for Finite Unions]{uses="H1" proves="G1" cites="closure-of-a-set-and-supremum-membership,open-closed-duality-and-arbitrary-unions"}
Fix $n \in \mathbb{Z}^+$ and let $B_n = \bigcup_{i=1}^n A_i$.

1. **Inclusion $\bigcup_{i=1}^n \overline{A_i} \subseteq \overline{B_n}$:** For each $i \in \{1, \dots, n\}$, we have $A_i \subseteq B_n$. By Step 1, $\overline{A_i} \subseteq \overline{B_n}$ for every $i \in \{1, \dots, n\}$, and hence
   $$
   \bigcup_{i=1}^{n} \overline{A_i} \subseteq \overline{B_n}.
   $$
2. **Inclusion $\overline{B_n} \subseteq \bigcup_{i=1}^n \overline{A_i}$:** Set $F = \bigcup_{i=1}^n \overline{A_i}$. By Rudin Theorem 2.27(a), each $\overline{A_i}$ is closed. Because $F$ is a *finite* union of closed sets, Rudin Theorem 2.24(d) ([[open-closed-duality-and-arbitrary-unions]]) guarantees that $F$ is closed. Moreover, since $A_i \subseteq \overline{A_i}$ for each $i$,
   $$
   B_n = \bigcup_{i=1}^{n} A_i \subseteq \bigcup_{i=1}^{n} \overline{A_i} = F.
   $$
   By Rudin Theorem 2.27(c), $\overline{B_n} \subseteq F = \bigcup_{i=1}^n \overline{A_i}$.

Combining both inclusions establishes $\overline{B_n} = \bigcup_{i=1}^n \overline{A_i}$, proving ($G1$).
:::

:::step[Step 3: Prove Part (b) Inclusion for Countable Unions]{uses="H1" proves="G2" cites="closure-of-a-set-and-supremum-membership"}
Let $B = \bigcup_{i=1}^\infty A_i$. For every $i \in \mathbb{Z}^+$, we have $A_i \subseteq B$. Applying Step 1 gives $\overline{A_i} \subseteq \overline{B}$ for every $i \ge 1$. Since every term of the union lies inside $\overline{B}$, it follows that
$$
\bigcup_{i=1}^{\infty} \overline{A_i} \subseteq \overline{B},
$$
proving ($G2$).
:::

:::step[Step 4: Explicit Examples of Proper Inclusion in Part (b)]{proves="G3" cites="countable-union-and-countability-of-q,archimedean-property-and-density-of-q,neighborhoods-open-and-infinite-limit-points"}
We exhibit two concrete examples in $X = \mathbb{R}$ (with the Euclidean metric) where $\bigcup_{i=1}^\infty \overline{A_i} \subsetneq \overline{B}$:

1. **Example 1 (Enumeration of $\mathbb{Q}$):** Because $\mathbb{Q}$ is countable (Rudin Corollary to 2.13, [[countable-union-and-countability-of-q]]), write $\mathbb{Q} = \{q_1, q_2, q_3, \dots\}$ and define $A_i = \{q_i\}$ for $i = 1, 2, 3, \dots$. Every singleton $\{q_i\}$ is finite and thus has no limit points (Rudin Theorem 2.20, [[neighborhoods-open-and-infinite-limit-points]]), so $\overline{A_i} = \{q_i\}$. Therefore
   $$
   \bigcup_{i=1}^{\infty} \overline{A_i} = \bigcup_{i=1}^{\infty} \{q_i\} = \mathbb{Q}.
   $$
   On the other hand, $B = \bigcup_{i=1}^\infty A_i = \mathbb{Q}$, and since $\mathbb{Q}$ is dense in $\mathbb{R}$ ([[archimedean-property-and-density-of-q]]), every real number belongs to $\mathbb{Q}$ or is a limit point of $\mathbb{Q}$, so $\overline{B} = \overline{\mathbb{Q}} = \mathbb{R}$. Hence
   $$
   \bigcup_{i=1}^{\infty} \overline{A_i} = \mathbb{Q} \subsetneq \mathbb{R} = \overline{B}.
   $$

2. **Example 2 (Nested Closed Intervals):** For each $n \in \mathbb{Z}^+$, define $A_n = [1/n, 1] \subseteq \mathbb{R}$. Every closed interval $[a, b]$ is closed in $\mathbb{R}$, so $\overline{A_n} = [1/n, 1]$. For any $x \in (0, 1]$, the Archimedean property gives $n \in \mathbb{Z}^+$ with $1/n < x$, so $x \in [1/n, 1]$; meanwhile $0 \notin [1/n, 1]$ for all $n \ge 1$. Hence
   $$
   B = \bigcup_{n=1}^{\infty} A_n = \bigcup_{n=1}^{\infty} \overline{A_n} = (0, 1].
   $$
   Since $0$ is a limit point of $(0, 1]$ and $[0, 1]$ is closed, $\overline{B} = [0, 1]$. Thus
   $$
   \bigcup_{n=1}^{\infty} \overline{A_n} = (0, 1] \subsetneq [0, 1] = \overline{B}.
   $$

Either example proves ($G3$). $\blacksquare$
:::

::::

:::::

:::pitfall[Common Pitfalls & Edge Cases]
1. **Applying Theorem 2.24(d) to infinite unions:** Rudin Theorem 2.24(d) guarantees closedness only for *finite* unions of closed sets. In Part (b), $\bigcup_{i=1}^\infty \overline{A_i}$ need not be closed, which is the exact obstruction blocking $\overline{B} \subseteq \bigcup_{i=1}^\infty \overline{A_i}$.
2. **Confusing Rudin's $\supset$ with strict superset $\supsetneq$:** In Baby Rudin, $P \supset Q$ denotes non-strict inclusion ($P \supseteq Q$, allowing $P = Q$). That is why Part (b) asks both to prove $\overline{B} \supseteq \bigcup_{i=1}^\infty \overline{A_i}$ and to exhibit a *proper* inclusion ($\supsetneq$).
3. **Choosing $A_i$ that already yield equality in Part (b):** For example, if $A_i = [0, 1 - 1/i]$, then $\bigcup_{i=1}^\infty \overline{A_i} = [0, 1) \subsetneq [0, 1] = \overline{B}$ works, whereas if $A_i = [i, i + 1]$, then $\bigcup_{i=1}^\infty \overline{A_i} = [1, \infty) = \overline{B}$ fails to demonstrate proper inclusion because the family is locally finite.
:::

:::remark[Big-Picture Insight & Connections]
This exercise reveals the topological asymmetry between **interior** and **closure** via De Morgan duality ([[open-closed-duality-and-arbitrary-unions]]). Closure commutes with finite unions ($\overline{\bigcup_{i=1}^n A_i} = \bigcup_{i=1}^n \overline{A_i}$) but not infinite unions, whereas interior commutes with finite intersections ($(\bigcap_{i=1}^n A_i)^\circ = \bigcap_{i=1}^n A_i^\circ$) but not infinite intersections.

In general topology, $\overline{A \cup B} = \overline{A} \cup \overline{B}$ (together with $\overline{\emptyset} = \emptyset$, $A \subseteq \overline{A}$, and $\overline{\overline{A}} = \overline{A}$) forms the **Kuratowski closure axioms**, which characterize a topology without mentioning open sets.
:::
