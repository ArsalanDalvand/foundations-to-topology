---
uid: MK-YA1PVQ
kind: assertion
subtype: theorem
slug: theorem-weierstrass-bolzano
status: canonical
schema_version: 2.0.0
lang: en
title_fa: ۲.۴۲ — قضیهٔ وایرشتراس بولزانو
title_en: 2.42 — Weierstrass-Bolzano Theorem (Theorem 2.42)
aliases:
  - Rudin Theorem 2.42
  - Bolzano-Weierstrass Theorem
  - Weierstrass Theorem
slogan_fa: هر زیرمجموعهٔ کراندار و نامتناهی از فضای اقلیدسی حداقل یک نقطهٔ حدی در فضای اقلیدسی دارد
slogan_en: Every bounded infinite subset of R^k has a limit point in R^k
msc_primary: '54D30'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: analyze
bloom_knowledge: conceptual
dok: 3
verification_tier: L0_schema
sources:
  - rudin-pma-3e#Sec2.42:p40
  - cummings-real-analysis#Sec5.4:p146-151
  - mattuck-analysis#Ch6:p78-93
  - su-real-analysis-lectures#Lec13
authors:
  - human:arsalan-dalvand
created: '2026-12-03T23:03:31Z'
updated: '2026-12-06T11:00:00Z'
rel_requires:
  - theorem-k-cells-are-compact
  - infinite-subsets-of-compact-sets
tags:
  - weierstrass-bolzano
  - limit-points
  - compactness
  - euclidean-space
  - rudin
  - stage1-english
---

:::abstract[Core Message and Intuition]
Try packing infinitely many distinct points into a finite box in $\mathbb{R}^k$: they cannot stay socially distanced forever, and must crowd near at least one point of $\mathbb{R}^k$. Rudin Theorem 2.42 proves this pigeonhole-of-the-continuum fact in two lines by trapping $E$ inside a compact $k$-cell and invoking [[infinite-subsets-of-compact-sets]].
:::

**In plain terms:** If you scatter infinitely many dots inside a bounded room in $\mathbb{R}^k$, at least one spot in the room gets infinitely crowded nearby.:sidenote[Think of Weierstrass–Bolzano as the infinite, continuous cousin of the pigeonhole principle: bounded space cannot keep infinitely many points uniformly separated.]

---

## 1. Formal Statement (Rudin Theorem 2.42)

:::theorem[Weierstrass-Bolzano Theorem]{#statement}
Every :hyp[bounded]{#H1} :hyp[infinite subset $E$ of $\mathbb{R}^k$]{#H2} :goal[has a limit point in $\mathbb{R}^k$]{#G} (Rudin Theorem 2.42, p. 40).
:::

---

## 2. Rudin's Set Version vs. Sequence Subsequence Version (Mattuck §6.3)

Students often meet Bolzano–Weierstrass twice in two different dialects:

* **Rudin's set formulation (Theorem 2.42):** Any bounded infinite **subset** $E \subseteq \mathbb{R}^k$ has a **limit point** in $\mathbb{R}^k$.
* **Mattuck's sequence formulation (§6.3, pp. 80–83 & Cummings §5.4):** Every bounded **sequence** $\{\mathbf{x}_n\}$ in $\mathbb{R}^k$ has a **convergent subsequence**. Mattuck proves this by repeated bisection keeping infinitely many indices inside one half.:sidenote[Watch the subtle difference: the constant or alternating sequence (-1)^n has a convergent subsequence converging to 1, even though its range {-1, 1} is finite and has zero limit points!]
* **Where the limit point lives:** Theorem 2.42 guarantees a limit point in $\mathbb{R}^k$, not necessarily inside $E$ itself. For $E = \{1/n \mid n \in \mathbb{N}\}$, the sole limit point $0$ sits outside $E$; adding closedness puts the limit point inside $E$, matching condition (c) of [[theorem-heine-borel]].

---

## 3. Hypothesis Stress Test and Converse Check

| Condition Changed | Behavior of $E$ | Explicit Counterexample |
| :--- | :--- | :--- |
| Drop boundedness | Infinite in $\mathbb{R}$, no limit point | $E = \mathbb{Z} \subseteq \mathbb{R}$; points stay distance $\ge 1$ apart |
| Drop infiniteness | Bounded in $\mathbb{R}$, no limit point | $E = \{0, 1\}$; finite sets have no limit points ([[neighborhoods-open-and-infinite-limit-points]]) |
| Switch ambient space to $\mathbb{Q}$ | Bounded and infinite in $\mathbb{Q}$ | $E = \{q \in \mathbb{Q} : 0 < q < \sqrt{2}\}$ or rational approximations to $\sqrt{2}$ can miss limit points in $\mathbb{Q}$ |

Take $E = \{q_n\}$ to be decimal truncations of $\sqrt{2} = 1.4142\dots$ inside $\mathbb{Q}$. Here $E$ is bounded and infinite in $\mathbb{Q}$, yet its unique limit point $\sqrt{2}$ lies outside $\mathbb{Q}$.:sidenote[In Mattuck (§6.3), the direct bisection proof constructs the cluster point via nested closed intervals; in Rudin, Theorem 2.40 already absorbed that bisection work.]

**Is the converse true?** If $E \subseteq \mathbb{R}^k$ has a limit point in $\mathbb{R}^k$, must $E$ be bounded and infinite? It **must be infinite** (by the Corollary to Rudin Theorem 2.20). However, it **need not be bounded**—for instance, $E = \mathbb{Z} \cup \{1/n \mid n \in \mathbb{N}\}$ is unbounded yet has limit point $0$.

---

## 4. Formal Proof (Rudin Theorem 2.42)

:::::proof[Verbatim Proof of Rudin Theorem 2.42]{foldable}

::::step[[Box Enclosure] Step 1: Enclose E Inside a k-Cell]{uses="H1"}
Being bounded ($H1$), the set $E \subseteq \mathbb{R}^k$ lies inside some $k$-cell $I \subseteq \mathbb{R}^k$ (for instance, $[-M, M]^k$ once $|\mathbf{x}| \le M$ for all $\mathbf{x} \in E$).
::::

::::step[[Close Proof] Step 2: Apply Compactness of k-Cells and Limit-Point Existence]{uses="H1,H2" cites="theorem-k-cells-are-compact,infinite-subsets-of-compact-sets" proves="G"}
By [[theorem-k-cells-are-compact]] (Rudin Theorem 2.40), $I$ is compact. Since $E$ is an infinite subset of $I$ ($H2$), [[infinite-subsets-of-compact-sets]] (Theorem 2.37) gives $E$ a limit point in $I \subseteq \mathbb{R}^k$, proving ($G$). $\blacksquare$:sidenote[Notice the two-step division of labor: Theorem 2.40 supplies a compact box containing E, and Theorem 2.37 converts infiniteness inside a compact set into a limit point.]
::::

:::::

:::tip[30-Second Takeaway]
Every bounded infinite subset $E \subseteq \mathbb{R}^k$ fits inside a compact $k$-cell $I$, so Theorem 2.37 gives $E$ a limit point in $I \subseteq \mathbb{R}^k$. Unlike the sequence version (allowing repeated values like $(-1)^n$), Rudin's theorem needs infinitely many distinct points.
:::
