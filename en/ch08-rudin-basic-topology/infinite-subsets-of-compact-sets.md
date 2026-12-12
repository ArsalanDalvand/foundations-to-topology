---
uid: MK-SX0P00
kind: assertion
subtype: theorem
slug: infinite-subsets-of-compact-sets
status: canonical
schema_version: 2.0.0
lang: en
title_fa: ۲.۳۷ — وجود نقطهٔ حدی برای زیرمجموعه‌های نامتناهی در مجموعهٔ فشرده
title_en: 2.37 — Infinite Subsets of Compact Sets Have a Limit Point (Theorem 2.37)
aliases:
  - Rudin Theorem 2.37
  - Limit Point Compactness
slogan_fa: هر زیرمجموعهٔ نامتناهی از یک مجموعهٔ فشرده حداقل یک نقطهٔ حدی درون همان مجموعهٔ فشرده دارد
slogan_en: Every infinite subset of a compact set has at least one limit point in that compact set.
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
  - rudin-pma-3e#Sec2.37:p38
  - su-real-analysis-lectures#Lec12
  - alcock-think-analysis#Sec2.10:p27-30
authors:
  - human:arsalan-dalvand
created: '2026-12-03T23:03:31Z'
updated: '2026-12-06T11:00:00Z'
rel_requires:
  - open-covers-and-compact-sets
  - neighborhoods-limit-points-and-open-closed-sets
  - neighborhoods-open-and-infinite-limit-points
tags:
  - compactness
  - limit-points
  - infinite-sets
  - rudin
  - stage1-english
---

:::abstract[Core Message and Intuition]
An infinite subset trapped inside a compact set cannot spread its points far enough apart to avoid piling up somewhere inside the set. Rudin Theorem 2.37 proves that every infinite subset $E \subseteq K$ has at least one limit point in $K$, forging a crucial bridge toward Bolzano–Weierstrass and Heine–Borel.
:::

**In plain terms:** Try placing infinitely many distinct pebbles inside a compact box $K$ without letting them crowd near any point of $K$. Every point $q \in K$ gets an isolated little bubble $V_q$ holding at most one pebble—yet compactness covers $K$ with finitely many bubbles, which can hold only finitely many pebbles!:sidenote[Think of this as a topological pigeonhole principle: infinitely many points inside finitely many 1-point-at-most open balls forces a contradiction.]

---

## 1. Formal Statement (Rudin Theorem 2.37)

