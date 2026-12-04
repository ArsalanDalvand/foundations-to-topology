---
uid: MK-9SSPTS
kind: assertion
subtype: theorem
slug: real-field-existence-theorem
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:7e5776a42dc9"
translators:
  - "process:ai-translator/2.0"
title_fa: ۱.۱۹ — قضیهٔ وجود میدان مرتب اعداد حقیقی
title_en: 1.19 — Existence of the Ordered Field of Real Numbers
aliases:
  - قضیه وجود میدان حقیقی
  - قضیه ۱.۱۹ رودین
slogan_fa: وجود میدان مرتب R دارای خاصیت کوچک‌ترین کران بالا و شامل میدان گویاها به‌عنوان زیرمیدان
slogan_en: Existence of an ordered field R with the least-upper-bound property containing Q as a subfield
msc_primary: '26A03'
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
  - rudin-pma-3e#Sec1.19:p8-9
authors:
  - human:arsalan-dalvand
created: '2026-12-03T22:47:29Z'
updated: '2026-12-03T22:47:29Z'
rel_requires:
  - ordered-field-and-order-props
  - theorem-lub-implies-glb
tags:
  - اعداد_حقیقی
  - خاصیت_کوچک‌ترین_کران_بالا
  - میدان_مرتب
  - زیرمیدان
  - رودین
---

:::abstract[پیام محوری و شهود]
اعداد گویا $\mathbb{Q}$ یک میدان مرتب تشکیل می‌دهند ([[ordered-field-and-order-props|میدان مرتب و خواص آن]])، اما [[theorem-irrationality-of-sqrt2|قضیهٔ گنگ بودن جذر دو]] نشان می‌دهد که $\mathbb{Q}$ دارای شکاف‌های ترتیبی است و در خاصیت کوچک‌ترین کران بالا صدق نمی‌کند. قضیهٔ ۱.۱۹ رودین بیان می‌کند که میدان مرتب بزرگ‌تری مانند $\mathbb{R}$ شامل $\mathbb{Q}$ به‌عنوان **زیرمیدان** (subfield) وجود دارد که در آن هر زیرمجموعهٔ ناتهی و از بالا کران‌دار دارای سوپریمم است. این اصل بنیان آنالیز حقیقی است.
:::

---

## ۱. بیان صوری (قضیهٔ ۱.۱۹ رودین)

رودین وجود **میدان حقیقی** (real field) را به‌عنوان قضیهٔ ساختاری محوری دستگاه اعداد حقیقی چنین بیان می‌کند:

:::theorem[وجود میدان حقیقی]{#statement}
:goal[میدان مرتب $\mathbb{R}$ دارای خاصیت کوچک‌ترین کران بالا وجود دارد. علاوه بر این، $\mathbb{R}$ شامل $\mathbb{Q}$ به‌عنوان زیرمیدان است.]{#G} (قضیهٔ ۱.۱۹ رودین، ص ۸.)
:::

در اصطلاح دقیق رودین، اینکه $\mathbb{R}$ شامل $\mathbb{Q}$ به‌عنوان زیرمیدان است، هم‌زمان سه معنا دارد:

1. به لحاظ مجموعه‌ای $\mathbb{Q} \subseteq \mathbb{R}$.
2. عملیات جمع و ضرب در $\mathbb{R}$ هنگام تحدید به عضوهای $\mathbb{Q}$، با عملیات معمولی روی اعداد گویا منطبق‌اند.
3. اعداد گویای مثبت، عضوهای مثبت $\mathbb{R}$ هستند (پس ترتیب روی $\mathbb{R}$ توسیع ترتیب معمولی روی $\mathbb{Q}$ است).

عضوهای $\mathbb{R}$ را **اعداد حقیقی** (real numbers) می‌نامیم.

---

## ۲. پیامدهای ساختاری فوری

با استقرار وجود $\mathbb{R}$، همهٔ خواص عام مجموعه‌های مرتب و میدان‌های مرتب به‌طور خودکار برقرار می‌شوند:

* **خاصیت بزرگ‌ترین کران پایین:** چون $\mathbb{R}$ دارای خاصیت کوچک‌ترین کران بالا است، [[theorem-lub-implies-glb|قضیهٔ هم‌ارزی خاصیت کوچک‌ترین کران بالا و بزرگ‌ترین کران پایین]] تضمین می‌کند که هر زیرمجموعهٔ ناتهی و از پایین کران‌دار از $\mathbb{R}$ دارای بزرگ‌ترین کران پایین (اینفیمم) در $\mathbb{R}$ است.
* **حساب کامل و جبر نامساوی‌ها:** هر قانون جبری از [[field-axioms-and-arithmetic-props|اصول موضوع میدان]] و هر قاعدهٔ علامت و نامساوی از [[ordered-field-and-order-props|خواص میدان مرتب]] در $\mathbb{R}$ برقرار است.
* **یکتایی تا یکریختی:** اگرچه قضیهٔ ۱.۱۹ وجود را بیان می‌کند، هر دو میدان مرتب دارای خاصیت کوچک‌ترین کران بالا به‌عنوان میدان مرتب با هم یکریخت‌اند. بنابراین از میدان حقیقی $\mathbb{R}$ به‌طور یکتا سخن می‌گوییم.

---

## ۳. یادداشت ساخت (تکمیلی اختیاری)

رودین قضیهٔ ۱.۱۹ را در متن اصلی این بخش اثبات نمی‌کند؛ بلکه $\mathbb{R}$ را به‌طور صریح از $\mathbb{Q}$ در پیوست فصل می‌سازد.

:::remark[ساخت بریدگی ددکیند در پیوست رودین]{foldable}
در پیوست فصل ۱ رودین (ص ۱۷ تا ۲۱)، $\mathbb{R}$ به‌عنوان مجموعهٔ همهٔ *بریدگی‌های ددکیند* (Dedekind cuts) در $\mathbb{Q}$ ساخته می‌شود: زیرمجموعه‌های اکید و ناتهی $\alpha \subsetneq \mathbb{Q}$ که از پایین بسته‌اند و بزرگ‌ترین عضو ندارند، و با شمول اکید مجموعه‌ای ($\alpha < \beta \iff \alpha \subsetneq \beta$) مرتب می‌شوند. همان‌طور که برگمن (غلط‌نامهٔ ص ۱۹) یادآور می‌شود، خاصیت ارشمیدسی $\mathbb{Q}$ که در این ساخت به کار می‌رود مقدماتی است و وابستگی دوری به [[archimedean-property-and-density-of-q|خاصیت ارشمیدسی در R]] ندارد.
:::
