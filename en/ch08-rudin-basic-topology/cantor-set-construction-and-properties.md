---
uid: MK-KSTXTA
kind: concept
subtype: structure
slug: cantor-set-construction-and-properties
status: canonical
schema_version: 2.0.0
lang: en
title_fa: ۲.۴۴ — ساختار و خواص مجموعهٔ کانتور
title_en: 2.44 — Cantor Set Construction and Properties (2.44)
aliases: []
slogan_fa: ساخت مجموعهٔ کانتور با حذف پی‌درپی ثلث‌های میانی؛ مجموعه‌ای فشرده، کامل، ناشمارا و فاقد هرگونه بازهٔ باز
slogan_en: Middle-thirds construction yielding a compact, perfect, uncountable set containing no open segment
msc_primary: '54D30'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: analyze
bloom_knowledge: conceptual
dok: 3
sources:
  - rudin-pma-3e#Sec2.44:p41-42
  - abbott-ua-2e#Sec3.1:p81-83
  - cummings-real-analysis#AppB.1:p325-328
  - silvia-companion-1999#Sec3.3.6:p115-117
  - steen-seebach-topology#Ex29:p57-58
  - bergman-m104-qa#bqa-45:p41-42
authors:
  - human:arsalan-dalvand
created: '2026-12-03T23:03:31Z'
updated: '2026-12-06T10:45:00Z'
rel_requires:
  - theorem-uncountability-of-perfect-sets
  - cantor-intersection-theorem-compact
tags:
  - cantor-set
  - perfect-sets
  - compact-sets
  - uncountability
  - ternary-expansion
  - rudin
  - stage1-english
---

:::abstract[Motivation and Intuition]
Every closed interval $[a, b]$ ($a < b$) is a perfect set, so one might guess that every perfect subset of $\mathbb{R}^1$ must contain at least one open segment. Rudin 2.44 refutes this intuition with the **Cantor set** $P \subseteq [0, 1]$: a compact, perfect, uncountable fractal dust that contains no open segment at all.
:::

