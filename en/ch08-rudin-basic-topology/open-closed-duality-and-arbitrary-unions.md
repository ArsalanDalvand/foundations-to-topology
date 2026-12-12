---
uid: MK-MH6994
kind: assertion
subtype: theorem
slug: open-closed-duality-and-arbitrary-unions
status: canonical
schema_version: 2.0.0
lang: en
title_fa: ۲.۲۲–۲.۲۵ — دوگانی باز و بسته و پایداری تحت اجتماع و اشتراک
title_en: 2.22–2.25 — Open-Closed Duality and Arbitrary Unions / Finite Intersections
aliases: []
slogan_fa: مجموعه باز است اگر و تنها اگر متمم آن بسته باشد؛ اجتماع دلخواه بازها و اشتراک متناهی بازها باز است
slogan_en: A set is open iff its complement is closed; arbitrary unions and finite intersections of open sets are open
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
  - rudin-pma-3e#Sec2.22-2.25:p33-35
  - cummings-real-analysis#Sec5.1-5.2:p139-144
  - su-real-analysis-lectures#Lec10
  - silvia-companion-1999#Sec3.3.1:p87-93
  - bergman-m104-qa#bqa-35,36:p34
authors:
  - human:arsalan-dalvand
created: '2026-12-03T23:03:30Z'
updated: '2026-12-06T12:00:00Z'
rel_requires:
  - neighborhoods-open-and-infinite-limit-points
tags:
  - de-morgan-laws
  - open-set
  - closed-set
  - topology-axioms
  - rudin
  - stage1-english
---

:::abstract[Core Message and Intuition]
Open sets and closed sets are mirror images under set complementation. Paired with De Morgan's Law for arbitrary indexed families, this duality yields the core stability laws of topology: open sets survive arbitrary unions and finite intersections, while closed sets survive arbitrary intersections and finite unions.
:::

---

## 1. Motivation, Type-Checking, and Game Semantics

Can you take a union of infinitely many open sets and keep it open? What about intersecting infinitely many open balls? Answering these questions forces us to keep three set-theoretic levels strictly separate.

**In plain terms:** Complementing flips "every point has an inner ball" into "no outside point is approached arbitrarily closely," which turns unions into intersections. Because taking a single union needs only *one* witness ball, arbitrary unions stay open, whereas intersecting infinitely many shrinking balls can squeeze the radius down to zero.:sidenote[Cummings (2019, §5.1–5.2, pp. 139–144) calls complement duality and union/intersection closure the structural bridge from metric geometry to point-set topology.]

### Type-Checking Card (Do Not Mix Levels!)

| Object | Type | Where It Lives | Typical Operations |
| :--- | :--- | :--- | :--- |
| **Point** $x$ | Element | $x \in X$ | Checked for $x \in E$ or $N_r(x) \subseteq E$ |
| **Set** $E$ | Subset of $X$ | $E \in \mathcal{P}(X)$ | Complement $E^c$, open/closed status |
| **Family** $\mathcal{G} = \{G_\alpha\}$ | Collection of subsets | $\mathcal{G} \subseteq \mathcal{P}(X)$ | $\bigcup_\alpha G_\alpha$ and $\bigcap_\alpha G_\alpha$ return a **set** in $\mathcal{P}(X)$ |

* **Game Semantics (Union vs. Intersection):** For $x \in \bigcup_\alpha G_\alpha$, the **Prover** ($\exists$) only needs *one* index $\alpha_0$ with $x \in G_{\alpha_0}$ and keeps its ball $N_{r_{\alpha_0}}(x)$. For $x \in \bigcap_{i=1}^n G_i$, the **Adversary** ($\forall$) checks *all* $n$ sets, so the Prover takes $r = \min(r_1, \dots, r_n) > 0$—a trick that collapses when $n \to \infty$!

---

## 2. De Morgan's Law and Open-Closed Duality (Rudin 2.22–2.23)

