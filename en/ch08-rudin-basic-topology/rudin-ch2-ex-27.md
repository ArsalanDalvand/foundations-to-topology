---
uid: MK-PRNCVC
kind: problem
subtype: university_proof
slug: rudin-ch2-ex-27
status: canonical
schema_version: 2.0.0
lang: en
title_fa: تمرین ۲.۲۷ رودین — نقاط چگالش زیرمجموعهٔ ناشمارای R^k و کامل بودن مجموعهٔ آن‌ها
title_en: Rudin Ex. 2.27 — Condensation Points of an Uncountable Subset of R^k
aliases: []
slogan_fa: اثبات کامل بودن مجموعهٔ نقاط چگالش P برای هر زیرمجموعهٔ ناشمارای E در R^k و حداکثر شمارا بودن P^c ∩ E از راه پایهٔ شمارا
slogan_en: For any uncountable E in R^k, the set P of condensation points is perfect and P^c ∩ E is at most countable, proved via a countable base
msc_primary: '54E35'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: analyze
bloom_knowledge: conceptual
dok: 4
sources:
  - rudin-pma-3e#Ex2.27:p45
authors:
  - human:arsalan-dalvand
created: '2026-12-04T15:20:00Z'
updated: '2026-12-04T15:20:00Z'
rel_requires:
  - neighborhoods-limit-points-and-open-closed-sets
  - open-closed-duality-and-arbitrary-unions
  - rudin-countability-bridge
  - countable-union-and-countability-of-q
  - rudin-ch2-ex-22
  - rudin-ch2-ex-23
rel_applies_theorem:
  - open-closed-duality-and-arbitrary-unions
  - countable-union-and-countability-of-q
rel_uses_technique:
  - strategy-reexpressing-negations-and-contradiction
  - strategy-proving-universal-goals
tags:
  - condensation-points
  - perfect-sets
  - countable-base
  - separability
  - euclidean-space
  - rudin-ch2
  - stage1-english
---

