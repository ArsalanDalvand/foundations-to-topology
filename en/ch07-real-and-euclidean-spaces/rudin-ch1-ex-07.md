---
uid: MK-DSKQ77
kind: problem
subtype: university_proof
slug: rudin-ch1-ex-07
status: canonical
schema_version: 2.0.0
lang: en
title_fa: 'تمرین ۱.۷ رودین — وجود و یکتایی لگاریتم در مبنای b > 1'
title_en: 'Rudin Exercise 1.7 — Existence and Uniqueness of Logarithms'
aliases:
  - Rudin Chapter 1 Exercise 7
slogan_fa: 'اثبات وجود و یکتایی x حقیقی برای معادلهٔ b^x = y با سوپریمم، نامساوی برنولی و خاصیت ارشمیدسی'
slogan_en: 'Proving existence and uniqueness of log_b(y) for b > 1 and y > 0 via Bernoulli bounds and suprema.'
msc_primary: '26A03'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: analyze
bloom_knowledge: procedural
dok: 4
answer_type: proof
sources:
  - 'rudin-pma-3e#Ch1.Ex7:p22'
authors:
  - 'human:arsalan-dalvand'
created: '2026-12-04T12:00:00Z'
updated: '2026-12-04T12:00:00Z'
rel_requires:
  - rudin-ch1-ex-06
  - archimedean-property-and-density-of-q
  - real-field-existence-theorem
  - principle-of-mathematical-induction
rel_applies_theorem:
  - archimedean-property-and-density-of-q
  - real-field-existence-theorem
tags:
  - logarithm
  - exponentiation
  - supremum
  - archimedean-property
  - existence-and-uniqueness
  - rudin
  - stage1-english
---

