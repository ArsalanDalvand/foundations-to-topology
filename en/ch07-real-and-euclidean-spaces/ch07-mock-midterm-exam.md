---
uid: MK-06TDZ6
kind: collection
subtype: problem_set
slug: ch07-mock-midterm-exam
status: canonical
schema_version: 2.0.0
lang: en
title_fa: آزمون شبیه‌ساز میان‌ترم فصل ۱ رودین — ۶ پرسش تعاملی + ۶ درست/نادرست + ۲ برهان
title_en: Rudin Chapter 1 Mock Midterm Exam (6 CBM Quizzes + 6 T/F + 2 Proofs)
aliases:
  - Rudin Chapter 1 Mock Exam
  - Real and Euclidean Spaces Practice Test
slogan_fa: شبیه‌ساز کامل امتحان میان‌ترم فصل ۱ رودین با خودآزمایی مبتنی بر اطمینان (CBM)، گزاره‌های درست/نادرست و دو برهان ساختاریافته
slogan_en: Realistic 75-minute university midterm simulation for Rudin Chapter 1 featuring 6 CBM interactive MCQs, 6 True/False items, and 2 guided proofs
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
authors:
  - human:arsalan-dalvand
created: '2026-12-06T01:20:00Z'
updated: '2026-12-06T01:20:00Z'
rel_requires:
  - ch07-exam-cheatsheet-and-counterexamples
  - real-field-existence-theorem
  - theorem-cauchy-schwarz-and-triangle-inequality
tags:
  - mock-exam
  - quiz
  - rudin-ch1
  - cbm
---

:::abstract[Mock Midterm Protocol (75 Minutes Suggested)]
Attempt all three parts under exam conditions before consulting [[ch07-exam-cheatsheet-and-counterexamples]]. First answer the 6 confidence-based interactive questions (Part I), then write explicit proofs or counterexamples for the 6 True/False statements (Part II) and the 2 structured proofs (Part III) before opening any solution drawer.
:::

---

## Part I. Interactive Confidence-Based Questions (6 × 5 pts)

### Question 1 — Field & Order Axioms (`Sec 1.14–1.18`)

```quiz
id: rudin-ch1-mock-q1
cbm: true
prompt: 'Let $F$ be an ordered field with additive identity $0$ and multiplicative identity $1$. Which statement holds in EVERY ordered field $F$ without assuming the least-upper-bound property?'
options:
  - text: '$-(-x) = x$, $0x = 0$, and $-1 < 0 < 1$.'
    correct: true
    feedback: 'Correct! Both arithmetic identities follow from field axioms (Rudin Prop. 1.14 and 1.16), and 1 = 1^2 > 0 implies -1 < 0 by Prop. 1.18.'
  - text: 'Every nonempty bounded-above subset of $F$ has a least upper bound in $F$.'
    correct: false
    feedback: 'False! Q is an ordered field yet lacks the least-upper-bound property at {p in Q : p^2 < 2}.'
  - text: 'For every $x > 0$ in $F$, there exists $n \in \mathbb{N}$ such that $n \cdot 1 > x$.'
    correct: false
    feedback: 'False! Non-Archimedean ordered fields such as rational functions R(t) satisfy all ordered-field axioms while failing the Archimedean property.'
  - text: 'Every positive element $x \in F$ has a square root $y \in F$ with $y^2 = x$.'
    correct: false
    feedback: 'False! In the ordered field Q, 2 > 0 has no square root.'
```

### Question 2 — Supremum, Infimum, and Membership (`Sec 1.7–1.11`)

```quiz
id: rudin-ch1-mock-q2
cbm: true
prompt: 'Let $S$ be an ordered set with the least-upper-bound property, and let $E \subseteq S$ be nonempty and bounded below. Which statement is ALWAYS true?'
options:
  - text: '$\inf E$ exists in $S$ and $\inf E \in E$.'
    correct: false
    feedback: 'False! The infimum exists by Rudin Theorem 1.11, but it need not belong to E (for example E = (0, 1) has inf E = 0 not in E).'
  - text: '$\inf E$ exists in $S$, equals $\sup L$ where $L = \{x \in S : x \le y\ \forall y \in E\}$, and satisfies $\inf E \le \sup E$ whenever $E$ is also bounded above.'
    correct: true
    feedback: 'Correct! Rudin Theorem 1.11 constructs inf E = sup L in S, and since E is nonempty any x in E gives inf E <= x <= sup E.'
  - text: '$E$ must also be bounded above in $S$.'
    correct: false
    feedback: 'False! E = [0, infinity) in R is bounded below by 0 and not bounded above.'
  - text: 'If $\alpha \in S$ satisfies $\alpha \le x$ for all $x \in E$, then $\alpha = \inf E$.'
    correct: false
    feedback: 'False! That makes alpha a lower bound, not necessarily the greatest lower bound.'
```

