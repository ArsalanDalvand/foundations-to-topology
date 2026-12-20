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
equalAxes: true
showToolBar: false
showAlgebraInput: false
showResetIcon: false
showZoomButtons: false
preventFocus: true
posterState: { n: 3, depth: 3 }

commands:
  - "n = Slider(1, 3, 1)"
  - "SetValue(n, 2)"
  - "SetVisibleInView(n, 1, false)"
  - "depth = Slider(1, 3, 1)"
  - "SetValue(depth, 3)"
  - "SetVisibleInView(depth, 1, false)"
  - "ShowAxes(false)"
  - "ShowGrid(false)"
  - "N = 2^n"
  - "u = 8 / N"
  - "t3a = {Polygon((0, 0), (2, 0), (2, 1), (1, 1), (1, 2), (0, 2)), Polygon((0, 2), (1, 2), (1, 3), (2, 3), (2, 4), (0, 4)), Polygon((4, 0), (6, 0), (6, 1), (5, 1), (5, 2), (4, 2)), Polygon((4, 2), (6, 2), (6, 4), (5, 4), (5, 3), (4, 3)), Polygon((0, 4), (2, 4), (2, 5), (1, 5), (1, 6), (0, 6)), Polygon((0, 6), (1, 6), (1, 7), (2, 7), (2, 8), (0, 8)), Polygon((4, 4), (6, 4), (6, 5), (5, 5), (5, 6), (4, 6)), Polygon((4, 6), (5, 6), (5, 7), (6, 7), (6, 8), (4, 8))}"
  - "t3b = {Polygon((2, 0), (4, 0), (4, 2), (3, 2), (3, 1), (2, 1)), Polygon((2, 2), (4, 2), (4, 3), (3, 3), (3, 4), (2, 4)), Polygon((6, 0), (8, 0), (8, 2), (7, 2), (7, 1), (6, 1)), Polygon((7, 2), (8, 2), (8, 4), (6, 4), (6, 3), (7, 3)), Polygon((2, 4), (3, 4), (3, 5), (4, 5), (4, 6), (2, 6)), Polygon((3, 6), (4, 6), (4, 8), (2, 8), (2, 7), (3, 7)), Polygon((6, 4), (8, 4), (8, 6), (7, 6), (7, 5), (6, 5)), Polygon((6, 6), (8, 6), (8, 7), (7, 7), (7, 8), (6, 8))}"
  - "SetColor(t3a, \"#2563eb\")"
  - "SetFilling(t3a, 0.30)"
  - "SetLineThickness(t3a, 3)"
  - "ShowLabel(t3a, false)"
  - "SetColor(t3b, \"#7c3aed\")"
  - "SetFilling(t3b, 0.28)"
  - "SetLineThickness(t3b, 3)"
  - "ShowLabel(t3b, false)"
  - "SetConditionToShowObject(t3a, n == 3 && depth >= 3)"
  - "SetConditionToShowObject(t3b, n == 3 && depth >= 3)"
  - "t2_n2 = {Polygon((0, 0), (4, 0), (4, 2), (2, 2), (2, 4), (0, 4)), Polygon((4, 0), (8, 0), (8, 4), (6, 4), (6, 2), (4, 2)), Polygon((0, 4), (2, 4), (2, 6), (4, 6), (4, 8), (0, 8)), Polygon((4, 4), (8, 4), (8, 6), (6, 6), (6, 8), (4, 8))}"
  - "t2_n3 = {Polygon((1, 1), (3, 1), (3, 2), (2, 2), (2, 3), (1, 3)), Polygon((5, 1), (7, 1), (7, 3), (6, 3), (6, 2), (5, 2)), Polygon((1, 5), (2, 5), (2, 6), (3, 6), (3, 7), (1, 7)), Polygon((5, 5), (7, 5), (7, 6), (6, 6), (6, 7), (5, 7))}"
  - "SetColor(t2_n2, \"#d97706\")"
  - "SetFilling(t2_n2, 0.42)"
  - "SetLineThickness(t2_n2, 3)"
  - "ShowLabel(t2_n2, false)"
  - "SetColor(t2_n3, \"#d97706\")"
  - "SetFilling(t2_n3, 0.46)"
  - "SetLineThickness(t2_n3, 3)"
  - "ShowLabel(t2_n3, false)"
  - "SetConditionToShowObject(t2_n2, n == 2 && depth >= 2)"
  - "SetConditionToShowObject(t2_n3, n == 3 && depth >= 2)"
  - "centerTile = Polygon((4 - u, 4 - u), (4 + u, 4 - u), (4 + u, 4), (4, 4), (4, 4 + u), (4 - u, 4 + u))"
  - "SetColor(centerTile, \"#059669\")"
  - "SetFilling(centerTile, 0.56)"
  - "SetLineThickness(centerTile, 4)"
  - "ShowLabel(centerTile, false)"
  - "vGrid = Sequence(Segment((k * u, 0), (k * u, 8)), k, 0, N)"
  - "hGrid = Sequence(Segment((0, k * u), (8, k * u)), k, 0, N)"
  - "SetColor(vGrid, \"#cbd5e1\")"
  - "SetColor(hGrid, \"#cbd5e1\")"
  - "SetLineThickness(vGrid, 2)"
  - "SetLineThickness(hGrid, 2)"
  - "ShowLabel(vGrid, false)"
  - "ShowLabel(hGrid, false)"
  - "boardBorder = Polygon((0, 0), (8, 0), (8, 8), (0, 8))"
  - "SetColor(boardBorder, \"#334155\")"
  - "SetFilling(boardBorder, 0)"
  - "SetLineThickness(boardBorder, 4)"
  - "ShowLabel(boardBorder, false)"
  - "subV1 = Segment((2, 0), (2, 8))"
  - "subV2 = Segment((6, 0), (6, 8))"
  - "subH1 = Segment((0, 2), (8, 2))"
  - "subH2 = Segment((0, 6), (8, 6))"
  - "SetColor(subV1, \"#60a5fa\")"
  - "SetColor(subV2, \"#60a5fa\")"
  - "SetColor(subH1, \"#60a5fa\")"
  - "SetColor(subH2, \"#60a5fa\")"
  - "SetLineStyle(subV1, 1)"
  - "SetLineStyle(subV2, 1)"
  - "SetLineStyle(subH1, 1)"
  - "SetLineStyle(subH2, 1)"
  - "ShowLabel(subV1, false)"
  - "ShowLabel(subV2, false)"
  - "ShowLabel(subH1, false)"
  - "ShowLabel(subH2, false)"
  - "SetConditionToShowObject(subV1, n == 3 && depth >= 2)"
  - "SetConditionToShowObject(subV2, n == 3 && depth >= 2)"
  - "SetConditionToShowObject(subH1, n == 3 && depth >= 2)"
  - "SetConditionToShowObject(subH2, n == 3 && depth >= 2)"
  - "midV = Segment((4, 0), (4, 8))"
  - "midH = Segment((0, 4), (8, 4))"
  - "SetColor(midV, \"#1d4ed8\")"
  - "SetColor(midH, \"#1d4ed8\")"
  - "SetLineThickness(midV, 5)"
  - "SetLineThickness(midH, 5)"
  - "ShowLabel(midV, false)"
  - "ShowLabel(midH, false)"
  - "SetConditionToShowObject(midV, n >= 2)"
  - "SetConditionToShowObject(midH, n >= 2)"
  - "hole = Polygon((8 - u, 8 - u), (8, 8 - u), (8, 8), (8 - u, 8))"
  - "SetColor(hole, \"#0f172a\")"
  - "SetFilling(hole, 0.90)"
  - "SetLineThickness(hole, 3)"
  - "ShowLabel(hole, false)"

