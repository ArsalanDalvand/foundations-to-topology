---
uid: MK-TGYK1C
kind: assertion
subtype: theorem
slug: theorem-contrapositive-real-inequality
status: canonical
schema_version: 2.0.0
lang: en
title_fa: قضیه نابرابری حقیقی با عکس نقیض
title_en: Contrapositive Real Inequality Theorem
aliases: []
slogan_fa: 'برای اعداد حقیقی با شرط $a > b$، اگر $ac \le bc$ آنگاه $c \le 0$'
slogan_en: 'For real numbers with a > b, if ac <= bc then c <= 0, proved via contrapositive'
msc_primary: '03B05'
tracks:
- pure_university
- cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: understand
bloom_knowledge: conceptual
dok: 2
verification_tier: L0_schema
sources:
- velleman-3e#Sec3.1:p97
authors:
- human:arsalan-dalvand
created: '2026-12-03T20:37:01Z'
updated: '2026-12-03T20:37:01Z'
rel_depends_sig:
- conditional-connective
rel_requires:
- strategy-proof-by-contrapositive
tags:
- proof-strategies
- contrapositive
- real-inequality
- stage1-english
---

:::abstract[Core Message and Intuition]
This theorem from Velleman §3.1 (Example 3.1.3, p. 97) is the canonical illustration of [[strategy-proof-by-contrapositive]]. Reversing the conditional goal turns an awkward multiplication inequality $ac \le bc$ into the clean positive assumption $c > 0$, making the deduction from $a > b$ immediate.
:::

---

## 1. Formal Statement

:::theorem[Contrapositive Real Inequality Theorem]{#statement}
Suppose :hyp[$a, b, c \in \mathbb{R}$]{#H1} and :hyp[$a > b$]{#H2}. Then :goal[if $ac \le bc$ then $c \le 0$]{#G} (Velleman §3.1, Example 3.1.3, p. 97).
:::

---

## 2. Converse and Hypothesis Necessity

* **Converse status:** Under the standing hypotheses $a, b, c \in \mathbb{R}$ and $a > b$, the converse (*if $c \le 0$ then $ac \le bc$*) also holds: multiplying $a > b$ by $c < 0$ reverses the inequality to $ac < bc$, and $c = 0$ gives $0 \le 0$.
* **Necessity of $a > b$:** Dropping hypothesis $H2$ falsifies the theorem. For example, $a = 1$, $b = 2$, and $c = 1$ satisfy $ac = 1 \le 2 = bc$, yet $c = 1 > 0$.

---

## 3. Formal Proof

:::proof[Complete Formal Proof]{foldable}
![[proof-contrapositive-real-inequality]]
:::
