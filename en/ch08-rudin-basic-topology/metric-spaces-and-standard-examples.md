---
uid: MK-AS59GX
kind: concept
subtype: structure
slug: metric-spaces-and-standard-examples
status: canonical
schema_version: 2.0.0
lang: en
title_fa: ۲.۱۵–۲.۱۷ — فضای متری و مثال‌های استاندارد
title_en: 2.15–2.17 — Metric Spaces and Standard Examples
aliases: []
slogan_fa: تعریف تابع فاصله، اصول نامنفی بودن، تقارن و نامساوی مثلثی همراه با متریک‌های اقلیدسی، گسسته و lp
slogan_en: Definition of metric space axioms with Euclidean, discrete, and lp metric examples
msc_primary: '54E35'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: understand
bloom_knowledge: conceptual
dok: 2
sources:
  - rudin-pma-3e#Sec2.15-2.17:p30-31
  - silvia-companion-1999#Sec3.2:p77-81
  - bergman-m104-qa#bqa-30,32:p32-33
  - steen-seebach-topology#Ex1-3,28-31,36-38,108,134,139-140
  - su-real-analysis-lectures#Lec08
authors:
  - human:arsalan-dalvand
created: '2026-12-03T23:03:30Z'
updated: '2026-12-06T12:00:00Z'
rel_requires:
  - rudin-countability-bridge
  - euclidean-space-inner-product-and-norm
  - theorem-cauchy-schwarz-and-triangle-inequality
tags:
  - metric-space
  - distance-function
  - euclidean-metric
  - k-cell
  - convex-set
  - rudin
  - stage1-english
---

:::abstract[Motivation and Mental Picture]
Analysis needs a single notion of closeness that works on the real line $\mathbb{R}$, in $\mathbb{R}^k$, on subsets like $\mathbb{Q}$, and even on spaces of functions. A metric space distills distance to three axioms—positivity, symmetry, and the triangle inequality—which suffice to build balls, limits, open sets, and compactness in full generality.
:::

---

## 1. Motivation and Formal Definitions (Rudin 2.15–2.17)

How do you measure the "distance" between two continuous curves or two binary sequences? Instead of relying on coordinates or rulers, we isolate the three algebraic rules that every honest distance satisfies.

**In plain terms:** A metric is any non-negative, symmetric ruler that never lets a detour beat the direct route.:sidenote[Bergman (Errata to p. 31) notes that segments require a < b so they stay nonempty, whereas intervals allow a <= b to include singletons.] Once a set $X$ carries a metric $d$, every topological concept in [[neighborhoods-limit-points-and-open-closed-sets]] follows automatically.

* **Game Semantics (Testing the Metric Axioms):** To refute a candidate distance $D$, an **Adversary** ($\forall$) only needs one pair $(p, q)$ breaking positivity or symmetry, or one triple $(p, q, r)$ breaking the triangle inequality. To prove $D$ is a metric, the **Prover** ($\exists$) must guarantee all three axioms for arbitrary points $p, q, r \in X$.

