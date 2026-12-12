---
uid: MK-KCR5YZ
kind: proof
subtype: rigorous
slug: proof-heine-borel
status: canonical
schema_version: 2.0.0
lang: en
title_fa: ۲.۴۱ — برهان قضیهٔ هاینه بورل
title_en: 2.41 — Proof of the Heine-Borel Theorem
aliases:
  - Proof of Rudin Theorem 2.41
slogan_fa: اثبات چرخهٔ هم‌ارزی سه شرط در فضای اقلیدسی با تکیه بر فشردگی k-سلول‌ها و زیرمجموعه‌های بسته
slogan_en: Proving the equivalence cycle (a) => (b) => (c) => (a) using k-cell compactness and closed subsets
msc_primary: '54D30'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: analyze
bloom_knowledge: procedural
dok: 3
verification_tier: L0_schema
proof_methods:
  - direct
  - contradiction
  - topological
is_constructive: false
sources:
  - rudin-pma-3e#Sec2.41:p40
  - silvia-companion-1999#Sec3.3.4:p109-111
  - cummings-real-analysis#Sec5.4:p147-150
  - su-real-analysis-lectures#Lec13
authors:
  - human:arsalan-dalvand
created: '2026-12-03T23:03:31Z'
updated: '2026-12-06T11:00:00Z'
rel_proves:
  - theorem-heine-borel
rel_requires:
  - theorem-heine-borel
  - theorem-k-cells-are-compact
  - closed-subsets-of-compact-sets
  - infinite-subsets-of-compact-sets
  - neighborhoods-open-and-infinite-limit-points
tags:
  - heine-borel
  - compactness
  - equivalence-cycle
  - rudin
  - stage1-english
---

:::abstract[Proof Roadmap and Motivation]
* **Primary strategy:** Three-step cyclic implication $(a) \implies (b) \implies (c) \implies (a)$ (Rudin Theorem 2.41, p. 40).
* **Three-line roadmap:** Enclose closed bounded $E \subseteq \mathbb{R}^k$ in a compact $k$-cell for $(a) \implies (b)$ $\leftarrow$ apply Theorem 2.37 for $(b) \implies (c)$ $\leftarrow$ prove $(c) \implies (a)$ by contrapositive using an infinite set $S \subseteq E$.
* **Motivation:** Unboundedness lets points escape to infinity ($|\mathbf{x}_n| > n$), whereas non-closedness lets points approach a missing limit $\mathbf{x}_0 \notin E$; either failure breaks (c).
:::

**In plain terms:** To show three properties are equivalent, prove a three-link loop. First tuck $E$ inside a giant closed box $[-M, M]^k$ to inherit compactness. Next pass from compactness to limit points, then show escaping or missing boundary points breaks limit-point compactness.:sidenote[A three-step cycle beats proving six separate implications, though Silvia also charts a direct path showing compact implies bounded without routing through (c).]

---

:::remark[Scratchwork: Why the \pm M Box Enclosure I \supseteq E Works]{foldable}
Why does Rudin switch from a round Euclidean bound $|\mathbf{x}| \le M$ to a square $k$-cell $[-M, M]^k$ instead of bisecting a ball?

1. **Bounding every coordinate by the norm:** For any $\mathbf{x} = (x_1, \dots, x_k) \in E$ with $|\mathbf{x}| \le M$, each coordinate satisfies
   $$
   |x_j| = \sqrt{x_j^2} \le \left(\sum_{i=1}^k x_i^2\right)^{1/2} = |\mathbf{x}| \le M,
   $$
   so $-M \le x_j \le M$ for every $1 \le j \le k$.
2. **The $2$-cell / $k$-cell framing:** In $\mathbb{R}^2$, any set inside the disk of radius $M$ fits cleanly inside the square $2$-cell $I = [-M, M] \times [-M, M]$. In general, $E \subseteq I = [-M, M]^k$.
3. **Why rectangular boxes beat balls:** We already proved that $k$-cells are compact (Theorem 2.40). Since $E$ is closed in $\mathbb{R}^k$ and $E \subseteq I$, $E$ is a closed subset of the compact container $I$—so Theorem 2.35 makes $E$ compact in two lines.
:::

---

## 1. Interactive Formal Proof (Rudin Theorem 2.41, p. 40)

:::::proof[Equivalence Cycle Proof of the Heine-Borel Theorem]

