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
source_hash: "sha256:db9083e2f75a"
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

1. در حالت ۱ ($\forall x \exists y$)، مقدار :param[x0 = 2 (شاهد y = 3)]{lab="quantifier-lab" set="mode=1,x0=2"} را بیازمایید.
2. به :param[x0 = 7 (شاهد y = -2)]{lab="quantifier-lab" set="mode=1,x0=7"} بروید و $x_0$ را آزادانه جابه‌جا کنید.
3. به حالت ۲ ($\exists y \forall x$) در :param[y0 = 4 (تنها x = 1 صدق می‌کند)]{lab="quantifier-lab" set="mode=2,y0=4"} بروید.
4. مقدار :param[y0 = 9 (تنها x = -4 صدق می‌کند)]{lab="quantifier-lab" set="mode=2,y0=9"} را بیازمایید و $y_0$ را آزادانه جابه‌جا کنید.
:::

:::pane
```geogebra
id: "quantifier-lab"
appName: graphing
width: 800
height: 480
language: en
showToolBar: false
showAlgebraInput: false
showResetIcon: true
showZoomButtons: true
preventFocus: true

commands:
  - "mode = Slider(1, 2, 1)"
  - "SetValue(mode, 1)"
  - "x0 = Slider(-4, 8, 1)"
  - "SetValue(x0, 2)"
  - "y0 = Slider(-2, 10, 1)"
  - "SetValue(y0, 4)"
  - "rel: x + y = 5"
  - "SetColor(rel, \"#2563eb\")"
  - "SetLineThickness(rel, 4)"
  - "vLine: x = x0"
  - "SetColor(vLine, \"#0d9488\")"
  - "SetLineStyle(vLine, 1)"
  - "P = (x0, 5 - x0)"
  - "SetColor(P, \"#059669\")"
  - "SetPointSize(P, 6)"
  - "SetConditionToShowObject(vLine, mode == 1)"
  - "SetConditionToShowObject(P, mode == 1)"
  - "hLine: y = y0"
  - "SetColor(hLine, \"#dc2626\")"
  - "SetLineStyle(hLine, 1)"
  - "Q = (5 - y0, y0)"
  - "SetColor(Q, \"#d97706\")"
  - "SetPointSize(Q, 6)"
  - "SetConditionToShowObject(hLine, mode == 2)"
  - "SetConditionToShowObject(Q, mode == 2)"
  - "ZoomIn(-6, -4, 10, 11)"

caption: 'آزمون هندسی ترتیب سورها روی رابطهٔ x + y = 5 در صفحهٔ R^2'
explain:
  - 'حالت ۱ گزارهٔ ∀x∃y را می‌سنجد: هر خط قائم x = x0 خط x + y = 5 را در نقطهٔ P = (x0, 5 - x0) قطع می‌کند.'
  - 'حالت ۲ گزارهٔ ∃y∀x را می‌سنجد: هر خط افقی y = y0 خط x + y = 5 را تنها در یک نقطهٔ Q = (5 - y0, y0) قطع می‌کند.'
```
:::
::::

---

## ۳. تبیین

:::success[تبیین ریاضی]{foldable}
در حالت ۱، انتخاب نخستِ $x = x_0$ به ما اجازه می‌دهد شاهد $y = 5 - x_0$ را وابسته به $x_0$ برگزینیم؛ پس هر خط قائم رابطهٔ $x + y = 5$ را قطع می‌کند و $\forall x \exists y\,(x + y = 5)$ **درست** است. در حالت ۲، ثابت گرفتن $y = y_0$ در آغاز ایجاب می‌کند که تمام خط افقی $y = y_0$ در $x + y_0 = 5$ صدق کند، در حالی که تنها $x = 5 - y_0$ چنین است؛ بنابراین هیچ خط افقی‌ای در این رابطه نمی‌گنجد و $\exists y \forall x\,(x + y = 5)$ **نادرست** است (بنگرید به [[nested-quantifiers-and-order|سورهای تودرتو و ترتیب آن‌ها]] و [[pitfall-quantifier-traps|دام‌های رایج در سورها]]).
:::
