---
uid: MK-K1S5ZG
kind: visual_lab
subtype: geogebra_2d
slug: tromino-tiling-visual-lab
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:e8bbfd7414be"
translators:
  - "process:ai-translator/2.0"
title_fa: "آزمایشگاه کاشی‌کاری با ترومینو"
title_en: "Tromino Tiling Visual Lab"
aliases: []
slogan_fa: "کاوش تعاملی تقسیم بازگشتی جدول و چیدمان ترومینوها"
slogan_en: "Interactive exploration of recursive quadrant subdivision and tromino tiling"
msc_primary: '05B45'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: apply
bloom_knowledge: conceptual
dok: 2
visual_engine: geogebra
ggb_app: geometry
ggb_play_button: true
sources:
  - velleman-3e#Sec6.2:p285-288
authors:
  - human:arsalan-dalvand
created: '2026-12-03T20:50:22Z'
updated: '2026-12-03T20:50:22Z'
rel_visualizes:
  - theorem-tromino-tiling
  - proof-tromino-tiling
rel_requires:
  - theorem-tromino-tiling
tags:
  - استقرای_ریاضی
  - کاشی‌کاری_با_ترومینو
  - آزمایشگاه_دیداری
  - جئوجبرا
---

:::abstract[هدف آزمایشگاه و چرخهٔ پیش‌بینی، مشاهده و تبیین]
این آزمایشگاه تعاملی جئوجبرا هستهٔ هندسی [[theorem-tromino-tiling|قضیهٔ کاشی‌کاری با ترومینو]] را به تصویر می‌کشد (وِلمن §۶.۲، شکل‌های ۶.۳ تا ۶.۹، صص ۲۸۵–۲۸۸). با جابه‌جایی میان اندازه‌های $n = 1, 2, 3$ می‌بینید که چگونه نصف کردن جدول $2^n \times 2^n$ و قرار دادن یک **کاشی L-شکل (ترومینو)** (tromino) در مرکز، صفحه را به چهار زیرمسئلهٔ هم‌شکل و نیم‌اندازه فرو می‌کاهد.
:::

---

## ۱. پیش‌بینی

:::question[پیش‌بینی پیش از دست‌کاری کنترل‌ها]
فرض کنید جدولی به ابعاد $2^n \times 2^n$ را در امتداد خطوط میانی افقی و عمودی به چهار ربع $2^{n-1} \times 2^{n-1}$ برش داده‌ایم و خانهٔ حذف‌شدهٔ تیره در ربع بالا–راست قرار دارد. یک کاشی L-شکل را کجا باید قرار داد تا در *هر* ربع دقیقاً یک خانه حذف یا پوشیده شده باشد؟
:::

---

## ۲. مشاهده

::::split{ratio="45:55" sticky="left"}
:::pane
سه مرتبهٔ جدول $n = 1, 2, 3$ را به‌ترتیب بپیمایید و ببینید خطوط میانی آبی و کاشی مرکزی سبز چگونه مقیاس می‌گیرند:

1. از :param[جدول $2 \times 2$ ($n = 1$)]{lab="tromino-lab" set="n=1"} آغاز کنید — توجه کنید که تک‌کاشی سبز هم‌اکنون سراسر صفحه را پیرامون خانهٔ تیره می‌پوشاند.
2. به :param[جدول $4 \times 4$ ($n = 2$)]{lab="tromino-lab" set="n=2"} بروید — ببینید چگونه کاشی سبز بر نقطهٔ مرکزی نشسته و یک خانهٔ گوشه‌ای از هر یک از سه ربع دست‌نخوردهٔ $2 \times 2$ را می‌پوشاند.
3. به :param[جدول $8 \times 8$ ($n = 3$)]{lab="tromino-lab" set="n=3"} بروید — توجه کنید که اکنون هر یک از چهار ربع $4 \times 4$ دقیقاً یک خانهٔ تیره یا سبز دارد و آمادهٔ تقسیم بازگشتی است.
:::

