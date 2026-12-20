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
visual_engine: "mathplot"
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
```mathplot
id: quantifier-lab
width: 800
height: 480
bounds:
- -6.0
- 14.0
- -3.0
- 9.6
equalAxes: true
showAxes: true
showGrid: true
posterState:
  mode: 1
  x0: 2
  y0: 4
pdfStates:
- label: '$\forall x\,\exists y$ (درست)'
  set:
    mode: 1
    x0: 2
- label: '$\exists y\,\forall x$ (نادرست)'
  set:
    mode: 2
    y0: 4
plots:
- expr: 5 - x
  color: '#2563eb'
  strokeWidth: 3
segments:
- x1: x0
  y1: -3
  x2: x0
  y2: 9.6
  color: '#0d9488'
  dashed: true
  strokeWidth: 2.2
  visibleWhen: mode == 1
- x1: 0
  y1: 5 - x0
  x2: x0
  y2: 5 - x0
  color: '#059669'
  dashed: true
  strokeWidth: 2
  visibleWhen: mode == 1
- x1: -6
  y1: y0
  x2: 14
  y2: y0
  color: '#dc2626'
  dashed: true
  strokeWidth: 2.2
  visibleWhen: mode == 2
- x1: min(5 - y0 + 3, 11)
  y1: y0
  x2: min(5 - y0 + 3, 11)
  y2: 5 - min(5 - y0 + 3, 11)
  color: '#dc2626'
  dashed: true
  strokeWidth: 2.2
  visibleWhen: mode == 2
points:
- x: x0
  y: 5 - x0
  color: '#059669'
  r: 7.5
  visibleWhen: mode == 1
- x: x0
  y: 0
  color: '#0d9488'
  r: 6.5
  draggable:
    xVar: x0
    clampX:
    - -1
    - 10
    snap: 1
  visibleWhen: mode == 1
- x: 5 - y0
  y: y0
  color: '#d97706'
  r: 7
  draggable:
    yVar: y0
    clampY:
    - -2
    - 10
    snap: 1
  visibleWhen: mode == 2
- x: min(5 - y0 + 3, 11)
  y: y0
  color: '#dc2626'
  r: 7
  hollow: true
  visibleWhen: mode == 2
labels:
- x: 8.0
  y: -1.35
  text: '$x + y = 5$'
  color: '#1d4ed8'
  bg: true
  fontSize: 13.5
- x: 7.2
  y: 8.2
  text: '$\forall x\,\exists y:\; y = 5 - x_0$'
  color: '#0f766e'
  bg: true
  fontSize: 14
  visibleWhen: mode == 1
- x: x0
  y: 5 - x0
  text: '$P({x0:d}, {5-x0:d})$'
  color: '#047857'
  align: left
  dx: 12
  dy: -12
  bg: true
  fontSize: 12.5
  visibleWhen: mode == 1
- x: 7.2
  y: 8.2
  text: '$\exists y\,\forall x:\; x'' + y_0 \neq 5$'
  color: '#b91c1c'
  bg: true
  fontSize: 14
  visibleWhen: mode == 2
- x: 5 - y0
  y: y0
  text: '$Q$'
  color: '#b45309'
  dy: -16
  bg: true
  fontSize: 12.5
  visibleWhen: mode == 2
- x: min(5 - y0 + 3, 11)
  y: y0
  text: '$x''$'
  color: '#b91c1c'
  dy: -16
  bg: true
  fontSize: 12.5
  visibleWhen: mode == 2
summary: آزمون هندسی ترتیب سورها روی خط x + y = 5 با شاهد قائم و مثال نقض افقی
watch:
- mode
- x0
- y0
controls:
- name: mode
  type: segmented
  label: ترتیب سورها
  default: 1
  options:
  - value: 1
    label: '$\forall x\,\exists y$'
  - value: 2
    label: '$\exists y\,\forall x$'
- name: x0
  type: slider
  label: 'مقدار $x_0$'
  min: -1
  max: 10
  step: 1
  default: 2
  visibleWhen: mode == 1
- name: y0
  type: slider
  label: 'مقدار $y_0$'
  min: -2
  max: 10
  step: 1
  default: 4
  visibleWhen: mode == 2
readouts:
- label: حالت منطقی
  vars:
  - mode
  cases:
  - value: 1
    text: 'درست ✓ — $\forall x\,\exists y$'
  - value: 2
    text: 'نادرست ✗ — $\exists y\,\forall x$'
- label: 'شاهد روی خط $x+y=5$'
  vars:
  - x0
  visibleWhen: mode == 1
  formula: 'x_0 = {x0:d} \implies y = 5 - x_0 = {5-x0:d}'
  accent: '#059669'
- label: تک‌نقطهٔ تلاقی و مثال نقض
  vars:
  - y0
  visibleWhen: mode == 2
  formula: 'y_0 = {y0:d} \implies x = {5-y0:d} \;(\text{only!})'
  accent: '#dc2626'
presets:
- id: ax-1
  label: '$x_0 = 2$'
  set:
    mode: 1
    x0: 2
  note: 'برای $x_0=2$ شاهد $y=3$ روی خط وجود دارد.'
- id: ax-2
  label: '$x_0 = 7$'
  set:
    mode: 1
    x0: 7
  note: 'با تغییر $x_0$ به $7$، شاهد به $y=-2$ تغییر می‌کند.'
- id: ex-1
  label: '$y_0 = 4$'
  set:
    mode: 2
    y0: 4
  note: 'خط افقی $y=4$ تنها در $x=1$ خط آبی را قطع می‌کند و در $x''=4$ مثال نقض می‌دهد.'
- id: ex-2
  label: '$y_0 = 9$'
  set:
    mode: 2
    y0: 9
  note: 'هیچ $y_0$ ثابتی برای همهٔ $x \in \mathbb{R}$ پاسخ‌گو نیست.'
poe:
  prompt: 'کدام‌یک از دو گزارهٔ روی $\mathbb{R}$ درست است؟'
  type: choice
  expected: ae
  options:
  - value: ae
    label: 'فقط $\forall x\,\exists y\,(x+y=5)$'
  - value: ea
    label: 'فقط $\exists y\,\forall x\,(x+y=5)$'
  - value: both
    label: هر دو درست‌اند
  revealNote: 'وقتی $y$ پس از $x$ می‌آید می‌تواند $y=5-x$ انتخاب شود؛ اما هیچ $y_0$ ثابتی با همهٔ $x$ جمع‌پنج نمی‌دهد.'
missions:
- id: neg-witness
  title: 'شاهد منفی برای $x_0 \ge 7$'
  prompt: 'در حالت ۱ مقدار $x_0$ را به دست‌کم $7$ برسانید تا شاهد $y = 5 - x_0$ منفی شود.'
  check: mode == 1 && x0 >= 7
  success: 'درست! حتی برای $x_0 \ge 7$ نیز شاهد $y \le -2$ وجود دارد.'
- id: fail-horiz
  title: 'آزمون خط افقی بالا ($y_0 \ge 8$)'
  prompt: 'به حالت ۲ بروید و $y_0 \ge 8$ را بیازمایید تا ببینید شکاف مثال نقض همچنان برقرار است.'
  check: mode == 2 && y0 >= 8
  success: 'عالی! هر خط افقی تنها یک نقطهٔ مشترک با $x+y=5$ دارد.'
caption: 'آزمون هندسی ترتیب سورها روی رابطهٔ $x + y = 5$ در صفحهٔ $\mathbb{R}^2$'
explain:
- text: 'در حالت $\forall x\,\exists y$، هر خط قائم $x=x_0$ یک شاهد سبز $P=(x_0, 5-x_0)$ روی خط آبی می‌یابد.'
  color: '#059669'
  style: line
  tag: حالت ۱
  when: mode == 1
  set:
    mode: 1
    x0: 2
- text: 'در حالت $\exists y\,\forall x$، خط افقی $y=y_0$ تنها در $Q$ خط آبی را قطع می‌کند.'
  color: '#d97706'
  style: dot
  tag: تک‌نقطه
  when: mode == 2
  set:
    mode: 2
    y0: 4
- text: 'دایرهٔ توخالی قرمز $x''$ و خط‌چین قائم نشان می‌دهند $x'' + y_0 \neq 5$ (مثال نقض).'
  color: '#dc2626'
  style: dashed
  tag: مثال نقض
  when: mode == 2
  set:
    mode: 2
    y0: 9
```
:::
::::

---

## ۳. تبیین

:::success[تبیین ریاضی]{foldable}
در حالت ۱، انتخاب نخستِ $x = x_0$ به ما اجازه می‌دهد شاهد $y = 5 - x_0$ را وابسته به $x_0$ برگزینیم؛ پس هر خط قائم رابطهٔ $x + y = 5$ را قطع می‌کند و $\forall x \exists y\,(x + y = 5)$ **درست** است. در حالت ۲، ثابت گرفتن $y = y_0$ در آغاز ایجاب می‌کند که تمام خط افقی $y = y_0$ در $x + y_0 = 5$ صدق کند، در حالی که تنها $x = 5 - y_0$ چنین است؛ بنابراین هیچ خط افقی‌ای در این رابطه نمی‌گنجد و $\exists y \forall x\,(x + y = 5)$ **نادرست** است (بنگرید به [[nested-quantifiers-and-order|سورهای تودرتو و ترتیب آن‌ها]] و [[pitfall-quantifier-traps|دام‌های رایج در سورها]]).
:::
