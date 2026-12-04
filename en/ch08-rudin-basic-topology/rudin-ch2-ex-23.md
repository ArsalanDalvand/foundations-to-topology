---
uid: MK-BG8PPB
kind: problem
subtype: university_proof
slug: rudin-ch2-ex-23
status: canonical
schema_version: 2.0.0
lang: en
title_fa: تمرین ۲.۲۳ رودین — پایهٔ شمارای هر فضای متری جدایی‌پذیر
title_en: Rudin Ex. 2.23 — Countable Base of a Separable Metric Space
aliases: []
slogan_fa: ساخت پایهٔ شمارا برای هر فضای متری جدایی‌پذیر با گوی‌های باز به شعاع گویا و مرکز در زیرمجموعهٔ شمارای چگال
slogan_en: Every separable metric space has a countable base consisting of rational-radius balls centered in a countable dense subset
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
  - rudin-pma-3e#Ex2.23:p45
authors:
  - human:arsalan-dalvand
created: '2026-12-04T15:20:00Z'
updated: '2026-12-04T15:20:00Z'
rel_requires:
  - metric-spaces-and-standard-examples
  - neighborhoods-limit-points-and-open-closed-sets
  - neighborhoods-open-and-infinite-limit-points
  - countable-union-and-countability-of-q
  - archimedean-property-and-density-of-q
rel_applies_theorem:
  - neighborhoods-open-and-infinite-limit-points
  - countable-union-and-countability-of-q
  - archimedean-property-and-density-of-q
rel_uses_technique:
  - strategy-proving-universal-goals
  - strategy-proving-existential-goals
tags:
  - separable-space
  - countable-base
  - metric-spaces
  - open-ball
  - rudin-ch2
  - stage1-english
---

