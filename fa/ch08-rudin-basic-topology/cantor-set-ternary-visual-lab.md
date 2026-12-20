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
source_hash: "sha256:f7df323a4f54"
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
  - cummings-real-analysis#AppB.1:p327-328
  - steen-seebach-topology#Ex29:p57-58
authors:
  - human:arsalan-dalvand
created: '2026-12-03T23:03:31Z'
updated: '2026-12-06T10:45:00Z'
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
این آزمایشگاه تعاملی جئوجبرا مراحل تودرتوی $E_0, E_1, E_2, E_3, E_4$ از [[cantor-set-construction-and-properties|ساختار و خواص مجموعهٔ کانتور]] (رودین ۲.۴۴، صص ۴۱–۴۲) را نمایش می‌دهد. با جابه‌جا کردن لغزندهٔ مرحله می‌بینید شمار بازه‌ها دو برابر می‌شود ($2^n$) و طول هر بازه به یک‌سوم کاهش می‌یابد ($3^{-n}$). بدین ترتیب طول کل باقی‌ماندهٔ $(2/3)^n$ به صفر نزدیک می‌شود، اما همهٔ نقطه‌های پایانی دست‌نخورده می‌مانند.
:::

**به زبان ساده:** با هر گام از لغزندهٔ $n$، هر پارهٔ بسته به دو ثلث کناری می‌شکند و با افزایش $n$، غبار خودمتشابه کانتور آشکار می‌شود.:sidenote[دقت کنید هر نقطهٔ پایانیِ چپ در ردیف $y = 4 - k$ به‌طور عمودی در همهٔ ردیف‌های پایین‌تر نیز تکرار می‌شود و نشان می‌دهد نقطه‌های پایانی هرگز حذف نمی‌شوند.]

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

1. از :param[مرحلهٔ $n = 0$ ($E_0 = [0, 1]$)]{lab="cantor-lab" set="n=0"} آغاز کنید — $1$ بازه به طول $1$ (طول کل $1$).
2. به :param[مرحلهٔ $n = 1$ ($E_1$)]{lab="cantor-lab" set="n=1"} بروید — حذف $(1/3, 2/3)$ تعداد $2$ بازه به طول $1/3$ باقی می‌گذارد (طول کل $2/3$).
3. به :param[مرحلهٔ $n = 2$ ($E_2$)]{lab="cantor-lab" set="n=2"} بروید — $4$ بازه به طول $1/9$ (طول کل $4/9$).
4. به :param[مرحلهٔ $n = 3$ ($E_3$)]{lab="cantor-lab" set="n=3"} بروید — $8$ بازه به طول $1/27$ (طول کل $8/27$).
5. به :param[مرحلهٔ $n = 4$ ($E_4$)]{lab="cantor-lab" set="n=4"} بروید — $16$ بازه به طول $1/81$ (طول کل $16/81 \approx 0.1975$). توجه کنید که $E_n$ از دو نسخهٔ مقیاس‌شدهٔ $E_{n-1}$ درون $[0, 1/3]$ و $[2/3, 1]$ ساخته می‌شود.:sidenote[همین خودمتشابهی نشان می‌دهد چرا نقطهٔ $1/3 = 0.0222\ldots_3$ در انتهای راست نسخهٔ چپ می‌ماند، در حالی که $2/3 = 0.2000\ldots_3$ نقطهٔ آغاز نسخهٔ راست است.]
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
showResetIcon: false
showZoomButtons: false
preventFocus: true
posterState: { n: 4 }

