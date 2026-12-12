---
uid: MK-RXAQJV
kind: collection
subtype: index_hub
slug: ch07-exam-cheatsheet-and-counterexamples
status: canonical
schema_version: 2.0.0
lang: en
title_fa: چکیده‌نامهٔ امتحانی فصل ۱ رودین و بانک ۱۰ مثال نقض طلایی
title_en: Rudin Chapter 1 Exam Cheatsheet & 10 Golden Counterexamples
aliases:
  - Rudin Ch1 Exam Cheatsheet
  - Chapter 1 Counterexamples
slogan_fa: نقشهٔ یک‌صفحه‌ای استلزام‌های فصل ۱ رودین (اعداد حقیقی، مختلط و اقلیدسی) همراه با ۱۰ مثال نقض طلایی و آزمون تعاریف سوری
slogan_en: One-page implication graph of Rudin Chapter 1 theorems paired with 10 golden counterexamples and symbolic definition drills
msc_primary: '26-01'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: evaluate
bloom_knowledge: metacognitive
dok: 3
sources:
  - rudin-pma-3e#Chap1:p1-23
  - silvia-companion-1999#Ch1:p1-48
authors:
  - human:arsalan-dalvand
created: '2026-12-06T01:20:00Z'
updated: '2026-12-06T01:20:00Z'
rel_requires:
  - ch07-real-and-euclidean-spaces-handout
  - ordered-set-and-least-upper-bound-property
  - real-field-existence-theorem
  - archimedean-property-and-density-of-q
  - theorem-cauchy-schwarz-and-triangle-inequality
tags:
  - exam-prep
  - cheatsheet
  - counterexamples
  - rudin-ch1
---

:::abstract[How to Use This Exam Hub]
University midterms on Rudin Chapter 1 probe two core skills: knowing which results follow from the **ordered-field axioms alone** versus those requiring the **least-upper-bound property** (completeness), and refuting false converse or edge-case claims on sight. Review this implication map, equivalence table, and 10 golden counterexamples before taking [[ch07-mock-midterm-exam]].
:::

---

## 1. One-Page Theorem Implication Map (`Sec 1.1–1.38`)

```mermaid
flowchart TD
    Q["Gaps in Q (1.1): p^2 = 2"] --> OS["Ordered Set (1.5-1.9)"]
    OS --> LUB["LUB Property (1.10)"]
    LUB --> GLB["LUB => GLB (1.11)"]
    FO["Field + Order Axioms (1.12-1.18)"] --> R["Real Field R (1.19)"]
    LUB --> R
    DC["Dedekind Cuts (Appendix Steps 1-9)"] --> R
    R --> Arch["Archimedean & Density of Q (1.20)"]
    Arch --> Roots["Existence of n-th Roots (1.21)"]
    R --> Dec["Decimals & Extended Reals (1.22-1.23)"]
    R --> C["Complex Field C (1.24-1.33)"]
    C --> CSch["Complex Schwarz (1.35)"]
    R --> Rk["Euclidean R^k (1.36-1.37)"]
    Rk --> CS["Cauchy-Schwarz & Triangle (1.37)"]
```

:sidenote[Exam compass: everything up to Proposition 1.18 holds in every ordered field including Q, whereas Theorems 1.20 (Archimedean and density of Q) and 1.21 (nth roots) rely directly on the LUB property of R.]

---

## 2. Core Formulas & Equivalences Table

