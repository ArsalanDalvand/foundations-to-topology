---
uid: MK-QZF4D8
kind: collection
subtype: problem_set
slug: ch08-mock-midterm-exam
status: canonical
schema_version: 2.0.0
lang: en
title_fa: آزمون شبیه‌ساز میان‌ترم فصل ۲ رودین — ۶ پرسش تعاملی + ۶ درست/نادرست + ۲ برهان
title_en: Rudin Chapter 2 Mock Midterm Exam (6 CBM Quizzes + 6 T/F + 2 Proofs)
aliases:
  - Rudin Chapter 2 Mock Exam
  - Metric Topology Practice Test
slogan_fa: شبیه‌ساز کامل امتحان میان‌ترم دانشگاه با خودآزمایی مبتنی بر اطمینان (CBM)، سؤالات درست/نادرست با مثال نقض و دو برهان تشریحی کامل
slogan_en: Realistic 75-minute university midterm simulation featuring 6 CBM interactive MCQs, 6 True/False prove-or-refute items, and 2 full structured proofs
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
updated: '2026-12-06T10:45:00Z'
rel_requires:
  - ch08-exam-cheatsheet-and-counterexamples
  - theorem-heine-borel
  - theorem-connected-subsets-of-r
tags:
  - mock-exam
  - quiz
  - rudin-ch2
  - cbm
---

:::abstract[Mock Midterm Protocol (75 Minutes Suggested)]
Attempt all three parts under exam conditions before opening [[ch08-exam-cheatsheet-and-counterexamples]]. First answer the 6 confidence-based interactive questions (Part I). Then write full proofs or explicit counterexamples for the 6 True/False statements (Part II) and the 2 structured proofs (Part III) before opening any solution drawer.
:::

**In plain terms:** Treat this exam as a diagnostic dress rehearsal: every question targets a classic quantifier flip, ambient-space slip, or Heine–Borel trap.:sidenote[With confidence-based marking (CBM), honest uncertainty scores better than a confident guess—pause before clicking high certainty on subtle ambient-space questions.]

---

## Part I. Interactive Confidence-Based Questions (6 × 5 pts)

### Question 1 — Relative Openness in Subspaces (`Sec 2.30`)

```quiz
id: rudin-ch2-mock-q1
cbm: true
prompt: 'Consider the metric subspace $Y = (0, 2] \subset \mathbb{R}^1$ with Euclidean distance, and the subset $E = (1, 2]$. Which statement is accurate?'
options:
  - text: '$E$ is open in $Y$, because $E = Y \cap (1, 3)$ and $(1, 3)$ is open in $\mathbb{R}^1$.'
    correct: true
    feedback: 'Correct! By Rudin Theorem 2.30 (Relative Openness in Subspaces), E is open in Y if and only if E = Y intersect G for some open G in R^1.'
  - text: '$E$ is neither open nor closed in $Y$, because the boundary point $2$ has no open interval around it inside $E$.'
    correct: false
    feedback: 'In R^1 that is true, but relative to Y = (0, 2], the neighborhood {y in Y : |y - 2| < 0.5} = (1.5, 2] lies completely inside E.'
  - text: '$E$ is closed in $Y$, because $Y \setminus E = (0, 1]$ is open in $Y$.'
    correct: false
    feedback: 'Wait: (0, 1] is not open in Y because 1 in (0, 1] has every Y-neighborhood spilling past 1 into (1, 2].'
  - text: '$E$ is compact in $Y$, because $E$ is bounded in $\mathbb{R}^1$.'
    correct: false
    feedback: 'Boundedness alone does not give compactness; E is not closed in R^1 (1 is a limit point outside E).'
```

### Question 2 — Compactness vs. Closed & Bounded (`Sec 2.34 & Ex 2.16`)

