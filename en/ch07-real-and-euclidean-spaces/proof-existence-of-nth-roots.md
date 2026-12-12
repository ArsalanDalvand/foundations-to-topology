---
uid: MK-47X4SF
kind: proof
subtype: rigorous
slug: proof-existence-of-nth-roots
status: canonical
schema_version: 2.0.0
lang: en
title_fa: ۱.۲۱ — برهان قضیهٔ وجود ریشهٔ nام
title_en: 1.21 — Proof of Existence of Positive nth Roots
aliases: []
slogan_fa: ساخت ریشه با سوپریمم مجموعهٔ کران‌دار و رد نامساوی‌های اکید با اتحاد تفاضل توان‌ها
slogan_en: Constructing the root via supremum and ruling out strict inequalities with the binomial difference bound
msc_primary: '26A03'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: analyze
bloom_knowledge: procedural
dok: 4
verification_tier: L0_schema
proof_methods:
  - direct
  - contradiction
sources:
  - rudin-pma-3e#Sec1.21:p10-11
  - silvia-companion-1999#Sec1.3.2:p29-32
authors:
  - human:arsalan-dalvand
created: '2026-12-03T22:47:29Z'
updated: '2026-12-03T22:47:29Z'
rel_proves:
  - theorem-existence-of-nth-roots
rel_requires:
  - theorem-existence-of-nth-roots
tags:
  - nth-roots
  - completeness
  - proof-by-contradiction
  - least-upper-bound
  - rudin
  - stage1-english
---

:::abstract[Proof Roadmap and Motivation]
* **Primary strategy:** Construct the candidate root $y = \sup E$ via [[real-field-existence-theorem]], then apply [[strategy-reexpressing-negations-and-contradiction]] to rule out $y^n < x$ and $y^n > x$ (Rudin Theorem 1.21, pp. 10–11).
* **Three-line roadmap:** Uniqueness from strict monotonicity of $t \mapsto t^n$ $\leftarrow$ define $E = \{t > 0 \mid t^n < x\}$ and obtain $y = \sup E$ $\leftarrow$ use $b^n - a^n < (b - a) n b^{n-1}$ to nudge $y$ up or down.
* **Motivation:** A small shift $y \pm \delta$ changes $y^n$ by at most a linear multiple of $\delta$, contradicting the properties of $\sup E$.
:::

**In plain terms:** To build $\sqrt[n]{x}$ without circularity, collect all positive numbers whose $n$-th power falls short of $x$. If the supremum $y$ undershoots $x$, a tiny step $y + h$ still undershoots; if it overshoots, stepping back to $y - k$ stays above $x$. Explore this interactively in [[supremum-and-nth-root-visual-lab]].

---

