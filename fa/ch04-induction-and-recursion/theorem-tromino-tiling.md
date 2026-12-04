---
uid: MK-3V7NMZ
kind: assertion
subtype: theorem
slug: theorem-tromino-tiling
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:46d60ca11f3e"
translators:
  - "process:ai-translator/2.0"
title_fa: "قضیهٔ کاشی‌کاری با ترومینو"
title_en: "Tromino Tiling Theorem"
aliases: []
slogan_fa: "هر جدول مربعی به ابعاد توان دو با یک خانهٔ حذف‌شده با ترومینو کاشی‌کاری می‌شود"
slogan_en: "Every 2^n x 2^n grid with one square removed can be tiled by L-trominoes"
msc_primary: '05B45'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: understand
bloom_knowledge: conceptual
dok: 3
verification_tier: L0_schema
sources:
  - velleman-3e#Sec6.2:p285-287
authors:
  - human:arsalan-dalvand
created: '2026-12-03T20:50:22Z'
updated: '2026-12-03T20:50:22Z'
rel_requires:
  - principle-of-mathematical-induction
tags:
  - استقرای_ریاضی
  - کاشی‌کاری_با_ترومینو
  - ترکیبیات
---

:::abstract[پیام محوری و شهود]
این قضیهٔ هندسی–ترکیبیاتی از بخش ۶.۲ وِلمن (مثال ۶.۲.۴، صص ۲۸۵–۲۸۷) نشان می‌دهد که [[principle-of-mathematical-induction|اصل استقرای ریاضی]] بسیار فراتر از فرمول‌های جبری کارایی دارد. با حذف هر یک خانهٔ واحد دلخواه از یک جدول $2^n \times 2^n$، ناحیهٔ باقی‌مانده همواره بدون هم‌پوشانی با **کاشی‌های L-شکل (ترومینو)** (tromino) قابل پوشش است.
:::

---

## ۱. بیان کانونی

:::theorem[قضیهٔ کاشی‌کاری با ترومینو]{#statement}
فرض کنید :hyp[$n \in \mathbb{N}$ عددی صحیح و مثبت باشد]{#H1}. آنگاه :goal[هر جدول مربعی $2^n \times 2^n$ که یک خانه از آن حذف شده باشد، با کاشی‌های L-شکل قابل پوشش است]{#G} (وِلمن §۶.۲، مثال ۶.۲.۴، صص ۲۸۵–۲۸۷).
:::

---

## ۲. شمارش کاشی‌ها، قرارداد دامنه و کاوش دیداری

* **بررسی لازم بخش‌پذیری:** هر کاشی L-شکل دقیقاً $3$ خانهٔ واحد را می‌پوشاند. حذف یک خانه از جدول $2^n \times 2^n$ دقیقاً $2^{2n} - 1 = 4^n - 1$ خانه باقی می‌گذارد که همواره بر $3$ بخش‌پذیر است و به $(4^n - 1)/3$ کاشی نیاز دارد ($1$ کاشی برای $n = 1$، $5$ کاشی برای $n = 2$ و $21$ کاشی برای $n = 3$).
* **قرارداد دامنه (قرارداد اعداد طبیعی مثبت):** در اینجا $\mathbb{N} = \{1, 2, 3, \dots\}$ دقیقاً با شرط وِلمن («هر عدد صحیح مثبت $n$») هم‌خوان است و پایهٔ استقرا را در $n = 1$ (جدول $2 \times 2$) قرار می‌دهد.
* **هندسهٔ تعاملی:** برای کاوش تعاملی تقسیم به چهار ربع و قرار دادن کاشی مرکزی پیش از مطالعهٔ برهان، [[tromino-tiling-visual-lab|آزمایشگاه کاشی‌کاری با ترومینو]] را باز کنید.

---

## ۳. برهان صوری

:::proof[برهان صوری کامل]{foldable}
![[proof-tromino-tiling]]
:::
