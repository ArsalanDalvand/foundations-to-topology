---
uid: MK-40TPQK
kind: assertion
subtype: theorem
slug: theorem-existence-of-nth-roots
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:14f5cabad7f9"
translators:
  - "process:ai-translator/2.0"
title_fa: ۱.۲۱ — قضیهٔ وجود و یکتایی ریشهٔ nام اعداد حقیقی مثبت
title_en: 1.21 — Existence and Uniqueness of Positive nth Roots
aliases:
  - وجود و یکتایی ریشه nام
  - قضیه ۱.۲۱ رودین
slogan_fa: برای هر عدد حقیقی مثبت و هر عدد طبیعی n، دقیقاً یک عدد حقیقی مثبت با توان n برابر آن وجود دارد
slogan_en: Every positive real number has a unique positive nth root for every positive integer n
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
  - rudin-pma-3e#Sec1.21:p10-11
authors:
  - human:arsalan-dalvand
created: '2026-12-03T22:47:29Z'
updated: '2026-12-03T22:47:29Z'
rel_requires:
  - archimedean-property-and-density-of-q
tags:
  - ریشه_nام
  - خاصیت_کوچک‌ترین_کران_بالا
  - سوپریمم
  - اعداد_حقیقی
  - رودین
---

:::abstract[پیام محوری و شهود]
در $\mathbb{Q}$، معادلهٔ $y^2 = 2$ هیچ پاسخی ندارد ([[theorem-irrationality-of-sqrt2|قضیهٔ گنگ بودن جذر دو]]). قضیهٔ ۱.۲۱ رودین نشان می‌دهد چگونه خاصیت کوچک‌ترین کران بالای $\mathbb{R}$ ([[real-field-existence-theorem|قضیهٔ وجود میدان اعداد حقیقی]]) این مانع را به‌طور کامل برطرف می‌کند: هر عدد حقیقی مثبت برای هر عدد صحیح مثبت $n$، دارای یک **ریشهٔ $n$-ام** ($n$-th root) مثبت یکتا است.
:::

---

## ۱. بیان صوری (قضیهٔ ۱.۲۱ رودین)

:::theorem[وجود و یکتایی ریشه‌های nام مثبت]{#statement}
برای هر :hyp[عدد حقیقی $x > 0$]{#H1} و هر :hyp[عدد صحیح مثبت $n > 0$]{#H2}، :goal[دقیقاً یک عدد حقیقی مثبت $y$ وجود دارد به‌گونه‌ای که $y^n = x$]{#G} (قضیهٔ ۱.۲۱ رودین، ص ۱۰، با لحاظ تصحیح برگمن در تصریح مثبت بودن $y$).
:::

این عدد حقیقی مثبت یکتای $y$ را به صورت $\sqrt[n]{x}$ یا $x^{1/n}$ می‌نویسیم. به‌ویژه، با انتخاب $x = 2$ و $n = 2$ عدد $\sqrt{2} \in \mathbb{R}$ به دست می‌آید که بنا بر [[theorem-irrationality-of-sqrt2|قضیهٔ گنگ بودن جذر دو]] عددی حقیقی و گنگ است.

---

## ۲. نتیجهٔ ضرب‌پذیری و شرایط مرزی

:::corollary[ضرب‌پذیری ریشه‌های nام مثبت]{#cor-nth-root-product}
اگر $a$ و $b$ اعداد حقیقی مثبت و $n$ عددی صحیح و مثبت باشد، آنگاه
$$
(ab)^{1/n} = a^{1/n} b^{1/n}.
$$
(نتیجهٔ قضیهٔ ۱.۲۱ رودین، ص ۱۱.)
:::

:::proof[برهان نتیجه ضرب‌پذیری]{foldable}
قرار می‌دهیم $\alpha = a^{1/n}$ و $\beta = b^{1/n}$. چون $\alpha > 0$ و $\beta > 0$، داریم $\alpha\beta > 0$. بنا بر جابه‌جایی‌پذیری ضرب (اصل (M2) در [[field-axioms-and-arithmetic-props|اصول موضوع میدان]])،
$$
ab = \alpha^n \beta^n = (\alpha\beta)^n.
$$
بنابراین حکم یکتایی در قضیهٔ ۱.۲۱ نشان می‌دهد که $(ab)^{1/n} = \alpha\beta = a^{1/n} b^{1/n}$. $\blacksquare$
:::

* **چرا شرط $y > 0$ برای یکتایی لازم است:** برای $n$ زوج (مانند $n = 2$ و $x = 4$)، هر دو عدد $y = 2$ و $-y = -2$ در $y^2 = 4$ صدق می‌کنند؛ یکتایی فقط در میان اعداد حقیقی *مثبت* برقرار است (همان‌طور که در غلط‌نامهٔ برگمن بر ص ۱۰ یادآوری شده است).
* **چرا شرط $x > 0$ لازم است:** در هر میدان مرتب ([[ordered-field-and-order-props|خواص میدان مرتب]])، برای هر $y$ داریم $y^2 \ge 0$؛ پس اعداد حقیقی منفی هیچ ریشهٔ حقیقی با مرتبهٔ زوج ندارند.

---

## ۳. برهان صوری

:::proof[برهان صوری کامل]{foldable}
![[proof-existence-of-nth-roots]]
:::
