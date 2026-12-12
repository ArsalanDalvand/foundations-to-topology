---
uid: MK-F60GYH
kind: collection
subtype: problem_set
slug: ch08-rudin-ch2-exercises-hub
status: canonical
schema_version: 2.0.0
lang: en
title_fa: مجموعهٔ تمرین‌های فصل ۲ رودین — توپولوژی مقدماتی فضاهای متری
title_en: 'Rudin Chapter 2 Problem Set Hub: Basic Metric Topology'
aliases: []
slogan_fa: راهنمای جامع ۳۰ تمرین فصل ۲ رودین در شش خوشهٔ موضوعی، گراف وابستگی تمرین‌ها و جدول کامل سطح دشواری
slogan_en: Unified problem-set hub for all 30 Rudin Chapter 2 exercises across 6 thematic clusters with dependency map and difficulty tiers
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
  - rudin-pma-3e#Ex2.1-2.30:p43-46
  - silvia-companion-1999#Sec3.4:p118-122
authors:
  - human:arsalan-dalvand
created: '2026-12-04T15:20:00Z'
updated: '2026-12-06T10:45:00Z'
rel_requires:
  - ch08-rudin-basic-topology-handout
  - rudin-countability-bridge
  - metric-spaces-and-standard-examples
  - open-covers-and-compact-sets
  - theorem-heine-borel
  - theorem-uncountability-of-perfect-sets
  - separated-sets-and-connectedness
  - theorem-connected-subsets-of-r
tags:
  - problem-set
  - rudin-ch2
  - metric-spaces
  - compactness
  - connectedness
  - separability
  - cantor-bendixson
  - baire-category-theorem
  - stage1-english
---

:::abstract[Problem-Set Overview & Study Roadmap]
This hub organizes all **30 exercises of Rudin Chapter 2** (*Basic Topology*, pp. 43–46) into six thematic clusters. Building on [[ch08-rudin-basic-topology-handout]], [[metric-spaces-and-standard-examples]], [[open-covers-and-compact-sets]], [[theorem-heine-borel]], [[theorem-uncountability-of-perfect-sets]], and [[theorem-connected-subsets-of-r]], these problems extend the chapter's core theorems. They cover algebraic numbers, topological operators ($E'$ and $E^\circ$), metric axioms, compactness failure in $\mathbb{Q}$, connected components, second-countability, Cantor–Bendixson decomposition, and the Baire Category Theorem.
:::

**In plain terms:** Rudin saves several foundational theorems—countable bases for separable spaces, Cantor–Bendixson, and Baire Category—for the exercises. Follow the six clusters below in order, or warm up first with the 8-drill Silvia Problem Set C checklist at the bottom.:sidenote[Keep the 10-space Steen–Seebach Metric Spaces Zoo Matrix in the exam cheatsheet handy while working through Clusters 2, 3, and 6—it maps directly onto Exercises 10, 16, 22, 23, and 26.]

```mermaid
flowchart LR
    T0["Ch 2 Theory Core (2.1-2.47)"] --> C1["Cluster 1: Countability (Ex. 1-4)"]
    T0 --> C2["Cluster 2: Metric Calculus (Ex. 5-11)"]
    T0 --> C3["Cluster 3: Compactness R & Q (Ex. 12-16)"]
    T0 --> C4["Cluster 4: Perfect Sets (Ex. 17-18)"]
    T0 --> C5["Cluster 5: Connectedness (Ex. 19-21)"]
    T0 --> C6["Cluster 6: Separability & Baire (Ex. 22-30)"]
    E22["Ex. 2.22: R^k Separable"] --> E23["Ex. 2.23: Countable Base"]
    E24["Ex. 2.24: Limit-Pt Compact => Separable"] --> E23
    E23 --> E26["Ex. 2.26: Limit-Pt Compact => Compact"]
    E23 --> E27["Ex. 2.27: Condensation Points"]
    E27 --> E28["Ex. 2.28: Cantor-Bendixson"]
    E22 --> E29["Ex. 2.29: Open Sets in R^1"]
```

---

## 1. Thematic Problem Clusters

