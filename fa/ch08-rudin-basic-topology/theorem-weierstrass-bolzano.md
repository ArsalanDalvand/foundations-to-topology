---
uid: MK-YA1PVQ
kind: assertion
subtype: theorem
slug: theorem-weierstrass-bolzano
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:967684dcb9d3"
translators:
  - "process:ai-translator/2.0"
title_fa: "۲.۴۲ — قضیهٔ وایرشتراس (بولزانو–وایرشتراس)"
title_en: "2.42 — Weierstrass-Bolzano Theorem (Theorem 2.42)"
aliases:
  - "قضیهٔ ۲.۴۲ رودین"
  - "قضیهٔ بولزانو–وایرشتراس"
  - "قضیهٔ وایرشتراس"
  - "Rudin Theorem 2.42"
  - "Bolzano-Weierstrass Theorem"
slogan_fa: "هر زیرمجموعهٔ کران‌دار و نامتناهی از فضای اقلیدسی دست‌کم یک نقطهٔ حدی در فضای اقلیدسی دارد"
slogan_en: "Every bounded infinite subset of R^k has a limit point in R^k"
msc_primary: '54D30'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: analyze
bloom_knowledge: conceptual
dok: 3
verification_tier: L0_schema
sources:
  - rudin-pma-3e#Sec2.42:p40
authors:
  - human:arsalan-dalvand
created: '2026-12-03T23:03:31Z'
updated: '2026-12-03T23:03:31Z'
rel_requires:
  - theorem-k-cells-are-compact
  - infinite-subsets-of-compact-sets
tags:
  - وایرشتراس_بولزانو
  - نقطه_حدی
  - فشردگی
  - فضای_اقلیدسی
  - رودین
---

:::abstract[پیام اصلی و شهود]
یک مجموعهٔ نامتناهی که در ناحیه‌ای کران‌دار از $\mathbb{R}^k$ محصور شده است، نمی‌تواند نقطه‌های خود را تا ابد از هم دور نگه دارد؛ نقطه‌ها ناگزیر دست‌کم در کنار یک نقطه از $\mathbb{R}^k$ انباشته می‌شوند. قضیهٔ ۲.۴۲ رودین این حقیقت را در دو خط با قرار دادن مجموعه درون یک حجرهٔ $k$-بعدی فشرده و استناد به [[infinite-subsets-of-compact-sets|وجود نقطهٔ حدی برای زیرمجموعه‌های نامتناهی در مجموعهٔ فشرده]] ثابت می‌کند.
:::

---

## ۱. بیان صوری (قضیهٔ ۲.۴۲ رودین)

:::theorem[قضیهٔ وایرشتراس (بولزانو–وایرشتراس)]{#statement}
هر :hyp[زیرمجموعهٔ کران‌دار]{#H1} و :hyp[نامتناهی $E$ از $\mathbb{R}^k$]{#H2} :goal[دست‌کم یک نقطهٔ حدی در $\mathbb{R}^k$ دارد]{#G} (قضیهٔ ۲.۴۲ رودین، ص ۴۰).
:::

---

## ۲. تیزی فرض‌ها و جایگاه نقطهٔ حدی

* **نقطهٔ حدی لزوماً درون $E$ نیست:** قضیهٔ ۲.۴۲ وجود نقطهٔ حدی را در فضای دربرگیرندهٔ $\mathbb{R}^k$ تضمین می‌کند، نه لزوماً درون خود $E$. برای نمونه، مجموعهٔ $E = \{1/n \mid n \in \mathbb{N}\} \subseteq \mathbb{R}$ کران‌دار و نامتناهی است و تنها نقطهٔ حدی آن یعنی $0$ بیرون از $E$ قرار دارد. اگر $E$ افزون بر این *بسته* باشد، نقطهٔ حدی خودبه‌خود عضو $E$ خواهد بود (هم‌راستا با شرط $(c)$ در [[theorem-heine-borel|قضیهٔ هاینه–بورل]]).
* **ضرورت کران‌دار بودن:** مجموعهٔ اعداد صحیح $\mathbb{Z} \subseteq \mathbb{R}$ نامتناهی است اما هیچ نقطهٔ حدی در $\mathbb{R}$ ندارد.
* **ضرورت نامتناهی بودن:** بنا بر نتیجهٔ قضیهٔ ۲.۲۰ رودین ([[neighborhoods-open-and-infinite-limit-points|باز بودن همسایگی و بی‌نهایت نقطه در اطراف نقطهٔ حدی]])، هیچ مجموعهٔ متناهی نقطهٔ حدی ندارد.

---

## ۳. برهان صوری (قضیهٔ ۲.۴۲ رودین)

:::::proof[برهان کامل قضیهٔ ۲.۴۲ رودین]{foldable}

::::step[گام ۱: محصور کردن E درون یک حجرهٔ k-بعدی]{uses="H1"}
چون مجموعهٔ $E \subseteq \mathbb{R}^k$ کران‌دار است ($H1$)، زیرمجموعه‌ای از یک حجرهٔ $k$-بعدی مانند $I \subseteq \mathbb{R}^k$ است.
::::

::::step[گام ۲: کاربرد فشردگی حجره‌های k-بعدی و وجود نقطهٔ حدی]{uses="H1,H2" cites="theorem-k-cells-are-compact,infinite-subsets-of-compact-sets" proves="G"}
بنا بر [[theorem-k-cells-are-compact|قضیهٔ فشرده بودن هر حجرهٔ k-بعدی]] (قضیهٔ ۲.۴۰ رودین)، حجرهٔ $I$ فشرده است. چون $E$ زیرمجموعه‌ای نامتناهی از مجموعهٔ فشردهٔ $I$ است ($H2$)، [[infinite-subsets-of-compact-sets|قضیهٔ ۲.۳۷ رودین]] نتیجه می‌دهد که $E$ یک نقطهٔ حدی در $I \subseteq \mathbb{R}^k$ دارد؛ و این هدف ($G$) را اثبات می‌کند. $\blacksquare$
::::

:::::
