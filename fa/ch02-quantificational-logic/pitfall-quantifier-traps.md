---
uid: MK-EF2JXK
kind: pitfall
subtype: logical_fallacy
slug: pitfall-quantifier-traps
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:9ceaca740db9"
translators:
  - "process:ai-translator/2.0"
title_fa: دام‌های رایج در سورها
title_en: Common Quantifier Traps
aliases: []
slogan_fa: 'پنج خطای پرتکرار در دامنهٔ سور، متغیر آزاد، ترتیب سورها، متمایز بودن متغیرها و پخش‌پذیری'
slogan_en: 'Five recurring traps in quantifier scope, free variables, order, distinctness, and distribution'
msc_primary: '03B10'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: evaluate
bloom_knowledge: conceptual
dok: 3
sources:
  - velleman-3e#Sec2.1:p60-65
  - velleman-3e#Sec2.2:p71-75
authors:
  - human:arsalan-dalvand
created: '2026-12-03T20:26:09Z'
updated: '2026-12-03T20:26:09Z'
rel_requires:
  - nested-quantifiers-and-order
  - quantifier-negation-laws
  - quantifier-distribution-laws
tags:
  - منطق_سوری
  - دام
  - دام‌های_سور
  - quantificational-logic
  - pitfall
  - quantifier-traps
---

:::pitfall[بدفهمی رایج: برخورد با سورها همچون قیدهای زبان روزمره]{#pitfall}
* **خطای رایج:** حذف پرانتز پیرامون دامنهٔ اثر سور، جا انداختن سورهای وجودی روی رابطه‌های پنهان، جابه‌جا کردن $\forall$ و $\exists$، فرض خودکارِ متمایز بودن متغیرهایی با نام‌های متفاوت، یا پخش کردن $\exists$ روی $\land$.
* **ریشهٔ خطا:** ترجمهٔ واژه‌به‌واژهٔ جمله‌های زبان طبیعی به‌جای بررسی دامنهٔ قید، متغیرهای آزاد، وابستگی شاهد و مجموعه‌های درستی (وِلمن، §§۲.۱–۲.۲، ص ۶۰–۶۵، ۷۱–۷۵).
:::

---

## ۱. پنج دام کلاسیک در سورها (وِلمن، §§۲.۱–۲.۲)

| دام | فرمول نادرست | صورت درست و تفکیک | منبع |
| :--- | :--- | :--- | :--- |
| **حذف پرانتز دامنهٔ اثر** | $\forall x\, P(x) \to Q(x)$ | به معنای $(\forall x\, P(x)) \to Q(x)$ است و $x$ دوم آزاد می‌ماند؛ باید نوشت $\forall x\,(P(x) \to Q(x))$ | ص ۶۰ |
| **حذف سورهای لازم** | $\forall x\,(P(x, y) \to M(x, z))$ برای «همهٔ والدین متأهل‌اند» | متغیرهای $y$ و $z$ آزاد می‌مانند («هرکس والدِ $y$ است با $z$ ازدواج کرده»)؛ باید نوشت $\forall x\,(\exists y\, P(x, y) \to \exists z\, M(x, z))$ | ص ۶۲ |
| **جابه‌جایی $\forall$ و $\exists$** | هم‌ارز پنداشتن $\exists y \forall x\,(x + y = 5)$ با $\forall x \exists y\,(x + y = 5)$ | روی $\mathbb{R}$، گزارهٔ $\forall x \exists y$ **درست** ($y = 5 - x$) و $\exists y \forall x$ **نادرست** است | ص ۶۳–۶۵ |
| **فرض خودکار $y \neq z$** | $\exists y \exists z\,(M(x, y) \land M(x, z))$ برای «$x$ دوهمسره است» | حالت $y = z$ را هم مجاز می‌داند؛ باید $y \neq z$ افزود: $\exists y \exists z\,(M(x, y) \land M(x, z) \land y \neq z)$ | ص ۷۱ |
| **پخش $\exists$ روی $\land$** | هم‌ارز دانستن $\exists x\,(E(x) \land T(x))$ با $\exists x\, E(x) \land \exists x\, T(x)$ | دو مجموعهٔ درستی ناتهی و مجزا $A$ و $B$ طرف راست را درست و طرف چپ را نادرست می‌کنند | ص ۷۴–۷۵ |

---

## ۲. چک‌لیست پیشگیری در آزمون

1. **ممیزی متغیرهای آزاد:** پس از نمادگذاری یک جملهٔ زبان طبیعی، تک‌تک حرف‌های متغیر را بررسی کنید؛ اگر جملهٔ اصلی دربارهٔ $y$ یا $z$ خاصی نیست، هیچ $y$ یا $z$ آزادی نباید باقی بماند (بنگرید به [[free-and-bound-variables|متغیرهای آزاد و مقید]]).
2. **ممیزی دامنهٔ اثر و رابط‌ها:** همواره کل دامنهٔ اثر $\forall x$ و $\exists x$ را درون پرانتز بگذارید؛ سور عمومی مقید را با $\to$ و سور وجودی مقید را با $\land$ همراه کنید.
3. **ممیزی تمایز:** هرگاه گزاره‌ای «دست‌کم دو» یا «دقیقاً یک» شیء را مطالبه می‌کند، شرط $y \neq z$ را به‌صراحت بنویسید (بنگرید به [[existential-quantifier|سور وجودی]]).

:::quick-check[درست یا نادرست: برای هر دو گزاره‌نمای $E(x)$ و $T(x)$، گزارهٔ $\exists x\, E(x) \land \exists x\, T(x)$ هم‌ارز منطقی گزارهٔ $\exists x\,(E(x) \land T(x))$ است.]{answer="false"}
نادرست است. روی دامنهٔ $\mathbb{Z}$، اگر $E(x)$ به معنای «$x > 0$» و $T(x)$ به معنای «$x < 0$» باشد، هر دو گزارهٔ $\exists x\, E(x)$ و $\exists x\, T(x)$ درست‌اند اما $\exists x\,(x > 0 \land x < 0)$ نادرست است.
:::