### Cluster 1: Countability & Algebraic Numbers (Ex. 1–4)

This opening cluster connects set-theoretic inclusion and countable unions ([[rudin-countability-bridge]]) to number theory. You prove that algebraic numbers form a countable subfield while transcendental numbers and irrationals are uncountable.

* **Foundational:** [[rudin-ch2-ex-01]] ($\emptyset \subseteq A$ for every set $A$), [[rudin-ch2-ex-03]] (existence of non-algebraic real numbers), [[rudin-ch2-ex-04]] (uncountability of the irrational real numbers).
* **Intermediate:** [[rudin-ch2-ex-02]] (countability of the set of all algebraic numbers via height $N = n + |a_0| + \dots + |a_n|$).

### Cluster 2: Limit Points & Metric Calculus (Ex. 5–11)

These exercises build hands-on fluency with derived sets $E'$, closures $\overline{E}$, interiors $E^\circ$, and testing whether candidate distance functions satisfy the metric axioms.

* **Foundational:** [[rudin-ch2-ex-05]] (bounded subset of $\mathbb{R}^1$ with exactly three limit points), [[rudin-ch2-ex-08]] (limit points of open vs. closed sets in $\mathbb{R}^2$), [[rudin-ch2-ex-10]] (open, closed, and compact subsets under the discrete metric).
* **Intermediate:** [[rudin-ch2-ex-06]] (closedness of $E'$ and comparing limit points of $E$, $\overline{E}$, and $E'$), [[rudin-ch2-ex-07]] (closure of finite vs. countable unions), [[rudin-ch2-ex-09]] (properties of the interior $E^\circ$ and duality $(E^\circ)^c = \overline{E^c}$), [[rudin-ch2-ex-11]] (testing five candidate metrics $d_1, \dots, d_5$ on $\mathbb{R}^1$).

### Cluster 3: Compactness in $\mathbb{R}$ and $\mathbb{Q}$ (Ex. 12–16)

Here you test the definition of compactness directly and build compact sets with countable limit-point sets. You also examine sharp counterexamples where closedness and boundedness fail to imply compactness, especially in $\mathbb{Q}$.

