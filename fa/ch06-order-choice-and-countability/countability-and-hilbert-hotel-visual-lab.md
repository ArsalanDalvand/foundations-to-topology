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
language: en
equalAxes: true
showToolBar: false
showAlgebraInput: false
showResetIcon: false
showZoomButtons: false
preventFocus: true
posterState: { step: 12, showRays: 1 }

commands:
  - "step = Slider(1, 36, 1)"
  - "SetValue(step, 10)"
  - "SetVisibleInView(step, 1, false)"
  - "showRays = Slider(0, 1, 1)"
  - "SetValue(showRays, 1)"
  - "SetVisibleInView(showRays, 1, false)"
  - "ShowAxes(false)"
  - "ShowGrid(false)"
  - "px = {1, 1, 2, 3, 2, 1, 1, 2, 3, 4, 5, 4, 3, 2, 1, 1, 2, 3, 4, 5, 6, 6, 5, 4, 3, 2, 3, 4, 5, 6, 6, 5, 4, 5, 6, 6}"
  - "qy = {1, 2, 1, 1, 2, 3, 4, 3, 2, 1, 1, 2, 3, 4, 5, 6, 5, 4, 3, 2, 1, 2, 3, 4, 5, 6, 6, 5, 4, 3, 4, 5, 6, 6, 5, 6}"
  - "isRedList = {1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 0, 1, 0, 1, 0, 0, 1, 1, 0, 0, 0, 0, 1, 1, 0}"
  - "uniqList = {1, 2, 3, 4, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10, 11, 12, 13, 14, 15, 16, 17, 17, 18, 18, 19, 19, 19, 20, 21, 21, 21, 21, 21, 22, 23, 23}"
  - "curP = Element(px, step)"
  - "curQ = Element(qy, step)"
  - "curRed = Element(isRedList, step)"
  - "uniqCnt = Element(uniqList, step)"
  - "vLat = Sequence(Segment((k, 1), (k, 6)), k, 1, 6)"
  - "hLat = Sequence(Segment((1, k), (6, k)), k, 1, 6)"
  - "SetColor(vLat, \"#e2e8f0\")"
  - "SetColor(hLat, \"#e2e8f0\")"
  - "SetLineThickness(vLat, 2)"
  - "SetLineThickness(hLat, 2)"
  - "ShowLabel(vLat, false)"
  - "ShowLabel(hLat, false)"
  - "ray1 = Segment((0.6, 0.6), (6.3, 6.3))"
  - "ray2 = Segment((0.6, 1.2), (3.15, 6.3))"
  - "ray3 = Segment((1.2, 0.6), (6.3, 3.15))"
  - "ray4 = Segment((0.6, 1.8), (2.1, 6.3))"
  - "ray5 = Segment((1.8, 0.6), (6.3, 2.1))"
  - "SetColor(ray1, \"#f59e0b\")"
  - "SetColor(ray2, \"#fbbf24\")"
  - "SetColor(ray3, \"#fbbf24\")"
  - "SetColor(ray4, \"#fcd34d\")"
  - "SetColor(ray5, \"#fcd34d\")"
  - "SetLineStyle(ray1, 1)"
  - "SetLineStyle(ray2, 1)"
  - "SetLineStyle(ray3, 1)"
  - "SetLineStyle(ray4, 1)"
  - "SetLineStyle(ray5, 1)"
  - "SetLineThickness(ray1, 2)"
  - "SetLineThickness(ray2, 2)"
  - "SetLineThickness(ray3, 2)"
  - "SetLineThickness(ray4, 2)"
  - "SetLineThickness(ray5, 2)"
  - "ShowLabel(ray1, false)"
  - "ShowLabel(ray2, false)"
  - "ShowLabel(ray3, false)"
  - "ShowLabel(ray4, false)"
  - "ShowLabel(ray5, false)"
  - "SetConditionToShowObject(ray1, showRays == 1)"
  - "SetConditionToShowObject(ray2, showRays == 1)"
  - "SetConditionToShowObject(ray3, showRays == 1)"
  - "SetConditionToShowObject(ray4, showRays == 1)"
  - "SetConditionToShowObject(ray5, showRays == 1)"
  - "diagLines = Sequence(Segment((Max(1, s - 6), s - Max(1, s - 6)), (s - Max(1, s - 6), Max(1, s - 6))), s, 3, 11)"
  - "SetColor(diagLines, \"#cbd5e1\")"
  - "SetLineStyle(diagLines, 1)"
  - "SetLineThickness(diagLines, 2)"
  - "ShowLabel(diagLines, false)"
  - "pathSegs = If(step >= 2, Sequence(Segment((Element(px, k), Element(qy, k)), (Element(px, k + 1), Element(qy, k + 1))), k, 1, step - 1))"
  - "SetColor(pathSegs, \"#059669\")"
  - "SetLineThickness(pathSegs, 5)"
  - "ShowLabel(pathSegs, false)"
  - "redPts = {(1, 1), (1, 2), (1, 3), (1, 4), (1, 5), (1, 6), (2, 1), (2, 3), (2, 5), (3, 1), (3, 2), (3, 4), (3, 5), (4, 1), (4, 3), (4, 5), (5, 1), (5, 2), (5, 3), (5, 4), (5, 6), (6, 1), (6, 5)}"
  - "SetColor(redPts, \"#2563eb\")"
  - "SetPointSize(redPts, 6)"
  - "ShowLabel(redPts, false)"
  - "dupPts = {(2, 2), (2, 4), (2, 6), (3, 3), (3, 6), (4, 2), (4, 4), (4, 6), (5, 5), (6, 2), (6, 3), (6, 4), (6, 6)}"
  - "SetColor(dupPts, \"#d97706\")"
  - "SetPointStyle(dupPts, 2)"
  - "SetPointSize(dupPts, 6)"
  - "ShowLabel(dupPts, false)"
  - "HeadPt = (curP, curQ)"
  - "SetColor(HeadPt, \"#dc2626\")"
  - "SetPointSize(HeadPt, 9)"
  - "ShowLabel(HeadPt, false)"
  - "xNums = Sequence(Text(\"\" + k, (k - 0.08, 0.56), false, false), k, 1, 6)"
  - "yNums = Sequence(Text(\"\" + k, (0.58, k - 0.08), false, false), k, 1, 6)"
  - "SetColor(xNums, \"#475569\")"
  - "SetColor(yNums, \"#475569\")"
  - "lblP = Text(\"p\", (6.52, 0.54), false, true)"
  - "lblQ = Text(\"q\", (0.56, 6.52), false, true)"
  - "SetColor(lblP, \"#1e293b\")"
  - "SetColor(lblQ, \"#1e293b\")"

