---
uid: MK-F0J9V6
kind: assertion
subtype: theorem
slug: cantor-intersection-theorem-compact
status: canonical
schema_version: 2.0.0
lang: en
title_fa: ۲.۳۶ — قضیهٔ اشتراک کانتور برای مجموعه‌های فشرده
title_en: 2.36 — Cantor Intersection Theorem for Compact Sets (Theorem 2.36)
aliases:
  - Rudin Theorem 2.36
  - Finite Intersection Property for Compact Sets
  - Nested Compact Sets Corollary
slogan_fa: اگر هر اشتراک متناهی از خانواده‌ای از مجموعه‌های فشرده ناتهی باشد، اشتراک کل خانواده ناتهی است
slogan_en: A collection of compact sets with the finite intersection property has nonempty total intersection.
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
  - rudin-pma-3e#Sec2.36:p38
authors:
  - human:arsalan-dalvand
created: '2026-12-03T23:03:31Z'
updated: '2026-12-03T23:03:31Z'
rel_requires:
  - theorem-compact-sets-are-closed
  - closed-subsets-of-compact-sets
  - open-closed-duality-and-arbitrary-unions
tags:
  - compactness
  - finite-intersection-property
  - cantor-intersection
  - nested-sets
  - rudin
  - stage1-english
---

:::abstract[Core Message and Intuition]
Dualizing the open-cover definition of compactness through complements yields the finite intersection property. If a collection of compact sets has the property that every finite subcollection intersects nontrivially, then there must exist at least one point lying in every set of the collection—in particular, any nested decreasing sequence of nonempty compact sets has nonempty intersection.
:::

---

## 1. Formal Statement (Rudin Theorem 2.36)

:::theorem[Finite Intersection Property for Compact Sets]{#statement}
Let :hyp[$\{K_\alpha\}$ be a collection of compact subsets of a metric space $X$]{#H1} such that :hyp[the intersection of every finite subcollection of $\{K_\alpha\}$ is nonempty]{#H2}. Then :goal[$\bigcap_\alpha K_\alpha$ is nonempty]{#G} (Rudin Theorem 2.36, p. 38).
:::

---

## 2. Why Compactness Cannot Be Dropped

Replacing compactness by closedness or boundedness alone breaks the theorem:

* **Closed but unbounded:** The intervals $F_n = [n, \infty)$ ($n \in \mathbb{N}$) are closed in $\mathbb{R}$ and every finite intersection is nonempty, yet $\bigcap_{n=1}^\infty F_n = \emptyset$.
* **Bounded but not closed:** The segments $G_n = (0, 1/n)$ ($n \in \mathbb{N}$) are bounded in $\mathbb{R}$ and every finite intersection is nonempty, yet $\bigcap_{n=1}^\infty G_n = \emptyset$.

---

## 3. Formal Proof of Theorem 2.36

:::::proof[Verbatim Proof of Rudin Theorem 2.36]{foldable}

::::step[Step 1: Fix One Compact Set and Take Complements]{uses="H1" cites="theorem-compact-sets-are-closed,open-closed-duality-and-arbitrary-unions"}
Fix a member $K_1$ of $\{K_\alpha\}$ and put $G_\alpha = K_\alpha^c$ for every index $\alpha$.

By Theorem 2.34 ([[theorem-compact-sets-are-closed]]), each $K_\alpha$ is closed in $X$. Hence by Theorem 2.23 ([[open-closed-duality-and-arbitrary-unions]]), each $G_\alpha = K_\alpha^c$ is an open subset of $X$.
::::

::::step[Step 2: Assume Empty Total Intersection to Form an Open Cover]{uses="H1"}
Assume for contradiction that $\bigcap_\alpha K_\alpha = \emptyset$, so that no point of $K_1$ belongs to every $K_\alpha$.

Then for every $x \in K_1$, there exists some index $\alpha$ such that $x \notin K_\alpha$, meaning $x \in G_\alpha$. Thus the sets $\{G_\alpha\}$ form an open cover of $K_1$.
::::

::::step[Step 3: Extract a Finite Subcover and Derive a Contradiction]{uses="H1,H2" cites="open-closed-duality-and-arbitrary-unions" proves="G"}
Since $K_1$ is compact ($H1$), there are finitely many indices $\alpha_1, \dots, \alpha_n$ such that
$$
K_1 \subseteq G_{\alpha_1} \cup \dots \cup G_{\alpha_n}.
$$
By De Morgan's law (Theorem 2.22, [[open-closed-duality-and-arbitrary-unions]]), $G_{\alpha_1} \cup \dots \cup G_{\alpha_n} = (K_{\alpha_1} \cap \dots \cap K_{\alpha_n})^c$. Therefore
$$
K_1 \cap K_{\alpha_1} \cap \dots \cap K_{\alpha_n} = \emptyset,
$$
in contradiction to hypothesis ($H2$). Hence $\bigcap_\alpha K_\alpha$ is nonempty, proving ($G$). $\blacksquare$
::::

:::::

---

## 4. Corollary: Nested Nonempty Compact Sets (Rudin p. 38)

:::corollary[Nested Sequence of Nonempty Compact Sets]{#cor-nested-compact}
If $\{K_n\}$ is a sequence of nonempty compact sets such that $K_n \supseteq K_{n+1}$ ($n = 1, 2, 3, \dots$), then $\bigcap_{n=1}^\infty K_n$ is not empty (Rudin Corollary to Theorem 2.36, p. 38).
:::

:::::proof[Proof of the Nested Compact Sets Corollary]{foldable}

::::step[Step 1: Verify the Finite Intersection Property]{uses="H1"}
Let $K_{n_1}, \dots, K_{n_m}$ be any finite subcollection of $\{K_n\}$, and put $N = \max\{n_1, \dots, n_m\}$. Because $K_n \supseteq K_{n+1}$ for all $n$, we have
$$
K_{n_1} \cap \dots \cap K_{n_m} = K_N,
$$
which is nonempty by hypothesis. Applying Theorem 2.36 immediately yields $\bigcap_{n=1}^\infty K_n \neq \emptyset$. $\blacksquare$
::::

:::::
