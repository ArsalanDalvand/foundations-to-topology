---
uid: MK-ZQY5N5
kind: proof
subtype: rigorous
slug: proof-connected-subsets-of-r
status: canonical
schema_version: 2.0.0
lang: en
title_fa: ۲.۴۷ — برهان مشخصه‌سازی زیرمجموعه‌های همبند خط حقیقی
title_en: 2.47 — Proof of Characterization of Connected Subsets of R
aliases: []
slogan_fa: اثبات دوطرفه با برش در نقطهٔ غایب برای یک سو و استفاده از سوپریمم در سوی دیگر
slogan_en: Two-way proof using a cut at a missing point and supremum membership in closure
msc_primary: '54D05'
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
  - rudin-pma-3e#Sec2.47:p43
authors:
  - human:arsalan-dalvand
created: '2026-12-03T23:03:31Z'
updated: '2026-12-03T23:03:31Z'
rel_proves:
  - theorem-connected-subsets-of-r
rel_requires:
  - theorem-connected-subsets-of-r
  - closure-of-a-set-and-supremum-membership
tags:
  - connectedness
  - intervals
  - supremum
  - proof-by-contrapositive
  - rudin
  - stage1-english
---

:::abstract[Proof Roadmap and Motivation]
* **Primary strategy:** Two-way contrapositive proof ([[strategy-proof-by-contrapositive]]) combining an explicit open-ray cut for the forward direction with [[closure-of-a-set-and-supremum-membership]] (Rudin Theorem 2.28) for the converse (Rudin Theorem 2.47, pp. 42–43).
* **Three-line roadmap:** If a point $z \in (x, y)$ is missing from $E$, slice $E$ at $z$ into separated pieces $A_z, B_z$ $\leftarrow$ conversely, if $E = A \cup B$ is a separation with $x \in A$, $y \in B$, $x < y$, take $z = \sup(A \cap [x, y])$ $\leftarrow$ apply Theorem 2.28 to find a missing point ($z$ itself if $z \notin A$, or a nearby $z_1 > z$ if $z \in A$).
* **Motivation:** The supremum $z = \sup(A \cap [x, y])$ pins down the exact boundary where $A$ ends inside $[x, y]$; separatedness forces a gap right at $z$ or immediately to its right.
:::

---

## 1. Interactive Formal Proof (Rudin Theorem 2.47, pp. 42–43)

:::::proof[Two-Way Characterization Proof of Theorem 2.47]

::::step[Step 1: Forward Direction via Contrapositive Cut]{uses="H1" cites="separated-sets-and-connectedness,strategy-proof-by-contrapositive"}
Assume $E \subseteq \mathbb{R}^1$ ($H1$) fails the betweenness property: there exist $x \in E$, $y \in E$, and some $z \in (x, y)$ such that $z \notin E$. Put

$$
A_z = E \cap (-\infty, z), \qquad B_z = E \cap (z, \infty).
$$

Since $z \notin E$, we have $E = A_z \cup B_z$. Because $x \in A_z$ and $y \in B_z$, both $A_z$ and $B_z$ are nonempty. Since $A_z \subseteq (-\infty, z)$ and $B_z \subseteq (z, \infty)$, we have $\overline{A}_z \subseteq (-\infty, z]$ (disjoint from $B_z$) and $\overline{B}_z \subseteq [z, \infty)$ (disjoint from $A_z$). Thus $A_z$ and $B_z$ are separated, so $E$ is not connected.
::::

::::step[Step 2: Converse Setup from a Separation]{uses="H1" cites="separated-sets-and-connectedness,real-field-existence-theorem"}
Conversely, suppose $E \subseteq \mathbb{R}^1$ ($H1$) is not connected. Then there exist nonempty separated sets $A$ and $B$ such that $E = A \cup B$. Pick $x \in A$ and $y \in B$; since $A \cap B = \emptyset$, $x \neq y$, and we may assume without loss of generality (relabeling $A$ and $B$ if needed) that $x < y$. Define

$$
z = \sup\bigl(A \cap [x, y]\bigr).
$$

Because $x \in A \cap [x, y]$ and $y$ is an upper bound of $A \cap [x, y]$, the supremum $z$ exists in $\mathbb{R}$ by [[real-field-existence-theorem]] and satisfies $x \le z \le y$.
::::

::::step[Step 3: Locate the Supremum Using Theorem 2.28]{uses="H1" cites="closure-of-a-set-and-supremum-membership"}
By Rudin Theorem 2.28 ([[closure-of-a-set-and-supremum-membership]]), $z \in \overline{A \cap [x, y]} \subseteq \overline{A}$. Because $A$ and $B$ are separated, $\overline{A} \cap B = \emptyset$, so $z \notin B$. Since $y \in B$, we have $z \neq y$, and therefore

$$
x \le z < y.
$$

:::warrant[Why does z lie in the closure of A?]
Since $A \cap [x, y]$ is a nonempty bounded-above subset of $\mathbb{R}^1$, Theorem 2.28 guarantees that its supremum $z$ belongs to $\overline{A \cap [x, y]}$. Because $A \cap [x, y] \subseteq A$, every limit point of $A \cap [x, y]$ is also a limit point of $A$, so $\overline{A \cap [x, y]} \subseteq \overline{A}$.
:::
::::

::::step[Step 4: Split into Cases on Membership of z in A and Conclude]{uses="H1" cites="strategy-disjunction-and-proof-by-cases" proves="G"}
We now check the two exhaustive cases for $z$:

* **Case 1 ($z \notin A$):** Since $x \in A$, we have $z \neq x$, so $x < z < y$. Because $z \notin A$ and $z \notin B$, we have $z \notin A \cup B = E$, violating the betweenness property.
* **Case 2 ($z \in A$):** Because $A$ and $B$ are separated, $A \cap \overline{B} = \emptyset$, so $z \notin \overline{B}$. Hence $z$ has a neighborhood disjoint from $B$, so there exists $z_1$ such that $z < z_1 < y$ and $z_1 \notin B$. Moreover, $z_1 \notin A$, because $z_1 \in (z, y) \subseteq [x, y]$ is strictly greater than $z = \sup(A \cap [x, y])$. Thus $x < z_1 < y$ and $z_1 \notin A \cup B = E$, again violating the betweenness property.

In both cases the contrapositive holds, completing the equivalence ($G$). $\blacksquare$
::::

::::step[Distractor: Claim z Always Lies Outside E Directly]{distractor reason="When A is closed in [x, y] (for instance A = [0, 1] and B = (2, 3]), the supremum z = 1 belongs to A and therefore to E, so one must pass to a nearby point z_1 > z using z not in closure(B)."}
Since $z = \sup(A \cap [x, y])$ lies at the boundary between $A$ and $B$, $z$ cannot belong to either $A$ or $B$, so $z \notin E$ immediately without checking whether $z \in A$.
::::

:::::

---

* **Nature of proof:** Contrapositive proof using the least-upper-bound property of $\mathbb{R}$ (non-constructive in extracting $z = \sup(A \cap [x, y])$).