commands:
  - "n = Slider(0, 4, 1)"
  - "SetValue(n, 2)"
  - "SetVisibleInView(n, 1, false)"
  - "ShowAxes(false)"
  - "ShowGrid(false)"
  - "remMid = Polygon((1/3, -0.32), (2/3, -0.32), (2/3, 3.65), (1/3, 3.65))"
  - "SetColor(remMid, \"#ef4444\")"
  - "SetFilling(remMid, 0.08)"
  - "SetLineThickness(remMid, 1)"
  - "ShowLabel(remMid, false)"
  - "SetConditionToShowObject(remMid, n >= 1)"
  - "g0 = Segment((0, -0.45), (0, 4.15))"
  - "g1 = Segment((1/3, -0.45), (1/3, 4.15))"
  - "g2 = Segment((2/3, -0.45), (2/3, 4.15))"
  - "g3 = Segment((1, -0.45), (1, 4.15))"
  - "SetColor(g0, \"#cbd5e1\")"
  - "SetColor(g1, \"#cbd5e1\")"
  - "SetColor(g2, \"#cbd5e1\")"
  - "SetColor(g3, \"#cbd5e1\")"
  - "SetLineStyle(g0, 1)"
  - "SetLineStyle(g1, 1)"
  - "SetLineStyle(g2, 1)"
  - "SetLineStyle(g3, 1)"
  - "ShowLabel(g0, false)"
  - "ShowLabel(g1, false)"
  - "ShowLabel(g2, false)"
  - "ShowLabel(g3, false)"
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
  - "SetLineThickness(E0, 8)"
  - "SetLineThickness(E1, 8)"
  - "SetLineThickness(E2, 8)"
  - "SetLineThickness(E3, 8)"
  - "SetLineThickness(E4, 8)"
  - "ShowLabel(E0, false)"
  - "ShowLabel(E1, false)"
  - "ShowLabel(E2, false)"
  - "ShowLabel(E3, false)"
  - "ShowLabel(E4, false)"
  - "SetConditionToShowObject(E1, n >= 1)"
  - "SetConditionToShowObject(E2, n >= 2)"
  - "SetConditionToShowObject(E3, n >= 3)"
  - "SetConditionToShowObject(E4, n >= 4)"
  - "tE0 = Text(\"E_0\", (-0.11, 4.10), false, true)"
  - "tE1 = Text(\"E_1\", (-0.11, 3.10), false, true)"
  - "tE2 = Text(\"E_2\", (-0.11, 2.10), false, true)"
  - "tE3 = Text(\"E_3\", (-0.11, 1.10), false, true)"
  - "tE4 = Text(\"E_4\", (-0.11, 0.10), false, true)"
  - "tL0 = Text(\"1\", (1.04, 4.10), false, true)"
  - "tL1 = Text(\"\\frac{2}{3}\", (1.04, 3.22), false, true)"
  - "tL2 = Text(\"\\frac{4}{9}\", (1.04, 2.22), false, true)"
  - "tL3 = Text(\"\\frac{8}{27}\", (1.04, 1.22), false, true)"
  - "tL4 = Text(\"\\frac{16}{81}\", (1.04, 0.22), false, true)"
  - "tRem = Text(\"\\small (1/3,\\, 2/3)\", (0.405, 3.45), false, true)"
  - "SetColor(tRem, \"#b91c1c\")"
  - "SetConditionToShowObject(tE1, n >= 1)"
  - "SetConditionToShowObject(tE2, n >= 2)"
  - "SetConditionToShowObject(tE3, n >= 3)"
  - "SetConditionToShowObject(tE4, n >= 4)"
  - "SetConditionToShowObject(tL1, n >= 1)"
  - "SetConditionToShowObject(tL2, n >= 2)"
  - "SetConditionToShowObject(tL3, n >= 3)"
  - "SetConditionToShowObject(tL4, n >= 4)"
  - "SetConditionToShowObject(tRem, n >= 1)"
  - "ruler = Segment((0, -0.46), (1, -0.46))"
  - "SetColor(ruler, \"#475569\")"
  - "SetLineThickness(ruler, 3)"
  - "ShowLabel(ruler, false)"
  - "rTicks = Sequence(Segment((k/9, -0.53), (k/9, -0.39)), k, 0, 9)"
  - "SetColor(rTicks, \"#475569\")"
  - "ShowLabel(rTicks, false)"
  - "rl0 = Text(\"\\small 0\", (-0.015, -0.62), false, true)"
  - "rl1 = Text(\"\\small 1/9\", (0.078, -0.62), false, true)"
  - "rl2 = Text(\"\\small 2/9\", (0.188, -0.62), false, true)"
  - "rl3 = Text(\"\\small 1/3\", (0.302, -0.62), false, true)"
  - "rl6 = Text(\"\\small 2/3\", (0.635, -0.62), false, true)"
  - "rl7 = Text(\"\\small 7/9\", (0.745, -0.62), false, true)"
  - "rl8 = Text(\"\\small 8/9\", (0.855, -0.62), false, true)"
  - "rl9 = Text(\"\\small 1\", (0.985, -0.62), false, true)"

# --- LAB-ENHANCED-START ---
bounds: [-0.16, 1.15, -1.05, 4.55]
summary: 'نمایش تعاملی مراحل E0 تا E4 ساخت ثلث میانی مجموعهٔ کانتور با خط‌کش سه‌تایی و ستون طول کل'
watch: ["n"]
controls:
  - name: n
    type: slider
    label: 'مرحلهٔ حذف ($n$)'
    min: 0
    max: 4
    step: 1
    default: 2
    ticks: [0, 1, 2, 3, 4]
    play: true
    playIntervalMs: 950
readouts:
  - label: 'شمار بازه‌ها'
    vars: ["n"]
    formula: '2^{n:d} = {2^n:d}'
    unit: 'بازه'
    accent: '#2563eb'
  - label: 'طول هر بازه'
    vars: ["n"]
    formula: '3^{-{n:d}} = \frac{1}{{3^n:d}}'
    accent: '#059669'
  - label: 'طول کل باقی‌مانده'
    vars: ["n"]
    formula: '\left(\frac{2}{3}\right)^{n:d} \approx {(2/3)^n:.4f}'
    accent: '#7c3aed'
