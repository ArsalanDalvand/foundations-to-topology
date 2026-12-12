---
uid: MK-TXPHEQ
kind: problem
subtype: university_proof
slug: rudin-ch2-ex-09
status: canonical
schema_version: 2.0.0
lang: en
title_fa: تمرین ۲.۹ رودین — درونِ مجموعه، ویژگی‌های آن و دوگانی با بستار
title_en: "Rudin Ex. 2.9 — Interior of a Set, Its Properties, and Duality with Closure"
slogan_fa: درونِ E بزرگ‌ترین مجموعهٔ بازِ درون E است و متمم آن با بستار متمم E برابر است، اما درون و بستار با یکدیگر جابه‌جا نمی‌شوند
slogan_en: The interior E° is the largest open subset of E and satisfies (E°)^c = cl(E^c), yet interior and closure do not commute.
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
  - rudin-pma-3e#Ch2.Ex9:p43
authors:
  - human:arsalan-dalvand
created: '2026-12-04T15:15:00Z'
updated: '2026-12-04T15:15:00Z'
rel_requires:
  - neighborhoods-limit-points-and-open-closed-sets
  - open-closed-duality-and-arbitrary-unions
  - closure-of-a-set-and-supremum-membership
rel_applies_theorem:
  - open-closed-duality-and-arbitrary-unions
  - closure-of-a-set-and-supremum-membership
rel_uses_technique:
  - strategy-conjunction-and-biconditional-proofs
  - strategy-proving-universal-goals
tags:
  - interior
  - closure
  - open-set
  - duality
  - counterexample
  - rudin
  - stage1-english
---

