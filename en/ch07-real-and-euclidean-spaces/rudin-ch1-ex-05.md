---
uid: MK-F0Z4BT
kind: problem
subtype: university_proof
slug: rudin-ch1-ex-05
status: canonical
schema_version: 2.0.0
lang: en
title_fa: 'تمرین ۱.۵ رودین — رابطهٔ اینفیمم مجموعه و سوپریمم قرینهٔ آن'
title_en: 'Rudin Exercise 1.5 — Infimum via Negated Supremum'
aliases:
  - Rudin Chapter 1 Exercise 5
slogan_fa: 'برای هر زیرمجموعهٔ ناتهی و از پایین کران‌دار A در R داریم inf A = -sup(-A)'
slogan_en: 'For any nonempty bounded-below subset A of R, inf A = -sup(-A).'
msc_primary: '26A03'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: apply
bloom_knowledge: procedural
dok: 3
answer_type: proof
sources:
  - 'rudin-pma-3e#Ch1.Ex5:p22'
authors:
  - 'human:arsalan-dalvand'
created: '2026-12-04T12:00:00Z'
updated: '2026-12-04T12:00:00Z'
rel_requires:
  - ordered-set-and-least-upper-bound-property
  - ordered-field-and-order-props
  - real-field-existence-theorem
  - theorem-lub-implies-glb
rel_applies_theorem:
  - real-field-existence-theorem
  - ordered-field-and-order-props
tags:
  - infimum
  - supremum
  - least-upper-bound
  - real-numbers
  - rudin
  - stage1-english
---

