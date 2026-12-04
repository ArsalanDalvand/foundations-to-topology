---
uid: MK-ZVVAG4
kind: assertion
subtype: theorem
slug: theorem-heine-borel
status: canonical
schema_version: 2.0.0
lang: fa
translation_role: translation
translation_status: synced
source_lang: en
source_hash: "sha256:7f3621230bd0"
translators:
  - process:ai-translator/2.0
title_fa: ۲.۴۱ — قضیهٔ هاینه–بورل در فضای اقلیدسی
title_en: 2.41 — Heine-Borel Theorem (Theorem 2.41)
aliases:
  - قضیهٔ ۲.۴۱ رودین
  - قضیهٔ هاینه–بورل
  - Rudin Theorem 2.41
  - Heine-Borel Theorem
slogan_fa: در فضای اقلیدسی، بسته و کران‌دار بودن، فشردگی و خاصیت نقطهٔ حدی برای زیرمجموعه‌های نامتناهی هم‌ارزند
slogan_en: In R^k, closed and bounded, compact, and limit-point compactness are equivalent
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
  - rudin-pma-3e#Sec2.41:p40
authors:
  - human:arsalan-dalvand
created: '2026-12-03T23:03:31Z'
updated: '2026-12-03T23:03:31Z'
rel_requires:
  - theorem-k-cells-are-compact
  - theorem-compact-sets-are-closed
  - infinite-subsets-of-compact-sets
tags:
  - هاینه_بورل
  - فشردگی
  - بسته_و_کران‌دار
  - فشردگی_نقطه_حدی
  - فضای_اقلیدسی
  - رودین
---

:::abstract[پیام محوری و شهود]
بررسی مستقیم **فشردگی** (compactness) از روی پوشش‌های باز به‌ندرت عملی است. قضیهٔ ۲.۴۱ رودین (**قضیهٔ هاینه–بورل**، Heine–Borel theorem) مشخصه‌سازی هندسی کاملی در فضای اقلیدسی $\mathbb{R}^k$ ارائه می‌دهد: زیرمجموعهٔ $E \subseteq \mathbb{R}^k$ فشرده است اگر و تنها اگر بسته و کران‌دار باشد، و به‌طور هم‌ارز اگر و تنها اگر هر زیرمجموعهٔ نامتناهی از $E$ دارای **نقطهٔ حدی** (limit point) در $E$ باشد.
:::

---

## ۱. بیان صوری (قضیهٔ ۲.۴۱ رودین)

:::theorem[مشخصه‌سازی هاینه–بورل برای فشردگی در فضای اقلیدسی]{#statement}
فرض کنید :hyp[$E$ زیرمجموعه‌ای از فضای اقلیدسی $\mathbb{R}^k$ باشد]{#H1}. آنگاه :goal[اگر $E$ یکی از سه خاصیت زیر را داشته باشد، دو خاصیت دیگر را نیز دارد]{#G}:

* (الف) $E$ بسته و کران‌دار است.
* (ب) $E$ فشرده است.
* (پ) هر زیرمجموعهٔ نامتناهی از $E$ در $E$ یک نقطهٔ حدی دارد.

(قضیهٔ ۲.۴۱ رودین، ص. ۴۰؛ هم‌ارزی (الف) و (ب) به قضیهٔ هاینه–بورل معروف است.)
:::

---

## ۲. دامنهٔ اعتبار و رفتار در فضاهای متری عمومی

:::remark[تذکر رودین دربارهٔ فضاهای متری عمومی]{foldable}
بلافاصله پس از قضیهٔ ۲.۴۱ (ص. ۴۰)، رودین خاطرنشان می‌کند که خاصیت‌های (ب) و (پ) در *هر* فضای متری همچنان هم‌ارزند، در حالی که خاصیت (الف) به‌طور کلی (ب) و (پ) را نتیجه **نمی‌دهد**.
:::

* **آنچه در هر فضای متری برقرار می‌ماند:** فشردگی (ب) همواره بسته بودن (بنا بر [[theorem-compact-sets-are-closed|قضیهٔ بسته بودن مجموعه‌های فشرده]]) و کران‌داری (پوشاندن $K$ با گوی‌های $N_1(p)$ برای $p \in K$ زیرپوشش متناهی به دست می‌دهد) را نتیجه می‌دهد، و (ب) بنا بر [[infinite-subsets-of-compact-sets|وجود نقطهٔ حدی برای زیرمجموعه‌های نامتناهی در مجموعهٔ فشرده]] خاصیت (پ) را نتیجه می‌دهد.
* **جایی که ساختار اقلیدسی ناگزیر است:** استلزام $(a) \implies (b)$ بر محصور کردن $E$ درون یک حجرهٔ $k$-بعدی فشرده تکیه دارد ([[theorem-k-cells-are-compact|قضیهٔ فشرده بودن هر حجرهٔ k-بعدی]]). برای مثال‌های نقض ملموس که در آن‌ها بسته و کران‌دار بودن در فضاهای متری غیراقلیدسی فشردگی را نتیجه نمی‌دهد، بنگرید به [[pitfall-closed-bounded-not-compact|دام بسته و کران‌دار بودن بدون فشردگی]].

---

## ۳. برهان صوری

:::proof[برهان کامل صوری]{foldable}
![[proof-heine-borel]]
:::
