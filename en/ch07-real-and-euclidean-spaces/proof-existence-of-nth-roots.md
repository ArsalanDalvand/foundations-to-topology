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
* **Primary strategy:** Direct construction of the candidate root $y = \sup E$ via [[real-field-existence-theorem]], followed by [[strategy-reexpressing-negations-and-contradiction]] to rule out both $y^n < x$ and $y^n > x$ (Rudin Theorem 1.21, pp. 10–11).
* **Three-line roadmap:** Establish uniqueness from strict monotonicity of $t \mapsto t^n$ $\leftarrow$ define $E = \{t > 0 \mid t^n < x\}$ and show $y = \sup E$ exists $\leftarrow$ use the algebraic bound $b^n - a^n < (b - a) n b^{n-1}$ to nudge $y$ up if $y^n < x$ or down if $y^n > x$.
* **Motivation:** A small perturbation $y \pm \delta$ changes $y^n$ by at most a linear multiple of $\delta$, giving enough room to contradict the defining properties of $\sup E$.
:::

---

## 1. Interactive Formal Proof (Rudin Theorem 1.21, pp. 10–11)

:::::proof[Supremum Proof of Existence and Uniqueness of Positive nth Roots]

::::step[Step 1: Prove Uniqueness of the Positive Root]{uses="H1,H2" cites="ordered-field-and-order-props"}
Let $x > 0$ ($H1$) and $n \in \mathbb{N}$ ($H2$). If $0 < y_1 < y_2$, repeated multiplication of positive inequalities ([[ordered-field-and-order-props]]) yields $y_1^n < y_2^n$. Therefore at most one positive real number $y$ can satisfy $y^n = x$.
::::

::::step[Step 2: Define the Lower Set E and Obtain Its Supremum]{uses="H1,H2" cites="real-field-existence-theorem,ordered-field-and-order-props"}
Let $E$ be the set of all positive real numbers $t$ such that $t^n < x$:

$$
E = \{\, t \in \mathbb{R} \mid t > 0 \text{ and } t^n < x \,\}.
$$

If $t = x/(1 + x)$, then $0 < t < 1$, so $t^n \le t < x$ (Bergman's precision for $n = 1$); thus $t \in E$ and $E$ is nonempty. If $t > 1 + x$, then $t > 1$, so $t^n \ge t > x$ and $t \notin E$; thus $1 + x$ is an upper bound of $E$.

By [[real-field-existence-theorem]], $E$ has a least upper bound $y = \sup E$ in $\mathbb{R}$. Since $x/(1 + x) \in E$, we have $y \ge x/(1 + x) > 0$.
::::

::::step[Step 3: Establish the Binomial Difference Bound]{uses="H2" cites="ordered-field-and-order-props"}
For any real numbers $0 < a < b$, the telescoping factorization

$$
b^n - a^n = (b - a)\bigl(b^{n-1} + b^{n-2}a + \cdots + a^{n-1}\bigr)
$$

contains $n$ positive terms, each at most $b^{n-1}$ (and strictly less than $b^{n-1}$ after the first term when $n \ge 2$). This yields

$$
b^n - a^n < (b - a) n b^{n-1} \quad (n \ge 2),
$$

with equality $b^1 - a^1 = (b - a) \cdot 1 \cdot b^0$ when $n = 1$.

:::warrant[How is the case of n equal to 1 handled?]
When $n = 1$, the theorem holds immediately with $y = x$ (and indeed $E = (0, x)$ has $\sup E = x$). For $n \ge 2$, the strict inequality $b^n - a^n < (b - a) n b^{n-1}$ holds for every $0 < a < b$.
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