:::theorem[De Morgan Law for Indexed Families]{#de-morgan}
(Rudin Theorem 2.22, p. 33–34.) Let :hyp[$\{E_\alpha\}$ be a (finite or infinite) collection of sets $E_\alpha$ in a space $X$]{#H1}. Then :goal[the complement of the union equals the intersection of the complements]{#G1}:
$$
\left(\bigcup_\alpha E_\alpha\right)^c = \bigcap_\alpha (E_\alpha^c).
$$
:::

:::proof[Proof of Rudin Theorem 2.22]{foldable}
Let $A$ and $B$ be the left and right sides. If $x \in A$, then $x \notin \bigcup_\alpha E_\alpha$, so $x \notin E_\alpha$ for every $\alpha$, hence $x \in E_\alpha^c$ for every $\alpha$, giving $x \in B$. Conversely, if $x \in B$, then $x \in E_\alpha^c$ for every $\alpha$, so $x \notin E_\alpha$ for any $\alpha$, hence $x \in A$. Thus $A = B$.
:::

:::theorem[Open and Closed Complement Duality]{#statement}
(Rudin Theorem 2.23 and Corollary, p. 34.) In any metric space $X$, :goal[a set $E$ is open if and only if its complement $E^c$ is closed]{#G2}. Equivalently, $F$ is closed if and only if $F^c$ is open.
:::

:::proof[Proof of Rudin Theorem 2.23]{foldable}
First, suppose $E^c$ is closed. Pick $x \in E$. Then $x \notin E^c$ and $x$ is not a limit point of $E^c$, so some neighborhood $N$ of $x$ satisfies $E^c \cap N = \emptyset$, i.e., $N \subseteq E$. Hence $x$ is an interior point of $E$, so $E$ is open.

Conversely, suppose $E$ is open and let $x$ be a limit point of $E^c$. Every neighborhood of $x$ meets $E^c$, so $x$ cannot be an interior point of $E$. Because $E$ is open, $x \notin E$, hence $x \in E^c$. Thus $E^c$ is closed. The Corollary follows from $(F^c)^c = F$.
:::

* **Nontrivial clopen sets (Bergman bqa-35):** $X$ and $\emptyset$ are not the only clopen sets in general. Whenever $X$ is disconnected, nontrivial clopen subsets appear—for instance, $[0, 1]$ in $X = [0, 1] \cup [2, 3]$, $(0, +\infty)$ in $\mathbb{R} \setminus \{0\}$, and $\{q \in \mathbb{Q} : q < \sqrt{2}\}$ in $\mathbb{Q}$.:sidenote[Bergman Q&A (bqa-35): only connected spaces forbid nontrivial clopen sets; disconnected subspaces like Q or R without zero abound in clopen subsets.]

* **Connection to closure (Silvia Excursion 3.3.19):** Theorem 2.23 (Silvia Theorem 3.3.13(3)) turns closedness tests into openness tests on complements. In Silvia Excursion 3.3.19, proving $\overline{A}$ is closed proceeds by showing $(\overline{A})^c$ is open using Theorem 2.23 and openness of balls (see [[closure-of-a-set-and-supremum-membership]]).:sidenote[Silvia (Excursion 3.3.19, pp. 92–94) uses open-closed duality directly to prove that every closure A-bar is closed and minimal.]

---

## 3. Stability Under Unions and Intersections (Rudin 2.24–2.25)

:::theorem[Unions and Intersections of Open and Closed Sets]{#theorem-2-24}
(Rudin Theorem 2.24, p. 34.) In any metric space $X$:

* **(a)** For any collection $\{G_\alpha\}$ of open sets, $\bigcup_\alpha G_\alpha$ is open.
* **(b)** For any collection $\{F_\alpha\}$ of closed sets, $\bigcap_\alpha F_\alpha$ is closed.
* **(c)** For any finite collection $G_1, \dots, G_n$ of open sets, $\bigcap_{i=1}^n G_i$ is open.
* **(d)** For any finite collection $F_1, \dots, F_n$ of closed sets, $\bigcup_{i=1}^n F_i$ is closed.
:::

:::proof[Proof of Rudin Theorem 2.24]{foldable}
Set $G = \bigcup_\alpha G_\alpha$. If $x \in G$, then $x \in G_\alpha$ for some $\alpha$. Since $x$ is an interior point of $G_\alpha$, it is also an interior point of $G$, proving (a).

By Theorem 2.22, $\bigl(\bigcap_\alpha F_\alpha\bigr)^c = \bigcup_\alpha (F_\alpha^c)$. Each $F_\alpha^c$ is open by Theorem 2.23, so (a) makes the complement open, and Theorem 2.23 makes $\bigcap_\alpha F_\alpha$ closed, proving (b).

Put $H = \bigcap_{i=1}^n G_i$. For any $x \in H$, choose neighborhoods $N_i$ of $x$ with radii $r_i$ such that $N_i \subseteq G_i$ ($1 \le i \le n$). Setting $r = \min(r_1, \dots, r_n) > 0$ gives $N_r(x) \subseteq G_i$ for all $i$, so $N_r(x) \subseteq H$ and (c) holds. Taking complements yields (d) from (c).
:::

* **Adding finitely many points (Bergman bqa-36):** Why does adding finitely many arbitrary points to a closed set $F$ keep $F \cup \{p_1, \dots, p_n\}$ closed? Every singleton $\{p_i\}$ is closed (having no limit points), so Theorem 2.24(d) covers the finite union—and finitely many isolated points cannot create new limit points.:sidenote[Bergman Q&A (bqa-36): adding finitely many points outside a closed set cannot create new limit points; adding infinitely many (like 1/n) can!]

### Finite vs. Infinite Intersections and Unions (Rudin 2.25 & Silvia Ex. 3.3.9)

| Operation | Finite Family Example | Infinite Family Counterexample | Outcome |
| :--- | :--- | :--- | :--- |
| **Intersection of open sets** | $\bigcap_{i=1}^n \bigl(-\frac{1}{i}, \frac{1}{i}\bigr) = \bigl(-\frac{1}{n}, \frac{1}{n}\bigr)$ | $\bigcap_{n=1}^\infty \bigl(-\frac{1}{n}, \frac{1}{n}\bigr) = \{0\}$ (Rudin 2.25) | Finite is open; infinite drops to closed $\{0\}$ |
| **Union of closed sets** | $\bigcup_{i=1}^n [i, i + \frac{1}{2}]$ | $\bigcup_{n=1}^\infty \bigl[-\frac{3n+2}{n}, \frac{2n^2-n}{n^2}\bigr] = (-3, 2)$ (Silvia Ex. 3.3.9) | Finite is closed; infinite opens to $(-3, 2)$ |
| **Union of open / Intersection of closed** | Both preserve openness / closedness | Both preserve openness / closedness | Arbitrary index sets work! |

---

## 4. Stress-Test, Converse Check, and General Topology Bridge

| Modification | Does Stability Survive? | Reason |
| :--- | :--- | :--- |
| Empty union $\bigcup \emptyset$ / empty intersection $\bigcap \emptyset$ | Survives | $\emptyset$ and $X$ are both open and closed |
| Countable intersection of nested open sets $G_1 \supseteq G_2 \supseteq \cdots$ | Fails | Radii can shrink to $0$ (Rudin 2.25: $\bigcap (-1/n, 1/n) = \{0\}$) |
| Countable union of closed sets | Fails | Can yield open sets like $(-3, 2)$ or $(0, 1)$, or mixed sets like $\mathbb{Q}$ |

* **Is the converse true?** If $F$ is closed, $F^c$ is always open (Theorem 2.23 is an exact equivalence). Conversely, if a set $S$ is open, must it be a union of finitely many open balls, or if $H = \bigcap_{n=1}^\infty G_n$ is open, must $G_n$ stabilize? **No:** in $\mathbb{R}$, $\bigcap_{n=1}^\infty (-1 - 1/n, 1 + 1/n) = [-1, 1]$ is closed, whereas $\bigcap_{n=1}^\infty (-1/n, 2)$ happens to equal $[0, 2)$ (neither open nor closed), and $\bigcap_{n=1}^\infty (-1 - 1/n, 1) = (-1, 1)$ stays open without stabilizing!

:::remark[Bridge to General Topology]{foldable}
*Supplementary note (Bergman, Notes to p. 36):* Parts (a) and (c) of Theorem 2.24, together with the openness of $\emptyset$ and $X$, are precisely the axioms defining an abstract **topological space** $(X, \mathcal{T})$ without a metric.
:::

:::tip[30-Second Takeaway]
Open and closed sets are dual under complements ($E$ open $\iff E^c$ closed). Open sets stay open under **arbitrary** unions and **finite** intersections, while closed sets stay closed under **arbitrary** intersections and **finite** unions—because taking $\min(r_1, \dots, r_n)$ requires finitely many radii, whereas $\bigcap_{n=1}^\infty (-1/n, 1/n) = \{0\}$ squeezes the radius to zero.
:::
