---
uid: MK-V7ZTP2
kind: assertion
subtype: theorem
slug: theorem-compact-sets-are-closed
status: canonical
schema_version: 2.0.0
lang: fa
translation_role: translation
translation_status: synced
source_lang: en
source_hash: "sha256:d41b91b08f2e"
translators:
  - process:ai-translator/2.0
title_fa: ۲.۳۴ — قضیهٔ بسته بودن مجموعه‌های فشرده
title_en: 2.34 — Theorem Compact Sets Are Closed (Theorem 2.34)
aliases:
  - قضیهٔ ۲.۳۴ رودین
  - زیرمجموعه‌های فشرده بسته‌اند
  - Rudin Theorem 2.34
  - Compact Subsets Are Closed
slogan_fa: هر زیرمجموعهٔ فشرده از یک فضای متری لزوماً بسته است
slogan_en: Every compact subset of a metric space is closed.
msc_primary: '54D30'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: understand
bloom_knowledge: conceptual
dok: 2
verification_tier: L0_schema
sources:
  - rudin-pma-3e#Sec2.34:p37
  - cummings-real-analysis#Sec5.4:p147-148
  - su-real-analysis-lectures#Lec12
  - alcock-think-analysis#Sec2.10:p27-30
authors:
  - human:arsalan-dalvand
created: '2026-12-03T23:03:31Z'
updated: '2026-12-06T11:00:00Z'
rel_requires:
  - open-covers-and-compact-sets
  - neighborhoods-limit-points-and-open-closed-sets
  - open-closed-duality-and-arbitrary-unions
tags:
  - فشردگی
  - مجموعه_بسته
  - فضای_متری
  - رودین
---

:::abstract[پیام محوری و شهود]
هر زیرمجموعهٔ **فشرده** (compact) از یک فضای متری به‌طور خودکار **بسته** (closed) است. فشردگی مانع می‌شود مجموعه هیچ نقطهٔ حدی را بیرون از خود جا بگذارد: هر نقطهٔ بیرونی $p \notin K$ با گوی‌های باز مجزا از تک‌تک نقاط $q \in K$ جدا می‌شود و یک زیرپوشش متناهی این جداسازی‌ها را در یک گوی محافظ پیرامون $p$ درون $K^c$ گرد می‌آورد.
:::

**به زبان ساده:** یک مجموعهٔ فشرده نمی‌تواند مانند $(0, 1)$ لبهٔ غایب و باز داشته باشد. هر نقطهٔ $p$ بیرون از $K$ را بردارید: فشردگی به شما اجازه می‌دهد پیرامون $p$ یک حباب باز بسازید که کل $K$ را نبرد؛ پس $K^c$ باز و $K$ بسته است.:sidenote[در ترکیب با [[intrinsic-nature-of-compactness|ذاتی بودن فشردگی]]، هر مجموعهٔ فشردهٔ $K$ در *هر* فضای متری $X$ دربرگیرندهٔ خود بسته است!]

---

## ۱. بیان صوری (قضیهٔ ۲.۳۴ رودین)

