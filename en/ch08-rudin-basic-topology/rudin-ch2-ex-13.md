---
uid: MK-EG6XYB
kind: problem
subtype: university_proof
slug: rudin-ch2-ex-13
status: canonical
schema_version: 2.0.0
lang: en
title_fa: تمرین ۲.۱۳ رودین — مجموعهٔ فشرده با نقاط حدی شمارای نامتناهی
title_en: "Rudin Ex. 2.13 — Compact Set with Countably Many Limit Points"
slogan_fa: افزودن خوشه‌های همگرا به هر نقطهٔ 2^{-m} در مجموعهٔ {0} U {2^{-m}} یک مجموعهٔ فشرده با شمارا بی‌نهایت نقطهٔ حدی می‌سازد
slogan_en: Attaching a sequence converging to each 2^{-m} inside {0} U {2^{-m}} yields a compact set whose limit points are precisely {0} U {2^{-m}}.
msc_primary: '54D30'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: create
bloom_knowledge: conceptual
dok: 3
sources:
  - rudin-pma-3e#Ch2.Ex13:p44
authors:
  - human:arsalan-dalvand
created: '2026-12-04T15:15:00Z'
updated: '2026-12-04T15:15:00Z'
rel_requires:
  - open-covers-and-compact-sets
  - neighborhoods-limit-points-and-open-closed-sets
  - rudin-countability-bridge
  - theorem-heine-borel
  - well-ordering-principle
rel_applies_theorem:
  - theorem-heine-borel
rel_uses_technique:
  - strategy-disjunction-and-proof-by-cases
  - strategy-proving-existential-goals
tags:
  - compactness
  - limit-point
  - countable-set
  - heine-borel
  - rudin
  - stage1-english
---

