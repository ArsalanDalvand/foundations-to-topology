---
uid: MK-RHZGYB
kind: assertion
subtype: theorem
slug: theorem-induction-example-6-1-1
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:a74037a19b98"
translators:
  - "process:ai-translator/2.0"
title_fa: "قضیهٔ مجموع توان‌های دو"
title_en: "Theorem Sum of Powers of Two (Example 6.1.1)"
aliases: []
slogan_fa: "مجموع توان‌های متوالی دو از صفر تا n برابر با توان بعدی منهای یک است"
slogan_en: "Sum of powers of two from 0 to n equals 2^(n+1) - 1"
msc_primary: '11A05'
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
  - velleman-3e#Sec6.1:p274-276
authors:
  - human:arsalan-dalvand
created: '2026-12-03T20:50:22Z'
updated: '2026-12-03T20:50:22Z'
rel_requires:
  - principle-of-mathematical-induction
tags:
  - استقرای_ریاضی
  - توان‌های_دو
  - مجموع_هندسی
---

:::abstract[پیام محوری و شهود]
این اتحاد از بخش ۶.۱ وِلمن (مثال ۶.۱.۱، صص ۲۷۴–۲۷۵) نخستین نمونهٔ کانونی برای نمایش [[principle-of-mathematical-induction|اصل استقرای ریاضی]] است. جمع کردن توان‌های متوالی $2$ از $2^0$ تا $2^n$ همواره دقیقاً $1$ واحد کمتر از توان بعدی $2^{n+1}$ است و یک مجموع فزاینده را به یک عبارت بسته (closed-form expression) تبدیل می‌کند.
:::

---

## ۱. بیان کانونی

:::theorem[قضیهٔ مجموع توان‌های دو]{#statement}
فرض کنید :hyp[$n \in \mathbb{N}_0 = \{0, 1, 2, \dots\}$]{#H1}. آنگاه :goal[مجموع توان‌های دو از $2^0$ تا $2^n$ برابر $2^{n+1} - 1$ است]{#G}:

$$
2^0 + 2^1 + \cdots + 2^n = 2^{n+1} - 1
$$

(وِلمن §۶.۱، مثال ۶.۱.۱، صص ۲۷۴–۲۷۵).
:::

---

## ۲. الگوی عددی و قرارداد دامنه

محاسبهٔ چهار حالت نخست، فرمول بسته را بی‌درنگ آشکار می‌کند (وِلمن §۶.۱، ص ۲۷۴):

* $n = 0$: $2^0 = 1 = 2^1 - 1$
* $n = 1$: $2^0 + 2^1 = 1 + 2 = 3 = 2^2 - 1$
* $n = 2$: $2^0 + 2^1 + 2^2 = 1 + 2 + 4 = 7 = 2^3 - 1$
* $n = 3$: $2^0 + 2^1 + 2^2 + 2^3 = 1 + 2 + 4 + 8 = 15 = 2^4 - 1$

**تذکر دامنه (قرارداد اعداد طبیعی مثبت):** در حالی که دورهٔ ما نماد $\mathbb{N} = \{1, 2, 3, \dots\}$ را به اعداد صحیح مثبت اختصاص می‌دهد، وِلمن عدد $0$ را نیز جزو اعداد طبیعی می‌شمارد. بیان فرض به‌صورت $n \in \mathbb{N}_0 = \{0, 1, 2, \dots\}$ دقیقاً با متن وِلمن هم‌خوان است و به‌طور خودکار تمام $n \in \mathbb{N}$ را نیز در بر می‌گیرد.

---

## ۳. برهان صوری

:::proof[برهان صوری کامل]{foldable}
![[proof-induction-example-6-1-1]]
:::