:::definition[Metric Space and Distance Function]{#definition}
(Rudin 2.15, p. 30.) A set $X$, whose elements we call **points**, is a :cloze[metric space]{hint="set equipped with a distance function"} if with any two points $p, q \in X$ there is associated a real number $d(p, q)$, called the **distance** from $p$ to $q$, such that:

1. **(a) Positivity:** $d(p, q) > 0$ if $p \neq q$; $d(p, p) = 0$;
2. **(b) Symmetry:** $d(p, q) = d(q, p)$;
3. **(c) Triangle inequality:** $d(p, q) \le d(p, r) + d(r, q)$, for every $r \in X$.

Any function $d \colon X \times X \to \mathbb{R}$ satisfying (a)–(c) is a **distance function**, or a **metric**.
:::

:::definition[Segments, Intervals, k-Cells, Balls, and Convex Sets]{#euclidean-building-blocks}
(Rudin 2.17, p. 31.) In $\mathbb{R}$ and $\mathbb{R}^k$:

* The **segment** $(a, b)$ is the set $\{x \in \mathbb{R} : a < x < b\}$.
* The **interval** $[a, b]$ is the set $\{x \in \mathbb{R} : a \le x \le b\}$.
* The **half-open intervals** $[a, b)$ and $(a, b]$ consist of all $x \in \mathbb{R}$ with $a \le x < b$ and $a < x \le b$, respectively.
* If $a_i < b_i$ for $i = 1, \dots, k$, the set of points $\mathbf{x} = (x_1, \dots, x_k) \in \mathbb{R}^k$ with $a_i \le x_i \le b_i$ ($1 \le i \le k$) is a **$k$-cell** ($1$-cells are intervals; $2$-cells are rectangles).
* For $\mathbf{x} \in \mathbb{R}^k$ and $r > 0$, the **open ball** (or **closed ball**) with center $\mathbf{x}$ and radius $r$ is $\{\mathbf{y} \in \mathbb{R}^k : |\mathbf{y} - \mathbf{x}| < r\}$ (or $\le r$).
* A set $E \subseteq \mathbb{R}^k$ is **convex** if $\lambda \mathbf{x} + (1 - \lambda)\mathbf{y} \in E$ whenever $\mathbf{x}, \mathbf{y} \in E$ and $0 < \lambda < 1$.
:::

:::remark[Metric Boundedness vs. Order Boundedness (Bergman bqa-32)]{foldable}
*Supplementary note (Bergman Q&A bqa-32, p. 33):* A subset $E$ of a metric space is **metric-bounded** if $E \subseteq N_M(q)$ for some $q \in X$ and $M > 0$ (Def. 2.18(i)). This differs from order boundedness unless order and metric agree: in $X = (-\infty, 0)$ with standard order and metric, $E = (-1, 0)$ is metric-bounded inside $N_{1/2}(-1/2)$ yet lacks a least upper bound in $X$.:sidenote[Bergman Q&A (bqa-30, bqa-32): shrinking radii cannot isolate a limit point, and metric boundedness alone does not force a supremum inside an incomplete ordered space.]
:::

---

## 2. Rudin Standard Examples and Convexity of Balls (Rudin 2.16–2.17)

1. **Euclidean spaces $\mathbb{R}^k$ (Rudin 2.16, Eq. 19):** Distance is $d(\mathbf{x}, \mathbf{y}) = |\mathbf{x} - \mathbf{y}|$. By [[theorem-cauchy-schwarz-and-triangle-inequality]], this satisfies (a)–(c); $\mathbb{R}^1$ is the real line and $\mathbb{R}^2$ is the complex plane.
2. **Metric subspaces (Rudin 2.16):** Every subset $Y \subseteq X$ becomes a metric space under the restricted distance $d|_{Y \times Y}$, because (a)–(c) hold on $Y$ automatically. Thus $\mathbb{Q} \subseteq \mathbb{R}$ is a metric space.
3. **Function spaces (Rudin 2.16):** Rudin previews $\mathcal{C}(K)$ and $\mathcal{L}^2(\mu)$ as infinite-dimensional metric spaces.

:::proof[Convexity of Open and Closed Balls in Euclidean Space]{foldable}
(Rudin 2.17, p. 31.) Suppose $|\mathbf{y} - \mathbf{x}| < r$, $|\mathbf{z} - \mathbf{x}| < r$, and $0 < \lambda < 1$. Then
$$
\begin{aligned}
|\lambda \mathbf{y} + (1 - \lambda)\mathbf{z} - \mathbf{x}|
&= |\lambda(\mathbf{y} - \mathbf{x}) + (1 - \lambda)(\mathbf{z} - \mathbf{x})| \\
&\le \lambda|\mathbf{y} - \mathbf{x}| + (1 - \lambda)|\mathbf{z} - \mathbf{x}| \\
&< \lambda r + (1 - \lambda)r = r.
\end{aligned}
$$
Replacing $<$ by $\le$ gives the proof for closed balls. Similarly, every $k$-cell is convex.
:::

---

## 3. Supplementary Zoo of Metrics (Silvia Sec. 3.2 & Steen–Seebach)

*Supplementary examples illustrating how wildly unit balls and neighborhoods can change when we vary $d$:*

| Space and Metric | Formula for $d(p, q)$ | Geometric Character |
| :--- | :--- | :--- |
| Taxicab metric on $\mathbb{R}^k$ ($d_1$) | $d_1(\mathbf{x}, \mathbf{y}) = \sum_{i=1}^k \lvert x_i - y_i \rvert$ | Unit ball in $\mathbb{R}^2$ is a tilted diamond |
| Euclidean metric on $\mathbb{R}^k$ ($d_2$) | $d_2(\mathbf{x}, \mathbf{y}) = \bigl(\sum_{i=1}^k (x_i - y_i)^2\bigr)^{1/2}$ | Unit ball in $\mathbb{R}^2$ is the circular open disk |
| Supremum metric on $\mathbb{R}^k$ ($d_\infty$) | $d_\infty(\mathbf{x}, \mathbf{y}) = \max_{1 \le i \le k} \lvert x_i - y_i \rvert$ | Unit ball in $\mathbb{R}^2$ is an axis-aligned square |
| Circle chordal metric on $S^1$ | $d_{\mathrm{chord}}(p_1, p_2) = \lvert p_1 - p_2 \rvert$ | Straight-line chord in $\mathbb{R}^2$ between points on $S^1$ |
| Circle arc-length metric on $S^1$ | $\min(\lvert\theta_1 - \theta_2\rvert, 2\pi - \lvert\theta_1 - \theta_2\rvert)$ | Shortest intrinsic arc along $S^1 = \{(\cos\theta,\sin\theta) : 0 \le \theta < 2\pi\}$ |
| River / axis-crossing metric on $\mathbb{R}^2$ | $\lvert x_2 - x_2'\rvert$ if $x_1 = x_1'$; else $\lvert x_2\rvert + \lvert x_2'\rvert + \lvert x_1 - x_1'\rvert$ | Must travel to the $x_1$-axis to change $x_1$-coordinate |
| Discrete metric on any set $X$ | $d(p, q) = 0$ if $p = q$, and $1$ if $p \neq q$ | Every pair of distinct points is distance $1$ apart (Steen–Seebach Ex. 1–3) |
| Rational subspace $\mathbb{Q} \subseteq \mathbb{R}$ | $d(p, q) = \lvert p - q \rvert$ | Inherits Euclidean distance; lacks completeness (Steen–Seebach Ex. 30) |
| Continuous functions $C([0, 1])$ | $d_\infty(f, g) = \sup_{t \in [0, 1]} \lvert f(t) - g(t) \rvert$ | Measures maximum vertical gap (Steen–Seebach Ex. 108) |

:::note[Standard Norms on R^k, Circle Arc-Length, and Equivalence of Metrics (Silvia Sec. 3.2)]
* **Three standard norms on $\mathbb{R}^k$ (Silvia Remark 3.2.3):** Comparing $d_1$, $d_2$, and $d_\infty$ shows that different unit balls nest inside one another: for all $\mathbf{x}, \mathbf{y} \in \mathbb{R}^k$,
$$
\begin{aligned}
d_\infty(\mathbf{x}, \mathbf{y}) &\le d_2(\mathbf{x}, \mathbf{y}) \\
&\le d_1(\mathbf{x}, \mathbf{y}) \le k\, d_\infty(\mathbf{x}, \mathbf{y}).
\end{aligned}
$$
Because every $d_\infty$-ball contains a $d_1$-ball of radius $r/k$ and sits inside a $d_1$-ball of radius $r$, these metrics are **equivalent** (Silvia Def. 3.2.5): they produce the exact same open sets and convergent sequences.:sidenote[Silvia (§3.2, Def. 3.2.5) defines metric equivalence via global constants c d1 <= d2 <= C d1, which preserves open sets, closed sets, and limit points.]
* **Circle arc-length vs. chordal distance on $S^1$ (Silvia Excursion 3.2.7):** Using $\lvert \theta_1 - \theta_2 \rvert$ breaks the circle at $\theta = 0$. The intrinsic arc distance $d_{\mathrm{arc}}(p_1, p_2) = \min\bigl(\lvert \theta_1 - \theta_2 \rvert, 2\pi - \lvert \theta_1 - \theta_2 \rvert\bigr)$ fixes the seam and satisfies $\frac{2}{\pi} d_{\mathrm{arc}} \le d_{\mathrm{chord}} \le d_{\mathrm{arc}}$.
* **Bounded re-metrization (Steen–Seebach Ex. 134):** Replacing $d$ by $\rho(x, y) = \frac{d(x, y)}{1 + d(x, y)}$ makes *any* metric space bounded ($\mathrm{diam} \le 1$) while keeping the exact same open sets.:sidenote[Steen–Seebach (Ex. 134, pp. 151–152) warns that boundedness is a metric property, not a topological invariant: d/(1+d) on R is bounded yet generates Euclidean topology.]
:::

Explore the geometry of $d_1$, $d_2$, and $d_\infty$ interactively in [[lp-unit-balls-visual-lab]].

---

## 4. Triad of Examples, Stress-Test, and Converse Check

| Role | Candidate $(X, D)$ | Behavior | Lesson |
| :--- | :--- | :--- | :--- |
| **Standard** | $(\mathbb{R}^k, d_2)$ Euclidean space | Satisfies (a)–(c); open balls are convex disks | Canonical geometric model |
| **Boundary** | $(X, d_{\mathrm{disc}})$ discrete metric | $d(p, q) = 1$ for $p \neq q$; triangle inequality holds via $1 \le 1 + 1$ | Every subset is both open and closed |
| **Near-Miss** | $(\mathbb{R}, D)$ with $D(x, y) = (x - y)^2$ | Satisfies (a) and (b), yet $D(0, 2) = 4 > 1 + 1 = D(0, 1) + D(1, 2)$ | Triangle inequality fails for squared distance |

| Modification | Metric or Not? | Reason |
| :--- | :--- | :--- |
| $D((x_1, x_2), (y_1, y_2)) = \lvert x_1 - y_1 \rvert$ on $\mathbb{R}^2$ | Fails (a) | $D((0, 0), (0, 1)) = 0$ for distinct points (pseudometric only) |
| $D(x, y) = d(x, y) / (1 + d(x, y))$ | Survives | Concave increasing transform preserves triangle inequality |
| Restricting metric $d$ to subset $Y \subseteq X$ | Survives | Axioms (a)–(c) are universal over $X$, hence hold on $Y$ |

* **Is the converse true?** Lipschitz equivalence $c\,d_1 \le d_2 \le C\,d_1$ guarantees that $d_1$ and $d_2$ generate the same open sets. Is the converse true—if two metrics generate the same open sets, must Lipschitz constants $c, C > 0$ exist? **No:** $d(x, y) = |x - y|$ and $\rho(x, y) = \frac{|x - y|}{1 + |x - y|}$ generate the same open sets on $\mathbb{R}$, yet no $C > 0$ can satisfy $d \le C\rho$ because $d$ is unbounded while $\rho < 1$.

:::question[Learner-Generated Example]
Construct a function $D \colon \mathbb{R} \times \mathbb{R} \to \mathbb{R}$ that satisfies positivity (a) and the triangle inequality (c) for all $x, y, z \in \mathbb{R}$, yet violates symmetry (b).
:::

:::tip[Exercises Solvable Up to This Point]
With the metric space axioms and discrete/function-space examples in place, try Rudin Exercises 10–11 right away: [[rudin-ch2-ex-10]] and [[rudin-ch2-ex-11]].
:::

:::tip[30-Second Takeaway]
A metric space $(X, d)$ needs only positivity, symmetry, and the triangle inequality—no vector algebra or order is required. Euclidean metrics $d_1, d_2, d_\infty$ are Lipschitz-equivalent on $\mathbb{R}^k$, whereas discrete and bounded metrics $d/(1+d)$ reveal how radically metric properties differ from topological ones.
:::
