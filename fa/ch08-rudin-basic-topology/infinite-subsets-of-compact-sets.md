---
uid: MK-SX0P00
kind: assertion
subtype: theorem
slug: infinite-subsets-of-compact-sets
status: canonical
schema_version: 2.0.0
lang: fa
translation_role: translation
translation_status: synced
source_lang: en
source_hash: "sha256:70c8df949003"
translators:
  - process:ai-translator/2.0
title_fa: ۲.۳۷ — وجود نقطهٔ حدی برای زیرمجموعه‌های نامتناهی در مجموعهٔ فشرده
title_en: 2.37 — Infinite Subsets of Compact Sets Have a Limit Point (Theorem 2.37)
aliases:
  - قضیهٔ ۲.۳۷ رودین
  - فشردگی نقطهٔ حدی
  - Rudin Theorem 2.37
  - Limit Point Compactness
slogan_fa: هر زیرمجموعهٔ نامتناهی از یک مجموعهٔ فشرده حداقل یک نقطهٔ حدی درون همان مجموعهٔ فشرده دارد
slogan_en: Every infinite subset of a compact set has at least one limit point in that compact set.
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
  - rudin-pma-3e#Sec2.37:p38
authors:
  - human:arsalan-dalvand
created: '2026-12-03T23:03:31Z'
updated: '2026-12-03T23:03:31Z'
rel_requires:
  - open-covers-and-compact-sets
  - neighborhoods-limit-points-and-open-closed-sets
  - neighborhoods-open-and-infinite-limit-points
tags:
  - فشردگی
  - نقطه_حدی
  - مجموعه_نامتناهی
  - رودین
---

:::abstract[پیام محوری و شهود]
یک زیرمجموعهٔ نامتناهی که درون یک مجموعهٔ **فشرده** (compact) جای گرفته باشد، نمی‌تواند نقاط خود را چنان پراکنده کند که در هیچ نقطه‌ای از مجموعه انباشته نشوند. قضیهٔ ۲.۳۷ رودین ثابت می‌کند که هر زیرمجموعهٔ نامتناهی از مجموعهٔ فشردهٔ $K$ دست‌کم یک **نقطهٔ حدی** (limit point) در $K$ دارد؛ این نتیجه حلقه‌ای کلیدی در مسیر اثبات قضایای هاینه–بورل و وایرشتراس است.
:::

---

## ۱. بیان صوری (قضیهٔ ۲.۳۷ رودین)

