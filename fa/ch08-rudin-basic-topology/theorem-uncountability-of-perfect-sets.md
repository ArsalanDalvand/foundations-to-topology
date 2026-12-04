---
uid: MK-6R68BG
kind: assertion
subtype: theorem
slug: theorem-uncountability-of-perfect-sets
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:a9653136e801"
translators:
  - "process:ai-translator/2.0"
title_fa: "۲.۴۳ — قضیهٔ ناشمارا بودن مجموعه‌های کامل ناتهی در فضای اقلیدسی"
title_en: "2.43 — Theorem Nonempty Perfect Sets in R^k Are Uncountable (Theorem 2.43)"
aliases:
  - "قضیهٔ ۲.۴۳ رودین"
  - "ناشمارایی مجموعه‌های کامل"
slogan_fa: "هر مجموعهٔ کامل ناتهی در فضای اقلیدسی ناشمارا است و در نتیجه هر بازهٔ ناتباهیده ناشمارا است"
slogan_en: "Every nonempty perfect set in R^k is uncountable, implying every interval [a, b] is uncountable"
msc_primary: '54D30'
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
  - rudin-pma-3e#Sec2.43:p41
authors:
  - human:arsalan-dalvand
created: '2026-12-03T23:03:31Z'
updated: '2026-12-03T23:03:31Z'
rel_requires:
  - cantor-intersection-theorem-compact
  - theorem-heine-borel
tags:
  - مجموعه_کامل
  - ناشمارایی
  - فشردگی
  - رودین
---

:::abstract[پیام اصلی و شهود]
یک **مجموعهٔ کامل** (perfect set) مجموعه‌ای بسته است که هیچ نقطهٔ تنهایی ندارد ([[neighborhoods-limit-points-and-open-closed-sets|همسایگی، نقطهٔ حدی و مجموعه‌های باز و بسته]]). قضیهٔ ۲.۴۳ رودین ثابت می‌کند که همین شرط صرفاً توپولوژیکی در $\mathbb{R}^k$ موجب **ناشمارا** (uncountable؛ در ترجمهٔ عالم‌زاده «شمارش‌ناپذیر») بودن مجموعه می‌شود: هیچ فهرست شمارایی نمی‌تواند یک مجموعهٔ کامل ناتهی را در بر بگیرد، زیرا همسایگی‌های فشردهٔ تودرتو می‌توانند تک‌تک نقطه‌های فهرست را دور بزنند.
:::

---

## ۱. بیان صوری (قضیهٔ ۲.۴۳ رودین)

:::theorem[ناشمارا بودن مجموعه‌های کامل ناتهی در فضای اقلیدسی]{#statement}
فرض کنید $P$ یک :hyp[مجموعهٔ ناتهی]{#H1} و :hyp[کامل در $\mathbb{R}^k$]{#H2} باشد. آنگاه :goal[$P$ ناشمارا است]{#G} (قضیهٔ ۲.۴۳ رودین، ص ۴۱).
:::

رودین به‌عنوان پیامدی بی‌درنگ، ناشمارا بودن هر بازهٔ بستهٔ ناتباهیده و خود خط حقیقی را بدون استفاده از بسط دهدهی یا دودویی نتیجه می‌گیرد:

:::corollary[ناشمارا بودن بازه‌های بسته و خط حقیقی]{#cor-intervals-uncountable}
هر بازهٔ $[a, b]$ ($a < b$) ناشمارا است. به‌ویژه مجموعهٔ همهٔ اعداد حقیقی $\mathbb{R}$ ناشمارا است (نتیجهٔ قضیهٔ ۲.۴۳ رودین، ص ۴۱).
:::

:::proof[برهان نتیجه]{foldable}
چون $a < b$، بازهٔ $[a, b] \subseteq \mathbb{R}^1$ ناتهی و بسته است. برای هر $x \in [a, b]$ و هر $r > 0$، همسایگی باز $(x - r, x + r)$ مجموعهٔ $[a, b]$ را در نقطه‌ای غیر از $x$ قطع می‌کند (برای نمونه در $x + \min(r, b - x)/2$ هرگاه $x < b$، و در $b - \min(r, b - a)/2$ هرگاه $x = b$).

بنابراین هر نقطهٔ $[a, b]$ نقطهٔ حدی $[a, b]$ است، پس $[a, b]$ مجموعه‌ای کامل است. بنا بر قضیهٔ ۲.۴۳، بازهٔ $[a, b]$ ناشمارا است و چون $[a, b] \subseteq \mathbb{R}$، مجموعهٔ $\mathbb{R}$ نیز ناشمارا خواهد بود. $\blacksquare$
:::

---

## ۲. وضعیت عکس قضیه و شرایط مرزی

* **عکس قضیه نادرست است:** یک زیرمجموعهٔ ناشمارا از $\mathbb{R}^k$ لزوماً کامل نیست. برای نمونه $(0, 1)$ ناشمارا است اما بسته نیست، و $[0, 1] \cup \{2\}$ ناشمارا و بسته است اما در نقطهٔ $2$ یک نقطهٔ تنها دارد.
* **ضرورت ناتهی بودن ($H1$):** مجموعهٔ تهی $\emptyset$ به‌طور تهی بسته است و هیچ نقطهٔ تنهایی ندارد، پس کامل است؛ اما متناهی و در نتیجه شمارا است.
* **ضرورت کامل بودن ($H2$):** هیچ‌یک از دو شرط به‌تنهایی کافی نیست. مجموعهٔ $\mathbb{Q} \subseteq \mathbb{R}^1$ هیچ نقطهٔ تنهایی ندارد اما چون بسته نیست شمارا است؛ برعکس، $\mathbb{Z} \subseteq \mathbb{R}^1$ بسته است اما چون هر عدد صحیح نقطهٔ تنها است شمارا می‌ماند.

---

## ۳. برهان صوری

:::proof[برهان صوری کامل]{foldable}
![[proof-uncountability-of-perfect-sets]]
:::