:::question[Exercise 2.13 — Compact Set Whose Limit Points Form a Countable Set]{#problem}
Construct :goal[a compact set $K$ of real numbers whose limit points form a countable set]{#G1}.
:::

:::hint[Hint 1: Framing & Setup]{#tier-1 tier=1 foldable}
Remember Rudin's convention in Definition 2.4 ([[rudin-countability-bridge]]): **countable** means *countably infinite* (equipotent to $\mathbb{Z}^+$), not finite! If you only use $\{0\} \cup \{1/n\}$, its set of limit points is $\{0\}$, which is finite. You need a second layer of sequences so that infinitely many points become limit points—and those limit points must also converge to a point in $K$ so that $K$ remains closed.
:::

:::hint[Hint 2: Key Idea & Tools]{#tier-2 tier=2 foldable}
Start with the compact set $\{0\} \cup \{2^{-m} \mid m \in \mathbb{Z}^+\}$ (analogous to [[rudin-ch2-ex-12]]). Around each $2^{-m}$, attach a sequence $a_{m, n} = 2^{-m} + 2^{-m-n}$ ($n \ge 2$) converging to $2^{-m}$ from the right without overlapping $2^{-(m-1)}$. Check that the intervals $I_m = [2^{-m}, \frac{5}{4}\cdot 2^{-m}]$ are pairwise disjoint!
:::

:::hint[Hint 3: Proof Skeleton]{#tier-3 tier=3 foldable}
1. Define $K = \{0\} \cup \{2^{-m} \mid m \in \mathbb{Z}^+\} \cup \{2^{-m} + 2^{-m-n} \mid m, n \in \mathbb{Z}^+,\ n \ge 2\}$ and verify $K \subseteq [0, 5/8]$ and the intervals $I_m = [2^{-m}, \frac{5}{4}\cdot 2^{-m}]$ satisfy $\max I_{m+1} < \min I_m$.
2. Prove $K' = L$, where $L = \{0\} \cup \{2^{-m} \mid m \in \mathbb{Z}^+\}$: show $L \subseteq K'$ directly, and show every $p \notin L$ has an isolating neighborhood $N_r(p)$ meeting $K$ in at most $\{p\}$.
3. Since $K' = L \subseteq K$ and $K \subseteq [0, 1]$, $K$ is closed and bounded, hence compact by [[theorem-heine-borel]] (or directly via open covers).
4. Exhibit a bijection $\mathbb{Z}^+ \to K'$ to confirm $K'$ is countably infinite.
:::

::::::solution[Complete Rigorous Solution]{#solution foldable}

:::tip[Key Insight]
A single convergent sequence only creates one limit point, so we attach a secondary convergent sequence around each term $2^{-m}$ of a primary sequence $2^{-m} \to 0$. Shrinking the secondary offsets to $2^{-m-n}$ keeps the clusters inside disjoint blocks $I_m$, preventing extra limit points while keeping $K$ closed and bounded.
:::

:::::proof[Construction and Complete Verification of K]{proves="G1"}

::::step[Step 1: Define K and Establish Its Block Geometry]{cites="archimedean-property-and-density-of-q,strategy-proving-existential-goals"}
Define the subset $K \subseteq \mathbb{R}^1$ by
$$
\begin{aligned}
K = \{0\} &\cup \left\{\, 2^{-m} \;\middle|\; m \in \mathbb{Z}^+ \,\right\} \\
          &\cup \left\{\, 2^{-m} + 2^{-m-n} \;\middle|\; m, n \in \mathbb{Z}^+,\ n \ge 2 \,\right\},
\end{aligned}
$$
and put
$$
L = \{0\} \cup \left\{\, 2^{-m} \;\middle|\; m \in \mathbb{Z}^+ \,\right\}.
$$
For each $m \in \mathbb{Z}^+$, define the closed interval $I_m = [2^{-m}, \frac{5}{4}\cdot 2^{-m}]$ and write $a_{m, n} = 2^{-m} + 2^{-m-n}$ for $n \ge 2$. Observe three structural facts:
1. **Confinement to $I_m$:** For every $m \ge 1$ and $n \ge 2$, since $2^{-m-n} \le 2^{-m-2} = \frac{1}{4}\cdot 2^{-m}$, we have
   $$
   2^{-m} < a_{m, n} \le 2^{-m} + 2^{-m-2} = \frac{5}{4}\cdot 2^{-m},
   $$
   so $\{2^{-m}\} \cup \{a_{m, n} \mid n \ge 2\} \subseteq I_m$.
2. **Strict separation of the blocks $I_m$:** For every $m \ge 1$,
   $$
   \max I_{m+1} = \frac{5}{4}\cdot 2^{-(m+1)} = \frac{5}{8}\cdot 2^{-m} < 2^{-m} = \min I_m.
   $$
   Hence the intervals $I_1, I_2, I_3, \dots$ are pairwise disjoint and descend strictly toward $0$.
3. **Boundedness:** Every $x \in K$ satisfies $0 \le x \le \max I_1 = \frac{5}{4}\cdot \frac{1}{2} = \frac{5}{8} < 1$, so $K \subseteq [0, 1]$.
::::

::::step[Step 2: Prove That K' = L]{cites="neighborhoods-limit-points-and-open-closed-sets,well-ordering-principle,archimedean-property-and-density-of-q,strategy-disjunction-and-proof-by-cases"}
We first record the elementary inequality $2^k > k$ for all $k \in \mathbb{Z}^+$ (by induction: $2^1 = 2 > 1$, and $2^k > k$ implies $2^{k+1} = 2\cdot 2^k > 2k \ge k + 1$).

**Inclusion $L \subseteq K'$:**
1. **$0 \in K'$:** Let $r > 0$ be arbitrary. By the Archimedean property ([[archimedean-property-and-density-of-q]]), choose $m \in \mathbb{Z}^+$ with $m > 1/r$. Then $2^m > m > 1/r$, so $0 < 2^{-m} < r$. Since $2^{-m} \in K$ and $2^{-m} \neq 0$, we have $2^{-m} \in N_r(0) \cap K$. Thus $0 \in K'$.
2. **$2^{-m} \in K'$ for each $m \in \mathbb{Z}^+$:** Let $r > 0$ be arbitrary. Choose an integer $n \ge 2$ with $n > 1/r$. Then $2^{m+n} > m + n > n > 1/r$, so $2^{-m-n} < r$. Hence $a_{m, n} = 2^{-m} + 2^{-m-n} \in K$ satisfies $a_{m, n} \neq 2^{-m}$ and $|a_{m, n} - 2^{-m}| = 2^{-m-n} < r$, placing $a_{m, n} \in N_r(2^{-m}) \cap K$. Thus $2^{-m} \in K'$.

**Inclusion $K' \subseteq L$:** Let $p \in \mathbb{R}^1 \setminus L$ be arbitrary. We show $p \notin K'$ by finding $r > 0$ such that $N_r(p) \cap K \subseteq \{p\}$:
1. **Case 1 ($p < 0$):** Take $r = -p > 0$. Since $K \subseteq [0, 5/8]$, we have $N_r(p) = (2p, 0)$ and $N_r(p) \cap K = \varnothing$.
2. **Case 2 ($p > 5/8$):** Take $r = p - 5/8 > 0$. Since $K \subseteq [0, 5/8]$, we have $N_r(p) \subseteq (5/8, \infty)$ and $N_r(p) \cap K = \varnothing$.
3. **Case 3 ($0 < p \le 5/8$ and $p \notin L$):** Choose $k \in \mathbb{Z}^+$ with $k > 1/p$, so $2^{-k} < k^{-1} < p$. By the [[well-ordering-principle]], the nonempty set $\{k \in \mathbb{Z}^+ \mid 2^{-k} < p\}$ has a least element $m \in \mathbb{Z}^+$.
   * If $m = 1$, then $2^{-1} < p \le 5/8 < 1 = 2^0$.
   * If $m \ge 2$, then minimality of $m$ gives $2^{-(m-1)} \ge p$, and since $p \notin L$, $p \neq 2^{-(m-1)}$, so $2^{-m} < p < 2^{-(m-1)}$.

   In both subcases, $2^{-m} < p < 2^{-(m-1)}$ and $p \le 5/8$. All points of $K \setminus I_m$ satisfy either $x \le \max I_{m+1} = \frac{5}{8}\cdot 2^{-m} < 2^{-m}$ (if $x = 0$ or $x \in I_j$ for $j > m$) or $x \ge 2^{-(m-1)}$ (if $m \ge 2$ and $x \in I_j$ for $j < m$).
   * **Subcase 3a ($p > \frac{5}{4}\cdot 2^{-m}$):** Since $p \le 5/8 = \frac{5}{4}\cdot 2^{-1}$, this forces $m \ge 2$. The open interval $(\frac{5}{4}\cdot 2^{-m}, 2^{-(m-1)})$ contains $p$ and is disjoint from $I_m$ as well as from $K \setminus I_m$. Setting $r = \min(p - \frac{5}{4}\cdot 2^{-m},\, 2^{-(m-1)} - p) > 0$ gives $N_r(p) \cap K = \varnothing$.
   * **Subcase 3b ($2^{-m} < p \le \frac{5}{4}\cdot 2^{-m}$):** Here $p - 2^{-m} > 0$, so by the Archimedean property the set $\{n \in \mathbb{Z} \mid n \ge 2 \text{ and } 2^{-m-n} < p - 2^{-m}\}$ is nonempty; let $n_0$ be its least element. Since $2^{-m-2} = \frac{5}{4}\cdot 2^{-m} - 2^{-m} \ge p - 2^{-m}$, the integer $n = 2$ does not belong to this set, so $n_0 \ge 3$. By minimality of $n_0$, we have
     $$
     a_{m, n_0} = 2^{-m} + 2^{-m-n_0} < p \le 2^{-m} + 2^{-m-(n_0 - 1)} = a_{m, n_0 - 1}.
     $$
     Inside $I_m$, $a_{m, n}$ is strictly decreasing in $n$, so $(a_{m, n_0}, a_{m, n_0 - 1}) \cap K = \varnothing$.
     * If $p < a_{m, n_0 - 1}$, put $r = \min(p - a_{m, n_0},\, a_{m, n_0 - 1} - p) > 0$; then $N_r(p) \cap K = \varnothing$.
     * If $p = a_{m, n_0 - 1}$ and $n_0 \ge 4$, put $r = \min(p - a_{m, n_0},\, a_{m, n_0 - 2} - p) > 0$; then $N_r(p) \cap K = \{p\}$.
     * If $p = a_{m, n_0 - 1}$ and $n_0 = 3$ (so $p = a_{m, 2} = \frac{5}{4}\cdot 2^{-m}$), put $r = \min(p - a_{m, 3},\, 2^{-(m-1)} - p) > 0$; then $N_r(p) \cap K = \{p\}$.

In every case $N_r(p) \cap K$ contains no point distinct from $p$, so $p \notin K'$. Therefore $K' = L$.
::::

::::step[Step 3: Prove That K Is Compact]{cites="theorem-heine-borel,neighborhoods-limit-points-and-open-closed-sets"}
By Step 2, $K' = L \subseteq K$, so every limit point of $K$ belongs to $K$; thus $K$ is closed (Definition 2.18(d) in [[neighborhoods-limit-points-and-open-closed-sets]]). By Step 1, $K \subseteq [0, 1]$, so $K$ is bounded. By the Heine–Borel theorem ([[theorem-heine-borel]], Rudin Theorem 2.41), every closed and bounded subset of $\mathbb{R}^1$ is compact; hence $K$ is compact.

:::warrant[Direct Open-Cover Proof of Compactness of K (Without Heine–Borel)]
Let $\{G_\alpha\}$ be any open cover of $K$. Pick $\alpha_0$ with $0 \in G_{\alpha_0}$ and $r > 0$ with $(-r, r) \subseteq G_{\alpha_0}$. Choose $M \in \mathbb{Z}^+$ so that $\frac{5}{4}\cdot 2^{-M} < r$; then $I_m \subseteq (0, r) \subseteq G_{\alpha_0}$ for all $m \ge M$. For each $m \in \{1, \dots, M - 1\}$, the block $K \cap I_m = \{2^{-m}\} \cup \{a_{m, n} \mid n \ge 2\}$ is compact by the exact same one-neighborhood-plus-finite-tail argument as [[rudin-ch2-ex-12]], so each of the finitely many sets $K \cap I_1, \dots, K \cap I_{M-1}$ is covered by finitely many sets from $\{G_\alpha\}$. Their union together with $G_{\alpha_0}$ gives a finite subcover of $K$.
:::
::::

::::step[Step 4: Prove That K' Is Countably Infinite]{cites="rudin-countability-bridge" proves="G1"}
Define $f : \mathbb{Z}^+ \to K'$ by
$$
f(1) = 0, \qquad f(k) = 2^{-(k - 1)} \quad (k = 2, 3, 4, \dots).
$$
Then $f$ is surjective onto $K' = \{0\} \cup \{2^{-m} \mid m \in \mathbb{Z}^+\}$. Moreover, $f$ is injective because $f(k) > 0 = f(1)$ for all $k \ge 2$ and $k \mapsto 2^{-(k - 1)}$ is strictly decreasing on $\{2, 3, 4, \dots\}$. Hence $K' \sim \mathbb{Z}^+$, so $K'$ is countable (countably infinite) in the sense of Rudin Definition 2.4 ([[rudin-countability-bridge]]). $\blacksquare$
::::

:::::

::::::

:::pitfall[Common Pitfalls & Edge Cases]
1. **Constructing a set with only finitely many limit points:** In Rudin's terminology ([[rudin-countability-bridge]]), "countable" strictly excludes finite sets. Thus $K = \{0\} \cup \{1/n\}$ (which has $K' = \{0\}$) or $K = [0, 1]$ (which has $K' = [0, 1]$, uncountable) both fail the requirement.
2. **Allowing the secondary sequences to collide or spill out of $[0, 1]$:** If one sets $a_{m, n} = \frac{1}{m} + \frac{1}{n}$ without shrinking the step size, the points overlap and create extra limit points! Shrinking the perturbation to $2^{-m-n}$ ($n \ge 2$) confines each cluster to $I_m = [2^{-m}, \frac{5}{4}\cdot 2^{-m}]$, making the clusters pairwise disjoint.
3. **Forgetting to include $0$ in $K$:** If $0$ is omitted from $K$, then $0$ is still a limit point of $K$ (since $2^{-m} \to 0$), so $K$ fails to be closed and therefore fails to be compact.
:::

:::remark[Big-Picture Insight & Connections]
This construction realizes the Cantor–Bendixson rank $2$ set in $\mathbb{R}^1$: $K' = \{0\} \cup \{2^{-m} \mid m \in \mathbb{Z}^+\}$ is countable and has one limit point of its own, namely $K'' = (K')' = \{0\}$, while $K''' = \varnothing$. More generally, countable compact subsets of $\mathbb{R}$ can be built for any countable ordinal rank $\alpha$, and by Exercise 2.28 every countable closed subset of $\mathbb{R}$ has isolated points and can never be perfect (confirming [[theorem-uncountability-of-perfect-sets]]).
:::
