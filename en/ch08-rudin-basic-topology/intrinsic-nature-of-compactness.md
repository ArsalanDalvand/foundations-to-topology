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
  - su-real-analysis-lectures#Lec11
  - bergman-m104-qa#bqa-40:p37
authors:
  - human:arsalan-dalvand
created: '2026-12-03T23:03:30Z'
updated: '2026-12-06T11:00:00Z'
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
Unlike openness and closedness, which change whenever you enlarge or shrink the ambient metric space, compactness is an **intrinsic** property of the set itself. Rudin Theorem 2.33 proves that whether $K$ is compact is unaffected by moving between an ambient space $X$ and any intermediate subspace $Y$ containing $K$.
:::

**In plain terms:** Openness depends on where you stand—a line segment $(0, 1)$ is open inside $\mathbb{R}^1$ yet loses openness inside $\mathbb{R}^2$. Compactness never shifts under embedding: if $K$ is compact in one metric space, it stays compact in every larger or smaller metric space containing $K$ (with the same metric).:sidenote[Because compactness is intrinsic, Rudin notes we can speak of "compact metric spaces" outright—whereas "open space" or "closed space" makes no sense since every space is clopen in itself.]

---

## 1. Formal Statement (Rudin Theorem 2.33)

To state the theorem cleanly, Rudin introduces temporary terminology (p. 36): a subset $K \subseteq X$ is **compact relative to $X$** if every cover of $K$ by open subsets of $X$ admits a finite subcover (Definition 2.32, [[open-covers-and-compact-sets]]).

