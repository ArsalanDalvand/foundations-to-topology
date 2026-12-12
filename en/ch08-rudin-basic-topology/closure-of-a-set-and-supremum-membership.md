---
uid: MK-XGXBFB
kind: assertion
subtype: theorem
slug: closure-of-a-set-and-supremum-membership
status: canonical
schema_version: 2.0.0
lang: en
title_fa: ۲.۲۶–۲.۲۸ — بستار مجموعه و عضویت سوپریمم در بستار
title_en: 2.26–2.28 — Closure of a Set and Supremum Membership
aliases: []
slogan_fa: بستار هر مجموعه کوچک‌ترین مجموعهٔ بستهٔ دربرگیرندهٔ آن است و سوپریمم مجموعهٔ کراندار از بالا در بستار آن قرار دارد
slogan_en: The closure is the smallest closed superset and the supremum of a bounded-above set in R lies in its closure
msc_primary: '54E35'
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
  - rudin-pma-3e#Sec2.26-2.28:p35
  - tao-analysis1-2023#Sec9.1:p185-187
  - su-real-analysis-lectures#Lec10
  - silvia-companion-1999#Def3.3.15:p90-93
  - steen-seebach-topology#PartI:p6-7
  - bergman-m104-qa#bqa-37,38:p35
authors:
  - human:arsalan-dalvand
created: '2026-12-03T23:03:30Z'
updated: '2026-12-06T12:00:00Z'
rel_requires:
  - open-closed-duality-and-arbitrary-unions
  - ordered-set-and-least-upper-bound-property
tags:
  - closure
  - limit-point
  - supremum
  - closed-set
  - rudin
  - stage1-english
---

:::abstract[Core Message and Intuition]
Adjoining all limit points $E'$ to $E$ produces the closure $\overline{E} = E \cup E'$. One pass already finishes the job: $\overline{E}$ is closed and is the smallest closed set containing $E$. In $\mathbb{R}$, this links order completeness directly to topology: the supremum of any nonempty bounded-above set lies in its closure, and therefore inside the set whenever the set is closed.
:::

---

## 1. Motivation, Game Semantics, and Closure Definition (Rudin 2.26–2.27)

Suppose $E$ fails to be closed because it drops a few limit points along its edge. If we glue $E'$ onto $E$ to form $\overline{E}$, could $\overline{E}$ sprout *brand-new* limit points that still escape? Theorem 2.27 guarantees that one pass closes $E$ forever.

**In plain terms:** The closure $\overline{E}$ seals every leak in $E$ by adding all points reachable arbitrarily closely from $E$. Adding those edge points creates no further leaks, and in $\mathbb{R}$ the least upper bound $\sup E$ is always one of those reachable points.:sidenote[Bergman Q&A (bqa-37): E need not lie in E' because isolated points belong to E minus E', whereas limit points may lie outside E; closure merges both.]

* **Game Semantics (Closure Point $p \in \overline{E}$):** The **Adversary** ($\forall$) picks any radius $r > 0$. The **Prover** ($\exists$) only needs *some* $q \in E$ with $d(p, q) < r$—unlike limit points, $q = p$ is allowed if $p \in E$!

