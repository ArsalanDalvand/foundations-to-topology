---
uid: MK-7C2Y4P
kind: assertion
subtype: theorem
slug: theorem-schroder-bernstein
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:7286e8b499e9"
translators:
  - "process:ai-translator/2.0"
title_fa: "قضیهٔ شرودر–برنشتاین"
title_en: "The Schröder-Bernstein Theorem"
aliases: []
slogan_fa: "اگر دو مجموعه بر یکدیگر غلبه داشته باشند، آنگاه هم‌توانند"
slogan_en: "Mutual cardinal dominance between two sets implies equipotence"
msc_primary: '03E10'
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
  - halmos-nst#Sec22
authors:
  - human:arsalan-dalvand
created: '2026-12-03T21:45:01Z'
updated: '2026-12-03T21:45:01Z'
rel_requires:
  - equipotence-and-dominance
tags:
  - شرودر_برنشتاین
  - هم‌توانی
  - غلبه_کاردینالی
  - عدد_اصلی
  - هالموس
---

:::abstract[پیام محوری و شهود]
ساختن یک تابع دوسویی صریح میان دو مجموعهٔ نامتناهی اغلب دشوار است، در حالی که نوشتن یک تابع یک‌به‌یک در هر جهت به‌سادگی انجام می‌شود. **قضیهٔ شرودر–برنشتاین** (Schröder–Bernstein theorem؛ هالموس بخش ۲۲) ثابت می‌کند که غلبهٔ کاردینالی متقابل برای هم‌توانی کافی است و خاصیت پادمتقارنی را فراهم می‌کند که به غلبه رفتاری شبیه ترتیب جزئی تا حد [[equipotence-and-dominance|هم‌توانی و برتری کاردینالی]] می‌بخشد.
:::

---

## ۱. بیان صوری

از [[equipotence-and-dominance|هم‌توانی و برتری کاردینالی]] به‌یاد بیاورید که $Y$ *بر $X$ غلبه دارد* (می‌نویسیم $X \precsim Y$) هرگاه تابعی یک‌به‌یک از $X$ به $Y$ وجود داشته باشد، و $X \sim Y$ هرگاه تابعی دوسویی میان $X$ و $Y$ وجود داشته باشد.

:::theorem[قضیهٔ شرودر–برنشتاین]{#statement}
فرض کنید $X$ و $Y$ دو مجموعه باشند. اگر :hyp[$X \precsim Y$ (تابعی یک‌به‌یک $f : X \to Y$ وجود داشته باشد)]{#H1} و :hyp[$Y \precsim X$ (تابعی یک‌به‌یک $g : Y \to X$ وجود داشته باشد)]{#H2}، آنگاه :goal[$X \sim Y$ (تابعی دوسویی $h : X \to Y$ وجود دارد)]{#G} (هالموس بخش ۲۲).
:::

---

## ۲. عکس قضیه، پادمتقارنی و مقایسه‌پذیری

* **وضعیت عکس قضیه:** عکس قضیه به‌طور بدیهی برقرار است. اگر $X \sim Y$ باشد، هر تابع دوسویی $h : X \to Y$ تابعی یک‌به‌یک از $X$ به $Y$ است و تابع وارون آن $h^{-1} : Y \to X$ (بنگرید به [[inverse-functions-and-invertibility-criterion|تابع وارون و معیار وارون‌پذیری]]) تابعی یک‌به‌یک از $Y$ به $X$ است؛ پس $X \precsim Y$ و $Y \precsim X$.
* **پادمتقارنی تا حد هم‌توانی:** برخلاف یک ترتیب جزئی واقعی ([[partial-and-total-orders|ترتیب جزئی و ترتیب کلی]])، برقراری $X \precsim Y$ و $Y \precsim X$ نتیجه نمی‌دهد $X = Y$؛ زیرا مجموعه‌های هم‌توان لزوماً یکسان نیستند. در عوض، غلبهٔ متقابل به $X \sim Y$ می‌انجامد.
* **بی‌نیازی از اصل موضوع انتخاب:** برهان زنجیره‌های تبار در [[proof-schroder-bernstein|برهان قضیهٔ شرودر–برنشتاین]] به ازای $f$ و $g$ داده‌شده کاملاً سازنده است و نه به [[axiom-of-choice|اصل موضوع انتخاب]] نیاز دارد و نه به قضیهٔ خوش‌ترتیبی.
* **مقایسه‌پذیری مجموعه‌ها (هالموس بخش ۲۲):** رابطهٔ غلبه در واقع کلی است؛ یعنی برای هر دو مجموعهٔ $X$ و $Y$، یا $X \precsim Y$ برقرار است یا $Y \precsim X$. هالموس یادآور می‌شود که این قضیهٔ مقایسه‌پذیری از خوش‌ترتیب کردن هر دو مجموعهٔ $X$ و $Y$ (که به [[axiom-of-choice|اصل موضوع انتخاب]] متکی است) و به‌کارگیری قضیهٔ مقایسه‌پذیری مجموعه‌های خوش‌ترتیب نتیجه می‌شود.

---

## ۳. برهان صوری

:::proof[برهان صوری کامل]{foldable}
![[proof-schroder-bernstein]]
:::