# --- LAB-ENHANCED-START ---
bounds: [-0.45, 8.45, -0.45, 8.45]
summary: 'نمایش کامل و بازگشتی کاشی‌کاری صفحهٔ 2^n در 2^n با ترومینوهای L-شکل در سه لایهٔ استقرا'
watch: ["n", "depth"]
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
    playIntervalMs: 1200
  - name: depth
    type: segmented
    label: 'لایهٔ نمایش بازگشت'
    default: 3
    visibleWhen: "n >= 2"
    options:
      - { value: 1, label: 'گام ۱: کاشی مرکزی' }
      - { value: 2, label: 'گام ۲: زیرربع‌ها' }
      - { value: 3, label: 'گام ۳: کاشی‌کاری کامل' }
readouts:
  - label: 'ابعاد شبکه'
    vars: ["n"]
    formula: '2^{n:d} \times 2^{n:d} = {2^n:d} \times {2^n:d}'
    accent: '#2563eb'
  - label: 'کل کاشی‌های L-شکل'
    vars: ["n"]
    formula: '\frac{4^{n:d} - 1}{3} = {(4^n - 1)/3:d}'
    unit: 'کاشی'
    accent: '#059669'
presets:
  - id: base
    label: 'پایه $n=1$ ($2\times 2$)'
    set: { n: 1, depth: 1 }
    note: 'حالت پایه: تنها $1$ کاشی سبز سه خانهٔ باقی‌مانده را کامل می‌پوشاند.'
  - id: step2
    label: 'گام $n=2$ ($4\times 4$)'
    set: { n: 2, depth: 3 }
    note: 'یک کاشی مرکزی (سبز) + چهار کاشی ربع‌ها (کهربایی) = $5$ کاشی بدون هم‌پوشانی.'
  - id: step3-cut
    label: 'گام $n=3$ (فقط برش)'
    set: { n: 3, depth: 1 }
    note: 'کاشی مرکزی سبز سه ربع سالم را به زیرجدول‌های $4\times 4$ تک‌حفره تبدیل می‌کند.'
  - id: step3
    label: 'گام $n=3$ (کامل $21$ کاشی)'
    set: { n: 3, depth: 3 }
    note: 'همهٔ $63$ خانهٔ غیرحفره با $1+4+16=21$ ترومینوی L-شکل کاملاً پوشانده شده‌اند!'
