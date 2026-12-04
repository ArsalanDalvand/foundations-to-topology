---
uid: MK-9P13VQ
kind: assertion
subtype: theorem
slug: closed-subsets-of-compact-sets
status: canonical
schema_version: 2.0.0
lang: en
title_fa: ۲.۳۵ — فشرده بودن زیرمجموعه‌های بسته از مجموعهٔ فشرده
title_en: 2.35 — Closed Subsets of Compact Sets Are Compact (Theorem 2.35)
aliases:
  - Rudin Theorem 2.35
  - Corollary to Rudin Theorem 2.35
slogan_fa: هر زیرمجموعهٔ بسته از یک مجموعهٔ فشرده خود فشرده است و اشتراک بسته و فشرده نیز فشرده است
slogan_en: Every closed subset of a compact set is compact, and the intersection of a closed set with a compact set is compact.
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
  - rudin-pma-3e#Sec2.35:p37-38
authors:
  - human:arsalan-dalvand
created: '2026-12-03T23:03:31Z'
updated: '2026-12-03T23:03:31Z'
rel_requires:
  - theorem-compact-sets-are-closed
  - open-closed-duality-and-arbitrary-unions
tags:
  - compactness
  - closed-sets
  - hereditary-property
  - rudin
  - stage1-english
---

:::abstract[Core Message and Intuition]
Compactness is inherited by every closed subset: any open cover of a closed subset $F \subseteq K$ can be upgraded to an open cover of the entire compact set $K$ simply by adjoining the single open set $F^c$. Combined with Theorem 2.34, this immediately shows that intersecting any closed set with a compact set always yields a compact set.
:::

---

## 1. Formal Statement (Rudin Theorem 2.35)

:::theorem[Closed Subsets of Compact Sets Are Compact]{#statement}
Suppose :hyp[$X$ is a metric space and $F \subseteq K \subseteq X$]{#H1}, :hyp[$F$ is closed relative to $X$]{#H2}, and :hyp[$K$ is compact]{#H3}. Then :goal[$F$ is compact]{#G} (Rudin Theorem 2.35, p. 37).
:::

---

## 2. Formal Proof of Theorem 2.35

:::::proof[Verbatim Proof of Rudin Theorem 2.35]{foldable}

::::step[Step 1: Extend an Open Cover of F to an Open Cover of K]{uses="H1,H2" cites="open-closed-duality-and-arbitrary-unions"}
Let $\{V_\alpha\}$ be an open cover of $F$ in $X$. Since $F$ is closed relative to $X$ ($H2$), its complement $F^c$ is open in $X$ by Theorem 2.23 ([[open-closed-duality-and-arbitrary-unions]]).

Adjoining $F^c$ to $\{V_\alpha\}$ produces a collection $\Omega = \{V_\alpha\} \cup \{F^c\}$ of open subsets of $X$. Because $F \cup F^c = X \supseteq K$, $\Omega$ is an open cover of $K$.
::::

::::step[Step 2: Extract a Finite Subcover of K]{uses="H1,H3" cites="open-covers-and-compact-sets"}
Since $K$ is compact ($H3$), there is a finite subcollection $\Phi$ of $\Omega$ which covers $K$. Because $F \subseteq K$ ($H1$), $\Phi$ also covers $F$.
::::

::::step[Step 3: Discard the Complement If Present]{uses="H1,H2,H3" proves="G"}
If $F^c$ is a member of $\Phi$, we may remove $F^c$ from $\Phi$ and still retain an open cover of $F$, because $F \cap F^c = \emptyset$ (no point of $F$ was covered by $F^c$).

Thus a finite subcollection of $\{V_\alpha\}$ covers $F$. Hence $F$ is compact, proving ($G$). $\blacksquare$
::::

:::::

---

## 3. Corollary: Intersection of Closed and Compact Sets (Rudin p. 38)

:::corollary[Intersection of a Closed Set and a Compact Set]{#cor-closed-cap-compact}
If $F$ is closed and $K$ is compact in a metric space $X$, then $F \cap K$ is compact (Rudin Corollary to Theorem 2.35, p. 38).
:::

:::::proof[Verbatim Proof of the Corollary]{foldable}

::::step[Step 1: Show the Intersection Is a Closed Subset of K]{cites="theorem-compact-sets-are-closed,open-closed-duality-and-arbitrary-unions"}
By Theorem 2.34 ([[theorem-compact-sets-are-closed]]), $K$ is closed. By Theorem 2.24(b) ([[open-closed-duality-and-arbitrary-unions]]), the intersection $F \cap K$ of two closed sets is closed.

Since $F \cap K \subseteq K$ and $K$ is compact, Theorem 2.35 shows that $F \cap K$ is compact. $\blacksquare$
::::

:::::
