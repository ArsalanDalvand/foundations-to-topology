---
uid: MK-72N49E
kind: concept
subtype: type_concept
slug: basic-logical-connectives
status: canonical
schema_version: 2.0.0
lang: en
title_fa: رابط‌های منطقی پایه
title_en: Basic Logical Connectives
aliases: []
slogan_fa: رابط‌های منطقی پایه
slogan_en: Basic Logical Connectives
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
- velleman-3e#Sec1.1:p10-14
authors:
- human:arsalan-dalvand
created: '2026-12-03T20:06:37Z'
updated: '2026-12-03T20:06:37Z'
rel_requires:
- deductive-validity-and-logical-form
tags: []
---

:::abstract[Symbols for combining statements]
To analyze arguments we use letters for unambiguous statements that are either true or false, and connective symbols for the words that combine them. Reading a statement's logical form requires attention to meaning, not word-by-word translation.
:::

---

## 1. Definition

:::definition[Connective symbols]{#definition}
For statements $P$ and $Q$, the symbols $\lor$, $\land$, $\neg$ stand for the words *or*, *and*, *not*. The statement $P \lor Q$ is the :cloze[disjunction]{hint="or"} of $P$ and $Q$, $P \land Q$ is their :cloze[conjunction]{hint="and"}, and $\neg P$ is the :cloze[negation]{hint="not"} of $P$.
:::

The symbol $\neg$ applies only to the statement immediately after it, so $\neg P \land Q$ means $(\neg P) \land Q$, not $\neg(P \land Q)$.

---

## 2. Analyzing logical form

Velleman's Example 1.1.2(3): "Either Bill is at work and Jane isn't, or Jane is at work and Bill isn't." With $B$ for "Bill is at work" and $J$ for "Jane is at work":

$$
(B \land \neg J) \lor (J \land \neg B)
$$

Parentheses indicate unambiguously which statements are combined.

---

## 3. Words versus symbols

* The symbols do not match every English use: in "John and Bill are friends", *and* does not combine two statements.
* $\land$ and $\lor$ go between two statements; $\neg$ goes before one. Strings such as $P \neg \land Q$ are not well-formed formulas.
* *But* often means *and*. Conversely, "Rain and snow are the only two possibilities" expresses a disjunction.
* Logic hides in notation: $3 \le \pi$ means $(3 < \pi) \lor (3 = \pi)$, and $3 \le \pi < 4$ means $[(3 < \pi) \lor (3 = \pi)] \land (\pi < 4)$.

:::quick-check[Does "John and Bill are friends" use a sentential conjunction between two statements?]{answer="false"}
No. Here *and* joins two nouns rather than two statements, so $\land$ cannot represent it (Velleman, p. 12).
:::

Next: [[truth-tables-and-tautologies]].
