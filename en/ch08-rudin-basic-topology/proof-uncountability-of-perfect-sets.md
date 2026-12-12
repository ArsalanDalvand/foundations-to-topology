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
  - silvia-companion-1999#Sec3.3.6:p114-115
  - bergman-m104-qa#bqa-44:p41
authors:
  - human:arsalan-dalvand
created: '2026-12-03T23:03:31Z'
updated: '2026-12-06T10:45:00Z'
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
* **Three-line roadmap:** Assume $P = \{\mathbf{x}_1, \mathbf{x}_2, \ldots\}$ is countable $\leftarrow$ inductively build neighborhoods $V_n$ whose compact closures $\overline{V}_{n+1} \subseteq V_n$ exclude $\mathbf{x}_n$ while still meeting $P$ $\leftarrow$ put $K_n = \overline{V}_n \cap P$ and contradict nonempty nested compact intersection.
* **Motivation:** Having no isolated points guarantees room inside every neighborhood meeting $P$ to step away from $\mathbf{x}_n$ and shrink the radius so the new closed ball stays strictly inside the previous open ball.
:::

**In plain terms:** Imagine an adversary claims to list all of $P$ as $\mathbf{x}_1, \mathbf{x}_2, \ldots$. At stage $n$, we zoom into a smaller closed ball inside $V_n$ that still hits $P$ yet leaves $\mathbf{x}_n$ outside. The intersection of all these closed balls in $P$ cannot be empty, yet it misses every $\mathbf{x}_n$.:sidenote[The closedness of $P$ works in tandem with compactness of $\overline{V}_n$: without $P$ closed, $K_n = \overline{V}_n \cap P$ might fail to be compact and could shrink to an empty intersection.]

---

:::remark[Scratchwork & Bergman Q&A: Does Excluding x_n Conflict with V_{n+1} Meeting P?]{foldable}
**Student question (Bergman M104 Q&A, `bqa-44`):** *In Theorem 2.43, doesn't $\mathbf{x}_n \notin \overline{V_{n+1}}$ for all $n$ conflict with $V_{n+1} \cap P \neq \emptyset$ when $P = \{\mathbf{x}_1, \mathbf{x}_2, \ldots\}$?*

**Behind the scenes:** The index $n$ is bound simultaneously in $\mathbf{x}_n$ and $V_{n+1}$. Condition (2) only excludes $\mathbf{x}_1$ from $\overline{V_2}$, $\mathbf{x}_2$ from $\overline{V_3}$, and so on—one listed point per stage. It never forbids $\mathbf{x}_5$ or $\mathbf{x}_{100}$ from lying inside $V_2$, so $V_{n+1} \cap P$ stays nonempty at every finite step while the infinite intersection $\bigcap_{n=1}^\infty K_n$ misses every $\mathbf{x}_n$!
:::

---

## 1. Interactive Formal Proof (Rudin Theorem 2.43, p. 41)

:::::proof[Nested-Neighborhood Proof of Theorem 2.43]

::::step[[Unpack Def] Step 1: Deduce P Is Infinite and Assume Countability]{uses="H1,H2" cites="neighborhoods-open-and-infinite-limit-points,strategy-reexpressing-negations-and-contradiction"}
Because $P$ is nonempty ($H1$) and every point of $P$ is a limit point of $P$ ($H2$), $P$ has limit points and therefore must be infinite ([[neighborhoods-open-and-infinite-limit-points]]). Suppose for contradiction that $P$ is countable, and denote the points of $P$ by $\mathbf{x}_1, \mathbf{x}_2, \mathbf{x}_3, \ldots$.
::::

::::step[[Setup] Step 2: Choose the Initial Neighborhood]{uses="H1,H2" cites="closure-of-a-set-and-supremum-membership"}
Let $V_1 = N_{r_1}(\mathbf{c}_1)$ be any neighborhood of $\mathbf{c}_1 = \mathbf{x}_1$ in $\mathbb{R}^k$ with radius $r_1 = r > 0$. Because $V_1$ consists of all $\mathbf{y} \in \mathbb{R}^k$ with $|\mathbf{y} - \mathbf{c}_1| < r_1$, its closure $\overline{V}_1$ consists of all $\mathbf{y} \in \mathbb{R}^k$ with $|\mathbf{y} - \mathbf{c}_1| \le r_1$. Note that $V_1 \cap P$ is nonempty because $\mathbf{x}_1 \in V_1 \cap P$.
::::

::::step[[Key Construction] Step 3: Construct the Recursive Sequence of Neighborhoods]{uses="H2" cites="neighborhoods-open-and-infinite-limit-points"}
Suppose $V_n$ has been constructed so that $V_n \cap P$ is nonempty. Since every point of $P$ is a limit point of $P$ ($H2$), there exists a neighborhood $V_{n+1}$ such that:

