---
uid: MK-MVTF1V
kind: concept
subtype: role_concept
slug: subset-and-set-equality
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:1db436c4d998"
translators:
  - "process:ai-translator/2.0"
title_fa: زیرمجموعه و برابری مجموعه‌ها
title_en: Subset and Set Equality
aliases: []
slogan_fa: 'تعریف سوری زیرمجموعه، نقیض آن و معادل‌سازی برابری مجموعه‌ها با شمول دوطرفه'
slogan_en: 'Quantified definitions of subset, non-subset, vacuous inclusion, and mutual-inclusion set equality'
msc_primary: '03E02'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: understand
bloom_knowledge: conceptual
dok: 2
sources:
  - velleman-3e#Sec2.1:p61
  - velleman-3e#Sec2.2:p68-69,73-75
  - velleman-3e#Sec2.3:p78-79
authors:
  - human:arsalan-dalvand
created: '2026-12-03T20:26:09Z'
updated: '2026-12-03T20:26:09Z'
rel_requires:
  - universal-quantifier
  - truth-sets-and-elementhood-test
tags:
  - منطق_سوری
  - نظریه_مجموعه‌ها
  - زیرمجموعه
  - quantificational-logic
  - set-theory
  - subset
---

:::abstract[انگیزه و شهود]
سورها به ما امکان می‌دهند شمول، عدم شمول و برابری مجموعه‌ها را به‌صورت فرمول‌های منطقی دقیق بیان کنیم. ترجمهٔ $A \subseteq B$ و $A = B$ به گزاره‌های سوری، ادعاهای نظریهٔ مجموعه‌ها را از راه [[universal-quantifier|سور عمومی]] و [[truth-sets-and-elementhood-test|مجموعه‌های درستی و آزمون عضویت]] به تحلیل منطقی منظم تبدیل می‌کند.
:::

---

## ۱. تعریف‌های رسمی

:::definition[زیرمجموعه و برابری مجموعه‌ها]{#definition}
فرض کنید $A$ و $B$ دو مجموعه باشند (وِلمن، §۲.۱ مثال ۲.۱.۲، ص ۶۱؛ §۲.۲، ص ۷۳–۷۵).

1. **زیرمجموعه ($A \subseteq B$):** مجموعهٔ $A$ یک :cloze[زیرمجموعه]{hint="هر عضو A به B نیز تعلق دارد"} (subset) از $B$ است—و می‌نویسیم $A \subseteq B$—هرگاه هر عضو $A$ عضو $B$ نیز باشد:
   $$
   A \subseteq B \iff \forall x (x \in A \to x \in B) \iff \forall x \in A (x \in B).
   $$
2. **برابری مجموعه‌ها ($A = B$):** دو مجموعه با هم برابرند هرگاه دقیقاً اعضای یکسانی داشته باشند:
   $$
   A = B \iff \forall x (x \in A \leftrightarrow x \in B) \iff (A \subseteq B \land B \subseteq A).
   $$
:::

هم‌ارزی دوم برای $A = B$ از بازنویسی دوشرطی به صورت عطف دو گزارهٔ شرطی و اعمال [[quantifier-distribution-laws|قوانین پخش‌پذیری سورها]] برای پخش $\forall x$ روی $\land$ به‌دست می‌آید (وِلمن، §۲.۲، ص ۷۵).

---

## ۲. نقیض شمول و شمول تهی

* **زیرمجموعه نبودن ($A \not\subseteq B$):** با اعمال [[quantifier-negation-laws|قوانین نقیض سورها]]، [[conditional-laws|قوانین شرطی]] و قانون دمورگان (وِلمن، §۲.۲ مثال ۲.۲.۱، ص ۶۸–۶۹) نتیجه می‌گیریم:
  $$
  A \not\subseteq B \iff \neg \forall x (x \in A \to x \in B) \iff \exists x (x \in A \land x \notin B).
  $$
* **مجموعهٔ تهی زیرمجموعهٔ هر مجموعه‌ای است:** بازنویسی $\emptyset \subseteq B$ به صورت $\forall x \in \emptyset (x \in B)$ نشان می‌دهد که این گزاره برای هر مجموعهٔ $B$ به‌طور تهی درست است، زیرا هیچ $x$ای در $x \in \emptyset$ صدق نمی‌کند (وِلمن، §۲.۲، ص ۷۴).

---

## ۳. تحلیل‌های حل‌شده از کتاب درسی

* **شمول مرکب (وِلمن، §۲.۱ مثال ۲.۱.۲(۶)، ص ۶۱):** باز کردن $A \cap B \subseteq B \setminus C$ گزارهٔ $\forall x [(x \in A \land x \in B) \to (x \in B \land x \notin C)]$ را به‌دست می‌دهد.
* **شمول اندیس‌دار (وِلمن، §۲.۳ مثال ۲.۳.۱(۲)، ص ۷۹):** گزارهٔ $\{x_i \mid i \in I\} \subseteq A$ به صورت $\forall x (\exists i \in I (x = x_i) \to x \in A)$ یا به‌شکل فشرده‌تر $\forall i \in I (x_i \in A)$ ترجمه می‌شود.

:::question[مثال ساخت یادگیرنده]
دو مجموعهٔ متناهی $A$ و $B$ مثال بزنید که برای آن‌ها $A \subseteq B$ نادرست باشد، و شاهد مشخصی چون $x$ معرفی کنید که $\exists x (x \in A \land x \notin B)$ را تأیید کند.
:::

| گزاره | صورت سوری | نقیض (صورت ایجابی) |
| :--- | :--- | :--- |
| $A \subseteq B$ | $\forall x (x \in A \to x \in B)$ | $\exists x (x \in A \land x \notin B)$ |
| $A = B$ | $\forall x (x \in A \leftrightarrow x \in B)$ | $\exists x [(x \in A \land x \notin B) \lor (x \in B \land x \notin A)]$ |
