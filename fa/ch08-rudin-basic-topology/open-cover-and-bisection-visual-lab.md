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
source_hash: "sha256:3481e03f188c"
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
  - alcock-think-analysis#Sec2.9:p24-27
  - silvia-companion-1999#Thm3.3.50:p106-109
authors:
  - human:arsalan-dalvand
created: '2026-12-04T16:30:00Z'
updated: '2026-12-06T11:00:00Z'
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
چرا هر پوشش باز از بازهٔ $[0, 1]$ زیرپوشش متناهی دارد ([[theorem-k-cells-are-compact]] و [[theorem-heine-borel]])، اما پوشش $\mathcal{U} = \{(1/n, 1) : n \ge 2\}$ برای $(0, 1)$ زیرپوشش متناهی ندارد؟ در این آزمایشگاه دو سازوکار کنار هم مقایسه می‌شوند: فرار نقطه‌ها به سوی شکاف $0$ در $(0, 1)$ و به دام افتادن بازه‌های تودرتوی دو نیم‌شده در $[0, 1]$.
:::

**به زبان ساده:** روی $(0, 1)$، بازه‌های پوشش می‌توانند تا ابد به سوی سرِ غایب $0$ پیش بروند و برای هر برش متناهی $N$ نقطه‌هایی را بیرون بگذارند. روی $[0, 1]$، بستن دو سر بازه این راه فرار را می‌بندد و دو نیم کردن پی‌درپی نقطه‌ای مشترک را درون یک تک‌مجموعهٔ باز گیر می‌اندازد.:sidenote[الکوک (بخش ۲.۹، صص ۲۴ تا ۲۷) هشدار می‌دهد که هر تصویر تنها یک N یا k متناهی را نشان می‌دهد؛ همیشه بپرسید برای هر برش متناهی دلخواه چه رخ می‌دهد.]

---

## ۱. پیش‌بینی (Predict)

:::question[پیش از تغییر دادن لغزنده‌ها پاسخ دهید]
پوشش باز $G_n = (1/n, 1)$ ($n = 2, 3, \dots$) را روی $(0, 1)$ در نظر بگیرید. اگر تنها $N$ بازهٔ نخست $G_2, \dots, G_N$ را نگه داریم، کدام بخش از $(0, 1)$ بدون پوشش می‌ماند؟ چرا چنین فراری به سوی $0$ روی $[0, 1]$ ناممکن است؟
:::

---

## ۲. مشاهده (Observe)

::::split{ratio="45:55" sticky="left"}
:::pane
اندیس پوشش $N$ و عمق دو نیم کردن $k$ را با کنترل‌های زیر گام‌به‌گام تغییر دهید:

1. با :param[زیرپوشش $N = 3$]{lab="open-cover-lab" set="N=3"} آغاز کنید — اجتماع $(1/3, 1)$ بخش $(0, 1/3]$ را کاملاً جا می‌گذارد.
2. مقدار را به :param[$N = 10$]{lab="open-cover-lab" set="N=10"} و :param[$N = 25$]{lab="open-cover-lab" set="N=25"} ببرید. بازهٔ سبز پوشیده‌شده به $0$ نزدیک می‌شود، اما نقطهٔ $P = 1/(2N) \in (0, 1)$ بیرون از هر زیرخانوادهٔ متناهی باقی می‌ماند.:sidenote[چون عدد صفر درون قطعهٔ باز نیست، هیچ مجموعهٔ پوشش مجبور نیست آن را در بر بگیرد و دنباله را متوقف کند.]
3. اکنون در ردیف پایین (`k = 0..4`) از :param[دوتکهٔ $k = 1$]{lab="open-cover-lab" set="k=1"} تا :param[دوتکهٔ $k = 4$]{lab="open-cover-lab" set="k=4"} پیش بروید. اگر $[0, 1]$ زیرپوشش متناهی نداشت، در هر گام یک نیمهٔ $[a_k, b_k]$ به طول $2^{-k}$ ناپوشیدنی می‌ماند. نقطهٔ مشترک $p \in [0, 1]$ درون یک مجموعهٔ باز $G_{\alpha_0}$ به شعاع $r$ می‌افتد و با $2^{-k} < r$ کل $[a_k, b_k]$ را در بر می‌گیرد.
:::