:::theorem[زیرمجموعه‌های نامتناهی از مجموعه‌های فشرده نقطهٔ حدی دارند]{#statement}
اگر :hyp[$K$ زیرمجموعه‌ای فشرده از فضای متری $X$ باشد]{#H1} و :hyp[$E \subseteq K$ زیرمجموعه‌ای نامتناهی از $K$ باشد]{#H2}، آنگاه :goal[$E$ در $K$ یک نقطهٔ حدی دارد]{#G} (قضیهٔ ۲.۳۷ رودین، ص. ۳۸).
:::

---

## ۲. عکس قضیه و ضرورت فرض‌ها

* **وضعیت عکس قضیه:** در هر فضای متری، عکس قضیه نیز برقرار است (فشردگی با این خاصیت هم‌ارز است که هر زیرمجموعهٔ نامتناهی از $K$ نقطهٔ حدی در $K$ داشته باشد؛ رودین این هم‌ارزی را در $\mathbb{R}^k$ در [[theorem-heine-borel|قضیهٔ هاینه–بورل]] ثابت می‌کند و حالت کلی فضای متری را در تذکر ص. ۴۰ یادآور می‌شود).
* **چرا فشردگی ضروری است:** در $\mathbb{R}$، مجموعهٔ نامتناهی $\mathbb{N}$ هیچ نقطهٔ حدی ندارد و زیرمجموعهٔ نامتناهی $E = \{1/n \mid n \in \mathbb{N}\}$ از $(0, 1)$ دارای نقطهٔ حدی $0 \notin (0, 1)$ است.
* **چرا نامتناهی بودن ضروری است:** هر مجموعهٔ متناهی از نقاط هیچ نقطهٔ حدی ندارد (نتیجهٔ قضیهٔ ۲.۲۰، [[neighborhoods-open-and-infinite-limit-points|باز بودن همسایگی‌ها و نقاط حدی نامتناهی]]).

---

## ۳. برهان صوری (قضیهٔ ۲.۳۷ رودین)

:::::proof[برهان کامل قضیهٔ ۲.۳۷ رودین]{foldable}

::::step[گام ۱: فرض خلف نبود هیچ نقطهٔ حدی برای E در K]{uses="H1,H2" cites="neighborhoods-limit-points-and-open-closed-sets"}
به برهان خلف فرض می‌کنیم هیچ نقطه‌ای از $K$ نقطهٔ حدی $E$ نباشد.

بنا بر تعریف ۲.۱۸(ب) ([[neighborhoods-limit-points-and-open-closed-sets|همسایگی‌ها، نقاط حدی و مجموعه‌های باز و بسته]])، هر $q \in K$ دارای همسایگی‌ای مانند $V_q$ است که هیچ نقطه‌ای از $E$ متمایز از $q$ را در بر نمی‌گیرد. پس هر $V_q$ حداکثر یک نقطه از $E$ (یعنی خود $q$، در صورتی که $q \in E$) را شامل می‌شود.
::::

::::step[گام ۲: نشان دادن اینکه هیچ زیرخانوادهٔ متناهی نمی‌تواند E را بپوشاند]{uses="H2"}
زیرخانوادهٔ متناهی دلخواهی مانند $V_{q_1}, \dots, V_{q_n}$ از $\{V_q \mid q \in K\}$ را در نظر بگیرید. چون هر $V_{q_i}$ حداکثر یک نقطه از $E$ را در بر دارد، اجتماع آن‌ها یعنی $V_{q_1} \cup \dots \cup V_{q_n}$ حداکثر $n$ نقطه از $E$ را در بر می‌گیرد.

از آنجا که $E$ نامتناهی است ($H2$)، آشکار است که هیچ زیرخانوادهٔ متناهی از $\{V_q\}$ نمی‌تواند $E$ را بپوشاند.
::::

::::step[گام ۳: رسیدن به تناقض با فشردگی K]{uses="H1,H2" cites="neighborhoods-open-and-infinite-limit-points" proves="G"}
چون $E \subseteq K$، هیچ زیرخانوادهٔ متناهی از $\{V_q\}$ نمی‌تواند $K$ را نیز بپوشاند.

از سوی دیگر، هر $V_q$ بنا بر قضیهٔ ۲.۱۹ ([[neighborhoods-open-and-infinite-limit-points|باز بودن همسایگی‌ها و نقاط حدی نامتناهی]]) باز است و برای هر $q \in K$ داریم $q \in V_q$؛ پس $\{V_q \mid q \in K\}$ یک **پوشش باز** (open cover) برای $K$ است. نداشتن زیرپوشش متناهی با فشردگی $K$ ($H1$) در تناقض است. بنابراین $E$ در $K$ نقطهٔ حدی دارد و ($G$) ثابت می‌شود. $\blacksquare$
::::

:::::

:::tip[تمرین‌های قابل حل تا اینجا]
تا این نقطه از نظریهٔ فشردگی (`۲.۳۱ تا ۲.۳۷`)، تمرین‌های ۱۲ تا ۱۶ — به‌ویژه مثال مهم نبود فشردگی در $\mathbb{Q}$ (`۲.۱۶`) — قابل حل هستند: [[rudin-ch2-ex-12]]، [[rudin-ch2-ex-13]]، [[rudin-ch2-ex-14]]، [[rudin-ch2-ex-15]] و [[rudin-ch2-ex-16]].
:::
