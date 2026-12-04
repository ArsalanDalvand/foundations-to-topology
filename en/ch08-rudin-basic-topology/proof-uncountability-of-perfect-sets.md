---
uid: MK-VSRA4C
kind: proof
subtype: rigorous
slug: proof-uncountability-of-perfect-sets
status: canonical
schema_version: 2.0.0
lang: en
title_fa: ۲.۴۳ — برهان ناشمارا بودن مجموعه‌های کامل ناتهی
title_en: 2.43 — Proof That Nonempty Perfect Sets in R^k Are Uncountable
aliases: []
slogan_fa: ساخت دنبالهٔ نزولی از همسایگی‌های فشرده که تک‌تک اعضای شمارش فرضی را حذف می‌کنند و تناقض با اشتراک کانتور
slogan_en: Constructing nested compact closures excluding each enumerated point to contradict Cantor intersection
msc_primary: '54D30'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: analyze
bloom_knowledge: procedural
dok: 3
verification_tier: L0_schema
proof_methods:
  - contradiction
  - topological
is_constructive: false
sources:
  - rudin-pma-3e#Sec2.43:p41
authors:
  - human:arsalan-dalvand
created: '2026-12-03T23:03:31Z'
updated: '2026-12-03T23:03:31Z'
rel_proves:
  - theorem-uncountability-of-perfect-sets
rel_requires:
  - theorem-uncountability-of-perfect-sets
  - cantor-intersection-theorem-compact
tags:
  - perfect-sets
  - uncountability
  - proof-by-contradiction
  - cantor-intersection
  - rudin
  - stage1-english
---

:::abstract[Proof Roadmap and Motivation]
* **Primary strategy:** Proof by contradiction combining recursive nested-neighborhood construction with [[cantor-intersection-theorem-compact]] (Rudin Theorem 2.43, p. 41).
* **Three-line roadmap:** Assume $P = \{\mathbf{x}_1, \mathbf{x}_2, \ldots\}$ is countable $\leftarrow$ inductively choose neighborhoods $V_n$ whose compact closures $\overline{V}_{n+1} \subseteq V_n$ exclude $\mathbf{x}_n$ while still meeting $P$ $\leftarrow$ set $K_n = \overline{V}_n \cap P$ and contradict the nonempty intersection of nested compact sets.
* **Motivation:** Having no isolated points guarantees room inside every neighborhood meeting $P$ to step away from $\mathbf{x}_n$ and shrink the radius so the new closed ball stays strictly inside the previous open ball.
:::

---

## 1. Interactive Formal Proof (Rudin Theorem 2.43, p. 41)

:::::proof[Nested-Neighborhood Proof of Theorem 2.43]

::::step[Step 1: Deduce P Is Infinite and Assume Countability]{uses="H1,H2" cites="neighborhoods-open-and-infinite-limit-points,strategy-reexpressing-negations-and-contradiction"}
Because $P$ is nonempty ($H1$) and every point of $P$ is a limit point of $P$ ($H2$), $P$ has limit points and therefore must be infinite ([[neighborhoods-open-and-infinite-limit-points]]). Suppose for contradiction that $P$ is countable, and denote the points of $P$ by $\mathbf{x}_1, \mathbf{x}_2, \mathbf{x}_3, \ldots$.
::::

::::step[Step 2: Choose the Initial Neighborhood]{uses="H1,H2" cites="closure-of-a-set-and-supremum-membership"}
Let $V_1$ be any neighborhood of $\mathbf{x}_1$ in $\mathbb{R}^k$. If $V_1$ consists of all $\mathbf{y} \in \mathbb{R}^k$ such that $|\mathbf{y} - \mathbf{x}_1| < r$, then the closure $\overline{V}_1$ of $V_1$ is the set of all $\mathbf{y} \in \mathbb{R}^k$ such that $|\mathbf{y} - \mathbf{x}_1| \le r$. Note that $V_1 \cap P$ is nonempty because $\mathbf{x}_1 \in V_1 \cap P$.
::::

