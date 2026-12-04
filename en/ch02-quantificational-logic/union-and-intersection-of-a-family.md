---
uid: MK-6KPW1Y
kind: concept
subtype: structure
slug: union-and-intersection-of-a-family
status: canonical
schema_version: 2.0.0
lang: en
title_fa: اجتماع و اشتراک یک خانواده از مجموعه‌ها
title_en: Union and Intersection of a Family of Sets
aliases: []
slogan_fa: 'تعمیم اشتراک و اجتماع دو مجموعه به یک خانوادهٔ دلخواه از مجموعه‌ها با سورهای عمومی و وجودی'
slogan_en: 'Generalizing binary intersection and union to arbitrary families of sets via universal and existential quantifiers'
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
  - velleman-3e#Sec2.3:p79-84
authors:
  - human:arsalan-dalvand
created: '2026-12-03T20:26:09Z'
updated: '2026-12-03T20:26:09Z'
rel_requires:
  - universal-quantifier
  - existential-quantifier
  - set-intersection-union-and-difference
tags:
  - quantificational-logic
  - set-theory
  - family-of-sets
  - stage1-english
---

:::abstract[Motivation and Intuition]
Binary operations in [[set-intersection-union-and-difference]] combine only two sets at a time. When we hold an entire **family of sets** $\mathcal{F}$ (a set whose elements are all sets, Velleman §2.3, p. 79), [[universal-quantifier]] and [[existential-quantifier]] let us intersect or unite all sets in $\mathcal{F}$ at once.
:::

---

## 1. Formal Definition

:::definition[Intersection and Union of a Family of Sets]{#definition}
Suppose $\mathcal{F}$ is a family of sets (Velleman, §2.3 Definition 2.3.5, p. 82). The :cloze[intersection]{hint="elements common to every set in F"} $\bigcap \mathcal{F}$ and :cloze[union]{hint="elements belonging to at least one set in F"} $\bigcup \mathcal{F}$ are defined as follows:
$$
\begin{aligned}
\bigcap \mathcal{F} &= \{x \mid \forall A \in \mathcal{F} (x \in A)\}
= \{x \mid \forall A (A \in \mathcal{F} \to x \in A)\}, \\
\bigcup \mathcal{F} &= \{x \mid \exists A \in \mathcal{F} (x \in A)\}
= \{x \mid \exists A (A \in \mathcal{F} \land x \in A)\}.
\end{aligned}
$$
:::

**Standing restriction (Velleman, p. 82):** Some mathematicians treat $\bigcap \emptyset$ as undefined because $\forall A \in \emptyset (x \in A)$ is vacuously true for every $x$, making $\bigcap \emptyset$ depend on the universe of discourse. Following Velleman, we write $\bigcap \mathcal{F}$ only when $\mathcal{F} \neq \emptyset$.

When $\mathcal{F} = \{A, B\}$, these definitions reduce directly to $\bigcap \mathcal{F} = A \cap B$ and $\bigcup \mathcal{F} = A \cup B$ (Velleman, p. 82).

---

## 2. Quick Litmus Test

1. **Intersection ($\bigcap \mathcal{F}$):** $x \in \bigcap \mathcal{F}$ means $\forall A \in \mathcal{F} (x \in A)$ — $x$ must lie in **every** set of $\mathcal{F}$ (requiring $\mathcal{F} \neq \emptyset$).
2. **Union ($\bigcup \mathcal{F}$):** $x \in \bigcup \mathcal{F}$ means $\exists A \in \mathcal{F} (x \in A)$ — $x$ need only lie in **at least one** set of $\mathcal{F}$.
3. **Negation:** $x \notin \bigcup \mathcal{F}$ means $\forall A \in \mathcal{F} (x \notin A)$, whereas $x \notin \bigcap \mathcal{F}$ means $\exists A \in \mathcal{F} (x \notin A)$.

---

## 3. Worked Textbook Examples

* **Finite family (Velleman, §2.3 Example 2.3.4, pp. 81–82):** For $\mathcal{F} = \{\{1, 2, 3, 4\}, \{2, 3, 4, 5\}, \{3, 4, 5, 6\}\}$,
  $$
  \bigcap \mathcal{F} = \{3, 4\}, \qquad \bigcup \mathcal{F} = \{1, 2, 3, 4, 5, 6\}.
  $$
* **Logical form & quick check (Velleman, §2.3 Example 2.3.6(2)–(3), pp. 82–84):**
  * $\bigcap \mathcal{F} \not\subseteq \bigcup \mathcal{G}$ expands to $\exists x [\forall A \in \mathcal{F} (x \in A) \land \forall A \in \mathcal{G} (x \notin A)]$.
  * $x \in \mathcal{P}(\bigcup \mathcal{F})$ expands to $\forall y (y \in x \to \exists A \in \mathcal{F} (y \in A))$. For $\mathcal{F} = \{\{1, 2, 3\}, \{2, 3, 4\}, \{3, 4, 5\}\}$ and $x = \{4, 5, 6\}$, this is false without listing the 32 elements of $\mathcal{P}(\bigcup \mathcal{F})$, because $6 \in x$ belongs to no set in $\mathcal{F}$.

:::question[Learner-Generated Example]
Construct a nonempty family $\mathcal{F}$ of three nonempty sets such that $\bigcap \mathcal{F} = \emptyset$ while $\bigcup \mathcal{F} = \{1, 2, 3\}$.
:::

| Operation | Elementhood Test | Negated Membership |
| :--- | :--- | :--- |
| $x \in \bigcap \mathcal{F}$ ($\mathcal{F} \neq \emptyset$) | $\forall A \in \mathcal{F} (x \in A)$ | $\exists A \in \mathcal{F} (x \notin A)$ |
| $x \in \bigcup \mathcal{F}$ | $\exists A \in \mathcal{F} (x \in A)$ | $\forall A \in \mathcal{F} (x \notin A)$ |
