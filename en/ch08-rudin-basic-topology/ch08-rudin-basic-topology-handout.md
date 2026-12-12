---
uid: MK-MBJQRB
kind: collection
subtype: chapter_handout
slug: ch08-rudin-basic-topology-handout
status: canonical
schema_version: 2.0.0
lang: en
title_fa: درسنامهٔ فصل ۲ رودین — توپولوژی مقدماتی فضاهای متری
title_en: 'Rudin Chapter 2 Handout: Basic Metric Topology'
aliases: []
slogan_fa: درسنامهٔ خطی و یکپارچهٔ فصل ۲ رودین شامل فضاهای متری، فشردگی، هاینه بورل، مجموعهٔ کانتور و همبندی
slogan_en: Linear chapter handout covering metric spaces, compactness, Heine-Borel, Cantor set, and connectedness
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
  - rudin-pma-3e#Chap2:p24-46
authors:
  - human:arsalan-dalvand
created: '2026-12-03T23:03:31Z'
updated: '2026-12-06T10:45:00Z'
rel_requires:
  - metric-spaces-and-standard-examples
  - theorem-heine-borel
  - theorem-connected-subsets-of-r
tags:
  - chapter-handout
  - metric-spaces
  - compactness
  - heine-borel
  - cantor-set
  - connectedness
  - rudin
  - stage1-english
---

:::abstract[Chapter Roadmap and Capstone Vision]
This handout covers **100% of Rudin Chapter 2 (`2.1–2.47`, pp. 24–43)** with a self-contained, exam-ready treatment. Building on [[ch06-order-choice-and-countability-handout]], [[ch07-real-and-euclidean-spaces-handout]], and [[theory-foundations-to-topology]], it weaves every topic in exact Rudin order: countability bridge, metric spaces, open and closed sets, compactness, Heine–Borel, perfect sets, the Cantor set, connectedness, exam preparation, and 30 solved exercises.
:::

**In plain terms:** Rudin Chapter 2 generalizes the geometry of $\mathbb{R}^1$ and $\mathbb{R}^k$ to arbitrary distance spaces. Completeness in $\mathbb{R}^k$ then turns open-cover compactness into "closed and bounded." Keep [[ch08-exam-cheatsheet-and-counterexamples]] nearby to track where general metric spaces diverge from $\mathbb{R}^k$.:sidenote[The Steen–Seebach Metric Spaces Zoo Matrix in the cheatsheet contrasts 10 benchmark spaces across metrizability, completeness, compactness, connectedness, and separability.]

```mermaid
flowchart LR
    S1["2.1-2.14 Countability Bridge"] --> S2["2.15-2.30 Metric & Open/Closed"]
    S2 --> S3["2.31-2.37 Compactness"]
    S3 --> S4["2.38-2.42 k-Cells & Heine-Borel"]
    S4 --> S5["2.43-2.44 Perfect & Cantor Sets"]
    S2 --> S6["2.45-2.47 Connected Sets"]
```

---

## 1. Countability Bridge and Metric Spaces (Rudin 2.1–2.30)

Rudin opens Chapter 2 by recalling finite, countable, and uncountable sets, then introduces abstract metric spaces and their open, closed, closure, and subspace architecture:

* [[rudin-countability-bridge]] — Rudin `2.1–2.14`: bridging countability, countable unions of countable sets, and uncountability of binary sequences into metric topology.
* [[metric-spaces-and-standard-examples]] — Rudin `2.15–2.17`: metric space axioms (positivity, symmetry, triangle inequality) together with Euclidean, discrete, and $l^p$ metric examples.
* [[lp-unit-balls-visual-lab]] — Interactive GeoGebra lab comparing unit balls in $\mathbb{R}^2$ across $l^1$, $l^2$, and $l^\infty$ metrics.
* [[neighborhoods-limit-points-and-open-closed-sets]] — Rudin `2.18`: neighborhoods, limit points, isolated points, interior points, open, closed, bounded, dense, and perfect sets.
* [[neighborhoods-open-and-infinite-limit-points]] — Rudin `2.19–2.20`: every neighborhood is open, and every neighborhood of a limit point contains infinitely many points of the set (so finite sets have no limit points).
* [[open-closed-duality-and-arbitrary-unions]] — Rudin `2.22–2.25`: De Morgan's laws, open-closed complement duality, arbitrary unions and finite intersections of open sets, and counterexamples to infinite intersections of open sets.
* [[closure-of-a-set-and-supremum-membership]] — Rudin `2.26–2.28`: closure $\overline{E} = E \cup E'$ as the smallest closed superset of $E$, and membership of $\sup E$ in $\overline{E}$ for bounded-above subsets of $\mathbb{R}^1$.
* [[relative-openness-in-subspaces]] — Rudin `2.29–2.30`: a subset $E \subseteq Y \subseteq X$ is open relative to $Y$ if and only if $E = Y \cap G$ for some open set $G$ in $X$.
* [[pitfall-open-closed-and-ball-closure]] — Rudin `2.21–2.30`: sets are not like doors (they can be both or neither open and closed), and in general metric spaces $\overline{N_r(p)}$ need not equal $\{q \mid d(p, q) \le r\}$.:sidenote[Bookmark the discrete metric and the rationals Q early—they are the two fastest counterexamples whenever an ambient-space or closed-ball claim feels suspicious.]

---

## 2. Compactness Fundamentals (Rudin 2.31–2.37)

Compactness is the topological surrogate for finiteness, lifting local neighborhood control to global finite subcovers:

* [[open-covers-and-compact-sets]] — Rudin `2.31–2.32`: formal definitions of open covers and compact subsets via finite subcovers.
* [[compactness-mental-model]] — Intuition for compactness as the next best thing to finiteness, framed via the cover-vs-subcover game.
* [[intrinsic-nature-of-compactness]] — Rudin `2.33`: compactness of $K \subseteq Y \subseteq X$ is intrinsic—independent of whether $K$ is viewed inside $Y$ or $X$.
* [[theorem-compact-sets-are-closed]] — Rudin `2.34`: every compact subset of a metric space is closed.
* [[proof-compact-sets-are-closed]] — Rudin `2.34`: interactive proof separating an exterior point $p \notin K$ from every $q \in K$ via disjoint half-distance neighborhoods and taking a finite subcover.
* [[closed-subsets-of-compact-sets]] — Rudin `2.35`: closed subsets of compact sets are compact, and the intersection of a closed set with a compact set is compact.
* [[cantor-intersection-theorem-compact]] — Rudin `2.36`: a collection of compact sets with the finite intersection property has nonempty total intersection (Corollary: nested nonempty compact sets have nonempty intersection).
* [[infinite-subsets-of-compact-sets]] — Rudin `2.37`: every infinite subset of a compact set $K$ has a limit point in $K$.

:::quick-check[True or False: In every metric space $X$, every closed and bounded subset is compact.]{answer="false"}
False. That equivalence (the Heine–Borel property) holds in $\mathbb{R}^k$, but fails in general metric spaces such as any infinite discrete metric space ([[rudin-ch2-ex-10]]) or $\mathbb{Q}$ ([[rudin-ch2-ex-16]]; see [[pitfall-closed-bounded-not-compact]]).
:::

---

## 3. Nested k-Cells, Heine–Borel, and Weierstrass–Bolzano (Rudin 2.38–2.42)

Specializing from general metric spaces to $\mathbb{R}^k$ uses the completeness of $\mathbb{R}$ to characterize compactness completely:

* [[nested-intervals-and-k-cells]] — Rudin `2.38–2.39`: every nested sequence of nonempty closed intervals in $\mathbb{R}^1$ or closed $k$-cells in $\mathbb{R}^k$ has a nonempty intersection.
* [[theorem-k-cells-are-compact]] — Rudin `2.40`: every closed $k$-cell in $\mathbb{R}^k$ is compact.
* [[proof-k-cells-are-compact]] — Rudin `2.40`: interactive bisection proof by contradiction shrinking diameters as $2^{-n}\delta$ until a nested cell falls inside a single open cover element.
* [[theorem-heine-borel]] — Rudin `2.41`: in $\mathbb{R}^k$, closed and bounded, compact, and every infinite subset having a limit point in $E$ are equivalent.
* [[proof-heine-borel]] — Rudin `2.41`: interactive proof of the full cycle $(a) \implies (b) \implies (c) \implies (a)$.
* [[theorem-weierstrass-bolzano]] — Rudin `2.42`: every bounded infinite subset of $\mathbb{R}^k$ has a limit point in $\mathbb{R}^k$.
* [[pitfall-closed-bounded-not-compact]] — Rudin `2.41`: counterexamples showing why closed and bounded fails to imply compact in infinite discrete metric spaces and in $\mathbb{Q}$.

---

## 4. Perfect Sets, the Cantor Set, and Connectedness (Rudin 2.43–2.47)

The final two sections of Rudin Chapter 2 apply compactness and closure to uncover two landmark phenomena of $\mathbb{R}^k$:

* [[theorem-uncountability-of-perfect-sets]] — Rudin `2.43`: every nonempty perfect set in $\mathbb{R}^k$ is uncountable (Corollary: every interval $[a, b]$ with $a < b$ and $\mathbb{R}$ itself are uncountable).
* [[proof-uncountability-of-perfect-sets]] — Rudin `2.43`: interactive nested-neighborhood proof contradicting the Corollary to Theorem 2.36.
* [[cantor-set-construction-and-properties]] — Rudin `2.44`: the middle-thirds Cantor set $P = \bigcap_{n=1}^\infty E_n$ is nonempty, compact, perfect, uncountable, and contains no segment (plus ternary-expansion and length-zero remarks).
* [[cantor-set-ternary-visual-lab]] — Interactive GeoGebra visualization of Cantor stages $E_0, E_1, E_2, E_3, E_4$ and ternary endpoints.
* [[separated-sets-and-connectedness]] — Rudin `2.45–2.46`: separated sets ($A \cap \overline{B} = \emptyset$ and $\overline{A} \cap B = \emptyset$), connected sets, and the distinction between disjoint and separated sets.
* [[theorem-connected-subsets-of-r]] — Rudin `2.47`: a subset $E \subseteq \mathbb{R}^1$ is connected if and only if $x, y \in E$ and $x < z < y$ imply $z \in E$.
* [[proof-connected-subsets-of-r]] — Rudin `2.47`: interactive two-way contrapositive proof using an open-ray cut and $z = \sup(A \cap [x, y])$.

---

## 5. Capstone Synthesis: Linking Foundations to Rudin Chapter 2

:::remark[How Foundations and Rudin Lock Together]{foldable}
Every major theorem in Rudin Chapter 2 combines the Foundations curriculum (Chapters 1–6) with Rudin Chapter 1:

1. **Logic and Proof Strategies (Velleman Ch. 1–3, Foundations Ch. 1–3):** Quantifier negation and contrapositive reasoning power open-closed duality, compactness contradictions, and the two-way proof of Theorem 2.47.
2. **Mathematical Induction and Recursion (Velleman Ch. 6, Foundations Ch. 4):** Recursive selection constructs the nested bisected $k$-cells of Theorem 2.40, the nested neighborhoods of Theorem 2.43, and the Cantor stages $E_n$.
3. **Sets, Functions, Choice, and Countability (Halmos §§1–15, 22–23, Foundations Ch. 5–6):** Arbitrary unions and intersections, De Morgan's laws, and countability directly underpin open covers, finite subcovers, and uncountability of perfect sets.
4. **The Real Field and Euclidean Space (Rudin Chapter 1):** The least-upper-bound property of $\mathbb{R}$ drives Theorem 2.28 ($\sup E \in \overline{E}$), nested intervals (Theorem 2.38), Heine–Borel (Theorem 2.41), and connectedness of intervals (Theorem 2.47), while Cauchy–Schwarz and the triangle inequality make $\mathbb{R}^k$ a metric space.
:::