:::theorem[Intrinsic Nature of Compactness]{#statement}
Suppose :hyp[$X$ is a metric space]{#H1} and :hyp[$K \subseteq Y \subseteq X$]{#H2}. Then :goal[$K$ is compact relative to $X$ if and only if $K$ is compact relative to $Y$]{#G} (Rudin Theorem 2.33, p. 37).
:::

**Game check:** In the Adversary–Selector game, Theorem 2.30 ([[relative-openness-in-subspaces]]) acts as a two-way translator. Any adversarial open cover $\{V_\alpha\}$ in $Y$ lifts to an open cover $\{G_\alpha\}$ in $X$ via $V_\alpha = Y \cap G_\alpha$, and vice versa.

---

## 2. Embedding Stress Test, Converse Check, and Bergman Q&A

| Scenario / Hypothesis | Intrinsic Compactness Holds? | Concrete Example / Explanation |
| :--- | :--- | :--- |
| Relative openness ($K \subseteq Y \subseteq X$) | **Fails** (ambient-dependent) | $(0, 1)$ is open in $\mathbb{R}^1$ yet not open in $\mathbb{R}^2$ |
| Relative closedness ($K \subseteq Y \subseteq X$) | **Fails** (ambient-dependent) | $(0, 1]$ is closed in $Y = (0, 1]$ yet not closed in $\mathbb{R}$ |
| Subspace metric inherited from $X$ ($K \subseteq Y \subseteq X$) | **Holds** (both directions) | $[0, 1]$ is compact in $Y = [0, 1]$, in $\mathbb{R}$, and in $\mathbb{R}^2$ |
| Changing the metric on $K$ itself | **Fails** (metric changed!) | $[0, 1]$ with Euclidean metric is compact; with discrete metric $d(x,y)=1$, not compact |

**Converse / embedding check:** Theorem 2.33 is already an *if and only if* statement ($\iff$): compact in $X$ $\iff$ compact in $Y$. Crucially, $Y$ must inherit the **restricted metric** from $X$. If you change the distance function on $K$ itself, compactness can disappear.:sidenote[For instance, embedding $K = [0, 1]$ inside $\mathbb{R}^2$ as $[0, 1] \times \{0\}$ keeps distances unchanged, so compactness is preserved; switching to the discrete metric breaks it.]

:::remark[Bergman Q&A: How Can Rudin Assume an Open Cover {V_alpha} Exists?]{#bergman-qa-intrinsic foldable}
**Student question (Bergman M104 Q&A, `bqa-40`):** *In Step 1 of Theorem 2.33, Rudin says "let $\{V_\alpha\}$ be a collection of sets, open relative to $Y$, such that $K \subseteq \bigcup_\alpha V_\alpha$." How do we know such a cover even exists?*

**Resolution:** Compactness is universally quantified over *all* open covers: to prove "every cover has a finite subcover," you must take an *arbitrary* open cover $\{V_\alpha\}$ as your hypothesis (if none existed, the universal claim would hold vacuously). Moreover, open covers always exist trivially—for example $\{Y\}$ itself, or the unit balls $\{N_{1,Y}(x) \mid x \in K\}$.:sidenote[Always check quantifier direction in compactness proofs: "for every open cover" means the cover is handed to you at the start of the proof.]
:::

---

## 3. Formal Proof (Rudin Theorem 2.33)

:::::proof[Verbatim Proof of Rudin Theorem 2.33]{foldable}

::::step[[Lift Cover] Step 1: Lift a Relative Open Cover in Y to an Open Cover in X]{uses="H1,H2" cites="relative-openness-in-subspaces"}
Suppose $K$ is compact relative to $X$, and let $\{V_\alpha\}$ be a collection of sets, open relative to $Y$, such that $K \subseteq \bigcup_\alpha V_\alpha$.

By Theorem 2.30 ([[relative-openness-in-subspaces]]), there exist sets $G_\alpha$, open relative to $X$, such that $V_\alpha = Y \cap G_\alpha$ for every $\alpha$.
::::

::::step[[Extract & Restrict] Step 2: Extract a Finite Subcover in X and Restrict Back to Y]{uses="H1,H2" cites="open-covers-and-compact-sets"}
Since $V_\alpha \subseteq G_\alpha$ for every $\alpha$, the family $\{G_\alpha\}$ is an open cover of $K$ in $X$. Because $K$ is compact relative to $X$, there exist finitely many indices $\alpha_1, \dots, \alpha_n$ such that
$$
K \subseteq G_{\alpha_1} \cup \dots \cup G_{\alpha_n}.
$$
Since $K \subseteq Y$ ($H2$), intersecting both sides with $Y$ yields
$$
K \subseteq V_{\alpha_1} \cup \dots \cup V_{\alpha_n}.
$$
This proves that $K$ is compact relative to $Y$.

:::warrant[Why does covering by G_alpha_i force covering by V_alpha_i?]
For any $x \in K$, we have $x \in Y$ (by $K \subseteq Y$) and $x \in G_{\alpha_i}$ for some $i \in \{1, \dots, n\}$. Hence $x \in Y \cap G_{\alpha_i} = V_{\alpha_i}$.
:::
::::

::::step[[Converse: Restrict] Step 3: Prove the Converse Direction by Restricting Covers to Y]{uses="H1,H2" cites="relative-openness-in-subspaces" proves="G"}
Conversely, suppose $K$ is compact relative to $Y$, let $\{G_\alpha\}$ be a collection of open subsets of $X$ covering $K$, and put $V_\alpha = Y \cap G_\alpha$ for each $\alpha$.

By Theorem 2.30, each $V_\alpha$ is open relative to $Y$. Since $K \subseteq Y$, the family $\{V_\alpha\}$ covers $K$, so compactness of $K$ relative to $Y$ gives finitely many indices $\alpha_1, \dots, \alpha_n$ such that
$$
K \subseteq V_{\alpha_1} \cup \dots \cup V_{\alpha_n}.
$$
Because $V_\alpha \subseteq G_\alpha$ for all $\alpha$, this gives $K \subseteq G_{\alpha_1} \cup \dots \cup G_{\alpha_n}$. Thus $K$ is compact relative to $X$, proving ($G$). $\blacksquare$
::::

:::::

:::tip[30-Second Takeaway]
Openness and closedness depend on the ambient space $X$, but **compactness is intrinsic**: $K \subseteq Y \subseteq X$ is compact in $X$ iff it is compact in $Y$. The proof simply translates open covers back and forth via $V_\alpha = Y \cap G_\alpha$ (Theorem 2.30), letting us study "compact metric spaces" independently of any embedding.
:::
