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
  - cummings-real-analysis#Sec5.3-5.4:p145-147
  - su-real-analysis-lectures#Lec11
authors:
  - human:arsalan-dalvand
created: '2026-12-03T23:03:30Z'
updated: '2026-12-06T11:00:00Z'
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
Francis Su (Lecture 11) frames real analysis as "wrestling with the infinite": finite sets attain maxima and terminate processes, while infinite sets can misbehave. Jay Cummings (§5.4) calls compactness "the greatest definition in mathematics" because it captures when an infinite set stays **essentially finite** under open covers.
:::

**In plain terms:** Cover a set $K$ with any collection of open sets, even uncountably many tiny ones. The set $K$ is **compact** if you can always throw away all but finitely many of those open sets and still keep $K$ completely covered.:sidenote[A common rookie trap is reading "has a finite open cover" instead of "every open cover has a finite subcover"—every set $K$ has the 1-set open cover $\{X\}$!]

---

## 1. Open Covers and Subcovers (Rudin Definition 2.31)

Throughout this discussion, $X$ denotes a metric space ([[metric-spaces-and-standard-examples]]) and open subsets follow Definition 2.18(f) ([[neighborhoods-limit-points-and-open-closed-sets]]).

:::definition[Open Cover of a Set]{#def-open-cover}
By an :cloze[open cover]{hint="a family of open subsets whose union contains E"} of a set $E$ in a metric space $X$ we mean a collection $\{G_\alpha\}$ of open subsets of $X$ such that
$$
E \subseteq \bigcup_\alpha G_\alpha
$$
(Rudin Definition 2.31, p. 36).
:::

Notice two freedoms highlighted by Cummings (§5.3, Example 5.14). First, sets in $\{G_\alpha\}$ may overlap and spill outside $E$, since only $E \subseteq \bigcup_\alpha G_\alpha$ is required. Second, the index set may be finite, countable, or uncountable.

As George Bergman clarifies in his *Errata and Addenda* (p. 36), a **subcover** of $\{G_\alpha\}$ is a subcollection of $\{G_\alpha\}$ that still covers $E$. A **finite subcover** is a subcover containing only finitely many sets from $\{G_\alpha\}$.:sidenote[Think of a subcover as deleting redundant open sets from $\{G_\alpha\}$ without uncovering any point of $E$.]

---

## 2. Compact Sets and the Adversary–Selector Game (Rudin Definition 2.32)

We adopt Rudin's open-cover definition as canonical throughout this course, without adding Hausdorffness into the definition itself.

:::definition[Compact Set]{#definition}
A subset $K$ of a metric space $X$ is said to be :cloze[compact]{hint="every open cover contains a finite subcover"} if every open cover of $K$ contains a finite subcover (Rudin Definition 2.32, p. 36).

Explicitly, whenever $\{G_\alpha\}$ is an open cover of $K$, there exist finitely many indices $\alpha_1, \dots, \alpha_n$ such that
$$
K \subseteq G_{\alpha_1} \cup \dots \cup G_{\alpha_n}.
$$
:::

**Game Semantics (Adversary vs. Selector):** Imagine a two-player game on $K \subseteq X$. First, the **Adversary** picks *any* open cover $\{G_\alpha\}$ of $K$, trying to pack infinitely many tiny sets toward a boundary or infinity. Next, the **Selector** must choose finitely many sets $G_{\alpha_1}, \dots, G_{\alpha_n}$ from that same family to cover $K$.

The set $K$ is compact precisely when the Selector has a winning reply to **every** legal open cover. Finding one cover with a finite subcover proves nothing, whereas exhibiting one cover that defeats the Selector proves $K$ is not compact.:sidenote[In logical terms, compactness is $\forall \{G_\alpha\}\,\exists \alpha_1, \dots, \alpha_n$; negating it flips to $\exists \{G_\alpha\}\,\forall \alpha_1, \dots, \alpha_n$.]

---

## 3. Triad of Examples and Quick Litmus Test

1. **Every finite set is compact (Rudin p. 36):** Let $K = \{p_1, \dots, p_m\}$ and let $\{G_\alpha\}$ be any open cover of $K$. Pick one index $\alpha_i$ with $p_i \in G_{\alpha_i}$ for each $i$; then $K \subseteq G_{\alpha_1} \cup \dots \cup G_{\alpha_m}$. For $K = \emptyset$, the empty subcollection ($n = 0$ sets) covers $\emptyset$ since the empty union is $\emptyset$.
2. **Half-open / open intervals fail:** In $\mathbb{R}$, $[\frac{1}{2}, 1)$ (Su, Lecture 11) is covered by $V_n = (\frac{1}{n}, 1 - \frac{1}{n})$ ($n \ge 3$), and $(0, 4)$ (Cummings, Ex. 5.14) is covered by $(0, 4 - \frac{1}{n})$. Any finite union reaches only a largest index $N$ and misses points near $1$ or $4$.
3. **Closed intervals succeed:** For $[0, 4]$ (Cummings, Ex. 5.15), $\{(-0.2, 0.2), (3.9, 4.1)\} \cup \{(\frac{1}{k}, 4 - \frac{1}{k})\}_{k=1}^\infty$ collapses to just three sets: $(-0.2, 0.2)$, $(3.9, 4.1)$, and $(\frac{1}{11}, 4 - \frac{1}{11})$. Every closed bounded set in $\mathbb{R}^k$ is compact by [[theorem-heine-borel]].

### Three-Check Litmus Test

1. **Are the sets open?** Every $G_\alpha$ must be open in the ambient metric space $X$.
2. **Does the union contain $K$?** Check $K \subseteq \bigcup_\alpha G_\alpha$ ($G_\alpha$ may extend past $K$).
3. **Did you test an arbitrary cover?** One finite subcover on $[0, 1]$ never proves compactness; you must defeat *every* adversarial cover.:sidenote[Compare: checking $\{(-0.2, 1.2)\}$ gives a 1-set cover of $(0, 1)$ too, yet $(0, 1)$ fails on $\{(1/n, 1)\}$.]

---

## 4. Comparison Table and Challenge

| Concept | Defining Condition | Role in Compactness |
| :--- | :--- | :--- |
| Open cover of $E$ | Family $\{G_\alpha\}$ of open sets with $E \subseteq \bigcup_\alpha G_\alpha$ | Adversary's move in the compactness game |
| Finite subcover | Finite subfamily $\{G_{\alpha_1}, \dots, G_{\alpha_n}\}$ still covering $E$ | Selector's winning response |
| Compact set $K$ | Every open cover of $K$ admits a finite subcover | Intrinsic finiteness-like property ([[intrinsic-nature-of-compactness]]) |

:::question[Learner-Generated Example Challenge]
Exhibit an infinite open cover of $[0, 1]$ and name an explicit finite subcover. Then explain how deleting $1$ to form $[0, 1)$ lets the Adversary build an open cover with no finite subcover.
:::

:::tip[30-Second Takeaway]
A set $K$ is compact when the Selector can trim **every** open cover of $K$ down to finitely many sets—making $K$ behave as "essentially finite" ([[compactness-mental-model]]). Finite sets always pass; sets like $(0, 1)$ or $(0, \infty)$ lose because an adversary can creep toward a missing endpoint or infinity.
:::