1. $\overline{V}_{n+1} \subseteq V_n$,
2. $\mathbf{x}_n \notin \overline{V}_{n+1}$, and
3. $V_{n+1} \cap P$ is nonempty.

By condition (3), $V_{n+1}$ satisfies the induction hypothesis, so the recursive construction proceeds for all $n \in \mathbb{N}$.:sidenote[Bergman M104 Q&A (bqa-44): condition (2) ties the same index $n$ to $\mathbf{x}_n$ and $\overline{V_{n+1}}$, so excluding $\mathbf{x}_n$ at step $n$ leaves infinitely many later points $\mathbf{x}_m$ ($m > n$) inside $V_{n+1} \cap P$.]

:::warrant[How do we explicitly choose the center and radius of the next neighborhood?]
Following Bergman's clarification of Rudin p. 41, first pick $\mathbf{y} \in V_n \cap P$ with $\mathbf{y} \neq \mathbf{x}_n$. If an initial witness $\mathbf{z} \in V_n \cap P$ equals $\mathbf{x}_n$, openness of $V_n$ gives a neighborhood $U \subseteq V_n$ of $\mathbf{z}$, and since $P$ is perfect, $U$ contains some $\mathbf{y} \in P$ with $\mathbf{y} \neq \mathbf{x}_n$.

Since $V_n$ is open, $N_r(\mathbf{y}) \subseteq V_n$ for some $r > 0$. Taking $V_{n+1} = N_\rho(\mathbf{y})$ with $0 < \rho < \min(r, |\mathbf{x}_n - \mathbf{y}|)$ ensures $\overline{V}_{n+1} = \{\mathbf{w} \mid |\mathbf{w} - \mathbf{y}| \le \rho\} \subseteq N_r(\mathbf{y}) \subseteq V_n$, $\mathbf{x}_n \notin \overline{V}_{n+1}$, and $\mathbf{y} \in V_{n+1} \cap P$.
:::