:::question[Exercise 1.7 — Existence and Uniqueness of Logarithms]{#problem}
Fix :hyp[$b > 1$]{#H1} and :hyp[$y > 0$]{#H2}, and prove that :goal[there is a unique real $x$ such that $b^x = y$]{#G}, by completing the following outline. (This $x$ is called the **logarithm** of $y$ to the base $b$.)

* **(a)** For any positive integer $n$, $b^n - 1 \ge n(b - 1)$.
* **(b)** Hence $b - 1 \ge n(b^{1/n} - 1)$.
* **(c)** If $t > 1$ and $n > (b - 1)/(t - 1)$, then $b^{1/n} < t$.
* **(d)** If $w$ is such that $b^w < y$, then $b^{w + (1/n)} < y$ for sufficiently large $n$; to see this, apply part (c) with $t = y \cdot b^{-w}$.
* **(e)** If $b^w > y$, then $b^{w - (1/n)} > y$ for sufficiently large $n$.
* **(f)** Let $A$ be the set of all $w$ such that $b^w < y$, and show that $x = \sup A$ satisfies $b^x = y$.
* **(g)** Prove that this $x$ is unique.
:::

:::hint[Hint 1: Framing & Setup]{#tier-1 tier=1 foldable}
This exercise constructs $\log_b(y)$ as the inverse of the real exponential $x \mapsto b^x$ from [[rudin-ch1-ex-06]]. Parts (a)–(c) show $b^{1/n} \to 1$ quantitatively; parts (d)–(e) show that neither $b^w < y$ nor $b^w > y$ persists under small shifts $w \pm 1/n$; and parts (f)–(g) deduce $b^{\sup A} = y$ and uniqueness.
:::

:::hint[Hint 2: Key Idea & Tools]{#tier-2 tier=2 foldable}
* In **(a)**, factor $b^n - 1 = (b - 1)(b^{n-1} + \cdots + b + 1)$ and bound each power $b^k \ge 1$.
* In **(f)**, do not forget to prove **strict monotonicity** of $z \mapsto b^z$ on $\mathbb{R}$ and to verify that $A$ is **nonempty** and **bounded above** (using part (a) and [[archimedean-property-and-density-of-q]]) before taking $x = \sup A$ via [[real-field-existence-theorem]].
:::

:::hint[Hint 3: Proof Skeleton]{#tier-3 tier=3 foldable}
1. **(a)–(c)** Prove $b^n - 1 \ge n(b - 1)$, substitute $b^{1/n} > 1$ for $b$ to get $b - 1 \ge n(b^{1/n} - 1)$, and rearrange with $n > (b - 1)/(t - 1)$ to obtain $b^{1/n} < t$.
2. **(d)–(e)** Use $b^{w \pm (1/n)} = b^w b^{\pm 1/n}$ (from [[rudin-ch1-ex-06]]) together with part (c) for $t = y \cdot b^{-w} > 1$ in (d) and $t = b^w / y > 1$ in (e).
3. **(f)** Show $u < v \implies b^u < b^v$, verify $A \neq \emptyset$ and $A$ is bounded above, put $x = \sup A$, and rule out $b^x < y$ using (d) and $b^x > y$ using (e).
4. **(g)** Deduce uniqueness directly from strict monotonicity of $z \mapsto b^z$.
:::

:::::solution[Complete Rigorous Solution]{#solution foldable}

:::tip[Key Insight]
Because $b^{1/n}$ shrinks arbitrarily close to $1$, strict monotonicity lets you nudge $w$ by $\pm 1/n$ to preserve $b^w < y$ or $b^w > y$, trapping $x = \sup\{w \mid b^w < y\}$ at $b^x = y$.
:::

::::proof[Seven-Step Proof of Existence and Uniqueness of log_b(y)]

:::step[Step 1: Part (a) — Lower Bound for b^n - 1]{uses="H1" cites="ordered-field-and-order-props"}
Let $n \in \mathbb{N}$ be a positive integer. Since $b > 1$ ($H1$), we have $b - 1 > 0$ and $b^k \ge 1$ for every integer $k \ge 0$ (with $b^0 = 1$ and $b^k > 1$ for $k \ge 1$ by induction). Using the telescoping algebraic identity
$$
b^n - 1 = (b - 1)\bigl(b^{n-1} + b^{n-2} + \cdots + b + 1\bigr),
$$
there are $n$ terms inside the second factor, each at least $1$, so their sum is at least $n$. Since $b - 1 > 0$, Proposition 1.18(b) ([[ordered-field-and-order-props]]) yields
$$
b^n - 1 \ge n(b - 1).
$$
:::

:::step[Step 2: Part (b) — Upper Bound for b^{1/n} - 1]{uses="H1" cites="theorem-existence-of-nth-roots"}
Fix $n \in \mathbb{N}$. By [[theorem-existence-of-nth-roots]], $b^{1/n} > 0$ satisfies $(b^{1/n})^n = b$. Notice that $b^{1/n} > 1$: if $b^{1/n} \le 1$, then $(b^{1/n})^n \le 1^n = 1$, contradicting $b > 1$ ($H1$). Applying part (a) with $b^{1/n} > 1$ in place of $b$ gives
$$
b - 1 = (b^{1/n})^n - 1 \ge n(b^{1/n} - 1).
$$
:::

:::step[Step 3: Part (c) — Making b^{1/n} Smaller Than Any t > 1]{uses="H1"}
Suppose $t > 1$ and $n \in \mathbb{N}$ satisfies $n > (b - 1)/(t - 1)$. Since $t - 1 > 0$ and $n > 0$, multiplying by $(t - 1)/n > 0$ gives $(b - 1)/n < t - 1$. Dividing the inequality in part (b) by $n > 0$ yields
$$
b^{1/n} - 1 \le \frac{b - 1}{n} < t - 1.
$$
Adding $1$ to both sides gives $b^{1/n} < t$.
:::

:::step[Step 4: Part (d) — Perturbing Upward When b^w < y]{uses="H1,H2" cites="rudin-ch1-ex-06,archimedean-property-and-density-of-q"}
Suppose $w \in \mathbb{R}$ satisfies $b^w < y$. By [[rudin-ch1-ex-06]], $b^w > 0$ and $b^w b^{-w} = b^0 = 1$, so $b^{-w} = 1/b^w > 0$. Define
$$
t = y \cdot b^{-w} = \frac{y}{b^w}.
$$
Since $0 < b^w < y$, we have $t > 1$. By [[archimedean-property-and-density-of-q]], there exists $N \in \mathbb{N}$ such that $N > (b - 1)/(t - 1)$. For every integer $n \ge N$, we also have $n > (b - 1)/(t - 1)$, so part (c) implies $b^{1/n} < t = y \cdot b^{-w}$. Multiplying both sides by $b^w > 0$ and using Exercise 1.6(d) gives
$$
b^{w + (1/n)} = b^w b^{1/n} < b^w (y \cdot b^{-w}) = y \cdot 1 = y
$$
for all integers $n \ge N$.
:::

:::step[Step 5: Part (e) — Perturbing Downward When b^w > y]{uses="H1,H2" cites="rudin-ch1-ex-06,archimedean-property-and-density-of-q"}
Suppose $w \in \mathbb{R}$ satisfies $b^w > y$. Since $y > 0$ ($H2$), define
$$
t = \frac{b^w}{y} > 1.
$$
By [[archimedean-property-and-density-of-q]], choose $N \in \mathbb{N}$ such that $N > (b - 1)/(t - 1)$. For every integer $n \ge N$, part (c) yields $b^{1/n} < t = b^w / y$, hence $y \cdot b^{1/n} < b^w$. Multiplying both sides by $b^{-1/n} = 1/b^{1/n} > 0$ and using Exercise 1.6(d) gives
$$
y < b^w b^{-1/n} = b^{w - (1/n)}
$$
for all integers $n \ge N$.
:::

:::step[Step 6: Part (f) — Show x = sup A Satisfies b^x = y]{uses="H1,H2" cites="real-field-existence-theorem,rudin-ch1-ex-06,archimedean-property-and-density-of-q"}
First establish strict monotonicity of $z \mapsto b^z$ on $\mathbb{R}$: if $u, v \in \mathbb{R}$ satisfy $u < v$, then $v - u > 0$. By [[archimedean-property-and-density-of-q]], there exists $n \in \mathbb{N}$ such that $1/n < v - u$. Since $1/n \in \mathbb{Q}$ and $1/n \le v - u$, we have $b^{1/n} \in B(v - u)$, so $b^{v - u} = \sup B(v - u) \ge b^{1/n} > 1$. Multiplying by $b^u > 0$ and using Exercise 1.6(d) yields $b^v = b^u b^{v - u} > b^u$.

Now let $A = \{w \in \mathbb{R} \mid b^w < y\}$. We verify that $A$ is nonempty and bounded above:
1. By part (a), $b^n \ge 1 + n(b - 1)$ for every $n \in \mathbb{N}$. Since $b - 1 > 0$, [[archimedean-property-and-density-of-q]] furnishes $n_1, n_2 \in \mathbb{N}$ such that $n_1(b - 1) > y - 1$ and $n_2(b - 1) > (1/y) - 1$.
2. Then $b^{n_1} \ge 1 + n_1(b - 1) > y$ and $b^{n_2} \ge 1 + n_2(b - 1) > 1/y$. Taking reciprocals gives $b^{-n_2} = 1/b^{n_2} < y$, so $-n_2 \in A$ and $A$ is nonempty.
3. For every $w \in A$, we have $b^w < y < b^{n_1}$. By strict monotonicity of $z \mapsto b^z$ (if $w \ge n_1$, then $b^w \ge b^{n_1}$), it follows that $w < n_1$. Hence $n_1$ is an upper bound of $A$.

By the least-upper-bound property of $\mathbb{R}$ ([[real-field-existence-theorem]]), $x = \sup A$ exists in $\mathbb{R}$. We rule out both strict inequalities for $b^x$:
1. Suppose $b^x < y$. By part (d) with $w = x$, there exists $n \in \mathbb{N}$ such that $b^{x + (1/n)} < y$, meaning $x + 1/n \in A$. Since $x + 1/n > x$, this contradicts that $x$ is an upper bound of $A$.
2. Suppose $b^x > y$. By part (e) with $w = x$, there exists $n \in \mathbb{N}$ such that $b^{x - (1/n)} > y$. For every $w \in A$, we have $b^w < y < b^{x - (1/n)}$; by strict monotonicity of $z \mapsto b^z$, this forces $w < x - 1/n$. Hence $x - 1/n$ is an upper bound of $A$ strictly less than $x$, contradicting $x = \sup A$.

By trichotomy in $\mathbb{R}$, we conclude $b^x = y$.
:::

:::step[Step 7: Part (g) — Uniqueness of x]{uses="H1,H2" proves="G" cites="strategy-existence-and-uniqueness"}
Suppose $x_1, x_2 \in \mathbb{R}$ satisfy $b^{x_1} = y$ and $b^{x_2} = y$. If $x_1 < x_2$, then strict monotonicity of $z \mapsto b^z$ proved in Step 6 gives $b^{x_1} < b^{x_2}$, contradicting $b^{x_1} = b^{x_2} = y$. Similarly, $x_2 < x_1$ gives $b^{x_2} < b^{x_1}$, again a contradiction. By trichotomy, $x_1 = x_2$. Thus there is a unique real $x$ with $b^x = y$, establishing ($G$). $\blacksquare$
:::

::::

:::::

:::pitfall[Common Pitfalls & Edge Cases]
1. **Taking $\sup A$ without proving $A \neq \emptyset$ and $A$ is bounded above:** Both conditions of [[real-field-existence-theorem]] must be verified explicitly. Note that the hypothesis $y > 0$ is precisely what ensures $A \neq \emptyset$: if $y \le 0$, then $b^w > 0 \ge y$ for all $w \in \mathbb{R}$, so $A = \emptyset$ and no logarithm exists.
2. **Assuming $b^x$ is strictly increasing without proof:** Strict monotonicity of $z \mapsto b^z$ on all of $\mathbb{R}$ (not only on $\mathbb{Q}$) is essential here. It is used to show $n_1$ bounds $A$ above, to deduce $w < x - 1/n$ in part (f), and to prove uniqueness in part (g).
3. **Forgetting $n \ge 1$ or $t > 1$ in part (c):** If $t \le 1$, the expression $(b - 1)/(t - 1)$ is either undefined ($t = 1$) or negative ($t < 1$), and $b^{1/n} > 1 \ge t$ fails for every $n \in \mathbb{N}$.
:::

:::remark[Big-Picture Insight & Connections]
Combining [[rudin-ch1-ex-06]] and this exercise shows that for any fixed $b > 1$, the map $\exp_b(x) = b^x$ is a strictly increasing bijection from $(\mathbb{R}, +)$ onto $(\mathbb{R}_{>0}, \cdot)$, with inverse $\log_b \colon (0, \infty) \to \mathbb{R}$. From $b^{x_1 + x_2} = b^{x_1} b^{x_2}$ and uniqueness, the logarithm immediately satisfies $\log_b(uv) = \log_b(u) + \log_b(v)$ and $\log_b(1) = 0$—all derived directly from the order completeness of $\mathbb{R}$ before calculus begins.
:::