:::pane
```geogebra
id: "open-cover-lab"
appName: geometry
width: 800
height: 480
language: en
showToolBar: false
showAlgebraInput: false
showResetIcon: false
showZoomButtons: true
preventFocus: true
posterState: { N: 4, k: 4 }

commands:
  - "N = Slider(2, 30, 1)"
  - "SetValue(N, 3)"
  - "SetVisibleInView(N, 1, false)"
  - "k = Slider(0, 4, 1)"
  - "SetValue(k, 2)"
  - "SetVisibleInView(k, 1, false)"
  - "ShowAxes(false)"
  - "ShowGrid(false)"
  - "divLine = Segment((-0.12, 1.30), (1.10, 1.30))"
  - "SetColor(divLine, \"#cbd5e1\")"
  - "SetLineStyle(divLine, 1)"
  - "SetLineThickness(divLine, 2)"
  - "ShowLabel(divLine, false)"
  - "lblTop = Text(\"(0, 1): \\; \\mathcal{U} = \\{(1/n, 1) : n \\ge 2\\}\", (-0.11, 2.94), false, true)"
  - "SetColor(lblTop, \"#1e293b\")"
  - "escZone = Polygon((0, 1.54), (1/N, 1.54), (1/N, 2.58), (0, 2.58))"
  - "SetColor(escZone, \"#ef4444\")"
  - "SetFilling(escZone, 0.13)"
  - "SetLineThickness(escZone, 1)"
  - "ShowLabel(escZone, false)"
  - "covZone = Polygon((1/N, 1.92), (1, 1.92), (1, 2.18), (1/N, 2.18))"
  - "SetColor(covZone, \"#059669\")"
  - "SetFilling(covZone, 0.14)"
  - "SetLineThickness(covZone, 1)"
  - "ShowLabel(covZone, false)"
  - "Target = Segment((0, 2.48), (1, 2.48))"
  - "SetColor(Target, \"#475569\")"
  - "SetLineThickness(Target, 5)"
  - "ShowLabel(Target, false)"
  - "OpenL = (0, 2.48)"
  - "OpenR = (1, 2.48)"
  - "SetColor(OpenL, \"#475569\")"
  - "SetColor(OpenR, \"#475569\")"
  - "SetPointStyle(OpenL, 2)"
  - "SetPointStyle(OpenR, 2)"
  - "SetPointSize(OpenL, 6)"
  - "SetPointSize(OpenR, 6)"
  - "ShowLabel(OpenL, false)"
  - "ShowLabel(OpenR, false)"
  - "Covered = Segment((1/N, 2.05), (1, 2.05))"
  - "SetColor(Covered, \"#059669\")"
  - "SetLineThickness(Covered, 8)"
  - "ShowLabel(Covered, false)"
  - "CovL = (1/N, 2.05)"
  - "CovR = (1, 2.05)"
  - "SetColor(CovL, \"#059669\")"
  - "SetColor(CovR, \"#059669\")"
  - "SetPointStyle(CovL, 2)"
  - "SetPointStyle(CovR, 2)"
  - "SetPointSize(CovL, 6)"
  - "SetPointSize(CovR, 6)"
  - "ShowLabel(CovL, false)"
  - "ShowLabel(CovR, false)"
  - "Escaped = Segment((0, 1.66), (1/N, 1.66))"
  - "SetColor(Escaped, \"#dc2626\")"
  - "SetLineThickness(Escaped, 7)"
  - "ShowLabel(Escaped, false)"
  - "P = (1/(2*N), 2.48)"
  - "SetColor(P, \"#dc2626\")"
  - "SetPointSize(P, 7)"
  - "ShowLabel(P, false)"
  - "pDrop = Segment(P, (1/(2*N), 1.66))"
  - "SetColor(pDrop, \"#dc2626\")"
  - "SetLineStyle(pDrop, 1)"
  - "SetLineThickness(pDrop, 2)"
  - "ShowLabel(pDrop, false)"
  - "lblP = Text(\"P = 1/(2N)\", (1/(2*N) + 0.03, 2.74), false, true)"
  - "lblCov = Text(\"\\bigcup_{n=2}^{N} (1/n, 1) = (1/N, 1)\", (0.45, 2.28), false, true)"
  - "lblEsc = Text(\"\\text{gap } (0, 1/N]\", (Min(0.45, 1/N + 0.04), 1.56), false, true)"
  - "SetColor(lblP, \"#b91c1c\")"
  - "SetColor(lblCov, \"#047857\")"
  - "SetColor(lblEsc, \"#b91c1c\")"
  - "lblBot = Text(\"[0, 1]: \\; I_0 \\supset I_1 \\supset \\dots \\supset I_k\", (-0.11, 1.07), false, true)"
  - "SetColor(lblBot, \"#1e293b\")"
  - "trapBand = Polygon((0.2533, -0.04), (0.4133, -0.04), (0.4133, 0.86), (0.2533, 0.86))"
  - "SetColor(trapBand, \"#7c3aed\")"
  - "SetFilling(trapBand, 0.14)"
  - "SetLineThickness(trapBand, 1)"
  - "ShowLabel(trapBand, false)"
  - "lblTrap = Text(\"G_{\\alpha_0} \\ni p\", (0.435, 0.90), false, true)"
  - "SetColor(lblTrap, \"#6d28d9\")"
  - "Box0 = Segment((0, 0.72), (1, 0.72))"
  - "SetColor(Box0, \"#1e293b\")"
  - "SetLineThickness(Box0, 6)"
  - "ShowLabel(Box0, false)"
  - "CloseL = (0, 0.72)"
  - "CloseR = (1, 0.72)"
  - "SetColor(CloseL, \"#1e293b\")"
  - "SetColor(CloseR, \"#1e293b\")"
  - "SetPointSize(CloseL, 6)"
  - "SetPointSize(CloseR, 6)"
  - "ShowLabel(CloseL, false)"
  - "ShowLabel(CloseR, false)"
  - "LimitP = (1/3, 0.72)"
  - "SetColor(LimitP, \"#7c3aed\")"
  - "SetPointSize(LimitP, 6)"
  - "ShowLabel(LimitP, false)"
  - "I1 = Segment((0, 0.54), (0.5, 0.54))"
  - "I2 = Segment((0.25, 0.37), (0.5, 0.37))"
  - "I3 = Segment((0.25, 0.20), (0.375, 0.20))"
  - "I4 = Segment((0.3125, 0.03), (0.375, 0.03))"
  - "SetColor(I1, \"#93c5fd\")"
  - "SetColor(I2, \"#93c5fd\")"
  - "SetColor(I3, \"#93c5fd\")"
  - "SetColor(I4, \"#93c5fd\")"
  - "SetLineThickness(I1, 5)"
  - "SetLineThickness(I2, 5)"
  - "SetLineThickness(I3, 5)"
  - "SetLineThickness(I4, 5)"
  - "ShowLabel(I1, false)"
  - "ShowLabel(I2, false)"
  - "ShowLabel(I3, false)"
  - "ShowLabel(I4, false)"
  - "SetConditionToShowObject(I1, k >= 1)"
  - "SetConditionToShowObject(I2, k >= 2)"
  - "SetConditionToShowObject(I3, k >= 3)"
  - "SetConditionToShowObject(I4, k >= 4)"
  - "a = If(k == 0, 0, If(k == 1, 0, If(k == 2, 0.25, If(k == 3, 0.25, 0.3125))))"
  - "b = a + 2^(-k)"
  - "yAct = If(k == 0, 0.72, If(k == 1, 0.54, If(k == 2, 0.37, If(k == 3, 0.20, 0.03))))"
  - "NestedBox = Segment((a, yAct), (b, yAct))"
  - "SetColor(NestedBox, \"#2563eb\")"
  - "SetLineThickness(NestedBox, 9)"
  - "ShowLabel(NestedBox, false)"
  - "lblI0 = Text(\"I_0\", (-0.085, 0.69), false, true)"
  - "lblI1 = Text(\"I_1\", (-0.085, 0.51), false, true)"
  - "lblI2 = Text(\"I_2\", (-0.085, 0.34), false, true)"
  - "lblI3 = Text(\"I_3\", (-0.085, 0.17), false, true)"
  - "lblI4 = Text(\"I_4\", (-0.085, 0.00), false, true)"
  - "SetColor(lblI1, \"#1d4ed8\")"
  - "SetColor(lblI2, \"#1d4ed8\")"
  - "SetColor(lblI3, \"#1d4ed8\")"
  - "SetColor(lblI4, \"#1d4ed8\")"
  - "SetConditionToShowObject(lblI1, k >= 1)"
  - "SetConditionToShowObject(lblI2, k >= 2)"
  - "SetConditionToShowObject(lblI3, k >= 3)"
  - "SetConditionToShowObject(lblI4, k >= 4)"
  - "ruler = Segment((0, -0.18), (1, -0.18))"
  - "SetColor(ruler, \"#475569\")"
  - "SetLineThickness(ruler, 2)"
  - "ShowLabel(ruler, false)"
  - "rTicks = Sequence(Segment((j/4, -0.24), (j/4, -0.12)), j, 0, 4)"
  - "SetColor(rTicks, \"#475569\")"
  - "ShowLabel(rTicks, false)"
  - "rt0 = Text(\"0\", (-0.015, -0.46), false, true)"
  - "rt1 = Text(\"1/4\", (0.222, -0.46), false, true)"
  - "rt2 = Text(\"1/2\", (0.472, -0.46), false, true)"
  - "rt3 = Text(\"3/4\", (0.722, -0.46), false, true)"
  - "rt4 = Text(\"1\", (0.985, -0.46), false, true)"

# --- LAB-ENHANCED-START ---
bounds: [-0.16, 1.14, -0.72, 3.26]
summary: 'مقایسهٔ دوپنلی پوشش باز بدون زیرپوشش متناهی روی (0, 1) با دوتکه‌سازی تودرتوی فشرده روی [0, 1]'
watch: ["N", "k"]
controls:
  - name: N
    type: slider
    label: 'اندازهٔ زیرپوشش متناهی $N$'
    min: 2
    max: 30
    step: 1
    default: 4
  - name: k
    type: slider
    label: 'عمق دوتکه‌کردن $k$'
    min: 0
    max: 4
    step: 1
    default: 2
    ticks: [0, 1, 2, 3, 4]
    play: true
    playIntervalMs: 1000
readouts:
  - label: 'نقطهٔ جامانده در $(0, 1)$'
    vars: ["N"]
    formula: 'P = \frac{1}{{2*N:d}} \approx {1/(2*N):.3f} \notin (\frac{1}{{N:d}}, 1)'
    accent: '#dc2626'
  - label: 'طول بازهٔ تودرتوی $I_k$'
    vars: ["k"]
    formula: '2^{-{k:d}} = \frac{1}{{2^k:d}} \approx {2^(-k):.4f}'
    accent: '#2563eb'
  - label: 'دام افتادن در $G_{\alpha_0}$'
    vars: ["k"]
    cases:
      - { when: 'k < 4', text: 'هنوز بزرگ‌تر از شعاع همسایگی $p$' }
      - { when: 'k >= 4', text: '$I_k \subset G_{\alpha_0}$ — تناقض حاصل شد! ✓' }
presets:
  - id: small-cover
    label: 'زیرپوشش $N=3$'
    set: { N: 3, k: 2 }
    note: 'شکاف قرمز $(0, 1/3]$ بیرون می‌ماند و نقطهٔ $P=1/6$ پوشش ندارد.'
  - id: large-cover
    label: 'افزایش به $N=25$'
    set: { N: 25, k: 2 }
    note: 'حتی با $25$ مجموعه هم $P=1/50$ جا می‌ماند!'
  - id: deep-bisection
    label: 'دوتکهٔ $k=4$ (به دام افتادن)'
    set: { N: 10, k: 4 }
    note: 'بازهٔ $I_4 = [0.3125, 0.375]$ به‌طور کامل درون نوار بنفش $G_{\alpha_0}$ می‌افتد!'
poe:
  prompt: 'با افزایش $N$ از $3$ به $25$ در پوشش $\{(1/n, 1)\}$، آیا نقطهٔ جاماندهٔ $P=1/(2N)$ از بین می‌رود؟'
  type: choice
  expected: 'no'
  options:
    - { value: 'yes', label: 'بله، بالاخره کل $(0,1)$ پوشیده می‌شود' }
    - { value: 'no', label: 'خیر، همواره $0 < 1/(2N) < 1/N$ جامانده است' }
  revealNote: 'برای هر $N$ متناهی، بخش $(0, 1/N]$ بیرون از اجتماع متناهی می‌ماند.'
missions:
  - id: escape-n20
    title: 'آزمون شکاف غیرقابل‌پرشدن'
    prompt: 'مقدار $N$ را به دست‌کم $20$ برسانید تا ببینید شکاف قرمز کوچک می‌شود ولی ناپدید نمی‌شود.'
    check: "N >= 20"
    success: 'درست! ناپدید نشدن این شکاف دلیل نافشرده‌بودن $(0, 1)$ است.'
  - id: shrink-box
    title: 'به دام انداختن $I_4$ درون $G_{\alpha_0}$'
    prompt: 'عمق دوتکه‌کردن $k$ را به $4$ برسانید تا بازهٔ آبی کاملاً درون نوار بنفش قرار گیرد.'
    check: "k == 4"
    success: 'عالی! در هاینه–بورل دقیقاً همین کوچک‌شدن طول، وجود زیرپوشش تک‌عضوی را می‌سازد.'
# --- LAB-ENHANCED-END ---
caption: 'بالا: اجتماع متناهی $(1/N, 1)$ همیشه شکاف قرمز $(0, 1/N]$ و نقطهٔ $P=1/(2N)$ را رها می‌کند. پایین: بازهٔ تودرتوی $I_k$ درون همسایگی بنفش $G_{\alpha_0} \ni p$ به دام می‌افتد.'
explain:
  - text: 'پاره‌خط سبز (بالا): اجتماع متناهی $(1/N, 1)$ که بخش قرمز $(0, 1/N]$ را بی‌سرپوش می‌گذارد.'
    color: '#059669'
    style: line
    tag: 'پوشش متناهی'
  - text: 'نقطهٔ قرمز $P = 1/(2N)$ همواره درون $(0, 1)$ و بیرون از هر زیرپوشش متناهی است.'
    color: '#dc2626'
    style: dot
    tag: 'شاهد فرار'
  - text: 'بازه‌های آبی تودرتوی $I_0 \supset I_1 \supset \dots \supset I_k$ با طول $2^{-k}$ روی $[0, 1]$.'
    color: '#2563eb'
    style: line
    tag: 'دوتکه‌سازی'
  - text: 'نوار بنفش $G_{\alpha_0}$ همسایگی بازی است که نقطهٔ مشترک $p = 1/3$ و سرانجام کل $I_4$ را در بر می‌گیرد.'
    color: '#7c3aed'
    style: square
    tag: 'دام فشردگی'
    set: { N: 10, k: 4 }
```
:::
::::