# --- LAB-ENHANCED-START ---
bounds: [0.22, 6.82, 0.22, 6.82]
summary: 'پویش زیگزاگ پادقطری کانتور روی N در N همراه با شعاع‌های هم‌نسبت و جداسازی کسرهای تحویل‌ناپذیر'
watch: ["step", "showRays", "curP", "curQ", "curRed", "uniqCnt"]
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
  - name: showRays
    type: toggle
    label: 'نمایش شعاع‌های هم‌نسبت ($p/q$ برابر)'
    default: 1
readouts:
  - label: 'زوج و کسر کنونی'
    vars: ["curP", "curQ"]
    formula: '({curP:d}, {curQ:d}) \mapsto \frac{{curP:d}}{{curQ:d}}'
    accent: '#dc2626'
  - label: 'وضعیت کسر'
    vars: ["curRed"]
    cases:
      - { value: 1, text: 'تحویل‌ناپذیر ($\gcd = 1$) ✓' }
      - { value: 0, text: 'تکراری ($\gcd > 1$ — حذف) ✗' }
  - label: 'گویاهای یکتا تا این گام'
    vars: ["uniqCnt", "step"]
    formula: '{uniqCnt:d} / {step:d}'
    unit: 'یکتا'
    accent: '#2563eb'
presets:
  - id: diag3
    label: 'گام $3$ ($1/1,\, 1/2,\, 2/1$)'
    set: { step: 3 }
    note: 'دو پادقطر نخست ($s = 2, 3$) فقط شامل کسرهای تحویل‌ناپذیر آبی هستند.'
  - id: dup5
    label: 'گام $5$ (نخستین تکراری $2/2$)'
    set: { step: 5 }
    note: 'دایرهٔ توخالی کهربایی $(2, 2)$ همان کسر تکراری $2/2 = 1/1$ روی شعاع $q = p$ است!'
  - id: diag15
    label: 'گام $15$ (پایان قطر $s = 6$)'
    set: { step: 15 }
    note: 'پویش پنج پادقطر نخست در زمان متناهی به اتمام می‌رسد.'
  - id: deep28
    label: 'گام $28$ (اعماق جدول $6\times 6$)'
    set: { step: 28 }
    note: 'هر زوج $(p, q)$ روی پادقطر $p + q$ اندیس متناهی دقیقی دریافت می‌کند.'
poe:
  prompt: 'زیگزاگ کانتور نخستین بار روی کدام پادقطر $s = p + q$ به یک کسر تکراری برخورد می‌کند؟'
  type: number
  expected: 4
  tolerance: 0
  revealNote: 'روی $s = 4$ زوج $(2, 2)$ برابر $2/2 = 1/1$ نخستین کسر تکراری است (گام ۵).'
missions:
  - id: first-dup
    title: 'شکار نخستین کسر تکراری'
    prompt: 'شاخص `step` را روی $5$ قرار دهید تا نقطهٔ قرمز دقیقاً روی $(2, 2)$ بایستد.'
    check: "step == 5"
    success: 'درست! کسر $2/2$ روی همان شعاع $1/1$ قرار دارد و در نگاشت یک‌به‌یک حذف می‌شود.'
  - id: deep-scan
    title: 'رسیدن به اعماق شبکه'
    prompt: 'پویش را تا دست‌کم گام $28$ پیش ببرید.'
    check: "step >= 28"
    success: 'عالی! هیچ کسر مثبتی پشت خط نمی‌ماند.'
# --- LAB-ENHANCED-END ---
caption: 'زیگزاگ پادقطری کانتور روی $\mathbb{N} \times \mathbb{N}$ با جداسازی کسرهای تحویل‌ناپذیر (آبی توپر) از تکراری‌ها (کهربایی توخالی)'
explain:
  - text: 'نقطه‌های آبی توپر دارای $\gcd(p, q) = 1$ (اعداد گویای تازه) هستند.'
    color: '#2563eb'
    style: dot
    tag: 'یکتا'
  - text: 'دایره‌های کهربایی توخالی دارای $\gcd(p, q) > 1$ و روی شعاع‌های هم‌نسبت مبدأ می‌افتند.'
    color: '#d97706'
    style: dot
    tag: 'تکراری'
  - text: 'مسیر سبز زیگزاگ پادقطرهای متناهی $p + q = s$ را می‌پیماید.'
    color: '#059669'
    style: line
    tag: 'زیگزاگ'
  - text: 'نقطهٔ قرمز بزرگ موقعیت کنونی $(p, q)$ را در گام `step` نشان می‌دهد.'
    color: '#dc2626'
    style: dot
    tag: 'گام فعال'
    set: { step: 5 }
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
