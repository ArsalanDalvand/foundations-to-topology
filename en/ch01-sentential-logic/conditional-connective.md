---
uid: MK-ARZFAM
kind: concept
subtype: type_concept
slug: conditional-connective
status: canonical
schema_version: 2.0.0
lang: en
title_fa: رابط شرطی
title_en: The Conditional Connective
aliases: []
slogan_fa: 'بیان پیوند منطقی اگر P آنگاه Q و قاعدهٔ قیاس استثنایی'
slogan_en: 'Expressing if-then implication and validating Modus Ponens'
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
  - velleman-3e#Sec1.5:p45-53
authors:
  - human:arsalan-dalvand
created: '2026-12-03T20:06:37Z'
updated: '2026-12-03T20:06:37Z'
rel_requires:
  - basic-logical-connectives
  - truth-tables-and-tautologies
tags:
  - sentential-logic
  - conditional
  - stage1-english
---

:::abstract[Motivation and Intuition]
Mathematical theorems overwhelmingly assert that one property guarantees another. Velleman introduces the conditional connective $\to$ in Section 1.5 to formalize "if-then" statements and explain why arguments such as "If today is Sunday, then I don't have to go to work; today is Sunday; therefore, I don't have to go to work" are deductively valid.
:::

---

## 1. Formal Definition and Truth Table

:::definition[The Conditional Connective]{#definition}
For statements $P$ and $Q$, the :cloze[conditional statement]{hint="name of the compound statement"} $P \to Q$ represents "If $P$ then $Q$," where $P$ is the :cloze[antecedent]{hint="the if-clause"} and $Q$ is the :cloze[consequent]{hint="the then-clause"}. Its truth value is defined by Velleman's Figure 1.17: $P \to Q$ is false if and only if $P$ is true and $Q$ is false.

| $P$ | $Q$ | $P \to Q$ |
| :---: | :---: | :---: |
| F | F | T |
| F | T | T |
| T | F | F |
| T | T | T |

:::

For the justification of the two rows where $P$ is false, see [[pitfall-vacuous-truth]]. For equivalent rewritings of $P \to Q$, see [[conditional-laws]] and [[contrapositive-law]].

---

## 2. Modus Ponens (Velleman Figure 1.19)

The Sunday-work argument has the logical form $P \to Q$, $P$, $\therefore Q$ (**Modus Ponens**). Both premises are simultaneously true only in row 4 of Figure 1.19, where the conclusion $Q$ is also true, confirming deductive validity.

| $P$ | $Q$ | $P \to Q$ (Premise) | $P$ (Premise) | $Q$ (Conclusion) |
| :---: | :---: | :---: | :---: | :---: |
| F | F | T | F | F |
| F | T | T | F | T |
| T | F | F | T | F |
| T | T | T | T | T |

---

## 3. Six Standard Mathematical Phrasings

In mathematics, $P \to Q$ appears in six equivalent verbal forms (Velleman pp. 45, 52–53):

1. If $P$ then $Q$.
2. $P$ implies $Q$.
3. $Q$, if $P$.
4. $P$ only if $Q$.
5. $P$ is a sufficient condition for $Q$.
6. $Q$ is a necessary condition for $P$.

---

## 4. Worked Example (Velleman Example 1.5.3)

Let $T$ stand for "At least ten people are there" and $L$ stand for "The lecture will be given."

* "If at least ten people are there, then the lecture will be given" $\leadsto T \to L$.
* "The lecture will be given only if at least ten people are there" $\leadsto L \to T$ (since $\neg T \to \neg L \equiv L \to T$).
* "The lecture will be given if at least ten people are there" $\leadsto T \to L$.
* "Having at least ten people there is a sufficient condition for the lecture being given" $\leadsto T \to L$.
* "Having at least ten people there is a necessary condition for the lecture being given" $\leadsto L \to T$.

:::quick-check[True or False: The statement "$Q$ is a necessary condition for $P$" translates to $Q \to P$.]{answer="false"}
False. Saying "$Q$ is necessary for $P$" means $P$ cannot hold without $Q$, so it translates to $P \to Q$ (whereas $Q \to P$ says "$Q$ is sufficient for $P$").
:::
