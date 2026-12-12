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

# --- LAB-ENHANCED-START ---
bounds: [-0.15, 1.15, -0.5, 1.4]
summary: 'مقایسهٔ پوشش باز بدون زیرپوشش متناهی روی (0, 1) با تودرتوسازی دوتکه روی [0, 1]'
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
    label: 'دوتکهٔ $k=4$'
    set: { N: 10, k: 4 }
    note: 'قطر بازه به $2^{-4}=1/16$ کاهش یافته و در یک مجموعهٔ باز جای می‌گیرد.'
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
    title: 'کوچک‌سازی بازهٔ تودرتو'
    prompt: 'عمق دوتکه‌کردن $k$ را به $4$ برسانید تا طول بازه به $2^{-4} = 0.0625$ برسد.'
    check: "k == 4"
    success: 'عالی! در هاینه–بورل دقیقاً همین کوچک‌شدن طول، وجود زیرپوشش تک‌عضوی را می‌سازد.'
# --- LAB-ENHANCED-END ---
caption: 'بالا: اجتماع متناهی $(1/N, 1)$ همیشه شکاف قرمز $(0, 1/N]$ را رها می‌کند. پایین: بازهٔ دو نیم‌شدهٔ $[a, b]$ سرانجام درون یک مجموعهٔ باز جای می‌گیرد.'
explain:
  - text: 'پاره‌خط سبز (بالا): اجتماع $G_2 \cup \dots \cup G_N$ که بازهٔ $(1/N, 1)$ را می‌پوشاند، اما بخش $(0, 1/N]$ بی‌سرپوش می‌ماند.'
    color: '#059669'
    style: line
    tag: 'بالا'
  - text: 'نقطهٔ قرمز $P = 1/(2N)$ همواره درون $(0, 1)$ و بیرون از هر زیرپوشش متناهی می‌ماند.'
    color: '#dc2626'
    style: dot
    tag: 'شاهد'
  - text: 'پاره‌خط آبی (پایین): بازهٔ تودرتو با طول $2^{-k}$ با بزرگ شدن $k$ ناگزیر درون یک مجموعهٔ باز دربرگیرندهٔ نقطهٔ اشتراک قرار می‌گیرد.'
    color: '#2563eb'
    style: line
    tag: 'پایین'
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
