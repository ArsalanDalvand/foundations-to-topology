---
uid: MK-YV45HF
kind: concept
subtype: type_concept
slug: truth-sets-and-elementhood-test
status: canonical
schema_version: 2.0.0
lang: en
title_fa: مجموعه‌های درستی و آزمون عضویت
title_en: Truth Sets and the Elementhood Test
aliases: []
slogan_fa: گردآوری همهٔ مقادیری که یک گزارهٔ تک‌متغیره را درست می‌کنند
slogan_en: Collecting all values from a universe of discourse that satisfy an elementhood test
msc_primary: '03E02'
tracks:
- pure_university
- cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: understand
bloom_knowledge: conceptual
dok: 2
sources:
- velleman-3e#Sec1.3:p28-33
authors:
- human:arsalan-dalvand
created: '2026-12-03T20:06:37Z'
updated: '2026-12-03T20:06:37Z'
rel_requires:
- free-and-bound-variables
tags: []
---

:::abstract[Motivation and Intuition]
A statement $P(x)$ containing one free variable $x$ is neither simply true nor simply false; its truth depends on $x$. To capture its behavior completely without relying on ambiguous ellipses like $\{2, 3, 5, 7, \dots\}$, we use $P(x)$ as an **elementhood test** to form the set of all values of $x$ that make $P(x)$ true.
:::

---

## 1. Formal Definition

:::definition[Truth Set and Elementhood Test]{#definition}
Let $P(x)$ be a statement with one free variable $x$ ranging over a **universe of discourse** $U$ (the set of all possible values for $x$). The :cloze[truth set]{hint="set of all values making P(x) true"} of $P(x)$ (Velleman, Definition 1.3.4) is the set defined by using $P(x)$ as an **elementhood test**:

$$
\{x \mid P(x)\} \quad \text{or explicitly} \quad \{x \in U \mid P(x)\}.
$$

If $A = \{x \mid P(x)\}$, then for any object $y$, the statement $y \in A$ means $P(y)$, and $y \notin A$ means $\neg P(y)$. When restricting to a set $A$, the membership condition is a conjunction:

$$
y \in \{x \in A \mid P(x)\} \iff y \in A \land P(y).
$$
:::

Standard universes of discourse include $\mathbb{R}$ (real numbers), $\mathbb{Q}$ (rational numbers), $\mathbb{Z} = \{\dots, -2, -1, 0, 1, 2, \dots\}$ (integers), and superscripted variants like $\mathbb{R}^+$ and $\mathbb{Z}^-$. Following this course's standing convention (positive-integers convention), we write $\mathbb{N} = \{1, 2, 3, \dots\}$ for positive integers and $\mathbb{N}_0 = \{0, 1, 2, \dots\}$ when $0$ is included (note that Velleman includes $0$ in $\mathbb{N}$).

---

## 2. Quick Litmus Test

1. **Universe check:** What is the universe of discourse $U$? Changing $U$ can change the truth set: $\{x \in \mathbb{R} \mid x^2 < 9\}$ contains $1.58$, whereas $\{x \in \mathbb{Z} \mid x^2 < 9\} = \{-2, -1, 0, 1, 2\}$ does not.
2. **Extremes check:** If $P(x)$ is true for every $x \in U$ (for instance $x^2 \ge 0$ over $\mathbb{R}$, or any tautology $P(x) \lor \neg P(x)$), its truth set is the entire universe $U$.
3. **Empty set check:** If $P(x)$ is false for every $x \in U$ (such as $x \neq x$), its truth set is the unique **empty set** $\emptyset = \{\}$.

---

## 3. Examples, Non-Examples, and Learner Challenge

* **Canonical examples:**
  * The truth set of "$n$ is an even prime number" is $\{2\}$ (Velleman, Example 1.3.5, p. 31).
  * Restricting $x^2 < 9$ to positive reals gives $\{x \in \mathbb{R}^+ \mid x^2 < 9\}$, so $y$ belongs to it iff $y \in \mathbb{R}^+ \land y^2 < 9$ (Velleman, §1.3, p. 33).
* **Non-examples (type confusions):**
  * $2 \neq \{2\}$: $2$ is a number, whereas $\{2\}$ is a set with one element ($2 \in \{2\}$).
  * $\emptyset \neq \{\emptyset\}$: $\emptyset$ has zero elements, whereas $\{\emptyset\}$ has one element (namely $\emptyset$).

:::question[Learner-Generated Example]
Construct a statement $P(x)$ whose truth set over $\mathbb{R}$ is nonempty, whose truth set over $\mathbb{Z}$ is nonempty, and whose truth set over $\mathbb{N} = \{1, 2, 3, \dots\}$ is $\emptyset$.
:::

| Expression | Mathematical Type | Number of Elements |
| :--- | :--- | :--- |
| $2$ | Number (element) | Not a set |
| $\{2\}$ | Singleton set | $1$ |
| $\emptyset = \{\}$ | Empty set | $0$ |
| $\{\emptyset\}$ | Set containing $\emptyset$ | $1$ |
