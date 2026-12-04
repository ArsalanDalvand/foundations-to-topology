---
uid: MK-JCVB89
kind: concept
subtype: structure
slug: open-covers-and-compact-sets
status: canonical
schema_version: 2.0.0
lang: en
title_fa: ۲.۳۱–۲.۳۲ — پوشش باز و مجموعه‌های فشرده
title_en: 2.31–2.32 — Open Covers and Compact Sets
aliases:
  - Rudin Definitions 2.31 and 2.32
  - Open Cover
  - Compact Set
slogan_fa: تعریف پوشش باز و فشردگی به معنای وجود زیرپوشش متناهی برای هر پوشش باز
slogan_en: A subset is compact if every open cover admits a finite subcover.
msc_primary: '54D30'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: understand
bloom_knowledge: conceptual
dok: 2
sources:
  - rudin-pma-3e#Sec2.31-2.32:p36
  - bergman-rudin-notes#p36
authors:
  - human:arsalan-dalvand
created: '2026-12-03T23:03:30Z'
updated: '2026-12-03T23:03:30Z'
rel_requires:
  - open-closed-duality-and-arbitrary-unions
  - neighborhoods-limit-points-and-open-closed-sets
tags:
  - compactness
  - open-cover
  - finite-subcover
  - metric-spaces
  - rudin
  - stage1-english
---

:::abstract[Core Message and Intuition]
Compactness is one of the central topological properties in mathematical analysis, especially in connection with continuity and extrema. Rudin defines compactness purely in terms of open covers: a set is compact if no matter how it is covered by a family of open sets, finitely many of those open sets already suffice to cover it.
:::

---

## 1. Open Covers and Subcovers (Rudin Definition 2.31)

Throughout this discussion, $X$ denotes a metric space ([[metric-spaces-and-standard-examples]]) and open subsets are understood in the sense of Definition 2.18(f) ([[neighborhoods-limit-points-and-open-closed-sets]]).

:::definition[Open Cover of a Set]{#def-open-cover}
By an :cloze[open cover]{hint="a family of open subsets whose union contains E"} of a set $E$ in a metric space $X$ we mean a collection $\{G_\alpha\}$ of open subsets of $X$ such that
$$
E \subseteq \bigcup_\alpha G_\alpha
$$
(Rudin Definition 2.31, p. 36).
:::

As George Bergman clarifies in his *Errata and Addenda* (p. 36), if $\{G_\alpha\}$ is an open cover of $E$, then by a **subcover** we mean a subcollection (subset) of $\{G_\alpha\}$ which is also a cover of $E$. A **finite subcover** is a subcover consisting of finitely many sets from $\{G_\alpha\}$.

---

## 2. Compact Sets (Rudin Definition 2.32)

We adopt Rudin's open-cover definition as the canonical definition of compactness throughout this course (without adding Hausdorffness to the definition itself).

:::definition[Compact Set]{#definition}
A subset $K$ of a metric space $X$ is said to be :cloze[compact]{hint="every open cover contains a finite subcover"} if every open cover of $K$ contains a finite subcover (Rudin Definition 2.32, p. 36).

More explicitly, the requirement is that if $\{G_\alpha\}$ is an open cover of $K$, then there are finitely many indices $\alpha_1, \dots, \alpha_n$ such that
$$
K \subseteq G_{\alpha_1} \cup \dots \cup G_{\alpha_n}.
$$
:::

Rudin notes immediately (p. 36) that **every finite set is compact**: if $K = \{p_1, \dots, p_m\}$ and $\{G_\alpha\}$ is any open cover of $K$, then for each $i \in \{1, \dots, m\}$ we can choose an index $\alpha_i$ such that $p_i \in G_{\alpha_i}$, giving the finite subcover $K \subseteq G_{\alpha_1} \cup \dots \cup G_{\alpha_m}$. For $K = \emptyset$, the empty subcollection trivially covers $K$.

---

## 3. Quick Litmus Test

1. **Are the covering sets open?** Every $G_\alpha$ in $\{G_\alpha\}$ must be an open subset of the ambient metric space $X$.
2. **Does the union contain $K$?** Check $K \subseteq \bigcup_\alpha G_\alpha$ (equality is not required; $G_\alpha$ may spill outside $K$).
3. **Quantifier discipline:** To *prove* $K$ is compact, you must extract a finite subcover from an *arbitrary* open cover. To *disprove* compactness, it suffices to exhibit *one* open cover of $K$ with no finite subcover.

---

## 4. Canonical Examples, Non-Examples, and Comparison

* **Canonical compact sets:** Every finite subset of any metric space is compact. In Euclidean space $\mathbb{R}^k$, a large class of infinite compact sets—namely all closed and bounded subsets such as intervals $[a, b]$—is established by [[theorem-heine-borel]].
* **Non-examples (failing compactness):** In $\mathbb{R}$, the segment $(0, 1)$ is not compact because the open cover $\{(1/n, 1) \mid n \in \mathbb{N}\}$ has no finite subcover. Likewise, $(0, \infty)$ is not compact because $\{(-n, n) \mid n \in \mathbb{N}\}$ has no finite subcover. See [[compactness-mental-model]] for the intuition behind these two failure modes.

:::question[Learner-Generated Example Challenge]
Exhibit an infinite open cover of the closed interval $[0, 1]$ and name an explicit finite subcover; then explain how modifying $[0, 1]$ to $[0, 1)$ allows you to build an open cover with no finite subcover.
:::

| Concept | Defining Condition | Role in Compactness |
| :--- | :--- | :--- |
| Open cover of $E$ | Family $\{G_\alpha\}$ of open sets with $E \subseteq \bigcup_\alpha G_\alpha$ | Input supplied to test compactness |
| Finite subcover | Finite subfamily $\{G_{\alpha_1}, \dots, G_{\alpha_n}\}$ still covering $E$ | Output required for every open cover |
| Compact set $K$ | Every open cover of $K$ admits a finite subcover | Intrinsic finiteness-like property ([[intrinsic-nature-of-compactness]]) |
