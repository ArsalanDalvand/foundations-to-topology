---
uid: MK-V0X4BS
kind: visual_lab
subtype: geogebra_2d
slug: supremum-and-nth-root-visual-lab
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:7009f0aa5757"
translators:
  - "process:ai-translator/2.0"
title_fa: آزمایشگاه بصری سوپریمم و وجود ریشهٔ nام
title_en: Supremum and nth-Root Binomial Margin Visual Lab
aliases:
  - آزمایشگاه اپسیلونی سوپریمم
  - آزمایشگاه بصری ریشه nام
slogan_fa: نمایش هندسی مشخصهٔ اپسیلونی سوپریمم روی $\{2 - 1/n\}$ و حاشیهٔ دوجمله‌ای $y + h$ در برهان قضیهٔ ۱.۲۱ رودین
slogan_en: Geometric visualization of the epsilon-characterization of sup E and the binomial nudge y + h in Rudin Theorem 1.21
msc_primary: '26A03'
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
  - rudin-pma-3e#Sec1.10,1.21:p4-11
  - silvia-companion-1999#Sec1.2-1.3.2:p15-32
  - tao-analysis1-2023#Sec5.5-5.6:p100-108
authors:
  - human:arsalan-dalvand
created: '2026-12-06T01:20:00Z'
updated: '2026-12-06T01:20:00Z'
rel_visualizes:
  - ordered-set-and-least-upper-bound-property
  - theorem-existence-of-nth-roots
  - proof-existence-of-nth-roots
rel_requires:
  - ordered-set-and-least-upper-bound-property
  - theorem-existence-of-nth-roots
tags:
  - سوپریمم
  - کوچک‌ترین_کران_بالا
  - ریشه_nام
  - تمامیت
  - آزمایشگاه_بصری
  - جئوجبرا
---

:::abstract[هدف آزمایشگاه و چرخهٔ پیش‌بینی، مشاهده و تبیین]
خاصیت کوچک‌ترین کران بالا ([[ordered-set-and-least-upper-bound-property|مجموعهٔ مرتب و خاصیت کوچک‌ترین کران بالا]]) چگونه یک مجموعهٔ کران‌دار از بالا را به عدد حقیقی دقیقی مانند $\sqrt{2}$ تبدیل می‌کند ([[theorem-existence-of-nth-roots|قضیهٔ وجود ریشهٔ nام]])؟ این آزمایشگاه دو نما را کنار هم می‌نهد: مشخصهٔ اپسیلونی $\sup E$ روی $E = \{2 - 1/m : m \in \mathbb{N}\}$، و گام دوجمله‌ای صریح $y + h$ از [[proof-existence-of-nth-roots|برهان وجود ریشهٔ nام]] که نشان می‌دهد $y^2 < 2$ همواره جایی برای پیش بردن $y$ درون $E$ باقی می‌گذارد.
:::

---

## ۱. پیش‌بینی

:::question[پیش از دست زدن به کنترل‌ها پیش‌بینی کنید]
1. برای $E = \{2 - 1/m : m \in \mathbb{N}\}$ با $\sup E = 2$، اگر رواداری را به $\varepsilon = 0.15$ کاهش دهید، $m$ دست‌کم چقدر باید باشد تا $2 - 1/m$ وارد پنجرهٔ $(2 - \varepsilon, 2)$ شود؟
2. برای $x = 2$ و $n = 2$، مقدار $y = 1.35$ (با $y^2 = 1.8225 < 2$) و گام صریح رودین $h = \frac{2 - y^2}{2(y + 1)}$ را در نظر بگیرید. پیش‌بینی کنید آیا $(y + h)^2$ از $2$ رد می‌شود یا همچنان اکیداً کمتر از $2$ می‌ماند؟
:::

---

## ۲. مشاهده

::::split{ratio="45:55" sticky="left"}
:::pane
با `mode` میان دو نما جابه‌جا شوید و `eps` (در حالت ۱) یا `y` (در حالت ۲) را تغییر دهید:

1. با :param[حالت ۱: $\sup E$ با $\varepsilon = 0.40$]{lab="supremum-nth-root-lab" set="mode=1,eps=0.4"} آغاز کنید — پنجرهٔ کهربایی $(2 - \varepsilon, 2)$ نقطهٔ شاهد سبز $2 - 1/m_0 \in E$ را اکیداً بالای $2 - \varepsilon$ شکار می‌کند.
2. پنجره را به :param[حالت ۱: $\varepsilon = 0.15$]{lab="supremum-nth-root-lab" set="mode=1,eps=0.15"} تنگ‌تر کنید — نقطهٔ شاهد به‌طور خودکار در امتداد $E$ به سوی $2$ پیش می‌رود و نشان می‌دهد هیچ $\gamma < 2$ نمی‌تواند کران بالا بماند.
3. به :param[حالت ۲: گام از $y = 1.00$]{lab="supremum-nth-root-lab" set="mode=2,y0=1.0"} بروید — روی منحنی $t \mapsto t^2$، پاره‌خط قرمز عمودی شکاف $(y^2, 2)$ و پاره‌خط سبز افقی گام $h = \frac{2 - y^2}{2(y + 1)}$ را نشان می‌دهد؛ نقطهٔ سبز $(y + h, (y + h)^2)$ اکیداً زیر خط هدف $2$ فرود می‌آید.
4. مقدار را به :param[حالت ۲: $y = 1.35$ (نزدیک $\sqrt{2}$)]{lab="supremum-nth-root-lab" set="mode=2,y0=1.35"} برسانید — گام $h$ متناسب با شکاف باقیماندهٔ $2 - y^2$ کوچک می‌شود، اما همچنان $(y + h)^2 < 2$ برقرار می‌ماند و فرض $y^2 < 2$ را برای $y = \sup E$ رد می‌کند.
:::

