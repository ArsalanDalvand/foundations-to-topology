---
uid: MK-AW3FDQ
kind: pitfall
subtype: logical_fallacy
slug: pitfall-affirming-the-consequent
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:b79cc94c4d8b"
translators:
  - "process:ai-translator/2.0"
title_fa: "دام اثبات تالی"
title_en: "Pitfall - Affirming the Consequent"
aliases: []
slogan_fa: "خطای استنتاج مقدم از تالی و جابه‌جایی گزارهٔ شرطی با عکس آن"
slogan_en: "The fallacy of inferring the antecedent from the consequent or reversing only if"
msc_primary: '03B05'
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
  - منطق_گزاره‌ای
  - دام_آموزشی
  - مغالطه_عکس
---

:::pitfall[مغالطهٔ منطقی — اثبات تالی و خلط شرطی با عکس آن]{#pitfall}
* **صورت استدلال نامعتبر:** استنتاج $P$ از مقدمات $P \to Q$ و $Q$، یا جایگزینی بی‌سروصدای یک گزارهٔ شرطی $P \to Q$ با **عکس** (converse) آن یعنی $Q \to P$.
* **ریشهٔ خطا:** یکی پنداشتن گزارهٔ شرطی با عکس آن ([[contrapositive-law|قانون عکس نقیض]]) یا برداشت نادرست از ترکیب «تنها اگر» (only if) به‌صورت فلش وارونه.
:::

---

## ۱. مثال نقض با جدول ارزش (شکل ۱.۲۰ وِلمن)

در صورت استدلال $P \to Q$، $Q$، $\therefore P$، ردیف دوم ($P$ نادرست و $Q$ درست) هر دو مقدمه را درست می‌کند، در حالی که نتیجهٔ $P$ نادرست است؛ این ردیف نامعتبر بودن استدلال را اثبات می‌کند:

| $P$ | $Q$ | $P \to Q$ (مقدمه) | $Q$ (مقدمه) | $P$ (نتیجه) |
| :---: | :---: | :---: | :---: | :---: |
| F | F | T | F | F |
| F | T | T | T | F |
| T | F | F | F | T |
| T | T | T | T | T |

---

## ۲. سه مثال نقض کلاسیک (وِلمن، صص ۵۰–۵۳)

* **استدلال قتل و زندان جونز (ص ۵۰):** «اگر جونز به قتل اسمیت محکوم شود، به زندان می‌رود. جونز به زندان می‌رود. پس جونز به قتل اسمیت محکوم شده است.» حتی اگر هر دو مقدمه درست باشند، ممکن است جونز به‌جرم سرقت بانک یا فرار مالیاتی به زندان برود.
* **ناهم‌ارزی با عکس شرطی (ص ۵۱):** می‌توان گزارهٔ «اگر قاتل محکوم باشی، غیرقابل اعتماد هستی» را پذیرفت، بی‌آنکه عکس آن یعنی «اگر غیرقابل اعتماد باشی، قاتل محکوم هستی» درست باشد.
* **وارونه‌خوانی «تنها اگر» (ص ۵۳):** «تنها اگر شهروند باشی می‌توانی نامزد ریاست‌جمهوری شوی» ($P$ تنها اگر $Q$) یعنی «اگر شهروند نباشی، نمی‌توانی نامزد شوی» ($\neg Q \to \neg P \equiv P \to Q$)، **نه** $Q \to P$.

---

## ۳. فهرست بازبینی برای پیشگیری

1. پیش از به‌کارگیری قیاس استثنایی (وضع مقدم، بنگرید به [[conditional-connective|رابط شرطی]])، **مقدم** (antecedent) و **تالی** (consequent) را به‌صراحت مشخص کنید.
2. عبارت «$P$ تنها اگر $Q$» را نخست به $\neg Q \to \neg P$ برگردانید و سپس با [[contrapositive-law|قانون عکس نقیض]] به $P \to Q$ برسید.

:::quick-check[درست یا نادرست: از مقدمات $P \to Q$ و $Q$، استنتاج $P$ از نظر استنتاجی معتبر است.]{answer="false"}
نادرست است. این همان مغالطهٔ تصدیق تالی است؛ اگر $P$ نادرست و $Q$ درست باشد، هر دو مقدمهٔ $P \to Q$ و $Q$ درست‌اند در حالی که نتیجهٔ $P$ نادرست است.
:::
