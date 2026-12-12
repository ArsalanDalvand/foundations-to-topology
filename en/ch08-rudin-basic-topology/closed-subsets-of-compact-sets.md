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
  - silvia-companion-1999#Sec3.3.3:p101-102
  - su-real-analysis-lectures#Lec12
authors:
  - human:arsalan-dalvand
created: '2026-12-03T23:03:31Z'
updated: '2026-12-06T11:00:00Z'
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
Compactness is inherited by every closed subset: any open cover of a closed subset $F \subseteq K$ turns into an open cover of the entire compact set $K$ simply by tossing in one extra open set, $F^c$. Paired with Theorem 2.34, this immediately shows that intersecting any closed set with a compact set always produces a compact set.
:::

**In plain terms:** In the Adversary–Selector game, suppose the Adversary hands you an open cover $\{V_\alpha\}$ of a closed subset $F \subseteq K$. Because $F$ is closed, $F^c$ is open and covers everything outside $F$—so you drop $F^c$ into the cover to cover all of $K$, let compactness of $K$ give a finite subcover, and throw $F^c$ back out.:sidenote[Why does tossing in only *one* set $F^c$ work? Because adding infinitely many filler sets could let the finite subcover miss $\{V_\alpha\}$ or leave $F$ uncovered—one open set $F^c$ never touches $F$!]

---

## 1. Formal Statement (Rudin Theorem 2.35)

