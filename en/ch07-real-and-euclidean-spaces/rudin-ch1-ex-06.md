---
uid: MK-YRBQ8Y
kind: problem
subtype: university_proof
slug: rudin-ch1-ex-06
status: canonical
schema_version: 2.0.0
lang: en
title_fa: 'تمرین ۱.۶ رودین — ساخت توان حقیقی b^x و قانون جمع توان‌ها'
title_en: 'Rudin Exercise 1.6 — Real Exponentiation and the Law of Exponents'
aliases:
  - Rudin Chapter 1 Exercise 6
slogan_fa: 'تعریف خوش‌تعریف توان گویا و حقیقی b^x برای b > 1 با سوپریمم برش‌های گویا و اثبات b^{x+y} = b^x b^y'
slogan_en: 'Well-definedness of rational and real powers b^x (b > 1) via suprema and proof of b^{x+y} = b^x b^y.'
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
  - 'rudin-pma-3e#Ch1.Ex6:p22'
authors:
  - 'human:arsalan-dalvand'
created: '2026-12-04T12:00:00Z'
updated: '2026-12-04T12:00:00Z'
rel_requires:
  - theorem-existence-of-nth-roots
  - real-field-existence-theorem
  - archimedean-property-and-density-of-q
  - ordered-field-and-order-props
rel_applies_theorem:
  - theorem-existence-of-nth-roots
  - archimedean-property-and-density-of-q
tags:
  - exponentiation
  - nth-roots
  - supremum
  - density-of-rationals
  - real-numbers
  - rudin
  - stage1-english
---

