---
uid: MK-SVSFPR
kind: problem
subtype: university_proof
slug: rudin-ch2-ex-16
status: canonical
schema_version: 2.0.0
lang: en
title_fa: تمرین ۲.۱۶ رودین — مجموعهٔ بسته، کران‌دار و نافشرده در فضای متری Q
title_en: Rudin Ex. 2.16 — Closed, Bounded, Non-Compact Set in Q
aliases: []
slogan_fa: 'اثبات بسته، باز و کران‌دار بودن مجموعهٔ {p in Q : 2 < p^2 < 3} در فضای متری Q و اثبات نافشرده بودن آن با پوشش باز صریح'
slogan_en: 'Proving E = {p in Q : 2 < p^2 < 3} is closed, bounded, and open in Q, yet not compact via an explicit open cover'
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
  - rudin-pma-3e#Ex2.16:p44
authors:
  - human:arsalan-dalvand
created: '2026-12-04T15:30:00Z'
updated: '2026-12-04T15:30:00Z'
rel_requires:
  - open-covers-and-compact-sets
  - relative-openness-in-subspaces
  - archimedean-property-and-density-of-q
  - proof-irrationality-of-sqrt2
rel_applies_theorem:
  - theorem-heine-borel
  - theorem-compact-sets-are-closed
  - relative-openness-in-subspaces
rel_uses_technique:
  - strategy-proving-universal-goals
  - strategy-reexpressing-negations-and-contradiction
tags:
  - compactness
  - heine-borel
  - rational-numbers
  - clopen-sets
  - counterexamples
  - rudin-ch2
  - stage1-english
---

