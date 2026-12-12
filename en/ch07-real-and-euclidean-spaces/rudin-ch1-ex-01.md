---
uid: MK-5M6258
kind: problem
subtype: university_proof
slug: rudin-ch1-ex-01
status: canonical
schema_version: 2.0.0
lang: en
title_fa: 'تمرین ۱.۱ رودین — گنگ بودن حاصل‌جمع و حاصل‌ضرب عدد گویا و گنگ'
title_en: 'Rudin Exercise 1.1 — Sums and Products of Rationals and Irrationals'
aliases:
  - Rudin Chapter 1 Exercise 1
slogan_fa: 'حاصل‌جمع و حاصل‌ضرب یک عدد گویای ناصفر و یک عدد گنگ همیشه گنگ است'
slogan_en: 'For nonzero rational r and irrational x, both r + x and rx are irrational.'
msc_primary: '26A03'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: apply
bloom_knowledge: procedural
dok: 2
answer_type: proof
sources:
  - 'rudin-pma-3e#Ch1.Ex1:p21'
authors:
  - 'human:arsalan-dalvand'
created: '2026-12-04T12:00:00Z'
updated: '2026-12-04T12:00:00Z'
rel_requires:
  - field-axioms-and-arithmetic-props
  - real-field-existence-theorem
rel_uses_technique:
  - strategy-reexpressing-negations-and-contradiction
tags:
  - irrational-numbers
  - rational-numbers
  - field-axioms
  - proof-by-contradiction
  - rudin
  - stage1-english
---

:::question[Exercise 1.1 — Sums and Products of Rationals and Irrationals]{#problem}
If :hyp[$r$ is rational ($r \neq 0$)]{#H1} and :hyp[$x$ is irrational]{#H2}, prove that :goal[$r + x$ and $rx$ are irrational]{#G}.

*(Standing convention: all numbers mentioned are understood to be real numbers.)*
:::

:::hint[Hint 1: Framing & Setup]{#tier-1 tier=1 foldable}
A real number is **irrational** if and only if it does not belong to $\mathbb{Q}$. Direct algebraic manipulation of $r + x$ or $rx$ cannot produce a denominator-free witness of irrationality, so try arguing by contradiction ([[strategy-reexpressing-negations-and-contradiction]]).
:::

:::hint[Hint 2: Key Idea & Tools]{#tier-2 tier=2 foldable}
Because $\mathbb{Q}$ is a subfield of $\mathbb{R}$ ([[real-field-existence-theorem]]), $\mathbb{Q}$ is closed under addition, additive inverses, multiplication, and multiplicative inverses of nonzero elements ([[field-axioms-and-arithmetic-props]]). Solve for $x$ in terms of $r$ and the assumed rational combination.
:::

:::hint[Hint 3: Proof Skeleton]{#tier-3 tier=3 foldable}
1. Suppose $s = r + x \in \mathbb{Q}$. Express $x = s - r = s + (-r)$ and use closure of $\mathbb{Q}$ under subtraction to contradict $x \notin \mathbb{Q}$.
2. Suppose $p = rx \in \mathbb{Q}$. Since $r \neq 0$, its reciprocal $1/r$ lies in $\mathbb{Q}$; express $x = (1/r)p$ and use closure of $\mathbb{Q}$ under multiplication to reach a contradiction.
:::

:::::solution[Complete Rigorous Solution]{#solution foldable}

:::tip[Key Insight]
Solve for $x$ in terms of $r$ and the assumed rational combination $r + x$ or $rx$; closure of the subfield $\mathbb{Q}$ under subtraction and nonzero division forces $x \in \mathbb{Q}$, contradicting irrationality.
:::

::::proof[Proof by Contradiction Using Field Closure of Q]

:::step[Step 1: Prove That r + x Is Irrational]{uses="H1,H2" cites="field-axioms-and-arithmetic-props,strategy-reexpressing-negations-and-contradiction"}
Assume for the sake of contradiction that $s = r + x$ is rational. Since $r \in \mathbb{Q}$ ($H1$) and $s \in \mathbb{Q}$, write
$$
r = \frac{a}{b}, \qquad s = \frac{c}{d}
$$
for integers $a, b, c, d \in \mathbb{Z}$ with $b \neq 0$ and $d \neq 0$. Solving $s = r + x$ for $x$ via the additive axioms ([[field-axioms-and-arithmetic-props]]) yields
$$
x = s - r = \frac{c}{d} - \frac{a}{b} = \frac{cb - ad}{db}.
$$
Since $cb - ad \in \mathbb{Z}$ and $db \in \mathbb{Z}$ with $db \neq 0$ (by Proposition 1.16(b)), it follows that $x \in \mathbb{Q}$. This contradicts hypothesis ($H2$) that $x$ is irrational. Therefore $r + x$ is irrational.
:::

:::step[Step 2: Prove That rx Is Irrational]{uses="H1,H2" proves="G" cites="field-axioms-and-arithmetic-props"}
Assume for the sake of contradiction that $p = rx$ is rational. Write
$$
r = \frac{a}{b}, \qquad p = \frac{u}{v}
$$
with $a, b, u, v \in \mathbb{Z}$ and $b \neq 0$, $v \neq 0$. Because $r \neq 0$ ($H1$), we also have $a \neq 0$ (otherwise $r = 0/b = 0$). Multiplying both sides of $p = rx$ by $1/r = b/a \in \mathbb{Q}$ gives
$$
x = \left(\frac{1}{r}\right)(rx) = \left(\frac{b}{a}\right)\left(\frac{u}{v}\right) = \frac{bu}{av}.
$$
Since $bu \in \mathbb{Z}$ and $av \in \mathbb{Z}$ with $av \neq 0$, we obtain $x \in \mathbb{Q}$, contradicting ($H2$). Thus $rx$ is irrational, establishing ($G$). $\blacksquare$
:::

::::

:::::

:::pitfall[Common Pitfalls & Edge Cases]
1. **Omitting $r \neq 0$ in the product:** The hypothesis $r \neq 0$ is essential for $rx$ to be irrational. When $r = 0$, $rx = 0 \cdot x = 0 \in \mathbb{Q}$ (Proposition 1.16(a) of [[field-axioms-and-arithmetic-props]]), which is rational; in that case $a = 0$ and $1/r$ does not exist. By contrast, $r + x$ remains irrational even when $r = 0$, since $0 + x = x \notin \mathbb{Q}$.
2. **Assuming $\mathbb{R} \setminus \mathbb{Q}$ is closed under addition or multiplication:** Unlike $\mathbb{Q}$, the set of irrational numbers is not closed under arithmetic operations. Taking $x = \sqrt{2}$ ([[theorem-irrationality-of-sqrt2]]) and $y = -\sqrt{2}$, both $x$ and $y$ are irrational, yet $x + y = 0 \in \mathbb{Q}$ and $xy = -2 \in \mathbb{Q}$.
:::

:::remark[Big-Picture Insight & Connections]
Because $\mathbb{Q}$ is a subfield of $\mathbb{R}$ ([[real-field-existence-theorem]]), for every fixed $r \in \mathbb{Q} \setminus \{0\}$ the translation $T_r(t) = r + t$ and dilation $M_r(t) = rt$ are bijections $\mathbb{R} \to \mathbb{R}$ that map $\mathbb{Q}$ onto $\mathbb{Q}$. Any bijection mapping a subset onto itself must also map the complement $\mathbb{R} \setminus \mathbb{Q}$ onto $\mathbb{R} \setminus \mathbb{Q}$. This exercise also furnishes infinitely many irrationals once one irrational (such as $\sqrt{2}$) is known.
:::
