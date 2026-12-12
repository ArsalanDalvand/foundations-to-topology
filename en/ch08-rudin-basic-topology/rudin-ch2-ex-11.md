---
uid: MK-5N33RF
kind: problem
subtype: university_proof
slug: rudin-ch2-ex-11
status: canonical
schema_version: 2.0.0
lang: en
title_fa: تمرین ۲.۱۱ رودین — بررسی پنج تابع به‌عنوان متریک روی R^1
title_en: "Rudin Ex. 2.11 — Testing Five Candidate Metrics on R^1"
slogan_fa: توابع d_2 و d_5 متریک‌اند، اما d_1، d_3 و d_4 به ترتیب اصول نامساوی مثلثی، مثبت بودن و هر سه اصل متریک را نقض می‌کنند
slogan_en: While d_2 and d_5 are genuine metrics on R^1, d_1 fails the triangle inequality, d_3 fails positivity, and d_4 violates all three metric axioms.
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
  - rudin-pma-3e#Ch2.Ex11:p44
authors:
  - human:arsalan-dalvand
created: '2026-12-04T15:15:00Z'
updated: '2026-12-04T15:15:00Z'
rel_requires:
  - metric-spaces-and-standard-examples
  - ordered-field-and-order-props
  - theorem-cauchy-schwarz-and-triangle-inequality
rel_uses_technique:
  - strategy-proving-universal-goals
  - strategy-disjunction-and-proof-by-cases
tags:
  - metric-space
  - metric-axioms
  - triangle-inequality
  - subadditivity
  - counterexample
  - rudin
  - stage1-english
---

