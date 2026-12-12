---
uid: MK-TDMRAB
kind: problem
subtype: university_proof
slug: rudin-ch1-ex-04
status: canonical
schema_version: 2.0.0
lang: en
title_fa: 'تمرین ۱.۴ رودین — مقایسهٔ کران پایین و کران بالای یک مجموعهٔ ناتهی'
title_en: 'Rudin Exercise 1.4 — Lower Bounds Never Exceed Upper Bounds'
aliases:
  - Rudin Chapter 1 Exercise 4
slogan_fa: 'در هر مجموعهٔ مرتب، هر کران پایین یک زیرمجموعهٔ ناتهی کوچکتر یا مساوی هر کران بالای آن است'
slogan_en: 'For a nonempty subset E of an ordered set, any lower bound alpha and upper bound beta satisfy alpha <= beta.'
msc_primary: '26A03'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: apply
bloom_knowledge: conceptual
dok: 2
answer_type: proof
sources:
  - 'rudin-pma-3e#Ch1.Ex4:p22'
authors:
  - 'human:arsalan-dalvand'
created: '2026-12-04T12:00:00Z'
updated: '2026-12-04T12:00:00Z'
rel_requires:
  - ordered-set-and-least-upper-bound-property
rel_applies_theorem:
  - ordered-set-and-least-upper-bound-property
tags:
  - ordered-set
  - upper-bound
  - lower-bound
  - rudin
  - stage1-english
---

:::question[Exercise 1.4 — Lower Bounds Never Exceed Upper Bounds]{#problem}
Let :hyp[$E$ be a nonempty subset of an ordered set $S$]{#H1}; suppose :hyp[$\alpha$ is a lower bound of $E$]{#H2} and :hyp[$\beta$ is an upper bound of $E$]{#H3}. Prove that :goal[$\alpha \le \beta$]{#G}.
:::

:::hint[Hint 1: Framing & Setup]{#tier-1 tier=1 foldable}
Notice how little structure is assumed: $S$ is merely an ordered set ([[ordered-set-and-least-upper-bound-property]]), with no arithmetic operations and no least-upper-bound property. You cannot invoke $\sup E$ or $\inf E$.
:::

:::hint[Hint 2: Key Idea & Tools]{#tier-2 tier=2 foldable}
Use the hypothesis that $E$ is nonempty to pick a single witness $x \in E$. Compare both $\alpha$ and $\beta$ with $x$.
:::

:::hint[Hint 3: Proof Skeleton]{#tier-3 tier=3 foldable}
1. Choose $x \in E$ (possible because $E \neq \emptyset$).
2. Apply Definition 1.7 of lower bound to get $\alpha \le x$, and Definition 1.7 of upper bound to get $x \le \beta$.
3. Combine $\alpha \le x$ and $x \le \beta$ via the transitivity of the strict order $<$ (Definition 1.5(ii)) across the four equality/strict-inequality cases to conclude $\alpha \le \beta$.
:::

:::::solution[Complete Rigorous Solution]{#solution foldable}

:::tip[Key Insight]
Without arithmetic or suprema, nonemptiness alone supplies a single bridge element $x \in E$ linking every lower bound $\alpha$ to every upper bound $\beta$ via $\alpha \le x \le \beta$.
:::

::::proof[Direct Witness Proof via Transitivity of Order]

:::step[Step 1: Pick a Witness Element in E]{uses="H1"}
Because $E$ is nonempty ($H1$), there exists at least one element $x \in E$.
:::

:::step[Step 2: Apply the Definitions of Lower and Upper Bound]{uses="H2,H3" cites="ordered-set-and-least-upper-bound-property"}
By Rudin Definition 1.7 ([[ordered-set-and-least-upper-bound-property]]):
1. Since $\alpha$ is a lower bound of $E$ ($H2$) and $x \in E$, we have $\alpha \le x$ (meaning $\alpha < x$ or $\alpha = x$).
2. Since $\beta$ is an upper bound of $E$ ($H3$) and $x \in E$, we have $x \le \beta$ (meaning $x < \beta$ or $x = \beta$).
:::

:::step[Step 3: Deduce Alpha <= Beta by Case Analysis and Transitivity]{proves="G" cites="ordered-set-and-least-upper-bound-property"}
We check all four cases arising from $\alpha \le x$ and $x \le \beta$ using Definition 1.5(ii) (transitivity of $<$):
1. If $\alpha = x$ and $x = \beta$, then $\alpha = \beta$.
2. If $\alpha = x$ and $x < \beta$, then substituting $\alpha = x$ gives $\alpha < \beta$.
3. If $\alpha < x$ and $x = \beta$, then substituting $x = \beta$ gives $\alpha < \beta$.
4. If $\alpha < x$ and $x < \beta$, then transitivity of $<$ yields $\alpha < \beta$.

In every case, either $\alpha < \beta$ or $\alpha = \beta$, which means $\alpha \le \beta$ ($G$). $\blacksquare$
:::

::::

:::::

:::pitfall[Common Pitfalls & Edge Cases]
1. **Why $E \neq \emptyset$ is indispensable:** If $E = \emptyset$ in $\mathbb{R}$, every real number $u \in \mathbb{R}$ vacuously satisfies $(\forall x \in \emptyset)(u \le x)$ and $(\forall x \in \emptyset)(x \le u)$. Thus $\alpha = 10$ is a lower bound of $\emptyset$ and $\beta = -3$ is an upper bound of $\emptyset$, yet $\alpha > \beta$.
2. **Assuming $\inf E$ or $\sup E$ exists:** An arbitrary ordered set $S$ (such as $\mathbb{Q}$) need not have the least-upper-bound property, so $\inf E$ and $\sup E$ need not exist in $S$. Even when they do exist, the exercise only requires picking one point $x \in E$.
3. **Writing strict inequality $\alpha < \beta$:** Equality $\alpha = \beta$ can occur—for instance, when $E = \{c\}$ is a singleton and $\alpha = \beta = c$.
:::

:::remark[Big-Picture Insight & Connections]
This elementary lemma explains why $\inf E \le \sup E$ whenever both exist for a nonempty subset $E$ of an ordered set, and why bounded nonempty intervals satisfy $a \le b$. More fundamentally, it isolates the exact logical role of nonemptiness in order theory: $E \neq \emptyset$ creates an intersection between the downward-closed cone $(-\infty, \beta]$ and the upward-closed cone $[\alpha, \infty)$, forcing $\alpha \le \beta$.
:::
