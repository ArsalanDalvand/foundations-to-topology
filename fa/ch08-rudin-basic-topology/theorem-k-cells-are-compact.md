---
uid: MK-P3KJCS
kind: assertion
subtype: theorem
slug: theorem-k-cells-are-compact
status: canonical
schema_version: 2.0.0
lang: fa
translation_role: translation
translation_status: synced
source_lang: en
source_hash: "sha256:d8c57815cde2"
translators:
  - process:ai-translator/2.0
title_fa: ۲.۴۰ — قضیهٔ فشرده بودن هر حجرهٔ k-بعدی در فضای اقلیدسی
title_en: 2.40 — Every k-Cell Is Compact (Theorem 2.40)
aliases:
  - قضیهٔ ۲.۴۰ رودین
  - فشردگی حجره‌های k-بعدی
  - Rudin Theorem 2.40
  - Compactness of k-Cells
slogan_fa: هر حجرهٔ k-بعدی بسته در فضای اقلیدسی یک مجموعهٔ فشرده است
slogan_en: Every closed k-cell in R^k is compact
msc_primary: '54D30'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: understand
bloom_knowledge: conceptual
dok: 3
verification_tier: L0_schema
sources:
  - rudin-pma-3e#Sec2.40:p39-40
authors:
  - human:arsalan-dalvand
created: '2026-12-03T23:03:31Z'
updated: '2026-12-03T23:03:31Z'
rel_requires:
  - open-covers-and-compact-sets
  - nested-intervals-and-k-cells
tags:
  - حجره_k_بعدی
  - فشردگی
  - هاینه_بورل
  - فضای_اقلیدسی
  - رودین
---

:::abstract[پیام محوری و شهود]
هر مجموعهٔ متناهی به‌طور بدیهی **فشرده** (compact) است ([[open-covers-and-compact-sets|پوشش‌های باز و مجموعه‌های فشرده]])، اما اثبات فشرده بودن حتی یک زیرمجموعهٔ نامتناهی از $\mathbb{R}^k$ به استدلالی مبتنی بر تام بودن اعداد حقیقی نیاز دارد. قضیهٔ ۲.۴۰ رودین این گام بنیادین را برمی‌دارد: هر **حجرهٔ $k$-بعدی** بستهٔ $I = \prod_{j=1}^{k} [a_j, b_j]$ فشرده است و مستقیماً راه را برای [[theorem-heine-borel|قضیهٔ هاینه–بورل]] و [[theorem-weierstrass-bolzano|قضیهٔ وایرشتراس]] می‌گشاید.
:::

---

## ۱. بیان صوری (قضیهٔ ۲.۴۰ رودین)

:::theorem[هر حجرهٔ k-بعدی فشرده است]{#statement}
فرض کنید :hyp[$k$ عددی صحیح و مثبت و $I \subseteq \mathbb{R}^k$ یک حجرهٔ $k$-بعدی شامل همهٔ نقاط $\mathbf{x} = (x_1, \dots, x_k)$ با شرط $a_j \le x_j \le b_j$ ($1 \le j \le k$) باشد]{#H1}. آنگاه :goal[$I$ فشرده است]{#G} (قضیهٔ ۲.۴۰ رودین، ص. ۳۹).
:::

---

## ۲. عکس قضیه و شرایط مرزی

* **وضعیت عکس قضیه:** نادرست است. یک زیرمجموعهٔ فشرده از $\mathbb{R}^k$ لزوماً حجرهٔ $k$-بعدی نیست (برای نمونه، مجموعه‌های متناهی، گوی‌های بستهٔ اقلیدسی و مجموعهٔ کانتور). با این حال، بنا بر [[theorem-heine-borel|قضیهٔ هاینه–بورل]]، هر زیرمجموعهٔ فشرده از $\mathbb{R}^k$ زیرمجموعه‌ای بسته از یک حجرهٔ $k$-بعدی است.
* **چرا بسته بودن حجره ضروری است:** یک حجرهٔ $k$-بعدی باز $\prod_{j=1}^{k} (a_j, b_j)$ با $a_j < b_j$ در $\mathbb{R}^k$ بسته نیست و بنابراین بنا بر [[theorem-compact-sets-are-closed|قضیهٔ بسته بودن مجموعه‌های فشرده]] (قضیهٔ ۲.۳۴ رودین) نمی‌تواند فشرده باشد.
* **نقش در نظریه:** چون هر زیرمجموعهٔ کران‌دار از $\mathbb{R}^k$ را می‌توان درون یک حجرهٔ $k$-بعدی به اندازهٔ کافی بزرگ محصور کرد، قضیهٔ ۲.۴۰ مجموعه‌های بسته و کران‌دار را به زیرمجموعه‌های بسته از یک مجموعهٔ فشرده تبدیل می‌کند و بلافاصله [[theorem-heine-borel|قضیهٔ هاینه–بورل]] را به دست می‌دهد.

---

## ۳. برهان صوری

:::proof[برهان کامل صوری]{foldable}
![[proof-k-cells-are-compact]]
:::
