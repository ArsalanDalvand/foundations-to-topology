---
uid: MK-CR1VX6
kind: problem
subtype: university_proof
slug: rudin-ch2-ex-12
status: canonical
schema_version: 2.0.0
lang: en
title_fa: تمرین ۲.۱۲ رودین — اثبات مستقیم فشردگی مجموعهٔ {0} U {1/n}
title_en: "Rudin Ex. 2.12 — Direct Proof That {0} U {1/n} Is Compact"
slogan_fa: هر پوشش باز مجموعهٔ K = {0} U {1/n} با یک مجموعهٔ پوشانندهٔ صفر به‌جز حداکثر متناهی عضو بقیهٔ نقاط را می‌پوشاند
slogan_en: Any open cover of K = {0} U {1/n} has one open set containing 0 that swallows all but finitely many points 1/n.
msc_primary: '54D30'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: apply
bloom_knowledge: conceptual
dok: 3
sources:
  - rudin-pma-3e#Ch2.Ex12:p44
authors:
  - human:arsalan-dalvand
created: '2026-12-04T15:15:00Z'
updated: '2026-12-04T15:15:00Z'
rel_requires:
  - open-covers-and-compact-sets
  - neighborhoods-limit-points-and-open-closed-sets
  - archimedean-property-and-density-of-q
rel_uses_technique:
  - strategy-proving-universal-goals
  - strategy-using-quantified-givens
tags:
  - compactness
  - open-cover
  - finite-subcover
  - archimedean-property
  - rudin
  - stage1-english
---