presets:
  - id: step-0
    label: 'شروع $n=0$'
    set: { n: 0 }
    note: 'مرحلهٔ آغازین $E_0 = [0, 1]$: یک بازهٔ یکپارچه به طول $1$.'
  - id: step-1
    label: 'گام $n=1$'
    set: { n: 1 }
    note: 'حذف ثلث میانی $(1/3, 2/3)$ دو بازهٔ بسته به طول $1/3$ می‌سازد.'
  - id: step-2
    label: 'گام $n=2$'
    set: { n: 2 }
    note: 'چهار بازهٔ به طول $1/9$ باقی می‌ماند و طول کل به $4/9$ کاهش می‌یابد.'
  - id: step-3
    label: 'گام $n=3$'
    set: { n: 3 }
    note: 'هشت بازهٔ به طول $1/27$ و طول کل $8/27 \approx 0.2963$.'
  - id: step-4
    label: 'گام $n=4$'
    set: { n: 4 }
    note: 'شانزده بازهٔ به طول $1/81$ و طول کل $16/81 \approx 0.1975$.'
poe:
  prompt: 'در پایان مرحلهٔ $E_4$، دقیقاً چند بازهٔ بستهٔ مجزا در مجموعهٔ کانتور باقی می‌ماند؟'
  type: number
  expected: 16
  tolerance: 0
  revealNote: 'در هر مرحله شمار بازه‌ها دو برابر می‌شود؛ پس در $E_4$ دقیقاً $2^4 = 16$ بازه به طول $1/81$ باقی می‌ماند.'
missions:
  - id: stage-1
    title: 'نخستین حذف ثلث میانی'
    prompt: 'لغزنده را روی $n = 1$ قرار دهید تا حذف $(1/3, 2/3)$ و حفظ نقاط مرزی آشکار شود.'
    check: "n == 1"
    success: 'درست! نقاط $1/3$ و $2/3$ دست‌نخورده روی خط‌های راهنما باقی می‌مانند.'
  - id: stage-4
    title: 'رسیدن به غبار $E_4$'
    prompt: 'مراحل حذف را تا $n = 4$ پیش ببرید تا ۱۶ بازهٔ به طول $1/81$ نمایان شوند.'
    check: "n == 4"
    success: 'عالی! طول کل به $16/81 \approx 0.1975$ کاهش یافت، اما نقاط پایانی همه زنده‌اند.'
# --- LAB-ENHANCED-END ---
caption: 'مراحل تودرتوی $E_0$ تا $E_4$ در ساخت ثلث میانی مجموعهٔ کانتور با خط‌کش مبنای سه و ستون طول کل'
explain:
  - text: 'هر ردیف افقی $E_k$ شامل $2^k$ بازهٔ بسته به طول $3^{-k}$ است؛ مقدار سمت راست طول کل $(2/3)^k$ را نشان می‌دهد.'
    color: '#1e293b'
    style: line
    tag: 'ردیف $E_k$'
    set: { n: 2 }
  - text: 'باند قرمز شفاف نخستین ثلث بازِ حذف‌شده $(1/3, 2/3)$ را نشان می‌دهد که هرگز به مجموعه بازنمی‌گردد.'
    color: '#ef4444'
    style: square
    tag: 'بخش حذف‌شده'
    set: { n: 1 }
  - text: 'خط‌چین‌های عمودی نشان می‌دهند نقاط پایانی $0, 1/3, 2/3, 1$ در تمام مراحل بعدی باقی می‌مانند.'
    color: '#059669'
    style: dashed
    tag: 'نقاط مرزی'
    set: { n: 4 }
```
:::
::::

---

## ۳. تبیین

:::success[تبیین ریاضی]{foldable}
در مرحلهٔ $n$-ام، مجموعهٔ باقی‌ماندهٔ $E_n$ از $2^n$ بازهٔ بسته به طول $3^{-n}$ تشکیل شده است. طول کل آن $(2/3)^n \to 0$ است و هیچ قطعهٔ بازی به طول بزرگ‌تر از $3^{-n}$ درون $E_n$ جای نمی‌گیرد. با این همه، هر نقطهٔ پایانیِ $E_n$ بر مرز یک ثلث میانیِ بازِ حذف‌شده قرار دارد و در هیچ مرحلهٔ بعدی پاک نمی‌شود. این نقطه‌های پایانی در اطراف هر نقطهٔ $P = \bigcap_{n=1}^\infty E_n$ انباشته می‌شوند و $P$ را فشرده، کامل و ناشمارا می‌سازند ([[cantor-set-construction-and-properties|ساختار و خواص مجموعهٔ کانتور]]).
:::
