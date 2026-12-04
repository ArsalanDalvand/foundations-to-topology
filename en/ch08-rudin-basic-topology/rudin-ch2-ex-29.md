---
uid: MK-ZZXYXH
kind: problem
subtype: university_proof
slug: rudin-ch2-ex-29
status: canonical
schema_version: 2.0.0
lang: en
title_fa: تمرین ۲.۲۹ رودین — ساختار مجموعه‌های باز در R^1 به‌صورت اجتماع شمارا از قطعات مجزا
title_en: Rudin Ex. 2.29 — Open Sets in R^1 as Countable Unions of Disjoint Segments
aliases: []
slogan_fa: اثبات اینکه هر مجموعهٔ باز در R^1 اجتماع خانواده‌ای حداکثر شمارا از قطعات بازِ دو‌به‌دو مجزا است با ساخت بازه‌های بیشینه (a_x, b_x) و شمارش‌پذیری Q
slogan_en: Every open subset of R^1 is the union of an at most countable collection of pairwise disjoint open segments, proved via maximal intervals and density of Q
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
  - rudin-pma-3e#Ex2.29:p45
authors:
  - human:arsalan-dalvand
created: '2026-12-04T15:20:00Z'
updated: '2026-12-04T15:20:00Z'
rel_requires:
  - neighborhoods-limit-points-and-open-closed-sets
  - decimals-and-extended-real-system
  - archimedean-property-and-density-of-q
  - rudin-ch2-ex-22
rel_applies_theorem:
  - archimedean-property-and-density-of-q
  - countable-union-and-countability-of-q
rel_uses_technique:
  - strategy-proving-universal-goals
  - strategy-reexpressing-negations-and-contradiction
tags:
  - open-sets
  - segments
  - real-line
  - countability
  - connectedness
  - rudin-ch2
  - stage1-english
---

