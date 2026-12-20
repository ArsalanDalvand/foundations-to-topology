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
  - silvia-companion-1999#Sec3.3:p82-117
  - mattuck-analysis#Sec6.1:p78-80
  - su-real-analysis-lectures#Lec12
  - bergman-m104-qa#bqa-42:p38
authors:
  - human:arsalan-dalvand
created: '2026-12-03T23:03:31Z'
updated: '2026-12-06T11:00:00Z'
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
Taking complements turns open covers into closed sets, flipping "finite subcover" into the **finite intersection property** (FIP). If every finite subcollection of a family of compact sets has nonempty intersection, then the entire infinite intersection must contain at least one point.
:::

**In plain terms:** Imagine a stack of nested bowls $[a_n, b_n]$ on the real line (Mattuck §6.1): if every finite batch overlaps, there has to be a point sitting inside all of them. Rudin Theorem 2.36 removes both the $1$-dimensional interval shape and the nestedness requirement—compactness alone guarantees a common point.:sidenote[Unlike Mattuck's Nested Intervals Theorem 6.1, here the diameters need not shrink to $0$, so $\bigcap_\alpha K_\alpha$ can contain one point or an entire compact set.]

---

## 1. Finite Intersection Property and Formal Statement (Silvia Def. 3.3.42 & Rudin 2.36)

:::definition[Finite Intersection Property (Silvia Def. 3.3.42)]{#def-fip}
A collection $\{F_\alpha\}$ of subsets of a set $X$ has the **finite intersection property** (FIP) if for every nonempty finite subcollection $\{F_{\alpha_1}, \dots, F_{\alpha_n}\}$, the intersection $\bigcap_{i=1}^n F_{\alpha_i}$ is nonempty.
:::

:::theorem[Finite Intersection Property for Compact Sets]{#statement}
Let :hyp[$\{K_\alpha\}$ be a collection of compact subsets of a metric space $X$]{#H1} such that :hyp[the intersection of every finite subcollection of $\{K_\alpha\}$ is nonempty]{#H2}. Then :goal[$\bigcap_\alpha K_\alpha$ is nonempty]{#G} (Rudin Theorem 2.36, p. 38).
:::

---

## 2. Hypothesis Stress Test, Converse Check, and Bergman Q&A

| Hypothesis Tested | What Fails If Dropped | Concrete Counterexample / Witness |
| :--- | :--- | :--- |
| Compactness (replaced by closedness) | Closed + FIP sets can escape to $\infty$ | $F_n = [n, \infty)$ in $\mathbb{R}$ ($n \in \mathbb{N}$): closed with FIP, yet $\bigcap_{n=1}^\infty [n, \infty) = \emptyset$ |
| Closedness (bounded open sets) | Bounded + FIP sets can escape out a boundary hole | $G_n = (0, 1/n)$ in $\mathbb{R}$ ($n \in \mathbb{N}$): bounded with FIP, yet $\bigcap_{n=1}^\infty (0, 1/n) = \emptyset$ |
| Full FIP (vs. pairwise intersection) | Pairwise overlap does not prevent empty triple intersection | $K_1 = [0, 1]$, $K_2 = [1, 2]$, $K_3 = \{0, 2\}$: pairwise intersections are nonempty, yet $K_1 \cap K_2 \cap K_3 = \emptyset$ |

**Converse check:** Having $\bigcap_\alpha K_\alpha \neq \emptyset$ does **not** imply the sets $K_\alpha$ are compact—for example, $\bigcap_{n=1}^\infty [0, \infty) = [0, \infty) \neq \emptyset$ uses non-compact sets, and $\bigcap_{n=1}^\infty (-1/n, 1/n) = \{0\} \neq \emptyset$ uses open sets. However, FIP over *all* closed families characterizes compactness: a metric space $K$ is compact iff every family of closed subsets of $K$ with FIP has nonempty intersection.:sidenote[This dual form of compactness is often the fastest tool in functional analysis and topology for proving existence of common points.]

:::remark[Bergman Q&A: Why Do All $K_\alpha$ Have to Be Compact?]{#bergman-qa-cantor-fip foldable}
**Student question (Bergman M104 Q&A, `bqa-42`):** *In Theorem 2.36, why does Rudin require every $K_\alpha$ to be compact?*

**Resolution:** Actually, **only ONE set $K_1$ needs to be compact**; the remaining sets $K_\alpha$ only need to be **closed** in $X$! Check the proof below: closedness of every $K_\alpha$ guarantees each complement $G_\alpha = K_\alpha^c$ is open, and compactness of $K_1$ extracts a finite subcover of $K_1$ from $\{G_\alpha\}$. Rudin assumes all $K_\alpha$ are compact only to state the theorem symmetrically.:sidenote[In fact, if $K_1$ is compact and every $K_\alpha$ is closed, then $K_1 \cap K_\alpha$ is already compact by [[closed-subsets-of-compact-sets]].]
:::

---

## 3. Formal Proof of Theorem 2.36

:::::proof[Verbatim Proof of Rudin Theorem 2.36]{foldable}

::::step[[Take Complements] Step 1: Fix One Compact Set and Take Complements]{uses="H1" cites="theorem-compact-sets-are-closed,open-closed-duality-and-arbitrary-unions"}
Fix a member $K_1$ of $\{K_\alpha\}$ and put $G_\alpha = K_\alpha^c$ for every index $\alpha$.

By Theorem 2.34 ([[theorem-compact-sets-are-closed]]), each $K_\alpha$ is closed in $X$. Hence by Theorem 2.23 ([[open-closed-duality-and-arbitrary-unions]]), each $G_\alpha = K_\alpha^c$ is open in $X$.
::::

::::step[[Assume Empty] Step 2: Assume Empty Total Intersection to Form an Open Cover]{uses="H1"}
Assume for contradiction that $\bigcap_\alpha K_\alpha = \emptyset$, so no point of $K_1$ belongs to every $K_\alpha$.

Then for each $x \in K_1$, there exists an index $\alpha$ with $x \notin K_\alpha$, meaning $x \in G_\alpha$. Thus $\{G_\alpha\}$ is an open cover of $K_1$.
::::

::::step[[Extract & Contradict] Step 3: Extract a Finite Subcover and Derive a Contradiction]{uses="H1,H2" cites="open-closed-duality-and-arbitrary-unions" proves="G"}
Since $K_1$ is compact ($H1$), there exist finitely many indices $\alpha_1, \dots, \alpha_n$ such that
$$
K_1 \subseteq G_{\alpha_1} \cup \dots \cup G_{\alpha_n}.
$$
By De Morgan's law (Theorem 2.22, [[open-closed-duality-and-arbitrary-unions]]), $G_{\alpha_1} \cup \dots \cup G_{\alpha_n} = (K_{\alpha_1} \cap \dots \cap K_{\alpha_n})^c$. Therefore
$$
K_1 \cap K_{\alpha_1} \cap \dots \cap K_{\alpha_n} = \emptyset,
$$
contradicting hypothesis ($H2$). Hence $\bigcap_\alpha K_\alpha \neq \emptyset$, proving ($G$). $\blacksquare$
::::

:::::

---

## 4. Corollary: Nested Nonempty Compact Sets (Rudin p. 38)

:::corollary[Nested Sequence of Nonempty Compact Sets]{#cor-nested-compact}
If $\{K_n\}$ is a sequence of nonempty compact sets such that $K_n \supseteq K_{n+1}$ ($n = 1, 2, 3, \dots$), then $\bigcap_{n=1}^\infty K_n$ is not empty (Rudin Corollary to Theorem 2.36, p. 38).
:::

:::::proof[Proof of the Nested Compact Sets Corollary]{foldable}

::::step[[Verify FIP] Step 1: Verify the Finite Intersection Property]{uses="H1"}
Let $K_{n_1}, \dots, K_{n_m}$ be any finite subcollection of $\{K_n\}$, and put $N = \max\{n_1, \dots, n_m\}$. Because $K_n \supseteq K_{n+1}$ for all $n$, we obtain
$$
K_{n_1} \cap \dots \cap K_{n_m} = K_N,
$$
which is nonempty by hypothesis. Applying Theorem 2.36 immediately gives $\bigcap_{n=1}^\infty K_n \neq \emptyset$. $\blacksquare$
::::

:::::

:::tip[30-Second Takeaway]
Theorem 2.36 dualizes compactness via De Morgan's law: if a collection of compact sets (or even one compact set $K_1$ plus closed sets $K_\alpha$) satisfies the **finite intersection property**, then $\bigcap_\alpha K_\alpha \neq \emptyset$. Dropping compactness ($[n, \infty)$) or closedness ($(0, 1/n)$) breaks the theorem immediately.
:::