---

## ۳. توضیح ریاضی (Explain)

:::success[تحلیل ریاضی آزمایشگاه]{foldable}
در مجموعهٔ باز $(0, 1)$ نقطهٔ مرزی $0$ حضور ندارد؛ به همین دلیل اشتراک بازه‌های باقی‌مانده برابر $\bigcap_{N=2}^\infty (0, 1/N] = \emptyset$ است و هیچ نقطهٔ دامی درون $(0, 1)$ ساخته نمی‌شود.

اما روی بازهٔ بسته و کران‌دار $[0, 1]$، بنابر [[nested-intervals-and-k-cells|قضیهٔ بازه‌های تودرتو]] اشتراک بازه‌های دو نیم‌شده برابر $\{p\} \subset [0, 1]$ است. نقطهٔ $p$ درون یک مجموعهٔ باز $G_{\alpha_0} \supseteq (p - r, p + r)$ قرار دارد. پس انتخاب $2^{-k} < r$ کل $I_k$ را در $G_{\alpha_0}$ جا می‌دهد و با فرض نبود زیرپوشش متناهی در [[proof-k-cells-are-compact|برهان فشردگی حجره‌ها]] تناقض می‌دهد.:sidenote[دقت کنید که غیبت نقطهٔ صفر در ردیف بالا دقیقاً همان شکست قضیهٔ ۲.۳۸ هنگام بسته نبودن بازه‌هاست.]
:::

:::tip[جمع‌بندی ۳۰ ثانیه‌ای]
هر زیرخانوادهٔ متناهی از $\{(1/n, 1)\}$ بازهٔ $(0, 1/N]$ را بیرون می‌گذارد زیرا $0$ در $(0, 1)$ نیست. بستن بازه به $[0, 1]$ نقطه‌های مرزی را نگه می‌دارد؛ در نتیجه دو نیم کردن پی‌درپی یک نقطهٔ مشترک را در یک مجموعهٔ باز به دام می‌اندازد و فرض پوشش نامتناهیِ بی‌زیرپوشش را نقض می‌کند.
:::