:::question[Exercise 2.29 — Structure of Open Sets in $\mathbb{R}^1$]{#problem}
Prove that every open set in $\mathbb{R}^1$ is the union of an at most countable collection of disjoint segments.

*Hint:* Use Exercise 22 ([[rudin-ch2-ex-22]]).
:::

:::hint[Hint 1: Framing & Setup]{#tier-1 tier=1 foldable}
If $G = \emptyset$, the empty collection works. Otherwise, for each $x \in G$, seek the *largest* open interval $I_x = (a_x, b_x)$ containing $x$ and contained in $G$. Using the extended real numbers $[-\infty, +\infty]$ ([[decimals-and-extended-real-system]]), define
$$
\begin{aligned}
a_x &= \inf\{a \in \mathbb{R} : a < x \text{ and } (a, x) \subseteq G\}, \\
b_x &= \sup\{b \in \mathbb{R} : b > x \text{ and } (x, b) \subseteq G\}.
\end{aligned}
$$
:::

:::hint[Hint 2: Key Idea & Tools]{#tier-2 tier=2 foldable}
Check four things: (1) $I_x = (a_x, b_x)$ satisfies $x \in I_x \subseteq G$; (2) if $a_x \in \mathbb{R}$ then $a_x \notin G$, and if $b_x \in \mathbb{R}$ then $b_x \notin G$; (3) for any $x, y \in G$, if $I_x \cap I_y \ne \emptyset$ then $a_x = a_y$ and $b_x = b_y$, so $I_x = I_y$; (4) every nonempty segment $I_x$ contains a rational number ([[archimedean-property-and-density-of-q]], [[rudin-ch2-ex-22]]), yielding an explicit surjection from $\mathbb{Q} \cap G$ onto $\{I_x : x \in G\}$.
:::

:::hint[Hint 3: Proof Skeleton]{#tier-3 tier=3 foldable}
1. Handle $G = \emptyset$. For $G \ne \emptyset$ and $x \in G$, prove the sets $A_x = \{a < x : (a, x) \subseteq G\}$ and $B_x = \{b > x : (x, b) \subseteq G\}$ are nonempty by openness of $G$, so $a_x = \inf A_x \in [-\infty, x)$ and $b_x = \sup B_x \in (x, +\infty]$ are well-defined.
2. Prove $I_x = (a_x, b_x) \subseteq G$, and prove by contradiction from openness of $G$ that finite endpoints $a_x, b_x$ cannot lie in $G$.
3. Prove that if $I_x \cap I_y \ne \emptyset$, then $a_x = a_y$ and $b_x = b_y$ (if $a_x < a_y$, then $a_y \in I_x \subseteq G$, contradicting $a_y \notin G$).
4. Conclude $\mathcal{C} = \{I_x : x \in G\}$ is a pairwise disjoint family with $G = \bigcup_{I \in \mathcal{C}} I$, and map each $q \in \mathbb{Q} \cap G$ to $I_q \in \mathcal{C}$ (surjective by density of $\mathbb{Q}$) to prove $\mathcal{C}$ is at most countable.
:::

::::::solution[Complete Rigorous Solution]{#solution foldable}

Throughout, we allow extended real endpoints $-\infty \le a < b \le +\infty$, so that "segments" in $\mathbb{R}^1$ include bounded open intervals $(a, b)$ ($a, b \in \mathbb{R}$) as well as open rays $(-\infty, b)$, $(a, +\infty)$, and $(-\infty, +\infty) = \mathbb{R}^1$.

If $G = \emptyset$, then $G$ is the union of the empty collection of segments, which is at most countable. Assume henceforth that $G \subseteq \mathbb{R}^1$ is nonempty and open.

:::::proof[Maximal Open Segments and Rational Indexing]{#proof-open-sets-r1}

::::step[Step 1: Defining Maximal Endpoints a_x and b_x]{#step-1 cites="decimals-and-extended-real-system,neighborhoods-limit-points-and-open-closed-sets"}
Fix $x \in G$. Because $G$ is open, there exists $\delta > 0$ such that $(x - \delta, x + \delta) \subseteq G$. In particular, $(x - \delta, x) \subseteq G$ and $(x, x + \delta) \subseteq G$, so the sets
$$
\begin{aligned}
A_x &= \{a \in \mathbb{R} : a < x \text{ and } (a, x) \subseteq G\}, \\
B_x &= \{b \in \mathbb{R} : b > x \text{ and } (x, b) \subseteq G\}
\end{aligned}
$$
are nonempty (containing $x - \delta$ and $x + \delta$, respectively). Working in the extended real number system $[-\infty, +\infty]$, define
$$
a_x = \inf A_x \in [-\infty, x), \qquad b_x = \sup B_x \in (x, +\infty],
$$
and put $I_x = (a_x, b_x) = \{t \in \mathbb{R} : a_x < t < b_x\}$. Since $a_x \le x - \delta < x < x + \delta \le b_x$, we have $x \in I_x$.
::::

::::step[Step 2: Proving I_x ⊆ G and Endpoints Are Outside G]{#step-2 uses="step-1" cites="strategy-reexpressing-negations-and-contradiction"}
First, we show $I_x \subseteq G$. Let $t \in (a_x, b_x)$.
* If $t = x$, then $t \in G$ by choice of $x$.
* If $a_x < t < x$, then by definition of infimum $t$ is not a lower bound of $A_x$, so there exists $a \in A_x$ with $a_x \le a < t < x$. Since $(a, x) \subseteq G$, we get $t \in G$.
* If $x < t < b_x$, then $t$ is not an upper bound of $B_x$, so there exists $b \in B_x$ with $x < t < b \le b_x$. Since $(x, b) \subseteq G$, we get $t \in G$.

Thus $x \in I_x \subseteq G$ for every $x \in G$, and consequently
$$
G = \bigcup_{x \in G} I_x.
$$

:::warrant[Maximality of Endpoints]{#warrant-endpoints-outside}
If $a_x > -\infty$ (so $a_x \in \mathbb{R}$), then $a_x \notin G$. Indeed, suppose $a_x \in G$; since $G$ is open, there exists $\varepsilon > 0$ such that $(a_x - \varepsilon, a_x + \varepsilon) \subseteq G$. Pick $t$ with $a_x < t < \min(a_x + \varepsilon, x)$. Because $(a_x, x) \subseteq I_x \subseteq G$, every $u \in (a_x - \varepsilon, x)$ lies either in $(a_x - \varepsilon, a_x + \varepsilon) \subseteq G$ (when $u \le t$) or in $(a_x, x) \subseteq G$ (when $u > a_x$). Thus $(a_x - \varepsilon, x) \subseteq G$, so $a_x - \varepsilon \in A_x$, contradicting $a_x = \inf A_x$. Symmetrically, if $b_x < +\infty$, then $b_x \notin G$.
:::
::::

::::step[Step 3: Pairwise Disjointness of Distinct Segments]{#step-3 uses="step-2"}
Let $\mathcal{C} = \{I_x : x \in G\}$ be the collection of all distinct segments obtained in this way. We claim that for any $x, y \in G$, either $I_x = I_y$ or $I_x \cap I_y = \emptyset$.

Suppose $I_x \cap I_y \ne \emptyset$, and choose $z \in I_x \cap I_y$. Then $a_x < z < b_x$ and $a_y < z < b_y$.
* If $a_x < a_y$, then $a_y \in \mathbb{R}$ (as $-\infty \le a_x < a_y < z < +\infty$) and $a_x < a_y < z < b_x$, so $a_y \in (a_x, b_x) = I_x \subseteq G$, contradicting Step 2 ($a_y \notin G$). By symmetry, $a_y < a_x$ is also impossible. Hence $a_x = a_y$.
* Similarly, if $b_x < b_y$, then $b_x \in \mathbb{R}$ and $a_y < z < b_x < b_y$, so $b_x \in (a_y, b_y) = I_y \subseteq G$, contradicting $b_x \notin G$. Symmetrically $b_y < b_x$ is impossible, so $b_x = b_y$.

Therefore $I_x = (a_x, b_x) = (a_y, b_y) = I_y$. Thus the members of $\mathcal{C}$ are pairwise disjoint, and $G = \bigcup_{I \in \mathcal{C}} I$.
::::

::::step[Step 4: Countability of C via Density of Q]{#step-4 uses="step-3" cites="rudin-ch2-ex-22,archimedean-property-and-density-of-q,countable-union-and-countability-of-q"}
By [[rudin-ch2-ex-22]] (or Theorem 1.20(b), [[archimedean-property-and-density-of-q]]), $\mathbb{Q}$ is countable and dense in $\mathbb{R}^1$. Hence every nonempty open segment $I \in \mathcal{C}$ contains at least one rational number $q \in \mathbb{Q} \cap I \subseteq \mathbb{Q} \cap G$.

Define a map $f : \mathbb{Q} \cap G \to \mathcal{C}$ by $f(q) = I_q$. For any $I \in \mathcal{C}$, pick $q \in \mathbb{Q} \cap I$; then $q \in I_q \cap I$, so by Step 3 we have $I_q = I$, i.e., $f(q) = I$. Thus $f$ is surjective onto $\mathcal{C}$. Since $\mathbb{Q} \cap G \subseteq \mathbb{Q}$ is at most countable, the collection $\mathcal{C}$ is at most countable.
::::

:::::

::::::

:::pitfall[Common Pitfalls & Edge Cases]
1. **Assuming every open set is a union of disjoint *bounded* segments:** If "segment" were restricted to $(a, b)$ with *finite* $a, b \in \mathbb{R}$, the theorem would fail for $G = \mathbb{R}^1$, $(0, +\infty)$, and $(-\infty, 0)$. Indeed, if $\mathbb{R}^1$ were a union of pairwise disjoint bounded segments and $(a, b)$ were one of them, then $b \in \mathbb{R}^1$ would belong to some other segment $(c, d)$ in the collection; since $c < b < d$, the point $\max(a, c) < t < b$ would lie in $(a, b) \cap (c, d) \ne \emptyset$, contradiction. Thus unbounded open rays $(a, +\infty)$, $(-\infty, b)$, and $(-\infty, +\infty)$ must be allowed.
2. **Choosing rationals without checking disjointness or surjectivity:** Mapping each $I \in \mathcal{C}$ to a rational $q_I \in I$ is injective precisely *because* the intervals in $\mathcal{C}$ are pairwise disjoint; without Step 3, two overlapping intervals could share the same rational! Notice also that using $f : \mathbb{Q} \cap G \to \mathcal{C}$ avoids invoking the Axiom of Choice altogether.
3. **Failure in higher dimensions $\mathbb{R}^k$ ($k \ge 2$):** An open disk in $\mathbb{R}^2$ cannot be decomposed into a countable union of disjoint open rectangles or open balls (connected open sets in $\mathbb{R}^2$ cannot be split into nonempty disjoint open pieces!). The 1-dimensional characterization relies on the connected components of an open subset of $\mathbb{R}^1$ being open intervals (cf. [[theorem-connected-subsets-of-r|Theorem 2.47]]).
:::

:::remark[Big-Picture Insight & Connections]
The maximal segments $I_x$ constructed above are precisely the **connected components** of the open set $G \subseteq \mathbb{R}^1$: by [[theorem-connected-subsets-of-r|Theorem 2.47]], every segment is connected, and because $a_x, b_x \notin G$, no connected subset of $G$ containing $x$ can extend beyond $I_x$. This canonical decomposition is the backbone of Lebesgue measure on $\mathbb{R}^1$ (where the outer measure of an open set is defined as the sum of the lengths of its disjoint component intervals) and of real analysis on open subsets of the real line.
:::
