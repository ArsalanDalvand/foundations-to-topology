---
uid: MK-YBAM4G
kind: visual_lab
subtype: geogebra_2d
slug: cantor-set-ternary-visual-lab
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:786476b433af"
translators:
  - "process:ai-translator/2.0"
title_fa: "آزمایشگاه بصری مجموعهٔ کانتور و نمایش مبنای سه"
title_en: "Cantor Set Ternary Visual Lab"
aliases:
  - "آزمایشگاه مجموعهٔ کانتور"
slogan_fa: "نمایش تعاملی مراحل حذف ثلث میانی و ارتباط نقطه‌های باقی‌مانده با نمایش سه‌تایی بدون رقم یک"
slogan_en: "Interactive visualization of middle-thirds removal and base-3 representations without digit 1"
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
  - rudin-pma-3e#Sec2.44:p41-42
  - abbott-ua-2e#Sec3.1:p81-83
authors:
  - human:arsalan-dalvand
created: '2026-12-03T23:03:31Z'
updated: '2026-12-03T23:03:31Z'
rel_visualizes:
  - cantor-set-construction-and-properties
rel_requires:
  - cantor-set-construction-and-properties
tags:
  - مجموعه_کانتور
  - بسط_سه‌تایی
  - آزمایشگاه_بصری
  - جئوجبرا
---

:::abstract[هدف آزمایشگاه و چرخهٔ پیش‌بینی–مشاهده–تبیین]
این آزمایشگاه تعاملی جئوجبرا مراحل تودرتوی $E_0, E_1, E_2, E_3, E_4$ از [[cantor-set-construction-and-properties|ساختار و خواص مجموعهٔ کانتور]] (رودین ۲.۴۴، صص ۴۱–۴۲) را به‌تصویر می‌کشد. با جابه‌جا کردن لغزندهٔ مرحله می‌بینید که شمار بازه‌ها دو برابر می‌شود ($2^n$) در حالی که طول هر بازه به یک‌سوم کاهش می‌یابد ($3^{-n}$)، به‌گونه‌ای که طول کل باقی‌ماندهٔ $(2/3)^n$ به صفر میل می‌کند اما همهٔ نقطه‌های پایانی حفظ می‌شوند.
:::

---

## ۱. پیش‌بینی

:::question[پیش‌بینی پیش از کار با کنترل‌ها]
در مرحلهٔ $E_4$، چند بازهٔ بستهٔ مجزا باقی می‌ماند، طول هر بازه چقدر است، و چه کسری از بازهٔ آغازین $[0, 1]$ هنوز پوشانده شده است؟ آیا با افزایش $n$، نقطهٔ $x = 1/3$ هرگز حذف می‌شود؟
:::

---

## ۲. مشاهده

::::split{ratio="45:55" sticky="left"}
:::pane
پنج مرحلهٔ $E_0$ تا $E_4$ را گام‌به‌گام بپیمایید و شمار بازه‌ها ($2^n$)، طول هر بازه ($3^{-n}$) و طول کل ($(2/3)^n$) را پیگیری کنید:

1. از :param[مرحلهٔ n = 0 (E0 = [0, 1])]{lab="cantor-lab" set="n=0"} آغاز کنید — $1$ بازه به طول $1$ (طول کل $1$).
2. به :param[مرحلهٔ n = 1 (E1)]{lab="cantor-lab" set="n=1"} بروید — حذف $(1/3, 2/3)$ تعداد $2$ بازه به طول $1/3$ باقی می‌گذارد (طول کل $2/3$).
3. به :param[مرحلهٔ n = 2 (E2)]{lab="cantor-lab" set="n=2"} بروید — $4$ بازه به طول $1/9$ (طول کل $4/9$).
4. به :param[مرحلهٔ n = 3 (E3)]{lab="cantor-lab" set="n=3"} بروید — $8$ بازه به طول $1/27$ (طول کل $8/27$).
5. به :param[مرحلهٔ n = 4 (E4)]{lab="cantor-lab" set="n=4"} بروید — $16$ بازه به طول $1/81$ (طول کل $16/81 \approx 0.1975$). توجه کنید که $E_n$ همانند دو نسخهٔ مقیاس‌شده از $E_{n-1}$ درون $[0, 1/3]$ و $[2/3, 1]$ است.
:::

