---
uid: MK-TGYK1C
kind: assertion
subtype: theorem
slug: theorem-contrapositive-real-inequality
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:161f04cfe4a6"
translators:
  - "process:ai-translator/2.0"
title_fa: قضیهٔ نامساوی حقیقی با عکس نقیض
title_en: Contrapositive Real Inequality Theorem
aliases: []
slogan_fa: 'برای اعداد حقیقی با شرط $a > b$، اگر $ac \le bc$ آنگاه $c \le 0$'
slogan_en: 'For real numbers with a > b, if ac <= bc then c <= 0, proved via contrapositive'
msc_primary: '03B05'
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
- velleman-3e#Sec3.1:p97
authors:
- human:arsalan-dalvand
created: '2026-12-03T20:37:01Z'
updated: '2026-12-03T20:37:01Z'
rel_depends_sig:
- conditional-connective
rel_requires:
- strategy-proof-by-contrapositive
tags:
- استراتژی‌های_برهان
- عکس_نقیض
- نامساوی_حقیقی
- proof-strategies
- contrapositive
- real-inequality
---

:::abstract[پیام اصلی و شهود]
این قضیه از کتاب وِلمن (§۳.۱، مثال ۳.۱.۳، ص ۹۷) نمونهٔ کانونی برای [[strategy-proof-by-contrapositive|استراتژی برهان به عکس نقیض]] است. وارونه کردن هدف شرطی به صورت **عکس نقیض** (contrapositive)، نامساوی ضربیِ دست‌وپاگیر $ac \le bc$ را به فرض مثبت و روشن $c > 0$ تبدیل می‌کند و استنتاج از $a > b$ را بی‌درنگ ممکن می‌سازد.
:::

---

## ۱. بیان صوری

:::theorem[قضیهٔ نامساوی حقیقی با عکس نقیض]{#statement}
فرض کنید :hyp[$a, b, c \in \mathbb{R}$]{#H1} و :hyp[$a > b$]{#H2}. آنگاه :goal[اگر $ac \le bc$ آنگاه $c \le 0$]{#G} (وِلمن، §۳.۱، مثال ۳.۱.۳، ص ۹۷).
:::

---

## ۲. وضعیت عکس قضیه و ضرورت فرض‌ها

* **وضعیت عکس قضیه:** تحت فرض‌های پابرجای $a, b, c \in \mathbb{R}$ و $a > b$، **عکس** (converse) قضیه (*اگر $c \le 0$ آنگاه $ac \le bc$*) نیز برقرار است: ضرب کردن $a > b$ در $c < 0$ جهت نامساوی را برمی‌گرداند و $ac < bc$ می‌دهد، و به ازای $c = 0$ نیز $0 \le 0$ برقرار است.
* **ضرورت شرط $a > b$:** حذف فرض $H2$ قضیه را نادرست می‌کند. برای نمونه، اعداد $a = 1$، $b = 2$ و $c = 1$ در $ac = 1 \le 2 = bc$ صدق می‌کنند، اما $c = 1 > 0$ است.

---

## ۳. برهان صوری

:::proof[برهان صوری کامل]{foldable}
![[proof-contrapositive-real-inequality]]
:::