* **Foundational:** [[rudin-ch2-ex-12]] (direct cover proof that $\{0\} \cup \{1/n\}$ is compact), [[rudin-ch2-ex-14]] (open cover of $(0, 1)$ with no finite subcover), [[rudin-ch2-ex-15]] (failure of Cantor's intersection theorem without compactness).
* **Intermediate:** [[rudin-ch2-ex-13]] (compact subset of $\mathbb{R}^1$ whose limit points form a countable set), [[rudin-ch2-ex-16]] ($E = \{p \in \mathbb{Q} : 2 < p^2 < 3\}$ is closed, bounded, and open in $\mathbb{Q}$ yet not compact).

### Cluster 4: Perfect Sets & Irrationals (Ex. 17–18)

Inspired by the Cantor set ([[cantor-set-construction-and-properties]]), these two problems examine Cantor-like decimal subsets and construct a nonempty perfect set entirely disjoint from $\mathbb{Q}$.

* **Intermediate:** [[rudin-ch2-ex-17]] (decimal expansions in $[0, 1]$ using only digits $4$ and $7$: uncountable, nowhere dense, compact, and perfect).
* **Advanced:** [[rudin-ch2-ex-18]] (existence of a nonempty perfect subset of $\mathbb{R}^1$ containing no rational number).

### Cluster 5: Connectedness (Ex. 19–21)

This cluster deepens [[separated-sets-and-connectedness]] and [[theorem-connected-subsets-of-r]]. You separate disjoint open/closed sets, prove nontrivial connected spaces are uncountable, test closures and interiors in $\mathbb{R}^2$, and show every convex subset of $\mathbb{R}^k$ is connected.

* **Intermediate:** [[rudin-ch2-ex-19]] (separated sets and uncountability of nontrivial connected metric spaces), [[rudin-ch2-ex-20]] (closures of connected sets are connected, whereas interiors need not be), [[rudin-ch2-ex-21]] (pulling back separations along line segments to prove convex sets in $\mathbb{R}^k$ are connected).

### Cluster 6: Separability, Heine–Borel Equivalence, Cantor–Bendixson, and Baire Category (Ex. 22–30)

The capstone cluster builds two famous theorem chains. First, `2.22 -> 2.23 -> 2.24 -> 2.26` proves that limit-point compactness implies compactness in *every* metric space. Second, `2.27 -> 2.28` proves the Cantor–Bendixson theorem, followed by open-set decomposition in $\mathbb{R}^1$ (`2.29`) and the Baire Category Theorem in $\mathbb{R}^k$ (`2.30`).:sidenote[Notice the architecture of Exercise 26: a general metric space has no k-cells, so Rudin replaces k-cell bisection with a countable base from Exercises 23 and 24.]

* **Foundational:** [[rudin-ch2-ex-22]] (separability of $\mathbb{R}^k$ via $\mathbb{Q}^k$).
* **Intermediate:** [[rudin-ch2-ex-23]] (every separable metric space has a countable base), [[rudin-ch2-ex-25]] (every compact metric space has a countable base and is separable), [[rudin-ch2-ex-29]] (open subsets of $\mathbb{R}^1$ as at most countable unions of disjoint open segments).
* **Advanced:** [[rudin-ch2-ex-24]] (limit-point compactness implies separability), [[rudin-ch2-ex-26]] (limit-point compactness implies compactness in any metric space), [[rudin-ch2-ex-27]] (condensation points of uncountable $E \subseteq \mathbb{R}^k$ form a perfect set), [[rudin-ch2-ex-28]] (Cantor–Bendixson decomposition and Corollary for countable closed sets in $\mathbb{R}^k$), [[rudin-ch2-ex-30]] (Baire Category Theorem in $\mathbb{R}^k$).

---

## 2. Complete Exercise Index (Exercises 2.1–2.30)

| # | Exercise Note | Core Topic | Primary Tools / Theorems | Difficulty Tier |
| :--- | :--- | :--- | :--- | :--- |
| 1 | [[rudin-ch2-ex-01]] | Empty set as subset of every set | Vacuous truth, subset definition | Foundational |
| 2 | [[rudin-ch2-ex-02]] | Countability of algebraic numbers | Height $N$, countable unions (Thm. 2.12) | Intermediate |
| 3 | [[rudin-ch2-ex-03]] | Existence of transcendental reals | Uncountability of $\mathbb{R}$ vs. Ex. 2.2 | Foundational |
| 4 | [[rudin-ch2-ex-04]] | Uncountability of irrationals | Countability of $\mathbb{Q}$, $\mathbb{R} = \mathbb{Q} \cup (\mathbb{R} \setminus \mathbb{Q})$ | Foundational |
| 5 | [[rudin-ch2-ex-05]] | Bounded set with $3$ limit points | Shifted $1/n$ sequences | Foundational |
| 6 | [[rudin-ch2-ex-06]] | Derived set $E'$ and $\overline{E}$ | Limit points, triangle inequality | Intermediate |
| 7 | [[rudin-ch2-ex-07]] | Closure of finite vs. infinite unions | $\overline{A \cup B} = \overline{A} \cup \overline{B}$, counterexample | Intermediate |
| 8 | [[rudin-ch2-ex-08]] | Limit points of open/closed sets in $\mathbb{R}^2$ | Open balls in $\mathbb{R}^2$, singletons | Foundational |
| 9 | [[rudin-ch2-ex-09]] | Interior operator $E^\circ$ and duality | Openness, $(E^\circ)^c = \overline{E^c}$, counterexamples | Intermediate |
| 10 | [[rudin-ch2-ex-10]] | Topology of infinite discrete spaces | Discrete metric, finite compact sets | Foundational |
| 11 | [[rudin-ch2-ex-11]] | Five candidate distance functions | Metric axioms, triangle inequality | Intermediate |
| 12 | [[rudin-ch2-ex-12]] | Compactness of $\{0\} \cup \{1/n\}$ | Direct finite subcover from definition | Foundational |
| 13 | [[rudin-ch2-ex-13]] | Compact set with countable $K'$ | Nested converging sequences | Intermediate |
| 14 | [[rudin-ch2-ex-14]] | Open cover of $(0, 1)$ lacking finite subcover | Cover $\{(1/n, 1)\}$ | Foundational |
| 15 | [[rudin-ch2-ex-15]] | Failure of Cantor intersection without compactness | Non-closed or unbounded counterexamples | Foundational |
| 16 | [[rudin-ch2-ex-16]] | Closed, bounded, non-compact set in $\mathbb{Q}$ | Relative topology in $\mathbb{Q}$, $\sqrt{2}, \sqrt{3}$ | Intermediate |
| 17 | [[rudin-ch2-ex-17]] | Decimal Cantor set with digits $4, 7$ | Uncountability, compactness, perfectness | Intermediate |
| 18 | [[rudin-ch2-ex-18]] | Nonempty perfect set of irrationals | Recursive interval splitting avoiding $\mathbb{Q}$ | Advanced |
| 19 | [[rudin-ch2-ex-19]] | Separated sets and nontrivial connected spaces | Disjoint open/closed sets, distance spheres | Intermediate |
| 20 | [[rudin-ch2-ex-20]] | Closures and interiors of connected sets in $\mathbb{R}^2$ | Connectedness of $\overline{E}$, tangent-disk interior | Intermediate |
| 21 | [[rudin-ch2-ex-21]] | Convex sets in $\mathbb{R}^k$ are connected | Segment map $p(t)$, Theorem 2.47 | Intermediate |
| 22 | [[rudin-ch2-ex-22]] | Separability of $\mathbb{R}^k$ | Density and countability of $\mathbb{Q}^k$ | Foundational |
| 23 | [[rudin-ch2-ex-23]] | Separable metric spaces have a countable base | Rational-radius balls around dense subset | Intermediate |
| 24 | [[rudin-ch2-ex-24]] | Limit-point compactness implies separability | $\delta$-separated greedy selection, $\delta = 1/n$ | Advanced |
| 25 | [[rudin-ch2-ex-25]] | Compact metric spaces have a countable base | Finite $(1/n)$-nets, separability | Intermediate |
| 26 | [[rudin-ch2-ex-26]] | Limit-point compactness implies compactness | Ex. 2.23–2.24, Lindelöf subcover, $F_n$ | Advanced |
| 27 | [[rudin-ch2-ex-27]] | Condensation points of uncountable $E \subseteq \mathbb{R}^k$ | Countable base, union $W$, $P = W^c$ | Advanced |
| 28 | [[rudin-ch2-ex-28]] | Cantor–Bendixson theorem and Corollary | Ex. 2.23, Ex. 2.27, Theorem 2.43 | Advanced |
| 29 | [[rudin-ch2-ex-29]] | Open sets in $\mathbb{R}^1$ as disjoint segments | Maximal intervals $(a_x, b_x)$, $\mathbb{Q}$-indexing | Intermediate |
| 30 | [[rudin-ch2-ex-30]] | Baire Category Theorem in $\mathbb{R}^k$ | Nested closed balls, Heine–Borel, Cantor intersection | Advanced |

---

## 3. Diagnostic Checkpoints

:::quick-check[True or False: If $E \subseteq \mathbb{R}^2$ is connected, then its interior $E^\circ$ must also be connected.]{answer="false"}
False. While $\overline{E}$ is always connected whenever $E$ is connected, $E^\circ$ can be disconnected—for instance, the union of two tangent closed unit disks $E = \overline{B_1(-1, 0)} \cup \overline{B_1(1, 0)} \subseteq \mathbb{R}^2$ is connected at $(0, 0)$, whereas $E^\circ = N_1(-1, 0) \cup N_1(1, 0)$ is separated ([[rudin-ch2-ex-20]]).
:::

:::quick-check[True or False: In the metric space $\mathbb{Q}$ equipped with $d(p, q) = |p - q|$, every nonempty countable closed set has at least one isolated point.]{answer="false"}
False. In $\mathbb{Q}$ itself, $F = \mathbb{Q}$ is nonempty, countable, and closed, yet every point of $\mathbb{Q}$ is a limit point of $\mathbb{Q}$ so $F$ has no isolated points; in $\mathbb{R}^k$ the corollary holds via Theorem 2.43 ([[rudin-ch2-ex-28]]).
:::

---

## 4. Warm-Up Drills Before Rudin Problems (Inspired by Silvia Problem Set C)

:::question[Warm-Up Drills Before Rudin Problems (Inspired by Silvia Problem Set C)]{foldable}
Practice these eight short warm-up drills before tackling the full Rudin Chapter 2 problem clusters:

1. **Equivalence of $d_1, d_2, d_\infty$ (PS-C #1–#4, #7):** State the tight constant bounds linking $d_\infty$, $d_2$, and $d_1$ on $\mathbb{R}^k$.
   *Answer:* :cloze[$d_\infty \le d_2 \le \sqrt{k}\,d_\infty$ and $d_\infty \le d_1 \le k\,d_\infty$]{hint="compare max coordinate against Euclidean and taxicab sums"}.
2. **Bounded metric $d' = d/(1 + d)$ (PS-C #5, #8):** What auxiliary function makes the triangle inequality for $d'(x, y) = \frac{d(x, y)}{1 + d(x, y)}$ immediate?
   *Tip:* :cloze[use the increasing concave function $h(\xi) = \xi/(1 + \xi)$ for $\xi \ge 0$]{hint="monotonicity gives h(d(x,z)) <= h(d(x,y)+d(y,z)) <= h(d(x,y)) + h(d(y,z))"}.
3. **Neither open nor closed counterexample (PS-C #11, #20):** Give a concrete subset of $\mathbb{R}$ that is neither open nor closed.
   *Example:* :cloze[$\{x \in \mathbb{R} : 0 \le x < 1\}$]{hint="contains boundary point 0 and omits limit point 1"}.
4. **No isolated points in open $\mathbb{R}^k$ subsets (PS-C #12):** Why can an open subset $U \subseteq \mathbb{R}^k$ have no isolated points?
   *Answer:* :cloze[every $p \in U$ has $N_r(p) \subseteq U$, which contains $p + (r/2, 0, \dots, 0) \neq p$]{hint="openness gives a ball around p inside U, and every ball in R^k contains distinct points"}.
5. **Open cover of $(0, 1)$ (Rudin Ex. 2.14 / PS-C):** Exhibit an explicit open cover of $(0, 1)$ admitting no finite subcover.
   *Example:* :cloze[$\{(1/n, 1) : n \ge 2\}$]{hint="any finite subcollection has a largest index N and leaves (0, 1/N) uncovered"}.
6. **Nested intervals intersection failure (Rudin Ex. 2.15 / Thm 3.3.47):** Give nested nonempty subsets of $\mathbb{R}$ with empty intersection when closedness or boundedness fails.
   *Examples:* :cloze[$A_n = (0, 1/n)$ (not closed) or $B_n = \{x \in \mathbb{R} : x \ge n\}$ (unbounded)]{hint="Archimedean property forces the intersection to be empty"}.
7. **Cantor set removed interval lengths (Excursion 3.3.66):** Sum the lengths of all open middle-third segments removed from $[0, 1]$ to form the Cantor set $P$.
   *Answer:* :cloze[$\sum_{n=1}^\infty 2^{n-1} \cdot 3^{-n} = \frac{1/3}{1 - 2/3} = 1$]{hint="at stage n we remove 2^(n-1) segments each of length 3^(-n)"}.
8. **Relative openness (Sec. 3.3.2 & PS-C #16):** Compare the openness of $(0, 1)$ in $\mathbb{R}^1$ versus $\mathbb{R}^2$, and state the general subspace criterion.
   *Answer:* :cloze[open in $\mathbb{R}^1$ but not in $\mathbb{R}^2$; $E \subseteq Y$ is open in $Y$ iff $E = Y \cap G$ for some open $G \subseteq X$]{hint="Rudin Theorem 2.30"}.
:::