:::question[Exercise 2.27 — Condensation Points of Uncountable Sets in $\mathbb{R}^k$]{#problem}
Define a point $p$ in a metric space $X$ to be a *condensation point* of a set $E \subset X$ if every neighborhood of $p$ contains uncountably many points of $E$.

Suppose $E \subset \mathbb{R}^k$, $E$ is uncountable, and let $P$ be the set of all condensation points of $E$. Prove that $P$ is perfect and that at most countably many points of $E$ are not in $P$. In other words, show that $P^c \cap E$ is at most countable.

*Hint:* Let $\{V_n\}$ be a countable base of $\mathbb{R}^k$, let $W$ be the union of those $V_n$ for which $E \cap V_n$ is at most countable, and show that $P = W^c$.
:::

:::hint[Hint 1: Framing & Setup]{#tier-1 tier=1 foldable}
By [[rudin-ch2-ex-22]] and [[rudin-ch2-ex-23]], $\mathbb{R}^k$ has a countable base $\{V_n\}_{n=1}^\infty$. Following Rudin's hint, set $I = \{n \ge 1 : E \cap V_n \text{ is at most countable}\}$ and $W = \bigcup_{n \in I} V_n$. Notice immediately that $W$ is open, so $W^c$ is closed.
:::

:::hint[Hint 2: Key Idea & Tools]{#tier-2 tier=2 foldable}
Prove the set identity $P = W^c$ (equivalently $P^c = W$) by double inclusion using the defining property of a base. Then $P^c \cap E = W \cap E = \bigcup_{n \in I} (E \cap V_n)$ is a countable union of at most countable sets! Finally, to show every $p \in P$ is a limit point of $P$, take any neighborhood $V$ of $p$ and observe that $E \cap V$ is uncountable while $E \cap P^c \cap V$ is at most countable.
:::

:::hint[Hint 3: Proof Skeleton]{#tier-3 tier=3 foldable}
1. Show $P^c = W$: if $p \in W$, some $V_n \ni p$ has $E \cap V_n$ at most countable, giving a neighborhood inside $V_n$ with at most countably many points of $E$; conversely, if $p \notin P$, some $N_r(p)$ has $E \cap N_r(p)$ at most countable, and a base element $V_n$ satisfies $p \in V_n \subseteq N_r(p)$, so $p \in W$.
2. Conclude $P = W^c$ is closed, and $P^c \cap E = \bigcup_{n \in I} (E \cap V_n)$ is at most countable by [[countable-union-and-countability-of-q|Theorem 2.12]].
3. Deduce $E \cap P$ is uncountable (hence $P \ne \emptyset$), and for any $p \in P$ and neighborhood $N_r(p)$, decompose $E \cap N_r(p) = (E \cap P \cap N_r(p)) \cup (E \cap P^c \cap N_r(p))$ to prove $P \cap N_r(p)$ is uncountable, hence contains a point $q \ne p$. Thus $P$ is perfect.
:::

::::::solution[Complete Rigorous Solution]{#solution foldable}

:::::proof[Closedness of P, Countability of P^c ∩ E, and Perfectness of P]{#proof-condensation-pts}

::::step[Step 1: Countable Base and Definition of W]{#step-1 cites="rudin-ch2-ex-22,rudin-ch2-ex-23"}
By [[rudin-ch2-ex-22]], $\mathbb{R}^k$ is separable (for instance, $\mathbb{Q}^k$ is a countable dense subset). By [[rudin-ch2-ex-23]], $\mathbb{R}^k$ admits a countable base $\{V_n\}_{n=1}^\infty$ of open sets. Define the index set
$$
I = \{n \in \mathbb{N} : E \cap V_n \text{ is at most countable}\},
$$
and put
$$
W = \bigcup_{n \in I} V_n.
$$
(If $I = \emptyset$, then $W = \emptyset$.) Because each $V_n$ is open, $W$ is open in $\mathbb{R}^k$ by Theorem 2.24(a) ([[open-closed-duality-and-arbitrary-unions]]).
::::

::::step[Step 2: Proving P = W^c (Hence P Is Closed)]{#step-2 uses="step-1" cites="open-closed-duality-and-arbitrary-unions"}
We verify $P^c = W$, which is equivalent to $P = W^c$:

* **$W \subseteq P^c$:** Let $p \in W$. Then there exists $n \in I$ such that $p \in V_n$. Because $V_n$ is open, there exists $r > 0$ such that the neighborhood $N_r(p) \subseteq V_n$. Consequently,
  $$
  E \cap N_r(p) \subseteq E \cap V_n.
  $$
  Since $n \in I$, $E \cap V_n$ is at most countable, and therefore its subset $E \cap N_r(p)$ is at most countable. Thus $p$ has a neighborhood that does not contain uncountably many points of $E$, so $p \notin P$, i.e., $p \in P^c$.

* **$P^c \subseteq W$:** Let $p \in P^c$. By the negation of the definition of a condensation point, there exists $r > 0$ such that $E \cap N_r(p)$ is at most countable. Because $N_r(p)$ is open (Theorem 2.19) and $\{V_n\}_{n=1}^\infty$ is a base for $\mathbb{R}^k$, there exists $n \in \mathbb{N}$ such that
  $$
  p \in V_n \subseteq N_r(p).
  $$
  Then $E \cap V_n \subseteq E \cap N_r(p)$ is at most countable, so $n \in I$ and therefore $p \in V_n \subseteq W$.

Hence $P^c = W$, so $P = W^c$. Since $W$ is open, $P$ is **closed** by Theorem 2.23 ([[open-closed-duality-and-arbitrary-unions]]).
::::

::::step[Step 3: Showing P^c ∩ E Is at Most Countable]{#step-3 uses="step-2" cites="countable-union-and-countability-of-q,rudin-countability-bridge"}
Using $P^c = W = \bigcup_{n \in I} V_n$, we write
$$
P^c \cap E = W \cap E = \left(\bigcup_{n \in I} V_n\right) \cap E = \bigcup_{n \in I} (E \cap V_n).
$$
The index set $I \subseteq \mathbb{N}$ is at most countable, and for every $n \in I$, the set $E \cap V_n$ is at most countable by definition of $I$. By Theorem 2.12 ([[rudin-countability-bridge]], [[countable-union-and-countability-of-q]]), an at most countable union of at most countable sets is at most countable. Hence $P^c \cap E$ is at most countable.

:::warrant[Nonemptiness of P]{#warrant-p-nonempty}
Notice that $E = (P \cap E) \cup (P^c \cap E)$. Since $E$ is uncountable and $P^c \cap E$ is at most countable, $P \cap E$ must be uncountable (if $P \cap E$ were at most countable, $E$ would be the union of two at most countable sets, hence at most countable). In particular, $P \ne \emptyset$.
:::
::::

::::step[Step 4: Every Point of P Is a Limit Point of P]{#step-4 uses="step-3" cites="neighborhoods-limit-points-and-open-closed-sets,strategy-reexpressing-negations-and-contradiction"}
Let $p \in P$ be arbitrary, and let $N_r(p)$ ($r > 0$) be any neighborhood of $p$. Because $p$ is a condensation point of $E$, the set $E \cap N_r(p)$ is uncountable. Partition this intersection according to membership in $P$:
$$
E \cap N_r(p) = \bigl(E \cap P \cap N_r(p)\bigr) \cup \bigl(E \cap P^c \cap N_r(p)\bigr).
$$
By Step 3, $E \cap P^c$ is at most countable, so its subset $E \cap P^c \cap N_r(p)$ is also at most countable. If $E \cap P \cap N_r(p)$ were at most countable, then $E \cap N_r(p)$ would be the union of two at most countable sets and hence at most countable, contradicting $p \in P$.

Therefore $E \cap P \cap N_r(p)$ is uncountable, and in particular $P \cap N_r(p)$ is uncountable. Since removing the single point $p$ from an uncountable set leaves an uncountable (hence nonempty) set, there exists $q \in P \cap N_r(p)$ with $q \ne p$. Thus every $p \in P$ is a limit point of $P$. Since $P$ is also closed by Step 2, $P$ is **perfect**.
::::

:::::

::::::

:::pitfall[Common Pitfalls & Edge Cases]
1. **Thinking $P$ must be a subset of $E$:** In general, a condensation point of $E$ need *not* belong to $E$. For example, if $E = (0, 1) \subseteq \mathbb{R}^1$, then $P = [0, 1]$, and $0, 1 \in P \setminus E$. (When $E$ is closed, $P \subseteq E$, as used in [[rudin-ch2-ex-28]].)
2. **Proving $p \in P$ is a limit point of $E$ instead of $P$:** Every condensation point of $E$ is immediately a limit point of $E$, but to prove $P$ is *perfect*, you must show every $p \in P$ is a limit point of **$P$ itself**. That requires using the uncountability of $E \cap N_r(p)$ together with the countability of $E \cap P^c$ to force $P \cap N_r(p)$ to be uncountable!
3. **Forgetting the case $E$ countable:** If $E$ were countable, then $P = \emptyset$ (which is vacuously perfect) and $P^c \cap E = E$ would still be at most countable; the uncountability of $E$ is specifically what ensures $P \ne \emptyset$ and $E \cap P$ is uncountable.
:::

:::remark[Big-Picture Insight & Connections]
This result isolates the "uncountable core" of any uncountable subset $E \subseteq \mathbb{R}^k$: after discarding at most countably many points ($P^c \cap E$), every remaining point of $E$ lies inside a nonempty perfect set $P$. Since every nonempty perfect set in $\mathbb{R}^k$ has the cardinality of the continuum ([[theorem-uncountability-of-perfect-sets|Theorem 2.43]]), this immediately yields the Cantor–Bendixson decomposition in [[rudin-ch2-ex-28]] and shows that no uncountable subset of $\mathbb{R}^k$ can be "thin everywhere" locally.
:::