:::question[Exercise 2.12 — Direct Open-Cover Proof of Compactness]{#problem}
Let :hyp[$K \subseteq \mathbb{R}^1$ consist of $0$ and the numbers $1/n$, for $n = 1, 2, 3, \dots$]{#H1}. Prove that :goal[$K$ is compact directly from the definition]{#G1} *(without using the Heine–Borel theorem)*.
:::

:::hint[Hint 1: Framing & Setup]{#tier-1 tier=1 foldable}
Do **not** invoke [[theorem-heine-borel]] (closed + bounded $\implies$ compact). Instead, start directly from Rudin Definition 2.32 ([[open-covers-and-compact-sets]]): let $\{G_\alpha\}$ be an *arbitrary* open cover of $K$ in $\mathbb{R}^1$, and build a finite subcover explicitly.
:::

:::hint[Hint 2: Key Idea & Tools]{#tier-2 tier=2 foldable}
Because $0 \in K$, some set $G_{\alpha_0}$ in the cover must contain $0$. Because $G_{\alpha_0}$ is open, it contains an entire open segment $(-r, r)$ around $0$. By the Archimedean property ([[archimedean-property-and-density-of-q]]), almost all points $1/n$ fall inside $(-r, r) \subseteq G_{\alpha_0}$.
:::

:::hint[Hint 3: Proof Skeleton]{#tier-3 tier=3 foldable}
1. Take an arbitrary open cover $\{G_\alpha\}$ of $K$ in $\mathbb{R}^1$.
2. Pick an index $\alpha_0$ with $0 \in G_{\alpha_0}$, and use openness of $G_{\alpha_0}$ to find $r > 0$ such that $(-r, r) \subseteq G_{\alpha_0}$.
3. Apply the Archimedean property to pick an integer $N \ge 2$ with $N > 1/r$, so $0 < 1/n \le 1/N < r$ for every $n \ge N$, placing $\{1/n \mid n \ge N\} \subseteq G_{\alpha_0}$.
4. For each of the remaining finitely many points $1, 1/2, \dots, 1/(N-1)$, pick an index $\alpha_k$ with $1/k \in G_{\alpha_k}$. Conclude $\{G_{\alpha_0}, G_{\alpha_1}, \dots, G_{\alpha_{N-1}}\}$ is a finite subcover of $K$.
:::

::::::solution[Complete Rigorous Solution]{#solution foldable}

:::tip[Key Insight]
Because $0 \in K$ is the limit of $1/n$, any open set $G_{\alpha_0}$ covering $0$ contains a whole open interval $(-r, r)$ around $0$. That single open set swallows all infinitely many points $1/n < r$, leaving only finitely many points outside $(-r, r)$ to cover one by one.
:::

:::::proof[Direct Open-Cover Verification of Compactness]{proves="G1"}

::::step[Step 1: Unpack an Arbitrary Open Cover and Trap 0 Inside a Neighborhood]{uses="H1" cites="open-covers-and-compact-sets,neighborhoods-limit-points-and-open-closed-sets,strategy-proving-universal-goals"}
Let $\{G_\alpha\}$ be an arbitrary open cover of $K$ in $\mathbb{R}^1$ (Rudin Definition 2.31 in [[open-covers-and-compact-sets]]). By definition, each $G_\alpha$ is an open subset of $\mathbb{R}^1$ and
$$
\begin{aligned}
K &= \{0\} \cup \left\{\, \frac{1}{n} \;\middle|\; n \in \mathbb{Z}^+ \,\right\} \\
  &\subseteq \bigcup_\alpha G_\alpha.
\end{aligned}
$$
Since $0 \in K$ and $K \subseteq \bigcup_\alpha G_\alpha$, there exists at least one index $\alpha_0$ such that $0 \in G_{\alpha_0}$.

Because $G_{\alpha_0}$ is open in $\mathbb{R}^1$ (Definition 2.18(f) in [[neighborhoods-limit-points-and-open-closed-sets]]), $0$ is an interior point of $G_{\alpha_0}$. Hence there exists a radius $r > 0$ such that the open neighborhood $N_r(0) = (-r, r)$ satisfies
$$
(-r, r) \subseteq G_{\alpha_0}.
$$
::::

::::step[Step 2: Absorb the Infinite Tail via the Archimedean Property]{uses="H1" cites="archimedean-property-and-density-of-q,strategy-using-quantified-givens"}
Since $r > 0$, by the Archimedean property of $\mathbb{R}$ (Rudin Theorem 1.20(a) in [[archimedean-property-and-density-of-q]]) there exists a positive integer $N_0 \in \mathbb{Z}^+$ such that $N_0 r > 1$, i.e., $1/N_0 < r$. Put $N = \max(N_0, 2)$, so $N$ is an integer with $N \ge 2$ and $1/N < r$.

For every integer $n \ge N$, we have
$$
0 < \frac{1}{n} \le \frac{1}{N} < r,
$$
and in particular $-r < 0 < \frac{1}{n} < r$, so $\frac{1}{n} \in (-r, r) \subseteq G_{\alpha_0}$. Therefore, the entire tail $\{0\} \cup \{\, 1/n \mid n \ge N \,\}$ is covered by the single open set $G_{\alpha_0}$:
$$
\{0\} \cup \left\{\, \frac{1}{n} \;\middle|\; n \ge N \,\right\} \subseteq G_{\alpha_0}.
$$
::::

::::step[Step 3: Cover the Finitely Many Remaining Points]{uses="H1" cites="open-covers-and-compact-sets" proves="G1"}
The only points of $K$ not yet guaranteed to lie in $G_{\alpha_0}$ are the finitely many elements
$$
\frac{1}{1},\; \frac{1}{2},\; \dots,\; \frac{1}{N - 1}.
$$
Since $K \subseteq \bigcup_\alpha G_\alpha$, for each $k \in \{1, 2, \dots, N - 1\}$ we may choose an index $\alpha_k$ such that $\frac{1}{k} \in G_{\alpha_k}$.

Then $\{G_{\alpha_0}, G_{\alpha_1}, \dots, G_{\alpha_{N-1}}\}$ is a finite subcollection of $\{G_\alpha\}$ (with at most $N$ sets, in case some indices coincide) satisfying
$$
\begin{aligned}
K &= \bigl(\{0\} \cup \{1/n : n \ge N\}\bigr) \cup \{1/1, \dots, 1/(N - 1)\} \\
  &\subseteq G_{\alpha_0} \cup G_{\alpha_1} \cup \dots \cup G_{\alpha_{N-1}}.
\end{aligned}
$$
Since $\{G_\alpha\}$ was an arbitrary open cover of $K$, $K$ is compact directly by Rudin Definition 2.32. $\blacksquare$
::::

:::::

:::example[Concrete Numerical Trace: epsilon = 0.05]
Suppose the cover element $G_{\alpha_0}$ containing $0$ accommodates the ball $B_{0.05}(0) = (-0.05, 0.05)$, so $\varepsilon = 0.05 = \frac{1}{20}$ and the finite threshold is $N = 20$. For every $n \ge 21$, we have
$$
0 < \frac{1}{n} \le \frac{1}{21} \approx 0.0476 < 0.05,
$$
so the infinite tail $\{0\} \cup \{\, 1/n \mid n \ge 21 \,\}$ is captured by $B_{0.05}(0) \subseteq G_{\alpha_0}$. Outside $B_{0.05}(0)$, at most the $20$ isolated points $\{1, \frac{1}{2}, \dots, \frac{1}{20}\}$ remain, requiring at most $20$ additional cover sets $G_{\alpha_1}, \dots, G_{\alpha_{20}}$.
:::

::::::

:::pitfall[Common Pitfalls & Edge Cases]
1. **Invoking Heine–Borel:** Even though $K$ is indeed closed ($K' = \{0\} \subseteq K$) and bounded ($K \subseteq [0, 1]$), the problem explicitly forbids using the Heine–Borel theorem ([[theorem-heine-borel]]). Using Heine–Borel defeats the purpose of seeing how the open-cover definition works directly.
2. **Assuming the open sets $G_\alpha$ are open intervals:** An arbitrary open set $G_{\alpha_0}$ in $\mathbb{R}^1$ need not be a single segment $(a, b)$. However, because $0 \in G_{\alpha_0}$ and $G_{\alpha_0}$ is open, it *contains* some symmetric segment $(-r, r)$, which is all the proof needs.
3. **Leaving $N = 1$ unchecked:** If $r > 1$, then $N_0 = 1$ already satisfies $1/N_0 < r$ and the entire set $K$ lies inside $G_{\alpha_0}$ itself. Setting $N = \max(N_0, 2)$ ensures the index range $1 \le k \le N - 1$ is always nonempty and avoids an awkward empty-index notation.
:::

:::remark[Big-Picture Insight & Connections]
This exercise isolates the exact mechanism behind compactness of convergent sequences together with their limits. In *any* metric space $X$, if a sequence $\{p_n\}$ converges to $p$, then $K = \{p\} \cup \{p_n : n \in \mathbb{Z}^+\}$ is compact by the exact same one-neighborhood-plus-finite-tail argument. Iterating this idea across two levels of limit points gives the construction of [[rudin-ch2-ex-13]], a compact set with countably infinitely many limit points.
:::
