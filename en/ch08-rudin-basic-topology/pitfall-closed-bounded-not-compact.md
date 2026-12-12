---
uid: MK-ZPBSDM
kind: pitfall
subtype: misconception
slug: pitfall-closed-bounded-not-compact
status: canonical
schema_version: 2.0.0
lang: en
title_fa: ۲.۴۱ — دام بسته و کراندار بودن بدون فشردگی در فضاهای متری عمومی
title_en: 2.41 — Pitfall Closed and Bounded Does Not Imply Compact in General Metric Spaces
aliases:
  - Heine-Borel Pitfall
  - Closed and Bounded Not Compact
slogan_fa: قضیهٔ هاینه بورل ویژهٔ فضای اقلیدسی است و در فضای گسستهٔ نامتناهی یا اعداد گویا برقرار نیست
slogan_en: Heine-Borel is specific to R^k and fails in infinite discrete spaces or the rationals
msc_primary: '54D30'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: evaluate
bloom_knowledge: metacognitive
dok: 3
verification_tier: L0_schema
sources:
  - rudin-pma-3e#Sec2.41:p40
  - bergman-m104-qa#bqa-43:p40
  - steen-seebach-topology#Ex2-3:p41-42
  - steen-seebach-topology#Ex30:p59-60
  - steen-seebach-topology#Ex36-37:p64-65
  - steen-seebach-topology#Ex108:p128
  - steen-seebach-topology#Ex134:p151-152
authors:
  - human:arsalan-dalvand
created: '2026-12-03T23:03:31Z'
updated: '2026-12-06T11:00:00Z'
rel_requires:
  - theorem-heine-borel
  - open-covers-and-compact-sets
  - metric-spaces-and-standard-examples
tags:
  - heine-borel
  - compactness
  - counterexamples
  - metric-spaces
  - pitfalls
  - rudin
  - stage1-english
---

