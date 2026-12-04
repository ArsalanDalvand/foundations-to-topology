---
uid: MK-56TX5Q
kind: concept
subtype: type_concept
slug: biconditional-connective
status: canonical
schema_version: 2.0.0
lang: en
title_fa: رابط دوشرطی
title_en: The Biconditional Connective
aliases: []
slogan_fa: 'ترکیب دو شرطی هم‌زمان با معنای اگر و تنها اگر'
slogan_en: 'Combining a conditional and its converse into if and only if'
msc_primary: 03B05
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: understand
bloom_knowledge: conceptual
dok: 2
sources:
  - velleman-3e#Sec1.5:p53-55
authors:
  - human:arsalan-dalvand
created: '2026-12-03T20:06:37Z'
updated: '2026-12-03T20:06:37Z'
rel_requires:
  - conditional-connective
  - contrapositive-law
tags:
  - sentential-logic
  - biconditional
  - stage1-english
---

:::abstract[Motivation and Intuition]
Because a conditional statement $P \to Q$ and its converse $Q \to P$ are not equivalent, mathematics introduces the biconditional connective $\leftrightarrow$ to assert that both directions hold simultaneously. It captures exact characterizations ("if and only if").
:::

---

## 1. Formal Definition and Truth Table

:::definition[The Biconditional Connective]{#definition}
For statements $P$ and $Q$, the :cloze[biconditional statement]{hint="name of the two-way conditional"} $P \leftrightarrow Q$ is an abbreviation for the conjunction

$$
(P \to Q) \land (Q \to P).
$$

By the [[contrapositive-law]], $P \leftrightarrow Q$ is also logically equivalent to $(P \to Q) \land (\neg P \to \neg Q)$. Its truth table (Velleman Figure 1.21) is true precisely when $P$ and $Q$ have the same truth value:

| $P$ | $Q$ | $P \leftrightarrow Q$ |
| :---: | :---: | :---: |
| F | F | T |
| F | T | F |
| T | F | F |
| T | T | T |

:::

---

## 2. Standard Phrasings and Everyday Speech Warning

Because $Q \to P$ reads "$P$ if $Q$" and $P \to Q$ reads "$P$ only if $Q$," the biconditional $P \leftrightarrow Q$ is read in three standard ways (Velleman p. 54):

* "$P$ if and only if $Q$"
* "$P$ :cloze[iff]{hint="standard three-letter mathematical abbreviation"} $Q$"
* "$P$ is a necessary and sufficient condition for $Q$"

In everyday English, speakers often say "if" when they mean "iff"—for example, a parent saying "If you don't eat your dinner, you won't get any dessert" implies dessert follows eating dinner (Velleman p. 55). In mathematics, this blurring is never acceptable: never interpret an if-then statement as a biconditional.

---

## 3. Worked Example (Velleman Example 1.5.4)

1. "The game will be canceled iff it is either raining or snowing" translates to $C \leftrightarrow (R \lor S)$, where $C$ is "The game will be canceled," $R$ is "It is raining," and $S$ is "It is snowing."
2. "Having at least ten people there is a necessary and sufficient condition for the lecture being given" translates to $T \leftrightarrow L$.
3. "If John went to the store then we have some eggs, and if he didn't then we don't" translates literally to $(S \to E) \land (\neg S \to \neg E)$, which is equivalent to $S \leftrightarrow E$.

:::quick-check[True or False: When both $P$ and $Q$ are false, the biconditional $P \leftrightarrow Q$ is true.]{answer="true"}
True. A biconditional $P \leftrightarrow Q$ evaluates to true whenever $P$ and $Q$ share the same truth value, so $(F \leftrightarrow F) \equiv T$.
:::