| Concept | Exact Formula / Criterion | Ambient Requirement | Core Reference |
| --- | --- | --- | --- |
| Least upper bound ($\alpha = \sup E$) | $x \le \alpha$ ($\forall x \in E$) and $\gamma < \alpha \implies \exists x \in E,\ x > \gamma$ | Ordered set $S$ with $E \neq \emptyset$ | [[ordered-set-and-least-upper-bound-property]] |
| LUB $\implies$ GLB duality | $\inf B = \sup L$, where $L = \{x \in S : x \le b\ \forall b \in B\}$ | Ordered set with LUB property | [[theorem-lub-implies-glb]] |
| $\varepsilon$-criterion for $\sup$ | $\beta = \sup E \iff \beta$ upper bound and $\forall \varepsilon > 0,\ \exists x \in E,\ x > \beta - \varepsilon$ | $\mathbb{R}$ ($E \neq \emptyset$) | [[pitfall-supremum-vs-maximum]] |
| Archimedean & density | $x > 0 \implies \exists n \in \mathbb{N},\ nx > y$; $x < y \implies \exists p \in \mathbb{Q},\ x < p < y$ | $\mathbb{R}$ (uses LUB!) | [[archimedean-property-and-density-of-q]] |
| Positive $n$-th roots | $y = \sup\{t > 0 : t^n < x\}$ satisfies $y^n = x$, unique $y > 0$ | $x > 0$ in $\mathbb{R}$, $n \in \mathbb{N}$ | [[theorem-existence-of-nth-roots]] |
| Complex modulus & triangle | $\lvert z \rvert = \sqrt{z\overline{z}}$, $\lvert z + w \rvert \le \lvert z \rvert + \lvert w \rvert$, $\bigl\lvert \lvert z \rvert - \lvert w \rvert \bigr\rvert \le \lvert z - w \rvert$ | $\mathbb{C}$ | [[complex-field-and-modulus]] |
| Complex Schwarz inequality | $\bigl\lvert \sum_{j=1}^n a_j \overline{b_j} \bigr\rvert^2 \le \bigl(\sum_{j=1}^n \lvert a_j \rvert^2\bigr)\bigl(\sum_{j=1}^n \lvert b_j \rvert^2\bigr)$ | $\mathbb{C}^n$ | [[theorem-complex-schwarz-inequality]] |
| Euclidean Cauchy–Schwarz & norm | $\lvert \mathbf{x} \cdot \mathbf{y} \rvert \le \lVert \mathbf{x} \rVert \lVert \mathbf{y} \rVert$, $\lVert \mathbf{x} + \mathbf{y} \rVert \le \lVert \mathbf{x} \rVert + \lVert \mathbf{y} \rVert$ | $\mathbb{R}^k$ | [[theorem-cauchy-schwarz-and-triangle-inequality]] |
| Dedekind cut axioms | $\alpha \neq \emptyset,\ \alpha \neq \mathbb{Q}$; downward closed; no $\max \alpha$ | Subsets of $\mathbb{Q}$ | [[dedekind-cuts-construction-of-r]] |

---

## 3. Ten Golden Counterexamples (Instant Refutation Bank)

Every item below refutes a recurring Chapter 1 midterm trap. Memorize both the **counterexample** and the **exact broken axiom or hypothesis**.

1. **False Claim:** *Every ordered field satisfies the least-upper-bound property.*
   * **Counterexample:** In $S = \mathbb{Q}$, the set $A = \{p \in \mathbb{Q} : p > 0,\ p^2 < 2\}$ is nonempty and bounded above (e.g. by $2$), yet has no supremum in $\mathbb{Q}$ ([[theorem-irrationality-of-sqrt2]], [[ordered-set-and-least-upper-bound-property]]).

2. **False Claim:** *The complex numbers $\mathbb{C}$ can be made into an ordered field (or dictionary order gives $\mathbb{C}$ the LUB property).*
   * **Counterexample:** In any ordered field, $z \neq 0 \implies z^2 > 0$ and $1 > 0 \implies -1 < 0$, contradicting $i^2 = -1$ ([[rudin-ch1-ex-08]]). Lexicographic order makes $\mathbb{C}$ an ordered set, yet $E = \{0 + bi : b \in \mathbb{R}\}$ is bounded above by $1 + 0i$ with no $\sup E$ ([[rudin-ch1-ex-09]]).

3. **False Claim:** *Every bounded-above subset of $\mathbb{R}$ has a least upper bound in $\mathbb{R}$.*
   * **Counterexample:** $E = \emptyset \subset \mathbb{R}$. Every $x \in \mathbb{R}$ vacuously satisfies $x \ge y$ for all $y \in \emptyset$, so $\emptyset$ is bounded above by every real number and has no *least* upper bound ([[pitfall-supremum-vs-maximum]]).

4. **False Claim:** *If $\alpha = \sup E$ exists in $\mathbb{R}$, then $\alpha \in E$ (or $\sup E = \max E$).*
   * **Counterexample:** $E = (0, 1) \subset \mathbb{R}$ or $E = \{1 - 1/n : n \in \mathbb{N}\}$ has $\sup E = 1 \notin E$, so $\max E$ does not exist ([[pitfall-supremum-vs-maximum]]).

