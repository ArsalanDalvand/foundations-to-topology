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
  - silvia-companion-1999#Ch3:p82-117
  - steen-seebach-topology#Chart:p194-203
authors:
  - human:arsalan-dalvand
created: '2026-12-04T16:30:00Z'
updated: '2026-12-06T10:45:00Z'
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
University midterms on Rudin Chapter 2 test two things above all: knowing which theorem implies which in general metric spaces versus $\mathbb{R}^k$, and spotting false converses instantly via clean counterexamples. Keep this implication diagram, the 12 counterexamples, and the 10-space Steen–Seebach matrix beside you during rapid review before taking [[ch08-mock-midterm-exam]].
:::

**In plain terms:** General metric spaces drop Heine–Borel, whereas $\mathbb{R}^k$ uses completeness to lock compactness, limit-point compactness, and closed-plus-bounded together. Most exam traps swap an arbitrary metric space for $\mathbb{R}^k$, or flip an implication into its false converse.:sidenote[When checking any True/False midterm claim, test three quick suspects first: the infinite discrete space, the rationals Q, and the Cantor set P.]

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

---

## 4. Symbolic Definition & Negation Literacy Check (Silvia Exam Method)

Silvia emphasizes that most midterm errors come from mistranslating quantifier order when negating a topological definition. Let $(X, d)$ be a metric space, let $A, B, K, P \subseteq X$, let $p_0 \in X$, and let $\mathcal{C}(K)$ denote the collection of all open covers $\{G_\alpha\}_{\alpha \in \Lambda}$ of $K$. Fill in both the exact quantified definition and its quantifier-flipped negation for each core Chapter 2 concept:

:::question[Six-Definition Quantifier & Negation Drill (Silvia Ch. 3, pp. 82–117)]{foldable}
1. **Limit point ($p_0$ is a limit point of $A$):**
   * **Definition:** :cloze[$\forall r > 0,\ \exists q \in A \ (q \neq p_0 \land q \in N_r(p_0))$]{hint="every neighborhood of p_0 contains a point of A distinct from p_0"}
   * **Negation ($p_0 \notin A'$):** :cloze[$\exists r > 0,\ \forall q \in A \ (q = p_0 \lor q \notin N_r(p_0))$]{hint="some neighborhood of p_0 avoids all points of A except possibly p_0"}
2. **Open set ($A$ is open in $X$):**
   * **Definition:** :cloze[$\forall p \in A,\ \exists r > 0 \ (N_r(p) \subseteq A)$]{hint="every point of A is an interior point"}
   * **Negation ($A$ is not open):** :cloze[$\exists p \in A,\ \forall r > 0 \ (N_r(p) \cap A^c \neq \emptyset)$]{hint="some point in A has no neighborhood inside A"}
3. **Closed set ($A$ is closed in $X$):**
   * **Definition:** :cloze[$\forall p \in X \ (p \in A' \implies p \in A)$]{hint="A contains all of its limit points"}
   * **Negation ($A$ is not closed):** :cloze[$\exists p \in X \ (p \in A' \land p \notin A)$]{hint="A omits at least one of its limit points"}
4. **Compact set ($K$ is compact in $X$):**
   * **Definition:** :cloze[$\forall \{G_\alpha\}_{\alpha \in \Lambda} \in \mathcal{C}(K),\ \exists n \in \mathbb{N},\ \exists \alpha_1, \dots, \alpha_n \in \Lambda \ (K \subseteq \bigcup_{i=1}^n G_{\alpha_i})$]{hint="every open cover has a finite subcover"}
   * **Negation ($K$ is not compact):** :cloze[$\exists \{G_\alpha\}_{\alpha \in \Lambda} \in \mathcal{C}(K),\ \forall n \in \mathbb{N},\ \forall \alpha_1, \dots, \alpha_n \in \Lambda \ (K \not\subseteq \bigcup_{i=1}^n G_{\alpha_i})$]{hint="some open cover has no finite subcover"}
5. **Separated sets ($A, B$ are separated in $X$):**
   * **Definition:** :cloze[$(A \cap \overline{B} = \emptyset) \land (\overline{A} \cap B = \emptyset)$]{hint="neither set intersects the closure of the other"}
   * **Negation ($A, B$ are not separated):** :cloze[$(A \cap \overline{B} \neq \emptyset) \lor (\overline{A} \cap B \neq \emptyset)$]{hint="De Morgan flips conjunction to disjunction"}
6. **Perfect set ($P$ is perfect in $X$):**
   * **Definition:** :cloze[$(P' \subseteq P) \land (P \subseteq P')$]{hint="P is closed and every point of P is a limit point of P"}
   * **Negation ($P$ is not perfect):** :cloze[$(P' \not\subseteq P) \lor (P \not\subseteq P')$]{hint="either P is not closed or P has an isolated point"}
:::

---

## 5. Metric Spaces Zoo Matrix (Steen–Seebach Counterexamples)

The table below compiles 10 benchmark spaces from Steen & Seebach (*Counterexamples in Topology*, 2nd ed., General Reference Chart pp. 194–201) across seven core properties tested in Rudin Chapter 2 and beyond.:sidenote[Watch the sharp separations: Q and R minus Q share every listed property except topological completeness, while Hilbert space l^2 and the Hilbert cube differ solely on compactness and local compactness.]

| Space (Steen–Seebach `#`) | Metrizable | Topol. Complete | Compact | Locally Compact | Connected | Separable | Second Countable |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `#2` Countable Discrete ($\mathbb{N}$) | Yes | Yes | No | Yes | No | Yes | Yes |
| `#3` Uncountable Discrete ($\mathbb{R}_{\text{disc}}$) | Yes | Yes | No | Yes | No | No | No |
| `#28` Euclidean $\mathbb{R}$ ($d = \lvert x - y \rvert$) | Yes | Yes | No | Yes | Yes | Yes | Yes |
| `#29` Cantor Set $P \subseteq [0, 1]$ | Yes | Yes | Yes | Yes | No | Yes | Yes |
| `#30` Rationals $\mathbb{Q} \subseteq \mathbb{R}$ | Yes | No | No | No | No | Yes | Yes |
| `#31` Irrationals $\mathbb{R} \setminus \mathbb{Q} \subseteq \mathbb{R}$ | Yes | Yes | No | No | No | Yes | Yes |
| `#36` Hilbert Space $\ell^2$ | Yes | Yes | No | No | Yes | Yes | Yes |
| `#38` Hilbert Cube $[0, 1]^\omega$ | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| `#51` Sorgenfrey Line $\mathbb{R}_\ell$ | No | No | No | No | No | Yes | No |
| `#108` $C[0, 1]$ (sup norm $d_\infty$) | Yes | Yes | No | No | Yes | Yes | Yes |

* **Key diagnostic takeaways from the Zoo:**
  * **Metric $\implies$ Second Countable fails without separability:** Compare `#2` Countable Discrete (separable, second countable) with `#3` Uncountable Discrete (metrizable, locally compact, yet neither separable nor second countable; cf. [[rudin-ch2-ex-23]]).
  * **Complete + Separable + Connected $\not\Rightarrow$ Locally Compact:** Both `#36` $\ell^2$ and `#108` $C[0, 1]$ are complete, separable, and connected infinite-dimensional metric spaces whose closed unit balls are **not** compact; `#38` $[0, 1]^\omega$ restores compactness.
  * **Topologically Complete $\not\Rightarrow$ Complete in the inherited metric:** `#31` $\mathbb{R} \setminus \mathbb{Q}$ is incomplete under $\lvert x - y \rvert$, yet topologically complete ($G_\delta$ in $\mathbb{R}$), whereas `#30` $\mathbb{Q}$ is not even topologically complete.
  * **Separable + First Countable $\not\Rightarrow$ Second Countable or Metrizable:** `#51` Sorgenfrey Line $\mathbb{R}_\ell$ shows why metrizability is genuinely needed in [[rudin-ch2-ex-23]].:sidenote[Every metric space in the Zoo is first countable and normal; Sorgenfrey R_l is normal and separable yet fails second countability and metrizability.]

> **Final Exam Drill:** Proceed directly to [[ch08-mock-midterm-exam]] and test your timing with confidence-based marking.
