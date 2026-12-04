---
uid: MK-E1XF3Q
kind: assertion
subtype: theorem
slug: theorem-irrationality-of-sqrt2
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:5456bdf498e6"
translators:
  - "process:ai-translator/2.0"
title_fa: ۱.۱–۱.۲ — قضیهٔ گنگ بودن جذر دو و فقدان کران گویا
title_en: 1.1–1.2 — Irrationality of sqrt(2) and Gaps in the Rationals
aliases:
  - گنگ بودن جذر دو
  - مثال ۱.۱ رودین
slogan_fa: هیچ عدد گویایی با مربع برابر دو وجود ندارد و مجموعه‌های متناظر در گویاها فاقد ماکزیمم و مینیمم‌اند
slogan_en: 'No rational number satisfies $p^2 = 2$, exposing order gaps in $\mathbb{Q}$.'
msc_primary: '26A03'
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
  - rudin-pma-3e#Sec1.1-1.2:p1-2
authors:
  - human:arsalan-dalvand
created: '2026-12-03T22:47:29Z'
updated: '2026-12-03T22:47:29Z'
rel_requires:
  - strategy-reexpressing-negations-and-contradiction
tags:
  - گنگ_بودن
  - اعداد_گویا
  - شکاف‌های_ترتیبی
  - رودین
---

:::abstract[پیام محوری و شهود]
آنالیز به دستگاه عددی نیاز دارد که در آن دنباله‌های همگرا دارای حدهای خوش‌تعریف باشند. رودین بررسی اعداد حقیقی را با نشان دادن ناکارآمدی دستگاه **اعداد گویا** (rational numbers) $\mathbb{Q}$ هم از نظر جبری و هم از نظر ترتیبی آغاز می‌کند: هیچ عدد گویای $p$ در $p^2 = 2$ صدق نمی‌کند و اعداد گویا پیرامون $\sqrt{2}$ (عددی **گنگ** یا اصم، irrational) به شکافی بدون بزرگ‌ترین عدد گویای پایینی و بدون کوچک‌ترین عدد گویای بالایی تقسیم می‌شوند.
:::

---

## ۱. بیان صوری (مثال ۱.۱ رودین)

در سراسر این مطالعهٔ دستگاه‌های عددی، $\mathbb{Q}$ مجموعهٔ همهٔ اعداد گویا را نشان می‌دهد؛ یعنی اعدادی به شکل $m/n$ که در آن $m$ و $n$ اعداد صحیح و $n \neq 0$ هستند (تعریف ۱.۴ رودین، ص ۳).

:::theorem[گنگ بودن جذر دو و شکاف‌های ترتیبی در اعداد گویا]{#statement}
فرض کنید :hyp[$\mathbb{Q}$ مجموعهٔ اعداد گویا با حساب و ترتیب معمولی خود باشد]{#H1}، و قرار دهید :hyp[$A = \{p \in \mathbb{Q} \mid p > 0,\ p^2 < 2\}$ و $B = \{p \in \mathbb{Q} \mid p > 0,\ p^2 > 2\}$]{#H2}. آنگاه :goal[معادلهٔ $p^2 = 2$ برای هیچ عدد گویای $p \in \mathbb{Q}$ برقرار نیست، مجموعهٔ $A$ بزرگ‌ترین عضو ندارد، و مجموعهٔ $B$ کوچک‌ترین عضو ندارد]{#G} (مثال ۱.۱ رودین، ص ۲).
:::

به‌طور صریح‌تر، نتیجهٔ دوم بیان می‌کند که برای هر $p \in A$ عددی گویا مانند $q \in A$ با $p < q$ وجود دارد، و برای هر $p \in B$ عددی گویا مانند $q \in B$ با $q < p$ وجود دارد.

---

## ۲. شکاف‌های ترتیبی در اعداد گویا (تذکر ۱.۲ رودین)

مجموعه‌های $A$ و $B$ همهٔ اعداد گویای مثبت را به دو بخش ناتهی افراز می‌کنند به‌گونه‌ای که هر عضو $A$ اکیداً کوچک‌تر از هر عضو $B$ است.

* **چگالی ترتیبی مانع شکاف نمی‌شود:** میان هر دو عدد گویای متمایز $r < s$، نقطهٔ میانی $(r + s)/2$ گویا است و در $r < (r + s)/2 < s$ صدق می‌کند. با این حال، $\mathbb{Q}$ همچنان دارای شکاف‌های ترتیبی مانند بریدگی $(A, B)$ در محل $\sqrt{2}$ است.
* **تشخیص ساختاری:** به زبان [[ordered-set-and-least-upper-bound-property|مجموعهٔ مرتب و خاصیت کوچک‌ترین کران بالا]]، مجموعهٔ $A$ در $\mathbb{Q}$ ناتهی و از بالا کران‌دار است (هر عضو $B$ یک کران بالا است)، اما $A$ در $\mathbb{Q}$ فاقد کوچک‌ترین کران بالا است.
* **چرا به $\mathbb{R}$ نیاز داریم:** همان‌گونه که رودین در تذکر ۱.۲ (ص ۲) تأکید می‌کند، دستگاه اعداد حقیقی این شکاف‌ها را پر می‌کند (ببینید: [[real-field-existence-theorem|قضیهٔ وجود میدان اعداد حقیقی]]) و همین علت اصلی نقش بنیادی $\mathbb{R}$ در آنالیز است.

---

## ۳. برهان صوری

:::proof[برهان صوری کامل]{foldable}
![[proof-irrationality-of-sqrt2]]
:::
