---
uid: MK-T7TMD9
kind: visual_lab
subtype: geogebra_2d
slug: open-cover-and-bisection-visual-lab
status: canonical
schema_version: 2.0.0
lang: fa
translation_role: translation
translation_status: synced
source_lang: en
source_hash: "sha256:2bb5cf7962f1"
translators:
  - process:ai-translator/2.0
title_fa: آزمایشگاه بصری پوشش باز و دو نیم کردن کانتور–هاینه–بورل
title_en: Open Cover & Bisection Visual Lab (Heine-Borel and Finite Subcovers)
aliases:
  - آزمایشگاه بصری هاینه بورل
  - آزمایشگاه پوشش باز و دو نیم کردن
slogan_fa: مشاهدهٔ تفاوت پوشش باز بدون زیرپوشش متناهی روی $(0, 1)$ با مکانیسم دو نیم کردن پی‌درپی روی بازهٔ فشردهٔ $[0, 1]$
slogan_en: Interactive comparison between an infinite cover of (0, 1) without finite subcover and successive bisection on compact [0, 1]
msc_primary: '54D30'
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
ggb_play_button: true
sources:
  - rudin-pma-3e#Sec2.31-2.41:p36-40
authors:
  - human:arsalan-dalvand
created: '2026-12-04T16:30:00Z'
updated: '2026-12-04T16:30:00Z'
rel_visualizes:
  - open-covers-and-compact-sets
  - theorem-k-cells-are-compact
  - theorem-heine-borel
rel_requires:
  - open-covers-and-compact-sets
  - theorem-k-cells-are-compact
tags:
  - آزمایشگاه_بصری
  - جئوجبرا
  - فشردگی
  - هاینه_بورل
---

:::abstract[هدف آزمایشگاه و چرخهٔ پیش‌بینی–مشاهده–توضیح]
چرا هر پوشش باز از بازهٔ $[0, 1]$ دارای زیرپوشش متناهی است ([[theorem-k-cells-are-compact]] و [[theorem-heine-borel]])، در حالی که پوشش $\mathcal{U} = \{(1/n, 1) : n \ge 2\}$ برای $(0, 1)$ زیرپوشش متناهی ندارد؟ در این آزمایشگاه دو پدیده هم‌زمان مقایسه می‌شوند: فرار نقطه‌ها به سمت شکاف $0$ در $(0, 1)$ و به دام افتادن بازه‌های تودرتوی دو نیم‌شده در $[0, 1]$.
:::

---

## ۱. پیش‌بینی (Predict)

:::question[پیش از تغییر دادن لغزنده‌ها پاسخ دهید]
اگر از پوشش $G_n = (1/n, 1)$ برای $(0, 1)$ تنها $N$ بازهٔ اول $G_2, \dots, G_N$ را نگه داریم، کدام بخش از $(0, 1)$ بدون پوشش باقی می‌ماند؟ چرا چنین فراری به سمت $0$ روی $[0, 1]$ ممکن نیست؟
:::

---

## ۲. مشاهده (Observe)

::::split{ratio="45:55" sticky="left"}
:::pane
اندیس پوشش $N$ و عمق دو نیم کردن $k$ را گام‌به‌گام تغییر دهید:

1. با :param[زیرپوشش متناهی N = 3]{lab="open-cover-lab" set="N=3"} آغاز کنید — بازهٔ $(1/3, 1)$ بخش $(0, 1/3]$ را جا می‌گذارد.
2. مقدار را به :param[N = 10]{lab="open-cover-lab" set="N=10"} و سپس :param[N = 25]{lab="open-cover-lab" set="N=25"} ببرید — با وجود نزدیک شدن به $0$، نقطهٔ $P = 1/(2N) \in (0, 1)$ همیشه بیرون از اجتماع متناهی باقی می‌ماند.
3. اکنون در ردیف پایین (`k = 0..4`) از :param[گام دو نیم کردن k = 1]{lab="open-cover-lab" set="k=1"} تا :param[گام k = 4]{lab="open-cover-lab" set="k=4"} پیش بروید: اگر $[0, 1]$ زیرپوشش متناهی نداشت، دست‌کم یک نیمه به طول $2^{-k}$ بی‌زیرپوشش می‌ماند و نقطهٔ اشتراک تودرتوی $p \in [0, 1]$ در یکی از مجموعه‌های باز $G_{\alpha_0}$ به شعاع $r$ می‌افتد و کل بازهٔ $[a_k, b_k]$ را با $2^{-k} < r$ درون خود می‌بلعد.
:::

