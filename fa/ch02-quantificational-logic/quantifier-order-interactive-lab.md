---
uid: MK-GZFSNZ
kind: visual_lab
subtype: geogebra_2d
slug: quantifier-order-interactive-lab
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:7efbaa0711ea"
translators:
  - "process:ai-translator/2.0"
title_fa: آزمایشگاه تعاملی ترتیب سورها
title_en: Quantifier Order Interactive Lab
aliases: []
slogan_fa: 'مقایسهٔ هندسی ∀x∃y(x+y=5) در برابر ∃y∀x(x+y=5) در صفحهٔ مختصات'
slogan_en: 'Geometric comparison of universal-existential versus existential-universal order on the line x + y = 5'
msc_primary: '03B10'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: analyze
bloom_knowledge: conceptual
dok: 3
visual_engine: geogebra
ggb_app: graphing
ggb_play_button: true
sources:
  - velleman-3e#Sec2.1:p63-65
authors:
  - human:arsalan-dalvand
created: '2026-12-03T20:26:09Z'
updated: '2026-12-03T20:26:09Z'
rel_visualizes:
  - nested-quantifiers-and-order
  - pitfall-quantifier-traps
rel_requires:
  - nested-quantifiers-and-order
tags:
  - منطق_سوری
  - آزمایشگاه_تعاملی
  - ترتیب_سورها
---

:::abstract[هدف آزمایشگاه و چرخهٔ پیش‌بینی–مشاهده–تبیین]
در وِلمن §۲.۱ (ص ۶۳–۶۵)، دو گزارهٔ حقیقی $\forall x \exists y\,(x + y = 5)$ و $\exists y \forall x\,(x + y = 5)$ ارزش راستی متضادی دارند. رسم رابطهٔ $x + y = 5$ در صفحهٔ $xy$ این تمایز منطقی را به یک آزمون هندسی عینی تبدیل می‌کند: برش‌های قائم در برابر برش‌های افقی.
:::

---

## ۱. پیش‌بینی

:::question[پیش از دست زدن به لغزنده‌ها پیش‌بینی کنید]
خط $x + y = 5$ را در $\mathbb{R}^2$ در نظر بگیرید. آیا هر خط قائم $x = x_0$ خط $x + y = 5$ را دست‌کم در یک نقطه قطع می‌کند؟ برعکس، آیا هیچ خط افقی $y = y_0$ وجود دارد که *به‌طور کامل* روی $x + y = 5$ بیفتد؟
:::

---

## ۲. مشاهده

::::split{ratio="45:55" sticky="left"}
:::pane
با پیش‌تنظیم‌های زیر مقدارهای دقیق آزمون وِلمن (ص ۶۴–۶۵) را گام‌به‌گام بررسی کنید:

1. در حالت ۱ ($\forall x \exists y$)، مقدار :param[$x_0 = 2$ (شاهد $y = 3$)]{lab="quantifier-lab" set="mode=1,x0=2"} را بیازمایید.
2. به :param[$x_0 = 7$ (شاهد $y = -2$)]{lab="quantifier-lab" set="mode=1,x0=7"} بروید و $x_0$ را آزادانه جابه‌جا کنید.
3. به حالت ۲ ($\exists y \forall x$) در :param[$y_0 = 4$ (تنها $x = 1$ صدق می‌کند)]{lab="quantifier-lab" set="mode=2,y0=4"} بروید.
4. مقدار :param[$y_0 = 9$ (تنها $x = -4$ صدق می‌کند)]{lab="quantifier-lab" set="mode=2,y0=9"} را بیازمایید و $y_0$ را آزادانه جابه‌جا کنید.
:::