:::question[Exercise 1.5 — Infimum via Negated Supremum]{#problem}
Let :hyp[$A$ be a nonempty set of real numbers]{#H1} which is :hyp[bounded below]{#H2}. Let $-A$ be the set of all numbers $-x$, where $x \in A$. Prove that :goal[$\inf A = -\sup(-A)$]{#G}.
:::

:::hint[Hint 1: Framing & Setup]{#tier-1 tier=1 foldable}
Before manipulating $\sup(-A)$, justify why $\sup(-A)$ actually exists in $\mathbb{R}$! You must show that $-A$ is nonempty and bounded above in $\mathbb{R}$, then invoke [[real-field-existence-theorem]].
:::

:::hint[Hint 2: Key Idea & Tools]{#tier-2 tier=2 foldable}
Negation $t \mapsto -t$ reverses order in any ordered field (Rudin Proposition 1.18(a),(c), [[ordered-field-and-order-props]]): $u \le v$ if and only if $-v \le -u$. Therefore upper bounds of $-A$ correspond bijectively to negated lower bounds of $A$.
:::

:::hint[Hint 3: Proof Skeleton]{#tier-3 tier=3 foldable}
1. Verify $-A \neq \emptyset$ and $-A$ is bounded above (negate any lower bound $m$ of $A$), so $s = \sup(-A)$ exists in $\mathbb{R}$.
2. Show $-s$ is a lower bound of $A$ using $-x \le s \implies -s \le x$ for every $x \in A$.
3. Show no $\beta > -s$ is a lower bound of $A$ by noting $-\beta < s$, finding $-x \in -A$ with $-\beta < -x$, and concluding $x < \beta$.
:::

:::::solution[Complete Rigorous Solution]{#solution foldable}

:::tip[Key Insight]
Negation $t \mapsto -t$ reverses order on $\mathbb{R}$, turning lower bounds of $A$ into upper bounds of $-A$ and flipping $\sup(-A)$ directly into $\inf A = -\sup(-A)$.
:::

::::proof[Verification of Both Infimum Conditions from Definition 1.8]

:::step[Step 1: Establish Existence of sup(-A) in R]{uses="H1,H2" cites="real-field-existence-theorem,ordered-field-and-order-props"}
Because $A \subseteq \mathbb{R}$ is nonempty ($H1$), choose some $x_0 \in A$; then $-x_0 \in -A$, so $-A$ is nonempty. Because $A$ is bounded below ($H2$), there exists $m \in \mathbb{R}$ such that $m \le x$ for all $x \in A$. By Rudin Proposition 1.18(a),(c) ([[ordered-field-and-order-props]]) and Proposition 1.14(d) ([[field-axioms-and-arithmetic-props]]), multiplying $m \le x$ by $-1 < 0$ reverses the inequality:
$$
-x \le -m \qquad \text{for every } x \in A.
$$

Every element $y \in -A$ has the form $y = -x$ with $x \in A$, so $y \le -m$ for all $y \in -A$. Thus $-A$ is nonempty and bounded above in $\mathbb{R}$. By the least-upper-bound property of $\mathbb{R}$ ([[real-field-existence-theorem]]), $s = \sup(-A)$ exists in $\mathbb{R}$.
:::

:::step[Step 2: Prove That -s Is a Lower Bound of A]{uses="H1,H2" cites="ordered-set-and-least-upper-bound-property,ordered-field-and-order-props"}
Let $x \in A$ be arbitrary. Then $-x \in -A$. Since $s = \sup(-A)$ is an upper bound of $-A$ (Definition 1.8(i), [[ordered-set-and-least-upper-bound-property]]), we have
$$
-x \le s.
$$
Multiplying both sides by $-1 < 0$ and applying $-(-x) = x$ gives $-s \le x$. Since $x \in A$ was arbitrary, $-s$ is a lower bound of $A$.
:::

:::step[Step 3: Prove That No Number Greater Than -s Is a Lower Bound of A]{uses="H1,H2" proves="G" cites="ordered-set-and-least-upper-bound-property"}
Suppose $\beta \in \mathbb{R}$ satisfies $\beta > -s$. Multiplying by $-1 < 0$ gives $-\beta < -(-s) = s$. Since $s = \sup(-A)$, Definition 1.8(ii) implies that $-\beta$ is not an upper bound of $-A$. Consequently, there exists $y \in -A$ such that
$$
-\beta < y.
$$
By definition of $-A$, we may write $y = -x$ for some $x \in A$, so $-\beta < -x$. Multiplying by $-1 < 0$ yields $x < \beta$. Hence $\beta$ is not a lower bound of $A$.

Combining Steps 2 and 3, $-s$ is a lower bound of $A$ and no $\beta > -s$ is a lower bound of $A$. By Definition 1.8 (and uniqueness of infima),
$$
\inf A = -s = -\sup(-A),
$$
establishing ($G$). $\blacksquare$
:::

::::

:::::

:::pitfall[Common Pitfalls & Edge Cases]
1. **Assuming $\sup(-A)$ exists without proof:** Invoking $s = \sup(-A)$ without first showing $-A \neq \emptyset$ and $-A$ is bounded above skips a necessary prerequisite of the least-upper-bound property.
2. **Proving only that $-s$ is a lower bound of $A$:** Showing $-s \le x$ for all $x \in A$ only proves $-s \le \inf A$. One must also prove maximality (Step 3) to obtain equality $\inf A = -s$.
3. **Confusing $-A$ with the complement $\mathbb{R} \setminus A$:** Here $-A$ denotes the reflection $\{-x \mid x \in A\}$, not the set complement.
4. **Assuming the result holds in an arbitrary ordered set:** Unlike [[theorem-lub-implies-glb]] (which works in any ordered set with the LUB property), the identity $\inf A = -\sup(-A)$ uses the additive inverse $-x$ and order-compatibility of an ordered field.
:::

:::remark[Big-Picture Insight & Connections]
This exercise gives an alternative field-based route to the greatest-lower-bound property of $\mathbb{R}$ ([[theorem-lub-implies-glb]]): once $\mathbb{R}$ has the least-upper-bound property, every nonempty bounded-below subset $A \subseteq \mathbb{R}$ automatically has an infimum given explicitly by $-\sup(-A)$. Notice the symmetry with [[theorem-lub-implies-glb]]: that theorem avoids negation by working purely with the set of lower bounds in an arbitrary ordered set, whereas Exercise 1.5 exploits the reflection anti-automorphism $x \mapsto -x$ of $\mathbb{R}$.
:::