```quiz
id: rudin-ch2-mock-q2
cbm: true
prompt: 'Let $X = \mathbb{Q}$ with the standard Euclidean metric $d(x, y) = |x - y|$, and let $K = \{q \in \mathbb{Q} : 2 < q^2 < 3\}$. Which of the following holds?'
options:
  - text: '$K$ is compact in $\mathbb{Q}$ because it is closed and bounded in $\mathbb{Q}$.'
    correct: false
    feedback: 'False! Heine-Borel applies in R^k, not in Q. Closed and bounded in Q does not imply compactness.'
  - text: '$K$ is not closed in $\mathbb{Q}$ because $\sqrt{2}$ and $\sqrt{3}$ are limit points missing from $K$.'
    correct: false
    feedback: 'Closedness in Q only requires containing limit points that lie IN Q. Since sqrt(2), sqrt(3) are not in Q, K is closed in Q.'
  - text: '$K$ is closed and bounded in $\mathbb{Q}$, yet $K$ is NOT compact.'
    correct: true
    feedback: 'Correct! K = Q intersect [sqrt(2), sqrt(3)] is closed and bounded in Q, but {(sqrt(2)+1/n, sqrt(3)) intersect Q} covers K with no finite subcover (Rudin Ex. 2.16).'
  - text: '$K$ has empty interior in $\mathbb{Q}$.'
    correct: false
    feedback: 'In fact K = Q intersect (sqrt(2), sqrt(3)) is also open in Q, so its interior in Q is K itself!'
```

### Question 3 — Cantor Intersection Hypotheses (`Sec 2.36`)

```quiz
id: rudin-ch2-mock-q3
cbm: true
prompt: 'Suppose $\{K_n\}_{n=1}^\infty$ is a nested sequence $K_1 \supseteq K_2 \supseteq \cdots$ of nonempty sets in a metric space $X$. Which condition guarantees $\bigcap_{n=1}^\infty K_n \neq \emptyset$?'
options:
  - text: 'Every $K_n$ is closed in $X$.'
    correct: false
    feedback: 'Fails for K_n = [n, infinity) in R^1, whose intersection is empty.'
  - text: 'Every $K_n$ is bounded and open in $X$.'
    correct: false
    feedback: 'Fails for K_n = (0, 1/n) in R^1, whose intersection is empty.'
  - text: 'Every $K_n$ is closed and bounded in a general metric space $X$.'
    correct: false
    feedback: 'In infinite discrete X = {x_1, x_2, ...}, K_n = {x_n, x_{n+1}, ...} is closed and bounded with empty intersection.'
  - text: '$K_1$ is compact and every $K_n$ is closed in $X$ (hence each $K_n$ is compact).'
    correct: true
    feedback: 'Correct! By Rudin Theorems 2.35 and 2.36, nested nonempty compact sets always have a nonempty intersection.'
```

### Question 4 — Limit Points & Perfect Sets (`Sec 2.43–2.44`)

```quiz
id: rudin-ch2-mock-q4
cbm: true
prompt: 'Which subset of $\mathbb{R}^1$ is simultaneously compact, perfect, uncountable, and nowhere dense ($(\overline{E})^\circ = \emptyset$)?'
options:
  - text: '$[0, 1] \cap \mathbb{Q}$'
    correct: false
    feedback: 'Countable and not closed in R^1.'
  - text: '$\{0\} \cup \{1/n : n \in \mathbb{N}\}$'
    correct: false
    feedback: 'Compact, but countable and not perfect (1/n are isolated points).'
  - text: 'The Cantor middle-thirds set $P$'
    correct: true
    feedback: 'Correct! By Rudin 2.44, P is closed and bounded (compact), satisfies P'' = P (perfect), is uncountable, and contains no open segment.'
  - text: '$[0, 1] \setminus \mathbb{Q}$'
    correct: false
    feedback: 'Not closed (rationals are limit points) and not compact.'
```

### Question 5 — Connectedness in $\mathbb{R}^1$ vs. $\mathbb{R}^2$ (`Sec 2.45–2.47`)

```quiz
id: rudin-ch2-mock-q5
cbm: true
prompt: 'Let $A, B \subset \mathbb{R}^1$ be connected subsets with $A \cap B \neq \emptyset$. What can we conclude about $A \cup B$ and $A \cap B$?'
options:
  - text: 'Both $A \cup B$ and $A \cap B$ are intervals, hence connected.'
    correct: true
    feedback: 'Correct! Connected subsets of R^1 are intervals (Rudin 2.47), and both the intersection and overlapping union of two intervals in R^1 are intervals.'
  - text: '$A \cup B$ is connected, but $A \cap B$ need not be connected in $\mathbb{R}^1$.'
    correct: false
    feedback: 'Wait: in R^2 that happens (two circles), but in R^1 the intersection of two intervals is always an interval!'
  - text: 'Neither $A \cup B$ nor $A \cap B$ must be connected unless both are open.'
    correct: false
    feedback: 'Intervals of any endpoint type (open, closed, half-open) are connected in R^1, and A intersect B nonempty ensures A union B is connected in ANY metric space.'
  - text: '$A \cup B$ is connected only if $\overline{A} \cap B \neq \emptyset$ fails.'
    correct: false
    feedback: 'Having A intersect B nonempty is strictly stronger than separatedness failing and guarantees connectedness of A union B.'
```