::::step[Step 3: Construct the Recursive Sequence of Neighborhoods]{uses="H2" cites="neighborhoods-open-and-infinite-limit-points"}
Suppose $V_n$ has been constructed so that $V_n \cap P$ is nonempty. Since every point of $P$ is a limit point of $P$ ($H2$), there exists a neighborhood $V_{n+1}$ such that:

1. $\overline{V}_{n+1} \subseteq V_n$,
2. $\mathbf{x}_n \notin \overline{V}_{n+1}$, and
3. $V_{n+1} \cap P$ is nonempty.

By condition (3), $V_{n+1}$ satisfies the induction hypothesis, so the recursive construction proceeds for all $n \in \mathbb{N}$.

:::warrant[How do we explicitly choose the center and radius of the next neighborhood?]
Following Bergman's clarification of Rudin p. 41, first pick $\mathbf{y} \in V_n \cap P$ with $\mathbf{y} \neq \mathbf{x}_n$: if a witness $\mathbf{z} \in V_n \cap P$ equals $\mathbf{x}_n$, openness of $V_n$ gives a neighborhood $U \subseteq V_n$ of $\mathbf{z}$, and since $P$ is perfect, $U$ contains some $\mathbf{y} \in P$ with $\mathbf{y} \neq \mathbf{x}_n$.

Since $V_n$ is open, $N_r(\mathbf{y}) \subseteq V_n$ for some $r > 0$. Taking $V_{n+1} = N_\rho(\mathbf{y})$ with $0 < \rho < \min(r, |\mathbf{x}_n - \mathbf{y}|)$ ensures $\overline{V}_{n+1} = \{\mathbf{w} \mid |\mathbf{w} - \mathbf{y}| \le \rho\} \subseteq N_r(\mathbf{y}) \subseteq V_n$, $\mathbf{x}_n \notin \overline{V}_{n+1}$, and $\mathbf{y} \in V_{n+1} \cap P$.
:::
::::

::::step[Step 4: Form the Nested Sequence of Compact Sets]{uses="H2" cites="theorem-heine-borel,closed-subsets-of-compact-sets"}
For each $n \in \mathbb{N}$, put $K_n = \overline{V}_n \cap P$. Because $\overline{V}_n$ is closed and bounded in $\mathbb{R}^k$, $\overline{V}_n$ is compact by [[theorem-heine-borel]]. Because $P$ is closed ($H2$), $K_n = \overline{V}_n \cap P$ is compact by the Corollary to Theorem 2.35 ([[closed-subsets-of-compact-sets]]). Moreover, each $K_n$ is nonempty by condition (3), and $K_n \supseteq K_{n+1}$ by condition (1).
::::

::::step[Step 5: Derive a Contradiction with Cantor Intersection]{uses="H1,H2" cites="cantor-intersection-theorem-compact" proves="G"}
For every $n \in \mathbb{N}$, condition (2) implies $\mathbf{x}_n \notin K_{n+1}$. Because $P = \{\mathbf{x}_1, \mathbf{x}_2, \ldots\}$, no point of $P$ belongs to $\bigcap_{n=1}^\infty K_n$. Since $K_n \subseteq P$ for all $n$, this forces

$$
\bigcap_{n=1}^\infty K_n = \emptyset.
$$

This contradicts the Corollary to Theorem 2.36 ([[cantor-intersection-theorem-compact]]), since $\{K_n\}$ is a nested sequence of nonempty compact sets. Therefore $P$ cannot be countable, so $P$ is uncountable ($G$). $\blacksquare$
::::

::::step[Distractor: Omit Closures and Intersect Open Neighborhoods Directly]{distractor reason="Open balls V_n are not closed and therefore not compact; nested nonempty open sets can have an empty intersection, as with (0, 1/n)."}
Skip taking closures and set $K_n = V_n \cap P$. Because each $V_n$ is bounded and nonempty, the nested intersection $\bigcap_{n=1}^\infty (V_n \cap P)$ must be nonempty, giving a contradiction directly.
::::

:::::

---

* **Nature of proof:** Non-constructive proof by contradiction (shows that no enumeration can cover $P$, without explicitly producing a bijection with $\mathbb{R}$).