:::pane
```geogebra
id: "quantifier-lab"
appName: geometry
width: 800
height: 480
language: en
equalAxes: true
showToolBar: false
showAlgebraInput: false
showResetIcon: false
showZoomButtons: true
preventFocus: true
posterState: { mode: 1, x0: 2, y0: 4 }

commands:
  - "mode = Slider(1, 2, 1)"
  - "SetValue(mode, 1)"
  - "SetVisibleInView(mode, 1, false)"
  - "x0 = Slider(-1, 10, 1)"
  - "SetValue(x0, 2)"
  - "SetVisibleInView(x0, 1, false)"
  - "y0 = Slider(-2, 10, 1)"
  - "SetValue(y0, 4)"
  - "SetVisibleInView(y0, 1, false)"
  - "ShowAxes(true)"
  - "ShowGrid(true)"
  - "rel: x + y = 5"
  - "SetColor(rel, \"#2563eb\")"
  - "SetLineThickness(rel, 5)"
  - "ShowLabel(rel, false)"
  - "SetFixed(rel, true, false)"
  - "lblRel = Text(\"x + y = 5\", (5.8, -0.85), false, true)"
  - "SetColor(lblRel, \"#1d4ed8\")"
  - "vLine: x = x0"
  - "SetColor(vLine, \"#0d9488\")"
  - "SetLineStyle(vLine, 1)"
  - "SetLineThickness(vLine, 3)"
  - "ShowLabel(vLine, false)"
  - "P = (x0, 5 - x0)"
  - "SetColor(P, \"#059669\")"
  - "SetPointSize(P, 7)"
  - "SetCaption(P, \"P\")"
  - "SetLabelMode(P, 3)"
  - "XAxis = (x0, 0)"
  - "SetColor(XAxis, \"#0d9488\")"
  - "SetPointSize(XAxis, 5)"
  - "ShowLabel(XAxis, false)"
  - "projY = Segment((0, 5 - x0), (x0, 5 - x0))"
  - "SetColor(projY, \"#059669\")"
  - "SetLineStyle(projY, 1)"
  - "SetLineThickness(projY, 2)"
  - "ShowLabel(projY, false)"
  - "lblM1 = Text(\"\\forall x\\,\\exists y:\\; y = 5 - x_0\", (3.4, 8.6), false, true)"
  - "SetColor(lblM1, \"#0f766e\")"
  - "SetConditionToShowObject(vLine, mode == 1)"
  - "SetConditionToShowObject(P, mode == 1)"
  - "SetConditionToShowObject(XAxis, mode == 1)"
  - "SetConditionToShowObject(projY, mode == 1)"
  - "SetConditionToShowObject(lblM1, mode == 1)"
  - "hLine: y = y0"
  - "SetColor(hLine, \"#dc2626\")"
  - "SetLineStyle(hLine, 1)"
  - "SetLineThickness(hLine, 3)"
  - "ShowLabel(hLine, false)"
  - "Q = (5 - y0, y0)"
  - "SetColor(Q, \"#d97706\")"
  - "SetPointSize(Q, 7)"
  - "SetCaption(Q, \"Q\")"
  - "SetLabelMode(Q, 3)"
  - "failX = If(5 - y0 <= 4, 5 - y0 + 3, 5 - y0 - 3)"
  - "FailPt = (failX, y0)"
  - "SetColor(FailPt, \"#dc2626\")"
  - "SetPointStyle(FailPt, 2)"
  - "SetPointSize(FailPt, 7)"
  - "SetCaption(FailPt, \"x'\")"
  - "SetLabelMode(FailPt, 3)"
  - "failGap = Segment((failX, y0), (failX, 5 - failX))"
  - "SetColor(failGap, \"#dc2626\")"
  - "SetLineStyle(failGap, 1)"
  - "SetLineThickness(failGap, 3)"
  - "ShowLabel(failGap, false)"
  - "lblM2 = Text(\"\\exists y\\,\\forall x:\\; x' + y_0 \\neq 5\", (3.4, 8.6), false, true)"
  - "SetColor(lblM2, \"#b91c1c\")"
  - "SetConditionToShowObject(hLine, mode == 2)"
  - "SetConditionToShowObject(Q, mode == 2)"
  - "SetConditionToShowObject(FailPt, mode == 2)"
  - "SetConditionToShowObject(failGap, mode == 2)"
  - "SetConditionToShowObject(lblM2, mode == 2)"

# --- LAB-ENHANCED-START ---
bounds: [-3.5, 10.5, -4.2, 10.2]
summary: 'آزمون هندسی ترتیب سورها روی خط x + y = 5 با شاهد قائم و مثال نقض افقی'
watch: ["mode", "x0", "y0"]
controls:
  - name: mode
    type: segmented
    label: 'ترتیب سورها'
    default: 1
    options:
      - { value: 1, label: '$\forall x\,\exists y$' }
      - { value: 2, label: '$\exists y\,\forall x$' }
  - name: x0
    type: slider
    label: 'مقدار $x_0$'
    min: -1
    max: 10
    step: 1
    default: 2
    visibleWhen: "mode == 1"
  - name: y0
    type: slider
    label: 'مقدار $y_0$'
    min: -2
    max: 10
    step: 1
    default: 4
    visibleWhen: "mode == 2"
readouts:
  - label: 'حالت منطقی'
    vars: ["mode"]
    cases:
      - { value: 1, text: '$\forall x\,\exists y\;(x+y=5)$ — درست ✓' }
      - { value: 2, text: '$\exists y\,\forall x\;(x+y=5)$ — نادرست ✗' }
  - label: 'شاهد روی خط $x+y=5$'
    vars: ["x0"]
    visibleWhen: "mode == 1"
    formula: 'x_0 = {x0:d} \implies y = 5 - x_0 = {5-x0:d}'
    accent: '#059669'
  - label: 'تک‌نقطهٔ تلاقی و مثال نقض'
    vars: ["y0"]
    visibleWhen: "mode == 2"
    formula: 'y_0 = {y0:d} \implies x = {5-y0:d} \;(\text{only!})'
    accent: '#dc2626'
presets:
  - id: ax-1
    label: '$x_0 = 2$'
    set: { mode: 1, x0: 2 }
    note: 'برای $x_0=2$ شاهد $y=3$ روی خط وجود دارد.'
  - id: ax-2
    label: '$x_0 = 7$'
    set: { mode: 1, x0: 7 }
    note: 'با تغییر $x_0$ به $7$، شاهد به $y=-2$ تغییر می‌کند.'
  - id: ex-1
    label: '$y_0 = 4$'
    set: { mode: 2, y0: 4 }
    note: 'خط افقی $y=4$ تنها در $x=1$ خط آبی را قطع می‌کند و در $x''=4$ مثال نقض می‌دهد.'
  - id: ex-2
    label: '$y_0 = 9$'
    set: { mode: 2, y0: 9 }
    note: 'هیچ $y_0$ ثابتی برای همهٔ $x \in \mathbb{R}$ پاسخ‌گو نیست.'
poe:
  prompt: 'کدام‌یک از دو گزارهٔ روی $\mathbb{R}$ درست است؟'
  type: choice
  expected: 'ae'
  options:
    - { value: 'ae', label: 'فقط $\forall x\,\exists y\,(x+y=5)$' }
    - { value: 'ea', label: 'فقط $\exists y\,\forall x\,(x+y=5)$' }
    - { value: 'both', label: 'هر دو درست‌اند' }
  revealNote: 'وقتی $y$ پس از $x$ می‌آید می‌تواند $y=5-x$ انتخاب شود؛ اما هیچ $y_0$ ثابتی با همهٔ $x$ جمع‌پنج نمی‌دهد.'
missions:
  - id: neg-witness
    title: 'شاهد منفی برای $x_0 \ge 7$'
    prompt: 'در حالت ۱ مقدار $x_0$ را به دست‌کم $7$ برسانید تا شاهد $y = 5 - x_0$ منفی شود.'
    check: "mode == 1 && x0 >= 7"
    success: 'درست! حتی برای $x_0 \ge 7$ نیز شاهد $y \le -2$ وجود دارد.'
  - id: fail-horiz
    title: 'آزمون خط افقی بالا ($y_0 \ge 8$)'
    prompt: 'به حالت ۲ بروید و $y_0 \ge 8$ را بیازمایید تا ببینید شکاف مثال نقض همچنان برقرار است.'
    check: "mode == 2 && y0 >= 8"
    success: 'عالی! هر خط افقی تنها یک نقطهٔ مشترک با $x+y=5$ دارد.'
# --- LAB-ENHANCED-END ---
caption: 'آزمون هندسی ترتیب سورها روی رابطهٔ $x + y = 5$ در صفحهٔ $\mathbb{R}^2$'
explain:
  - text: 'در حالت $\forall x\,\exists y$، هر خط قائم $x=x_0$ یک شاهد سبز $P=(x_0, 5-x_0)$ روی خط آبی می‌یابد.'
    color: '#059669'
    style: line
    tag: 'حالت ۱'
    when: 'mode == 1'
    set: { mode: 1, x0: 2 }
  - text: 'در حالت $\exists y\,\forall x$، خط افقی $y=y_0$ تنها در $Q$ خط آبی را قطع می‌کند.'
    color: '#d97706'
    style: dot
    tag: 'تک‌نقطه'
    when: 'mode == 2'
    set: { mode: 2, y0: 4 }
  - text: 'دایرهٔ توخالی قرمز $x''$ و خط‌چین قائم نشان می‌دهند $x'' + y_0 \neq 5$ (مثال نقض).'
    color: '#dc2626'
    style: dashed
    tag: 'مثال نقض'
    when: 'mode == 2'
    set: { mode: 2, y0: 9 }
```
:::
::::

---

## ۳. تبیین

:::success[تبیین ریاضی]{foldable}
در حالت ۱، انتخاب نخستِ $x = x_0$ به ما اجازه می‌دهد شاهد $y = 5 - x_0$ را وابسته به $x_0$ برگزینیم؛ پس هر خط قائم رابطهٔ $x + y = 5$ را قطع می‌کند و $\forall x \exists y\,(x + y = 5)$ **درست** است. در حالت ۲، ثابت گرفتن $y = y_0$ در آغاز ایجاب می‌کند که تمام خط افقی $y = y_0$ در $x + y_0 = 5$ صدق کند، در حالی که تنها $x = 5 - y_0$ چنین است؛ بنابراین هیچ خط افقی‌ای در این رابطه نمی‌گنجد و $\exists y \forall x\,(x + y = 5)$ **نادرست** است (بنگرید به [[nested-quantifiers-and-order|سورهای تودرتو و ترتیب آن‌ها]] و [[pitfall-quantifier-traps|دام‌های رایج در سورها]]).
:::
