---
uid: MK-T8EKSV
kind: assertion
subtype: theorem
slug: theorem-connected-subsets-of-r
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:3ff7c7889032"
translators:
  - "process:ai-translator/2.0"
title_fa: "۲.۴۷ — قضیهٔ مشخصه‌سازی زیرمجموعه‌های همبند خط حقیقی"
title_en: "2.47 — Theorem Connected Subsets of R Are Intervals (Theorem 2.47)"
aliases:
  - "قضیهٔ ۲.۴۷ رودین"
  - "زیرمجموعه‌های همبند خط حقیقی"
slogan_fa: "زیرمجموعه‌ای از اعداد حقیقی همبند است اگر و تنها اگر خاصیت میانی بازه‌ها را داشته باشد"
slogan_en: "A subset E of R is connected iff whenever x, y in E and x < z < y, then z in E"
msc_primary: '54D05'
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
  - rudin-pma-3e#Sec2.47:p43
authors:
  - human:arsalan-dalvand
created: '2026-12-03T23:03:31Z'
updated: '2026-12-03T23:03:31Z'
rel_requires:
  - separated-sets-and-connectedness
tags:
  - همبندی
  - بازه‌ها
  - تام_بودن
  - خط_حقیقی
  - رودین
---

:::abstract[پیام اصلی و شهود]
در یک فضای متری عمومی، بررسی همبندی یک مجموعه نیازمند آزمودن همهٔ تجزیه‌های ممکن به زیرمجموعه‌های جداشده است ([[separated-sets-and-connectedness|مجموعه‌های جداشده و همبندی]]). قضیهٔ ۲.۴۷ رودین آشکار می‌کند که روی خط حقیقی $\mathbb{R}^1$، همبندی به یک ویژگی ترتیبی ساده فروکاسته می‌شود: یک زیرمجموعه همبند است اگر و تنها اگر هیچ شکافی نداشته باشد — یعنی اگر و تنها اگر بازه باشد.
:::

---

## ۱. بیان صوری (قضیهٔ ۲.۴۷ رودین)

:::theorem[مشخصه‌سازی زیرمجموعه‌های همبند خط حقیقی]{#statement}
فرض کنید :hyp[$E$ زیرمجموعه‌ای از خط حقیقی $\mathbb{R}^1$ باشد]{#H1}. آنگاه :goal[$E$ همبند است اگر و تنها اگر دارای ویژگی زیر باشد: هرگاه $x \in E$، $y \in E$ و $x < z < y$، آنگاه $z \in E$]{#G} (قضیهٔ ۲.۴۷ رودین، صص ۴۲–۴۳).
:::

---

## ۲. معنای هندسی و نقش تام بودن خط حقیقی

* **فهرست کامل زیرمجموعه‌های همبند $\mathbb{R}^1$:** زیرمجموعه‌های دارای خاصیت میانی دقیقاً عبارت‌اند از مجموعهٔ تهی $\emptyset$، تک‌عضوی‌ها $\{a\}$، بازه‌های کران‌دار $(a, b)$، $[a, b]$، $[a, b)$، $(a, b]$، نیم‌خط‌ها $(-\infty, b)$، $(-\infty, b]$، $(a, \infty)$، $[a, \infty)$، و خود $\mathbb{R}^1$.
* **چرا تام بودن $\mathbb{R}$ ضروری است ($H1$):** برهان قضیه بر [[closure-of-a-set-and-supremum-membership|قضیهٔ ۲.۲۸ رودین]] تکیه دارد که از خاصیت کوچک‌ترین کران بالای $\mathbb{R}$ ([[real-field-existence-theorem|قضیهٔ وجود میدان مرتب اعداد حقیقی]]) بهره می‌برد. در زیرفضای متری ناتام $\mathbb{Q}$، کل فضا در خاصیت میانی درون $\mathbb{Q}$ صدق می‌کند، اما $\mathbb{Q}$ ناهمبند است زیرا $\mathbb{Q} \cap (-\infty, \sqrt{2})$ و $\mathbb{Q} \cap (\sqrt{2}, \infty)$ در $\mathbb{Q}$ ناتهی و جداشده هستند.
* **پل به حساب دیفرانسیل و انتگرال:** قضیهٔ ۲.۴۷ در کنار این واقعیت که تصویر پیوستهٔ مجموعه‌های همبند همبند است، موتور توپولوژیکی قضیهٔ مقدار میانی را می‌سازد.

---

## ۳. برهان صوری

:::proof[برهان صوری کامل]{foldable}
![[proof-connected-subsets-of-r]]
:::

:::tip[تمرین‌های قابل حل تا اینجا]
با پایان این قضیه کل بدنهٔ نظری فصل ۲ رودین کامل می‌شود! اکنون تمرین‌های همبندی [[rudin-ch2-ex-19]]، [[rudin-ch2-ex-20]] و [[rudin-ch2-ex-21]] را حل کنید، سپس نمای کلی تمرین‌ها را در [[ch08-rudin-ch2-exercises-hub]] ببینید و آزمون [[ch08-mock-midterm-exam]] را بدهید.
:::
