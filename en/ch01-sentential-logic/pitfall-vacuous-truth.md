---
uid: MK-RSA4NF
kind: pitfall
subtype: misconception
slug: pitfall-vacuous-truth
status: canonical
schema_version: 2.0.0
lang: en
title_fa: دام درستی تهی
title_en: Pitfall - Vacuous Truth
aliases: []
slogan_fa: 'چرا گزارهٔ شرطی با مقدم نادرست همیشه درست است'
slogan_en: 'Why a conditional with a false antecedent is always true'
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
  - velleman-3e#Sec1.5:p46-50
authors:
  - human:arsalan-dalvand
created: '2026-12-03T20:06:37Z'
updated: '2026-12-03T20:06:37Z'
rel_requires:
  - conditional-connective
tags:
  - sentential-logic
  - pitfall
  - vacuous-truth
  - stage1-english
---

:::pitfall[Misconception - False Antecedent Makes a Conditional False]{#pitfall}
* **Common Mistake:** Assuming that $P \to Q$ should be false (or meaningless) whenever the antecedent $P$ is false, especially when $P$ is false and $Q$ is true.
* **Root Cause:** Treating $P \to Q$ as a causal claim rather than a truth-functional promise that $P$ never occurs without $Q$ (i.e., $\neg(P \land \neg Q)$).
:::

---

## 1. Velleman's Concrete Verification (pp. 46–48)

Consider the mathematical statement "If $x > 2$ then $x^2 > 4$," written $P(x) \to Q(x)$ where $P(x)$ is $x > 2$ and $Q(x)$ is $x^2 > 4$. This conditional must come out true for every real number $x$. Testing three values forces rows 1 and 2 of the truth table in [[conditional-connective]]:

| Test Value | $P(x): x > 2$ | $Q(x): x^2 > 4$ | Truth-Table Row | Required Value of $P(x) \to Q(x)$ |
| :---: | :---: | :---: | :--- | :---: |
| $x = 3$ | T ($3 > 2$) | T ($9 > 4$) | Row 4 ($T \to T$) | T |
| $x = 1$ | F ($1 < 2$) | F ($1 < 4$) | Row 1 ($F \to F$) | T |
| $x = -5$ | F ($-5 < 2$) | T ($25 > 4$) | Row 2 ($F \to T$) | T |

No real number $x$ lands in row 3 ($T \to F$), because you can never have $x > 2$ and $x^2 \le 4$. Saying "$P(x) \to Q(x)$ is always true" means precisely that row 3 never occurs.

---

## 2. Why Changing Row 1 Breaks Deduction (Velleman pp. 49–50)

If we instead set $F \to F$ to $F$, then from the single premise $P \to Q$ alone, $Q$ would be true in every remaining row where $P \to Q$ is true (rows 2 and 4). That would let us deduce "we are out of eggs" merely from "If John didn't go to the store then we're out of eggs," without knowing whether John went to the store.

:::quick-check[True or False: When $x = -5$, the conditional statement "If $x > 2$ then $x^2 > 4$" is true.]{answer="true"}
True. Since the antecedent $-5 > 2$ is false, the conditional statement is vacuously true (and here the consequent $(-5)^2 = 25 > 4$ happens to be true as well).
:::
