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
visual_engine: "microlab"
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
```microlab
id: tromino-lab
widget: tromino
width: 800
height: 480
posterState:
  n: 3
  depth: 3
pdfStates:
- label: '$2 \times 2$ ($n = 1$)'
  set:
    n: 1
    depth: 3
- label: '$4 \times 4$ ($n = 2$)'
  set:
    n: 2
    depth: 3
- label: '$8 \times 8$ ($n = 3$)'
  set:
    n: 3
    depth: 3
summary: نمایش کامل و بازگشتی کاشی‌کاری صفحهٔ 2^n در 2^n با ترومینوهای L-شکل در سه لایهٔ استقرا
watch:
- n
- depth
controls:
- name: n
  type: slider
  label: 'توان اندازهٔ جدول ($n$)'
  min: 1
  max: 3
  step: 1
  default: 2
  ticks:
  - 1
  - 2
  - 3
  play: true
  playIntervalMs: 1200
- name: depth
  type: segmented
  label: لایهٔ نمایش بازگشت
  default: 3
  visibleWhen: n >= 2
  options:
  - value: 1
    label: 'گام ۱: کاشی مرکزی'
  - value: 2
    label: 'گام ۲: زیرربع‌ها'
  - value: 3
    label: 'گام ۳: کاشی‌کاری کامل'
readouts:
- label: ابعاد شبکه
  vars:
  - n
  formula: '2^{n:d} \times 2^{n:d} = {2^n:d} \times {2^n:d}'
  accent: '#2563eb'
- label: کل کاشی‌های L-شکل
  vars:
  - n
  formula: '\frac{4^{n:d} - 1}{3} = {(4^n - 1)/3:d}'
  unit: کاشی
  accent: '#059669'
presets:
- id: base
  label: 'پایه $n=1$ ($2\times 2$)'
  set:
    n: 1
    depth: 1
  note: 'حالت پایه: تنها $1$ کاشی سبز سه خانهٔ باقی‌مانده را کامل می‌پوشاند.'
- id: step2
  label: 'گام $n=2$ ($4\times 4$)'
  set:
    n: 2
    depth: 3
  note: 'یک کاشی مرکزی (سبز) + چهار کاشی ربع‌ها (کهربایی) = $5$ کاشی بدون هم‌پوشانی.'
- id: step3-cut
  label: 'گام $n=3$ (فقط برش)'
  set:
    n: 3
    depth: 1
  note: 'کاشی مرکزی سبز سه ربع سالم را به زیرجدول‌های $4\times 4$ تک‌حفره تبدیل می‌کند.'
- id: step3
  label: 'گام $n=3$ (کامل $21$ کاشی)'
  set:
    n: 3
    depth: 3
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
  check: n == 3 && depth == 1
  success: 'عالی! اکنون هر چهار ربع $4\times 4$ دقیقاً یک خانهٔ حذف یا پوشیده‌شده دارند.'
- id: full-8x8
  title: تکمیل کاشی‌کاری ۲۱تایی
  prompt: 'با $n=3$ لایهٔ نمایش را روی «گام ۳: کاشی‌کاری کامل» قرار دهید تا هر ۶۳ خانه پوشیده شود.'
  check: n == 3 && depth == 3
  success: آفرین! تمام ۲۱ کاشی (۱ سبز + ۴ کهربایی + ۱۶ آبی/بنفش) بدون هم‌پوشانی چیده شدند.
caption: 'تقسیم بازگشتی جدول $2^n \times 2^n$ و کاشی‌کاری کامل آن با ترومینوهای L-شکل (لایهٔ ۱ سبز، لایهٔ ۲ کهربایی، برگ‌ها آبی و بنفش)'
explain:
- text: خانهٔ تیره نشانگر تک‌خانهٔ حذف‌شده در گوشهٔ بالا–راست است.
  color: '#0f172a'
  style: square
  tag: حفره
- text: کاشی مرکزی سبز یک خانه از هر سه ربع سالم را می‌پوشاند تا فرض استقرا برای هر ۴ ربع برقرار شود.
  color: '#059669'
  style: square
  tag: لایهٔ ۱
  set:
    n: 3
    depth: 1
- text: 'چهار کاشی کهربایی مراکز چهار زیرجدول $4\times 4$ (یا برگ‌های $4\times 4$) را پر می‌کنند.'
  color: '#d97706'
  style: square
  tag: لایهٔ ۲
  set:
    n: 3
    depth: 2
- text: 'شانزده کاشی برگ آبی و بنفش کاشی‌کاری $8\times 8$ را با مجموع $21$ ترومینو کامل می‌کنند.'
  color: '#2563eb'
  style: square
  tag: لایهٔ ۳
  set:
    n: 3
    depth: 3
```
:::
::::

---

## ۳. تبیین

:::success[تبیین ریاضی]{foldable}
در هر مقیاس $n \ge 2$، نقطهٔ تلاقی مرکزی $(m, m)$ که چهار ربع در آن به هم می‌رسند، دقیقاً یک خانهٔ گوشه‌ای از هر ربع را لمس می‌کند. جهت‌دهی یک کاشی L-شکل در این تلاقی به‌گونه‌ای که از ربع دارای خانهٔ حذف‌شده دوری کند، هر چهار ربع را به جدول‌های مستقل $2^{n-1} \times 2^{n-1}$ تبدیل می‌سازد که هر یک یک خانه کم دارند. برای توجیه صوری استقرایی و شمارش کامل کاشی‌های جدول $8 \times 8$ به [[proof-tromino-tiling|برهان کاشی‌کاری با ترومینو]] بنگرید.
:::
