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
authors:
  - human:arsalan-dalvand
created: '2026-12-03T23:03:30Z'
updated: '2026-12-03T23:03:30Z'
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
Open sets and closed sets are exact mirror images under set complementation. Together with De Morgan's Law for arbitrary indexed families, this duality yields the fundamental stability rules of topology: open sets survive arbitrary unions and finite intersections, while closed sets survive arbitrary intersections and finite unions.
:::

---

## 1. De Morgan's Law and Open-Closed Duality (Rudin 2.22–2.23)

:::theorem[De Morgan Law for Indexed Families]{#de-morgan}
(Rudin Theorem 2.22, p. 33–34.) Let :hyp[$\{E_\alpha\}$ be a (finite or infinite) collection of sets $E_\alpha$ in a space $X$]{#H1}. Then :goal[the complement of the union equals the intersection of the complements]{#G1}:
$$
\left(\bigcup_\alpha E_\alpha\right)^c = \bigcap_\alpha (E_\alpha^c).
$$
:::

:::proof[Proof of Rudin Theorem 2.22]{foldable}
Let $A$ and $B$ be the left and right members of the identity. If $x \in A$, then $x \notin \bigcup_\alpha E_\alpha$, hence $x \notin E_\alpha$ for any $\alpha$, hence $x \in E_\alpha^c$ for every $\alpha$, so that $x \in \bigcap_\alpha E_\alpha^c$. Thus $A \subseteq B$.

Conversely, if $x \in B$, then $x \in E_\alpha^c$ for every $\alpha$, hence $x \notin E_\alpha$ for any $\alpha$, hence $x \notin \bigcup_\alpha E_\alpha$, so that $x \in \left(\bigcup_\alpha E_\alpha\right)^c$. Thus $B \subseteq A$. It follows that $A = B$.
:::

:::theorem[Open and Closed Complement Duality]{#statement}
(Rudin Theorem 2.23 and Corollary, p. 34.) In any metric space $X$, :goal[a set $E$ is open if and only if its complement $E^c$ is closed]{#G2}. Equivalently, a set $F$ is closed if and only if its complement $F^c$ is open.
:::

:::proof[Proof of Rudin Theorem 2.23]{foldable}
First, suppose $E^c$ is closed. Choose $x \in E$. Then $x \notin E^c$, and $x$ is not a limit point of $E^c$. Hence there exists a neighborhood $N$ of $x$ such that $E^c \cap N$ is empty, that is, $N \subseteq E$. Thus $x$ is an interior point of $E$, and $E$ is open.

Next, suppose $E$ is open. Let $x$ be a limit point of $E^c$. Then every neighborhood of $x$ contains a point of $E^c$, so that $x$ is not an interior point of $E$. Since $E$ is open, this means that $x \in E^c$. It follows that $E^c$ is closed.

The Corollary follows immediately because $(F^c)^c = F$.
:::

---

## 2. Stability Under Unions and Intersections (Rudin 2.24–2.25)

:::theorem[Unions and Intersections of Open and Closed Sets]{#theorem-2-24}
(Rudin Theorem 2.24, p. 34.) In any metric space $X$:

* **(a)** For any collection $\{G_\alpha\}$ of open sets, $\bigcup_\alpha G_\alpha$ is open.
* **(b)** For any collection $\{F_\alpha\}$ of closed sets, $\bigcap_\alpha F_\alpha$ is closed.
* **(c)** For any finite collection $G_1, \dots, G_n$ of open sets, $\bigcap_{i=1}^n G_i$ is open.
* **(d)** For any finite collection $F_1, \dots, F_n$ of closed sets, $\bigcup_{i=1}^n F_i$ is closed.
:::

:::proof[Proof of Rudin Theorem 2.24]{foldable}
Put $G = \bigcup_\alpha G_\alpha$. If $x \in G$, then $x \in G_\alpha$ for some $\alpha$. Since $x$ is an interior point of $G_\alpha$, $x$ is also an interior point of $G$, and $G$ is open. This proves (a).

By Theorem 2.22,
$$
\left(\bigcap_\alpha F_\alpha\right)^c = \bigcup_\alpha (F_\alpha^c),
$$
and each $F_\alpha^c$ is open by Theorem 2.23. Hence (a) implies that $\left(\bigcap_\alpha F_\alpha\right)^c$ is open, so that $\bigcap_\alpha F_\alpha$ is closed. This proves (b).

Next, put $H = \bigcap_{i=1}^n G_i$. For any $x \in H$, there exist neighborhoods $N_i$ of $x$, with radii $r_i$, such that $N_i \subseteq G_i$ ($i = 1, \dots, n$). Put
$$
r = \min(r_1, \dots, r_n),
$$
and let $N$ be the neighborhood of $x$ of radius $r$. Then $N \subseteq G_i$ for $i = 1, \dots, n$, so that $N \subseteq H$, and $H$ is open. This proves (c).

By taking complements, (d) follows from (c):
$$
\left(\bigcup_{i=1}^n F_i\right)^c = \bigcap_{i=1}^n (F_i^c).
$$
:::

### Why Finiteness Is Essential (Rudin 2.25)

In parts (c) and (d), finiteness cannot be dropped. Let $G_n = \left(-\frac{1}{n}, \frac{1}{n}\right)$ in $\mathbb{R}^1$ ($n = 1, 2, 3, \dots$). Each $G_n$ is open, yet
$$
G = \bigcap_{n=1}^\infty G_n = \{0\},
$$
which consists of a single point and is therefore not open in $\mathbb{R}^1$. Taking complements shows that the countable union $\bigcup_{n=1}^\infty G_n^c = \mathbb{R} \setminus \{0\}$ of closed sets is not closed.

:::remark[Bridge to General Topology]{foldable}
*Supplementary note (Bergman, Notes to p. 36):* Parts (a) and (c) of Theorem 2.24, together with the fact that $\emptyset$ and $X$ are open, are precisely the axioms used to define an abstract **topological space** $(X, \mathcal{T})$ without reference to a metric.
:::
