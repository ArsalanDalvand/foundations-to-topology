---
uid: MK-7DP0DF
kind: problem
subtype: university_proof
slug: rudin-ch2-ex-10
status: canonical
schema_version: 2.0.0
lang: en
title_fa: تمرین ۲.۱۰ رودین — متریک گسسته، مجموعه‌های باز، بسته و فشرده
title_en: "Rudin Ex. 2.10 — Discrete Metric: Open, Closed, and Compact Subsets"
slogan_fa: در فضای متری گسسته، هر زیرمجموعه هم باز و هم بسته است، اما زیرمجموعه‌ها فقط در صورت متناهی بودن فشرده‌اند
slogan_en: In a discrete metric space, every subset is both open and closed, while a subset is compact if and only if it is finite.
msc_primary: '54E35'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: analyze
bloom_knowledge: conceptual
dok: 3
sources:
  - rudin-pma-3e#Ch2.Ex10:p44
authors:
  - human:arsalan-dalvand
created: '2026-12-04T15:15:00Z'
updated: '2026-12-04T15:15:00Z'
rel_requires:
  - metric-spaces-and-standard-examples
  - neighborhoods-limit-points-and-open-closed-sets
  - open-closed-duality-and-arbitrary-unions
  - open-covers-and-compact-sets
rel_applies_theorem:
  - open-closed-duality-and-arbitrary-unions
rel_uses_technique:
  - strategy-disjunction-and-proof-by-cases
  - strategy-conjunction-and-biconditional-proofs
tags:
  - discrete-metric
  - metric-space
  - clopen
  - compactness
  - rudin
  - stage1-english
---

