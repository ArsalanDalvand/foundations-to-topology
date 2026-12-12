---
uid: MK-0EK6JE
kind: problem
subtype: university_proof
slug: rudin-ch1-ex-11
status: canonical
schema_version: 2.0.0
lang: en
title_fa: «تمرین ۱.۱۱ رودین — تجزیهٔ قطبی در C و تحلیل یکتایی»
title_en: "Rudin Ex. 1.11 — Polar Decomposition in C and Uniqueness"
slogan_fa: هر عدد مختلط به صورت z = rw با r >= 0 و |w| = 1 نوشته می‌شود؛ r همواره یکتاست اما w برای z = 0 دلخواه است
slogan_en: Every complex number factors as z = rw with r >= 0 and |w| = 1; r = |z| is always unique, while w fails uniqueness at z = 0.
msc_primary: '26A03'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: evaluate
bloom_knowledge: conceptual
dok: 3
sources:
  - rudin-pma-3e#Ch1.Ex11:p23
authors:
  - human:arsalan-dalvand
created: '2026-12-04T12:00:00Z'
updated: '2026-12-04T12:00:00Z'
rel_requires:
  - complex-field-and-modulus
rel_applies_theorem:
  - complex-field-and-modulus
rel_uses_technique:
  - strategy-disjunction-and-proof-by-cases
  - strategy-existence-and-uniqueness
tags:
  - complex-numbers
  - polar-decomposition
  - uniqueness
  - rudin
  - stage1-english
---

