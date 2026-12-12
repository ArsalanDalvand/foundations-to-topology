---
uid: MK-VJAKGV
kind: problem
subtype: university_proof
slug: rudin-ch2-ex-14
status: canonical
schema_version: 2.0.0
lang: en
title_fa: تمرین ۲.۱۴ رودین — پوشش باز قطعهٔ (0, 1) بدون زیرپوشش متناهی
title_en: "Rudin Ex. 2.14 — Open Cover of (0, 1) with No Finite Subcover"
slogan_fa: خانوادهٔ بازهای (1/n, 1) برای n >= 2 کل قطعهٔ (0, 1) را می‌پوشاند اما هر زیرخانوادهٔ متناهی آن نقطه‌ای نزدیک به صفر را جا می‌گذارد
slogan_en: The open intervals (1/n, 1) for n >= 2 cover (0, 1), yet any finite subcollection misses points sufficiently close to 0.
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
  - rudin-pma-3e#Ch2.Ex14:p44
authors:
  - human:arsalan-dalvand
created: '2026-12-04T15:15:00Z'
updated: '2026-12-04T15:15:00Z'
rel_requires:
  - open-covers-and-compact-sets
  - neighborhoods-limit-points-and-open-closed-sets
  - archimedean-property-and-density-of-q
rel_uses_technique:
  - strategy-proving-existential-goals
  - strategy-reexpressing-negations-and-contradiction
tags:
  - open-cover
  - compactness
  - finite-subcover
  - counterexample
  - rudin
  - stage1-english
---