### Question 3 — Archimedean Property and Density (`Sec 1.20`)

```quiz
id: rudin-ch1-mock-q3
cbm: true
prompt: 'In Rudin Theorem 1.20(b), to find a rational number $p = m/n$ strictly between real numbers $x < y$, we first choose $n \in \mathbb{N}$ such that $n(y - x) > 1$, and then choose integers $m_1, m_2$ bounding $nx$. Which step makes $n$ and $m$ exist?'
options:
  - text: 'Only the well-ordering of $\mathbb{Z}$, without using completeness of $\mathbb{R}$.'
    correct: false
    feedback: 'Incorrect! Choosing n with n(y - x) > 1 uses the Archimedean property (1.20a), which is proved from the LUB property of R.'
  - text: 'The Archimedean property produces $n$ with $n(y - x) > 1$ and integers $m_1, m_2$ with $-m_2 < nx < m_1$; taking the least integer $m$ with $m > nx$ yields $m - 1 \le nx < m < ny$.'
    correct: true
    feedback: 'Correct! Combining nx < m <= nx + 1 < nx + n(y - x) = ny and dividing by n gives x < m/n < y.'
  - text: 'Taking $n = 1$ and setting $m$ to be the integer part of $(x + y)/2$.'
    correct: false
    feedback: 'False! If y - x <= 1, say x = 0.1 and y = 0.2, no integer lies between x and y.'
  - text: 'Applying Theorem 1.21 to extract an $n$-th root of $y - x$.'
    correct: false
    feedback: 'No roots are needed; Theorem 1.20 precedes Theorem 1.21 in Rudin.'
```

### Question 4 — Existence of $n$-th Roots (`Sec 1.21`)

```quiz
id: rudin-ch1-mock-q4
cbm: true
prompt: 'In Rudin Theorem 1.21, let $x > 0$, $n \in \mathbb{N}$, $E = \{t > 0 : t^n < x\}$, and $y = \sup E$. How does Rudin rule out $y^n < x$?'
options:
  - text: 'By applying the intermediate value theorem to $f(t) = t^n - x$.'
    correct: false
    feedback: 'Rudin proves Theorem 1.21 in Chapter 1 before continuity and the intermediate value theorem appear in Chapter 4.'
  - text: 'By picking $0 < h < 1$ with $h < (x - y^n) / (n(y + 1)^{n-1})$ so that $(y + h)^n - y^n < hn(y + 1)^{n-1} < x - y^n$, giving $y + h \in E$.'
    correct: true
    feedback: 'Correct! Using b^n - a^n < (b - a)n b^{n-1} with a = y and b = y + h < y + 1 places y + h in E, contradicting y = sup E.'
  - text: 'By setting $h = (x - y^n) / n$ regardless of whether $y + 1$ is large.'
    correct: false
    feedback: 'False! Without dividing by n(y + 1)^{n-1}, (y + h)^n - y^n can exceed x - y^n when y > 1.'
  - text: 'By constructing a Dedekind cut specifically for $x^{1/n}$ inside $E$.'
    correct: false
    feedback: 'Rudin works purely from the LUB property of R via y = sup E and the binomial inequality.'
```

### Question 5 — Complex Field, Modulus, and Order (`Sec 1.24–1.33`)

```quiz
id: rudin-ch1-mock-q5
cbm: true
prompt: 'Let $z, w \in \mathbb{C}$ be complex numbers. Which identity or inequality holds in general?'
options:
  - text: '$z^2 \ge 0$ for every $z \in \mathbb{C}$, so $\mathbb{C}$ is an ordered field.'
    correct: false
    feedback: 'False! i^2 = -1 < 0 shows C cannot be an ordered field.'
  - text: '$\lvert z + w \rvert^2 + \lvert z - w \rvert^2 = \lvert z \rvert^2 + \lvert w \rvert^2$.'
    correct: false
    feedback: 'False! Missing factor of 2 on the right-hand side; expanding (z + w)(bar z + bar w) + (z - w)(bar z - bar w) gives 2|z|^2 + 2|w|^2.'
  - text: '$\bigl\lvert \lvert z \rvert - \lvert w \rvert \bigr\rvert \le \lvert z - w \rvert$ and $\lvert z w \rvert = \lvert z \rvert \lvert w \rvert$.'
    correct: true
    feedback: 'Correct! Both the reverse triangle inequality (Rudin Ex. 1.13) and multiplicativity of the modulus (Rudin 1.33c) hold for all z, w in C.'
  - text: '$\operatorname{Re}(z) \le \lvert z \rvert$ fails when $\operatorname{Re}(z) < 0$.'
    correct: false
    feedback: 'False! Re(z) <= |Re(z)| <= |z| holds for all z in C, including negative real parts.'
```

