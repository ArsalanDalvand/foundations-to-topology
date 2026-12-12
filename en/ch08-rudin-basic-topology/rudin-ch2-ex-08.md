---
uid: MK-YRMKK4
kind: problem
subtype: university_proof
slug: rudin-ch2-ex-08
status: canonical
schema_version: 2.0.0
lang: en
title_fa: تمرین ۲.۸ رودین — نقاط حدی مجموعه‌های باز و بسته در R^2
title_en: "Rudin Ex. 2.8 — Limit Points of Open and Closed Sets in R^2"
slogan_fa: هر نقطهٔ هر مجموعهٔ باز در R^2 نقطهٔ حدی آن است، اما مجموعه‌های بسته در R^2 می‌توانند نقاط تنها داشته باشند
slogan_en: Every point of an open set in R^2 is a limit point of the set, whereas closed sets in R^2 can possess isolated points.
msc_primary: '54E35'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: evaluate
bloom_knowledge: conceptual
dok: 3
sources:
  - rudin-pma-3e#Ch2.Ex8:p43
authors:
  - human:arsalan-dalvand
created: '2026-12-04T15:15:00Z'
updated: '2026-12-04T15:15:00Z'
rel_requires:
  - neighborhoods-limit-points-and-open-closed-sets
  - euclidean-space-inner-product-and-norm
rel_uses_technique:
  - strategy-proving-universal-goals
  - strategy-proving-existential-goals
tags:
  - open-set
  - closed-set
  - limit-point
  - isolated-point
  - euclidean-plane
  - rudin
  - stage1-english
---