---

## 6. Complete Solved Exercises Hub (Rudin Chapter 2, Exercises 1–30)

All 30 exercises from Baby Rudin Chapter 2 (pp. 43–46) are completely solved with 3-tier Socratic hint ladders, structured warrant-backed proofs, explicit counterexamples, and pitfall diagnostics inside:

* [[ch08-rudin-ch2-exercises-hub]] — Centralized problem-set roadmap organized into six thematic clusters:
  1. **Countability & Algebraic Numbers (Ex. 1–4):** Empty set subset axiom, countability of algebraic numbers, existence of transcendental reals, and uncountability of irrationals.
  2. **Limit Points, Interior, Closure & Metrics (Ex. 5–11):** Prescribed finite limit-point sets, closedness of $E'$, union/closure identities, limit points in $\mathbb{R}^2$, interior operator $E^\circ$, discrete metric topology, and the five candidate metrics $d_1, \dots, d_5$.
  3. **Compactness in $\mathbb{R}^1$ and $\mathbb{Q}$ (Ex. 12–16):** Direct open-cover proof for $\{0\} \cup \{1/n\}$, compact sets with countably infinite limit points, failing compactness in $(0,1)$ and $\mathbb{Q}$, and clopen-yet-noncompact $\{2 < p^2 < 3\} \subseteq \mathbb{Q}$.
  4. **Perfect Sets & Rational-Free Cantor Constructions (Ex. 17–18):** Compactness and perfection of $\{4,7\}$-decimals and an explicit binary-tree construction of a nonempty perfect subset of irrationals.
  5. **Connectedness Geometry (Ex. 19–21):** Separated sets vs. open/closed/sphere partitions, uncountability of nontrivial connected spaces, connectedness of $\overline{E}$ vs. counterexamples for $E^\circ$, and convexity in $\mathbb{R}^k$.
  6. **Separability, Heine–Borel Equivalence, Cantor–Bendixson & Baire Category (Ex. 22–30):** Separability of $\mathbb{R}^k$, countable bases, equivalence of limit-point compactness and compactness in general metric spaces, condensation points, closed decompositions, disjoint open intervals in $\mathbb{R}^1$, and the Baire Category Theorem.

---

## 7. Exam Preparation Toolkit, Examples, Visual Lab & PDF Downloads

* **Textbook Benchmarks (`2.5` & `2.21`):** [[rudin-ch2-examples-2-21-and-2-5]]
* **Interactive Open-Cover & Bisection Lab:** [[open-cover-and-bisection-visual-lab]]
* **Cheatsheet, 12 Golden Counterexamples & Steen–Seebach Metric Spaces Zoo Matrix:** [[ch08-exam-cheatsheet-and-counterexamples]] — includes the 10-space Steen–Seebach Zoo (`#2, #3, #28–31, #36, #38, #51, #108`) across seven topological properties plus Silvia's 12-blank quantifier drill.:sidenote[Use the cheatsheet's Zoo matrix after finishing the exercises to verify which properties survive outside Euclidean space and inside function spaces like C on 0 to 1.]
* **Simulated Midterm Exam (6 CBM MCQs + 6 T/F + 2 Proofs):** [[ch08-mock-midterm-exam]]
* **Baby Rudin Full Roadmap (`Ch 1–11`):** [[rudin-overview]]
* **Printable PDF Downloads:** [Complete Reader (EN PDF)](/downloads/complete-course-en-full.pdf), [Exam Cheatsheet (EN PDF)](/downloads/complete-course-en-cheatsheet.pdf), [Persian Full PDF](/downloads/complete-course-fa-full.pdf), [Persian Cheatsheet PDF](/downloads/complete-course-fa-cheatsheet.pdf)
