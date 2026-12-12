---
uid: MK-C9G197
kind: problem
subtype: university_proof
slug: rudin-ch2-ex-20
status: canonical
schema_version: 2.0.0
lang: en
title_fa: تمرین ۲.۲۰ رودین — همبندی بستار و ناهمبندیِ ممکنِ درون مجموعه‌های همبند
title_en: Rudin Ex. 2.20 — Closures and Interiors of Connected Sets
aliases: []
slogan_fa: اثبات همبند بودن همیشگی بستارِ هر مجموعهٔ همبند در فضای متری دلخواه و ارائهٔ مثال نقض دو قرص بستهٔ مماس در R^2 برای ناهمبند بودن درون
slogan_en: Proving the closure of any connected set is connected, and giving two tangent closed unit disks in R^2 whose interior is disconnected
msc_primary: '54D05'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: analyze
bloom_knowledge: conceptual
dok: 3
sources:
  - rudin-pma-3e#Ex2.20:p44
authors:
  - human:arsalan-dalvand
created: '2026-12-04T15:30:00Z'
updated: '2026-12-04T15:30:00Z'
rel_requires:
  - separated-sets-and-connectedness
  - closure-of-a-set-and-supremum-membership
  - theorem-connected-subsets-of-r
  - neighborhoods-limit-points-and-open-closed-sets
rel_applies_theorem:
  - separated-sets-and-connectedness
  - closure-of-a-set-and-supremum-membership
  - theorem-connected-subsets-of-r
  - rudin-ch2-ex-19
rel_uses_technique:
  - strategy-reexpressing-negations-and-contradiction
  - strategy-proving-existential-goals
tags:
  - connectedness
  - closure
  - interior
  - counterexamples
  - euclidean-plane
  - rudin-ch2
  - stage1-english
---

