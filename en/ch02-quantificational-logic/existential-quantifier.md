---
uid: MK-E0EK7R
kind: concept
subtype: type_concept
slug: existential-quantifier
status: canonical
schema_version: 2.0.0
lang: en
title_fa: سور وجودی
title_en: Existential Quantifier
aliases: []
slogan_fa: 'بیان وجود دست‌کم یک عضو (∃) یا دقیقاً یک عضو یکتا (∃!) با ویژگی مشخص'
slogan_en: 'Expressing that a predicate holds for at least one element or a unique element'
msc_primary: '03B10'
tracks:
- pure_university
- cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: understand
bloom_knowledge: conceptual
dok: 2
sources:
- velleman-3e#Sec2.1:p58-61
- velleman-3e#Sec2.2:p71-73
authors:
- human:arsalan-dalvand
created: '2026-12-03T20:26:09Z'
updated: '2026-12-03T20:26:09Z'
rel_requires:
- free-and-bound-variables
- truth-sets-and-elementhood-test
- basic-logical-connectives
tags:
- quantificational-logic
- existential-quantifier
- unique-existence
- stage1-english
---

:::abstract[Motivation and Intuition]
Often a mathematical statement does not claim that a property holds universally, but rather that at least one witness exists—for instance, that an equation has a real solution. The existential quantifier $\exists$ (a backward "E" for *exists*) expresses this, and its variant $\exists!$ expresses that a witness is unique (Velleman §2.1, p. 58; §2.2, pp. 71–72).
:::

---

## 1. Formal Definition

:::definition[Existential, Bounded, and Unique Existential Quantifiers]{#definition}
Let $U$ be a universe of discourse and let $P(x)$ be a statement with free variable $x$.

1. **Existential quantifier ($\exists$):** The statement :cloze[$\exists x\, P(x)$]{hint="there exists at least one x in U such that P(x)"} ("There exists an $x$ such that $P(x)$") is true if and only if $P(x)$ is true for at least one $x \in U$, i.e., its truth set is nonempty:
   $$
   \exists x\, P(x) \iff \{x \in U \mid P(x)\} \neq \emptyset.
   $$
2. **Bounded existential quantifier ($\exists x \in A$):** For any subset $A \subseteq U$ (Velleman §2.2, p. 72):
   $$
   \exists x \in A\, P(x) \iff \exists x\,(x \in A \land P(x)).
   $$
3. **Unique existential quantifier ($\exists!$):** The statement $\exists! x\, P(x)$ ("There is a unique $x$ such that $P(x)$" or "There is exactly one $x$ such that $P(x)$") abbreviates (Velleman §2.2, pp. 71–72):
   $$
   \exists! x\, P(x) \iff \exists x\,\bigl(P(x) \land \neg \exists y\,(P(y) \land y \neq x)\bigr).
   $$
:::

Just like $\forall x$, the quantifiers $\exists x$ and $\exists! x$ bind $x$ and apply only to the formula immediately following them (Velleman p. 60). Unlike bounded $\forall$, if $A = \emptyset$ then $\exists x \in A\, P(x)$ is always **false**, regardless of $P(x)$ (Velleman p. 73).

---

## 2. Quick Litmus Test

1. **Witness check:** Can you exhibit at least one element $a \in U$ making $P(a)$ true? One witness suffices to verify $\exists x\, P(x)$.
2. **Restricted-domain connective:** Bounded existential statements use **conjunction** ($\exists x\,(x \in A \land P(x))$), whereas bounded universal statements use the conditional ($\forall x\,(x \in A \to P(x))$).
3. **Uniqueness check:** To verify $\exists! x\, P(x)$, you need both existence (at least one $x$ satisfies $P(x)$) and uniqueness (no $y \neq x$ satisfies $P(y)$).

---

## 3. Canonical Examples and Comparison

* **Canonical examples (Velleman, Examples 2.1.1, 2.1.2, and 2.2.2, pp. 59–61, 71–72):**
  * $\exists x\,(x^2 - 2x + 3 = 0)$ over $\mathbb{R}$ is **false**, since the equation has no real solutions.
  * $\exists x\,(M(x) \land B(x))$ over all people ("There is at least one man who has brown hair") is **true**.
  * "Someone didn't do the homework" translates as $\exists x\,\neg H(x)$, and "Nobody's perfect" as $\neg \exists x\, P(x)$.
  * "John likes exactly one person" translates as $\exists! x\, L(j, x)$, abbreviating $\exists x\,(L(j, x) \land \neg \exists y\,(L(j, y) \land y \neq x))$.

| Feature | $\exists x \in A\, P(x)$ | $\forall x \in A\, P(x)$ |
| :--- | :--- | :--- |
| Unbounded expansion | $\exists x\,(x \in A \land P(x))$ | $\forall x\,(x \in A \to P(x))$ |
| Truth-set condition | $\{x \in A \mid P(x)\} \neq \emptyset$ | $\{x \in A \mid P(x)\} = A$ |
| Value when $A = \emptyset$ | Always **false** | Always **true** (vacuously) |

:::question[Learner-Generated Example]
Give a predicate $P(x)$ over $\mathbb{R}$ for which $\exists x\, P(x)$ is true while $\exists! x\, P(x)$ is false.
:::