5. **False Claim:** *Supremum always distributes over subtraction and products: $\sup(A - B) = \sup A - \sup B$ and $\sup(AB) = (\sup A)(\sup B)$.*
   * **Counterexample:** Take $A = [0, 1]$ and $B = [0, 2]$; then $\sup(A - B) = 1 = \sup A - \inf B \neq \sup A - \sup B = -1$ (cf. [[rudin-ch1-ex-05]]). For products with negative numbers, $A = B = [-2, -1]$ gives $\sup(AB) = 4 \neq (-1)(-1) = 1$.

6. **False Claim:** *In $\mathbb{R}^k$, equality $\lvert \mathbf{x} + \mathbf{y} \rvert = \lvert \mathbf{x} \rvert + \lvert \mathbf{y} \rvert$ holds whenever $\mathbf{x}, \mathbf{y}$ are linearly dependent.*
   * **Counterexample:** Take $\mathbf{x} = (1, 0)$ and $\mathbf{y} = (-1, 0)$ in $\mathbb{R}^2$. They are linearly dependent and give equality in Cauchy–Schwarz ($\lvert \mathbf{x}\cdot\mathbf{y} \rvert = 1 = \lvert \mathbf{x} \rvert \lvert \mathbf{y} \rvert$), yet $\lvert \mathbf{x} + \mathbf{y} \rvert = 0 \neq 2 = \lvert \mathbf{x} \rvert + \lvert \mathbf{y} \rvert$ because $\mathbf{x}\cdot\mathbf{y} = -1 < 0$ ([[theorem-cauchy-schwarz-and-triangle-inequality]], [[rudin-ch1-ex-15]]).

7. **False Claim:** *The extended real system $[-\infty, +\infty]$ is a field (or satisfies cancellation $a + c = b + c \implies a = b$).*
   * **Counterexample:** $1 + (+\infty) = 2 + (+\infty) = +\infty$ yet $1 \neq 2$, and $+\infty - (+\infty)$ as well as $0 \cdot (+\infty)$ are undefined ([[decimals-and-extended-real-system]], [[field-axioms-and-arithmetic-props]]).

8. **False Claim:** *Dropping Dedekind's "no largest element" axiom (III) destroys the least-upper-bound property before addition is affected.*
   * **Counterexample:** In [[rudin-ch1-ex-20]], cuts without property (III) still satisfy the LUB property (via set union $\bigcup \alpha$) and (A1)–(A4) with additive identity $0^\# = \{r \in \mathbb{Q} : r \le 0\}$, while additive inverses (A5) fail for $1^\# = \{r \in \mathbb{Q} : r \le 1\}$.

9. **False Claim:** *The Archimedean property follows from the ordered-field axioms alone without completeness.*
   * **Counterexample:** The field $\mathbb{R}(t)$ of rational functions ordered by positivity of the leading coefficient as $t \to +\infty$ is an ordered field in which $n \cdot 1 < t$ for every $n \in \mathbb{N}$ ([[archimedean-property-and-density-of-q]], [[ordered-field-and-order-props]]).

10. **False Claim:** *Every nonzero complex or real number has a unique $n$-th root satisfying $y^n = x$ (for $n \ge 2$).*
    * **Counterexample:** In $\mathbb{R}$, both $y = 2$ and $y = -2$ satisfy $y^2 = 4$; Rudin Theorem 1.21 guarantees uniqueness only among **positive** reals $y > 0$ ([[theorem-existence-of-nth-roots]]).

:sidenote[Trap alert: always separate ordered-field statements from LUB-dependent statements; non-Archimedean fields refute any claim trying to prove nx > y from axioms A, M, D, and order compatibility alone.]

---

## 4. Definition Literacy Check (`:cloze` Active Recall)

Silvia stresses that quantifiers in supremum, ordered-field, and density arguments flip order under negation. Let $S$ be an ordered set, $E \subseteq S$ nonempty, $F$ a field with strict order $<$, and $D \subseteq \mathbb{R}$. Fill in each symbolic definition and its exact negation below:

:::question[Six-Definition Symbolic & Negation Drill]{foldable}
1. **Bounded above ($E \subseteq S$ is bounded above in $S$):**
   * **Definition:** :cloze[$\exists \beta \in S,\ \forall x \in E \ (x \le \beta)$]{hint="some element of S dominates every element of E"}
   * **Negation ($E$ is not bounded above):** :cloze[$\forall \beta \in S,\ \exists x \in E \ (x > \beta)$]{hint="every candidate bound in S is strictly exceeded by some x in E"}
2. **Least upper bound ($\alpha = \sup E$ in $S$):**
   * **Definition:** :cloze[$(\forall x \in E,\ x \le \alpha) \land (\forall \gamma \in S,\ \gamma < \alpha \implies \exists x \in E \ (x > \gamma))$]{hint="alpha is an upper bound and no strictly smaller element of S bounds E above"}
   * **Negation ($\alpha \neq \sup E$):** :cloze[$(\exists x \in E,\ x > \alpha) \lor (\exists \gamma \in S,\ \gamma < \alpha \land \forall x \in E \ (x \le \gamma))$]{hint="either alpha is not an upper bound or a smaller element is already an upper bound"}
3. **Ordered field ($F$ satisfies order compatibility):**
   * **Definition:** :cloze[$(\forall x, y, z \in F,\ y < z \implies x + y < x + z) \land (\forall x, y \in F,\ x > 0 \land y > 0 \implies xy > 0)$]{hint="addition preserves < and products of positive elements are positive"}
   * **Negation ($F$ fails ordered-field compatibility):** :cloze[$(\exists x, y, z \in F,\ y < z \land x + y \ge x + z) \lor (\exists x, y \in F,\ x > 0 \land y > 0 \land xy \le 0)$]{hint="either translation fails or two positive elements have a nonpositive product"}
4. **Archimedean property (in $\mathbb{R}$):**
   * **Definition:** :cloze[$\forall x, y \in \mathbb{R},\ x > 0 \implies \exists n \in \mathbb{N} \ (nx > y)$]{hint="positive integer multiples of any x > 0 surpass any y"}
   * **Negation (non-Archimedean ordered field $F$):** :cloze[$\exists x, y \in F,\ x > 0 \land \forall n \in \mathbb{N} \ (nx \le y)$]{hint="some positive x has all natural multiples bounded above by y"}
5. **Dense subset ($D$ is dense in $\mathbb{R}$ in the order sense):**
   * **Definition:** :cloze[$\forall x, y \in \mathbb{R},\ x < y \implies \exists p \in D \ (x < p < y)$]{hint="every nonempty open segment (x, y) meets D"}
   * **Negation ($D$ is not dense in $\mathbb{R}$):** :cloze[$\exists x, y \in \mathbb{R},\ x < y \land \forall p \in D \ (p \le x \lor p \ge y)$]{hint="some nonempty open segment (x, y) is disjoint from D"}
6. **Complex Cauchy–Schwarz inequality (`1.35` in $\mathbb{C}^n$):**
   * **Definition:** :cloze[$\forall a_1, \dots, a_n, b_1, \dots, b_n \in \mathbb{C},\ \lvert \sum_{j=1}^n a_j \overline{b_j} \rvert^2 \le \left(\sum_{j=1}^n \lvert a_j \rvert^2\right)\left(\sum_{j=1}^n \lvert b_j \rvert^2\right)$]{hint="squared modulus of complex inner product is bounded by product of squared norms"}
   * **Negation (counterexample condition):** :cloze[$\exists a_1, \dots, a_n, b_1, \dots, b_n \in \mathbb{C},\ \lvert \sum_{j=1}^n a_j \overline{b_j} \rvert^2 > \left(\sum_{j=1}^n \lvert a_j \rvert^2\right)\left(\sum_{j=1}^n \lvert b_j \rvert^2\right)$]{hint="some pair of complex n-tuples strictly violates the norm-product bound"}
:::

:sidenote[Tip for exam speed: when negating an implication A => B, always write A and not B rather than A => not B; this single habit prevents most quantifier-negation errors on supremum and density questions.]

> **Final Exam Drill:** Proceed directly to [[ch07-mock-midterm-exam]] and test your speed and calibration with confidence-based marking.
