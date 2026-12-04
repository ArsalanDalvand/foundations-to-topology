---
uid: MK-Y4TS42
kind: collection
subtype: index_hub
slug: ch08-exam-cheatsheet-and-counterexamples
status: canonical
schema_version: 2.0.0
lang: en
title_fa: چکیده‌نامهٔ امتحانی فصل ۲ رودین و بانک ۱۲ مثال نقض طلایی
title_en: Rudin Chapter 2 Exam Cheatsheet & 12 Golden Counterexamples
aliases:
  - Rudin Ch2 Exam Cheatsheet
  - Chapter 2 Counterexamples
slogan_fa: نقشهٔ یک‌صفحه‌ای کل روابط توپولوژیکی فصل ۲ رودین همراه با ۱۲ مثال نقض استاندارد برای سؤالات درست/نادرست امتحان
slogan_en: One-page implication graph of Rudin Chapter 2 theorems paired with 12 golden counterexamples for True/False and proof-vs-refute exams
msc_primary: '54-02'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: evaluate
bloom_knowledge: metacognitive
dok: 3
sources:
  - rudin-pma-3e#Chap2:p24-46
authors:
  - human:arsalan-dalvand
created: '2026-12-04T16:30:00Z'
updated: '2026-12-04T16:30:00Z'
rel_requires:
  - ch08-rudin-basic-topology-handout
  - theorem-heine-borel
  - theorem-connected-subsets-of-r
tags:
  - exam-prep
  - cheatsheet
  - counterexamples
  - rudin-ch2
---

:::abstract[How to Use This Exam Hub]
University midterms on Rudin Chapter 2 test two things above all: knowing which theorem implies which in general metric spaces versus $\mathbb{R}^k$, and spotting false converses instantly via clean counterexamples. Keep this implication diagram and the 12 counterexamples beside you during rapid review before taking [[ch08-mock-midterm-exam]].
:::

---

## 1. One-Page Theorem Implication Map (`Sec 2.15–2.47`)

```mermaid
flowchart TD
    M["Metric Space (X, d)"] --> Open["Open / Closed (2.18–2.24)"]
    Open --> Closure["Closure = E U E' (2.26–2.28)"]
    Open --> Rel["Relative Openness (2.30)"]
    M --> Comp["Compact (Open Cover Def 2.32)"]
    Comp --> Closed["Compact => Closed + Bounded (2.34 & Ex. 2.16)"]
    Comp --> Int["Nested Compact Intersection Nonempty (2.36)"]
    Comp --> LimPt["Infinite Subset Has Limit Pt (2.37)"]
    Rk["Euclidean Space R^k"] --> KCell["k-Cells Are Compact (2.40)"]
    KCell --> HB["Heine-Borel (2.41): Closed + Bounded <=> Compact <=> Limit-Pt Compact"]
    HB --> BW["Bolzano-Weierstrass (2.42): Bounded Infinite => Limit Pt"]
    Comp --> Perf["Nonempty Compact + Perfect => Uncountable (2.43)"]
    Perf --> Cantor["Cantor Set P (2.44): Compact, Perfect, Uncountable, No Intervals"]
    M --> Conn["Connectedness (2.45): Not Union of Two Separated Sets"]
    Conn --> RConn["In R^1 (2.47): Connected <=> Interval / Convex"]
```

---

## 2. Core Formulas & Equivalence Shortcuts

| Concept | Exact Formula / Criterion | Ambient Requirement | Core Reference |
| --- | --- | --- | --- |
| Compactness | Every open cover $\{G_\alpha\}$ admits a finite subcover | Any metric space | [[open-covers-and-compact-sets]] |
| Closed subset of compact | $F$ closed in $X$ and $F \subseteq K$ ($K$ compact) $\implies F$ compact | Any metric space | [[closed-subsets-of-compact-sets]] |
| Heine–Borel equivalence | $K$ closed & bounded $\iff$ $K$ compact $\iff$ every infinite $E \subseteq K$ has $E' \cap K \ne \emptyset$ | $\mathbb{R}^k$ only! | [[theorem-heine-borel]] |
| Relative openness | $E \subseteq Y \subseteq X$ is open in $Y$ $\iff E = Y \cap G$ ($G$ open in $X$) | Any metric space | [[relative-openness-in-subspaces]] |
| Connectedness in $\mathbb{R}^1$ | $E \subseteq \mathbb{R}^1$ connected $\iff$ whenever $x,y \in E$ and $x < z < y$, $z \in E$ | $\mathbb{R}^1$ only! | [[theorem-connected-subsets-of-r]] |
| Cantor set $P$ | $P = \bigcap_{n=1}^\infty E_n$, $\lvert P \rvert = \mathfrak{c}$, $P' = P$, $P^\circ = \emptyset$, total length $0$ | $\mathbb{R}^1$ | [[cantor-set-construction-and-properties]] |

---