:::question[Exercise 2.8 — Limit Points of Open and Closed Sets in R^2]{#problem}
Is every point of every :hyp[open set $E \subseteq \mathbb{R}^2$]{#H1} a limit point of $E$? Answer the same question for :hyp[closed sets in $\mathbb{R}^2$]{#H2}.
:::

:::hint[Hint 1: Framing & Setup]{#tier-1 tier=1 foldable}
Unpack Definitions 2.18(b), 2.18(e), and 2.18(f) in [[neighborhoods-limit-points-and-open-closed-sets]]. For an open set $E \subseteq \mathbb{R}^2$ and $\mathbf{x} \in E$, you are *given* one radius $r > 0$ with $N_r(\mathbf{x}) \subseteq E$, and you must show that *every* radius $\delta > 0$ yields a point $\mathbf{y} \in N_\delta(\mathbf{x}) \cap E$ with $\mathbf{y} \neq \mathbf{x}$.
:::

:::hint[Hint 2: Key Idea & Tools]{#tier-2 tier=2 foldable}
For the open-set question, take $s = \frac{1}{2}\min(r, \delta)$ and perturb $\mathbf{x}$ horizontally to $\mathbf{y} = \mathbf{x} + (s, 0)$. For the closed-set question, recall Definition 2.18(c) and (h): a closed set fails to have every point as a limit point precisely when it has an isolated point (i.e., when it is not perfect).
:::

:::hint[Hint 3: Proof Skeleton]{#tier-3 tier=3 foldable}
1. **Open sets (Yes):** Fix $\mathbf{x} \in E$. Extract $r > 0$ with $N_r(\mathbf{x}) \subseteq E$. For arbitrary $\delta > 0$, set $s = \frac{1}{2}\min(r, \delta) > 0$ and $\mathbf{y} = \mathbf{x} + (s, 0)$; verify $|\mathbf{y} - \mathbf{x}| = s$, so $\mathbf{y} \neq \mathbf{x}$, $\mathbf{y} \in N_r(\mathbf{x}) \subseteq E$, and $\mathbf{y} \in N_\delta(\mathbf{x})$.
2. **Closed sets (No):** Exhibit a closed set $E \subseteq \mathbb{R}^2$ with an isolated point—such as $E = \{(0, 0)\}$ or $E = \overline{B_1(\mathbf{0})} \cup \{(5, 0)\}$. Prove directly from Definition 2.18(b) and (d) that $E$ is closed yet has a non-limit point.
:::

::::::solution[Complete Rigorous Solution]{#solution foldable}

:::tip[Key Insight]
Every point $\mathbf{x}$ of an open set in $\mathbb{R}^2$ sits inside an open disk $N_r(\mathbf{x})$, so arbitrarily close points $\mathbf{x} + (s, 0)$ lie inside the set. By contrast, a closed set like $\{(0, 0)\}$ can trap an isolated point.
:::

:::::proof[Analysis of Open Sets and Closed Sets in R^2]

::::step[Step 1: Every Point of an Open Set in R^2 Is a Limit Point]{uses="H1" cites="neighborhoods-limit-points-and-open-closed-sets,euclidean-space-inner-product-and-norm,strategy-proving-universal-goals"}
**Answer for open sets:** **Yes**, every point of every open set $E \subseteq \mathbb{R}^2$ is a limit point of $E$.

If $E = \varnothing$, the universal statement "every point of $E$ is a limit point of $E$" holds vacuously because $E$ has no points. Suppose therefore that $E \neq \varnothing$, and let $\mathbf{x} = (x_1, x_2) \in E$ be arbitrary.

Since $E$ is open in $\mathbb{R}^2$ (Definition 2.18(f) in [[neighborhoods-limit-points-and-open-closed-sets]]), $\mathbf{x}$ is an interior point of $E$, so there exists a radius $r > 0$ such that
$$
N_r(\mathbf{x}) = \{\, \mathbf{z} \in \mathbb{R}^2 \mid |\mathbf{z} - \mathbf{x}| < r \,\} \subseteq E.
$$

To prove that $\mathbf{x}$ is a limit point of $E$, let $\delta > 0$ be an arbitrary radius and consider the neighborhood $N_\delta(\mathbf{x})$. Put
$$
s = \frac{1}{2}\min(r, \delta) > 0, \qquad \mathbf{y} = \mathbf{x} + (s, 0) = (x_1 + s, x_2) \in \mathbb{R}^2.
$$
By definition of the Euclidean norm in $\mathbb{R}^2$ ([[euclidean-space-inner-product-and-norm]]),
$$
|\mathbf{y} - \mathbf{x}| = |(s, 0)| = \sqrt{s^2 + 0^2} = s.
$$
Since $0 < s < \min(r, \delta)$, we obtain three conclusions:
1. $|\mathbf{y} - \mathbf{x}| = s > 0$, hence $\mathbf{y} \neq \mathbf{x}$.
2. $|\mathbf{y} - \mathbf{x}| = s < r$, hence $\mathbf{y} \in N_r(\mathbf{x}) \subseteq E$.
3. $|\mathbf{y} - \mathbf{x}| = s < \delta$, hence $\mathbf{y} \in N_\delta(\mathbf{x})$.

Thus every neighborhood $N_\delta(\mathbf{x})$ contains a point $\mathbf{y} \in E$ with $\mathbf{y} \neq \mathbf{x}$. Therefore $\mathbf{x}$ is a limit point of $E$.
::::

::::step[Step 2: Closed Sets in R^2 Need Not Have Every Point as a Limit Point]{uses="H2" cites="neighborhoods-limit-points-and-open-closed-sets,open-closed-duality-and-arbitrary-unions,strategy-proving-existential-goals"}
**Answer for closed sets:** **No**, a closed set $E \subseteq \mathbb{R}^2$ need not have every point as a limit point.

Consider the singleton set
$$
E = \{(0, 0)\} \subseteq \mathbb{R}^2.
$$
1. **$E$ is closed:** Let $\mathbf{p} \in \mathbb{R}^2$ be arbitrary.
   * If $\mathbf{p} = (0, 0)$, then $N_1(\mathbf{p}) \cap E = \{(0, 0)\}$ contains no point $\mathbf{q} \neq \mathbf{p}$, so $\mathbf{p}$ is not a limit point of $E$.
   * If $\mathbf{p} \neq (0, 0)$, then $r = |\mathbf{p}| > 0$, and for every $\mathbf{q} \in N_r(\mathbf{p})$ we have $|\mathbf{q} - \mathbf{p}| < r = |\mathbf{p}|$, so $\mathbf{q} \neq (0, 0)$. Hence $N_r(\mathbf{p}) \cap E = \varnothing$, and again $\mathbf{p}$ is not a limit point of $E$.

   Thus the set of limit points of $E$ is $E' = \varnothing \subseteq E$, which by Definition 2.18(d) means that $E$ is closed.
2. **Not every point of $E$ is a limit point of $E$:** As shown above, the point $(0, 0) \in E$ is an isolated point of $E$, not a limit point of $E$. $\blacksquare$

:::warrant[Infinite Counterexample with Nonempty Interior]
One can also take $E = \overline{B_1(\mathbf{0})} \cup \{(5, 0)\}$, where $\overline{B_1(\mathbf{0})} = \{\mathbf{x} \in \mathbb{R}^2 \mid |\mathbf{x}| \le 1\}$. Both $\overline{B_1(\mathbf{0})}$ and $\{(5, 0)\}$ are closed in $\mathbb{R}^2$, so their finite union $E$ is closed by Theorem 2.24(d) ([[open-closed-duality-and-arbitrary-unions]]). Yet for any $\mathbf{x} \in \overline{B_1(\mathbf{0})}$, the reverse triangle inequality gives $|\mathbf{x} - (5, 0)| \ge 5 - |\mathbf{x}| \ge 4 > 1$, so $N_1((5, 0)) \cap E = \{(5, 0)\}$ and $(5, 0)$ is not a limit point of $E$.
:::
::::

:::::

::::::

:::pitfall[Common Pitfalls & Edge Cases]
1. **Metric-space dependence:** The "yes" answer for open sets relies on the specific geometry of $\mathbb{R}^2$ (and holds in $\mathbb{R}^k$ for every $k \ge 1$), **not** in arbitrary metric spaces. In an infinite discrete metric space, $\{p\}$ is open yet $p$ is not a limit point of $\{p\}$.
2. **Assuming closed sets are perfect:** A closed set captures all of its *existing* limit points ($E' \subseteq E$), which does not force every point of $E$ to be a limit point ($E \subseteq E'$). Sets satisfying both $E$ closed and $E \subseteq E'$ are precisely the *perfect* sets (Definition 2.18(h)).
3. **Forgetting the empty set:** $\varnothing \subseteq \mathbb{R}^2$ is open, and every point of $\varnothing$ is vacuously a limit point of $\varnothing$.
:::

:::remark[Big-Picture Insight & Connections]
In $\mathbb{R}^k$ ($k \ge 1$), every nonempty open ball $N_r(\mathbf{x})$ is uncountable (in fact, has no isolated points) because $\mathbf{x}$ can be approached along the segment $\{\mathbf{x} + (s, 0, \dots, 0) \mid 0 < s < r\}$. Consequently, open subsets of $\mathbb{R}^k$ never have isolated points, whereas closed subsets can range from finite collections of isolated points to perfect sets such as closed balls or the Cantor set. Compare [[pitfall-open-closed-and-ball-closure]] for related geometric subtleties of balls in metric spaces.
:::