:::question[Exercise 2.11 — Testing Five Candidate Metrics on R^1]{#problem}
For $x \in \mathbb{R}^1$ and $y \in \mathbb{R}^1$, define:
1. :hyp[$d_1(x, y) = (x - y)^2$]{#H1},
2. :hyp[$d_2(x, y) = \sqrt{|x - y|}$]{#H2},
3. :hyp[$d_3(x, y) = |x^2 - y^2|$]{#H3},
4. :hyp[$d_4(x, y) = |x - 2y|$]{#H4},
5. :hyp[$d_5(x, y) = \dfrac{|x - y|}{1 + |x - y|}$]{#H5}.

Determine, for each of these, whether it is a metric or not.
:::

:::hint[Hint 1: Framing & Setup]{#tier-1 tier=1 foldable}
Test each function against the three axioms of Rudin Definition 2.15 ([[metric-spaces-and-standard-examples]]): **(a) positivity** ($d(x, y) > 0$ for $x \neq y$ and $d(x, x) = 0$), **(b) symmetry** ($d(x, y) = d(y, x)$), and **(c) triangle inequality** ($d(x, y) \le d(x, z) + d(z, y)$). To prove a candidate *is* a metric, verify all three universally; to prove it is *not* a metric, exhibit one explicit numerical violation of any single axiom.
:::

:::hint[Hint 2: Key Idea & Tools]{#tier-2 tier=2 foldable}
Whenever a candidate has the form $f(|x - y|)$ for a function $f : [0, \infty) \to [0, \infty)$ with $f(0) = 0$ and $f(t) > 0$ for $t > 0$, positivity and symmetry hold automatically. The triangle inequality then succeeds whenever $f$ is both **increasing** and **subadditive** ($f(a + b) \le f(a) + f(b)$ for $a, b \ge 0$), as holds for $f(t) = \sqrt{t}$ and $f(t) = \frac{t}{1+t}$, and fails for the strictly convex function $f(t) = t^2$.
:::

:::hint[Hint 3: Proof Skeleton]{#tier-3 tier=3 foldable}
1. **$d_1$ (Not a metric):** Test $x = 0, z = 1, y = 2$ in the triangle inequality.
2. **$d_2$ (Metric):** Prove $\sqrt{a + b} \le \sqrt{a} + \sqrt{b}$ for $a, b \ge 0$ by squaring, and combine with $|x - y| \le |x - z| + |z - y|$.
3. **$d_3$ (Not a metric):** Test distinct points $x = 1$ and $y = -1$ against positivity.
4. **$d_4$ (Not a metric):** Observe $d_4(1, 1) = 1 \neq 0$ (and symmetry and triangle inequality fail as well).
5. **$d_5$ (Metric):** Show $f(t) = \frac{t}{1+t}$ is increasing and satisfies $f(a + b) = \frac{a}{1+a+b} + \frac{b}{1+a+b} \le \frac{a}{1+a} + \frac{b}{1+b}$ for $a, b \ge 0$.
:::

::::::solution[Complete Rigorous Solution]{#solution foldable}

:::tip[Key Insight]
Any function $f(|x - y|)$ with $f(0) = 0$ and $f(t) > 0$ for $t > 0$ automatically satisfies positivity and symmetry. The triangle inequality holds when $f$ is increasing and subadditive ($\sqrt{t}$ and $\frac{t}{1+t}$), and fails for convex $t^2$.
:::

:::::proof[Case-by-Case Verification of the Five Candidate Metrics]

::::step[1. d_1(x, y) = (x - y)^2 Is Not a Metric]{uses="H1" cites="metric-spaces-and-standard-examples"}
**Verdict:** $d_1$ is **not** a metric.

Although $d_1$ satisfies positivity and symmetry, it violates the **triangle inequality** (Definition 2.15(c) in [[metric-spaces-and-standard-examples]]). Take $x = 0$, $z = 1$, and $y = 2$. Then
$$
d_1(0, 2) = (0 - 2)^2 = 4,
$$
whereas
$$
d_1(0, 1) + d_1(1, 2) = (0 - 1)^2 + (1 - 2)^2 = 1 + 1 = 2.
$$
Because $4 > 2$, we have $d_1(0, 2) > d_1(0, 1) + d_1(1, 2)$, so $d_1$ is not a metric.
::::

::::step[2. d_2(x, y) = \sqrt{|x - y|} Is a Metric]{uses="H2" cites="metric-spaces-and-standard-examples,ordered-field-and-order-props,theorem-cauchy-schwarz-and-triangle-inequality"}
**Verdict:** $d_2$ **is** a metric.

Let $x, y, z \in \mathbb{R}^1$ be arbitrary.
1. **Positivity:** For all $x, y \in \mathbb{R}^1$, $|x - y| \ge 0$, so $\sqrt{|x - y|} \ge 0$. If $x = y$, then $d_2(x, x) = \sqrt{0} = 0$. If $x \neq y$, then $|x - y| > 0$, hence $d_2(x, y) = \sqrt{|x - y|} > 0$.
2. **Symmetry:** Because $|x - y| = |y - x|$, we have
   $$
   d_2(x, y) = \sqrt{|x - y|} = \sqrt{|y - x|} = d_2(y, x).
   $$
3. **Triangle inequality:** First establish that $\sqrt{a + b} \le \sqrt{a} + \sqrt{b}$ for all real numbers $a \ge 0$ and $b \ge 0$. Indeed, since $\sqrt{ab} \ge 0$,
   $$
   (\sqrt{a} + \sqrt{b})^2 = a + 2\sqrt{ab} + b \ge a + b = (\sqrt{a + b})^2.
   $$
   Because both $\sqrt{a + b}$ and $\sqrt{a} + \sqrt{b}$ are nonnegative and $t \mapsto t^2$ is strictly increasing on $[0, \infty)$ ([[ordered-field-and-order-props]]), it follows that $\sqrt{a + b} \le \sqrt{a} + \sqrt{b}$.

   Now apply the triangle inequality on $\mathbb{R}^1$ ([[theorem-cauchy-schwarz-and-triangle-inequality]]), $|x - y| \le |x - z| + |z - y|$. Since $t \mapsto \sqrt{t}$ is increasing on $[0, \infty)$,
   $$
   \begin{aligned}
   d_2(x, y) = \sqrt{|x - y|} &\le \sqrt{|x - z| + |z - y|} \\
                              &\le \sqrt{|x - z|} + \sqrt{|z - y|} = d_2(x, z) + d_2(z, y).
   \end{aligned}
   $$

All three axioms hold, so $d_2$ is a metric on $\mathbb{R}^1$.
::::

::::step[3. d_3(x, y) = |x^2 - y^2| Is Not a Metric]{uses="H3" cites="metric-spaces-and-standard-examples"}
**Verdict:** $d_3$ is **not** a metric.

It violates the **positivity** axiom (Definition 2.15(a)): take $x = 1$ and $y = -1$. Then $x \neq y$, yet
$$
d_3(1, -1) = |1^2 - (-1)^2| = |1 - 1| = 0 \not> 0.
$$
Hence $d_3$ is not a metric on $\mathbb{R}^1$.
::::

::::step[4. d_4(x, y) = |x - 2y| Is Not a Metric]{uses="H4" cites="metric-spaces-and-standard-examples"}
**Verdict:** $d_4$ is **not** a metric.

In fact, $d_4$ violates **all three** metric axioms (any single violation settles the question):
1. **Positivity fails:** For $x = y = 1$, $d_4(1, 1) = |1 - 2(1)| = 1 \neq 0$. (Also, for distinct points $x = 2$ and $y = 1$, $d_4(2, 1) = |2 - 2(1)| = 0$.)
2. **Symmetry fails:** $d_4(1, 0) = |1 - 0| = 1$, whereas $d_4(0, 1) = |0 - 2| = 2 \neq 1$.
3. **Triangle inequality fails:** Take $x = 4$, $z = 2$, and $y = 1$. Then
   $$
   d_4(4, 1) = |4 - 2| = 2 > 0 + 0 = |4 - 4| + |2 - 2| = d_4(4, 2) + d_4(2, 1).
   $$

Thus $d_4$ is not a metric.
::::

::::step[5. d_5(x, y) = |x - y| / (1 + |x - y|) Is a Metric]{uses="H5" cites="metric-spaces-and-standard-examples,ordered-field-and-order-props,theorem-cauchy-schwarz-and-triangle-inequality"}
**Verdict:** $d_5$ **is** a metric.

Let $x, y, z \in \mathbb{R}^1$ be arbitrary.
1. **Positivity:** Since $|x - y| \ge 0$, we have $1 + |x - y| \ge 1 > 0$. Therefore $d_5(x, x) = \frac{0}{1 + 0} = 0$, and whenever $x \neq y$, $|x - y| > 0$ implies $d_5(x, y) = \frac{|x - y|}{1 + |x - y|} > 0$.
2. **Symmetry:** Because $|x - y| = |y - x|$,
   $$
   d_5(x, y) = \frac{|x - y|}{1 + |x - y|} = \frac{|y - x|}{1 + |y - x|} = d_5(y, x).
   $$
3. **Triangle inequality:** Define $f : [0, \infty) \to [0, 1)$ by
   $$
   f(t) = \frac{t}{1 + t} = 1 - \frac{1}{1 + t}.
   $$
   * **Monotonicity:** If $0 \le u \le v$, then $1 \le 1 + u \le 1 + v$, so $\frac{1}{1 + v} \le \frac{1}{1 + u}$, and hence
     $$
     f(u) = 1 - \frac{1}{1 + u} \le 1 - \frac{1}{1 + v} = f(v).
     $$
   * **Subadditivity:** For any $a \ge 0$ and $b \ge 0$, we have $1 + a + b \ge 1 + a > 0$ and $1 + a + b \ge 1 + b > 0$, whence
     $$
     \begin{aligned}
     f(a + b) &= \frac{a + b}{1 + a + b} = \frac{a}{1 + a + b} + \frac{b}{1 + a + b} \\
              &\le \frac{a}{1 + a} + \frac{b}{1 + b} = f(a) + f(b).
     \end{aligned}
     $$

   Now set $c = |x - y|$, $a = |x - z|$, and $b = |z - y|$. By the triangle inequality on $\mathbb{R}^1$, $0 \le c \le a + b$. Combining monotonicity and subadditivity of $f$ gives
   $$
   d_5(x, y) = f(c) \le f(a + b) \le f(a) + f(b) = d_5(x, z) + d_5(z, y).
   $$

Thus $d_5$ satisfies all three axioms and is a metric on $\mathbb{R}^1$. $\blacksquare$
::::

:::::

::::::

:::pitfall[Common Pitfalls & Edge Cases]
1. **Confusing $d_1(x, y) = (x - y)^2$ with Euclidean distance in $\mathbb{R}^2$:** Taking the square root $\sqrt{(x - y)^2} = |x - y|$ yields a metric, whereas omitting the square root makes $d_1$ grow too fast ($f(t) = t^2$ is convex, not concave), destroying the triangle inequality.
2. **Assuming $d_3(x, y) = |x^2 - y^2|$ fails the triangle inequality:** In fact $d_3$ satisfies symmetry and the triangle inequality ($|x^2 - y^2| \le |x^2 - z^2| + |z^2 - y^2|$) because $x \mapsto x^2$ pulls back the metric on $\mathbb{R}$. It fails *only* positivity, because $x \mapsto x^2$ is not injective on $\mathbb{R}^1$ (on $[0, \infty)$, $d_3$ *is* a metric).
3. **Algebraic slip when proving $f(a + b) \le f(a) + f(b)$ for $d_5$:** Do not forget the hypothesis $a \ge 0$ and $b \ge 0$; without nonnegativity, $1 + a + b \ge 1 + a$ would fail.
:::

:::remark[Big-Picture Insight & Connections]
The metric $d_5(x, y) = \frac{|x - y|}{1 + |x - y|}$ is one of the most useful constructions in metric topology. Replacing $|x - y|$ by any metric $d(p, q)$ produces a *bounded* metric $d'(p, q) = \frac{d(p, q)}{1 + d(p, q)} < 1$ on the same set $X$ that induces the exact same open sets as $d$. Likewise, $d_2$ is the prototype of the *snowflake metric* $d(p, q)^\alpha$ ($0 < \alpha \le 1$), which preserves the topology while altering metric completeness or rectifiability.
:::
