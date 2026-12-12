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
visual_engine: geogebra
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
```geogebra
id: "countability-zigzag-lab"
appName: geometry
width: 800
height: 480
language: fa
showToolBar: false
showAlgebraInput: false
showResetIcon: true
showZoomButtons: true
preventFocus: true

commands:
  - "step = Slider(1, 36, 1)"
  - "SetValue(step, 10)"
  - "ShowAxes(true)"
  - "ShowGrid(true)"
  - "px = {1, 1, 2, 3, 2, 1, 1, 2, 3, 4, 5, 4, 3, 2, 1, 1, 2, 3, 4, 5, 6, 6, 5, 4, 3, 2, 3, 4, 5, 6, 6, 5, 4, 5, 6, 6}"
  - "qy = {1, 2, 1, 1, 2, 3, 4, 3, 2, 1, 1, 2, 3, 4, 5, 6, 5, 4, 3, 2, 1, 2, 3, 4, 5, 6, 6, 5, 4, 3, 4, 5, 6, 6, 5, 6}"
  - "diagLines = Sequence(Segment((Max(1, s - 6), s - Max(1, s - 6)), (s - Max(1, s - 6), Max(1, s - 6))), s, 3, 11)"
  - "SetColor(diagLines, \"#cbd5e1\")"
  - "SetLineStyle(diagLines, 1)"
  - "redPts = {(1, 1), (1, 2), (1, 3), (1, 4), (1, 5), (1, 6), (2, 1), (2, 3), (2, 5), (3, 1), (3, 2), (3, 4), (3, 5), (4, 1), (4, 3), (4, 5), (5, 1), (5, 2), (5, 3), (5, 4), (5, 6), (6, 1), (6, 5)}"
  - "SetColor(redPts, \"#2563eb\")"
  - "SetPointSize(redPts, 5)"
  - "dupPts = {(2, 2), (2, 4), (2, 6), (3, 3), (3, 6), (4, 2), (4, 4), (4, 6), (5, 5), (6, 2), (6, 3), (6, 4), (6, 6)}"
  - "SetColor(dupPts, \"#d97706\")"
  - "SetPointSize(dupPts, 4)"
  - "pathSegs = If(step >= 2, Sequence(Segment((Element(px, k), Element(qy, k)), (Element(px, k + 1), Element(qy, k + 1))), k, 1, step - 1))"
  - "SetColor(pathSegs, \"#059669\")"
  - "SetLineThickness(pathSegs, 5)"
  - "visitedPts = Sequence((Element(px, k), Element(qy, k)), k, 1, step)"
  - "SetColor(visitedPts, \"#059669\")"
  - "SetPointSize(visitedPts, 6)"
  - "headPt = (Element(px, step), Element(qy, step))"
  - "SetColor(headPt, \"#dc2626\")"
  - "SetPointSize(headPt, 8)"
  - "ZoomIn(0.3, 0.3, 6.7, 6.7)"

# --- LAB-ENHANCED-START ---
bounds: [0.3, 6.7, 0.3, 6.7]
summary: 'پویش زیگزاگ پادقطری کانتور روی N در N و جداسازی کسرهای تحویل‌ناپذیر از تکراری‌ها'
watch: ["step"]
controls:
  - name: step
    type: slider
    label: 'شاخص گام شمارش (`step`)'
    min: 1
    max: 36
    step: 1
    default: 10
    play: true
    playIntervalMs: 550
readouts:
  - label: 'پیشرفت پویش'
    vars: ["step"]
    formula: '{step:d} / 36'
    unit: 'گام'
    accent: '#dc2626'
presets:
  - id: diag3
    label: 'گام $3$ ($1/1,\, 1/2,\, 2/1$)'
    set: { step: 3 }
    note: 'دو پادقطر نخست ($s = 2, 3$) فقط شامل کسرهای تحویل‌ناپذیر آبی هستند.'
  - id: dup6
    label: 'گام $6$ (نخستین تکراری $2/2$)'
    set: { step: 6 }
    note: 'نقطهٔ کهربایی $(2, 2)$ همان کسر تکراری $2/2 = 1/1$ است که در $\mathbb{Q}^+$ حذف می‌شود.'
  - id: diag15
    label: 'گام $15$ (پایان قطر $s = 6$)'
    set: { step: 15 }
    note: 'پویش پنج پادقطر نخست در زمان متناهی به اتمام می‌رسد.'
  - id: deep28
    label: 'گام $28$ (اعماق جدول $6\times 6$)'
    set: { step: 28 }
    note: 'هر نقطهٔ $(p, q)$ در پادقطر $p + q$ اندیس متناهی دقیقی دریافت می‌کند.'
# --- LAB-ENHANCED-END ---
caption: 'زیگزاگ پادقطری کانتور روی $\mathbb{N} \times \mathbb{N}$ با جداسازی کسرهای تحویل‌ناپذیر (آبی) از تکراری‌ها (کهربایی)'
explain:
  - text: 'خط‌چین‌ها پادقطرهای متناهی $p + q = s$ را نشان می‌دهند؛ هر نقطهٔ شبکهٔ $(p, q)$ روی یک قطر متناهی می‌نشیند.'
    color: '#94a3b8'
    style: dashed
    tag: 'پادقطر'
  - text: 'نقطه‌های آبی دارای $\gcd(p, q) = 1$ (گویاهای مثبت تازه) و نقطه‌های کهربایی دارای $\gcd(p, q) > 1$ (تکرار مقدارهای پیشین) هستند.'
    color: '#2563eb'
    style: dot
    tag: 'تحویل‌ناپذیر'
  - text: 'کسرهای معادل روی یک شعاع تکراری با نقطهٔ کهربایی مشخص شده‌اند.'
    color: '#d97706'
    style: dot
    tag: 'تکراری'
  - text: 'مسیر سبز زیگزاگ در گام متناهی به اندیس `step` می‌رسد و نقطهٔ قرمز مکان فعلی $(p, q)$ را نشان می‌دهد.'
    color: '#059669'
    style: line
    tag: 'مسیر پویش'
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