:::question[Exercise 2.14 — Open Cover of (0, 1) with No Finite Subcover]{#problem}
Give an example of :goal[an open cover of the segment $(0, 1)$ which has no finite subcover]{#G1}.
:::

:::hint[Hint 1: Framing & Setup]{#tier-1 tier=1 foldable}
To satisfy Rudin Definitions 2.31–2.32 ([[open-covers-and-compact-sets]]), your family $\mathcal{U} = \{G_n\}$ must fulfill three requirements: (1) every $G_n$ is open in $\mathbb{R}^1$, (2) $(0, 1) \subseteq \bigcup_n G_n$, and (3) no finite subcollection of $\mathcal{U}$ covers $(0, 1)$.
:::

:::hint[Hint 2: Key Idea & Tools]{#tier-2 tier=2 foldable}
Take an expanding sequence of open segments inside $(0, 1)$ whose left endpoints march toward the missing boundary point $0$, such as $G_n = (1/n, 1)$ for $n = 2, 3, 4, \dots$. Any *finite* union of such segments stops at a strictly positive left endpoint $1/M$.
:::

:::hint[Hint 3: Proof Skeleton]{#tier-3 tier=3 foldable}
1. Define $G_n = (1/n, 1)$ for every integer $n \ge 2$.
2. Verify each $G_n$ is open in $\mathbb{R}^1$ (either as an open ball or directly via Definition 2.18(f)).
3. For any $x \in (0, 1)$, apply the Archimedean property ([[archimedean-property-and-density-of-q]]) to find $n \ge 2$ with $1/n < x < 1$, proving $(0, 1) \subseteq \bigcup_{n=2}^\infty G_n$.
4. Given any finite subcollection $\{G_{n_1}, \dots, G_{n_k}\}$, let $M = \max\{n_1, \dots, n_k\}$ (for $k \ge 1$) and show $\bigcup_{i=1}^k G_{n_i} = (1/M, 1)$ fails to contain $x_0 = \frac{1}{2M} \in (0, 1)$.
:::

::::::solution[Complete Rigorous Solution]{#solution foldable}

:::tip[Key Insight]
Because the endpoint $0$ is missing from $(0, 1)$, an open cover can expand monotonically toward $0$ without ever containing it. Any finite subcollection stops at some positive left endpoint $1/M$, leaving every point in $(0, 1/M]$ uncovered.
:::

:::::proof[Construction and Verification of the Open Cover]{proves="G1"}

::::step[Step 1: Define the Collection and Verify Openness]{cites="neighborhoods-limit-points-and-open-closed-sets,neighborhoods-open-and-infinite-limit-points"}
For each integer $n \ge 2$, define the segment
$$
\begin{aligned}
G_n &= \left(\frac{1}{n},\, 1\right) \\
    &= \left\{\, x \in \mathbb{R}^1 \;\middle|\; \frac{1}{n} < x < 1 \,\right\},
\end{aligned}
$$
and let $\mathcal{U} = \{\, G_n \mid n \in \mathbb{Z}^+,\ n \ge 2 \,\}$.

Each $G_n$ is open in $\mathbb{R}^1$. Indeed, for any $x \in G_n$, we have $\frac{1}{n} < x < 1$, so $r = \min\bigl(x - \frac{1}{n},\, 1 - x\bigr) > 0$, and every $y \in N_r(x) = (x - r, x + r)$ satisfies
$$
\frac{1}{n} \le x - r < y < x + r \le 1,
$$
whence $N_r(x) \subseteq G_n$. (Equivalently, $G_n = N_{r_n}(c_n)$ is itself an open neighborhood with center $c_n = \frac{1}{2}(1 + \frac{1}{n})$ and radius $r_n = \frac{1}{2}(1 - \frac{1}{n}) > 0$, which is open by Rudin Theorem 2.19 in [[neighborhoods-open-and-infinite-limit-points]].)
::::

::::step[Step 2: Verify That the Collection Covers (0, 1)]{cites="open-covers-and-compact-sets,archimedean-property-and-density-of-q"}
Let $x \in (0, 1)$ be arbitrary, so $0 < x < 1$. Because $x > 0$, by the Archimedean property of $\mathbb{R}$ (Rudin Theorem 1.20(a) in [[archimedean-property-and-density-of-q]]) there exists a positive integer $n \in \mathbb{Z}^+$ such that $n x > 1$, i.e., $\frac{1}{n} < x$. Since $x < 1$, this forces $\frac{1}{n} < 1$, so $n \ge 2$. Combining these inequalities gives
$$
\frac{1}{n} < x < 1,
$$
so $x \in G_n$. Hence
$$
(0, 1) \subseteq \bigcup_{n=2}^{\infty} G_n,
$$
proving that $\mathcal{U}$ is an open cover of $(0, 1)$ (in fact, $\bigcup_{n=2}^\infty G_n = (0, 1)$).
::::

::::step[Step 3: Prove That No Finite Subcollection Covers (0, 1)]{cites="open-covers-and-compact-sets,strategy-reexpressing-negations-and-contradiction" proves="G1"}
Let $\{G_{n_1}, G_{n_2}, \dots, G_{n_k}\}$ be an arbitrary finite subcollection of $\mathcal{U}$ ($k \ge 0$).
1. If $k = 0$, the union of the empty subcollection is $\varnothing$, which does not contain $\frac{1}{2} \in (0, 1)$.
2. If $k \ge 1$, put $M = \max\{n_1, n_2, \dots, n_k\}$. Since each $n_i \ge 2$, we have $M \ge 2$, and since $n_i \le M$ implies $\frac{1}{M} \le \frac{1}{n_i}$, every $G_{n_i}$ satisfies
   $$
   G_{n_i} = \left(\frac{1}{n_i},\, 1\right) \subseteq \left(\frac{1}{M},\, 1\right) = G_M.
   $$
   Therefore
   $$
   \bigcup_{i=1}^k G_{n_i} = \left(\frac{1}{M},\, 1\right).
   $$
   Now consider the point $x_0 = \frac{1}{2M}$. Because $M \ge 2$, we have $0 < \frac{1}{2M} < \frac{1}{M} < 1$. Thus $x_0 \in (0, 1)$, whereas $x_0 \notin (\frac{1}{M}, 1) = \bigcup_{i=1}^k G_{n_i}$.

Consequently, no finite subcollection of $\mathcal{U}$ covers $(0, 1)$. Hence $\mathcal{U}$ is an open cover of $(0, 1)$ with no finite subcover (and in particular, $(0, 1)$ is not compact). $\blacksquare$

:::warrant[Symmetric Variant Avoiding Asymmetric Endpoints]
One may equally well take $H_n = (\frac{1}{n}, 1 - \frac{1}{n})$ for $n = 3, 4, 5, \dots$. For any $x \in (0, 1)$, choosing $n \ge 3$ with $n > \max(1/x, 1/(1 - x))$ places $x \in H_n$, while any finite subcollection has union $(\frac{1}{M}, 1 - \frac{1}{M})$ for $M = \max\{n_1, \dots, n_k\}$, missing $x_0 = \frac{1}{2M} \in (0, 1)$.
:::
::::

:::::

::::::

:::pitfall[Common Pitfalls & Edge Cases]
1. **Using closed sets instead of open sets:** Taking $F_n = [1/n, 1 - 1/n]$ fails Definition 2.31 because $F_n$ is *closed*, not *open* in $\mathbb{R}^1$ (and likewise closed, not open, in $(0, 1)$). An open cover must consist of *open* sets.
2. **Choosing a collection that does not cover $(0, 1)$:** For instance, $\{(1/n, 1/2) \mid n \ge 3\}$ has no finite subcover of $(0, 1)$, not because of non-compactness, but because it fails to cover $[1/2, 1)$ in the first place. Always verify the full covering inclusion $(0, 1) \subseteq \bigcup_n G_n$.
3. **Starting at $n = 1$ with $G_1 = (1, 1)$:** While $(1, 1) = \varnothing$ is technically open, starting at $n \ge 2$ ensures every set in the cover is a genuine nonempty segment.
:::

:::remark[Big-Picture Insight & Connections]
This exercise gives the canonical direct proof that the bounded non-closed set $(0, 1) \subseteq \mathbb{R}^1$ is not compact, showing why the *closedness* hypothesis in the Heine–Borel theorem ([[theorem-heine-borel]]) cannot be dropped (see also [[pitfall-closed-bounded-not-compact]]).

Notice the exact mechanism: an open cover fails to admit a finite subcover precisely because it can "escape" toward the missing limit point $0 \notin (0, 1)$. By contrast, adding both endpoints to form $[0, 1]$ forces some $G_{\alpha_0}$ to contain $0$ and swallow an entire neighborhood $(-r, r)$, restoring compactness exactly as in [[rudin-ch2-ex-12]].
:::