### Question 6 — Cauchy–Schwarz Equality & Euclidean $\mathbb{R}^k$ (`Sec 1.35–1.37`)

```quiz
id: rudin-ch1-mock-q6
cbm: true
prompt: 'For nonzero vectors $\mathbf{x}, \mathbf{y} \in \mathbb{R}^k$, when does equality $\lvert \mathbf{x} \cdot \mathbf{y} \rvert = \lvert \mathbf{x} \rvert \lvert \mathbf{y} \rvert$ hold?'
options:
  - text: 'If and only if $\mathbf{x}$ and $\mathbf{y}$ are orthogonal ($\mathbf{x} \cdot \mathbf{y} = 0$).'
    correct: false
    feedback: 'False! Orthogonal nonzero vectors give 0 = |x . y| < |x| |y|.'
  - text: 'If and only if there exists a scalar $c \in \mathbb{R}$ such that $\mathbf{x} = c\mathbf{y}$ (equivalently $\mathbf{x}$ and $\mathbf{y}$ are linearly dependent).'
    correct: true
    feedback: 'Correct! In Rudin Proof 1.35/1.37, |x - t y|^2 = 0 at t = (x . y)/|y|^2 forces x = t y.'
  - text: 'Only when $\mathbf{x} = c\mathbf{y}$ with $c > 0$.'
    correct: false
    feedback: 'Watch out! c > 0 is needed for |x + y| = |x| + |y|, whereas |x . y| = |x||y| also holds for c < 0.'
  - text: 'If and only if $\lvert \mathbf{x} \rvert = \lvert \mathbf{y} \rvert$.'
    correct: false
    feedback: 'False! Equal-length orthogonal vectors (1, 0) and (0, 1) have |x . y| = 0 < 1.'
```

:sidenote[CBM tip: on Rudin questions, distinguish carefully between strict collinearity (c nonzero, any sign) for Cauchy-Schwarz equality and nonnegative collinearity (c >= 0) for triangle-inequality equality.]

---

## Part II. True / False — Prove or Give an Explicit Counterexample (6 × 7 pts)

Write complete reasoning for each statement before opening the solution drawer below.

1. **Statement T1:** Every nonempty bounded-below subset of an ordered set with the least-upper-bound property has an infimum in that set.
2. **Statement T2:** If $E \subset \mathbb{R}$ is nonempty and bounded above and $\alpha = \sup E$, then $\alpha \in E$.
3. **Statement T3:** Between any two real numbers $x < y$, there exists at least one irrational number as well as at least one rational number.
4. **Statement T4:** The set $\mathbb{C}$ can be equipped with a strict order relation $<$ satisfying the axioms of an ordered set, even though no order makes $\mathbb{C}$ an ordered field.
5. **Statement T5:** For any nonempty bounded subsets $A, B \subset \mathbb{R}$, we have $\sup(AB) = (\sup A)(\sup B)$, where $AB = \{ab : a \in A,\ b \in B\}$.
6. **Statement T6:** In $\mathbb{R}^k$, $\lvert \mathbf{x} + \mathbf{y} \rvert = \lvert \mathbf{x} \rvert + \lvert \mathbf{y} \rvert$ holds if and only if $\mathbf{x}$ and $\mathbf{y}$ are linearly dependent.

