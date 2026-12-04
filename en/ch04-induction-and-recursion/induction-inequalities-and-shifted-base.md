---
uid: MK-8DN1PP
kind: example
subtype: worked
slug: induction-inequalities-and-shifted-base
status: canonical
schema_version: 2.0.0
lang: en
title_fa: استقرا در نابرابری‌ها و تغییر پایه
title_en: Induction for Inequalities and Shifted Base Cases
aliases: []
slogan_fa: کاربرد استقرای ریاضی برای نابرابری‌ها و شروع از پایه دلخواه
slogan_en: Applying mathematical induction to inequalities and shifted base cases
msc_primary: '03B10'
tracks:
- pure_university
- cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: apply
bloom_knowledge: procedural
dok: 2
sources:
- velleman-3e#Sec6.1:p277-278
- velleman-3e#Sec6.2:p283-285
authors:
- human:arsalan-dalvand
created: '2026-12-03T20:50:22Z'
updated: '2026-12-03T20:50:22Z'
rel_illustrates:
- principle-of-mathematical-induction
rel_requires:
- principle-of-mathematical-induction
tags:
- mathematical-induction
- shifted-base-case
- inequalities
- polygon-angles
- stage1-english
---

:::abstract[Pedagogical Objective]
Mathematical induction does not have to start at $0$ or $1$. When a statement holds only for $n \ge n_0$, we anchor the base case at $n = n_0$ and prove the induction step for all $n \ge n_0$ (Velleman §§6.1–6.2, pp. 277–278, 283–285). Two textbook examples illustrate this variation for inequalities and geometry.
:::

---

## 1. Worked Example 1: Exponential vs. Quadratic Growth (Velleman Example 6.1.3)

:::example[Comparing Powers of Two and Squares]
Prove that for every natural number $n \ge 5$, $2^n > n^2$ (Velleman §6.1, Example 6.1.3, pp. 277–278).
:::

Testing small values of $n$ shows why the base case cannot start at $n = 0$ (Velleman §6.1, p. 277):

| $n$ | $0$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $n^2$ | $0$ | $1$ | $4$ | $9$ | $16$ | $25$ | $36$ |
| $2^n$ | $1$ | $2$ | $4$ | $8$ | $16$ | $32$ | $64$ |
| Larger | $2^n$ | $2^n$ | tie | $n^2$ | tie | $2^n$ | $2^n$ |

Because $2^n > n^2$ fails at $n = 2, 3, 4$, we shift the base case to $n_0 = 5$ and apply [[principle-of-mathematical-induction]] for all $n \ge 5$.

### Step-by-Step Solution

1. **Step 1 (Shifted base case $n = 5$):** When $n = 5$, we have $2^5 = 32 > 25 = 5^2$, so the inequality holds at $n = 5$.
2. **Step 2 (Setup and multiplying the inductive hypothesis):** Let $n \ge 5$ be arbitrary and assume $2^n > n^2$. Multiplying both sides by $2$ yields $2^{n+1} = 2 \cdot 2^n > 2n^2$.

:::fade-step[Step 3: Bridge from 2n^2 to the Next Square]{level=2}
To reach $(n + 1)^2 = n^2 + 2n + 1$, it suffices to show $2n^2 > n^2 + 2n + 1$, or equivalently $n^2 > 2n + 1$. Using $n \ge 5$, we chain the inequalities:

$$
\begin{aligned}
2^{n+1} &= 2 \cdot 2^n \\
&> 2n^2 \quad (\text{inductive hypothesis}) \\
&= n^2 + n^2 \\
&\ge n^2 + 5n \quad (\text{since } n \ge 5) \\
&= n^2 + 2n + 3n \\
&> n^2 + 2n + 1 = (n + 1)^2.
\end{aligned}
$$

Hence $2^{n+1} > (n + 1)^2$, completing the induction step. By [[principle-of-mathematical-induction]], $2^n > n^2$ for all $n \ge 5$. $\blacksquare$
:::

---

## 2. Worked Example 2: Interior Angles of an Inscribed Polygon (Velleman Example 6.2.3)

:::example[Interior Angle Sum of an n-Gon on a Circle]
Prove that for all $n \ge 3$, if $n$ distinct points on a circle are connected in consecutive order with straight lines, then the interior angles of the resulting polygon add up to $(n - 2)180^\circ$ (Velleman §6.2, Example 6.2.3, pp. 283–285).
:::

Here a polygon requires at least $3$ vertices, so the natural base case is $n_0 = 3$.

1. **Base case ($n = 3$):** Three distinct points on a circle form a triangle, whose interior angles add up to $180^\circ = (3 - 2)180^\circ$.
2. **Induction step ($n \ge 3$):** Let $n \ge 3$ be arbitrary and assume the statement holds for $n$. Consider the polygon $P$ formed by connecting $n + 1$ distinct points $A_1, A_2, \dots, A_{n+1}$ on a circle in consecutive order.
3. **Splitting off a triangle:** Skipping $A_{n+1}$ yields an $n$-vertex polygon $P'$ whose interior angles sum to $(n - 2)180^\circ$ by the inductive hypothesis. The interior angle sum of $P$ equals that of $P'$ plus the interior angle sum of triangle $A_1 A_n A_{n+1}$ ($180^\circ$):

$$
(n - 2)180^\circ + 180^\circ = ((n + 1) - 2)180^\circ.
$$

Thus the formula holds for all $n \ge 3$. $\blacksquare$

---

## 3. Structured Self-Explanation

:::quick-check[Is the condition n >= 5 used inside the induction step of Example 6.1.3 as well as in the base case?]{answer="true"}
Yes. Inside the induction step, the bound $n^2 \ge 5n$ directly relies on $n \ge 5$ to guarantee $5n = 2n + 3n > 2n + 1$. Without a lower bound on $n$, the bridge $2n^2 > (n + 1)^2$ would fail at $n = 0, 1, 2$.
:::