:::pitfall[Treating Closed and Bounded as Equivalent to Compact Everywhere]{#pitfall}
* **Common misconception:** Memorizing "compact $\iff$ closed and bounded" from [[theorem-heine-borel]] and applying it inside arbitrary metric spaces $(X, d)$.
* **Root cause:** In [[theorem-heine-borel]] (Rudin Theorem 2.41), "closed and bounded $\implies$ compact" encloses $E$ in a compact $k$-cell ([[theorem-k-cells-are-compact]]). That trick requires both completeness of $\mathbb{R}$ and finite dimensionality.
* **Rudin's Remark (after Theorem 2.41, p. 40):** In any metric space, compactness implies closed and bounded, and compactness remains equivalent to limit-point compactness; however, closed and bounded does **not** imply compact.
:::

**In plain terms:** "Closed and bounded implies compact" is a special gift of Euclidean space $\mathbb{R}^k$, not a universal law of distance. Leave $\mathbb{R}^k$—by creating boundary holes, turning on infinite dimensions, or capping distances with a bounded metric—and closed, bounded sets stop being compact.:sidenote[Bergman (bqa-43) stresses that Heine–Borel breaks even inside subsets of R viewed as their own metric space: any non-closed subset such as (0, 1) is closed in itself and bounded, yet fails compactness.]

---

## 1. Triad of Counterexamples (Bergman `bqa-43` & Steen–Seebach Zoo)

These three canonical failure modes from Bergman (`bqa-43`) and Steen–Seebach (*Counterexamples in Topology*) show every way "closed and bounded $\implies$ compact" breaks outside $\mathbb{R}^k$:

### 1. Discrete and Bounded-Metric Traps (Steen–Seebach `#2`, `#3`, `#134`)

Let $X$ be any infinite set—such as $\mathbb{N}$ (Steen–Seebach `#2`) or $\mathbb{R}_{\text{disc}}$ (`#3`)—with the discrete metric $d(x, y) = 1$ for $x \neq y$ and $d(x, x) = 0$ ([[metric-spaces-and-standard-examples]]), and set $E = X$:

* **Closed and bounded:** Every metric space is closed in itself, and $d(x, y) \le 1$ gives diameter $1$.
* **Not compact:** Each singleton $\{x\} = N_{1/2}(x)$ is open, so $\{\{x\} \mid x \in X\}$ is an open cover with no finite subcover.
* **Bounded-metric twist (`#134`):** Even without changing the topology of $\mathbb{R}$, the metric $\bar{d}(x, y) = \frac{|x - y|}{1 + |x - y|}$ or $\min(|x - y|, 1)$ gives $\operatorname{diam}(\mathbb{R}) \le 1$. Thus $E = \mathbb{R}$ is closed and bounded in $(\mathbb{R}, \bar{d})$, yet remains non-compact!:sidenote[In Steen–Seebach #134, replacing d by d/(1+d) preserves all open sets and completeness while making the entire real line bounded of diameter 1.]

### 2. Incomplete Subspaces: $\mathbb{Q}$ and $(0, 1)$ (Bergman `bqa-43` & Steen–Seebach `#30`)

* **In the rationals $X = \mathbb{Q}$ (Steen–Seebach `#30`):** Take $E = \{p \in \mathbb{Q} \mid 2 < p^2 < 3\}$. Every $p \in E$ satisfies $|p| < 2$ (bounded), and because $\pm\sqrt{2}, \pm\sqrt{3} \notin \mathbb{Q}$, $E = \{p \in \mathbb{Q} \mid 2 \le p^2 \le 3\}$ is closed in $\mathbb{Q}$. Yet the open cover $G_n = \{p \in \mathbb{Q} \mid 2 + 1/n < p^2 < 3 - 1/n\}$ ($n \ge 3$) has no finite subcover by density of $\mathbb{Q}$ ([[archimedean-property-and-density-of-q]]).
* **In any non-closed subspace like $X = (0, 1)$ (Bergman `bqa-43`):** View $(0, 1)$ as its own ambient metric space ($E = X = (0, 1)$). Then $E$ is closed in $X$ and bounded ($\operatorname{diam} = 1$), yet by [[intrinsic-nature-of-compactness]] (Rudin Theorem 2.33), $(0, 1)$ stays non-compact because $\{(1/n, 1)\}_{n \ge 2}$ has no finite subcover.

### 3. Infinite-Dimensional Spaces: $\ell^2$ and $C[0, 1]$ (Steen–Seebach `#36`, `#37`, `#108`)

* **Hilbert space $\ell^2$ (`#36`, homeomorphic to Fréchet space $\mathbb{R}^\omega$ `#37`):** Let $\mathbf{e}_n$ be the $n$-th standard basis sequence with $1$ in slot $n$ and $0$ elsewhere. Each $\mathbf{e}_n$ lies on the unit sphere ($\lVert \mathbf{e}_n \rVert_2 = 1$), yet $\lVert \mathbf{e}_m - \mathbf{e}_n \rVert_2 = \sqrt{2}$ for $m \neq n$. Thus $\{\mathbf{e}_n : n \in \mathbb{N}\}$—and hence the closed unit ball of $\ell^2$—is closed and bounded, yet has no limit point and is not compact.:sidenote[In finite dimensions R^k you cannot fit infinitely many mutually orthogonal unit vectors, whereas infinite-dimensional l^2 and continuous-function spaces hold infinitely many separated directions inside the unit ball.]
* **Function space $C[0, 1]$ (`#108`, sup norm $d_\infty$):** The closed unit ball $\{f \in C[0, 1] : \lVert f \rVert_\infty \le 1\}$ is closed and bounded. Yet the sequence $f_n(t) = t^n$ (or separated tent functions) has no uniformly convergent subsequence, so the closed unit ball is not compact.

---

## 2. Steen–Seebach & Bergman Comparison Table

| Space $X$ (Reference) | Subset $E$ | Closed in $X$? | Bounded? | Compact? | Root Cause of Failure |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Discrete $\mathbb{N}$ or $\mathbb{R}_{\text{disc}}$ (`#2`, `#3`) | $E = X$ | Yes | Yes ($d \le 1$) | No | Infinitely many disjoint open singletons $\{\{x\}\}$ |
| $(\mathbb{R}, d/(1+d))$ (`#134`) | $E = \mathbb{R}$ | Yes | Yes ($\bar{d} \le 1$) | No | Bounded metric shrinks distances without creating compactness |
| $(\mathbb{Q}, \lvert \cdot \rvert)$ (`#30`, `bqa-43`) | $\{p \in \mathbb{Q} : 2 < p^2 < 3\}$ | Yes | Yes ($\lvert p \rvert < 2$) | No | Incomplete space misses irrational endpoints $\pm\sqrt{2}, \pm\sqrt{3}$ |
| Subspace $X = (0, 1)$ (`bqa-43`) | $E = (0, 1)$ | Yes (in $X$) | Yes ($\lvert x - y \rvert < 1$) | No | Missing boundary points $0, 1$ keep intrinsic cover infinite |
| Hilbert $\ell^2$ / $\mathbb{R}^\omega$ (`#36`, `#37`) | $\{\mathbf{e}_n\}$ or closed unit ball | Yes | Yes ($\lVert \mathbf{e}_n \rVert_2 = 1$) | No | Infinite dimensions give $\lVert \mathbf{e}_m - \mathbf{e}_n \rVert_2 = \sqrt{2}$ |
| $C[0, 1]$ with $\lVert \cdot \rVert_\infty$ (`#108`) | Closed unit ball | Yes | Yes ($\lVert f \rVert_\infty \le 1$) | No | Infinite dimensions allow $f_n(t) = t^n$ with no limit point |

---

## 3. Exam Checklist and Quick Verification Checks

1. **Check the ambient space first:** Only invoke "closed and bounded $\implies$ compact" for subsets of $\mathbb{R}^k$ with the standard Euclidean metric ([[theorem-heine-borel]]).
2. **Remember the universal direction:** In *every* metric space $(X, d)$, **compact $\implies$ closed and bounded** always holds (via [[theorem-compact-sets-are-closed]] and a finite subcover of unit balls).:sidenote[The missing ingredient in general complete metric spaces like l^2 is total boundedness: a metric space is compact iff it is complete and totally bounded.]
3. **Spot the three traps instantly:** Non-closed subspaces viewed alone (`bqa-43`), incomplete spaces like $\mathbb{Q}$, and infinite-dimensional or bounded-metric spaces all break Heine–Borel.

:::quick-check[In an arbitrary metric space, is every closed and bounded subset necessarily compact?]{answer="false"}
False. Any infinite set with the discrete metric is closed and bounded (diameter $1$) yet fails to be compact because its open cover by singletons has no finite subcover.
:::

:::quick-check[In an arbitrary metric space, is every compact subset necessarily closed and bounded?]{answer="true"}
True. Every compact subset of a metric space is closed (Rudin Theorem 2.34) and bounded (extract a finite subcover from the open cover by balls of radius $1$ centered at each point).
:::

:::tip[30-Second Takeaway]
Heine–Borel works only in Euclidean space $\mathbb{R}^k$ with the standard metric. Outside $\mathbb{R}^k$, closed and bounded sets fail compactness in three ways: incomplete or non-closed spaces ($\mathbb{Q}$, $(0, 1)$), infinite-dimensional spheres ($\ell^2$, $C[0, 1]$), and bounded or discrete metrics ($\#2$, $\#3$, $\#134$).
:::
