---
uid: MK-T8EKSV
kind: assertion
subtype: theorem
slug: theorem-connected-subsets-of-r
status: canonical
schema_version: 2.0.0
lang: en
title_fa: ۲.۴۷ — قضیهٔ مشخصه‌سازی زیرمجموعه‌های همبند خط حقیقی
title_en: 2.47 — Theorem Connected Subsets of R Are Intervals (Theorem 2.47)
aliases: []
slogan_fa: زیرمجموعه‌ای از اعداد حقیقی همبند است اگر و تنها اگر خاصیت میانی بازه‌ها را داشته باشد
slogan_en: A subset E of R is connected iff whenever x, y in E and x < z < y, then z in E
msc_primary: '54D05'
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
  - rudin-pma-3e#Sec2.47:p43
authors:
  - human:arsalan-dalvand
created: '2026-12-03T23:03:31Z'
updated: '2026-12-03T23:03:31Z'
rel_requires:
  - separated-sets-and-connectedness
tags:
  - connectedness
  - intervals
  - completeness
  - real-line
  - rudin
  - stage1-english
---

:::abstract[Core Message and Intuition]
In a general metric space, checking whether a set is connected requires testing all possible decompositions into separated subsets ([[separated-sets-and-connectedness]]). Rudin Theorem 2.47 reveals that on the real line $\mathbb{R}^1$, connectedness collapses to a simple order property: a subset is connected if and only if it has no gaps—that is, if and only if it is an interval.
:::

---

## 1. Formal Statement (Rudin Theorem 2.47)

:::theorem[Characterization of Connected Subsets of the Real Line]{#statement}
Let :hyp[$E$ be a subset of the real line $\mathbb{R}^1$]{#H1}. Then :goal[$E$ is connected if and only if $E$ has the following property: whenever $x \in E$, $y \in E$, and $x < z < y$, then $z \in E$]{#G} (Rudin Theorem 2.47, pp. 42–43).
:::

---

## 2. Geometric Meaning and Role of Completeness

* **Complete list of connected subsets of $\mathbb{R}^1$:** The subsets satisfying the betweenness property are precisely the empty set $\emptyset$, singletons $\{a\}$, bounded intervals $(a, b)$, $[a, b]$, $[a, b)$, $(a, b]$, rays $(-\infty, b)$, $(-\infty, b]$, $(a, \infty)$, $[a, \infty)$, and $\mathbb{R}^1$ itself.
* **Why completeness of $\mathbb{R}$ is indispensable ($H1$):** The proof relies on [[closure-of-a-set-and-supremum-membership]] (Rudin Theorem 2.28), which uses the least-upper-bound property of $\mathbb{R}$ ([[real-field-existence-theorem]]). In the incomplete metric subspace $\mathbb{Q}$, the whole space $\mathbb{Q}$ satisfies the betweenness property inside $\mathbb{Q}$, yet $\mathbb{Q}$ is disconnected because $\mathbb{Q} \cap (-\infty, \sqrt{2})$ and $\mathbb{Q} \cap (\sqrt{2}, \infty)$ are nonempty and separated in $\mathbb{Q}$.
* **Bridge to calculus:** Combined with the fact that continuous images of connected sets are connected, Theorem 2.47 is the topological engine behind the Intermediate Value Theorem.

---

## 3. Formal Proof

:::proof[Complete Formal Proof]{foldable}
![[proof-connected-subsets-of-r]]
:::

:::tip[Exercises Solvable Up to This Point]
You have now completed the entire Rudin Chapter 2 theory arc! Finish connectedness Exercises 19–21: [[rudin-ch2-ex-19]], [[rudin-ch2-ex-20]], [[rudin-ch2-ex-21]], then review the full problem catalog in [[ch08-rudin-ch2-exercises-hub]] and take [[ch08-mock-midterm-exam]].
:::