:::pane
```geogebra
id: "supremum-nth-root-lab"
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
  - "mode = Slider(1, 2, 1)"
  - "SetValue(mode, 1)"
  - "eps = Slider(0.05, 0.8, 0.05)"
  - "SetValue(eps, 0.4)"
  - "y0 = Slider(0.5, 1.4, 0.05)"
  - "SetValue(y0, 1.0)"
  - "ShowAxes(true)"
  - "ShowGrid(true)"
  - "ptsE = Sequence((2 - 1/k, 0), k, 1, 20)"
  - "SetColor(ptsE, \"#475569\")"
  - "SetPointSize(ptsE, 4)"
  - "SetConditionToShowObject(ptsE, mode == 1)"
  - "supPt = (2, 0)"
  - "SetColor(supPt, \"#2563eb\")"
  - "SetPointSize(supPt, 6)"
  - "SetConditionToShowObject(supPt, mode == 1)"
  - "winE = Segment((2 - eps, 0.15), (2, 0.15))"
  - "SetColor(winE, \"#d97706\")"
  - "SetLineThickness(winE, 7)"
  - "SetConditionToShowObject(winE, mode == 1)"
  - "thrLine = Segment((2 - eps, -0.15), (2 - eps, 1.2))"
  - "SetColor(thrLine, \"#d97706\")"
  - "SetLineStyle(thrLine, 1)"
  - "SetConditionToShowObject(thrLine, mode == 1)"
  - "W = (2 - 1 / (floor(1 / eps) + 1), 0)"
  - "SetColor(W, \"#059669\")"
  - "SetPointSize(W, 6)"
  - "SetConditionToShowObject(W, mode == 1)"
  - "curveF = Curve(t, t^2, t, 0, 1.65)"
  - "SetColor(curveF, \"#2563eb\")"
  - "SetLineThickness(curveF, 5)"
  - "SetConditionToShowObject(curveF, mode == 2)"
  - "targetLine = Segment((0, 2), (2.1, 2))"
  - "SetColor(targetLine, \"#dc2626\")"
  - "SetLineThickness(targetLine, 3)"
  - "SetLineStyle(targetLine, 1)"
  - "SetConditionToShowObject(targetLine, mode == 2)"
  - "h = (2 - y0^2) / (2 * (y0 + 1))"
  - "Py = (y0, y0^2)"
  - "SetColor(Py, \"#d97706\")"
  - "SetPointSize(Py, 6)"
  - "SetConditionToShowObject(Py, mode == 2)"
  - "Pstep = (y0 + h, (y0 + h)^2)"
  - "SetColor(Pstep, \"#059669\")"
  - "SetPointSize(Pstep, 6)"
  - "SetConditionToShowObject(Pstep, mode == 2)"
  - "Proot = (sqrt(2), 2)"
  - "SetColor(Proot, \"#7c3aed\")"
  - "SetPointSize(Proot, 5)"
  - "SetConditionToShowObject(Proot, mode == 2)"
  - "gapY = Segment((0, y0^2), (0, 2))"
  - "SetColor(gapY, \"#dc2626\")"
  - "SetLineThickness(gapY, 8)"
  - "SetConditionToShowObject(gapY, mode == 2)"
  - "stepX = Segment((y0, 0), (y0 + h, 0))"
  - "SetColor(stepX, \"#059669\")"
  - "SetLineThickness(stepX, 8)"
  - "SetConditionToShowObject(stepX, mode == 2)"
  - "drop1 = Segment((y0, 0), Py)"
  - "SetColor(drop1, \"#94a3b8\")"
  - "SetLineStyle(drop1, 1)"
  - "SetConditionToShowObject(drop1, mode == 2)"
  - "drop2 = Segment((y0 + h, 0), Pstep)"
  - "SetColor(drop2, \"#059669\")"
  - "SetLineStyle(drop2, 1)"
  - "SetConditionToShowObject(drop2, mode == 2)"
  - "ZoomIn(-0.25, -0.35, 2.35, 2.45)"

# --- LAB-ENHANCED-START ---
bounds: [-0.25, 2.35, -0.35, 2.45]
summary: 'نمایش تعاملی مشخصهٔ اپسیلونی سوپریمم روی {2 - 1/m} و گام دوجمله‌ای y + h در قضیهٔ ۱.۲۱ رودین'
watch: ["mode", "eps", "y0"]
controls:
  - name: mode
    type: segmented
    label: 'نمای آزمایشگاه'
    default: 1
    options:
      - { value: 1, label: '۱: سوپریمم $E$' }
      - { value: 2, label: '۲: گام $y + h$ رودین' }
  - name: eps
    type: slider
    label: 'رواداری $\varepsilon$'
    min: 0.05
    max: 0.8
    step: 0.05
    default: 0.4
    visibleWhen: "mode == 1"
  - name: y0
    type: slider
    label: 'مقدار $y < \sqrt{2}$'
    min: 0.5
    max: 1.4
    step: 0.05
    default: 1.0
    visibleWhen: "mode == 2"
readouts:
  - label: 'رواداری'
    vars: ["eps"]
    visibleWhen: "mode == 1"
    formula: '\varepsilon = {eps:.2f}'
    accent: '#d97706'
  - label: 'شاهد اپسیلونی $m_0$'
    vars: ["eps"]
    visibleWhen: "mode == 1"
    formula: 'm_0 = {floor(1/eps)+1:d} \implies 2 - \frac{1}{m_0} = {2 - 1/(floor(1/eps)+1):.3f}'
    accent: '#059669'
  - label: 'مقدار کنونی $y$'
    vars: ["y0"]
    visibleWhen: "mode == 2"
    formula: 'y = {y0:.2f},\; y^2 = {y0*y0:.3f}'
    accent: '#d97706'
  - label: 'گام دوجمله‌ای $h$'
    vars: ["y0"]
    visibleWhen: "mode == 2"
    formula: 'h = {(2-y0*y0)/(2*(y0+1)):.3f},\; (y+h)^2 = {(y0+(2-y0*y0)/(2*(y0+1)))^2:.3f} < 2'
    accent: '#059669'
presets:
  - id: wide-eps
    label: 'پنجرهٔ باز ($\varepsilon=0.40$)'
    set: { mode: 1, eps: 0.4 }
    note: 'پنجرهٔ $(1.60, 2)$ به‌آسانی نقطهٔ شاهد سبز را در $E$ شکار می‌کند.'
  - id: tight-eps
    label: 'پنجرهٔ تنگ ($\varepsilon=0.15$)'
    set: { mode: 1, eps: 0.15 }
    note: 'با کوچک‌شدن $\varepsilon$ نقطهٔ شاهد $2 - 1/m_0$ به $2$ نزدیک‌تر می‌شود.'
  - id: nudge-start
    label: 'گام از $y=1.00$'
    set: { mode: 2, y0: 1.0 }
    note: 'با وجود شکاف بزرگ $2 - y^2 = 1$، نقطهٔ سبز $(y + h)^2$ اکیداً زیر $2$ می‌ماند.'
  - id: nudge-near
    label: 'نزدیک $\sqrt{2}$ ($y=1.35$)'
    set: { mode: 2, y0: 1.35 }
    note: 'گام $h$ متناسب با $2 - y^2$ کوچک می‌شود اما $(y + h)^2 < 2$ برقرار می‌ماند.'
poe:
  prompt: 'برای $\varepsilon = 0.15$ کوچک‌ترین $m_0 \in \mathbb{N}$ چند است تا $2 - 1/m_0 > 2 - \varepsilon$ شود؟'
  type: number
  expected: 7
  tolerance: 0
  revealNote: 'چون $1/0.15 \approx 6.67$، نخستین عدد طبیعی $m_0 = 7$ است ($2 - 1/7 \approx 1.857 > 1.85$).'
missions:
  - id: eps-witness-m10
    title: 'شکار شاهد برای $\varepsilon \le 0.10$'
    prompt: 'در حالت ۱ مقدار $\varepsilon$ را به $\le 0.10$ کاهش دهید تا شاهد با $m_0 \ge 11$ جلو برود.'
    check: "mode == 1 && eps <= 0.1001"
    success: 'درست! هیچ $\gamma < 2$ نمی‌تواند کران بالا بماند زیرا شاهدهای $2 - 1/m$ از هر مرزی می‌گذرند.'
  - id: binomial-tight
    title: 'حاشیهٔ نزدیک به $\sqrt{2}$'
    prompt: 'به حالت ۲ بروید و $y$ را طوری برگزینید که شکاف $2 - y^2 < 0.20$ شود.'
    check: "mode == 2 && (2 - y0*y0) < 0.20"
    success: 'عالی! حتی در آستانهٔ $\sqrt{2}$ نیز کران $(y+h)^2 < 2$ حفظ می‌شود.'
# --- LAB-ENHANCED-END ---
caption: 'حالت ۱: شاهد اپسیلونی درون $E = \{2 - 1/m\}$. حالت ۲: حاشیهٔ دوجمله‌ای $(y + h)^2 < 2$ در قضیهٔ ۱.۲۱ رودین.'
explain:
  - text: 'انتخاب $m_0 = \lfloor 1/\varepsilon \rfloor + 1$ تضمین می‌کند $2 - 1/m_0 > 2 - \varepsilon$ و کوچک‌ترین کران بالا بودن $2$ را نشان می‌دهد.'
    color: '#059669'
    style: dot
    tag: 'حالت ۱'
    when: 'mode == 1'
    set: { mode: 1, eps: 0.15 }
  - text: 'شکاف قرمز عمودی $(y^2, 2)$ اندازهٔ گام افقی $h = \frac{2 - y^2}{2(y + 1)} < 1$ را تعیین می‌کند.'
    color: '#dc2626'
    style: line
    tag: 'حالت ۲'
    when: 'mode == 2'
    set: { mode: 2, y0: 1.0 }
  - text: 'از آنجا که $(y + h)^2 - y^2 < 2h(y + 1) = 2 - y^2$، نقطهٔ سبز $(y + h,\, (y + h)^2)$ اکیداً پایین‌تر از خط $2$ می‌ماند.'
    color: '#059669'
    style: dot
    tag: 'نتیجه'
    when: 'mode == 2'
    set: { mode: 2, y0: 1.35 }
```
:::
::::

