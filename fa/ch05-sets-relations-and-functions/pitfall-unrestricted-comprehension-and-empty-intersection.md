---
uid: MK-519TMY
kind: pitfall
subtype: logical_fallacy
slug: pitfall-unrestricted-comprehension-and-empty-intersection
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:005998696e2a"
translators:
  - "process:ai-translator/2.0"
title_fa: دام ادراک نامحدود و اشتراک تهی
title_en: Pitfall Unrestricted Comprehension and Empty Intersection
aliases: []
slogan_fa: چرا تعریف مجموعه بدون دامنهٔ مرجع و اشتراک روی خانوادهٔ تهی تناقض می‌سازد
slogan_en: Why unrestricted comprehension and intersecting the empty collection fail
msc_primary: '03E30'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: evaluate
bloom_knowledge: conceptual
dok: 3
sources:
  - halmos-nst#Sec2
  - halmos-nst#Sec4
  - halmos-nst#Sec5
authors:
  - human:arsalan-dalvand
created: '2026-12-03T21:28:44Z'
updated: '2026-12-03T21:28:44Z'
rel_requires:
  - axiom-of-specification-and-russells-paradox
  - axiom-of-unions-and-arbitrary-intersections
tags:
  - set-theory
  - pitfall
  - russells-paradox
  - empty-intersection
  - halmos
---