## 3. Twelve Golden Counterexamples (Instant Refutation Bank)

Every item below refutes a standard false midterm claim. Know both the **set/space** and the **exact broken step**.

1. **False Claim:** *Every closed and bounded set in a metric space is compact.*
   * **Counterexample:** Infinite discrete space $X$ with $d(x,y)=1$ ($x\neq y$), or closed unit sphere in $\mathbb{Q}$ via $S = \{q \in \mathbb{Q} : 2 < q^2 < 3\}$ ([[pitfall-closed-bounded-not-compact]], [[rudin-ch2-ex-16]]).
   * **Why it breaks:** Open cover by singleton balls $\big\{\{x\}\big\}_{x \in X}$ has no finite subcover.

2. **False Claim:** *Every subset that is not open must be closed.*
   * **Counterexample:** $[0, 1) \subseteq \mathbb{R}^1$ or $\mathbb{Q} \subseteq \mathbb{R}^1$ ([[pitfall-open-closed-and-ball-closure]]).
   * **Why it breaks:** Not open (boundary point $0$ or density of $\mathbb{R}\setminus\mathbb{Q}$); not closed ($1 \in E'\setminus E$).

3. **False Claim:** *Only $\emptyset$ and $X$ can be both open and closed (clopen).*
   * **Counterexample:** In $Y = \mathbb{Q}$, $(-\sqrt{2}, \sqrt{2}) \cap \mathbb{Q} = [-\sqrt{2}, \sqrt{2}] \cap \mathbb{Q}$ is nontrivial clopen ([[relative-openness-in-subspaces]]).

4. **False Claim:** *The closure of $B_r(x)$ is always $\{y : d(x,y) \le r\}$.*
   * **Counterexample:** In discrete $X$ with $|X| \ge 2$, $\overline{B_1(x)} = \{x\} \neq \{y : d(x,y) \le 1\} = X$ ([[pitfall-open-closed-and-ball-closure]]).

5. **False Claim:** *An infinite intersection of open sets is open, or an infinite union of closed sets is closed.*
   * **Counterexample:** $\bigcap_{n=1}^\infty (-1/n, 1/n) = \{0\}$ (closed, not open); $\bigcup_{n=1}^\infty [1/n, 1] = (0, 1]$ (not closed) ([[open-closed-duality-and-arbitrary-unions]]).

6. **False Claim:** *A nested decreasing sequence of nonempty closed (or bounded) sets has nonempty intersection.*
   * **Counterexample:** $F_n = [n, \infty)$ (closed, unbounded $\implies \bigcap F_n = \emptyset$), or $G_n = (0, 1/n)$ (bounded, non-closed $\implies \bigcap G_n = \emptyset$) ([[cantor-intersection-theorem-compact]]).

7. **False Claim:** *Every bounded infinite set in a general metric space has a limit point.*
   * **Counterexample:** Infinite discrete space $X$: bounded ($\operatorname{diam} \le 1$), infinite, yet $X' = \emptyset$ ([[infinite-subsets-of-compact-sets]]).

8. **False Claim:** *Every subset with infinitely many points has uncountably many limit points, or every uncountable set is perfect.*
   * **Counterexample:** $\{1/n : n \in \mathbb{N}\}$ has a single limit point $\{0\}$; $[0, 1] \cup \{2\}$ is uncountable and closed, yet $2$ is isolated so not perfect ([[theorem-uncountability-of-perfect-sets]]).

9. **False Claim:** *No uncountable subset of $\mathbb{R}^1$ can have zero interior or contain no intervals.*
   * **Counterexample:** The Cantor set $P$ ([[cantor-set-construction-and-properties]]) is uncountable, compact, and perfect, yet contains no segment.

10. **False Claim:** *$(A \cup B)' = A' \cup B'$ fails, or $(A \cap B)' = A' \cap B'$ holds.*
    * **Counterexample:** $(A \cup B)' = A' \cup B'$ is TRUE ([[rudin-ch2-ex-06]]), whereas $A = (0, 1)$ and $B = (1, 2)$ satisfy $A \cap B = \emptyset \implies (A\cap B)' = \emptyset \neq \{1\} = A' \cap B'$.

11. **False Claim:** *Connected sets in $\mathbb{R}^2$ remain connected under intersection, or closures of connected sets have connected interiors.*
    * **Counterexample:** In $\mathbb{R}^2$, two circles intersecting at two antipodal points have disconnected intersection (cf. [[rudin-ch2-ex-19]]).

12. **False Claim:** *In a separable metric space, every subset without condensation points can be uncountable.*
    * **Counterexample:** [[rudin-ch2-ex-27]] and [[rudin-ch2-ex-28]] prove that every uncountable subset of a separable metric space has uncountably many condensation points.

> **Final Exam Drill:** Proceed directly to [[ch08-mock-midterm-exam]] and test your timing with confidence-based marking.