---

## ۳. تبیین

:::success[تبیین ریاضی]{foldable}
هر دو بخش این آزمایشگاه، تمامیت را به یک حاشیهٔ سازندهٔ صریح ترجمه می‌کنند:
1. **مشخصهٔ اپسیلونی $\sup E$ (حالت ۱):** کران بالای $s$ از مجموعهٔ $E$ برابر $\sup E$ است اگر و تنها اگر برای هر $\varepsilon > 0$ عضوی $e \in E$ با $s - \varepsilon < e \le s$ یافت شود. برای $E = \{2 - 1/m : m \in \mathbb{N}\}$ و $s = 2$، انتخاب $m_0 = \lfloor 1/\varepsilon \rfloor + 1$ نامساوی $1/m_0 < \varepsilon$ را برقرار می‌کند و $2 - 1/m_0$ را درون $(2 - \varepsilon, 2)$ می‌نشاند.
2. **حاشیهٔ دوجمله‌ای در قضیهٔ ۱.۲۱ رودین (حالت ۲):** برای $E = \{t > 0 : t^n < x\}$ و $y = \sup E$، فرض کنید $y^n < x$. انتخاب $0 < h < 1$ با ضابطهٔ
   $$
   h = \frac{x - y^n}{n(y + 1)^{n-1}}
   $$
   شرط $y + h < y + 1$ را برقرار می‌سازد و با کران تلسکوپی $b^n - a^n < (b - a)n b^{n-1}$ داریم:
   $$
   (y + h)^n - y^n < h n (y + h)^{n-1} < h n (y + 1)^{n-1} = x - y^n.
   $$
   پس $(y + h)^n < x$ است و $y + h \in E$ اکیداً بزرگ‌تر از $y = \sup E$ می‌شود که تناقض است ([[proof-existence-of-nth-roots|برهان وجود ریشهٔ nام]]).
:::