:::question[Exercise 2.9 — Properties of the Interior and Duality with Closure]{#problem}
Let :hyp[$E^\circ$ denote the set of all interior points of a set $E$ in a metric space $X$]{#H1}. *(See Definition 2.18(e); $E^\circ$ is called the **interior** of $E$.)*

1. **(a)** Prove that $E^\circ$ is always open.
2. **(b)** Prove that $E$ is open if and only if $E^\circ = E$.
3. **(c)** If $G \subseteq E$ and $G$ is open, prove that $G \subseteq E^\circ$.
4. **(d)** Prove that the complement of $E^\circ$ is the closure of the complement of $E$: $(E^\circ)^c = \overline{E^c}$.
5. **(e)** Do $E$ and $\overline{E}$ always have the same interiors?
6. **(f)** Do $E$ and $E^\circ$ always have the same closures?
:::

:::hint[Hint 1: Framing & Setup]{#tier-1 tier=1 foldable}
Parts (a)–(c) mirror Rudin Theorem 2.27 ([[closure-of-a-set-and-supremum-membership]]) with *open* and *interior* replacing *closed* and *closure*. For (a), use Rudin Theorem 2.19 ([[neighborhoods-open-and-infinite-limit-points]]) showing that every neighborhood $N_r(p)$ is itself open.
:::

:::hint[Hint 2: Key Idea & Tools]{#tier-2 tier=2 foldable}
For (d), write out the logical negation of $p \in E^\circ$, i.e., negate "$\exists\, r > 0$ such that $N_r(p) \subseteq E$," and compare it with $p \in \overline{E^c} = E^c \cup (E^c)'$. For (e) and (f), test a set in $\mathbb{R}^1$ that is dense yet has empty interior.
:::

:::hint[Hint 3: Proof Skeleton]{#tier-3 tier=3 foldable}
1. **(a):** For $p \in E^\circ$, choose $r > 0$ with $N_r(p) \subseteq E$. Since $N_r(p)$ is open, every $q \in N_r(p)$ has a neighborhood $N_s(q) \subseteq N_r(p) \subseteq E$, so $N_r(p) \subseteq E^\circ$.
2. **(b):** Use $E^\circ \subseteq E$ always, Definition 2.18(f), and part (a).
3. **(c):** Every $p \in G$ has a neighborhood $N_r(p) \subseteq G \subseteq E$, placing $p \in E^\circ$.
4. **(d):** Show $p \in (E^\circ)^c \iff \forall\, r > 0,\ N_r(p) \cap E^c \neq \varnothing \iff p \in E^c \cup (E^c)' = \overline{E^c}$.
5. **(e) & (f):** Take $E = \mathbb{Q} \subseteq \mathbb{R}^1$: verify $\mathbb{Q}^\circ = \varnothing$ and $\overline{\mathbb{Q}} = \mathbb{R}^1$, yielding both counterexamples simultaneously.
:::

::::::solution[Complete Rigorous Solution]{#solution foldable}

:::tip[Key Insight]
Interior and closure are exact De Morgan duals via $(E^\circ)^c = \overline{E^c}$, because failing to have a ball inside $E$ means every ball hits $E^c$. Yet passing between $E$, $E^\circ$, and $\overline{E}$ need not commute, as $\mathbb{Q} \subseteq \mathbb{R}^1$ shows.
:::

:::::proof[Interior Characterization, Duality, and Counterexamples]

::::step[Part (a): E^\circ Is Always Open]{uses="H1" cites="neighborhoods-limit-points-and-open-closed-sets,neighborhoods-open-and-infinite-limit-points"}
If $E^\circ = \varnothing$, it is vacuously open. Suppose $E^\circ \neq \varnothing$ and let $p \in E^\circ$ be arbitrary. By Definition 2.18(e) ([[neighborhoods-limit-points-and-open-closed-sets]]), there exists $r > 0$ such that $N_r(p) \subseteq E$.

We claim that $N_r(p) \subseteq E^\circ$. Let $q \in N_r(p)$. By Theorem 2.19 ([[neighborhoods-open-and-infinite-limit-points]]), $N_r(p)$ is open in $X$, so $q$ is an interior point of $N_r(p)$: there exists $s > 0$ such that $N_s(q) \subseteq N_r(p)$. Since $N_r(p) \subseteq E$, we have $N_s(q) \subseteq E$, which means $q$ is an interior point of $E$, i.e., $q \in E^\circ$. Thus $N_r(p) \subseteq E^\circ$, so $p$ is an interior point of $E^\circ$. Since $p \in E^\circ$ was arbitrary, $E^\circ$ is open.
::::

::::step[Part (b): E Is Open If and Only If E^\circ = E]{uses="H1" cites="neighborhoods-limit-points-and-open-closed-sets,strategy-conjunction-and-biconditional-proofs"}
First observe that $E^\circ \subseteq E$ for every subset $E \subseteq X$: if $p \in E^\circ$, then there exists $r > 0$ with $N_r(p) \subseteq E$, and since $d(p, p) = 0 < r$ gives $p \in N_r(p)$, we have $p \in E$.

1. **($\implies$):** Suppose $E$ is open. By Definition 2.18(f), every point $p \in E$ is an interior point of $E$, so $E \subseteq E^\circ$. Together with $E^\circ \subseteq E$, this yields $E^\circ = E$.
2. **($\Longleftarrow$):** Suppose $E^\circ = E$. By part (a), $E^\circ$ is open, and therefore $E$ is open.
::::

::::step[Part (c): E^\circ Contains Every Open Subset of E]{uses="H1" cites="neighborhoods-limit-points-and-open-closed-sets,strategy-proving-universal-goals"}
Suppose $G \subseteq E$ and $G$ is open. If $G = \varnothing$, then $\varnothing \subseteq E^\circ$ holds immediately. Otherwise let $p \in G$. Because $G$ is open, there exists $r > 0$ such that $N_r(p) \subseteq G$. Combining this with $G \subseteq E$ gives $N_r(p) \subseteq E$, so $p$ is an interior point of $E$, i.e., $p \in E^\circ$. Hence $G \subseteq E^\circ$.

*(Together with parts (a) and (b), $E^\circ$ is the largest open subset of $X$ contained in $E$.)*
::::

::::step[Part (d): Complement Duality (E^\circ)^c = \overline{E^c}]{uses="H1" cites="neighborhoods-limit-points-and-open-closed-sets,closure-of-a-set-and-supremum-membership"}
Let $p \in X$ be arbitrary. By Definition 2.18(e),
$$
\begin{aligned}
p \in E^\circ &\iff \exists\, r > 0 \text{ such that } N_r(p) \subseteq E \\
              &\iff \exists\, r > 0 \text{ such that } N_r(p) \cap E^c = \varnothing.
\end{aligned}
$$
Taking logical negations gives
$$
p \in (E^\circ)^c \iff \forall\, r > 0,\ N_r(p) \cap E^c \neq \varnothing.
$$
We verify that the right-hand condition is equivalent to $p \in \overline{E^c} = E^c \cup (E^c)'$:
1. If $p \in E^c$, then $p \in N_r(p) \cap E^c$ for every $r > 0$, so both $\forall\, r > 0,\ N_r(p) \cap E^c \neq \varnothing$ and $p \in \overline{E^c}$ hold.
2. If $p \notin E^c$, then for every $r > 0$, any point $q \in N_r(p) \cap E^c$ belongs to $E^c$ while $p \notin E^c$, forcing $q \neq p$. Hence in this case, $\forall\, r > 0,\ N_r(p) \cap E^c \neq \varnothing$ holds if and only if every neighborhood $N_r(p)$ contains a point $q \in E^c$ with $q \neq p$, which by Definition 2.18(b) means $p \in (E^c)'$.

Therefore, for every $p \in X$, $p \in (E^\circ)^c \iff p \in E^c \cup (E^c)' = \overline{E^c}$. Thus $(E^\circ)^c = \overline{E^c}$.

:::warrant[Alternative Duality Proof via Parts (a)–(c) and Theorem 2.27]
By part (a) and Theorem 2.23 ([[open-closed-duality-and-arbitrary-unions]]), $(E^\circ)^c$ is closed, and $E^\circ \subseteq E$ implies $E^c \subseteq (E^\circ)^c$; hence $\overline{E^c} \subseteq (E^\circ)^c$ by Theorem 2.27(c) ([[closure-of-a-set-and-supremum-membership]]). Conversely, $\overline{E^c}$ is closed and contains $E^c$, so $(\overline{E^c})^c$ is open and contained in $E$; by part (c), $(\overline{E^c})^c \subseteq E^\circ$, whence $(E^\circ)^c \subseteq \overline{E^c}$.
:::
::::

::::step[Parts (e) and (f): Interior and Closure Do Not Preserve Each Other]{uses="H1" cites="archimedean-property-and-density-of-q,proof-irrationality-of-sqrt2,closure-of-a-set-and-supremum-membership"}
**Answer to (e):** **No.** $E$ and $\overline{E}$ do not always have the same interiors.

**Answer to (f):** **No.** $E$ and $E^\circ$ do not always have the same closures.

A single set $E = \mathbb{Q} \subseteq \mathbb{R}^1$ refutes both claims simultaneously:
1. **Compute $\mathbb{Q}^\circ = \varnothing$:** Let $x \in \mathbb{R}^1$ and $r > 0$ be arbitrary. Choose $n \in \mathbb{Z}^+$ with $n > 2/r$ by the Archimedean property ([[archimedean-property-and-density-of-q]]).
   * If $x \notin \mathbb{Q}$, then $x \in N_r(x) \setminus \mathbb{Q}$, so $N_r(x) \not\subseteq \mathbb{Q}$.
   * If $x \in \mathbb{Q}$, consider $y = x + \frac{\sqrt{2}}{n}$. Since $0 < \frac{\sqrt{2}}{n} < \frac{2}{n} < r$, we have $y \in N_r(x)$. Moreover, $y \notin \mathbb{Q}$ because $\sqrt{2}$ is irrational ([[proof-irrationality-of-sqrt2]]) and $y \in \mathbb{Q}$ would imply $\sqrt{2} = n(y - x) \in \mathbb{Q}$. Again $N_r(x) \not\subseteq \mathbb{Q}$.

   Hence no $x \in \mathbb{R}^1$ is an interior point of $\mathbb{Q}$, so $\mathbb{Q}^\circ = \varnothing$.
2. **Compute $\overline{\mathbb{Q}} = \mathbb{R}^1$:** By Theorem 1.20(b) ([[archimedean-property-and-density-of-q]]), between any two distinct real numbers there lies a rational number. Hence for every $x \in \mathbb{R}^1$ and every $r > 0$, $(x, x + r) \cap \mathbb{Q} \neq \varnothing$, so every $x \in \mathbb{R}^1$ belongs to $\mathbb{Q} \cup \mathbb{Q}' = \overline{\mathbb{Q}}$. Thus $\overline{\mathbb{Q}} = \mathbb{R}^1$.
3. **Compare interiors for (e):** Since $\mathbb{R}^1$ is open in $\mathbb{R}^1$, part (b) gives $(\overline{\mathbb{Q}})^\circ = (\mathbb{R}^1)^\circ = \mathbb{R}^1$. Thus
   $$
   \mathbb{Q}^\circ = \varnothing \neq \mathbb{R}^1 = (\overline{\mathbb{Q}})^\circ.
   $$
4. **Compare closures for (f):** Since $\varnothing$ is closed in $\mathbb{R}^1$, Theorem 2.27(b) gives $\overline{\mathbb{Q}^\circ} = \overline{\varnothing} = \varnothing$. Thus
   $$
   \overline{\mathbb{Q}} = \mathbb{R}^1 \neq \varnothing = \overline{\mathbb{Q}^\circ}. \qquad \blacksquare
   $$
::::

:::::

::::::

:::pitfall[Common Pitfalls & Edge Cases]
1. **Confusing the inclusion direction for $E^\circ$ and $\overline{E}$:** Always $E^\circ \subseteq E \subseteq \overline{E}$. From part (c), $E^\circ \subseteq (\overline{E})^\circ$ and $\overline{E^\circ} \subseteq \overline{E}$ always hold, but as $E = \mathbb{Q}$ demonstrates, both inclusions can be maximally strict ($\varnothing \subsetneq \mathbb{R}^1$).
2. **Even simpler example for (f) alone:** For (f), the singleton $E = \{0\} \subseteq \mathbb{R}^1$ already works ($E^\circ = \varnothing$, so $\overline{E^\circ} = \varnothing \neq \{0\} = \overline{E}$), though $E = \{0\}$ fails to separate interiors in (e) because $(\overline{\{0\}})^\circ = \{0\}^\circ = \varnothing$.
3. **Assuming $E^\circ = (\overline{E})^\circ$ fails only for "pathological" sets:** Even for the punctured interval $E = (0, 1) \cup (1, 2) \subseteq \mathbb{R}^1$, we have $E^\circ = E$ while $\overline{E} = [0, 2]$ has interior $(\overline{E})^\circ = (0, 2) \neq E^\circ$.
:::

:::remark[Big-Picture Insight & Connections]
Parts (a)–(d) complete the exact duality between interior and closure. $E^\circ$ is the union of all open subsets of $E$, just as $\overline{E}$ is the intersection of all closed supersets of $E$, and complementation interchanges them via $(E^\circ)^c = \overline{E^c}$ and $(\overline{E})^c = (E^c)^\circ$.

Sets satisfying $E = (\overline{E})^\circ$ are called *regular open*, and sets satisfying $E = \overline{E^\circ}$ are called *regular closed*. Kuratowski's celebrated $14$-set theorem asks how many distinct sets can be generated from one set $E$ by repeatedly applying closure and complementation (equivalently, closure and interior).
:::