:::question[Exercise 2.20 — Closures and Interiors of Connected Sets]{#problem}
Are closures and interiors of connected sets always connected? (Look at subsets of $\mathbb{R}^2$.)
:::

:::hint[Hint 1: Framing & Setup]{#tier-1 tier=1 foldable}
Split the question into two independent claims. First test whether the closure $\overline{E}$ of a connected subset $E$ of an arbitrary metric space $X$ must be connected. Second test whether the interior $E^\circ$ of a connected subset $E \subseteq \mathbb{R}^2$ must be connected.
:::

:::hint[Hint 2: Key Idea & Tools]{#tier-2 tier=2 foldable}
For closures: if $\overline{E} = A \cup B$ with $A, B$ separated, intersect with $E$ to get separated pieces $E \cap A$ and $E \cap B$; connectedness of $E$ forces $E \subseteq A$ (or $E \subseteq B$), and taking closures via [[closure-of-a-set-and-supremum-membership|Theorem 2.27(c)]] gives $\overline{E} \subseteq \overline{A}$, contradicting $B \neq \emptyset$. For interiors: glue two open unit disks in $\mathbb{R}^2$ at a single shared boundary point $(0, 0)$ by taking the union of two tangent closed unit disks.
:::

:::hint[Hint 3: Proof Skeleton]{#tier-3 tier=3 foldable}
1. **Closures (Yes, always):** Assume $\overline{E} = A \cup B$ with $A, B$ nonempty and separated. Show $E \cap A$ and $E \cap B$ are separated, deduce one is empty (say $E \cap B = \emptyset$), conclude $E \subseteq A \implies \overline{E} \subseteq \overline{A}$, and deduce $B \subseteq \overline{A} \cap B = \emptyset$.
2. **Interiors (No, in general):** Take $E = D_1 \cup D_2 \subseteq \mathbb{R}^2$, where $D_1 = \overline{B_1(-1, 0)}$ and $D_2 = \overline{B_1(1, 0)}$.
3. Prove $E$ is connected using segments from $(0, 0) \in D_1 \cap D_2$ and [[theorem-connected-subsets-of-r|Theorem 2.47]] on $[0, 1]$.
4. Prove $E^\circ = N_1(-1, 0) \cup N_1(1, 0)$, and show these two nonempty disjoint open balls separate $E^\circ$ by [[rudin-ch2-ex-19|Exercise 2.19(b)]].
:::

::::::solution[Complete Rigorous Solution]{#solution foldable}

**Summary of Answers:**

1. **Closures:** **Yes.** The closure $\overline{E}$ of any connected subset $E$ in any metric space $X$ is always connected.
2. **Interiors:** **No.** The interior $E^\circ$ of a connected subset $E \subseteq \mathbb{R}^2$ need not be connected.

:::tip[Key Insight]
Adding limit points to a connected set cannot create a separation, because any separation of $\overline{E}$ restricts to a separation of $E$ unless one piece misses $E$ entirely. By contrast, taking interiors strips away boundary points—so two open disks in $\mathbb{R}^2$ joined at $(0, 0)$ lose their bridge in $E^\circ$.
:::

:::::proof[Part 1: The Closure of Every Connected Set Is Connected]{#proof-closure}

::::step[Step 1: Intersect a Hypothetical Separation of E-bar with E]{#step-cl-1 cites="separated-sets-and-connectedness,closure-of-a-set-and-supremum-membership"}
Let $E$ be a connected subset of a metric space $X$, and suppose for contradiction that $\overline{E}$ is not connected. Then there exist nonempty separated subsets $A, B \subseteq X$ such that

$$
\overline{E} = A \cup B, \qquad A \cap \overline{B} = \emptyset, \qquad \overline{A} \cap B = \emptyset.
$$

Define $A_1 = E \cap A$ and $B_1 = E \cap B$. Since $E \subseteq \overline{E} = A \cup B$, we have $E = A_1 \cup B_1$. Moreover, $A_1 \subseteq A$ and $B_1 \subseteq B$ imply $\overline{A_1} \subseteq \overline{A}$ and $\overline{B_1} \subseteq \overline{B}$ (by [[closure-of-a-set-and-supremum-membership|Theorem 2.27(c)]], since $\overline{A}$ and $\overline{B}$ are closed). Consequently,

$$
A_1 \cap \overline{B_1} \subseteq A \cap \overline{B} = \emptyset,
\qquad
\overline{A_1} \cap B_1 \subseteq \overline{A} \cap B = \emptyset,
$$

so $A_1$ and $B_1$ are separated.
::::

::::step[Step 2: Use Connectedness of E and Closure Monotonicity to Derive a Contradiction]{#step-cl-2 uses="step-cl-1" cites="closure-of-a-set-and-supremum-membership,separated-sets-and-connectedness"}
Because $E = A_1 \cup B_1$ is connected and $A_1, B_1$ are separated, at least one of $A_1$ or $B_1$ must be empty. Without loss of generality (interchanging $A$ and $B$ if necessary), assume $B_1 = E \cap B = \emptyset$.

Then $E = A_1 \subseteq A \subseteq \overline{A}$. Since $\overline{A}$ is closed by [[closure-of-a-set-and-supremum-membership|Theorem 2.27(a)]], [[closure-of-a-set-and-supremum-membership|Theorem 2.27(c)]] yields $\overline{E} \subseteq \overline{A}$. Because $B \subseteq \overline{E}$, it follows that $B \subseteq \overline{A}$, and therefore

$$
B = \overline{A} \cap B = \emptyset,
$$

contradicting $B \neq \emptyset$. Hence $\overline{E}$ is connected.
::::

:::::

:::::proof[Part 2: Counterexample Showing the Interior Need Not Be Connected]{#proof-interior}

::::step[Step 1: Define Two Tangent Closed Unit Disks in R^2]{#step-int-1}
In $\mathbb{R}^2$ (with the Euclidean metric), define the two closed unit disks

$$
\begin{aligned}
D_1 &= \{(x, y) \in \mathbb{R}^2 : (x + 1)^2 + y^2 \le 1\}, \\
D_2 &= \{(x, y) \in \mathbb{R}^2 : (x - 1)^2 + y^2 \le 1\},
\end{aligned}
$$

centered at $\mathbf{c}_1 = (-1, 0)$ and $\mathbf{c}_2 = (1, 0)$, respectively, and put $E = D_1 \cup D_2$. Notice that $\mathbf{0} = (0, 0) \in D_1 \cap D_2$.
::::

::::step[Step 2: Prove E Is Connected]{#step-int-2 uses="step-int-1" cites="theorem-connected-subsets-of-r,separated-sets-and-connectedness"}
Suppose for contradiction that $E = A \cup B$ where $A$ and $B$ are nonempty separated subsets of $\mathbb{R}^2$. Without loss of generality, assume $\mathbf{0} \in A$. Since $B \neq \emptyset$, pick a point $\mathbf{b} \in B$. Because $A \cap B = \emptyset$, we have $\mathbf{b} \neq \mathbf{0}$.

Either $\mathbf{b} \in D_1$ or $\mathbf{b} \in D_2$; say $\mathbf{b} \in D_j$ ($j \in \{1, 2\}$) with center $\mathbf{c}_j$. For every $t \in [0, 1]$, set $\mathbf{p}(t) = t\mathbf{b} = (1 - t)\mathbf{0} + t\mathbf{b}$. By the triangle inequality in $\mathbb{R}^2$,

$$
|\mathbf{p}(t) - \mathbf{c}_j|
= \bigl|(1 - t)(\mathbf{0} - \mathbf{c}_j) + t(\mathbf{b} - \mathbf{c}_j)\bigr|
\le (1 - t)|\mathbf{0} - \mathbf{c}_j| + t|\mathbf{b} - \mathbf{c}_j|
\le (1 - t)\cdot 1 + t \cdot 1 = 1,
$$

so $\mathbf{p}(t) \in D_j \subseteq E$ for all $t \in [0, 1]$.

Define $A_0 = \{t \in [0, 1] : \mathbf{p}(t) \in A\}$ and $B_0 = \{t \in [0, 1] : \mathbf{p}(t) \in B\}$. Then $[0, 1] = A_0 \cup B_0$, with $0 \in A_0$ and $1 \in B_0$. We check that $A_0$ and $B_0$ are separated in $\mathbb{R}^1$:

* If $t \in \overline{A_0} \cap B_0$, then $\mathbf{p}(t) \in B$. Since $\overline{A} \cap B = \emptyset$, $\mathbf{p}(t) \notin \overline{A}$, so there exists $\varepsilon > 0$ such that $N_\varepsilon(\mathbf{p}(t)) \cap A = \emptyset$. Taking $r = \varepsilon / |\mathbf{b}| > 0$, for every $s \in \mathbb{R}$ with $|s - t| < r$ we have $|\mathbf{p}(s) - \mathbf{p}(t)| = |s - t|\cdot|\mathbf{b}| < \varepsilon$, hence $\mathbf{p}(s) \notin A$ and $s \notin A_0$. Thus $N_r(t) \cap A_0 = \emptyset$, contradicting $t \in \overline{A_0}$.
* By the same argument, $A_0 \cap \overline{B_0} = \emptyset$.

Thus $A_0$ and $B_0$ are nonempty separated sets whose union is $[0, 1]$, contradicting [[theorem-connected-subsets-of-r|Theorem 2.47]] ($[0, 1]$ is connected in $\mathbb{R}^1$). Therefore $E$ is connected.
::::

::::step[Step 3: Compute the Interior E^o Explicitly]{#step-int-3 uses="step-int-1" cites="neighborhoods-limit-points-and-open-closed-sets"}
Let $U_1 = N_1(\mathbf{c}_1) = \{(x, y) : (x + 1)^2 + y^2 < 1\}$ and $U_2 = N_1(\mathbf{c}_2) = \{(x, y) : (x - 1)^2 + y^2 < 1\}$. We prove that $E^\circ = U_1 \cup U_2$.

1. **$U_1 \cup U_2 \subseteq E^\circ$:** Each open ball $U_1, U_2$ is open in $\mathbb{R}^2$ (Theorem 2.19) and contained in $D_1 \cup D_2 = E$, so $U_1 \cup U_2$ is an open subset of $E$. Every point of $U_1 \cup U_2$ is therefore an interior point of $E$.
2. **$E^\circ \subseteq U_1 \cup U_2$:** Take any $(x, y) \in E \setminus (U_1 \cup U_2)$ and any $r > 0$. We exhibit a point in $N_r(x, y) \setminus E$:
   * **Case A ($(x, y) = (0, 0)$):** Let $\delta = \min(r/2, 1/2) > 0$. Then $(0, \delta) \in N_r(0, 0)$, while $(0 \pm 1)^2 + \delta^2 = 1 + \delta^2 > 1$, so $(0, \delta) \notin D_1 \cup D_2 = E$.
   * **Case B ($(x, y) \in (D_1 \setminus U_1) \setminus \{(0, 0)\}$):** Then $(x + 1)^2 + y^2 = 1$ and $(x, y) \neq (0, 0)$, which forces $x < 0$ (since $x \ge 0$ would yield $(x + 1)^2 \ge 1$ and hence $x = y = 0$). Let $t = \min(r/2, -x/2) > 0$ and put $\mathbf{z} = (x_1, y_1) = \mathbf{c}_1 + (1 + t)(x + 1, y)$. Then $|\mathbf{z} - (x, y)| = t|(x+1, y)| = t < r$, so $\mathbf{z} \in N_r(x, y)$; $|\mathbf{z} - \mathbf{c}_1| = 1 + t > 1$, so $\mathbf{z} \notin D_1$; and since $x + 1 \le 1$, we have $x_1 = x + t(x + 1) \le x + t \le x/2 < 0$, so $(x_1 - 1)^2 + y_1^2 > 1$ and $\mathbf{z} \notin D_2$.
   * **Case C ($(x, y) \in (D_2 \setminus U_2) \setminus \{(0, 0)\}$):** Symmetrically, $x > 0$; setting $t = \min(r/2, x/2) > 0$ and $\mathbf{z} = \mathbf{c}_2 + (1 + t)(x - 1, y)$ yields $\mathbf{z} \in N_r(x, y) \setminus (D_1 \cup D_2)$.

Hence no point of $E \setminus (U_1 \cup U_2)$ is an interior point of $E$, proving $E^\circ = U_1 \cup U_2$.
::::

::::step[Step 4: Show E^o Is Disconnected]{#step-int-4 uses="step-int-3" cites="rudin-ch2-ex-19,separated-sets-and-connectedness"}
Both $U_1$ and $U_2$ are nonempty ($\mathbf{c}_1 \in U_1$ and $\mathbf{c}_2 \in U_2$) and open in $\mathbb{R}^2$. Furthermore, if $(x, y) \in U_1$, then $(x + 1)^2 < 1 \implies x < 0$; if $(x, y) \in U_2$, then $(x - 1)^2 < 1 \implies x > 0$. Thus $U_1 \cap U_2 = \emptyset$.

Since $U_1$ and $U_2$ are nonempty disjoint open sets in $\mathbb{R}^2$, they are separated by [[rudin-ch2-ex-19|Exercise 2.19(b)]] (or directly because $\overline{U_1} \subseteq \{x \le 0\}$ and $\overline{U_2} \subseteq \{x \ge 0\}$). Since $E^\circ = U_1 \cup U_2$, the interior $E^\circ$ is not connected.
::::

:::::

::::::

:::pitfall[Common Pitfalls & Edge Cases]
1. **Concluding $E^\circ$ is connected in $\mathbb{R}^1$ generalizes to $\mathbb{R}^2$:** In $\mathbb{R}^1$, every connected set is an interval ([[theorem-connected-subsets-of-r|Theorem 2.47]]), whose interior is either empty or an open interval—hence always connected in $\mathbb{R}^1$. Rudin specifically hints *"Look at subsets of $\mathbb{R}^2$"* because you need at least two dimensions for two open regions to kiss at a single boundary point $(0, 0)$ that disappears when taking the interior!
2. **Assuming $\overline{A \cap E} = \overline{A} \cap \overline{E}$ in Part 1:** This equality does not hold in general; Part 1 only needs the valid monotonicity inclusion $A_1 \subseteq A \implies \overline{A_1} \subseteq \overline{A}$.
3. **Leaving out the proof that $E$ is connected or that $(0, 0) \notin E^\circ$:** In Part 2, asserting that "two disks touching at $(0, 0)$ are connected and have the open disks as interior" leaves logical gaps. You must prove both connectedness and $(0, \delta) \notin E$ explicitly.
:::

:::remark[Big-Picture Insight & Connections]
Part 1 actually proves a slightly stronger result by the exact same argument. Namely, if $E$ is connected and $E \subseteq S \subseteq \overline{E}$, then $S$ is also connected (so adding any subset of boundary points to a connected open set preserves connectedness).

Meanwhile, Part 2 shows why the interior operator $E \mapsto E^\circ$ fails to preserve connectedness in $\mathbb{R}^k$ for $k \ge 2$. A single pinch point $(0, 0)$ can join two components in $E$ without having any two-dimensional neighborhood inside $E$, so $E^\circ$ removes the bridge.
:::
