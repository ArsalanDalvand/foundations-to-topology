---
uid: MK-HDT9H4
kind: visual_lab
subtype: geogebra_2d
slug: countability-and-hilbert-hotel-visual-lab
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:87b475a5797b"
translators:
  - "process:ai-translator/2.0"
title_fa: آزمایشگاه بصری شمارایی، زیگزاگ کانتور و هتل هیلبرت
title_en: Countability, Cantor Zigzag, and Hilbert's Hotel Visual Lab
aliases:
  - آزمایشگاه زیگزاگ کانتور
  - آزمایشگاه شمارایی گویاها
slogan_fa: پیمایش زیگزاگی شبکهٔ اعداد طبیعی، تفکیک کسرهای تحویل‌ناپذیر از تکراری و شهود جابه‌جایی هتل هیلبرت
slogan_en: Interactive Cantor zigzag traversal of N x N separating reduced rationals from duplicates alongside Hilbert's Hotel shifts
msc_primary: '03E10'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: apply
bloom_knowledge: conceptual
dok: 2
visual_engine: "microlab"
ggb_app: geometry
ggb_play_button: false
sources:
  - rudin-pma-3e#Sec2.1-2.14:p24-30
  - tao-analysis1-2023#Sec8.1:p159-165
  - cummings-real-analysis#Ch2:p39-50
authors:
  - human:arsalan-dalvand
created: '2026-12-06T01:20:00Z'
updated: '2026-12-06T01:20:00Z'
rel_visualizes:
  - countable-union-and-countability-of-q
rel_requires:
  - countable-union-and-countability-of-q
  - countable-sets-and-infinite-subsets
tags:
  - شمارایی
  - اعداد_گویا
  - شمارش_قطری
  - هتل_هیلبرت
  - آزمایشگاه_بصری
  - جئوجبرا
---

:::abstract[هدف آزمایشگاه و چرخهٔ پیش‌بینی، مشاهده و تبیین]
چگونه مجموعهٔ چگالی مانند $\mathbb{Q}^+$ دقیقاً هم‌شمارهٔ $\mathbb{N}$ است، و چگونه یک هتل نامتناهی با وجود پر بودن تمام اتاق‌ها می‌تواند از بی‌نهایت مهمان تازه پذیرایی کند؟ در این آزمایشگاه، زیگزاگ قطری کانتور را روی شبکهٔ $\mathbb{N} \times \mathbb{N}$ (نمایندهٔ کسرهای $p/q$) می‌پیمایید، کسرهای تحویل‌ناپذیر ($\gcd(p, q) = 1$) را از رونوشت‌های تکراری جدا می‌کنید و این پیمایش را به [[countable-union-and-countability-of-q|اجتماع شمارا و شمارایی گویاها]] و جابه‌جایی‌های هتل هیلبرت پیوند می‌دهید.
:::

---

## ۱. پیش‌بینی

:::question[پیش از دست زدن به کنترل‌ها پیش‌بینی کنید]
نقطه‌های شبکه‌ای $(p, q)$ با $1 \le p, q \le 6$ را به‌عنوان نمایش کسرهای $p/q \in \mathbb{Q}^+$ در نظر بگیرید که روی پادقطرهای $p + q = s$ برای $s = 2, 3, 4, \dots$ پیموده می‌شوند.
1. زیگزاگ نخستین بار روی کدام قطر $s = p + q$ به یک کسر **تکراری** هم‌ارز با مقداری پیشین برخورد می‌کند؟
2. اگر بخواهیم **شمارای نامتناهی** مهمان از یک اتوبوس نامتناهی را در هتل پر هیلبرت (اتاق‌های $1, 2, 3, \dots$) جای دهیم، چرا جابه‌جایی $n \mapsto n + 1$ ناکافی است اما $n \mapsto 2n$ کارساز است؟
:::

---

## ۲. مشاهده

::::split{ratio="45:55" sticky="left"}
:::pane
شاخص پیمایش `step` ($1$ تا $36$) را روی پادقطرهای $p + q = s$ شبکهٔ $6 \times 6$ پیش ببرید (نقطه‌های آبی $\gcd(p, q) = 1$ دارند و نقطه‌های کهربایی کسرهای تکراری با $\gcd(p, q) > 1$ هستند):

