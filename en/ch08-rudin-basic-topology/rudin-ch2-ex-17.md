---
uid: MK-0ZQCFR
kind: problem
subtype: university_proof
slug: rudin-ch2-ex-17
status: canonical
schema_version: 2.0.0
lang: en
title_fa: تمرین ۲.۱۷ رودین — اعداد اعشاری با ارقام ۴ و ۷ در [۰, ۱]
title_en: Rudin Ex. 2.17 — Decimals Using Only Digits 4 and 7
aliases: []
slogan_fa: بررسی شماراپذیری، چگالی، فشردگی و کامل بودن مجموعهٔ اعداد [0, 1] که بسط اعشاری آن‌ها فقط شامل ارقام 4 و 7 است
slogan_en: Determining countability, density, compactness, and perfection for the Cantor-like set of decimals in [0, 1] using only 4 and 7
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
  - rudin-pma-3e#Ex2.17:p44
authors:
  - human:arsalan-dalvand
created: '2026-12-04T15:30:00Z'
updated: '2026-12-04T15:30:00Z'
rel_requires:
  - decimals-and-extended-real-system
  - theorem-heine-borel
  - open-closed-duality-and-arbitrary-unions
  - archimedean-property-and-density-of-q
rel_applies_theorem:
  - theorem-heine-borel
  - theorem-uncountability-of-perfect-sets
rel_uses_technique:
  - strategy-reexpressing-negations-and-contradiction
  - strategy-proving-universal-goals
tags:
  - decimal-expansion
  - cantor-diagonal
  - compactness
  - perfect-set
  - density
  - rudin-ch2
  - stage1-english
---