### Question 6 — Closure, Interior & Countable Base (`Ex 2.22–2.29`)

```quiz
id: rudin-ch2-mock-q6
cbm: true
prompt: 'Let $G \subset \mathbb{R}^1$ be a nonempty open set. By Rudin Exercise 2.29, $G$ decomposes uniquely as a countable union of pairwise disjoint open segments $(a_k, b_k)$. Which step establishes countability of the component family?'
options:
  - text: 'Each component $(a_k, b_k)$ contains a distinct integer $n_k \in \mathbb{Z}$.'
    correct: false
    feedback: 'Segments shorter than 1 (such as (0.1, 0.2)) need not contain any integer.'
  - text: 'By density of $\mathbb{Q}$ in $\mathbb{R}^1$, each non-empty disjoint component contains at least one rational number $q_k$, injecting components into the countable set $\mathbb{Q}$.'
    correct: true
    feedback: 'Correct! Picking q_k in (a_k, b_k) intersect Q for each disjoint component yields an injection into Q.'
  - text: 'Because $G$ is bounded, there can only be finitely many components longer than $0$.'
    correct: false
    feedback: 'An open set in R^1 need not be bounded, and even inside (0, 1) one can place infinitely many disjoint open subintervals.'
  - text: 'Every component endpoint $a_k$ lies in $\mathbb{Q}$.'
    correct: false
    feedback: 'Endpoints can be irrational, e.g. G = (-sqrt(2), sqrt(2)).'
```

---

## Part II. True / False — Prove or Give an Explicit Counterexample (6 × 7 pts)

Write complete reasoning for each statement before checking the solution drawer below.:sidenote[On False statements, a valid exam answer must state both the explicit counterexample and which defining condition breaks—never stop at naming a set alone.]

1. **Statement T1:** In any metric space $(X, d)$, every compact set is bounded and closed.
2. **Statement T2:** In $\mathbb{R}^1$, if $E$ is countable and closed, then $E$ cannot be perfect unless $E = \emptyset$.
3. **Statement T3:** If $A$ and $B$ are separated sets in $X$ and $A \subset C$, $B \subset D$, then $C$ and $D$ must also be separated.
4. **Statement T4:** For any subset $E$ of a metric space $X$, the derived set $E'$ is always closed.
5. **Statement T5:** Every infinite closed subset of $\mathbb{R}^2$ contains at least one limit point.
6. **Statement T6:** Every open cover of $[0, 1] \cap \mathbb{Q}$ in the subspace metric $\mathbb{Q}$ admits a finite subcover.