:::question[Exercise 2.10 — The Discrete Metric Space]{#problem}
Let :hyp[$X$ be an infinite set]{#H1}. For $p \in X$ and $q \in X$, define
:hyp[$d(p, q) = \begin{cases} 1 & (\text{if } p \neq q), \\ 0 & (\text{if } p = q). \end{cases}$]{#H2}
Prove that this is a metric. Which subsets of the resulting metric space are open? Which are closed? Which are compact?
:::

:::hint[Hint 1: Framing & Setup]{#tier-1 tier=1 foldable}
Check the three metric axioms in Rudin Definition 2.15 ([[metric-spaces-and-standard-examples]]). For the triangle inequality $d(p, q) \le d(p, r) + d(r, q)$, split into the two cases $p = q$ and $p \neq q$.
:::

:::hint[Hint 2: Key Idea & Tools]{#tier-2 tier=2 foldable}
Compute the open ball $N_{1/2}(p)$ for an arbitrary $p \in X$. What points $q \in X$ satisfy $d(p, q) < 1/2$? Once you know what $N_{1/2}(p)$ is, test Definition 2.18(f), Theorem 2.23 ([[open-closed-duality-and-arbitrary-unions]]), and Definition 2.32 ([[open-covers-and-compact-sets]]).
:::

:::hint[Hint 3: Proof Skeleton]{#tier-3 tier=3 foldable}
1. **Metric axioms:** Positivity and symmetry follow by inspection; for $p \neq q$, at least one of $p \neq r$ or $r \neq q$ must hold, forcing $d(p, r) + d(r, q) \ge 1 = d(p, q)$.
2. **Open & closed:** Since $N_{1/2}(p) = \{p\}$, every subset $E \subseteq X$ is open, and hence every subset $E = (E^c)^c$ is also closed.
3. **Compact:** Every finite subset is compact in any metric space; conversely, cover any compact subset $K$ by the singleton open cover $\bigl\{N_{1/2}(p) \mid p \in K\bigr\} = \bigl\{\{p\} \mid p \in K\bigr\}$ to force $K$ to be finite.
:::

::::::solution[Complete Rigorous Solution]{#solution foldable}

:::tip[Key Insight]
Because $d$ takes only values $0$ and $1$, the open ball $N_{1/2}(p)$ collapses to the singleton $\{p\}$. Thus singletons are open, making every subset clopen and reducing compactness to finiteness.
:::

:::::proof[Verification of Metric Axioms and Classification of Subsets]

::::step[Step 1: Verify That d Is a Metric on X]{uses="H1,H2" cites="metric-spaces-and-standard-examples,strategy-disjunction-and-proof-by-cases"}
We verify the three axioms of Rudin Definition 2.15 ([[metric-spaces-and-standard-examples]]) for arbitrary $p, q, r \in X$:

1. **Positivity:** By definition, $d(p, q) = 1 > 0$ whenever $p \neq q$, and $d(p, q) = 0$ whenever $p = q$.
2. **Symmetry:** If $p = q$, then $q = p$, so $d(p, q) = 0 = d(q, p)$. If $p \neq q$, then $q \neq p$, so $d(p, q) = 1 = d(q, p)$.
3. **Triangle inequality:**
   * If $p = q$, then $d(p, q) = 0 \le d(p, r) + d(r, q)$, because $d(p, r) \ge 0$ and $d(r, q) \ge 0$.
   * If $p \neq q$, then $d(p, q) = 1$. It is impossible for both $p = r$ and $r = q$ to hold (otherwise $p = q$), so at least one of $p \neq r$ or $r \neq q$ is true. Consequently, at least one of $d(p, r)$ or $d(r, q)$ equals $1$, while the other is nonnegative, giving
     $$
     d(p, q) = 1 \le d(p, r) + d(r, q).
     $$

Thus $(X, d)$ is a metric space (the *discrete metric space* on $X$).
::::

::::step[Step 2: Classify All Open Subsets]{uses="H2" cites="neighborhoods-limit-points-and-open-closed-sets"}
**Claim:** **Every** subset $E \subseteq X$ is open in $(X, d)$.

First, for any $p \in X$, consider the neighborhood $N_{1/2}(p)$ of radius $1/2$:
$$
N_{1/2}(p) = \{\, q \in X \mid d(p, q) < \tfrac{1}{2} \,\}.
$$
Because $d(p, q) \in \{0, 1\}$, we have $d(p, q) < 1/2$ if and only if $d(p, q) = 0$, which by definition holds if and only if $q = p$. Hence $N_{1/2}(p) = \{p\}$.

Now let $E \subseteq X$ be arbitrary. If $E = \varnothing$, it is vacuously open. Otherwise, for every $p \in E$, we have
$$
N_{1/2}(p) = \{p\} \subseteq E,
$$
so $p$ is an interior point of $E$ (Definition 2.18(e) in [[neighborhoods-limit-points-and-open-closed-sets]]). Therefore $E$ is open.
::::

::::step[Step 3: Classify All Closed Subsets]{uses="H2" cites="open-closed-duality-and-arbitrary-unions,neighborhoods-limit-points-and-open-closed-sets"}
**Claim:** **Every** subset $E \subseteq X$ is closed in $(X, d)$.

Let $E \subseteq X$ be arbitrary. By Step 2, its complement $E^c = X \setminus E$ is a subset of $X$ and is therefore open. By Theorem 2.23 ([[open-closed-duality-and-arbitrary-unions]]), $E = (E^c)^c$ is closed.

*(Direct check via limit points: for every $p \in X$, the neighborhood $N_{1/2}(p) = \{p\}$ contains no point $q \neq p$, so $E' = \varnothing \subseteq E$.)*
::::

::::step[Step 4: Classify All Compact Subsets]{uses="H1,H2" cites="open-covers-and-compact-sets,strategy-conjunction-and-biconditional-proofs"}
**Claim:** A subset $K \subseteq X$ is compact if and only if $K$ is **finite**.

1. **($\Longleftarrow$) Finite subsets are compact:** If $K = \varnothing$, the empty subcollection of any open cover covers $K$. Suppose $K = \{p_1, \dots, p_n\}$ is nonempty and $\{G_\alpha\}$ is any open cover of $K$. For each $i \in \{1, \dots, n\}$, choose $\alpha_i$ with $p_i \in G_{\alpha_i}$; then $\{G_{\alpha_1}, \dots, G_{\alpha_n}\}$ is a finite subcover ([[open-covers-and-compact-sets]]).
2. **($\implies$) Compact subsets are finite:** Suppose $K \subseteq X$ is compact. For each $p \in K$, the singleton $\{p\} = N_{1/2}(p)$ is open in $X$ by Step 2, and $K = \bigcup_{p \in K} \{p\}$. Thus
   $$
   \mathcal{U} = \bigl\{\, \{p\} \;\big|\; p \in K \,\bigr\}
   $$
   is an open cover of $K$. By Definition 2.32, $\mathcal{U}$ contains a finite subcover: there exist finitely many elements $p_1, \dots, p_n \in K$ (with $n = 0$ if $K = \varnothing$) such that
   $$
   K \subseteq \{p_1\} \cup \dots \cup \{p_n\}.
   $$
   Since each $p_i \in K$, we have $K = \{p_1, \dots, p_n\}$, proving that $K$ is finite.

In particular, because $X$ is infinite, $X$ itself is closed and bounded (since $d(p, q) < 2$ for all $p, q \in X$) yet **not** compact. $\blacksquare$
::::

:::::

::::::

:::pitfall[Common Pitfalls & Edge Cases]
1. **Concluding $X$ is compact because it is closed and bounded:** Every subset of $(X, d)$ is closed and bounded (lying inside $N_2(p_0)$ for any fixed $p_0 \in X$). Yet any infinite subset fails to be compact. The Heine–Borel equivalence "closed + bounded $\iff$ compact" belongs to $\mathbb{R}^k$, **not** to general metric spaces (see [[pitfall-closed-bounded-not-compact]]).
2. **Assuming "open" and "closed" are opposites:** Here, every subset—including $\varnothing$, singletons, and $X$—is simultaneously open and closed (*clopen*).
3. **Why Rudin assumes $X$ is infinite:** The metric axioms and clopenness of every subset hold for finite $X$ too. However, when $X$ is finite *every* subset is compact; making $X$ infinite ensures that non-compact closed bounded subsets actually exist.
:::

:::remark[Big-Picture Insight & Connections]
The discrete metric realizes the finest possible topology on a set $X$: singletons are open, so every set is open and closed. No sequence converges unless it is eventually constant, and compactness collapses to mere finiteness. It serves as the standard universal counterexample distinguishing topological properties that coincide in $\mathbb{R}^k$ (such as closed-and-boundedness versus compactness, or connectedness versus having clopen proper subsets).
:::