1. :param[گام $3$ (دو قطر $s = 2, 3$)]{lab="countability-zigzag-lab" set="step=3"} را ببینید — مسیر از $(1, 1) \to (1, 2) \to (2, 1)$ می‌گذرد که همگی کسرهای تحویل‌ناپذیر $1/1, 1/2, 2/1$ هستند.
2. به :param[گام $6$ (تکمیل قطر $s = 4$)]{lab="countability-zigzag-lab" set="step=6"} بروید — پس از $(3, 1)$، زیگزاگ به نخستین نقطهٔ کهربایی $(2, 2)$ می‌رسد که برابر $2/2 = 1/1$ است و برای ساخت نگاشت یک‌به‌یک به $\mathbb{N}$ باید از آن گذشت.
3. به :param[گام $15$ (تا پایان قطر $s = 6$)]{lab="countability-zigzag-lab" set="step=15"} بپرید — قطر $s = 6$ سه نقطهٔ تکراری $(4, 2), (3, 3), (2, 4)$ را میان دو کسر تحویل‌ناپذیر $5/1$ و $1/5$ در بر دارد.
4. تا :param[گام $28$ (اعماق شبکهٔ $6 \times 6$)]{lab="countability-zigzag-lab" set="step=28"} پیش بروید — هر زوج متناهی $(p, q)$ روی یک قطر متناهی $s = p + q$ قرار دارد و هیچ عدد گویای مثبتی پشت خط نمی‌ماند.
:::

:::pane
```microlab
id: countability-zigzag-lab
widget: cantor-zigzag
width: 800
height: 480
posterState:
  step: 12
  showRays: 1
pdfStates:
- label: 'زیگزاگ ($k = 10$)'
  set:
    step: 10
    showRays: 1
    hotelMode: 0
- label: 'پرتوها و $k = 28$'
  set:
    step: 28
    showRays: 1
    hotelMode: 0
summary: پویش زیگزاگ پادقطری کانتور روی N در N همراه با شعاع‌های هم‌نسبت و جداسازی کسرهای تحویل‌ناپذیر
watch:
- step
- showRays
- curP
- curQ
- curRed
- uniqCnt
- hotelMode
controls:
- name: step
  type: slider
  label: شاخص گام شمارش (`step`)
  min: 1
  max: 36
  step: 1
  default: 10
  play: true
  playIntervalMs: 550
- name: showRays
  type: toggle
  label: 'نمایش شعاع‌های هم‌نسبت ($p/q$ برابر)'
  default: 1
- name: hotelMode
  type: segmented
  label: نما
  default: 0
  options:
  - value: 0
    label: 'زیگزاگ $\mathbb{Q}^+$'
  - value: 1
    label: 'هتل: $n\mapsto n+1$'
  - value: 2
    label: 'هتل: $n\mapsto 2n$'
readouts:
- label: زوج و کسر کنونی
  vars:
  - curP
  - curQ
  formula: '({curP:d}, {curQ:d}) \mapsto \frac{{curP:d}}{{curQ:d}}'
  accent: '#dc2626'
- label: وضعیت کسر
  vars:
  - curRed
  cases:
  - value: 1
    text: 'تحویل‌ناپذیر ($\gcd = 1$) ✓'
  - value: 0
    text: 'تکراری ($\gcd > 1$ — حذف) ✗'
- label: گویاهای یکتا تا این گام
  vars:
  - uniqCnt
  - step
  formula: '{uniqCnt:d} / {step:d}'
  unit: یکتا
  accent: '#2563eb'
presets:
- id: diag3
  label: 'گام $3$ ($1/1,\, 1/2,\, 2/1$)'
  set:
    step: 3
  note: 'دو پادقطر نخست ($s = 2, 3$) فقط شامل کسرهای تحویل‌ناپذیر آبی هستند.'
- id: dup5
  label: 'گام $5$ (نخستین تکراری $2/2$)'
  set:
    step: 5
  note: 'دایرهٔ توخالی کهربایی $(2, 2)$ همان کسر تکراری $2/2 = 1/1$ روی شعاع $q = p$ است!'
- id: diag15
  label: 'گام $15$ (پایان قطر $s = 6$)'
  set:
    step: 15
  note: پویش پنج پادقطر نخست در زمان متناهی به اتمام می‌رسد.
- id: deep28
  label: 'گام $28$ (اعماق جدول $6\times 6$)'
  set:
    step: 28
  note: 'هر زوج $(p, q)$ روی پادقطر $p + q$ اندیس متناهی دقیقی دریافت می‌کند.'
poe:
  prompt: 'زیگزاگ کانتور نخستین بار روی کدام پادقطر $s = p + q$ به یک کسر تکراری برخورد می‌کند؟'
  type: number
  expected: 4
  tolerance: 0
  revealNote: 'روی $s = 4$ زوج $(2, 2)$ برابر $2/2 = 1/1$ نخستین کسر تکراری است (گام ۵).'
missions:
- id: first-dup
  title: شکار نخستین کسر تکراری
  prompt: 'شاخص `step` را روی $5$ قرار دهید تا نقطهٔ قرمز دقیقاً روی $(2, 2)$ بایستد.'
  check: step == 5
  success: 'درست! کسر $2/2$ روی همان شعاع $1/1$ قرار دارد و در نگاشت یک‌به‌یک حذف می‌شود.'
- id: deep-scan
  title: رسیدن به اعماق شبکه
  prompt: 'پویش را تا دست‌کم گام $28$ پیش ببرید.'
  check: step >= 28
  success: عالی! هیچ کسر مثبتی پشت خط نمی‌ماند.
caption: 'زیگزاگ پادقطری کانتور روی $\mathbb{N} \times \mathbb{N}$ با جداسازی کسرهای تحویل‌ناپذیر (آبی توپر) از تکراری‌ها (کهربایی توخالی)'
explain:
- text: 'نقطه‌های آبی توپر دارای $\gcd(p, q) = 1$ (اعداد گویای تازه) هستند.'
  color: '#2563eb'
  style: dot
  tag: یکتا
- text: 'دایره‌های کهربایی توخالی دارای $\gcd(p, q) > 1$ و روی شعاع‌های هم‌نسبت مبدأ می‌افتند.'
  color: '#d97706'
  style: dot
  tag: تکراری
- text: 'مسیر سبز زیگزاگ پادقطرهای متناهی $p + q = s$ را می‌پیماید.'
  color: '#059669'
  style: line
  tag: زیگزاگ
- text: 'نقطهٔ قرمز بزرگ موقعیت کنونی $(p, q)$ را در گام `step` نشان می‌دهد.'
  color: '#dc2626'
  style: dot
  tag: گام فعال
  set:
    step: 5
```
:::
::::

