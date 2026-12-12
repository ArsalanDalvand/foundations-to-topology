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
  - bergman-m104-qa#bqa-46:p42
  - su-real-analysis-lectures#Lec14
authors:
  - human:arsalan-dalvand
created: '2026-12-03T23:03:31Z'
updated: '2026-12-06T10:45:00Z'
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

**In plain terms:** Two sets are *separated* when neither touches the other even after closing up; a single set is *connected* when you cannot split it into two nonempty separated pieces.:sidenote[Bergman M104 Q&A (bqa-46): "connected" is neither the opposite nor the complement of "separated." Separatedness is a binary relation between two sets A and B, whereas connectedness is a property of a single set E.]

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

### Rudin Remark 2.46 and Bergman `bqa-46`: Separated vs. Disjoint vs. Connected

* **Grammatical type matters (Bergman `bqa-46`):** Asking *"Is $E$ separated?"* is a category mistake—"separated" applies only to an ordered or unordered **pair** $(A, B)$, while "connected" applies to a **single** set $E$.
* **Separated $\implies$ Disjoint, but not conversely:** Because $A \subseteq \overline{A}$, any separated pair satisfies $A \cap B \subseteq \overline{A} \cap B = \emptyset$. However, disjoint sets need **not** be separated: $[0, 1]$ and $(1, 2)$ satisfy $[0, 1] \cap (1, 2) = \emptyset$, yet $1 \in [0, 1] \cap \overline{(1, 2)}$.

---

## 2. Quick Litmus Test and Converse Check

To check whether two subsets $A, B \subseteq X$ are separated:

1. Verify $A \cap B = \emptyset$ (any shared point immediately breaks separatedness).
2. Check $A \cap \overline{B} = \emptyset$ (no point of $A$ is a limit point of $B$).
3. Check $\overline{A} \cap B = \emptyset$ (no point of $B$ is a limit point of $A$).

**Converse check:** If two nonempty sets $A$ and $B$ are *not* separated, must $A \cup B$ be connected? **No!** Take $A = \{0, 2\}$ and $B = (0, 1)$ in $\mathbb{R}^1$. Because $0 \in A \cap \overline{B}$, $A$ and $B$ are not separated; yet $A \cup B = [0, 1) \cup \{2\}$ is disconnected because it splits into the separated pieces $[0, 1)$ and $\{2\}$.:sidenote[Being non-separated only blocks that specific partition (A, B) from disconnecting A union B; another partition of A union B can still separate it.]

---

## 3. Triad of Examples and Disjoint-vs-Separated Matrix

1. **Connected set:** Every singleton $\{p\}$, the empty set $\emptyset$, and every interval in $\mathbb{R}^1$ ([[theorem-connected-subsets-of-r]]) are connected. In $\mathbb{R}^1$, $A = [0, 1]$ and $B = (1, 2)$ are not separated, and their union $[0, 2)$ is connected.
2. **Disjoint but NOT separated:** $A = [0, 1]$ and $B = (1, 2)$ in $\mathbb{R}^1$ have $A \cap B = \emptyset$, yet $[0, 1] \cap \overline{(1, 2)} = \{1\} \neq \emptyset$.
3. **Separated (and hence disconnected union):** $A = (0, 1)$ and $B = (1, 2)$ are separated ($\overline{A} \cap B = \emptyset = A \cap \overline{B}$). Likewise, $\mathbb{Q}$ is disconnected via $\mathbb{Q} \cap (-\infty, \sqrt{2})$ and $\mathbb{Q} \cap (\sqrt{2}, \infty)$, and the Cantor set $P$ ([[cantor-set-construction-and-properties]]) is disconnected via $P \cap [0, 1/3]$ and $P \cap [2/3, 1]$.

| Criterion | Disjoint Sets ($A, B$) | Separated Sets ($A, B$) | Connected Set ($E$) |
| :--- | :--- | :--- | :--- |
| Arity (what it applies to) | Pair of sets $(A, B)$ | Pair of sets $(A, B)$ | Single set $E$ |
| Defining condition | $A \cap B = \emptyset$ | $A \cap \overline{B} = \emptyset$ and $\overline{A} \cap B = \emptyset$ | No nonempty separated $A, B$ with $E = A \cup B$ |
| Allows boundary touching | Yes ($1 \in [0, 1] \cap \overline{(1, 2)}$) | No | N/A (touching keeps pieces unified) |
| Canonical $\mathbb{R}^1$ example | $[0, 1]$ and $(1, 2)$ | $(0, 1)$ and $(1, 2)$ | $[0, 1]$ or $(0, 2)$ |

:::question[Learner-Generated Example Challenge]
Find two nonempty disjoint subsets $A, B \subseteq \mathbb{R}^1$ such that $\overline{A} \cap B = \emptyset$ holds, yet $A \cap \overline{B} \neq \emptyset$ fails (showing why *both* conditions in Definition 2.45 are required).
:::

:::tip[30-Second Takeaway]
Separatedness is a relation between two sets ($A \cap \overline{B} = \emptyset = \overline{A} \cap B$) that bans boundary touching, whereas connectedness is a property of a single set $E$ that cannot be split into two nonempty separated pieces. Separated always implies disjoint, never conversely.
:::