:::pane
```geogebra
id: "tromino-lab"
appName: geometry
width: 800
height: 480
language: en
showToolBar: false
showAlgebraInput: false
showResetIcon: true
showZoomButtons: true
preventFocus: true

commands:
  - "n = Slider(1, 3, 1)"
  - "SetValue(n, 2)"
  - "N = 2^n"
  - "m = N / 2"
  - "vGrid = Sequence(Segment((k, 0), (k, N)), k, 0, N)"
  - "hGrid = Sequence(Segment((0, k), (N, k)), k, 0, N)"
  - "SetColor(vGrid, \"#94a3b8\")"
  - "SetColor(hGrid, \"#94a3b8\")"
  - "midV = Segment((m, 0), (m, N))"
  - "midH = Segment((0, m), (N, m))"
  - "SetColor(midV, \"#2563eb\")"
  - "SetColor(midH, \"#2563eb\")"
  - "SetLineThickness(midV, 5)"
  - "SetLineThickness(midH, 5)"
  - "hole = Polygon((N - 1, N - 1), (N, N - 1), (N, N), (N - 1, N))"
  - "SetColor(hole, \"#1e293b\")"
  - "SetFilling(hole, 0.85)"
  - "centerTile = Polygon((m - 1, m - 1), (m + 1, m - 1), (m + 1, m), (m, m), (m, m + 1), (m - 1, m + 1))"
  - "SetColor(centerTile, \"#059669\")"
  - "SetFilling(centerTile, 0.45)"
  - "SetLineThickness(centerTile, 4)"
  - "ZoomIn(-1, -1, 9, 9)"

# --- LAB-ENHANCED-START ---
bounds: [-0.5, 8.5, -0.5, 8.5]
summary: 'نمایش استقرایی تقسیم صفحهٔ 2^n در 2^n به چهار ربع و جای‌گذاری کاشی L-شکل مرکزی'
watch: ["n"]
controls:
  - name: n
    type: slider
    label: 'توان اندازهٔ جدول ($n$)'
    min: 1
    max: 3
    step: 1
    default: 2
    ticks: [1, 2, 3]
    play: true
    playIntervalMs: 1100
readouts:
  - label: 'ابعاد شبکه'
    vars: ["n"]
    formula: '2^{{n:d}} \times 2^{{n:d}} = {2^n:d} \times {2^n:d}'
    accent: '#2563eb'
  - label: 'شمار کاشی‌های L-شکل'
    vars: ["n"]
    formula: '\frac{4^{{n:d}} - 1}{3} = {(4^n - 1)/3:d}'
    unit: 'کاشی'
    accent: '#059669'
presets:
  - id: base
    label: 'پایه $n=1$ ($2\times 2$)'
    set: { n: 1 }
    note: 'حالت پایهٔ استقرا: پس از حذف یک خانه، دقیقاً $1$ کاشی سبز سه خانهٔ باقی‌مانده را می‌پوشاند.'
  - id: step2
    label: 'گام $n=2$ ($4\times 4$)'
    set: { n: 2 }
    note: 'خطوط میانی جدول را به چهار زیرجدول $2\times 2$ می‌شکنند و کاشی مرکزی سه ربع سالم را سوراخ‌دار می‌کند.'
  - id: step3
    label: 'گام $n=3$ ($8\times 8$)'
    set: { n: 3 }
    note: 'هر یک از چهار ربع $4\times 4$ اکنون یک خانهٔ حذف‌شده یا پوشیده‌شده دارد و استقرا ادامه می‌یابد.'
# --- LAB-ENHANCED-END ---
caption: 'تقسیم به چهار ربع و قرار دادن کاشی L-شکل مرکزی در جدول مربعی $2^n \times 2^n$'
explain:
  - text: 'خانهٔ تیره نشانگر تک‌خانهٔ حذف‌شده در ربع بالا–راست است.'
    color: '#1e293b'
    style: square
    tag: 'حفره'
  - text: 'خطوط میانی آبی جدول $2^n \times 2^n$ را به چهار زیرجدول نیم‌اندازهٔ $2^{n-1} \times 2^{n-1}$ تقسیم می‌کنند.'
    color: '#2563eb'
    style: line
    tag: 'تقسیم'
  - text: 'کاشی L-شکل سبز مرکزی یک خانهٔ گوشه‌ای از هر یک از سه ربع سالم را می‌پوشاند تا فرض استقرا برای هر چهار ربع برقرار شود.'
    color: '#059669'
    style: square
    tag: 'کاشی مرکزی'
```
:::
::::

---

## ۳. تبیین

:::success[تبیین ریاضی]{foldable}
در هر مقیاس $n \ge 2$، نقطهٔ تلاقی مرکزی $(m, m)$ که چهار ربع در آن به هم می‌رسند، دقیقاً یک خانهٔ گوشه‌ای از هر ربع را لمس می‌کند. جهت‌دهی یک کاشی L-شکل در این تلاقی به‌گونه‌ای که از ربع دارای خانهٔ حذف‌شده دوری کند، هر چهار ربع را به جدول‌های مستقل $2^{n-1} \times 2^{n-1}$ تبدیل می‌سازد که هر یک یک خانه کم دارند. برای توجیه صوری استقرایی و شمارش کامل کاشی‌های جدول $8 \times 8$ به [[proof-tromino-tiling|برهان کاشی‌کاری با ترومینو]] بنگرید.
:::