:::theorem[Infinite Subsets of Compact Sets Have a Limit Point]{#statement}
If :hyp[$K$ is a compact subset of a metric space $X$]{#H1} and :hyp[$E \subseteq K$ is an infinite subset of $K$]{#H2}, then :goal[$E$ has a limit point in $K$]{#G} (Rudin Theorem 2.37, p. 38).
:::

---

## 2. Converse, Finite-vs-Infinite Nuance, and Hypothesis Stress Test

* **Converse in metric spaces:** In any *metric* space, the converse holds: $K$ is compact iff every infinite subset of $K$ has a limit point in $K$ (proved in $\mathbb{R}^k$ via [[theorem-heine-borel]] and noted for general metric spaces by Rudin on p. 40). In general non-metric topological spaces, however, limit-point compactness does *not* imply open-cover compactness.
* **Finite vs. infinite nuance:** If $E$ is finite, $E$ has **zero** limit points (Corollary to Theorem 2.20, [[neighborhoods-open-and-infinite-limit-points]]). Notice also that the limit point guaranteed by Theorem 2.37 lies in **$K$**, not necessarily in **$E$** itself: for $E = \{1/n \mid n \in \mathbb{N}\} \subseteq [0, 1]$, the unique limit point is $0 \in [0, 1]$, even though $0 \notin E$.:sidenote[Every infinite subset $E$ of a compact set $K$ has a limit point in $K$; if $E$ is also closed, that limit point must even belong to $E$.]

| Hypothesis | What Fails If Dropped | Concrete Counterexample / Witness |
| :--- | :--- | :--- |
| $K$ is compact (unbounded $K$) | Infinite set can escape without limit points | $\mathbb{N} \subseteq \mathbb{R}$ is infinite yet has no limit point anywhere |
| $K$ is compact (non-closed $K$) | Limit point can fall outside $K$ | $E = \{1/n \mid n \in \mathbb{N}\} \subseteq (0, 1)$ has limit point $0 \notin (0, 1)$ |
| $E$ is infinite | Finite sets have no limit points at all | $E = \{1, 2, 3\} \subseteq [0, 4]$ has no limit points in $[0, 4]$ |

---

## 3. Formal Proof (Rudin Theorem 2.37)

:::::proof[Verbatim Proof of Rudin Theorem 2.37]{foldable}

::::step[[Contradict Setup] Step 1: Assume No Point of K Is a Limit Point of E]{uses="H1,H2" cites="neighborhoods-limit-points-and-open-closed-sets"}
Assume for contradiction that no point of $K$ is a limit point of $E$.

By Definition 2.18(b) ([[neighborhoods-limit-points-and-open-closed-sets]]), each $q \in K$ has a neighborhood $V_q$ containing no point of $E$ distinct from $q$. Hence each $V_q$ contains at most one point of $E$ (namely $q$ itself, if $q \in E$).
::::

::::step[[Bound Finite Union] Step 2: Show No Finite Subcollection Can Cover E]{uses="H2"}
Consider any finite subcollection $V_{q_1}, \dots, V_{q_n}$ of $\{V_q \mid q \in K\}$. Since each $V_{q_i}$ contains at most one point of $E$, their union $V_{q_1} \cup \dots \cup V_{q_n}$ contains at most $n$ points of $E$.

Because $E$ is infinite ($H2$), no finite union $V_{q_1} \cup \dots \cup V_{q_n}$ can cover $E$ (an infinite set cannot be a subset of a set of size at most $n$).
::::

::::step[[Cover & Contradict] Step 3: Derive a Contradiction with Compactness of K]{uses="H1,H2" cites="neighborhoods-open-and-infinite-limit-points" proves="G"}
Since $E \subseteq K$, no finite subcollection of $\{V_q\}$ can cover $K$ either.

On the other hand, each $V_q$ is open by Theorem 2.19 ([[neighborhoods-open-and-infinite-limit-points]]) and $q \in V_q$ for every $q \in K$, so $\{V_q \mid q \in K\}$ is an open cover of $K$. Having no finite subcover contradicts the compactness of $K$ ($H1$). Therefore $E$ has a limit point in $K$, proving ($G$). $\blacksquare$
::::

::::step[[Distractor] Claim the Limit Point Must Lie Inside E]{distractor reason="Theorem 2.37 only places the limit point inside the compact superspace K; E itself need not be closed, as shown by E = {1/n} in [0, 1]."}
Conclude that because $E \subseteq K$ is infinite and $K$ is compact, $E$ must contain at least one of its own limit points.
::::

:::::

:::tip[30-Second Takeaway]
If an infinite subset $E \subseteq K$ had no limit point in $K$, each $q \in K$ would have an open ball $V_q$ capturing at most one point of $E$—so any finite subcover of $K$ could capture only finitely many points of $E$, contradicting $E$ being infinite. The limit point lands in $K$, though not necessarily in $E$.
:::

:::tip[Exercises Solvable Up to This Point]
At this stage (`Sec 2.31–2.37` compactness foundations), Exercises 12–16 are ready to solve—especially compactness in $\mathbb{Q}$ (`2.16`): [[rudin-ch2-ex-12]], [[rudin-ch2-ex-13]], [[rudin-ch2-ex-14]], [[rudin-ch2-ex-15]], and [[rudin-ch2-ex-16]].
:::