:::pitfall[ادراک نامحدود و اشتراک تهی بدون مجموعهٔ مرجع]{#pitfall}
* **خطای رایج:** نوشتن $\{x : S(x)\}$ برای یک شرط دلخواه $S(x)$ بدون مقید کردن $x$ درون یک مجموعهٔ موجود $A$، یا نوشتن $\bigcap \emptyset = \emptyset$ به قیاس نادرست با $\bigcup \emptyset = \emptyset$.
* **ریشهٔ خطا:** فرض ضمنی وجود یک مجموعهٔ جهانی، در حالی که [[axiom-of-specification-and-russells-paradox|اصل موضوع تصریح و پارادوکس راسل]] ثابت می‌کند هیچ مجموعه‌ای همه‌چیز را در بر نمی‌گیرد (هالموس، بخش‌های ۲، ۴ و ۵).
:::

---

## ۱. حالت شکست نخست: ادراک نامحدود و پارادوکس راسل

نظریهٔ پیش‌اصول‌موضوعی مجموعه‌ها فرض می‌کرد هر شرط $S(x)$ مجموعه‌ای به صورت $\{x : S(x)\}$ تعریف می‌کند (**ادراک نامحدود**، unrestricted comprehension). با انتخاب شرط $x \notin x$ به عنوان $S(x)$، مجموعهٔ فرضی $R = \{x : x \notin x\}$ پدید می‌آید که در $R \in R \iff R \notin R$ صدق می‌کند؛ یعنی یک تناقض (**پارادوکس راسل**، Russell's paradox؛ هالموس، بخش ۲).

به همین ترتیب، انتخاب شرط $x = x$ به عنوان $S(x)$ مجموعهٔ جهانیِ دربرگیرندهٔ همهٔ مجموعه‌ها را می‌ساخت که با قضیهٔ هالموس در تناقض است: برای هر مجموعهٔ $A$، زیرمجموعهٔ $B = \{x \in A : x \notin x\}$ در شرط $B \notin A$ صدق می‌کند (هالموس، بخش‌های ۲ و ۳).

[[axiom-of-specification-and-russells-paradox|اصل موضوع تصریح و پارادوکس راسل]] این دام را برای همیشه برطرف می‌کند: یک شرط $S(x)$ تنها می‌تواند زیرمجموعه‌ای به شکل $\{x \in A : S(x)\}$ را از مجموعهٔ $A$ که وجودش از پیش تضمین شده است جدا کند.

---

## ۲. حالت شکست دوم: چرا اشتراک تهی تعریف‌نشده است

در [[axiom-of-unions-and-arbitrary-intersections|اصل موضوع اجتماع و اشتراک‌های دلخواه]]، اجتماع $\bigcup \emptyset$ خوش‌تعریف و برابر $\emptyset$ است؛ زیرا هیچ شیء $x$ در $\exists X \in \emptyset\,(x \in X)$ صدق نمی‌کند. در مقابل، $\bigcap \mathcal{C}$ تنها برای $\mathcal{C} \neq \emptyset$ تعریف می‌شود (هالموس، بخش‌های ۴ و ۵).

چرا همان شیوه برای $\mathcal{C} = \emptyset$ شکست می‌خورد؟ شرط تعریف‌کننده را در نظر بگیرید:

$$
\forall X \in \emptyset\,(x \in X).
$$

به توصیهٔ هالموس دربارهٔ مجموعهٔ تهی (بنگرید به [[axiom-of-pairing|اصل موضوع جفت‌سازی]] و [[pitfall-vacuous-truth|دام درستیِ تهی]])، بپرسید کدام $x$ این شرط را *نقض* می‌کند. نقض آن مستلزم وجود $X \in \emptyset$ با $x \notin X$ است که ناممکن است؛ زیرا $\emptyset$ هیچ عضوی ندارد.

بنابراین *هر* $x$ به‌طور بی‌موضوع در این شرط صدق می‌کند: اشیایی که با $\bigcap \emptyset$ مشخص می‌شوند، کل عالم ناموجود را پر خواهند کرد (هالموس، بخش ۵).

---

## ۳. پروتکل ترمیم ایمن و جدول مقایسه

هرگاه همهٔ مجموعه‌های مورد بحث زیرمجموعه‌های یک مجموعهٔ مرجع ثابت $E$ باشند، هالموس یادآور می‌شود که می‌توانیم **اشتراک نسبی** (relative intersection) را به‌طور ایمن به صورت $\{x \in E : \forall X \in \mathcal{C}\,(x \in X)\}$ تعریف کنیم (بنگرید به [[complements-de-morgan-and-axiom-of-powers|متمم‌ها، قوانین دمورگان و اصل موضوع توان]]). برای $\mathcal{C} = \emptyset$، این مجموعه برابر $E$ است — هم‌خوان با $\bigcap (\mathcal{C} \cup \{E\})$ که گردایه‌ای ناتهی دارد (هالموس، بخش ۵).

| عبارت | بستر دامنه | خوش‌تعریف؟ | مقدار |
| :--- | :--- | :---: | :--- |
| $\bigcup \emptyset$ | هر نظریهٔ مجموعه‌ها | بله | $\emptyset$ |
| $\bigcap \emptyset$ | بدون مجموعهٔ مرجع $E$ | خیر | عالم ناموجود را پر می‌کند |
| $\{x \in E : \forall X \in \emptyset\,(x \in X)\}$ | مجموعهٔ مرجع ثابت $E$ | بله | $E$ |

### فهرست بازبینی پیشگیری

1. **نمادگذاری مجموعه‌ساز را همواره مقید کنید:** همواره بنویسید $\{x \in A : S(x)\}$، مگر آنکه اصلی (مانند جفت‌سازی، اجتماع یا توان) از پیش مجموعه بودن $\{x : S(x)\}$ را تضمین کرده باشد.
2. **پیش از هر اشتراک دلخواه شرط ناتهی بودن را بگذارید:** پیش از نوشتن $\bigcap \mathcal{C}$، از $\mathcal{C} \neq \emptyset$ مطمئن شوید، یا صریحاً یک مجموعهٔ مرجع $E$ ثابت کنید تا اشتراک نسبت به $E$ گرفته شود.

:::quick-check[آیا اشتراک تهی برابر مجموعهٔ تهی است]{answer="false"}
نادرست. برخلاف $\bigcup \emptyset = \emptyset$، شرط $\forall X \in \emptyset\,(x \in X)$ برای هر $x$ به‌طور بی‌موضوع برقرار است: بدون مجموعهٔ مرجع ثابت $E$، عبارت $\bigcap \emptyset$ تعریف‌نشده است؛ و درون مجموعهٔ مرجع ثابت $E$، اشتراک نسبی برابر $E$ است و نه $\emptyset$ (هالموس، بخش ۵).
:::