:::theorem[Closed Subsets of Compact Sets Are Compact]{#statement}
Suppose :hyp[$X$ is a metric space and $F \subseteq K \subseteq X$]{#H1}, :hyp[$F$ is closed relative to $X$]{#H2}, and :hyp[$K$ is compact]{#H3}. Then :goal[$F$ is compact]{#G} (Rudin Theorem 2.35, p. 37).
:::

---

## 2. Formal Proof of Theorem 2.35

:::::proof[Verbatim Proof of Rudin Theorem 2.35]{foldable}

::::step[[Extend Cover] Step 1: Extend an Open Cover of F to an Open Cover of K]{uses="H1,H2" cites="open-closed-duality-and-arbitrary-unions"}
Let $\{V_\alpha\}$ be an open cover of $F$ in $X$. Since $F$ is closed relative to $X$ ($H2$), its complement $F^c$ is open in $X$ by Theorem 2.23 ([[open-closed-duality-and-arbitrary-unions]]).

Adjoining $F^c$ to $\{V_\alpha\}$ produces a family $\Omega = \{V_\alpha\} \cup \{F^c\}$ of open subsets of $X$. Since $F \cup F^c = X \supseteq K$, $\Omega$ is an open cover of $K$.
::::

::::step[[Extract Subcover] Step 2: Extract a Finite Subcover of K]{uses="H1,H3" cites="open-covers-and-compact-sets"}
Because $K$ is compact ($H3$), there is a finite subcollection $\Phi$ of $\Omega$ covering $K$. Since $F \subseteq K$ ($H1$), $\Phi$ also covers $F$.
::::

::::step[[Discard Complement] Step 3: Discard the Complement If Present]{uses="H1,H2,H3" proves="G"}
If $F^c \in \Phi$, we remove $F^c$ from $\Phi$ and still retain an open cover of $F$, because $F \cap F^c = \emptyset$ ($F^c$ covers no point of $F$).

Thus a finite subcollection of $\{V_\alpha\}$ covers $F$. Hence $F$ is compact, proving ($G$). $\blacksquare$
::::

:::::

---

## 3. Corollary: Intersection of Closed and Compact Sets (Rudin p. 38)

:::corollary[Intersection of a Closed Set and a Compact Set]{#cor-closed-cap-compact}
If $F$ is closed and $K$ is compact in a metric space $X$, then $F \cap K$ is compact (Rudin Corollary to Theorem 2.35, p. 38).
:::

:::::proof[Verbatim Proof of the Corollary]{foldable}

::::step[[Intersect Closed] Step 1: Show the Intersection Is a Closed Subset of K]{cites="theorem-compact-sets-are-closed,open-closed-duality-and-arbitrary-unions"}
By Theorem 2.34 ([[theorem-compact-sets-are-closed]]), $K$ is closed. By Theorem 2.24(b) ([[open-closed-duality-and-arbitrary-unions]]), the intersection $F \cap K$ of two closed sets is closed.

Since $F \cap K \subseteq K$ and $K$ is compact, Theorem 2.35 shows that $F \cap K$ is compact. $\blacksquare$
::::

:::::

---

## 4. Hypothesis Stress Test, Non-Converse Warning, and Silvia Excursion (Sec. 3.3.3)

| Hypothesis | What Fails If Dropped | Concrete Counterexample / Witness |
| :--- | :--- | :--- |
| $F$ is closed in $X$ | Subset of a compact set can lose compactness | $F = (0, 1) \subseteq K = [0, 1]$ in $\mathbb{R}$ is not compact |
| $K$ is compact | Closed subset of a non-compact set need not be compact | $F = [0, \infty) \subseteq K = \mathbb{R}$ is closed yet not compact |
| $F$ closed in Corollary | Intersection $F \cap K$ need not be compact | Take $F = (0, 1)$ and $K = [0, 1]$; then $F \cap K = (0, 1)$ is not compact |

:::remark[Theorems 2.34 and 2.35 Are Not Converses (Silvia Remark 3.3.40)]
Compare **Theorem 2.34** (*compact $\implies$ closed*) with **Theorem 2.35** (*closed subset of a compact set $\implies$ compact*): they are **not converses** of one another. In general metric spaces—and even in $\mathbb{R}^2$—a closed set need not be compact unless it sits inside an already compact ambient set (or is bounded in $\mathbb{R}^k$).

* **Concrete counterexample:** The closed right half-plane $H = \{(x_1, x_2) \in \mathbb{R}^2 \mid x_1 \ge 0\}$ (like Silvia's ray $\{(x_1, x_2) \in \mathbb{R}^2 \mid x_1 \ge 2 \land x_2 = 0\}$) is **closed** in $\mathbb{R}^2$ because its complement $\{(x_1, x_2) : x_1 < 0\}$ is open, yet $H$ is **unbounded** and **not compact** (the open cover $\{N_n(\mathbf{0})\}_{n=1}^\infty$ has no finite subcover).
* **Relative openness vs. compactness:** As shown in [[intrinsic-nature-of-compactness]] and [[relative-openness-in-subspaces]], compactness is *intrinsic* to $K$, whereas openness and closedness are *relative* to the ambient space $X$. For instance, $(0, 1]$ is closed in the subspace $Y = (0, 1]$, yet $(0, 1]$ is neither closed in $\mathbb{R}$ nor compact.:sidenote[Notice how the Corollary drops compactness on $F$: $F$ can be unbounded like the closed half-plane $H$, yet $F \cap K$ is compact as long as $K$ is compact!]
:::

:::question[Guided Proof Completion: Closed Subset of Compact Set (Excursion 3.3.38)]{foldable}
Complete the four blanks below to reconstruct the cover-extension proof of Theorem 2.35:

1. Let $\{G_\alpha\}$ be an open cover of $F$ in $X$. Because $F$ is closed in $X$, :cloze[$F^c$ is open in $X$]{hint="complement of a closed set"}, so $\Omega = \{G_\alpha\} \cup \{F^c\}$ is an open cover of $K$.
2. By compactness of $K$, there exist finitely many members $V_1, \dots, V_n \in \Omega$ such that :cloze[$K \subseteq \bigcup_{i=1}^n V_i$]{hint="finite subcover property for K"}. Since $F \subseteq K$, we also have :cloze[$F \subseteq \bigcup_{i=1}^n V_i$]{hint="F is contained in K"}.
3. Finally, if $F^c = V_j$ for some $j$, removing $V_j$ still leaves a finite open cover of $F$ from $\{G_\alpha\}$ because :cloze[$F \cap F^c = \emptyset$]{hint="F^c covers no point of F"}.
:::

:::tip[30-Second Takeaway]
Closedness inside a compact set gives compactness back: adjoin $F^c$ to extend any open cover of $F$ to $K$, extract a finite subcover of $K$, and discard $F^c$ since it misses $F$. Consequently, $F \cap K$ is always compact whenever $F$ is closed and $K$ is compact—even when $F$ itself is unbounded.
:::
