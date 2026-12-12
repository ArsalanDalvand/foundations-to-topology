---
uid: MK-ZVVAG4
kind: assertion
subtype: theorem
slug: theorem-heine-borel
status: canonical
schema_version: 2.0.0
lang: en
title_fa: ۲.۴۱ — قضیهٔ هاینه بورل در فضای اقلیدسی
title_en: 2.41 — Heine-Borel Theorem (Theorem 2.41)
aliases:
  - Rudin Theorem 2.41
  - Heine-Borel Theorem
slogan_fa: در فضای اقلیدسی، بسته و کراندار بودن، فشردگی و خاصیت نقطهٔ حدی برای زیرمجموعه‌های نامتناهی هم‌ارزند
slogan_en: In R^k, closed and bounded, compact, and limit-point compactness are equivalent
msc_primary: '54D30'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: understand
bloom_knowledge: conceptual
dok: 3
verification_tier: L0_schema
sources:
  - rudin-pma-3e#Sec2.41:p40
  - cummings-real-analysis#Sec5.4:p146-151
  - mattuck-analysis#Ch24-25:p347-374
  - tao-analysis1-2023#Sec9.1:p188-189
  - su-real-analysis-lectures#Lec13
  - silvia-companion-1999#Sec3.3.4:p109-111
authors:
  - human:arsalan-dalvand
created: '2026-12-03T23:03:31Z'
updated: '2026-12-06T11:00:00Z'
rel_requires:
  - theorem-k-cells-are-compact
  - theorem-compact-sets-are-closed
  - infinite-subsets-of-compact-sets
tags:
  - heine-borel
  - compactness
  - closed-and-bounded
  - limit-point-compactness
  - euclidean-space
  - rudin
  - stage1-english
---

:::abstract[Core Message and Intuition]
Checking compactness directly against every conceivable open cover is rarely practical. Rudin Theorem 2.41 (the Heine–Borel theorem) gives a geometric test inside $\mathbb{R}^k$. A subset $E \subseteq \mathbb{R}^k$ is compact if and only if it is closed and bounded, and equivalently if and only if every infinite subset of $E$ has a limit point in $E$.
:::

**In plain terms:** Inside Euclidean space $\mathbb{R}^k$, the subtle open-cover definition collapses to two easy checks. Does the set hold all its boundary points (closed), and does it fit inside a finite box (bounded)?:sidenote[Cummings (§5.4, Def. 5.16, p. 146) calls compactness "essentially finite"—a compact set lets infinite arguments behave like finite checks.]

---

## 1. Formal Statement (Rudin Theorem 2.41)

:::theorem[Heine-Borel Characterization of Compactness in Euclidean Space]{#statement}
Suppose :hyp[$E$ is a subset of Euclidean space $\mathbb{R}^k$]{#H1}. Then :goal[if $E$ has one of the following three properties, it has the other two]{#G}:

* (a) $E$ is closed and bounded.
* (b) $E$ is compact.
* (c) Every infinite subset of $E$ has a limit point in $E$.

(Rudin Theorem 2.41, p. 40; the equivalence of (a) and (b) is known as the Heine–Borel theorem.)
:::

---

## 2. Companion Perspectives and General Metric Scope

* **What stays universal in every metric space:** Compactness (b) implies closedness ([[theorem-compact-sets-are-closed]]) and boundedness (via a finite subcover of balls $N_1(p)$). Moreover, (b) stays equivalent to (c) in *every* metric space (Rudin Remark, p. 40; [[infinite-subsets-of-compact-sets]]).
* **Why Euclidean structure matters:** The implication $(a) \implies (b)$ encloses $E$ inside a compact $k$-cell ([[theorem-k-cells-are-compact]]). Outside $\mathbb{R}^k$, closed and bounded sets can fail compactness ([[pitfall-closed-bounded-not-compact]]).
* **Sequential compactness bridge (Mattuck Thm. 25.2 & Cummings §5.4):** In $\mathbb{R}^k$ (and all metric spaces), compactness matches **sequential compactness**. Every sequence in $E$ admits a subsequence converging to a point in $E$.:sidenote[Mattuck (Theorem 25.2, p. 366) proves Bolzano–Weierstrass in R^k directly for closed and bounded sets, while Cummings (Theorem 5.20, p. 150) unites open-cover, closed-bounded, and sequential compactness.]

:::remark[Rudin Remark on General Metric Spaces]{foldable}
Immediately following Theorem 2.41 (p. 40), Rudin emphasizes that properties (b) and (c) stay equivalent in *any* metric space, whereas property (a) does **not**, in general, imply (b) and (c). Watch the open-cover failure on $(0, 1)$ versus $[0, 1]$ in [[open-cover-and-bisection-visual-lab]].
:::

---

## 3. Hypothesis Stress Test and Converse Check

| Condition Changed | Status of Set | Counterexample / Why Equivalence Breaks |
| :--- | :--- | :--- |
| Drop closedness in $\mathbb{R}$ | Bounded, not closed | $E = (0, 1)$; open cover $\{(1/n, 1)\}_{n \ge 2}$ has no finite subcover |
| Drop boundedness in $\mathbb{R}$ | Closed, not bounded | $E = [0, \infty)$; open cover $\{(-1, n)\}_{n \ge 1}$ has no finite subcover |
| Switch ambient space to $\mathbb{Q}$ | Closed in $\mathbb{Q}$ and bounded | $E = \{p \in \mathbb{Q} : 2 < p^2 < 3\}$; missing $\pm\sqrt{2}, \pm\sqrt{3}$ break compactness |
| Switch ambient space to $\ell^2$ | Closed and bounded in $\ell^2$ | Standard basis $\{\mathbf{e}_n\}$ has $\lVert \mathbf{e}_n - \mathbf{e}_m \rVert_2 = \sqrt{2}$, so no limit point |

**Is the converse true?** Inside $\mathbb{R}^k$, **yes**—the theorem is a three-way equivalence $(a) \iff (b) \iff (c)$, so compact implies closed and bounded and vice versa.:sidenote[Be careful on exams: the converse direction "closed and bounded implies compact" holds in R^k, yet fails in general metric spaces such as Q or infinite-dimensional Hilbert space.] In an arbitrary metric space $(X, d)$, however, $(b) \implies (a)$ still holds while the converse $(a) \implies (b)$ fails.

---

## 4. Formal Proof

:::proof[Complete Formal Proof]{foldable}
![[proof-heine-borel]]
:::

:::tip[30-Second Takeaway]
In Euclidean space $\mathbb{R}^k$, **closed and bounded**, **compact**, and **limit-point compact** are identical (and match sequential compactness). Always verify that you are inside $\mathbb{R}^k$ before applying $(a) \implies (b)$, because $(0, 1)$, $[0, \infty)$, $\mathbb{Q}$, and $\ell^2$ expose how each hypothesis can fail.
:::