:::success[Solutions for Part II (T1–T6)]{foldable}
1. **T1 — TRUE.** Proved in [[theorem-lub-implies-glb]] (Rudin Theorem 1.11): the set $L$ of lower bounds of $B$ is nonempty (since $B$ is bounded below) and bounded above by every $b \in B$ (since $B \neq \emptyset$); hence $\alpha = \sup L$ exists in $S$ and satisfies $\alpha = \inf B$.
2. **T2 — FALSE.** Take $E = (0, 1) \subset \mathbb{R}$. It is nonempty and bounded above, and $\sup E = 1$, yet $1 \notin E$ ([[pitfall-supremum-vs-maximum]]).
3. **T3 — TRUE.** Density of $\mathbb{Q}$ ([[archimedean-property-and-density-of-q]]) gives a rational $p$ with $x < p < y$. Applying the same theorem to $x - \sqrt{2} < y - \sqrt{2}$ yields $q \in \mathbb{Q}$ with $x - \sqrt{2} < q < y - \sqrt{2}$, so $q + \sqrt{2}$ lies in $(x, y)$ and is irrational by [[theorem-irrationality-of-sqrt2]] and [[rudin-ch1-ex-01]].
4. **T4 — TRUE.** The dictionary (lexicographic) order $(a, b) < (c, d) \iff a < c$ or ($a = c$ and $b < d$) satisfies irreflexivity, trichotomy, and transitivity (making $\mathbb{C}$ an ordered set), whereas [[rudin-ch1-ex-08]] proves no order makes $\mathbb{C}$ an ordered field (and [[rudin-ch1-ex-09]] shows dictionary order lacks the LUB property).
5. **T5 — FALSE.** Take $A = B = [-2, -1]$. Then $\sup A = \sup B = -1$, so $(\sup A)(\sup B) = 1$, whereas $AB = [1, 4]$ has $\sup(AB) = 4$.
6. **T6 — FALSE.** Take $\mathbf{x} = (1, 0)$ and $\mathbf{y} = (-1, 0)$ in $\mathbb{R}^2$. They are linearly dependent ($\mathbf{y} = -\mathbf{x}$), yet $\lvert \mathbf{x} + \mathbf{y} \rvert = 0 \neq 2 = \lvert \mathbf{x} \rvert + \lvert \mathbf{y} \rvert$. Equality in the triangle inequality holds iff $\mathbf{x}\cdot\mathbf{y} = \lvert \mathbf{x} \rvert \lvert \mathbf{y} \rvert$, meaning one vector is a **nonnegative** scalar multiple of the other ([[theorem-cauchy-schwarz-and-triangle-inequality]], [[rudin-ch1-ex-15]]).
:::

---

## Part III. Full Guided Exam Proofs (2 × 14 pts)

### Problem P1 — Additivity of Suprema: $\sup(A + B) = \sup A + \sup B$

Let $A, B \subset \mathbb{R}$ be nonempty bounded-above subsets of $\mathbb{R}$, and define $A + B = \{a + b : a \in A,\ b \in B\}$. Using the completeness of $\mathbb{R}$ and the $\varepsilon$-characterization of the supremum, prove that $\sup(A + B)$ exists and equals $\sup A + \sup B$.

::::::success[Model Solution for P1]{foldable}