:::pane
```geogebra
id: "open-cover-lab"
appName: geometry
width: 800
height: 440
language: en
showToolBar: false
showAlgebraInput: false
showResetIcon: true
showZoomButtons: true
preventFocus: true

commands:
  - "N = Slider(2, 25, 1)"
  - "SetValue(N, 3)"
  - "k = Slider(0, 4, 1)"
  - "SetValue(k, 2)"
  - "Target = Segment((0, 2.5), (1, 2.5))"
  - "Covered = Segment((1/N, 2.0), (1, 2.0))"
  - "Escaped = Segment((0, 1.6), (1/N, 1.6))"
  - "P = (1/(2*N), 2.5)"
  - "Box0 = Segment((0, 0.8), (1, 0.8))"
  - "a = If(k == 0, 0, If(k == 1, 0, If(k == 2, 0.25, If(k == 3, 0.25, 0.3125))))"
  - "b = a + 2^(-k)"
  - "NestedBox = Segment((a, 0.3), (b, 0.3))"
  - "SetColor(Target, \"#475569\")"
  - "SetColor(Covered, \"#059669\")"
  - "SetColor(Escaped, \"#dc2626\")"
  - "SetColor(P, \"#dc2626\")"
  - "SetColor(Box0, \"#1e293b\")"
  - "SetColor(NestedBox, \"#2563eb\")"
  - "SetLineThickness(Target, 6)"
  - "SetLineThickness(Covered, 8)"
  - "SetLineThickness(Escaped, 6)"
  - "SetLineThickness(Box0, 6)"
  - "SetLineThickness(NestedBox, 9)"
  - "ZoomIn(-0.08, -0.2, 1.08, 3.0)"

caption: 'بالا: اجتماع متناهی (1/N, 1) همیشه شکاف قرمز (0, 1/N] را رها می‌کند. پایین: بازهٔ دو نیم‌شدهٔ [a, b] سرانجام درون یک مجموعهٔ باز جای می‌گیرد.'
explain:
  - 'پارهخط سبز (بالا): اجتماع G2..GN که بازهٔ (1/N, 1) را می‌پوشاند، اما بخش قرمز (0, 1/N] بی‌سرپوش می‌ماند.'
  - 'نقطهٔ قرمز P = 1/(2N) همیشه در (0, 1) بیرون از هر زیرپوشش متناهی است.'
  - 'پارهخط آبی (پایین): بازهٔ تودرتو با طول 2^(-k) با کوچک شدن k ناگزیر درون یک مجموعهٔ باز دربرگیرندهٔ نقطهٔ اشتراک قرار می‌گیرد.'
```
:::
::::

---

## ۳. توضیح ریاضی (Explain)

:::success[تحلیل ریاضی آزمایشگاه]{foldable}
در مجموعهٔ باز $(0, 1)$ نقطهٔ مرزی $0$ حضور ندارد؛ بنابراین اشتراک بازه‌های باقی‌مانده $\bigcap_{N=2}^\infty (0, 1/N] = \emptyset$ است و هیچ نقطهٔ دامی درون $(0, 1)$ ساخته نمی‌شود. اما روی بازهٔ بسته و کراندار $[0, 1]$ بنابر قضیهٔ [[nested-intervals-and-k-cells]] اشتراک بازه‌های دو نیم‌شده ناتهی و برابر $\{p\} \subset [0, 1]$ است؛ ازآنجاکه $p$ درون یک مجموعهٔ باز $G_{\alpha_0} \supseteq (p - r, p + r)$ قرار دارد، با انتخاب $2^{-k} < r$ کل $I_k$ درون یک مجموعهٔ پوشش جای می‌گیرد که با فرض نبود زیرپوشش متناهی در [[proof-k-cells-are-compact]] در تناقض است.
:::