:::question[Exercise 1.6 — Real Exponentiation and the Law of Exponents]{#problem}
Fix :hyp[$b > 1$]{#H1}.

* **(a)** If :hyp[$m, n, p, q$ are integers with $n > 0$, $q > 0$, and $r = m/n = p/q$]{#H2}, prove that :goal[$(b^m)^{1/n} = (b^p)^{1/q}$]{#G1}. Hence it makes sense to define $b^r = (b^m)^{1/n}$.
* **(b)** Prove that :goal[$b^{r+s} = b^r b^s$]{#G2} if :hyp[$r$ and $s$ are rational]{#H3}.
* **(c)** If $x$ is real, define $B(x)$ to be the set of all numbers $b^t$, where $t$ is rational and $t \le x$. Prove that :goal[$b^r = \sup B(r)$ when $r$ is rational]{#G3}. Hence it makes sense to define $b^x = \sup B(x)$ for every real $x$.
* **(d)** Prove that :goal[$b^{x+y} = b^x b^y$ for all real $x$ and $y$]{#G4}.
:::

:::hint[Hint 1: Framing & Setup]{#tier-1 tier=1 foldable}
This exercise builds $b^x$ from the ground up in four stages: integer powers $\to$ rational powers via [[theorem-existence-of-nth-roots]] $\to$ real powers via suprema of rational approximations $\to$ the additive law of exponents. Verify well-definedness and existence of suprema at each transition.
:::

:::hint[Hint 2: Key Idea & Tools]{#tier-2 tier=2 foldable}
* In **(a)** and **(b)**, uniqueness of positive $k$-th roots ([[theorem-existence-of-nth-roots]]) lets you verify equality of two positive numbers $u = v$ by proving $u^k = v^k$ for a suitable $k \in \mathbb{N}$.
* In **(c)**, check both $t \le r$ (which gives $b^r \in B(r)$) and the strict set $B_<(r) = \{b^t \mid t \in \mathbb{Q},\ t < r\}$ using Bernoulli's inequality $(1 + h)^n \ge 1 + nh$ and [[archimedean-property-and-density-of-q]].
* In **(d)**, prove $b^{x+y} \le b^x b^y$ using density of $\mathbb{Q}$ in $\mathbb{R}$ and $b^x b^y \le b^{x+y}$ by taking suprema one variable at a time.
:::

:::hint[Hint 3: Proof Skeleton]{#tier-3 tier=3 foldable}
1. **(a)** Put $u = (b^m)^{1/n}$ and $v = (b^p)^{1/q}$. Use $mq = np$ to show $u^{nq} = v^{nq}$, then apply uniqueness of $(nq)$-th roots.
2. **(b)** Write $r = a/k$ and $s = c/k$ with common denominator $k \in \mathbb{N}$ and compare $(b^r b^s)^k$ with $(b^{r+s})^k$; deduce monotonicity of $t \mapsto b^t$ on $\mathbb{Q}$.
3. **(c)** Show $b^r$ bounds $B(r)$ above and belongs to $B(r)$, and also show every $u < b^r$ is exceeded by some $b^t$ with $t \in \mathbb{Q}$ and $t < r$; then verify $B(x)$ is nonempty and bounded above for all $x \in \mathbb{R}$.
4. **(d)** Use $B_<(x+y)$ and density of $\mathbb{Q}$ to prove $b^{x+y} \le b^x b^y$, and $r \le x, s \le y \implies b^r b^s \le b^{x+y}$ to prove $b^x b^y \le b^{x+y}$.
:::

:::::solution[Complete Rigorous Solution]{#solution foldable}

Recall for integer exponents ($k \in \mathbb{Z}$): $b^0 = 1$, $b^k = b \cdots b$ ($k$ factors) for $k \in \mathbb{N}$, and $b^{-k} = 1/b^k$ for $k \in \mathbb{N}$. Since $b > 1$, induction on $k \in \mathbb{N}$ shows $b^k > 1 > 0$, hence $b^m > 0$ for all $m \in \mathbb{Z}$, and the integer laws $b^{j+k} = b^j b^k$ and $(b^j)^k = b^{jk}$ hold for all $j, k \in \mathbb{Z}$.

::::proof[Four-Part Construction of Real Exponentiation]

:::step[Step 1: Part (a) — Well-Definedness of Rational Powers]{uses="H1,H2" proves="G1" cites="theorem-existence-of-nth-roots"}
Since $b > 1$ ($H1$), we have $b^m > 0$ and $b^p > 0$. By [[theorem-existence-of-nth-roots]] (Rudin Theorem 1.21), there exist unique positive real numbers
$$
u = (b^m)^{1/n} > 0, \qquad v = (b^p)^{1/q} > 0
$$
satisfying $u^n = b^m$ and $v^q = b^p$. From $m/n = p/q$ with $n, q > 0$ ($H2$), cross-multiplying gives $mq = np$. Using the integer exponent laws,
$$
\begin{aligned}
u^{nq} &= (u^n)^q = (b^m)^q = b^{mq} \\
       &= b^{np} = (b^p)^n = (v^q)^n = v^{qn} = v^{nq}.
\end{aligned}
$$
Because $u > 0$, $v > 0$, and $nq \in \mathbb{N}$, the uniqueness of the positive $(nq)$-th root (by strict monotonicity of $z \mapsto z^{nq}$ on $(0, \infty)$) implies $u = v$, i.e., $(b^m)^{1/n} = (b^p)^{1/q}$ ($G1$). Thus $b^r = (b^m)^{1/n} > 0$ depends only on $r \in \mathbb{Q}$.
:::

:::step[Step 2: Part (b) — Exponent Law and Order on Q]{uses="H1,H3" proves="G2" cites="theorem-existence-of-nth-roots,ordered-field-and-order-props"}
Let $r, s \in \mathbb{Q}$ ($H3$). Writing $r = m/n$ and $s = p/q$ with $m, p \in \mathbb{Z}$ and $n, q \in \mathbb{N}$, put $k = nq \in \mathbb{N}$, $a = mq \in \mathbb{Z}$, and $c = np \in \mathbb{Z}$. Then $r = a/k$, $s = c/k$, and $r + s = (a + c)/k$. By part (a),
$$
b^r = (b^a)^{1/k} > 0, \qquad b^s = (b^c)^{1/k} > 0, \qquad b^{r+s} = (b^{a+c})^{1/k} > 0.
$$
Using commutativity and associativity of multiplication in $\mathbb{R}$,
$$
(b^r b^s)^k = (b^r)^k (b^s)^k = b^a b^c = b^{a+c} = (b^{r+s})^k.
$$
Since $b^r b^s > 0$ and $b^{r+s} > 0$, uniqueness of positive $k$-th roots yields $b^{r+s} = b^r b^s$ ($G2$).

Two immediate consequences for rationals follow:
1. Taking $r = 0 = 0/1$ gives $b^0 = 1$, and $b^r b^{-r} = b^0 = 1$ gives $b^{-r} = 1/b^r$.
2. If $t \in \mathbb{Q}$ and $t > 0$, write $t = m/n$ with $m, n \in \mathbb{N}$. Because $b > 1$, we have $(b^t)^n = b^m > 1 = 1^n$; strict monotonicity of $z \mapsto z^n$ forces $b^t > 1$. Consequently, if $t_1, t_2 \in \mathbb{Q}$ satisfy $t_1 < t_2$, then $t_2 - t_1 > 0$, so $b^{t_2 - t_1} > 1$ and $b^{t_2} = b^{t_1} b^{t_2 - t_1} > b^{t_1}$.
:::

:::step[Step 3: Part (c) — Supremum Formula for Rational and Real Exponents]{uses="H1" proves="G3" cites="archimedean-property-and-density-of-q,real-field-existence-theorem"}
Let $r \in \mathbb{Q}$ and $B(r) = \{b^t \mid t \in \mathbb{Q},\ t \le r\}$.
1. **Upper bound and membership:** For every $t \in \mathbb{Q}$ with $t \le r$, monotonicity on $\mathbb{Q}$ from Step 2 gives $b^t \le b^r$. Thus $b^r$ is an upper bound of $B(r)$. Since $r \in \mathbb{Q}$ and $r \le r$, we have $b^r \in B(r)$, so any upper bound $u$ of $B(r)$ satisfies $u \ge b^r$. Hence $b^r = \sup B(r)$ ($G3$).
2. **Strict approximation below $r$ (for part (d)):** Define $B_<(x) = \{b^t \mid t \in \mathbb{Q},\ t < x\}$. We prove that for every $u < b^r$ there exists $t \in \mathbb{Q}$ with $t < r$ such that $u < b^t$, so $\sup B_<(r) = b^r$ as well. If $u \le 0$, $t = r - 1 < r$ satisfies $b^t > 0 \ge u$. If $0 < u < b^r$, set $c = b^r/u > 1$ and $h = c - 1 > 0$. By induction on $n \in \mathbb{N}$, Bernoulli's inequality $(1 + h)^n \ge 1 + nh$ holds (base $n = 1$ is equality; $(1 + h)^{n+1} \ge (1 + nh)(1 + h) = 1 + (n+1)h + nh^2 > 1 + (n+1)h$). By [[archimedean-property-and-density-of-q]], pick $n \in \mathbb{N}$ with $nh > b - 1$. Then $c^n = (1 + h)^n \ge 1 + nh > b = (b^{1/n})^n$, forcing $b^{1/n} < c = b^r / u$. Multiplying by $u \cdot b^{-1/n} > 0$ gives $u < b^r b^{-1/n} = b^{r - 1/n}$, with $t = r - 1/n \in \mathbb{Q}$ and $t < r$.
3. **Existence of $b^x$ for all $x \in \mathbb{R}$:** By [[archimedean-property-and-density-of-q]], there exist $m, M \in \mathbb{Z}$ with $m < x < M$. Then $b^m \in B_<(x) \subseteq B(x)$ (so both sets are nonempty), and for every $t \in \mathbb{Q}$ with $t \le x < M$, Step 2 gives $b^t < b^M$ (so $b^M$ is an upper bound). By [[real-field-existence-theorem]], $b^x = \sup B(x)$ exists in $\mathbb{R}$, with $b^x \ge b^m > 0$. Moreover, if $x \notin \mathbb{Q}$ then $B_<(x) = B(x)$, while if $x = r \in \mathbb{Q}$ we proved $\sup B_<(r) = b^r = \sup B(r)$. Hence $\sup B_<(z) = \sup B(z) = b^z$ for every $z \in \mathbb{R}$.
:::

:::step[Step 4: Part (d) — Law of Exponents for All Real x and y]{uses="H1" proves="G4" cites="archimedean-property-and-density-of-q"}
Let $x, y \in \mathbb{R}$. We prove $b^{x+y} \le b^x b^y$ and $b^x b^y \le b^{x+y}$.

1. **First inequality ($b^{x+y} \le b^x b^y$):** Let $t \in \mathbb{Q}$ satisfy $t < x + y$. Then $t - x < y$. By the density of $\mathbb{Q}$ in $\mathbb{R}$ ([[archimedean-property-and-density-of-q]], Theorem 1.20(b)), there exists $s \in \mathbb{Q}$ such that $t - x < s < y$. Putting $r = t - s \in \mathbb{Q}$, we have $r < x$, $s < y$, and $r + s = t$. By part (b),
$$
b^t = b^{r+s} = b^r b^s.
$$
Since $0 < b^r \le b^x$ and $0 < b^s \le b^y$, multiplying inequalities of positive numbers gives $b^t \le b^x b^y$. Thus $b^x b^y$ is an upper bound of $B_<(x + y)$, so Step 3 yields
$$
b^{x+y} = \sup B_<(x + y) \le b^x b^y.
$$
2. **Second inequality ($b^x b^y \le b^{x+y}$):** Let $r, s \in \mathbb{Q}$ satisfy $r \le x$ and $s \le y$. Then $r + s \in \mathbb{Q}$ and $r + s \le x + y$, so $b^r b^s = b^{r+s} \in B(x + y)$ and hence
$$
b^r b^s \le b^{x+y}.
$$
Fix $r \in \mathbb{Q}$ with $r \le x$. Since $b^r > 0$, dividing by $b^r$ shows $b^s \le b^{x+y}/b^r$ for every $b^s \in B(y)$. Hence $b^{x+y}/b^r$ is an upper bound of $B(y)$, so $b^y = \sup B(y) \le b^{x+y}/b^r$, which gives $b^r b^y \le b^{x+y}$ for every $b^r \in B(x)$. Since $b^y > 0$, dividing by $b^y$ shows $b^{x+y}/b^y$ is an upper bound of $B(x)$, so $b^x = \sup B(x) \le b^{x+y}/b^y$, i.e.,
$$
b^x b^y \le b^{x+y}.
$$
Combining both inequalities gives $b^{x+y} = b^x b^y$, establishing ($G4$). $\blacksquare$
:::

::::

:::::

:::pitfall[Common Pitfalls & Edge Cases]
1. **The $x + y \in \mathbb{Q}$ edge case in part (d):** Suppose $x = \sqrt{2}$ and $y = 2 - \sqrt{2}$, so $x + y = 2 \in \mathbb{Q}$. If one tries to split every $t \le x + y$ into $t = r + s$ with $r \le x$ and $s \le y$, the boundary $t = 2$ cannot be decomposed as a sum of two rationals $r \le \sqrt{2}$ and $s \le 2 - \sqrt{2}$ (since strict inequalities $r < \sqrt{2}$ and $s < 2 - \sqrt{2}$ force $r + s < 2$). Using $B_<(x + y)$ and verifying $\sup B_<(r) = b^r$ resolves this gap completely.
2. **Taking suprema of products without fixing one variable:** A student might write $\sup(B(x) \cdot B(y)) = \sup B(x) \cdot \sup B(y)$ without proof. Because both sets consist of strictly positive numbers, fixing $b^r > 0$ first and taking the supremum over $b^s \in B(y)$, then taking the supremum over $b^r \in B(x)$, avoids any unproved supremum-product lemma.
3. **Omitting $b > 1$:** If $0 < b < 1$, then $t_1 < t_2$ gives $b^{t_1} > b^{t_2}$, so $b^x$ must be defined via $\inf B(x)$ (or as $(1/b)^{-x}$) rather than $\sup B(x)$.
:::

:::remark[Big-Picture Insight & Connections]
This exercise constructs the exponential function $x \mapsto b^x$ for $b > 1$ using purely order-theoretic and completeness tools—long before limits, series, or integrals are introduced in analysis. Together with [[rudin-ch1-ex-07]], it establishes an order-preserving group isomorphism $(\mathbb{R}, +) \xrightarrow{\sim} (\mathbb{R}_{>0}, \cdot)$ sending $x \mapsto b^x$. Note that replacing $t \le x$ with $t < x$ in the definition of $B(x)$ produces the exact same value $b^x$ for every $x \in \mathbb{R}$, as proved in Step 3.
:::