:::question[Exercise 2.17 — Decimals with Digits 4 and 7]{#problem}
Let $E$ be the set of all $x \in [0, 1]$ whose decimal expansion contains only the digits $4$ and $7$. Is $E$ countable? Is $E$ dense in $[0, 1]$? Is $E$ compact? Is $E$ perfect?
:::

:::hint[Hint 1: Framing & Setup]{#tier-1 tier=1 foldable}
Formalize $E$ via [[decimals-and-extended-real-system|Rudin 1.22]]: each sequence $d = (d_1, d_2, \dots) \in \{4, 7\}^{\mathbb{N}}$ produces $x = \sup_{M \ge 1} \sum_{n=1}^M d_n 10^{-n}$. Because the digits $0$ and $9$ never occur, first prove that distinct sequences in $\{4, 7\}^{\mathbb{N}}$ represent distinct real numbers.
:::

:::hint[Hint 2: Key Idea & Tools]{#tier-2 tier=2 foldable}
Show that the points of $E$ sharing the first $k$ digits $(d_1, \dots, d_k)$ all lie in the closed interval $I(d_1, \dots, d_k) = \left[s_k + \frac{4}{9 \cdot 10^k},\, s_k + \frac{7}{9 \cdot 10^k}\right]$, where $s_k = \sum_{n=1}^k d_n 10^{-n}$. Prove $E = \bigcap_{k=1}^\infty F_k$, where $F_k$ is the union of all $2^k$ such closed intervals.
:::

:::hint[Hint 3: Proof Skeleton]{#tier-3 tier=3 foldable}
1. **Uncountable:** Apply Cantor's diagonal argument to $\{4, 7\}^{\mathbb{N}}$ using injectivity of the decimal map $\Phi$ (flipping $4 \leftrightarrow 7$ on the diagonal).
2. **Not dense in $[0, 1]$:** Every $x \in E$ satisfies $4/9 \le x \le 7/9$, so $N_{0.1}(0.2) \cap E = \emptyset$.
3. **Compact:** Each $F_k$ is a finite union of closed sets, hence closed; therefore $E = \bigcap_{k=1}^\infty F_k$ is closed and bounded in $\mathbb{R}^1$, so compact by [[theorem-heine-borel|Heine–Borel]].
4. **Perfect:** Given $x \in E$ and $\varepsilon > 0$, choose $k$ with $10^{-k} < \varepsilon$ and flip the $(k+1)$-st digit ($4 \leftrightarrow 7$) to get $y \in E \setminus \{x\}$ inside $I(d_1, \dots, d_k) \subseteq N_\varepsilon(x)$.
:::

::::::solution[Complete Rigorous Solution]{#solution foldable}

**Summary of Answers:** $E$ is **uncountable** (not countable), **not dense** in $[0, 1]$, **compact**, and **perfect**.

Following [[decimals-and-extended-real-system|Rudin 1.22]], for each sequence $d = (d_1, d_2, \dots) \in \{4, 7\}^{\mathbb{N}}$, define

$$
\Phi(d) = \sup_{M \ge 1} s_M(d), \qquad s_M(d) = \sum_{n=1}^M \frac{d_n}{10^n}.
$$

Since $s_M(d) \le \sum_{n=1}^M \frac{7}{10^n} < \frac{7}{9} < 1$, $\Phi(d) \in [0, 1]$ is well-defined and $E = \Phi\bigl(\{4, 7\}^{\mathbb{N}}\bigr)$. For any finite prefix $(d_1, \dots, d_k) \in \{4, 7\}^k$, put $s_k = \sum_{n=1}^k d_n 10^{-n}$ and define the closed interval

$$
I(d_1, \dots, d_k) = \left[s_k + \frac{4}{9 \cdot 10^k},\; s_k + \frac{7}{9 \cdot 10^k}\right],
$$

which has length $\frac{1}{3 \cdot 10^k}$.

:::tip[Key Insight]
Omitting $0$ and $9$ makes every decimal representation in $\{4, 7\}^{\mathbb{N}}$ unique and splits $E$ at each digit into two disjoint closed subintervals of scale $1/10$. Thus $E$ behaves just like the Cantor set: closed, bounded, perfect, uncountable, and nowhere dense in $[0, 1]$.
:::

:::::proof[Complete Verification of Uniqueness and All Four Properties]{#proof-ex-17}

::::step[Step 1: Interval Containment and Uniqueness of Representation]{#step-1 cites="decimals-and-extended-real-system,ordered-set-and-least-upper-bound-property"}
Fix any $d \in \{4, 7\}^{\mathbb{N}}$ and $k \ge 1$. For every $M \ge k + 1$, the finite geometric sum $\sum_{n=k+1}^M 10^{-n} = \frac{1}{9 \cdot 10^k}(1 - 10^{-(M-k)})$ gives

$$
s_k + \frac{4}{9 \cdot 10^k}\bigl(1 - 10^{-(M-k)}\bigr)
\le s_M(d)
\le s_k + \frac{7}{9 \cdot 10^k}\bigl(1 - 10^{-(M-k)}\bigr).
$$

Taking the supremum over $M \ge k + 1$ (which equals $\sup_{M \ge 1} s_M(d)$ because $s_M(d)$ is increasing) yields

$$
s_k + \frac{4}{9 \cdot 10^k} \le \Phi(d) \le s_k + \frac{7}{9 \cdot 10^k},
$$

so $\Phi(d) \in I(d_1, \dots, d_k)$ for every $k \ge 1$.

Now suppose $d, d' \in \{4, 7\}^{\mathbb{N}}$ satisfy $d \neq d'$, and let $m \ge 1$ be the smallest index with $d_m \neq d'_m$. Without loss of generality, $d_m = 4$ and $d'_m = 7$, while $s_{m-1}(d) = s_{m-1}(d') = s$. Then $\Phi(d) \in I(d_1, \dots, d_m)$ and $\Phi(d') \in I(d'_1, \dots, d'_m)$, so

$$
\Phi(d) \le s + \frac{4}{10^m} + \frac{7}{9 \cdot 10^m} = s + \frac{43}{9 \cdot 10^m}
< s + \frac{67}{9 \cdot 10^m} = s + \frac{7}{10^m} + \frac{4}{9 \cdot 10^m} \le \Phi(d').
$$

Hence $\Phi$ is injective (every $x \in E$ has a unique sequence in $\{4, 7\}^{\mathbb{N}}$), and for each $k \ge 1$ the $2^k$ intervals $I(d_1, \dots, d_k)$ are pairwise disjoint (separated by at least $\frac{24}{9 \cdot 10^k} > 0$).
::::

::::step[Step 2: Is E Countable? — No (Uncountable)]{#step-2 uses="step-1" cites="strategy-reexpressing-negations-and-contradiction"}
First note $E$ is infinite (for instance, the numbers $\Phi(7, 4, 4, \dots)$, $\Phi(4, 7, 4, \dots)$, $\Phi(4, 4, 7, \dots)$ are pairwise distinct by Step 1). Suppose for contradiction that $E$ is countable, so its elements can be listed as a sequence $E = \{x_1, x_2, x_3, \dots\}$.

For each $k \ge 1$, let $(d_{k,1}, d_{k,2}, \dots) \in \{4, 7\}^{\mathbb{N}}$ be the unique sequence with $x_k = \Phi(d_{k,1}, d_{k,2}, \dots)$. Define a sequence $e = (e_1, e_2, \dots) \in \{4, 7\}^{\mathbb{N}}$ by

$$
e_n = \begin{cases}
7 & \text{if } d_{n,n} = 4, \\
4 & \text{if } d_{n,n} = 7,
\end{cases}
\qquad (n = 1, 2, 3, \dots).
$$

Let $y = \Phi(e) \in E$. For every $n \ge 1$, we have $e_n \neq d_{n,n}$, so the sequences $e$ and $(d_{n,k})_{k \ge 1}$ are distinct. By the injectivity of $\Phi$ proved in Step 1, $y \neq x_n$ for every $n \ge 1$, contradicting $E = \{x_1, x_2, \dots\}$. Thus $E$ is uncountable.
::::

::::step[Step 3: Is E Dense in [0, 1]? — No]{#step-3 uses="step-1"}
Taking $k = 1$ in Step 1 gives $E \subseteq I(4) \cup I(7) = \left[\frac{4}{9}, \frac{43}{90}\right] \cup \left[\frac{67}{90}, \frac{7}{9}\right]$. In particular, every $x \in E$ satisfies $x \ge \frac{4}{9} > 0.4$.

Consider the point $0.2 \in [0, 1]$ and its neighborhood $N_{0.1}(0.2) = (0.1, 0.3)$. Since $0.3 < \frac{4}{9}$, we have $N_{0.1}(0.2) \cap E = \emptyset$, so $0.2 \notin \overline{E}$. Thus $\overline{E} \neq [0, 1]$, and $E$ is not dense in $[0, 1]$.
::::

::::step[Step 4: Is E Compact? — Yes]{#step-4 uses="step-1" cites="theorem-heine-borel,open-closed-duality-and-arbitrary-unions,archimedean-property-and-density-of-q"}
For each $k \ge 1$, define

$$
F_k = \bigcup_{(d_1, \dots, d_k) \in \{4, 7\}^k} I(d_1, \dots, d_k).
$$

We claim that $E = \bigcap_{k=1}^\infty F_k$. By Step 1, $E \subseteq F_k$ for every $k \ge 1$, so $E \subseteq \bigcap_{k=1}^\infty F_k$. Conversely, suppose $x \in \bigcap_{k=1}^\infty F_k$. Because the $2^k$ intervals forming $F_k$ are pairwise disjoint (Step 1), for each $k$ there is a unique tuple $t_k \in \{4, 7\}^k$ such that $x \in I(t_k)$. Moreover, for any $t_k = (d_1, \dots, d_k)$, direct endpoint arithmetic gives

$$
I(d_1, \dots, d_k, 4) \cup I(d_1, \dots, d_k, 7) \subseteq I(d_1, \dots, d_k),
$$

because $s_k + \frac{4}{10^{k+1}} + \frac{4}{9 \cdot 10^{k+1}} = s_k + \frac{4}{9 \cdot 10^k}$ and $s_k + \frac{7}{10^{k+1}} + \frac{7}{9 \cdot 10^{k+1}} = s_k + \frac{7}{9 \cdot 10^k}$. By disjointness at level $k$, $t_{k+1}$ must extend $t_k$, yielding an infinite sequence $d = (d_1, d_2, \dots) \in \{4, 7\}^{\mathbb{N}}$ with $x \in I(d_1, \dots, d_k)$ for all $k \ge 1$. Since $\Phi(d) \in I(d_1, \dots, d_k)$ as well and $I(d_1, \dots, d_k)$ has length $\frac{1}{3 \cdot 10^k}$, we have

$$
|x - \Phi(d)| \le \frac{1}{3 \cdot 10^k} \qquad \text{for all } k \ge 1.
$$

By the Archimedean property, this forces $x = \Phi(d) \in E$. Hence $E = \bigcap_{k=1}^\infty F_k$.

Each $I(d_1, \dots, d_k)$ is a closed interval in $\mathbb{R}^1$, hence closed. Each $F_k$ is a finite union of closed sets and therefore closed (Theorem 2.24). Consequently, $E = \bigcap_{k=1}^\infty F_k$ is an intersection of closed sets, hence closed in $\mathbb{R}^1$ (Theorem 2.24(c)). Since $E \subseteq [0, 1]$ is also bounded, $E$ is compact by the Heine–Borel theorem ([[theorem-heine-borel|Theorem 2.41]]).
::::

::::step[Step 5: Is E Perfect? — Yes]{#step-5 uses="step-1,step-4" cites="neighborhoods-limit-points-and-open-closed-sets,archimedean-property-and-density-of-q"}
By Step 4, $E$ is closed (and nonempty, since $4/9 = \Phi(4, 4, 4, \dots) \in E$). Let $x = \Phi(d_1, d_2, \dots) \in E$ and let $\varepsilon > 0$ be arbitrary. By the Archimedean property ([[archimedean-property-and-density-of-q|Theorem 1.20(a)]]), choose $k \in \mathbb{N}$ such that $10^{-k} < \varepsilon$.

Define a new sequence $d' = (d'_n)_{n=1}^\infty \in \{4, 7\}^{\mathbb{N}}$ by setting $d'_n = d_n$ for all $n \neq k + 1$ and

$$
d'_{k+1} = \begin{cases}
7 & \text{if } d_{k+1} = 4, \\
4 & \text{if } d_{k+1} = 7.
\end{cases}
$$

Let $y = \Phi(d') \in E$. Because $d'_{k+1} \neq d_{k+1}$, injectivity of $\Phi$ (Step 1) gives $y \neq x$. Because $d'_n = d_n$ for $1 \le n \le k$, both $x$ and $y$ lie in $I(d_1, \dots, d_k)$, whose length is $\frac{1}{3 \cdot 10^k}$. Therefore

$$
|y - x| \le \frac{1}{3 \cdot 10^k} < 10^{-k} < \varepsilon,
$$

so $y \in N_\varepsilon(x) \cap E$ with $y \neq x$. Thus every point of $E$ is a limit point of $E$. Together with closedness, this proves $E$ is perfect.
::::

:::::

::::::

:::pitfall[Common Pitfalls & Edge Cases]
1. **Ignoring non-uniqueness of general decimal expansions:** In general, $0.4999\dots = 0.5000\dots$, so distinct decimal strings can yield the same real number. In $E$, neither $0$ nor $9$ appears, so Step 1 proves $\Phi$ is genuinely injective.
2. **Proving closedness by assuming "every $y \notin E$ has a non-4/7 digit" without care:** If you test $y = 0.47000\dots$ or $y = 0.47999\dots$, changing $0.47000\dots$ slightly downward gives $0.46999\dots$ (no $4/7$ digits either), which is fine, *except* you must handle $0.4999\dots = 0.5000\dots$ carefully. Expressing $E = \bigcap_{k=1}^\infty F_k$ as an intersection of finite unions of closed intervals completely bypasses decimal-representation edge cases for points outside $E$.
:::

:::remark[Big-Picture Insight & Connections]
The set $E$ is a base-$10$ cousin of the Cantor middle-thirds set ([[cantor-set-construction-and-properties]]). At each step, instead of keeping the first and third thirds of $[0, 1]$, we keep two closed subintervals of length $\frac{1}{10}$ of the current scale (digits $4$ and $7$ out of $\{0, 1, \dots, 9\}$).

Just like the Cantor set, $E$ is nonempty, compact, perfect, uncountable, and nowhere dense (its complement is open and dense). Once Step 4 and Step 5 establish that $E$ is nonempty and perfect, uncountability also follows immediately from [[theorem-uncountability-of-perfect-sets|Theorem 2.43]].
:::
