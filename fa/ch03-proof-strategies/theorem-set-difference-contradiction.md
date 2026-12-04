---
uid: MK-PJQ2T7
kind: assertion
subtype: theorem
slug: theorem-set-difference-contradiction
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:16d270312200"
translators:
  - "process:ai-translator/2.0"
title_fa: قضیهٔ تفاضل مجموعه‌ها با برهان خلف
title_en: Set Difference Contradiction Theorem
aliases: []
slogan_fa: نتیجه‌گیری عضویت در مجموعه از شمول تفاضل مجموعه‌ها با برهان خلف
slogan_en: Set difference membership theorem proven by contradiction
msc_primary: '03E02'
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
- velleman-3e#Sec3.2:p106-107
authors:
- human:arsalan-dalvand
created: '2026-12-03T20:37:01Z'
updated: '2026-12-03T20:37:01Z'
rel_depends_sig:
- set-intersection-union-and-difference
- subset-and-set-equality
rel_requires:
- strategy-reexpressing-negations-and-contradiction
tags:
- استراتژی‌های_برهان
- برهان_خلف
- تفاضل_مجموعه‌ها
- proof-strategies
- contradiction
- set-difference
---

:::abstract[ایدهٔ اصلی و شهود]
هنگامی که برهان مستقیم در برابر هدفی اتمی مانند $x \in B$ به بن‌بست می‌رسد، فرض نقیض آن ($x \notin B$) و باز کردن تعریف مفروض‌ها می‌تواند تناقضی پنهان را آشکار کند. این قضیهٔ معیار (وِلمن، §۳.۲، مثال ۳.۲.۳، ص ۱۰۶–۱۰۷) نشان می‌دهد چگونه [[set-intersection-union-and-difference|اشتراک، اجتماع و تفاضل مجموعه‌ها]] و [[subset-and-set-equality|زیرمجموعه و برابری مجموعه‌ها]] در بستر [[strategy-reexpressing-negations-and-contradiction|استراتژی بازنویسی نقیض و برهان خلف]] با یکدیگر برهم‌کنش دارند.
:::

---

## ۱. بیان صوری

:::theorem[قضیهٔ تفاضل مجموعه‌ها با برهان خلف]{#statement}
فرض کنید :hyp[$A$، $B$ و $C$ مجموعه باشند]{#H1} و :hyp[$A \setminus B \subseteq C$]{#H2}، و $x$ شیئی کاملاً دلخواه باشد. آنگاه :goal[اگر $x \in A \setminus C$ آنگاه $x \in B$]{#G}:

$$
x \in A \setminus C \to x \in B.
$$
:::

از آنجا که $x$ کاملاً نامشخص است، همین استلزام نقطه‌ای دقیقاً موتور محرکهٔ اثبات شمول عمومی $A \setminus C \subseteq B$ از راه [[strategy-proving-universal-goals|استراتژی اثبات هدف‌های عمومی]] به شمار می‌رود.

---

## ۲. وضعیت عکس قضیه و تحلیل مرزی

* **وضعیت عکس قضیه:** استلزام عکسِ $x \in B \to x \in A \setminus C$ در حالت کلی **نادرست** است.
* **مثال نقض برای عکس قضیه:** قرار دهید $A = \{1\}$، $B = \{1, 2\}$ و $C = \{1\}$. آنگاه $A \setminus B = \emptyset \subseteq C$ است؛ بنابراین هر دو فرض `#H1` و `#H2` برقرارند. به ازای $x = 2$ داریم $x \in B$، اما $x \notin A \setminus C$ زیرا $A \setminus C = \emptyset$.
* **ضرورت فرض `#H2`:** اگر شرط $A \setminus B \subseteq C$ حذف شود، قضیه شکست می‌خورد. قرار دهید $A = \{1\}$، $B = \emptyset$، $C = \emptyset$ و $x = 1$: در این صورت $x \in A \setminus C = \{1\}$، در حالی که $x \notin B$.

---

## ۳. برهان صوری

تحلیل کامل چرک‌نویس استراتژی و برهان خلف گام‌به‌گام در [[proof-set-difference-contradiction|برهان قضیهٔ تفاضل مجموعه‌ها با برهان خلف]] آمده است.

:::proof[برهان صوری کامل]{foldable}
![[proof-set-difference-contradiction]]
:::
