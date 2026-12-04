---
uid: MK-QJ9DRE
kind: assertion
subtype: theorem
slug: intrinsic-nature-of-compactness
status: canonical
schema_version: 2.0.0
lang: en
title_fa: ۲.۳۳ — ذاتی بودن خاصیت فشردگی نسبت به فضای دربرگیرنده
title_en: 2.33 — Intrinsic Nature of Compactness (Theorem 2.33)
aliases:
  - Rudin Theorem 2.33
  - Compactness Is Intrinsic
slogan_fa: فشردگی یک زیرمجموعه به فضای دربرگیرنده وابسته نیست و در زیرفضا و فضای کل هم‌ارز است
slogan_en: Compactness of a subset does not depend on the ambient metric space in which it is embedded.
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
  - rudin-pma-3e#Sec2.33:p37
authors:
  - human:arsalan-dalvand
created: '2026-12-03T23:03:30Z'
updated: '2026-12-03T23:03:30Z'
rel_requires:
  - open-covers-and-compact-sets
  - relative-openness-in-subspaces
tags:
  - compactness
  - intrinsic-property
  - subspace-topology
  - metric-spaces
  - rudin
  - stage1-english
---

:::abstract[Core Message and Intuition]
Unlike openness and closedness, which depend on the ambient metric space in which a set is embedded, compactness is an intrinsic property. Rudin Theorem 2.33 proves that whether $K$ is compact is completely unaffected by passing between an ambient space $X$ and any intermediate subspace $Y$ containing $K$.
:::

---

## 1. Formal Statement (Rudin Theorem 2.33)

To formulate the theorem precisely, Rudin introduces temporary terminology (p. 36): for a subset $K$ of a metric space $X$, we say that $K$ is **compact relative to $X$** if every cover of $K$ by open subsets of $X$ contains a finite subcover (Definition 2.32, [[open-covers-and-compact-sets]]).

:::theorem[Intrinsic Nature of Compactness]{#statement}
Suppose :hyp[$X$ is a metric space]{#H1} and :hyp[$K \subseteq Y \subseteq X$]{#H2}. Then :goal[$K$ is compact relative to $X$ if and only if $K$ is compact relative to $Y$]{#G} (Rudin Theorem 2.33, p. 37).
:::

---

## 2. Why Compact Metric Spaces Make Sense

As Rudin remarks immediately after Theorem 2.33 (p. 37), this result allows us to regard compact sets as metric spaces in their own right, without paying attention to any embedding space.

In contrast, openness and closedness are relative properties ([[relative-openness-in-subspaces]]). Every metric space $X$ is both an open subset of itself and a closed subset of itself, so it makes little sense to speak of "open spaces" or "closed spaces." Because compactness is intrinsic, however, it makes complete sense to speak of **compact metric spaces**.

---

## 3. Formal Proof (Rudin Theorem 2.33)

:::::proof[Verbatim Proof of Rudin Theorem 2.33]{foldable}

::::step[Step 1: Lift a Relative Open Cover in Y to an Open Cover in X]{uses="H1,H2" cites="relative-openness-in-subspaces"}
Suppose $K$ is compact relative to $X$, and let $\{V_\alpha\}$ be a collection of sets, open relative to $Y$, such that $K \subseteq \bigcup_\alpha V_\alpha$.

By Theorem 2.30 ([[relative-openness-in-subspaces]]), there are sets $G_\alpha$, open relative to $X$, such that $V_\alpha = Y \cap G_\alpha$ for all $\alpha$.
::::

::::step[Step 2: Extract a Finite Subcover in X and Restrict Back to Y]{uses="H1,H2" cites="open-covers-and-compact-sets"}
Since $V_\alpha \subseteq G_\alpha$ for every $\alpha$, the collection $\{G_\alpha\}$ is an open cover of $K$ in $X$. Because $K$ is compact relative to $X$, there exist finitely many indices $\alpha_1, \dots, \alpha_n$ such that
$$
K \subseteq G_{\alpha_1} \cup \dots \cup G_{\alpha_n}.
$$
Since $K \subseteq Y$ ($H2$), intersecting with $Y$ yields
$$
K \subseteq V_{\alpha_1} \cup \dots \cup V_{\alpha_n}.
$$
This proves that $K$ is compact relative to $Y$.

:::warrant[Why does K subseteq G union imply K subseteq V union?]
For any $x \in K$, we have $x \in Y$ (by $K \subseteq Y$) and $x \in G_{\alpha_i}$ for some $i \in \{1, \dots, n\}$. Hence $x \in Y \cap G_{\alpha_i} = V_{\alpha_i}$.
:::
::::

::::step[Step 3: Prove the Converse Direction by Restricting Covers to Y]{uses="H1,H2" cites="relative-openness-in-subspaces" proves="G"}
Conversely, suppose $K$ is compact relative to $Y$, let $\{G_\alpha\}$ be a collection of open subsets of $X$ which covers $K$, and put $V_\alpha = Y \cap G_\alpha$ for each $\alpha$.

By Theorem 2.30, each $V_\alpha$ is open relative to $Y$, and since $K \subseteq Y$, the family $\{V_\alpha\}$ covers $K$. By compactness of $K$ relative to $Y$, there exist finitely many indices $\alpha_1, \dots, \alpha_n$ such that
$$
K \subseteq V_{\alpha_1} \cup \dots \cup V_{\alpha_n}.
$$
Since $V_\alpha \subseteq G_\alpha$ for all $\alpha$, this implies $K \subseteq G_{\alpha_1} \cup \dots \cup G_{\alpha_n}$. Hence $K$ is compact relative to $X$, completing the proof of ($G$). $\blacksquare$
::::

:::::