:::pane
```geogebra
id: "cantor-lab"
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
  - "n = Slider(0, 4, 1)"
  - "SetValue(n, 2)"
  - "L0 = {0}"
  - "L1 = {0, 2/3}"
  - "L2 = {0, 2/9, 6/9, 8/9}"
  - "L3 = {0, 2/27, 6/27, 8/27, 18/27, 20/27, 24/27, 26/27}"
  - "L4 = {0, 2/81, 6/81, 8/81, 18/81, 20/81, 24/81, 26/81, 54/81, 56/81, 60/81, 62/81, 72/81, 74/81, 78/81, 80/81}"
  - "E0 = Sequence(Segment((Element(L0, k), 4), (Element(L0, k) + 1, 4)), k, 1, 1)"
  - "E1 = Sequence(Segment((Element(L1, k), 3), (Element(L1, k) + 1/3, 3)), k, 1, 2)"
  - "E2 = Sequence(Segment((Element(L2, k), 2), (Element(L2, k) + 1/9, 2)), k, 1, 4)"
  - "E3 = Sequence(Segment((Element(L3, k), 1), (Element(L3, k) + 1/27, 1)), k, 1, 8)"
  - "E4 = Sequence(Segment((Element(L4, k), 0), (Element(L4, k) + 1/81, 0)), k, 1, 16)"
  - "SetColor(E0, \"#1e293b\")"
  - "SetColor(E1, \"#2563eb\")"
  - "SetColor(E2, \"#0284c7\")"
  - "SetColor(E3, \"#059669\")"
  - "SetColor(E4, \"#7c3aed\")"
  - "SetLineThickness(E0, 7)"
  - "SetLineThickness(E1, 7)"
  - "SetLineThickness(E2, 7)"
  - "SetLineThickness(E3, 7)"
  - "SetLineThickness(E4, 7)"
  - "SetConditionToShowObject(E1, n >= 1)"
  - "SetConditionToShowObject(E2, n >= 2)"
  - "SetConditionToShowObject(E3, n >= 3)"
  - "SetConditionToShowObject(E4, n >= 4)"
  - "ZoomIn(-0.08, -0.6, 1.08, 4.6)"

caption: 'مراحل تودرتوی E0 تا E4 در ساخت ثلث میانی مجموعهٔ کانتور با چیدمان عمودی'
explain:
  - 'هر ردیف y = 4 - k بازه‌های بستهٔ 2^k گانهٔ مرحلهٔ Ek را هر یک به طول 3^(-k) نمایش می‌دهد.'
  - 'هر نقطهٔ پایانیِ چپ در Lk دارای بسط در مبنای سه تنها با ارقام 0 و 2 است.'
  - 'هر نقطهٔ پایانی که در مرحلهٔ k ساخته می‌شود در همهٔ مراحل بعدی به‌صورت عمودی باقی می‌ماند و وارد اشتراک P می‌شود.'
```
:::
::::

---

## ۳. تبیین

:::success[تبیین ریاضی]{foldable}
در مرحلهٔ $n$-ام، مجموعهٔ باقی‌ماندهٔ $E_n$ از $2^n$ بازهٔ بسته به طول $3^{-n}$ تشکیل شده است؛ پس طول کل آن $(2/3)^n \to 0$ است و هیچ قطعهٔ بازی به طول بزرگ‌تر از $3^{-n}$ درون $E_n$ جای نمی‌گیرد. با این همه، هر نقطهٔ پایانیِ $E_n$ بر مرز یک ثلث میانیِ بازِ حذف‌شده قرار دارد و در هیچ مرحلهٔ بعدی پاک نمی‌شود؛ این نقطه‌های پایانی در اطراف هر نقطهٔ $P = \bigcap_{n=1}^\infty E_n$ انباشته می‌شوند و $P$ را فشرده، کامل و ناشمارا می‌سازند ([[cantor-set-construction-and-properties|ساختار و خواص مجموعهٔ کانتور]]).
:::
