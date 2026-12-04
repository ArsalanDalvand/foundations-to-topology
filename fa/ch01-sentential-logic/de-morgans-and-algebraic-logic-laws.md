---
uid: MK-1XE18J
kind: assertion
subtype: identity
slug: de-morgans-and-algebraic-logic-laws
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:243b3e1cf5d1"
translators:
  - "process:ai-translator/2.0"
title_fa: قوانین دمورگان و جبر منطق
title_en: De Morgan's and Algebraic Laws of Logic
aliases:
  - قوانین دمورگان
  - قوانین جبر منطق
slogan_fa: فهرست هم‌ارزی‌های پایهٔ منطق گزاره‌ای برای ساده‌سازی جبری فرمول‌ها
slogan_en: De Morgan's and Algebraic Laws of Logic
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
  - velleman-3e#Sec1.2:p20-23
authors:
  - human:arsalan-dalvand
created: '2026-12-03T20:06:37Z'
updated: '2026-12-03T20:06:37Z'
rel_depends_sig:
  - basic-logical-connectives
  - logical-equivalence
rel_requires:
  - logical-equivalence
tags:
  - منطق_گزاره‌ای
  - قوانین_دمورگان
---

:::abstract[جعبه‌ابزار هم‌ارزی‌های معیار]
ولمن فهرستی از هم‌ارزی‌های پرکاربرد را گردآوری می‌کند که بسیاری از آن‌ها شبیه قواعد جبر هستند. این قوانین در کنار قاعدهٔ جایگذاری، امکان ساده‌سازی فرمول‌ها را بدون رسم جدول ارزش فراهم می‌آورند. قوانین دمورگان به افتخار آگوستوس دمورگان (۱۸۰۶–۱۸۷۱) نام‌گذاری شده‌اند.
:::

---

## ۱. بیان

:::theorem[قوانین منطق گزاره‌ای]{#statement}
برای هر سه فرمول $P$، $Q$ و $R$:

* **دمورگان:** $\neg(P \land Q) \equiv \neg P \lor \neg Q$ و $\neg(P \lor Q) \equiv \neg P \land \neg Q$.
* **جابه‌جایی:** $P \land Q \equiv Q \land P$ و $P \lor Q \equiv Q \lor P$.
* **شرکت‌پذیری:** $P \land (Q \land R) \equiv (P \land Q) \land R$ و $P \lor (Q \lor R) \equiv (P \lor Q) \lor R$.
* **خودتوانی:** $P \land P \equiv P$ و $P \lor P \equiv P$.
* **پخش‌پذیری:** $P \land (Q \lor R) \equiv (P \land Q) \lor (P \land R)$ و $P \lor (Q \land R) \equiv (P \lor Q) \land (P \lor R)$.
* **جذب:** $P \lor (P \land Q) \equiv P$ و $P \land (P \lor Q) \equiv P$.
* **نقیض مضاعف:** $\neg\neg P \equiv P$.
:::

به سبب شرکت‌پذیری، نوشتن $P \land Q \land R$ و $P \lor Q \lor R$ بدون پرانتز هیچ ابهامی ندارد.

---

## ۲. قوانین همان‌گو و تناقض

اگر $T$ نمایندهٔ یک **همان‌گو** (tautology؛ در لین و لین: راست‌گو) و $F$ نمایندهٔ یک **تناقض** (contradiction) باشد، آنگاه $P \land T \equiv P$، گزارهٔ $P \lor T$ یک همان‌گو است و $\neg T$ یک تناقض است. به‌طور دوگان، $P \land F$ یک تناقض است، $P \lor F \equiv P$ و $\neg F$ یک همان‌گو است.

---

## ۳. نمونهٔ ساده‌سازی

در مثال ۱.۲.۵(۲) ولمن، به‌ترتیب با به‌کارگیری قانون دمورگان، نقیض مضاعف، شرکت‌پذیری و خودتوانی داریم:

$$
\begin{aligned}
\neg(Q \land \neg P) \lor P &\equiv (\neg Q \lor \neg\neg P) \lor P \\
&\equiv (\neg Q \lor P) \lor P \\
&\equiv \neg Q \lor (P \lor P) \\
&\equiv \neg Q \lor P.
\end{aligned}
$$

:::quick-check[آیا نقیض یک ترکیب فصلی به عطف نقیض‌ها ساده می‌شود؟]{answer="true"}
بله؛ بنا بر قانون دوم دمورگان، $\neg(P \lor Q) \equiv \neg P \land \neg Q$.
:::