:::question[Exercise 2.23 — Countable Base of a Separable Metric Space]{#problem}
A collection $\{V_\alpha\}$ of open subsets of $X$ is said to be a *base* for $X$ if the following is true: For every $x \in X$ and every open set $G \subseteq X$ such that $x \in G$, we have $x \in V_\alpha \subseteq G$ for some $\alpha$. In other words, every open set in $X$ is the union of a subcollection of $\{V_\alpha\}$.

Prove that every separable metric space has a countable base.

*Hint:* Take all neighborhoods with rational radius and center in some countable dense subset of $X$.
:::

:::hint[Hint 1: Framing & Setup]{#tier-1 tier=1 foldable}
Let $D$ be a countable dense subset of $(X, d)$, and let $\mathbb{Q}_+ = \{r \in \mathbb{Q} : r > 0\}$. Consider the collection $\mathcal{B} = \{N_r(p) : p \in D,\; r \in \mathbb{Q}_+\}$. You must verify three things: every member of $\mathcal{B}$ is open, $\mathcal{B}$ is countable, and $\mathcal{B}$ satisfies the base condition for any $x \in G$ with $G$ open.
:::

:::hint[Hint 2: Key Idea & Tools]{#tier-2 tier=2 foldable}
If $x \in G$ and $G$ is open, there exists $\varepsilon > 0$ with $N_\varepsilon(x) \subseteq G$. Choose a rational radius $r \in \mathbb{Q}_+$ with $r < \varepsilon / 2$, and then use the density of $D$ to pick $p \in D \cap N_r(x)$. By the triangle inequality, $x \in N_r(p) \subseteq N_\varepsilon(x) \subseteq G$.
:::

:::hint[Hint 3: Proof Skeleton]{#tier-3 tier=3 foldable}
1. Verify each $N_r(p) \in \mathcal{B}$ is open by Rudin Theorem 2.19 ([[neighborhoods-open-and-infinite-limit-points]]).
2. Show $\mathcal{B} = \bigcup_{p \in D} \{N_r(p) : r \in \mathbb{Q}_+\}$ is at most countable by Rudin Theorem 2.12 Corollary (and strictly countably infinite whenever $X$ is infinite).
3. Given $x \in G$ ($G$ open), pick $\varepsilon > 0$ with $N_\varepsilon(x) \subseteq G$, choose $r \in \mathbb{Q} \cap (0, \varepsilon/2)$, find $p \in D \cap N_r(x)$, and prove $x \in N_r(p) \subseteq N_\varepsilon(x) \subseteq G$ via the triangle inequality.
4. Also confirm the equivalence between the pointwise base property and "every open set is a union of a subcollection of $\{V_\alpha\}$."
:::

::::::solution[Complete Rigorous Solution]{#solution foldable}

:::::proof[Construction and Verification of a Countable Base for a Separable Metric Space]{#proof-ex23}

::::step[Step 1: Define the Candidate Collection $\mathcal{B}$ and Check Openness]{#step-1 cites="metric-spaces-and-standard-examples,neighborhoods-open-and-infinite-limit-points"}
Let $(X, d)$ be a separable metric space. By definition, $X$ contains a countable dense subset $D \subseteq X$. (Here, as in Exercises 2.22–2.25, "countable" allows finite spaces under the "at most countable" convention: if $X = \emptyset$, then $\mathcal{B} = \emptyset$ is vacuously an at most countable base; if $X$ is finite and nonempty, $D = X$ is finite and any collection of subsets of $X$ is finite. Below we treat general nonempty $X$ uniformly and also verify countably infinite cardinality whenever $X$ is infinite.)

Let $\mathbb{Q}_+ = \{ r \in \mathbb{Q} : r > 0 \}$ be the set of positive rational numbers, and define

$$
\mathcal{B} = \{ N_r(p) : p \in D,\; r \in \mathbb{Q}_+ \},
$$

where $N_r(p) = \{ y \in X : d(p, y) < r \}$. By [[neighborhoods-open-and-infinite-limit-points|Rudin Theorem 2.19]], every neighborhood $N_r(p)$ in $X$ is an open subset of $X$.
::::

::::step[Step 2: $\mathcal{B}$ Is Countable]{#step-2 uses="step-1" cites="countable-union-and-countability-of-q,countable-sets-and-infinite-subsets,rudin-countability-bridge"}
Because $\mathbb{Q}$ is countable ([[countable-union-and-countability-of-q|Rudin Theorem 2.13 Corollary]]) and $\mathbb{Q}_+ \subseteq \mathbb{Q}$ is infinite, $\mathbb{Q}_+$ is countable ([[countable-sets-and-infinite-subsets|Rudin Theorem 2.8]]). For each $p \in D$, the map $r \mapsto N_r(p)$ sends $\mathbb{Q}_+$ onto $\mathcal{B}_p = \{ N_r(p) : r \in \mathbb{Q}_+ \}$, so $\mathcal{B}_p$ is at most countable. Since $D$ is at most countable and

$$
\mathcal{B} = \bigcup_{p \in D} \mathcal{B}_p,
$$

Rudin Theorem 2.12 Corollary ([[countable-union-and-countability-of-q]]) implies that $\mathcal{B}$ is at most countable. (Alternatively, if $D = \{p_n\}$ and $\mathbb{Q}_+ = \{r_m\}$, $\mathcal{B}$ is the range of the indexed family $\{N_{r_m}(p_n)\}_{m, n \in \mathbb{N}}$.)

Moreover, if $X$ is infinite, then $\mathcal{B}$ is genuinely countably infinite in the sense of Rudin Definition 2.4: for every integer $N \ge 1$, pick $N$ distinct points $x_1, \dots, x_N \in X$ and set $\delta = \min_{1 \le i < j \le N} d(x_i, x_j) > 0$. Choosing $r \in \mathbb{Q}_+$ with $r < \delta / 4$ and $p_i \in D \cap N_r(x_i)$ for each $i$, we have $x_i \in N_r(p_i) \subseteq N_{\delta/2}(x_i)$ by the triangle inequality, so $N_r(p_1), \dots, N_r(p_N)$ are $N$ pairwise disjoint nonempty members of $\mathcal{B}$. Since $N$ is arbitrary, $\mathcal{B}$ is infinite, hence countably infinite.
::::

::::step[Step 3: Verify the Base Property]{#step-3 uses="step-1" cites="neighborhoods-limit-points-and-open-closed-sets,archimedean-property-and-density-of-q"}
Let $x \in X$ and let $G \subseteq X$ be an open set such that $x \in G$. Because $G$ is open, $x$ is an interior point of $G$ ([[neighborhoods-limit-points-and-open-closed-sets|Rudin Definition 2.18(e)–(f)]]), so there exists a radius $\varepsilon > 0$ such that

$$
N_\varepsilon(x) \subseteq G.
$$

Since $0 < \varepsilon / 2$, by the density of $\mathbb{Q}$ in $\mathbb{R}$ ([[archimedean-property-and-density-of-q|Rudin Theorem 1.20(b)]]) there exists a rational number $r \in \mathbb{Q}$ such that

$$
0 < r < \frac{\varepsilon}{2}.
$$

In particular, $r \in \mathbb{Q}_+$. Next, because $D$ is dense in $X$, $x$ is either a point of $D$ or a limit point of $D$. In either case, the neighborhood $N_r(x)$ contains a point $p \in D$ (if $x \in D$, take $p = x$; if $x \in D'$, $N_r(x)$ contains $p \in D$ with $p \neq x$).

Since $d(p, x) = d(x, p) < r$, we have $x \in N_r(p)$. To show $N_r(p) \subseteq N_\varepsilon(x)$, let $y \in N_r(p)$ be arbitrary. Then $d(y, p) < r$, so by the triangle inequality,

$$
d(y, x) \le d(y, p) + d(p, x) < r + r = 2r < \varepsilon.
$$

Thus $y \in N_\varepsilon(x) \subseteq G$. Since $y \in N_r(p)$ was arbitrary, we conclude that

$$
x \in N_r(p) \subseteq N_\varepsilon(x) \subseteq G,
$$

with $N_r(p) \in \mathcal{B}$. Hence $\mathcal{B}$ is a countable base for $X$.
::::

::::step[Step 4: Equivalence with the Union Formulation]{#step-4 uses="step-3"}
For completeness, we verify Rudin's remark ("In other words, every open set in $X$ is the union of a subcollection of $\{V_\alpha\}$"):
* If $\{V_\alpha\}$ satisfies the base condition and $G \subseteq X$ is open, then for each $x \in G$ there exists $\alpha(x)$ with $x \in V_{\alpha(x)} \subseteq G$. Taking the union over all $x \in G$ gives $G \subseteq \bigcup_{x \in G} V_{\alpha(x)} \subseteq G$, so $G = \bigcup_{x \in G} V_{\alpha(x)}$ (where if $G = \emptyset$, the empty union equals $\emptyset$).
* Conversely, if every open set $G \subseteq X$ is a union of a subcollection of $\{V_\alpha\}$ and $x \in G$, then $x$ lies in at least one $V_\alpha$ from that subcollection, so $x \in V_\alpha \subseteq G$.
::::

:::::

::::::

:::pitfall[Common Pitfalls & Edge Cases]
1. **Choosing $r < \varepsilon$ instead of $r < \varepsilon / 2$:** If you only choose $r < \varepsilon$ and pick $p \in D \cap N_r(x)$, the triangle inequality gives $d(y, x) < 2r$, which can be as large as $2\varepsilon$ and escape $N_\varepsilon(x) \subseteq G$. Halving the radius ($0 < r < \varepsilon / 2$) keeps $2r < \varepsilon$.
2. **Picking a base ball centered at $x$ directly:** The point $x \in X$ need not belong to the countable dense subset $D$, so $N_r(x)$ is generally *not* in $\mathcal{B}$! You must shift the center from $x$ to a nearby point $p \in D \cap N_r(x)$ while keeping $x \in N_r(p)$.
3. **Rudin's strict "countable" vs. "at most countable" on finite spaces:** Under Rudin Definition 2.4, "countable" means countably infinite ([[rudin-countability-bridge]]). For any finite metric space $X$, $\mathcal{P}(X)$ is finite, so no collection of subsets of $X$ can be countably infinite; hence in Exercises 2.22–2.25, "countable" includes finite spaces ("at most countable"), whereas for every infinite separable metric space $\mathcal{B}$ is genuinely countably infinite.
:::

:::remark[Big-Picture Insight & Connections]
In general topology, having a countable base (second-countability) is strictly stronger than having a countable dense subset (separability). Exercise 2.23 shows that **within the class of metric spaces, separability implies second-countability** (and the converse holds in every topological space by picking one point from each nonempty basic open set; see [[rudin-ch2-ex-25]]). This theorem is the gateway to the Lindelöf property (every open cover of a separable metric space has a countable subcover), used immediately in Exercise 2.26.
:::