:::remark[Intuition: Reverse-Engineering h and k Before the Proof]{#intuition-reverse-engineering}
Notice how the two perturbation bounds in Steps 4 and 5 are engineered backwards from the desired contradictions::sidenote[Bergman Q&A (p. 10): Rudin does not solve an equation to derive $h$; he engineers $0 < h < 1$ so $(y + h)^{n-1} < (y + 1)^{n-1}$ absorbs all $h$-dependence on the right.]

* **Nudging $y$ up when $y^n < x$:** We want $0 < h < 1$ with $(y + h)^n - y^n < x - y^n$. Step 3 bounds $(y + h)^n - y^n \le h n (y + h)^{n-1}$, and $h < 1$ gives $y + h < y + 1$. Replacing $(y + h)^{n-1}$ by the $h$-free constant $(y + 1)^{n-1}$ leaves $h n (y + 1)^{n-1} < x - y^n$, yielding $h < \frac{x - y^n}{n(y + 1)^{n-1}}$.
* **Nudging $y$ down when $y^n > x$:** We want $0 < k < y$ with $y^n - (y - k)^n < y^n - x$. Putting $a = y - k$ and $b = y$ in Step 3 gives $y^n - (y - k)^n \le k n y^{n-1}$. Setting $k n y^{n-1} = y^n - x$ gives $k = \frac{y^n - x}{n y^{n-1}}$ (and $y^n - x < y^n \le n y^n$ keeps $0 < k < y$).
:::

:::remark[Foldable Scratchwork: Concrete Numerical Trace at x = 2, n = 2, y = 1.4]{#scratchwork-trace foldable}
Suppose we test $x = 2$, $n = 2$, and the candidate $y = 1.4$ (so $y^2 = 1.96 < 2$). Rudin's upper bound on $h$ evaluates to:
$$
\frac{x - y^n}{n(y + 1)^{n-1}} = \frac{2 - 1.96}{2(2.4)} = \frac{0.04}{4.8} \approx 0.00833.
$$
To satisfy the strict inequality $0 < h < \frac{0.04}{4.8} = \frac{1}{120} = 0.008333\dots$, take $h = 0.00833$. Checking the squared perturbation directly confirms $(y + h)^2$ stays below $2$:
$$
(1.40833)^2 = 1.98339\dots \approx 1.9834 < 2.
$$
Thus $y + h = 1.40833$ still lies inside $E = \{t > 0 \mid t^2 < 2\}$ and exceeds $y = 1.4$. You can adjust $y$ and $h$ dynamically in [[supremum-and-nth-root-visual-lab]].
:::

## 1. Interactive Formal Proof (Rudin Theorem 1.21, pp. 10–11)

:::::proof[Supremum Proof of Existence and Uniqueness of Positive nth Roots]

::::step[Step 1: Prove Uniqueness of the Positive Root]{uses="H1,H2" cites="ordered-field-and-order-props"}
Let $x > 0$ ($H1$) and $n \in \mathbb{N}$ ($H2$). If $0 < y_1 < y_2$, repeated multiplication of positive inequalities ([[ordered-field-and-order-props]]) yields $y_1^n < y_2^n$. Therefore at most one positive real number $y$ can satisfy $y^n = x$.

:::warrant[Silvia Fact 1.3.6: Induction Proof of Strict Power Monotonicity]
Fix $0 < y < z$ and set $S = \{n \in \mathbb{N} \mid y^n < z^n\}$. Then $1 \in S$ since $y < z$. If $k \in S$, then $y^k < z^k$, and $z > 0$ implies $z^k > 0$. By Proposition 1.18(b) ([[ordered-field-and-order-props]]), $y^{k+1} = y \cdot y^k < y \cdot z^k$ (using $y > 0$) and $y \cdot z^k < z \cdot z^k = z^{k+1}$ (using $z^k > 0$). By transitivity, $y^{k+1} < z^{k+1}$, so $k + 1 \in S$ and induction yields $S = \mathbb{N}$.
:::
::::

::::step[Step 2: Define the Lower Set E and Obtain Its Supremum]{uses="H1,H2" cites="real-field-existence-theorem,ordered-field-and-order-props"}
Let $E$ be the set of all positive real numbers $t$ such that $t^n < x$:

$$
E = \{\, t \in \mathbb{R} \mid t > 0 \text{ and } t^n < x \,\}.
$$

If $t = x/(1 + x)$, then $0 < t < 1$, so $t^n \le t < x$ (Bergman's precision for $n = 1$); thus $t \in E$ and $E$ is nonempty.:sidenote[Bergman Q&A (p. 10): writing $\{t > 0 \mid t^n < x\}$ uses $t$ as a bound dummy variable—not a witness—so an explicit element like $x/(1 + x)$ is mandatory before invoking $\sup E$.] If $t > 1 + x$, then $t > 1$, so $t^n \ge t > x$ and $t \notin E$; thus $1 + x$ is an upper bound of $E$.

By [[real-field-existence-theorem]], $E$ has a least upper bound $y = \sup E$ in $\mathbb{R}$. Since $x/(1 + x) \in E$, we have $y \ge x/(1 + x) > 0$.
::::

::::step[Step 3: Establish the Binomial Difference Bound]{uses="H2" cites="ordered-field-and-order-props"}
For any real numbers $0 < a < b$, the telescoping factorization

$$
b^n - a^n = (b - a)\bigl(b^{n-1} + b^{n-2}a + \cdots + a^{n-1}\bigr)
$$

contains $n$ positive terms, each at most $b^{n-1}$ (and strictly less than $b^{n-1}$ after the first term when $n \ge 2$). This yields:sidenote[Tao (§5.6) notes that this algebraic identity is a discrete pre-calculus version of the Mean Value Theorem for $f(t) = t^n$, needing no derivatives.]

$$
b^n - a^n < (b - a) n b^{n-1} \quad (n \ge 2),
$$

with equality $b^1 - a^1 = (b - a) \cdot 1 \cdot b^0$ when $n = 1$.

:::warrant[How n = 1 and Silvia Fact 1.3.7 Are Handled]
When $n = 1$, the theorem holds with $y = x$ (and $E = (0, x)$ has $\sup E = x$). For $n \ge 2$, the strict inequality $b^n - a^n < (b - a) n b^{n-1}$ holds for every $0 < a < b$ because Fact 1.3.6 gives $b^{n-1-j} a^j < b^{n-1}$ for $j \ge 1$. Moreover, **Silvia Fact 1.3.7** states that $0 < \alpha < 1$ and $n \ge 2$ imply $\alpha^n < \alpha$. Since $n - 1 \ge 1$, Fact 1.3.6 gives $\alpha^{n-1} < 1$, and multiplying by $\alpha > 0$ yields $\alpha^n < \alpha$ (justifying Step 2).
:::
::::

::::step[Step 4: Rule Out the Lower Strict Inequality]{uses="H1,H2" cites="archimedean-property-and-density-of-q,strategy-reexpressing-negations-and-contradiction"}
Assume for contradiction that $y^n < x$. By [[archimedean-property-and-density-of-q]], we can choose $h \in \mathbb{R}$ satisfying $0 < h < 1$ and

$$
h < \frac{x - y^n}{n(y + 1)^{n-1}}.
$$

Put $a = y$ and $b = y + h$. Applying Step 3 gives

$$
(y + h)^n - y^n \le h n (y + h)^{n-1} \le h n (y + 1)^{n-1} < x - y^n,
$$

where the first two inequalities are strict whenever $n \ge 2$. Hence $(y + h)^n < x$, so $y + h \in E$. Since $y + h > y$, this contradicts the fact that $y$ is an upper bound of $E$.
::::

::::step[Step 5: Rule Out the Upper Strict Inequality and Conclude]{uses="H1,H2" proves="G"}
Assume for contradiction that $y^n > x$, and put

$$
k = \frac{y^n - x}{n y^{n-1}}.
$$

Then $k > 0$, and since $y^n - x < y^n \le n y^n$, we have $0 < k < y$. For any $t \ge y - k$ (with $n \ge 2$), Step 3 with $a = y - k$ and $b = y$ gives

$$
y^n - t^n \le y^n - (y - k)^n < k n y^{n-1} = y^n - x,
$$

so $t^n > x$ and $t \notin E$ (while for $n = 1$, $y - k = x$ immediately forces $t \ge x$, hence $t \notin E$).

Thus $y - k$ is an upper bound of $E$ with $y - k < y$, contradicting $y = \sup E$. By trichotomy, $y^n = x$ ($G$). $\blacksquare$
::::

::::step[Distractor: Claim the Supremum Belongs to E Automatically]{distractor reason="The supremum of a bounded-above set need not belong to the set itself; in fact, y satisfies y^n = x and therefore never belongs to E."}
Because $y = \sup E$, we immediately have $y \in E$, which forces $y^n < x$ and shows no $n$-th root exists.
::::

:::::

---

* **Nature of proof:** Non-constructive existence via completeness (identifies $y$ uniquely as $\sup E$ without an explicit finite algebraic formula for $y$).

**30-Second Takeaway:** Exhibiting $x/(1 + x) \in E$ and upper bound $1 + x$ yields $y = \sup E$; the linear difference bound $b^n - a^n < (b - a)nb^{n-1}$ then leaves enough room to nudge $y$ up if $y^n < x$ or down if $y^n > x$.