:::question[Exercise 1.11 — Polar Representation z = rw and Uniqueness]{#problem}
If :hyp[$z$ is a complex number]{#H1}, prove that there exists an $r \ge 0$ and a complex number $w$ with $|w| = 1$ such that $z = rw$. Are $w$ and $r$ always uniquely determined by $z$?
:::

:::hint[Hint 1: Framing & Setup]{#tier-1 tier=1 foldable}
Split existence into two cases: $z \neq 0$ and $z = 0$. When $z \neq 0$, what natural choices of $r$ and $w$ normalize $z$ onto the unit circle $\{w \in \mathbb{C} \mid |w| = 1\}$?
:::

:::hint[Hint 2: Key Idea & Tools]{#tier-2 tier=2 foldable}
Use the multiplicativity of modulus (Theorem 1.33(c) in [[complex-field-and-modulus]]): if $z = rw$ with $r \ge 0$ and $|w| = 1$, taking the modulus of both sides forces $|z| = r|w| = r$, pinning down $r$ unconditionally!
:::

:::hint[Hint 3: Proof Skeleton]{#tier-3 tier=3 foldable}
1. **Existence for $z \neq 0$:** Set $r = |z| > 0$ and $w = z/|z|$. Verify $z = rw$ and $|w| = 1$.
2. **Existence for $z = 0$:** Set $r = 0$ and $w = 1$ (since $|1| = 1$ and $0 \cdot 1 = 0$).
3. **Uniqueness of $r$:** From $z = rw$, $r \ge 0$, and $|w| = 1$, deduce $|z| = r$ for *every* $z \in \mathbb{C}$ (including $z = 0$).
4. **Uniqueness of $w$:** Show $w = z/|z|$ is uniquely forced when $z \neq 0$, whereas when $z = 0$, *every* $w \in \mathbb{C}$ with $|w| = 1$ satisfies $0 = 0 \cdot w$.
:::

::::::solution[Complete Rigorous Solution]{#solution foldable}

:::tip[Key Insight]
Divide $z$ by its own length $r = |z|$ whenever $z \neq 0$ to project onto the unit circle, and handle $z = 0$ separately—where $r = 0$ stays unique while every unit $w$ works.
:::

:::::proof[Existence and Case-by-Case Uniqueness of Polar Decomposition]

::::step[Step 1: Prove Existence When z is Nonzero]{uses="H1" cites="complex-field-and-modulus,strategy-disjunction-and-proof-by-cases"}
Assume $z \neq 0$. By Theorem 1.33(a) in [[complex-field-and-modulus]], $r = |z| > 0$ (hence $r \ge 0$ and $r \neq 0$). Since $r \in \mathbb{R} \subseteq \mathbb{C}$ is nonzero, its multiplicative inverse $1/r$ exists in $\mathbb{C}$, so we may set
$$
w = \frac{z}{r} = \frac{z}{|z|}.
$$
Then $rw = |z| \cdot \frac{z}{|z|} = z$, and by Theorem 1.33(c) together with $|1/r| = 1/r$ (as $r > 0$),
$$
|w| = \left|\frac{1}{r} \cdot z\right| = \left|\frac{1}{r}\right| |z| = \frac{1}{|z|} |z| = 1.
$$
::::

::::step[Step 2: Prove Existence When z = 0]{uses="H1" cites="complex-field-and-modulus"}
Assume $z = 0$. Choose $r = 0 \ge 0$ and $w = 1$. Then $|w| = |1| = 1$ and $rw = 0 \cdot 1 = 0 = z$. Thus existence holds for every $z \in \mathbb{C}$.
::::

::::step[Step 3: Determine Uniqueness of r for All z]{uses="H1" cites="complex-field-and-modulus,strategy-existence-and-uniqueness"}
**Answer to uniqueness:** $r$ is **always uniquely determined** by $z$ (namely $r = |z|$), whereas $w$ is uniquely determined **if and only if $z \neq 0$**.

Indeed, suppose $z = rw$ with $r \ge 0$ and $|w| = 1$. Taking the modulus of both sides and using Theorem 1.33(c) in [[complex-field-and-modulus]], we get
$$
|z| = |rw| = |r| \cdot |w| = r \cdot 1 = r,
$$
where $|r| = r$ because $r \ge 0$. Hence $r = |z|$ is uniquely forced for *every* $z \in \mathbb{C}$, including $z = 0$ (where $r = |0| = 0$).
::::

::::step[Step 4: Determine Uniqueness of w by Cases]{uses="H1" cites="field-axioms-and-arithmetic-props,strategy-disjunction-and-proof-by-cases"}
* **Case 1 ($z \neq 0$):** By Step 3, $r = |z| > 0$, so $r$ is invertible. Multiplying $z = rw$ by $1/r$ uniquely forces
  $$
  w = \frac{z}{r} = \frac{z}{|z|}.
  $$
  Thus both $r$ and $w$ are uniquely determined when $z \neq 0$.
* **Case 2 ($z = 0$):** By Step 3, $r = 0$. For *any* complex number $w$ on the unit circle $|w| = 1$ (for example, $w = 1$ and $w = i$, or $w = -1$), we have
  $$
  0 \cdot w = 0 = z
  $$
  by Proposition 1.16(a) in [[field-axioms-and-arithmetic-props]]. Since $1 \neq i$ (and indeed infinitely many $w$ satisfy $|w| = 1$), $w$ is **not** uniquely determined when $z = 0$. $\blacksquare$

:::warrant[Why must the condition on r be r >= 0 rather than r > 0?]
Notice that if strict positivity $r > 0$ were required instead of $r \ge 0$, then no representation $z = rw$ with $|w| = 1$ could exist for $z = 0$ at all, because $|rw| = r|w| = r > 0$ prevents $rw = 0$. Allowing $r \ge 0$ makes existence hold on all of $\mathbb{C}$ and transfers the degeneracy at $z = 0$ entirely to the non-uniqueness of $w$.
:::
::::

:::::

::::::

:::pitfall[Common Pitfalls & Edge Cases]
1. **Dividing by $|z|$ without splitting off $z = 0$:** Defining $w = z/|z|$ immediately fails when $z = 0$ because $1/|0|$ is undefined.
2. **Claiming "neither $r$ nor $w$ is unique at $z = 0$":** Even at $z = 0$, the radial factor $r = |0| = 0$ *is* uniquely determined; only the unit direction $w$ fails uniqueness.
3. **Reading $r > 0$ instead of $r \ge 0$:** Some OCR scans of Rudin drop the horizontal bar on $\ge$, printing $r > 0$. With $r > 0$, existence fails for $z = 0$; Rudin's intended hypothesis is $r \ge 0$.
:::

:::remark[Big-Picture Insight & Connections]
Writing $z = r w$ with $r = |z|$ and $|w| = 1$ is the coordinate-free form of polar coordinates in $\mathbb{C} \cong \mathbb{R}^2$, introduced in Chapter 1 before Rudin constructs the exponential function $e^{i\theta}$ and argument $\theta$ in Chapter 8. The non-uniqueness of $w$ at $z = 0$ reflects the fundamental geometric fact that the origin has a well-defined radius $r = 0$ but no well-defined direction angle.
:::