:::question[Exercise 2.16 — A Closed, Bounded, Non-Compact Subset of Q]{#problem}
Regard $\mathbb{Q}$, the set of all rational numbers, as a metric space, with $d(p, q) = |p - q|$. Let $E$ be the set of all $p \in \mathbb{Q}$ such that $2 < p^2 < 3$. Show that $E$ is closed and bounded in $\mathbb{Q}$, but that $E$ is not compact. Is $E$ open in $\mathbb{Q}$?
:::

:::hint[Hint 1: Framing & Setup]{#tier-1 tier=1 foldable}
First verify that no rational number $p$ satisfies $p^2 = 2$ or $p^2 = 3$. Consequently, in $\mathbb{Q}$, the strict inequalities $2 < p^2 < 3$ and the weak inequalities $2 \le p^2 \le 3$ define the exact same set $E$, which can also be written as $\mathbb{Q} \cap \bigl((-\sqrt{3}, -\sqrt{2}) \cup (\sqrt{2}, \sqrt{3})\bigr)$.
:::

:::hint[Hint 2: Key Idea & Tools]{#tier-2 tier=2 foldable}
To prove closedness and openness directly inside $\mathbb{Q}$, bound $|p^2 - q^2| = |p - q|\cdot|p + q|$ on small neighborhoods $N_r^{\mathbb{Q}}(q)$ using $|p + q| \le 2|q| + 1$ for $r \le 1$ (or apply [[relative-openness-in-subspaces|Theorem 2.30]]). To disprove compactness, construct an increasing open cover $G_n = \{p \in \mathbb{Q} : 2 + 1/n < p^2 < 3\}$ ($n \ge 2$) and use density of $\mathbb{Q}$ in $\mathbb{R}$ ([[archimedean-property-and-density-of-q|Theorem 1.20(b)]]).
:::

:::hint[Hint 3: Proof Skeleton]{#tier-3 tier=3 foldable}
1. **Boundedness:** Show $|p| < 2$ for every $p \in E$.
2. **Closedness in $\mathbb{Q}$:** Show $\mathbb{Q} \setminus E = \{q \in \mathbb{Q} : q^2 < 2\} \cup \{q \in \mathbb{Q} : q^2 > 3\}$ is open in $\mathbb{Q}$ via explicit $\mathbb{Q}$-neighborhoods.
3. **Openness in $\mathbb{Q}$ (Answer: Yes):** For each $p \in E$, find $r > 0$ such that $N_r^{\mathbb{Q}}(p) \subseteq E$ (or write $E = \mathbb{Q} \cap U$ with $U$ open in $\mathbb{R}$).
4. **Non-compactness:** Show $\{G_n\}_{n=2}^\infty$ with $G_n = \{p \in \mathbb{Q} : 2 + 1/n < p^2 < 3\}$ is an open cover of $E$ in $\mathbb{Q}$, and use density of $\mathbb{Q}$ between $\sqrt{2}$ and $\sqrt{2 + 1/N}$ to rule out any finite subcover.
:::

::::::solution[Complete Rigorous Solution]{#solution foldable}

**Summary of Answers:** $E$ is **closed**, **bounded**, and **open** in $\mathbb{Q}$ (hence clopen in $\mathbb{Q}$), yet $E$ is **not compact**. Notice first that $E$ is nonempty because $\frac{3}{2} \in \mathbb{Q}$ satisfies $\left(\frac{3}{2}\right)^2 = \frac{9}{4} \in (2, 3)$.

:::::proof[Complete Verification of All Four Properties]{#proof-ex-16}

::::step[Step 1: Irrationality of sqrt(2) and sqrt(3) and Boundedness of E]{#step-1 cites="proof-irrationality-of-sqrt2"}
By [[proof-irrationality-of-sqrt2|Theorem 1.1]], there is no $p \in \mathbb{Q}$ with $p^2 = 2$. Likewise, no $p \in \mathbb{Q}$ satisfies $p^2 = 3$: if $p = m/n$ in lowest terms with $\gcd(m, n) = 1$ and $m^2 = 3n^2$, then $3 \mid m^2$ forces $3 \mid m$, so $m = 3k$, giving $3k^2 = n^2$ and hence $3 \mid n$, contradicting $\gcd(m, n) = 1$.

For boundedness, every $p \in E$ satisfies $p^2 < 3 < 4$, which implies $|p| < 2$. Thus $d(p, 0) = |p| < 2$ for all $p \in E$, so $E \subseteq N_2^{\mathbb{Q}}(0)$, proving $E$ is bounded in $\mathbb{Q}$.
::::

::::step[Step 2: E Is Closed in Q]{#step-2 uses="step-1" cites="open-closed-duality-and-arbitrary-unions,neighborhoods-limit-points-and-open-closed-sets"}
Because $p^2 \neq 2$ and $p^2 \neq 3$ for all $p \in \mathbb{Q}$, the complement of $E$ in $\mathbb{Q}$ is

$$
E^c = \mathbb{Q} \setminus E = \{q \in \mathbb{Q} : q^2 < 2\} \cup \{q \in \mathbb{Q} : q^2 > 3\}.
$$

To show $E$ is closed in $\mathbb{Q}$, we prove $E^c$ is open in $\mathbb{Q}$ (Theorem 2.23). Let $q \in E^c$ be arbitrary. For any $p \in \mathbb{Q}$ with $|p - q| < r \le 1$, the triangle inequality gives $|p + q| = |p - q + 2q| \le |p - q| + 2|q| < 1 + 2|q|$, and hence

$$
|p^2 - q^2| = |p - q| \cdot |p + q| < r(2|q| + 1).
$$

We consider the two exhaustive cases for $q \in E^c$:

* **Case 1 ($q^2 < 2$):** Set $\varepsilon = 2 - q^2 > 0$ and $r = \min\left(1, \frac{\varepsilon}{2|q| + 1}\right) > 0$. For every $p \in N_r^{\mathbb{Q}}(q)$, we obtain $p^2 - q^2 \le |p^2 - q^2| < r(2|q| + 1) \le \varepsilon = 2 - q^2$, so $p^2 < 2$ and $p \in E^c$.
* **Case 2 ($q^2 > 3$):** Set $\varepsilon = q^2 - 3 > 0$ and $r = \min\left(1, \frac{\varepsilon}{2|q| + 1}\right) > 0$. For every $p \in N_r^{\mathbb{Q}}(q)$, we obtain $q^2 - p^2 \le |p^2 - q^2| < r(2|q| + 1) \le \varepsilon = q^2 - 3$, so $p^2 > 3$ and $p \in E^c$.

In both cases $N_r^{\mathbb{Q}}(q) \subseteq E^c$, so $E^c$ is open in $\mathbb{Q}$ and therefore $E$ is closed in $\mathbb{Q}$.
::::

::::step[Step 3: Answer to "Is E Open in Q?" — Yes]{#step-3 cites="neighborhoods-limit-points-and-open-closed-sets,relative-openness-in-subspaces"}
Yes, $E$ is open in $\mathbb{Q}$. Let $p \in E$, so $2 < p^2 < 3$. Put

$$
\varepsilon = \min(p^2 - 2,\, 3 - p^2) > 0, \qquad r = \min\left(1,\, \frac{\varepsilon}{2|p| + 1}\right) > 0.
$$

For any $q \in N_r^{\mathbb{Q}}(p)$, we have $|q - p| < r \le 1$, so $|q + p| \le |q - p| + 2|p| < 1 + 2|p|$ and

$$
|q^2 - p^2| = |q - p|\cdot|q + p| < r(2|p| + 1) \le \varepsilon.
$$

Consequently, $2 \le p^2 - \varepsilon < q^2 < p^2 + \varepsilon \le 3$, which yields $q \in E$. Thus $N_r^{\mathbb{Q}}(p) \subseteq E$, proving every $p \in E$ is an interior point of $E$ in $\mathbb{Q}$. (Equivalently, by [[relative-openness-in-subspaces|Theorem 2.30]], $E = \mathbb{Q} \cap \bigl((-\sqrt{3}, -\sqrt{2}) \cup (\sqrt{2}, \sqrt{3})\bigr)$ is the intersection of $\mathbb{Q}$ with an open subset of $\mathbb{R}$.)
::::

::::step[Step 4: E Is Not Compact in Q]{#step-4 uses="step-1,step-3" cites="open-covers-and-compact-sets,archimedean-property-and-density-of-q,relative-openness-in-subspaces"}
For each integer $n \ge 2$, define

$$
G_n = \left\{p \in \mathbb{Q} : 2 + \frac{1}{n} < p^2 < 3\right\}.
$$

Each $G_n$ is open in $\mathbb{Q}$: in $\mathbb{R}$, the set $U_n = \left(-\sqrt{3}, -\sqrt{2 + 1/n}\right) \cup \left(\sqrt{2 + 1/n}, \sqrt{3}\right)$ is open, and $G_n = \mathbb{Q} \cap U_n$, so $G_n$ is open relative to $\mathbb{Q}$ by [[relative-openness-in-subspaces|Theorem 2.30]] (or by the exact neighborhood estimate of Step 3 with $\varepsilon = \min(p^2 - (2 + 1/n),\, 3 - p^2)$).

Next, $\{G_n\}_{n=2}^\infty$ covers $E$: if $p \in E$, then $p^2 - 2 > 0$, so by the Archimedean property ([[archimedean-property-and-density-of-q|Theorem 1.20(a)]]) there exists an integer $n \ge 2$ with $\frac{1}{n} < p^2 - 2$, giving $2 + \frac{1}{n} < p^2 < 3$ and hence $p \in G_n$.

Suppose for contradiction that $\{G_n\}_{n=2}^\infty$ admits a finite subcover $\{G_{n_1}, \dots, G_{n_k}\}$, and set $N = \max\{n_1, \dots, n_k\} \ge 2$. Since $G_2 \subseteq G_3 \subseteq \cdots$, we have

$$
E \subseteq G_{n_1} \cup \dots \cup G_{n_k} = G_N.
$$

However, in $\mathbb{R}$ we have $\sqrt{2} < \sqrt{2 + 1/N}$. By density of $\mathbb{Q}$ in $\mathbb{R}$ ([[archimedean-property-and-density-of-q|Theorem 1.20(b)]]), there exists $p \in \mathbb{Q}$ such that

$$
\sqrt{2} < p < \sqrt{2 + \frac{1}{N}}.
$$

Squaring positive numbers gives $2 < p^2 < 2 + \frac{1}{N} < 3$ (since $N \ge 2$), so $p \in E$ while $p \notin G_N$, contradicting $E \subseteq G_N$. Therefore $\{G_n\}_{n=2}^\infty$ has no finite subcover, and $E$ is not compact.
::::

:::::

::::::

:::pitfall[Common Pitfalls & Edge Cases]
1. **Misapplying Heine–Borel in $\mathbb{Q}$:** The Heine–Borel theorem ([[theorem-heine-borel|Theorem 2.41]]) characterizes compactness as "closed and bounded" **only** in $\mathbb{R}^k$ (not in $\mathbb{Q}$). In $\mathbb{Q}$, $E$ is closed and bounded yet fails to be compact because its irrational limit points $\pm\sqrt{2}$ and $\pm\sqrt{3}$ lie outside $\mathbb{Q}$.
2. **Thinking "closed" and "open" are mutually exclusive:** A set can be both closed and open (clopen). Because $2 < p^2 < 3$ and $2 \le p^2 \le 3$ coincide on $\mathbb{Q}$, $E$ is simultaneously open and closed in $\mathbb{Q}$.
3. **Confusing openness in $\mathbb{Q}$ with openness in $\mathbb{R}$:** $E$ is open in the subspace $(\mathbb{Q}, |\cdot|)$, even though $E$ is neither open nor closed in $\mathbb{R}^1$ (every real neighborhood of a rational contains irrationals, and $\sqrt{2} \in \overline{E}^{\mathbb{R}} \setminus E$).
:::

:::remark[Big-Picture Insight & Connections]
Why does $E$ fail to be compact in $\mathbb{Q}$? By Theorem 2.33 and Theorem 2.34 ([[theorem-compact-sets-are-closed]]), compactness is an **intrinsic** property: $E$ is compact in $\mathbb{Q}$ if and only if $E$ is compact in $\mathbb{R}$, which would force $E$ to be closed in $\mathbb{R}$. Because $\sqrt{2}$ is a limit point of $E$ in $\mathbb{R}$ not belonging to $E$, $E$ cannot be compact in any metric space containing it (see [[pitfall-closed-bounded-not-compact]]).

Notice also that this very set $E$ exhibits the total disconnectedness of $\mathbb{Q}$: $E$ is a nontrivial clopen subset of $\mathbb{Q}$, decomposing $\mathbb{Q} = E \cup (\mathbb{Q} \setminus E)$ into two nonempty separated sets.
:::