:::warrant[Silvia's Challenge: Explicit Radius Formula When V_n = N_{r_n}(c_n)]
Answering Silvia's challenge *"Show that you can do this"* (Theorem 3.3.63, p. 114): suppose inductively that $V_n = N_{r_n}(\mathbf{c}_n)$ and $V_n \cap P \neq \emptyset$. Because $P$ is perfect, every point of $V_n \cap P$ is a limit point of $P$, so $V_n \cap P$ is infinite (Theorem 2.20) and we may pick a point $\mathbf{y} \in V_n \cap P$ with $\mathbf{y} \neq \mathbf{x}_n$. Since $\mathbf{y} \in N_{r_n}(\mathbf{c}_n)$ and $\mathbf{y} \neq \mathbf{x}_n$, both $r_n - d(\mathbf{y}, \mathbf{c}_n) > 0$ and $d(\mathbf{y}, \mathbf{x}_n) > 0$. Set
$$
r_{n+1} = \frac{1}{2}\min\bigl(r_n - d(\mathbf{y}, \mathbf{c}_n),\ d(\mathbf{y}, \mathbf{x}_n)\bigr) > 0,
\qquad V_{n+1} = N_{r_{n+1}}(\mathbf{y}).
$$
Then for every $\mathbf{w} \in \overline{V_{n+1}}$, we have $d(\mathbf{w}, \mathbf{y}) \le r_{n+1} \le \frac{1}{2}\bigl(r_n - d(\mathbf{y}, \mathbf{c}_n)\bigr) < r_n - d(\mathbf{y}, \mathbf{c}_n)$, so the triangle inequality gives
$$
\begin{aligned}
d(\mathbf{w}, \mathbf{c}_n)
&\le d(\mathbf{w}, \mathbf{y}) + d(\mathbf{y}, \mathbf{c}_n) \\
&< \bigl(r_n - d(\mathbf{y}, \mathbf{c}_n)\bigr) + d(\mathbf{y}, \mathbf{c}_n) = r_n,
\end{aligned}
$$
proving $\overline{V_{n+1}} \subseteq V_n$ strictly. Moreover, $d(\mathbf{x}_n, \mathbf{y}) \ge 2r_{n+1} > r_{n+1}$, so $\mathbf{x}_n \notin \overline{V_{n+1}}$.
:::
::::

::::step[[Compactness Bridge] Step 4: Form the Nested Sequence of Compact Sets]{uses="H2" cites="theorem-heine-borel,closed-subsets-of-compact-sets"}
For each $n \in \mathbb{N}$, put $K_n = \overline{V}_n \cap P$. Because $\overline{V}_n$ is closed and bounded in $\mathbb{R}^k$, $\overline{V}_n$ is compact by [[theorem-heine-borel]]. Because $P$ is closed ($H2$), $K_n = \overline{V}_n \cap P$ is compact by the Corollary to Theorem 2.35 ([[closed-subsets-of-compact-sets]]). Moreover, each $K_n$ is nonempty by condition (3), and $K_n \supseteq K_{n+1}$ by condition (1).
::::

::::step[[Close Contradiction] Step 5: Derive a Contradiction with Cantor Intersection]{uses="H1,H2" cites="cantor-intersection-theorem-compact" proves="G"}
For every $n \in \mathbb{N}$, condition (2) implies $\mathbf{x}_n \notin K_{n+1}$. Because $P = \{\mathbf{x}_1, \mathbf{x}_2, \ldots\}$, no point of $P$ belongs to $\bigcap_{n=1}^\infty K_n$. Since $K_n \subseteq P$ for all $n$, this forces

$$
\bigcap_{n=1}^\infty K_n = \emptyset.
$$

This contradicts the Corollary to Theorem 2.36 ([[cantor-intersection-theorem-compact]]), since $\{K_n\}$ is a nested sequence of nonempty compact sets. Therefore $P$ cannot be countable, so $P$ is uncountable ($G$). $\blacksquare$
::::

::::step[[Distractor] Omit Closures and Intersect Open Neighborhoods Directly]{distractor reason="Open balls V_n are not closed and therefore not compact; nested nonempty open sets can have an empty intersection, as with (0, 1/n)."}
Skip taking closures and set $K_n = V_n \cap P$. Because each $V_n$ is bounded and nonempty, the nested intersection $\bigcap_{n=1}^\infty (V_n \cap P)$ must be nonempty, giving a contradiction directly.
::::

:::::

---

## 2. Numeric Neighborhood Choice Intuition on $P = [0, 1]$

Suppose an opponent tries to enumerate $P = [0, 1]$ starting with $x_1 = 0$, $x_2 = 1/2$, and so on. Watch how Silvia's radius formula steers $V_{n+1}$ inside $V_n$ while dodging $x_n$:

1. **Initial ball ($n = 1$):** Set $V_1 = (-1, 1)$ with $c_1 = 0$ and $r_1 = 1$. Then $x_1 = 0 \in V_1 \cap P$.
2. **Dodging $x_1 = 0$:** Pick $y_1 = 1/2 \in V_1 \cap P$ with $y_1 \neq x_1$. Here the margin to the boundary of $V_1$ is $r_1 - |y_1 - c_1| = 1 - 1/2 = 1/2$, and the distance to $x_1$ is $|y_1 - x_1| = 1/2$. Thus
   $$
   \begin{aligned}
   r_2 &= \frac{1}{2}\min\left(\frac{1}{2}, \frac{1}{2}\right) = \frac{1}{4}, \\
   V_2 &= \left(\frac{1}{4}, \frac{3}{4}\right).
   \end{aligned}
   $$
   Notice $\overline{V}_2 = [1/4, 3/4] \subseteq (-1, 1) = V_1$, $x_1 = 0 \notin \overline{V}_2$, and $x_2 = 1/2 \in V_2 \cap P$.
3. **Dodging $x_2 = 1/2$:** Pick $y_2 = 5/8 \in V_2 \cap P$ with $y_2 \neq 1/2$. The boundary margin is $1/4 - |5/8 - 1/2| = 1/8$, and $|y_2 - x_2| = 1/8$, yielding $r_3 = 1/16$ and $V_3 = (9/16, 11/16)$. Again $\overline{V}_3 \subseteq V_2$ strictly and $x_2 = 1/2 \notin \overline{V}_3$.:sidenote[Taking half the minimum of the boundary margin and the distance to $x_n$ guarantees a positive gap on both sides: $\overline{V}_{n+1}$ never touches the boundary of $V_n$ and never reaches $x_n$.]

* **Nature of proof:** Non-constructive proof by contradiction (shows that no enumeration can cover $P$, without explicitly producing a bijection with $\mathbb{R}$).

:::tip[30-Second Takeaway]
To prove a nonempty perfect set $P \subseteq \mathbb{R}^k$ is uncountable, assume $P = \{\mathbf{x}_n\}$ and build nested balls with $\overline{V}_{n+1} \subseteq V_n$, $\mathbf{x}_n \notin \overline{V}_{n+1}$, and $V_{n+1} \cap P \neq \emptyset$. Then $K_n = \overline{V}_n \cap P$ are nonempty compact sets whose intersection is simultaneously nonempty by Cantor's intersection theorem and empty because every $\mathbf{x}_n$ was excluded.
:::