:::theorem[زیرمجموعه‌های فشرده در فضاهای متری بسته‌اند]{#statement}
فرض کنید :hyp[$X$ یک فضای متری باشد]{#H1} و :hyp[$K \subseteq X$ زیرمجموعه‌ای فشرده از $X$ باشد]{#H2}. آنگاه :goal[$K$ در $X$ بسته است]{#G} (قضیهٔ ۲.۳۴ رودین، ص. ۳۷).
:::

**کاربرد فوری (فرانسیس سو، درس‌گفتار ۱۲):** قضیهٔ ۲.۳۴ برهانی یک‌خطی برای نافشرده بودن $(0, 1)$ در $\mathbb{R}$ می‌دهد: قطعهٔ $(0, 1)$ بسته نیست (نقاط حدی $0$ و $1$ را کم دارد)، پس بنا بر عکس نقیض نمی‌تواند فشرده باشد!

---

## ۲. بررسی عکس (الکاک، بخش ۲.۱۰) و جدول محک فرض‌ها

لارا الکاک (بخش ۲.۱۰) هشدار می‌دهد که استلزام یک‌طرفه ($\implies$) را با دوشرطی ($\iff$) اشتباه نگیریم. قضیهٔ ۲.۳۴ ثابت می‌کند فشرده $\implies$ بسته، **نه** عکس آن را:

* **وضعیت عکس (بسته $\not\Rightarrow$ فشرده):** در حالت کلی نادرست است. هر دو مجموعهٔ $\mathbb{R}$ و $[0, \infty)$ در $\mathbb{R}$ بسته‌اند، اما هیچ‌یک فشرده نیستند زیرا $\{(-n, n) \mid n \in \mathbb{N}\}$ زیرپوشش متناهی ندارد.
* **حتی بسته و کران‌دار بودن کافی نیست:** یک فضای متری گسستهٔ نامتناهی مانند $\mathbb{N}$ (با $d(m, n) = 1$ برای $m \neq n$) در خود بسته و کران‌دار ($\operatorname{diam} = 1$) است، اما فشرده نیست زیرا $\{\{n\} \mid n \in \mathbb{N}\}$ زیرپوشش متناهی ندارد (بنگرید به [[pitfall-closed-bounded-not-compact|دام بسته و کران‌دار ولی نافشرده]]).
* **عکس‌های جزئی معتبر:** در $\mathbb{R}^k$، افزودن کران‌داری عکس قضیه را برقرار می‌کند ([[theorem-heine-borel|قضیهٔ هاینه–بورل]]). درون هر مجموعهٔ فشردهٔ $K$ نیز هر زیرمجموعهٔ بسته فشرده است ([[closed-subsets-of-compact-sets|فشرده بودن زیرمجموعه‌های بسته از مجموعهٔ فشرده]]).:sidenote[به تفاوت منطقی دقت کنید: قضیهٔ ۲.۳۴ می‌گوید «فشرده پس بسته»، اما قضیهٔ ۲.۳۵ می‌گوید «بسته *درون فشرده* پس فشرده»؛ این دو عکس یکدیگر نیستند!]

| فرض | اگر حذف شود چه رخ می‌دهد؟ | مثال نقض / شاهد |
| :--- | :--- | :--- |
| فشرده بودن $K$ | مجموعه می‌تواند نقاط حدی بیرونی را جا بگذارد | $(0, 1)$ در $\mathbb{R}$ کران‌دار است اما بسته نیست ($0$ نقطهٔ حدی بیرونی است) |
| متری (هاسدورف) بودن $X$ | مجموعه‌های فشرده لزوماً بسته نیستند | $X = \{a, b\}$ با توپولوژی ناگسستهٔ $\{\emptyset, X\}$: $\{a\}$ متناهی پس فشرده است، اما $\{b\}$ باز نیست |
| بسته بودن $K$ در $X$ (آزمون عکس) | بسته بودن به‌تنهایی فشردگی نمی‌دهد | $\mathbb{R}$، $\mathbb{Z}$ یا فضای گسستهٔ نامتناهی $\mathbb{N}$ بسته‌اند اما نافشرده |

---

## ۳. برهان صوری

:::proof[برهان کامل صوری]{foldable}
![[proof-compact-sets-are-closed]]
:::

:::tip[جمع‌بندی ۳۰ ثانیه‌ای]
در هر فضای متری، **فشرده $\implies$ بسته**؛ زیرا فشردگی بی‌نهایت جداسازی نقطه‌به‌نقطه را در یک گوی باز پیرامون هر نقطهٔ بیرونی $p \notin K$ فشرده می‌کند. عکس قضیه نادرست است ($\mathbb{R}$ و فضاهای گسستهٔ نامتناهی بسته‌اند اما فشرده نیستند) و جداسازی هاسدورفِ متریک نقشی حیاتی دارد.
:::