:::success[Solutions for Part II (T1–T6)]{foldable}
1. **T1 — TRUE.** Compactness implies closedness by [[theorem-compact-sets-are-closed]] (`2.34`). To prove boundedness, fix $x_0 \in X$, cover $K$ by $\{B_n(x_0)\}_{n \in \mathbb{N}}$ (or unit balls $\{B_1(p)\}_{p \in K}$), and take the largest radius in a finite subcover.
2. **T2 — TRUE.** By [[theorem-uncountability-of-perfect-sets]] (`2.43`), any nonempty perfect set in $\mathbb{R}^1$ is uncountable. By contrapositive, a countable closed set with no isolated points must be empty.
3. **T3 — FALSE.** Take $A = (0, 1)$ and $B = (2, 3)$ (separated since $\overline{A} = [0, 1]$ misses $B$ and $\overline{B} = [2, 3]$ misses $A$). Enlarging them to $C = (0, 2)$ and $D = (1, 3)$ creates overlap on $(1, 2)$, so $C$ and $D$ are not separated.
4. **T4 — TRUE.** By [[rudin-ch2-ex-06]], if $p \in (E')'$, every $B_r(p)$ contains some $q \in E' \setminus \{p\}$. Choosing $\delta = \min(r - d(p,q), d(p,q)) > 0$ puts a point of $E \setminus \{p\}$ inside $B_\delta(q) \subseteq B_r(p)$, so $p \in E'$.
5. **T5 — FALSE.** Take $\mathbb{Z} \times \{0\} \subset \mathbb{R}^2$: it is infinite and closed in $\mathbb{R}^2$, yet has no limit points because it is unbounded (Bolzano–Weierstrass `2.42` requires **boundedness**).
6. **T6 — FALSE.** The set $E = [0, 1] \cap \mathbb{Q}$ is not closed in $\mathbb{R}^1$ (irrationals in $[0,1]$ are missing), hence not compact ([[theorem-heine-borel]] and [[rudin-ch2-ex-16]]). Explicitly, pick an irrational $c \in (0, 1)$ such as $1/\sqrt{2}$; then $\{[0, c - 1/n) \cap \mathbb{Q} : n \ge 2\} \cup \{(c, 1] \cap \mathbb{Q}\}$ covers $E$ in $\mathbb{Q}$ with no finite subcover.
:::

---

## Part III. Structured Exam Proofs (2 × 14 pts)

### Problem P1 — Closure Under Intersection with a Compact Set

Let $K \subset X$ be compact and $F \subset X$ be closed in a metric space $(X, d)$. Prove from definitions (or Rudin `2.35`) that $K \cap F$ is compact, **and** explain why replacing "$F$ is closed" by "$F$ is bounded" fails in a general metric space.

:::success[Model Solution for P1]{foldable}
1. By [[theorem-compact-sets-are-closed]], $K$ is closed in $X$. Because the intersection of two closed sets is closed ([[open-closed-duality-and-arbitrary-unions]]), $K \cap F$ is closed in $X$.
2. Because $K \cap F \subseteq K$, applying [[closed-subsets-of-compact-sets]] (Rudin Theorem `2.35`) yields that $K \cap F$ is compact. *(Direct cover proof: if $\{G_\alpha\}$ is an open cover of $K \cap F$, then $\{G_\alpha\} \cup \{F^c\}$ is an open cover of $K$ because $F^c$ is open; extract a finite subcover of $K$ and drop $F^c$ if present.)*
3. **Why "$F$ is bounded" is insufficient:** Take $K = [0, 1] \subset \mathbb{R}^1$ (compact) and $F = (0, 1)$ (bounded, not closed). Then $K \cap F = (0, 1)$ is not closed in $\mathbb{R}^1$ and hence not compact, as the open cover $\{(1/n, 1)\}_{n \ge 2}$ has no finite subcover.
:::

### Problem P2 — Connected Sets with a Common Closure Point

Prove directly from Rudin Definition `2.45` ([[separated-sets-and-connectedness]]) that if $E \subset X$ is connected and $E \subseteq A \subseteq \overline{E}$, then $A$ is also connected (thus $\overline{E}$ is connected).:sidenote[Notice how the proof pulls a separation of the larger set A back down to E: because A sits inside the closure of E, any nonempty open-ish piece U of A must trap points of E inside it.]

:::success[Model Solution for P2]{foldable}
Suppose toward a contradiction that $A$ is disconnected, so $A = U \cup V$ where $U, V$ are nonempty separated sets: $\overline{U} \cap V = \emptyset$ and $U \cap \overline{V} = \emptyset$.

1. Since $E \subseteq A = U \cup V$, we decompose $E = (E \cap U) \cup (E \cap V)$. Because closures preserve inclusions, $\overline{E \cap U} \cap (E \cap V) \subseteq \overline{U} \cap V = \emptyset$ and $(E \cap U) \cap \overline{E \cap V} = \emptyset$.
2. Because $E$ is connected, it cannot be the union of two nonempty separated sets; hence either $E \cap U = \emptyset$ or $E \cap V = \emptyset$.
3. Without loss of generality assume $E \cap U = \emptyset$. Then $E \subseteq V \subseteq \overline{V}$, which implies $\overline{E} \subseteq \overline{V}$ since $\overline{V}$ is closed.
4. However, $U \subseteq A \subseteq \overline{E} \subseteq \overline{V}$, so $U = U \cap \overline{V} = \emptyset$, contradicting $U \neq \emptyset$. Therefore $A$ is connected (compare [[rudin-ch2-ex-20]]).
:::