**In plain terms:** Repeatedly punch out the open middle third of every surviving interval in $[0, 1]$. Even though the total remaining length shrinks to zero, infinitely many endpoints and non-endpoint points survive—enough to match the cardinality of all of $[0, 1]$.:sidenote[Pedagogically (Bergman bqa-45), the Cantor set is analysis's flagship paradox: simultaneously "big" (uncountable, cardinality c) and "small" (nowhere dense, measure zero).]

---

## 1. Formal Construction (Rudin 2.44, pp. 41–42)

:::definition[The Cantor Middle-Thirds Set]{#definition}
Let $E_0 = [0, 1]$. Remove the open middle-third segment $(1/3, 2/3)$ to obtain

$$
E_1 = \left[0, \frac{1}{3}\right] \cup \left[\frac{2}{3}, 1\right].
$$

Remove the open middle thirds of both intervals in $E_1$ to obtain

$$
\begin{aligned}
E_2 &= \left[0, \frac{1}{9}\right] \cup \left[\frac{2}{9}, \frac{3}{9}\right] \\
    &\quad \cup \left[\frac{6}{9}, \frac{7}{9}\right] \cup \left[\frac{8}{9}, 1\right].
\end{aligned}
$$

Continuing inductively by removing the open middle third of each closed interval in $E_{n-1}$, we obtain a sequence of compact sets $E_n$ satisfying:

1. $E_1 \supseteq E_2 \supseteq E_3 \supseteq \cdots$, and
2. $E_n$ is the union of $2^n$ disjoint closed intervals, each of length $3^{-n}$.

The :cloze[Cantor set]{hint="compact perfect set with no segments"} is the nested intersection

$$
P = \bigcap_{n=1}^\infty E_n.
$$
:::

Explore stages $E_0$ through $E_4$ interactively in [[cantor-set-ternary-visual-lab]].

---

## 2. Core Topological Properties (Rudin 2.44 & Silvia Excursions 3.3.65–3.3.67)

Rudin establishes four fundamental properties directly from the $E_n$ construction:

### Compact and Nonempty (Silvia Excursion 3.3.67)

Each $E_n$ is a finite union of closed intervals in $[0, 1]$, hence closed and bounded, so compact by [[theorem-heine-borel]]. Thus $P = \bigcap_{n=1}^\infty E_n$ is a closed subset of the compact set $E_1$, hence compact ([[closed-subsets-of-compact-sets]]). Moreover, every finite subcollection $\{E_{n_1}, \dots, E_{n_r}\}$ has intersection $E_{\max n_i} \neq \emptyset$, so $\{E_n\}$ satisfies the finite intersection property (Silvia Excursion 3.3.67(a)–(b)), guaranteeing $P \neq \emptyset$ by [[cantor-intersection-theorem-compact]].

### Contains No Segment (Bergman `bqa-45`)

No open segment of the form

$$
\left(\frac{3k + 1}{3^m}, \frac{3k + 2}{3^m}\right)
$$

with $m \in \mathbb{N}$ and integer $k \ge 0$ (noting Bergman's correction to Rudin p. 42 that $k = 0$ is included) intersects $P$. Because every segment $(\alpha, \beta)$ contains such a segment once $3^{-m} < (\beta - \alpha)/6$, $P$ contains no segment.:sidenote[Bergman M104 Q&A (bqa-45): the denominator 6 can be tightened to 4 (four consecutive multiples of 3^{-m} inside (alpha, beta) catch a removed middle third), or bypassed completely because E_n contains no segment longer than 3^{-n}.]

### Perfect and Totally Disconnected (Cummings Fact B.4 & Steen–Seebach #29)

Since $P$ is closed, it suffices to show $P$ has no isolated points. Let $x \in P$ and let $S$ be any open segment containing $x$. Let $I_n$ be the closed interval of $E_n$ containing $x$, and choose $n$ large enough that $I_n \subseteq S$ (possible because the length of $I_n$ is $3^{-n}$).

Let $x_n$ be an endpoint of $I_n$ with $x_n \neq x$. Because endpoints of $E_n$ are never removed at subsequent stages, $x_n \in P \cap S$. Hence $x$ is a limit point of $P$, and $P$ is perfect. At the same time, between any $a < b$ in $P$ there is a deleted middle-third point $r \notin P$, splitting $P$ into $P \cap [0, r)$ and $P \cap (r, 1]$; thus $P$ is totally separated and totally disconnected (Steen–Seebach #29, Cummings Fact B.4).

### Uncountable and Zero Length (Cummings Facts B.2–B.3)

Since $P$ is a nonempty perfect subset of $\mathbb{R}^1$, [[theorem-uncountability-of-perfect-sets]] (Rudin Theorem 2.43) immediately implies that $P$ is uncountable. At stage $n$ (Silvia Excursions 3.3.65–3.3.66), the $2^n$ intervals of $E_n$ have total length $(2/3)^n$ (specifically $1, 2/3, 4/9, 8/27$ for $E_0, E_1, E_2, E_3$), which tends to $0$ as $n \to \infty$. Thus $P$ has measure zero while having cardinality $\mathfrak{c}$.

---

## 3. Ternary Characterization and Digit Ambiguity (Cummings App. B.1 & Steen–Seebach #29)

:::remark[Base-3 Digits {0, 2}, Ternary Ambiguity, and Length Zero]{foldable}
* **Total removed length:** At stage $n$, we remove $2^{n-1}$ disjoint open intervals, each of length $3^{-n}$. The total removed length is the geometric series

$$
\sum_{n=1}^\infty \frac{2^{n-1}}{3^n} = \frac{1/3}{1 - 2/3} = 1,
$$

while the remaining $2^n$ closed intervals in $E_n$ have total length $(2/3)^n \to 0$ (Cummings Fact B.3; Silvia Excursions 3.3.65–3.3.66).

* **Base-3 characterization (Cummings Fact B.1 & Steen–Seebach #29):** A point $x \in [0, 1]$ belongs to $P$ if and only if $x$ admits a base-3 expansion $x = \sum_{n=1}^\infty a_n / 3^n$ using only digits $a_n \in \{0, 2\}$ (omitting the middle-third digit $1$).

* **Resolving ternary digit ambiguity ($1/3 = 0.1000\dots_3 = 0.0222\dots_3$):** Just as $0.1_{10} = 0.0999\dots_{10}$ in base 10, every terminating ternary fraction has **two** base-3 expansions: one ending in $1000\dots_3$ or $2000\dots_3$, and one ending in $0222\dots_3$ or $1222\dots_3$. For example:
  * $1/3 = (0.1000\ldots)_3 = (0.0222\ldots)_3$. The first expansion uses digit $1$, while the second uses only $0$ and $2$—so $1/3 \in P$!
  * $2/3 = (0.2000\ldots)_3 = (0.1222\ldots)_3$. Here the first uses only $0$ and $2$, so $2/3 \in P$!
  * Crucially, **forbidding digit $1$ makes the representation in $P$ unique** (Steen–Seebach #29). Dual expansions always differ by swapping $(d, 0, 0, \dots)$ with $(d - 1, 2, 2, \dots)$, and for $d \in \{1, 2\}$ one of $d$ or $d - 1$ equals $1$.
  * Non-endpoint points also live in $P$, such as $1/4 = (0.020202\ldots)_3 \in P$.

* **Direct uncountability & homeomorphism (Cummings Fact B.2 & Steen–Seebach #29):** Replacing every digit $2$ by $1$ in the unique $\{0, 2\}$-expansion defines a **surjection** $f: P \twoheadrightarrow [0, 1]$ (mapping $0.a_1a_2\dots_3$ to the binary number $0.(a_1/2)(a_2/2)\dots_2$), directly showing $|P| = |[0, 1]| = \mathfrak{c}$. Furthermore, $P$ is homeomorphic to the countably infinite product $\{0, 2\}^{\mathbb{N}}$, making $P$ self-similar, nowhere dense in $[0, 1]$ (first category in $[0, 1]$), yet complete (second category in itself).
:::

---

## 4. Quick Litmus Test and Comparison

| Property | Closed Interval $[0, 1]$ | Rational Numbers $\mathbb{Q} \cap [0, 1]$ | Cantor Set $P$ |
| :--- | :--- | :--- | :--- |
| Compact | Yes | No | Yes |
| Perfect | Yes | No (not closed) | Yes |
| Uncountable | Yes | No | Yes ($\lvert P \rvert = \mathfrak{c}$) |
| Contains an open segment | Yes | No | No |
| Remaining length at stage $n$ | $1$ | N/A | $(2/3)^n \to 0$ |

:::question[Learner-Generated Example Challenge]
Verify directly from the middle-thirds construction why $1/4$ is never removed at any stage $E_n$ (hint: check which third of $[0, 1]$, $[0, 1/3]$, and $[2/9, 1/3]$ contains $1/4$, or track $1/4 = (0.020202\ldots)_3$).
:::

:::tip[Exercises Solvable Up to This Point]
Now that Heine–Borel, perfect sets, and the Cantor set (`Sec 2.38–2.44`) are in place, tackle Exercises 17–18 on perfect/Cantor-like sets and Exercises 27–28 on condensation points and Cantor–Bendixson: [[rudin-ch2-ex-17]], [[rudin-ch2-ex-18]], [[rudin-ch2-ex-27]], and [[rudin-ch2-ex-28]].
:::

:::tip[30-Second Takeaway]
The Cantor set $P$ consists of all points in $[0, 1]$ admitting a ternary expansion with digits $\{0, 2\}$ only—a representation that is unique once digit $1$ is excluded (e.g., $1/3 = 0.0222\ldots_3$). It is compact, perfect, self-similar, and uncountable ($|P| = \mathfrak{c}$), yet totally disconnected, nowhere dense, and of total length $\lim_{n\to\infty}(2/3)^n = 0$.
:::