---

## ۳. تبیین

:::success[تبیین ریاضی]{foldable}
1. **چرا شمارش سطر به سطر شکست می‌خورد و پادقطرها کار می‌کنند:** فهرست کردن سطر $q = 1$ ($1/1, 2/1, 3/1, \dots$) تمام $\mathbb{N}$ را پیش از رسیدن به $1/2$ به پایان می‌رساند. دسته‌بندی $\mathbb{N} \times \mathbb{N}$ روی پادقطرهای متناهی $p + q = s$ ($s \ge 2$) سبب می‌شود هر قطر تنها $s - 1$ زوج داشته باشد و هر زوج $(p, q)$ در زمان متناهی دیده شود. حذف زوج‌های تکراری ($\gcd(p, q) > 1$) مجموعهٔ $\mathbb{Q}^+$ را به‌صورت یک‌به‌یک درون $\mathbb{N}$ می‌نشاند ([[countable-sets-and-infinite-subsets|مجموعه‌های شمارا و زیرمجموعه‌های نامتناهی]]، [[countable-union-and-countability-of-q|اجتماع شمارا و شمارایی گویاها]]).
2. **هتل هیلبرت و اجتماع‌های شمارا:** در هتل نامتناهیِ پر با اتاق‌های $1, 2, 3, \dots$:
   * جابه‌جایی $n \mapsto n + 1$ اتاق $1$ را برای **یک** مهمان تازه خالی می‌کند (و $n \mapsto n + k$ برای تعداد متناهی مهمان).
   * جابه‌جایی $n \mapsto 2n$ مهمان‌های کنونی را به اتاق‌های زوج می‌فرستد و مجموعهٔ نامتناهی $\{1, 3, 5, \dots\}$ را برای یک اتوبوس شمارای نامتناهی آزاد می‌گذارد.
   * برای شمارای نامتناهی اتوبوس (آرایهٔ $\mathbb{N} \times \mathbb{N}$ از مهمان‌ها)، همان زیگزاگ کانتور (یا نگاشت توان اول $(p, q) \mapsto 2^p 3^q$) به هر مهمان شماره اتاق یکتایی اختصاص می‌دهد.
:::
