---
uid: MK-7PHF2Y
kind: concept
subtype: structure
slug: separated-sets-and-connectedness
status: canonical
schema_version: 2.0.0
lang: en
title_fa: ۲.۴۵–۲.۴۶ — مجموعه‌های جداشده و همبندی
title_en: 2.45–2.46 — Separated Sets and Connectedness (2.45-2.46)
aliases: []
slogan_fa: تعریف دو مجموعهٔ جداشده و مجموعهٔ همبند همراه با تمایز میان مجزا بودن و جداشده بودن
slogan_en: Definition of separated sets and connected sets, distinguishing disjoint from separated
msc_primary: '54D05'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: understand
bloom_knowledge: conceptual
dok: 2
sources:
  - rudin-pma-3e#Sec2.45-2.46:p42-43
authors:
  - human:arsalan-dalvand
created: '2026-12-03T23:03:31Z'
updated: '2026-12-03T23:03:31Z'
rel_requires:
  - closure-of-a-set-and-supremum-membership
tags:
  - separated-sets
  - connectedness
  - closure
  - metric-spaces
  - rudin
  - stage1-english
---

:::abstract[Motivation and Intuition]
To formalize what it means for a subset of a metric space to consist of a single unbroken piece, mere disjointness is too weak: $[0, 1]$ and $(1, 2)$ are disjoint, yet they touch seamlessly at $1$. Rudin 2.45–2.46 strengthens disjointness to **separated sets**, preventing either piece from containing a limit point of the other.
:::

---

## 1. Formal Definitions (Rudin 2.45–2.46, pp. 42–43)

:::definition[Separated Sets and Connected Sets]{#definition}
Let $X$ be a metric space.

1. Two subsets $A$ and $B$ of $X$ are said to be :cloze[separated]{hint="neither meets the closure of the other"} if both

$$
A \cap \overline{B} = \emptyset \quad \text{and} \quad \overline{A} \cap B = \emptyset,
$$

that is, if no point of $A$ lies in the closure of $B$ and no point of $B$ lies in the closure of $A$ ([[closure-of-a-set-and-supremum-membership]]).
2. A set $E \subseteq X$ is said to be :cloze[connected]{hint="not a union of two nonempty separated sets"} if $E$ is not a union of two nonempty separated sets.
:::

### Rudin Remark 2.46: Separated vs. Disjoint

Separated sets are always disjoint, because $A \subseteq \overline{A}$ implies $A \cap B \subseteq \overline{A} \cap B = \emptyset$. However, disjoint sets need **not** be separated:

* **Disjoint but NOT separated:** The interval $[0, 1]$ and the segment $(1, 2)$ in $\mathbb{R}^1$ satisfy $[0, 1] \cap (1, 2) = \emptyset$, yet they are not separated because $1 \in [0, 1]$ is a limit point of $(1, 2)$, so $[0, 1] \cap \overline{(1, 2)} = \{1\} \neq \emptyset$.
* **Separated (and disjoint):** The open segments $(0, 1)$ and $(1, 2)$ in $\mathbb{R}^1$ *are* separated, because $\overline{(0, 1)} \cap (1, 2) = [0, 1] \cap (1, 2) = \emptyset$ and $(0, 1) \cap \overline{(1, 2)} = (0, 1) \cap [1, 2] = \emptyset$.

---

## 2. Quick Litmus Test

To check whether two subsets $A, B \subseteq X$ are separated:

1. Verify $A \cap B = \emptyset$ (if they share a point, they immediately fail to be separated).
2. Check whether any point of $A$ is a limit point of $B$ (i.e., check $A \cap \overline{B} = \emptyset$).
3. Check whether any point of $B$ is a limit point of $A$ (i.e., check $\overline{A} \cap B = \emptyset$).

---

## 3. Canonical Examples, Non-Examples, and Comparison

* **Canonical connected sets:** Every singleton $\{p\}$ and the empty set $\emptyset$ are vacuously connected (they cannot be split into two nonempty subsets). On $\mathbb{R}^1$, every interval (such as $[0, 1]$ or $(a, b)$) is connected ([[theorem-connected-subsets-of-r]]).
* **Canonical disconnected sets:** $E = (0, 1) \cup (1, 2)$ is disconnected via the separated pieces $A = (0, 1)$ and $B = (1, 2)$. The rational numbers $\mathbb{Q} \subseteq \mathbb{R}^1$ are disconnected via $A = \mathbb{Q} \cap (-\infty, \sqrt{2})$ and $B = \mathbb{Q} \cap (\sqrt{2}, \infty)$. The Cantor set $P$ ([[cantor-set-construction-and-properties]]) is disconnected via $P \cap [0, 1/3]$ and $P \cap [2/3, 1]$.

| Criterion | Disjoint Sets | Separated Sets |
| :--- | :--- | :--- |
| Defining condition | $A \cap B = \emptyset$ | $A \cap \overline{B} = \emptyset$ and $\overline{A} \cap B = \emptyset$ |
| Allows boundary touching | Yes ($1 \in [0, 1] \cap \overline{(1, 2)}$) | No |
| Separating example in $\mathbb{R}^1$ | $[0, 1]$ and $(1, 2)$ | $(0, 1)$ and $(1, 2)$ |

:::question[Learner-Generated Example Challenge]
Find two nonempty disjoint subsets $A, B \subseteq \mathbb{R}^1$ such that $\overline{A} \cap B = \emptyset$ holds, yet $A \cap \overline{B} \neq \emptyset$ fails (showing why *both* conditions in Definition 2.45 are required).
:::
