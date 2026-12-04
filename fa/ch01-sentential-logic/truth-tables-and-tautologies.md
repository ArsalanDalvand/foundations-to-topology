---
uid: MK-PT6F7Q
kind: concept
subtype: type_concept
slug: truth-tables-and-tautologies
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:cf13c6027b1a"
translators:
  - "process:ai-translator/2.0"
title_fa: "جدول‌های ارزش و همان‌گوها"
title_en: "Truth Tables and Tautologies"
aliases:
  - "جدول‌های ارزش و راست‌گوها"
slogan_fa: "محاسبهٔ نظام‌مند ارزش راستی گزاره‌ها، همان‌گوها، تناقض‌ها و آزمون اعتبار استدلال"
slogan_en: "Truth Tables and Tautologies"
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
  - velleman-3e#Sec1.2:p15-19
  - velleman-3e#Sec1.2:p22-23
authors:
  - human:arsalan-dalvand
created: '2026-12-03T20:06:37Z'
updated: '2026-12-03T20:06:37Z'
rel_requires:
  - basic-logical-connectives
tags:
  - منطق_گزاره‌ای
  - جدول_ارزش
  - همان‌گو
---

:::abstract[محاسبهٔ مکانیکی ارزش‌های راستی]
**جدول ارزش** (truth table) هر ترکیب ممکن از ارزش‌های راستیِ حروف گزاره‌ای یک فرمول را فهرست می‌کند و ارزش فرمول را ردیف‌به‌ردیف محاسبه می‌نماید. این روش، پرسش اعتبار استنتاجی در [[deductive-validity-and-logical-form|اعتبار استنتاجی و صورت منطقی]] را به یک بررسی متناهی تبدیل می‌کند.
:::

---

## ۱. تعریف

:::definition[ارزش راستی و جدول ارزش]{#definition}
برچسب *درست* یا *نادرست* که به یک گزاره نسبت داده می‌شود، :cloze[ارزش راستی]{hint="درست یا نادرست"} (truth value) آن است. :cloze[جدول ارزش]{hint="فهرست همهٔ ردیف‌های ممکن"} یک فرمول، در هر ردیف یکی از ترکیب‌های ارزش راستی حروف آن و ارزش حاصل برای کل فرمول را نمایش می‌دهد.
:::

جدول‌های پایه (شکل‌های ۱.۱، ۱.۲ و ۱.۴ وِلمن)، با فهرست کردن نظام‌مند $F$ و $T$:

| $P$ | $Q$ | $P \land Q$ | $P \lor Q$ | $\neg P$ |
| :-: | :-: | :-: | :-: | :-: |
| F | F | F | F | T |
| F | T | F | T | T |
| T | F | F | T | F |
| T | T | T | T | F |

---

## ۲. همان‌گوها و تناقض‌ها

فرمول‌هایی که همواره درست‌اند، مانند $P \lor \neg P$، **همان‌گو** (tautology؛ در ترجمهٔ لین و لین: «راست‌گو») نامیده می‌شوند. فرمول‌هایی که همواره نادرست‌اند، مانند $P \land \neg P$، **تناقض** (contradiction) خوانده می‌شوند.

در مثال ۱.۲.۶ وِلمن، فرمول $P \lor (Q \lor \neg P)$ یک همان‌گو، فرمول $P \land \neg(Q \lor \neg Q)$ یک تناقض، و فرمول $P \lor \neg(Q \lor \neg Q)$ نه همان‌گو و نه تناقض است.

---

## ۳. کاربرد جدول‌های ارزش

مثال ۱.۲.۱ وِلمن جدول ارزش $\neg(P \lor \neg Q)$ را ستون‌به‌ستون می‌سازد؛ تنها ردیف دوم ($P$ نادرست و $Q$ درست) ارزش درست می‌دهد. یک فرمول با سه حرف گزاره‌ای متمایز به هشت ردیف نیاز دارد.

برای آزمودن اعتبار یک استدلال، مقدمات و نتیجه را در یک جدول می‌آوریم. استدلال معتبر است هرگاه در هر ردیفی که همهٔ مقدمات درست‌اند، نتیجه نیز درست باشد. برای استدلال $P \lor Q$، $\neg Q$، $\therefore P$ تنها در ردیف سوم هر دو مقدمه درست‌اند و در همان ردیف $P$ نیز درست است؛ پس استدلال معتبر است.

:::quick-check[فرمولی دارای ۳ حرف متمایز است. آیا جدول ارزش آن ۸ ردیف دارد؟]{answer="true"}
بله؛ هر حرف جدید شمار ترکیب‌ها را دو برابر می‌کند، پس شمار ردیف‌ها برابر $2^3 = 8$ است.
:::

گام بعدی: [[logical-equivalence|هم‌ارزی منطقی]].