poe:
  prompt: 'برای کاشی‌کاری کامل یک جدول $8 \times 8$ با یک خانهٔ حذف‌شده، دقیقاً چند کاشی L-شکل لازم است؟'
  type: number
  expected: 21
  tolerance: 0
  revealNote: 'تعداد خانه‌های باقی‌مانده $64 - 1 = 63$ است؛ تقسیم بر $3$ می‌شود $21$ کاشی ($1 + 4 + 16 = 21$).'
missions:
  - id: inductive-cut
    title: 'مشاهدهٔ کاهش استقرایی روی $8\times 8$'
    prompt: 'مقدار $n=3$ و لایهٔ بازگشت را روی «گام ۱: کاشی مرکزی» بگذارید.'
    check: "n == 3 && depth == 1"
    success: 'عالی! اکنون هر چهار ربع $4\times 4$ دقیقاً یک خانهٔ حذف یا پوشیده‌شده دارند.'
  - id: full-8x8
    title: 'تکمیل کاشی‌کاری ۲۱تایی'
    prompt: 'با $n=3$ لایهٔ نمایش را روی «گام ۳: کاشی‌کاری کامل» قرار دهید تا هر ۶۳ خانه پوشیده شود.'
    check: "n == 3 && depth == 3"
    success: 'آفرین! تمام ۲۱ کاشی (۱ سبز + ۴ کهربایی + ۱۶ آبی/بنفش) بدون هم‌پوشانی چیده شدند.'
# --- LAB-ENHANCED-END ---
caption: 'تقسیم بازگشتی جدول $2^n \times 2^n$ و کاشی‌کاری کامل آن با ترومینوهای L-شکل (لایهٔ ۱ سبز، لایهٔ ۲ کهربایی، برگ‌ها آبی و بنفش)'
explain:
  - text: 'خانهٔ تیره نشانگر تک‌خانهٔ حذف‌شده در گوشهٔ بالا–راست است.'
    color: '#0f172a'
    style: square
    tag: 'حفره'
  - text: 'کاشی مرکزی سبز یک خانه از هر سه ربع سالم را می‌پوشاند تا فرض استقرا برای هر ۴ ربع برقرار شود.'
    color: '#059669'
    style: square
    tag: 'لایهٔ ۱'
    set: { n: 3, depth: 1 }
  - text: 'چهار کاشی کهربایی مراکز چهار زیرجدول $4\times 4$ (یا برگ‌های $4\times 4$) را پر می‌کنند.'
    color: '#d97706'
    style: square
    tag: 'لایهٔ ۲'
    set: { n: 3, depth: 2 }
  - text: 'شانزده کاشی برگ آبی و بنفش کاشی‌کاری $8\times 8$ را با مجموع $21$ ترومینو کامل می‌کنند.'
    color: '#2563eb'
    style: square
    tag: 'لایهٔ ۳'
    set: { n: 3, depth: 3 }
```
:::
::::

---

## ۳. تبیین

:::success[تبیین ریاضی]{foldable}
در هر مقیاس $n \ge 2$، نقطهٔ تلاقی مرکزی $(m, m)$ که چهار ربع در آن به هم می‌رسند، دقیقاً یک خانهٔ گوشه‌ای از هر ربع را لمس می‌کند. جهت‌دهی یک کاشی L-شکل در این تلاقی به‌گونه‌ای که از ربع دارای خانهٔ حذف‌شده دوری کند، هر چهار ربع را به جدول‌های مستقل $2^{n-1} \times 2^{n-1}$ تبدیل می‌سازد که هر یک یک خانه کم دارند. برای توجیه صوری استقرایی و شمارش کامل کاشی‌های جدول $8 \times 8$ به [[proof-tromino-tiling|برهان کاشی‌کاری با ترومینو]] بنگرید.
:::