:::definition[Closure of a Set]{#definition}
(Rudin 2.26, p. 35.) If $X$ is a metric space, $E \subseteq X$, and $E'$ denotes the set of all limit points of $E$ in $X$, then the :cloze[closure]{hint="union of E and its limit points"} of $E$ is
$$
\overline{E} = E \cup E'.
$$
:::

:::theorem[Characterization of the Closure]{#statement}
(Rudin Theorem 2.27, p. 35.) If :hyp[$X$ is a metric space and $E \subseteq X$]{#H1}, then:

* **(a)** :goal[$\overline{E}$ is closed]{#G1};
* **(b)** :goal[$E = \overline{E}$ if and only if $E$ is closed]{#G2};
* **(c)** :goal[$\overline{E} \subseteq F$ for every closed set $F \subseteq X$ such that $E \subseteq F$]{#G3}.

By (a) and (c), $\overline{E}$ is the **smallest closed subset of $X$ containing $E$**.
:::

:::proof[Proof of Rudin Theorem 2.27]{foldable}
**(a)** Let $p \in X$ satisfy $p \notin \overline{E}$. Then $p \notin E$ and $p \notin E'$, so $p$ has a neighborhood $N$ disjoint from $E$. Because $N$ is open (Theorem 2.19), every $q \in N$ has a neighborhood $M \subseteq N$ disjoint from $E$, so $q \notin E'$ either. Hence $N \cap \overline{E} = \emptyset$, making $(\overline{E})^c$ open and $\overline{E}$ closed (Theorem 2.23).

**(b)** If $E = \overline{E}$, (a) makes $E$ closed. Conversely, if $E$ is closed, $E' \subseteq E$ by Definitions 2.18(d) and 2.26, so $\overline{E} = E$.

**(c)** If $F$ is closed and $E \subseteq F$, every limit point of $E$ is a limit point of $F$, so $E' \subseteq F' \subseteq F$. Hence $\overline{E} = E \cup E' \subseteq F$.
:::

:::remark[Bergman Errata on Part (a) (bqa-38)]{foldable}
*Supplementary erratum (Bergman Q&A bqa-38, Errata to p. 35):* Rudin's printed proof jumps straight from "$p$ has a neighborhood $N$ disjoint from $E$" to "$(\overline{E})^c$ is open." As repaired above via Theorem 2.19 (or by halving the radius to $N_{r/2}(p)$), one must explicitly verify $N \cap E' = \emptyset$ so that $N \subseteq (\overline{E})^c$.:sidenote[Bergman Q&A (bqa-38): Rudin omitted the one-line check that an open neighborhood disjoint from E cannot contain any limit point of E.]
:::

---

## 2. Interior, Exterior, and Boundary $\partial A$ (Silvia Def. 3.3.15 & Steen–Seebach Part I)

Given any subset $A \subseteq X$, Silvia (Definition 3.3.15, pp. 90–93) and Steen–Seebach (Part I, pp. 6–7) partition the entire space $X$ into three disjoint regions around $A$:

$$
X = A^\circ \sqcup \partial A \sqcup \mathrm{Ext}(A).
$$

| Region | Notation & Formula | Plain-Language Meaning | Key Property (Silvia Thm. 3.3.18 & Steen–Seebach) |
| :--- | :--- | :--- | :--- |
| **Interior** | $A^\circ = \mathrm{Int}(A)$ | Points with a ball strictly inside $A$ | Largest open subset inside $A$ |
| **Exterior** | $\mathrm{Ext}(A) = (A^c)^\circ = (\overline{A})^c$ | Points with a ball strictly outside $A$ | Open complement of the closure $\overline{A}$ |
| **Boundary** | $\partial A = \overline{A} \setminus A^\circ = \overline{A} \cap \overline{X \setminus A}$ | Points whose every ball hits both $A$ and $A^c$ | Always closed; $A$ is closed iff $\partial A \subseteq A$, open iff $A \cap \partial A = \emptyset$ |

Notice Steen–Seebach's sharp diagnostic (Part I, pp. 6–7): $A$ is **clopen** if and only if $\partial A = \emptyset$, and while $\partial(\partial A) \subseteq \partial A$ always holds, equality can fail (for example, $\partial \mathbb{Q} = \mathbb{R}$ whereas $\partial(\partial \mathbb{Q}) = \partial \mathbb{R} = \emptyset$!).:sidenote[Silvia (Def. 3.3.15, Remark 3.3.16) and Steen–Seebach (Part I, pp. 6–7) express boundary identically as A-bar minus Int(A), or A-bar intersect (X minus A)-bar.]

---

## 3. Supremum Membership in the Closure (Rudin 2.28)

:::theorem[Supremum Lies in the Closure]{#theorem-2-28}
(Rudin Theorem 2.28, p. 35.) Let :hyp[$E$ be a nonempty set of real numbers which is bounded above]{#H2}, and let $y = \sup E$. Then :goal[$y \in \overline{E}$, and hence $y \in E$ if $E$ is closed]{#G4}.
:::

:::proof[Proof of Rudin Theorem 2.28]{foldable}
If $y \in E$, then $y \in \overline{E}$ immediately. Assume $y \notin E$. For every $h > 0$, some $x \in E$ satisfies $y - h < x < y$, otherwise $y - h$ would bound $E$ above, contradicting $y = \sup E$. Thus every neighborhood of $y$ contains $x \in E$ with $x \neq y$, so $y \in E' \subseteq \overline{E}$. If $E$ is closed, $\overline{E} = E$ by Theorem 2.27(b), so $y \in E$.
:::

Compare this with [[pitfall-supremum-vs-maximum]]: $(a, b)$ has supremum $b \notin (a, b)$, yet $b \in \overline{(a, b)} = [a, b]$. When $E \subseteq \mathbb{R}$ is closed, nonempty, and bounded above, $\sup E$ is guaranteed to be a genuine **maximum** of $E$.:sidenote[Tao (2023, §9.1, pp. 185–187) connects closure directly to adherent points and shows that for any closed bounded-above subset of R, sup E is a maximum.]

---

## 4. Triad of Examples, Stress-Test, and Converse Check

| Role | Set $E \subseteq \mathbb{R}$ | $\overline{E}$, $E^\circ$, $\partial E$ | Lesson |
| :--- | :--- | :--- | :--- |
| **Standard** | $E = (0, 1)$ | $\overline{E} = [0, 1]$, $E^\circ = (0, 1)$, $\partial E = \{0, 1\}$ | $\sup E = 1 \in \overline{E} \setminus E$ |
| **Boundary** | $E = \{1, 2, 3\}$ | $\overline{E} = E$, $E^\circ = \emptyset$, $\partial E = E$ | Isolated points lie in $\overline{E}$ despite $E' = \emptyset$ |
| **Near-Miss** | $E = \mathbb{Q} \cap (0, 1)$ | $\overline{E} = [0, 1]$, $E^\circ = \emptyset$, $\partial E = [0, 1]$ | $\sup E = 1$ even though $E$ has empty interior |

| Modification | Does the Conclusion Survive? | Reason |
| :--- | :--- | :--- |
| Replace $\sup E$ in $\mathbb{R}$ by $\sup E$ in $\mathbb{Q}$ | Fails | $E = \{q \in \mathbb{Q} : q^2 < 2\}$ has no supremum in $\mathbb{Q}$ |
| Omit $E \neq \emptyset$ in Theorem 2.28 | Fails | $\emptyset$ has no supremum in $\mathbb{R}$ |
| Take $E$ closed and bounded in $X = \mathbb{R}$ | Survives | Both $\sup E$ and $\inf E$ belong to $E$ |

* **Is the converse true?** Theorem 2.27(b) already states an exact equivalence ($E = \overline{E} \iff E$ is closed). For Theorem 2.28, if $y \in \overline{E}$, must $y = \sup E$? **No** (take $y = 1/2 \in \overline{(0, 1)}$). However, if $y \in \overline{E}$ and $y$ is an *upper bound* of $E$, then $y = \sup E$!

:::tip[Exercises Solvable Up to This Point]
Having finished open/closed duality, limit points, interior, and closure (`Sec 2.18–2.28`), you can now complete Exercises 5–9: [[rudin-ch2-ex-05]], [[rudin-ch2-ex-06]], [[rudin-ch2-ex-07]], [[rudin-ch2-ex-08]], and [[rudin-ch2-ex-09]].
:::

:::tip[30-Second Takeaway]
The closure $\overline{E} = E \cup E'$ is the smallest closed superset of $E$, partitioning $X$ cleanly alongside interior $A^\circ$ and boundary $\partial A = \overline{A} \setminus A^\circ$. In $\mathbb{R}$, $\sup E$ always belongs to $\overline{E}$—and therefore lies inside $E$ itself whenever $E$ is closed.
:::