::::step[[Box Enclosure] Step 1: Prove Closed and Bounded Implies Compact]{uses="H1" cites="theorem-k-cells-are-compact,closed-subsets-of-compact-sets"}
Suppose $E \subseteq \mathbb{R}^k$ ($H1$) satisfies (a), so $E$ is closed and bounded. Since $E$ is bounded, there exists $M > 0$ such that $|\mathbf{x}| \le M$ for all $\mathbf{x} \in E$, placing $E \subseteq I$ inside the $k$-cell $I = [-M, M]^k$.:sidenote[If E is bounded in Rudin's metric sense (contained in some ball N_R(p)), the triangle inequality gives |x| <= |p| + R = M for every x in E.]

By [[theorem-k-cells-are-compact]] (Rudin Theorem 2.40), $I$ is compact. Because $E$ is closed in $\mathbb{R}^k$ and contained in $I$, $E$ is closed in $I$, so [[closed-subsets-of-compact-sets]] (Rudin Theorem 2.35) proves $E$ is compact. Thus $(a) \implies (b)$.
::::

::::step[[Transfer] Step 2: Prove Compact Implies Limit-Point Compact]{uses="H1" cites="infinite-subsets-of-compact-sets"}
Suppose $E \subseteq \mathbb{R}^k$ ($H1$) satisfies (b), meaning $E$ is compact. By [[infinite-subsets-of-compact-sets]] (Rudin Theorem 2.37), every infinite subset of $E$ has a limit point in $E$. Thus $(b) \implies (c)$.
::::

::::step[[Contrapositive Trap] Step 3: Prove Condition c Implies Bounded]{uses="H1"}
We argue by contrapositive: suppose $E \subseteq \mathbb{R}^k$ ($H1$) is unbounded. For each integer $n \ge 1$, $E$ contains a point $\mathbf{x}_n$ satisfying

$$
|\mathbf{x}_n| > n \qquad (n = 1, 2, 3, \dots).
$$

Let $S$ be the set of these points $\mathbf{x}_n$. Then $S$ is infinite and has no limit point in $\mathbb{R}^k$: any ball $N_1(\mathbf{y})$ contains only points with $|\mathbf{x}| < |\mathbf{y}| + 1$, hence at most finitely many $\mathbf{x}_n$. Thus $S$ has no limit point in $E$, so $(c)$ forces $E$ to be bounded.
::::

::::step[[Close Cycle] Step 4: Prove Condition c Implies Closed and Finish]{uses="H1" cites="neighborhoods-open-and-infinite-limit-points" proves="G"}
Suppose $E \subseteq \mathbb{R}^k$ ($H1$) is not closed. Then some point $\mathbf{x}_0 \in \mathbb{R}^k$ is a limit point of $E$ with $\mathbf{x}_0 \notin E$. For each $n \ge 1$, pick $\mathbf{x}_n \in E$ such that $|\mathbf{x}_n - \mathbf{x}_0| < 1/n$.

Let $S$ be the set of these points $\mathbf{x}_n$. Then $S$ is infinite (otherwise $|\mathbf{x}_n - \mathbf{x}_0|$ would equal a positive constant for infinitely many $n$), and $\mathbf{x}_0$ is a limit point of $S$. Moreover, $S$ has no other limit point in $\mathbb{R}^k$: for any $\mathbf{y} \neq \mathbf{x}_0$,

$$
\begin{aligned}
|\mathbf{x}_n - \mathbf{y}| &\ge |\mathbf{x}_0 - \mathbf{y}| - |\mathbf{x}_n - \mathbf{x}_0| \\
&\ge |\mathbf{x}_0 - \mathbf{y}| - \frac{1}{n} \ge \frac{1}{2}|\mathbf{x}_0 - \mathbf{y}|
\end{aligned}
$$

for all sufficiently large $n$. By [[neighborhoods-open-and-infinite-limit-points]] (Rudin Theorem 2.20), $\mathbf{y}$ is not a limit point of $S$. Since $\mathbf{x}_0 \notin E$, $S$ has no limit point in $E$. Thus $(c)$ forces $E$ to be closed, completing $(c) \implies (a)$ and establishing ($G$). $\blacksquare$

:::warrant[Why must the set S in Step 4 be infinite?]
Because $\mathbf{x}_0 \notin E$, every $\mathbf{x}_n \in E$ satisfies $|\mathbf{x}_n - \mathbf{x}_0| > 0$. If $S$ were finite, $r = \min_{\mathbf{x} \in S} |\mathbf{x} - \mathbf{x}_0|$ would be strictly positive, making $|\mathbf{x}_n - \mathbf{x}_0| < 1/n$ impossible once $1/n < r$.
:::
::::

::::step[Distractor: Claim Closed and Bounded Implies Compact in Any Metric Space]{distractor reason="Step 1 uses the fact that every bounded subset of R^k lies inside a compact k-cell; general metric spaces lack compact k-cells."}
Since every closed subset of a bounded metric space is compact, Step 1 holds verbatim in any metric space $(X, d)$ without using $\mathbb{R}^k$.
::::

:::::

---

* **Nature of proof:** Non-constructive equivalence cycle combining compactness transfer ($(a) \implies (b) \implies (c)$) with contrapositive sequence constructions ($(c) \implies (a)$).

---

## 2. Alternative Direct Proof & Interactive Completion Drill (Silvia Sec. 3.3.4)

While Rudin proves Heine–Borel via the cycle $(a) \implies (b) \implies (c) \implies (a)$, Silvia splits the equivalence into two theorems: $(a) \iff (b)$ (**Theorem 3.3.51**) and $(b) \iff (c)$ (**Theorem 3.3.52**).:sidenote[Silvia's direct proof of "compact implies bounded" works in any metric space via Rudin Theorem 2.37, giving an alternative to covering K by unit balls.]

:::remark[Silvia's Direct Proof of Compact Implies Bounded (Thm 3.3.51–3.3.52)]
Assume $A \subseteq \mathbb{R}^k$ is compact (so $A$ is closed by Rudin Theorem 2.34). To show $A$ is bounded directly from Rudin Theorem 2.37 without routing through $(c) \implies (a)$ first, suppose for contradiction that $A$ is unbounded. Pick $p_1 \in A$, and recursively for each $m \ge 2$ choose $p_m \in A$ distinct from $p_1, \dots, p_{m-1}$ satisfying
$$
d(p_1, p_m) > m + 1.
$$
Then $S = \{p_m : m \in \mathbb{N}\}$ is an infinite subset of the compact set $A$, so by Theorem 2.37, $S$ must have a limit point $q \in A$. By Theorem 2.20, the neighborhood $N_1(q)$ contains infinitely many points of $S$, so we may pick $p_{m_t} \in S$ with $m_t > d(q, p_1)$ and $d(p_{m_t}, q) < 1/(t+1) \le 1$. The triangle inequality gives
$$
d(p_1, p_{m_t}) \le d(p_1, q) + d(q, p_{m_t}) < d(p_1, q) + 1 < m_t + 1,
$$
contradicting $d(p_1, p_{m_t}) > m_t + 1$. Thus $A$ is bounded.
:::

:::question[Guided Completion Drill: Heine–Borel Cycle and Excursion 3.3.53]{foldable}
Complete the five blanks connecting Rudin's cycle and Silvia Excursion 3.3.53:

1. **$(a) \implies (b)$:** Bounding $E \subseteq \mathbb{R}^k$ inside $[-M, M]^k$ makes $E$ compact because it is a :cloze[closed subset of a compact $k$-cell]{hint="apply Rudin Theorems 2.40 and 2.35"}.
2. **$(b) \implies (c)$:** If $E$ is compact, Theorem 2.37 guarantees that every infinite subset of $E$ has a :cloze[limit point in $E$]{hint="Rudin Theorem 2.37"}.
3. **Excursion 3.3.53 ($(c) \implies$ closed):** For a limit point $w$ of $A$, choosing $x_n \in N_{1/n}(w) \setminus \{w\}$ in $A$ forms an infinite subset $S = \{x_n : n \in \mathbb{N}\}$ whose unique limit point is :cloze[$w \in A$]{hint="hypothesis (c) places the limit point inside A"}.
4. **Excursion 3.3.53 ($(c) \implies$ bounded):** If $A$ is unbounded, picking $y_n \in A$ with $\lvert y_n \rvert > n$ yields an infinite subset $S \subseteq A$ with :cloze[$S' \cap A = \emptyset$]{hint="S has no limit point in A"}.
5. **Contrapositive conclusion:** Negating the unbounded implication shows that $(\forall S \subseteq A\text{ infinite})(S' \cap A \neq \emptyset)$ implies :cloze[$A$ is bounded]{hint="completes (c) implies (a)"}.
:::

:::tip[30-Second Takeaway]
The proof of Heine–Borel turns on one geometric framing trick: $|\mathbf{x}| \le M$ traps $E$ inside the compact $k$-cell $[-M, M]^k$, turning closed and bounded into compact via Theorem 2.35. The remaining links show that any unbounded or non-closed set spawns an infinite sequence $S \subseteq E$ whose limit points escape $E$.
:::
