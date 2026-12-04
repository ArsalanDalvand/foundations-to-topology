---
uid: MK-V7ZTP2
kind: assertion
subtype: theorem
slug: theorem-compact-sets-are-closed
status: canonical
schema_version: 2.0.0
lang: fa
translation_role: translation
translation_status: synced
source_lang: en
source_hash: "sha256:05e32066010d"
translators:
  - process:ai-translator/2.0
title_fa: ۲.۳۴ — قضیهٔ بسته بودن مجموعه‌های فشرده
title_en: 2.34 — Theorem Compact Sets Are Closed (Theorem 2.34)
aliases:
  - قضیهٔ ۲.۳۴ رودین
  - زیرمجموعه‌های فشرده بسته‌اند
  - Rudin Theorem 2.34
  - Compact Subsets Are Closed
slogan_fa: هر زیرمجموعهٔ فشرده از یک فضای متری لزوماً بسته است
slogan_en: Every compact subset of a metric space is closed.
msc_primary: '54D30'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: understand
bloom_knowledge: conceptual
dok: 2
verification_tier: L0_schema
sources:
  - rudin-pma-3e#Sec2.34:p37
authors:
  - human:arsalan-dalvand
created: '2026-12-03T23:03:31Z'
updated: '2026-12-03T23:03:31Z'
rel_requires:
  - open-covers-and-compact-sets
  - neighborhoods-limit-points-and-open-closed-sets
  - open-closed-duality-and-arbitrary-unions
tags:
  - فشردگی
  - مجموعه_بسته
  - فضای_متری
  - رودین
---

:::abstract[پیام محوری و شهود]
هر زیرمجموعهٔ **فشرده** (compact) از یک فضای متری به‌طور خودکار **بسته** (closed) است. به بیان شهودی، فشردگی مانع از آن می‌شود که مجموعه هیچ‌یک از نقاط مرزی یا نقاط حدی خود را کم داشته باشد: هر نقطهٔ بیرونی $p \notin K$ را می‌توان با همسایگی‌های مجزا از تک‌تک نقاط $K$ جدا کرد و با استخراج زیرپوشش متناهی، این جداسازی‌ها را در یک همسایگی واحد از $p$ مجزا از $K$ ترکیب نمود.
:::

---

## ۱. بیان صوری (قضیهٔ ۲.۳۴ رودین)

:::theorem[زیرمجموعه‌های فشرده در فضاهای متری بسته‌اند]{#statement}
فرض کنید :hyp[$X$ یک فضای متری باشد]{#H1} و :hyp[$K \subseteq X$ زیرمجموعه‌ای فشرده از $X$ باشد]{#H2}. آنگاه :goal[$K$ در $X$ بسته است]{#G} (قضیهٔ ۲.۳۴ رودین، ص. ۳۷).
:::

---

## ۲. عکس قضیه و مرز اعتبار

* **وضعیت عکس قضیه:** در حالت کلی نادرست است. یک زیرمجموعهٔ بسته از فضای متری لزوماً فشرده نیست.
* **مثال‌های نقض:** هر دو مجموعهٔ $\mathbb{R}$ و $\mathbb{Z}$ در $\mathbb{R}$ بسته‌اند، اما هیچ‌یک فشرده نیستند؛ زیرا پوشش باز $\{(-n, n) \mid n \in \mathbb{N}\}$ زیرپوشش متناهی ندارد. حتی مجموعه‌های بسته و کران‌دار در یک فضای متری دلخواه نیز لزوماً فشرده نیستند (بنگرید به [[pitfall-closed-bounded-not-compact|دام بسته و کران‌دار بودن بدون فشردگی]]).
* **عکس‌های جزئی:** در فضای اقلیدسی $\mathbb{R}^k$، افزودن شرط کران‌داری عکس قضیه را برقرار می‌کند ([[theorem-heine-borel|قضیهٔ هاینه–بورل]]). همچنین درون هر مجموعهٔ فشردهٔ $K$، هر زیرمجموعهٔ بسته فشرده است ([[closed-subsets-of-compact-sets|فشرده بودن زیرمجموعه‌های بسته از مجموعهٔ فشرده]]).

---

## ۳. برهان صوری

:::proof[برهان کامل صوری]{foldable}
![[proof-compact-sets-are-closed]]
:::
