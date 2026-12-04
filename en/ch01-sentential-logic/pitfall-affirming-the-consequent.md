---
uid: MK-AW3FDQ
kind: pitfall
subtype: logical_fallacy
slug: pitfall-affirming-the-consequent
status: canonical
schema_version: 2.0.0
lang: en
title_fa: دام اثبات تالی
title_en: Pitfall - Affirming the Consequent
aliases: []
slogan_fa: 'خطای استنتاج مقدم از تالی و جابه‌جایی شرطی با عکس آن'
slogan_en: 'The fallacy of inferring the antecedent from the consequent or reversing only if'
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
  - velleman-3e#Sec1.5:p50-53
authors:
  - human:arsalan-dalvand
created: '2026-12-03T20:06:37Z'
updated: '2026-12-03T20:06:37Z'
rel_requires:
  - conditional-connective
  - contrapositive-law
tags:
  - sentential-logic
  - pitfall
  - converse-fallacy
  - stage1-english
---

:::pitfall[Logical Fallacy - Affirming the Consequent and Converse Confusion]{#pitfall}
* **Invalid Argument Form:** Inferring $P$ from the premises $P \to Q$ and $Q$, or silently replacing a conditional $P \to Q$ with its converse $Q \to P$.
* **Root Cause:** Confusing a conditional with its converse ([[contrapositive-law]]) or misreading "only if" as a backward arrow.
:::

---

## 1. Truth-Table Counterexample (Velleman Figure 1.20)

In the argument form $P \to Q$, $Q$, $\therefore P$, row 2 ($P$ false, $Q$ true) makes both premises true while the conclusion $P$ is false, proving the argument invalid:

| $P$ | $Q$ | $P \to Q$ (Premise) | $Q$ (Premise) | $P$ (Conclusion) |
| :---: | :---: | :---: | :---: | :---: |
| F | F | T | F | F |
| F | T | T | T | F |
| T | F | F | F | T |
| T | T | T | T | T |

---

## 2. Three Classic Counterexamples (Velleman pp. 50–53)

* **Jones Murder/Jail Argument (p. 50):** "If Jones was convicted of murdering Smith, then he will go to jail. Jones will go to jail. Therefore, Jones was convicted of murdering Smith." Even if both premises are true, Jones might be going to jail for robbing a bank or cheating on his income tax.
* **Converse Non-Equivalence (p. 51):** One may accept "If you are a convicted murderer then you are untrustworthy" without accepting its converse, "If you are untrustworthy then you are a convicted murderer."
* **"Only If" Reversal (p. 53):** "You can run for president only if you are a citizen" ($P$ only if $Q$) means "If you are not a citizen, then you cannot run for president" ($\neg Q \to \neg P \equiv P \to Q$), **not** $Q \to P$.

---

## 3. Prevention Checklist

1. Identify the antecedent and consequent explicitly before applying Modus Ponens ([[conditional-connective]]).
2. Translate "$P$ only if $Q$" via $\neg Q \to \neg P$, then apply the [[contrapositive-law]] to get $P \to Q$.

:::quick-check[True or False: From the premises $P \to Q$ and $Q$, it is deductively valid to conclude $P$.]{answer="false"}
False. This is the fallacy of affirming the consequent: when $P$ is false and $Q$ is true, both $P \to Q$ and $Q$ are true while $P$ is false.
:::