:::::proof[Proof that sup(A + B) = sup A + sup B]{#proof-p1}

::::step[Step 1: Verify Existence and Establish the Upper Bound]{#step-p1-1 cites="ordered-set-and-least-upper-bound-property,real-field-existence-theorem"}
Because $A$ and $B$ are nonempty and bounded above in $\mathbb{R}$, completeness gives finite real numbers $\alpha = \sup A$ and $\beta = \sup B$. For any $c \in A + B$, we can write $c = a + b$ with $a \in A$ and $b \in B$. Since $a \le \alpha$ and $b \le \beta$, adding inequalities in the ordered field $\mathbb{R}$ yields $a + b \le \alpha + \beta$. Also $A + B \neq \emptyset$ because $A$ and $B$ are nonempty, so $\sup(A + B)$ exists in $\mathbb{R}$ and satisfies $\sup(A + B) \le \alpha + \beta$.
::::

::::step[Step 2: Prove the Reverse Inequality via Epsilon-Half Witnesses]{#step-p1-2 uses="step-p1-1" cites="pitfall-supremum-vs-maximum,ordered-field-and-order-props" proves="G1"}
Let $\varepsilon > 0$ be arbitrary. Because $\alpha - \varepsilon/2 < \alpha = \sup A$, there exists $a \in A$ such that $a > \alpha - \varepsilon/2$. Similarly, because $\beta - \varepsilon/2 < \beta = \sup B$, there exists $b \in B$ such that $b > \beta - \varepsilon/2$. Adding these two strict inequalities gives $a + b \in A + B$ satisfying

$$
a + b > (\alpha + \beta) - \varepsilon.
$$

Thus no number smaller than $\alpha + \beta$ can be an upper bound of $A + B$, forcing $\sup(A + B) \ge \alpha + \beta$. Combining both inequalities gives $\sup(A + B) = \sup A + \sup B$. $\blacksquare$

:::warrant[Why split epsilon into epsilon/2?]
Two independent supremum witnesses $a \in A$ and $b \in B$ contribute additive errors that sum when forming $a + b$; giving each witness budget $\varepsilon/2$ keeps the total deficit strictly below $\varepsilon$.
:::
::::

:::::

::::::

:sidenote[Exam grader check: in Step 1 of P1, always state explicitly why A + B is nonempty before invoking the least-upper-bound property of R.]

### Problem P2 — Equality Criterion in the Cauchy–Schwarz Inequality (`Ex 1.15`)

Let $\mathbf{x}, \mathbf{y} \in \mathbb{R}^k$ with $\mathbf{y} \neq \mathbf{0}$. Prove that $\lvert \mathbf{x} \cdot \mathbf{y} \rvert = \lvert \mathbf{x} \rvert \lvert \mathbf{y} \rvert$ if and only if there exists $\lambda \in \mathbb{R}$ such that $\mathbf{x} = \lambda \mathbf{y}$ (cf. [[rudin-ch1-ex-15]] and [[proof-cauchy-schwarz-and-triangle-inequality]]).

::::::success[Model Solution for P2]{foldable}

:::::proof[Proof of the Real Cauchy-Schwarz Equality Criterion]{#proof-p2}

::::step[Step 1: Necessity — Force Vanishing Squared Norm]{#step-p2-1 cites="theorem-cauchy-schwarz-and-triangle-inequality,proof-cauchy-schwarz-and-triangle-inequality"}
Assume $\lvert \mathbf{x} \cdot \mathbf{y} \rvert = \lvert \mathbf{x} \rvert \lvert \mathbf{y} \rvert$. Since $\mathbf{y} \neq \mathbf{0}$, we have $\lvert \mathbf{y} \rvert^2 > 0$, so we may set $\lambda = (\mathbf{x} \cdot \mathbf{y}) / \lvert \mathbf{y} \rvert^2 \in \mathbb{R}$. Expanding the squared Euclidean norm of $\mathbf{x} - \lambda \mathbf{y}$ gives

$$
\begin{aligned}
\lvert \mathbf{x} - \lambda \mathbf{y} \rvert^2 &= \lvert \mathbf{x} \rvert^2 - 2\lambda(\mathbf{x} \cdot \mathbf{y}) + \lambda^2 \lvert \mathbf{y} \rvert^2 \\
&= \lvert \mathbf{x} \rvert^2 - \frac{(\mathbf{x} \cdot \mathbf{y})^2}{\lvert \mathbf{y} \rvert^2}.
\end{aligned}
$$

Substituting $(\mathbf{x} \cdot \mathbf{y})^2 = \lvert \mathbf{x} \rvert^2 \lvert \mathbf{y} \rvert^2$ into the numerator yields $\lvert \mathbf{x} - \lambda \mathbf{y} \rvert^2 = 0$. By positive definiteness of the Euclidean norm (Rudin Theorem 1.37(b)), $\mathbf{x} - \lambda \mathbf{y} = \mathbf{0}$, hence $\mathbf{x} = \lambda \mathbf{y}$.
::::

::::step[Step 2: Sufficiency — Verify Equality When x = lambda y]{#step-p2-2 uses="step-p2-1" cites="euclidean-space-inner-product-and-norm,rudin-ch1-ex-15" proves="G2"}
Conversely, suppose $\mathbf{x} = \lambda \mathbf{y}$ for some $\lambda \in \mathbb{R}$. Using bilinearity of the inner product and homogeneity of the Euclidean norm (Theorem 1.37(c)), we compute

$$
\begin{aligned}
\lvert \mathbf{x} \cdot \mathbf{y} \rvert &= \lvert (\lambda \mathbf{y}) \cdot \mathbf{y} \rvert = \lvert \lambda \rvert \lvert \mathbf{y} \rvert^2 \\
&= (\lvert \lambda \rvert \lvert \mathbf{y} \rvert) \lvert \mathbf{y} \rvert = \lvert \lambda \mathbf{y} \rvert \lvert \mathbf{y} \rvert = \lvert \mathbf{x} \rvert \lvert \mathbf{y} \rvert.
\end{aligned}
$$

Thus equality holds if and only if $\mathbf{x} = \lambda \mathbf{y}$ for some $\lambda \in \mathbb{R}$. $\blacksquare$

:::warrant[What if y = 0?]
If $\mathbf{y} = \mathbf{0}$, equality $0 = 0$ always holds and $\mathbf{y} = 0 \cdot \mathbf{x}$ still expresses linear dependence; isolating $\mathbf{y} \neq \mathbf{0}$ avoids dividing by $\lvert \mathbf{y} \rvert^2 = 0$ when defining $\lambda$.
:::
::::

:::::

::::::
