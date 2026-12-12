---
uid: MK-1S19AR
kind: visual_lab
subtype: geogebra_2d
slug: venn-diagram-set-operations-lab
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:7e89c2e2972a"
translators:
  - "process:ai-translator/2.0"
title_fa: "آزمایشگاه نمودار ون عملیات مجموعه‌ای"
title_en: "Venn Diagram Set Operations Lab"
aliases: []
slogan_fa: "کاوش دیداری اشتراک، اجتماع، تفاضل و تفاضل متقارن در نمودار ون"
slogan_en: "Interactive visual exploration of intersection, union, difference, and symmetric difference"
msc_primary: '03E02'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: understand
bloom_knowledge: conceptual
dok: 2
visual_engine: geogebra
ggb_app: geometry
ggb_play_button: true
sources:
  - velleman-3e#Sec1.4:p36-41
authors:
  - human:arsalan-dalvand
created: '2026-12-03T20:06:37Z'
updated: '2026-12-03T20:06:37Z'
rel_visualizes:
  - set-intersection-union-and-difference
  - set-algebra-laws
rel_requires:
  - set-intersection-union-and-difference
tags:
  - آزمایشگاه_دیداری
  - نمودار_ون
  - نظریه_مجموعه‌ها
---

:::abstract[هدف آزمایشگاه و چرخهٔ پیش‌بینی–مشاهده–تبیین]
نمودارهای ون دامنهٔ سخن $U$ را به‌صورت یک مستطیل و مجموعه‌های $A$ و $B$ را به‌صورت دو دایرهٔ متقاطع نمایش می‌دهند (وِلمن، شکل‌های ۱.۷ تا ۱.۱۱). در این آزمایشگاه تعاملی، ابتدا پیش‌بینی می‌کنید برای هر عملگر پایهٔ مجموعه‌ای کدام ناحیه‌ها هاشور می‌خورند، سپس پیش‌بینی خود را به‌صورت زنده می‌آزمایید و در پایان هندسهٔ ناحیه‌ها را به رابط‌های منطقی پیوند می‌دهید.
:::

---

## ۱. پیش‌بینی

:::question[پیش از لمس کنترل‌ها پیش‌بینی کنید]
پیش از تغییر دادن حالت‌های عملیات، دو دایرهٔ متقاطع $A$ و $B$ را درون مستطیل دامنهٔ سخن $U$ رسم کنید. هنگام گذار از $A \cup B$ به $A \triangle B$ کدام ناحیه‌ها ناپدید می‌شوند و $A \setminus B$ چه تفاوتی با $A \triangle B$ دارد؟
:::

---

## ۲. مشاهده

::::split{ratio="45:55" sticky="left"}
:::pane
با کلیدهای پیش‌تنظیم زیر، هر چهار عملگر بخش ۱.۴ وِلمن را بررسی کنید:

1. با :param[اشتراک ($A \cap B$)]{lab="venn-lab" set="mode=1"} آغاز کنید تا $A \cap B$ را ببینید.
2. به :param[اجتماع ($A \cup B$)]{lab="venn-lab" set="mode=2"} بروید تا $A \cup B$ (یای شمولی) نمایش داده شود.
3. :param[تفاضل ($A \setminus B$)]{lab="venn-lab" set="mode=3"} را بررسی کنید تا $A \setminus B$ را مشاهده کنید.
4. با :param[تفاضل متقارن ($A \triangle B$)]{lab="venn-lab" set="mode=4"} مقایسه کنید تا $A \triangle B$ آشکار شود.
:::

:::pane
```geogebra
id: "venn-lab"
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
  - "mode = Slider(1, 4, 1)"
  - "SetValue(mode, 1)"
  - "U = Polygon((-4.5, -3), (4.5, -3), (4.5, 3), (-4.5, 3))"
  - "SetColor(U, \"#64748b\")"
  - "SetFilling(U, 0.03)"
  - "cA = Circle((-1, 0), 2)"
  - "cB = Circle((1, 0), 2)"
  - "SetColor(cA, \"#2563eb\")"
  - "SetColor(cB, \"#dc2626\")"
  - "SetLineThickness(cA, 4)"
  - "SetLineThickness(cB, 4)"
  - "rInter: (x + 1)^2 + y^2 <= 4 && (x - 1)^2 + y^2 <= 4"
  - "rUnion: (x + 1)^2 + y^2 <= 4 || (x - 1)^2 + y^2 <= 4"
  - "rDiff: (x + 1)^2 + y^2 <= 4 && (x - 1)^2 + y^2 >= 4"
  - "rSym: ((x + 1)^2 + y^2 <= 4 && (x - 1)^2 + y^2 >= 4) || ((x - 1)^2 + y^2 <= 4 && (x + 1)^2 + y^2 >= 4)"
  - "SetColor(rInter, \"#2563eb\")"
  - "SetColor(rUnion, \"#0d9488\")"
  - "SetColor(rDiff, \"#d97706\")"
  - "SetColor(rSym, \"#7c3aed\")"
  - "SetFilling(rInter, 0.35)"
  - "SetFilling(rUnion, 0.30)"
  - "SetFilling(rDiff, 0.35)"
  - "SetFilling(rSym, 0.35)"
  - "SetConditionToShowObject(rInter, mode == 1)"
  - "SetConditionToShowObject(rUnion, mode == 2)"
  - "SetConditionToShowObject(rDiff, mode == 3)"
  - "SetConditionToShowObject(rSym, mode == 4)"
  - "Text(\"A\", (-2.3, 2.2))"
  - "Text(\"B\", (2.0, 2.2))"
  - "Text(\"U\", (-4.2, 2.5))"
  - "ZoomIn(-5, -3.5, 5, 3.5)"

# --- LAB-ENHANCED-START ---
bounds: [-5, 5, -3.5, 3.5]
summary: 'نمایش تعاملی نمودار ون برای اشتراک، اجتماع، تفاضل و تفاضل متقارن دو مجموعه'
watch: ["mode"]
controls:
  - name: mode
    type: segmented
    label: 'عملیات مجموعه‌ای'
    default: 1
    options:
      - { value: 1, label: '$A \cap B$' }
      - { value: 2, label: '$A \cup B$' }
      - { value: 3, label: '$A \setminus B$' }
      - { value: 4, label: '$A \triangle B$' }
readouts:
  - label: 'ناحیهٔ انتخاب‌شده'
    vars: ["mode"]
    cases:
      - { value: 1, text: 'اشتراک $A \cap B$' }
      - { value: 2, text: 'اجتماع $A \cup B$' }
      - { value: 3, text: 'تفاضل $A \setminus B$' }
      - { value: 4, text: 'تفاضل متقارن $A \triangle B$' }
  - label: 'شرط عضویت $x$'
    vars: ["mode"]
    cases:
      - { value: 1, text: '$x \in A \;\land\; x \in B$' }
      - { value: 2, text: '$x \in A \;\lor\; x \in B$' }
      - { value: 3, text: '$x \in A \;\land\; x \notin B$' }
      - { value: 4, text: '$(x \in A) \oplus (x \in B)$' }
presets:
  - id: inter
    label: '$A \cap B$'
    set: { mode: 1 }
    note: 'تنها ناحیهٔ هم‌پوشان مشترک میان $A$ و $B$ هاشور می‌خورد.'
  - id: union
    label: '$A \cup B$'
    set: { mode: 2 }
    note: 'کل اجتماع دو دایره، مطابق «یای شمولی» منطقی.'
  - id: diff
    label: '$A \setminus B$'
    set: { mode: 3 }
    note: 'بخش‌هایی از $A$ که عضو $B$ نیستند.'
  - id: sym
    label: '$A \triangle B$'
    set: { mode: 4 }
    note: 'نقطه‌هایی که دقیقاً در یکی از دو مجموعهٔ $A$ یا $B$ قرار دارند.'
# --- LAB-ENHANCED-END ---
caption: 'نمودار ون تعاملی برای اشتراک ($A \cap B$)، اجتماع ($A \cup B$)، تفاضل ($A \setminus B$) و تفاضل متقارن ($A \triangle B$)'
explain:
  - text: 'ناحیهٔ هم‌پوشانی را هاشور می‌زند که در آن هر دو شرط $x \in A$ و $x \in B$ هم‌زمان برقرارند.'
    color: '#2563eb'
    style: square
    tag: 'حالت ۱'
    when: 'mode == 1'
    set: { mode: 1 }
  - text: 'هر نقطه‌ای را که درون $A$، درون $B$ یا درون هر دو دایره باشد هاشور می‌زند.'
    color: '#0d9488'
    style: square
    tag: 'حالت ۲'
    when: 'mode == 2'
    set: { mode: 2 }
  - text: 'ناحیهٔ هم‌پوشانی را از دایرهٔ $A$ حذف می‌کند و تنها $A \setminus B$ را باقی می‌گذارد.'
    color: '#d97706'
    style: square
    tag: 'حالت ۳'
    when: 'mode == 3'
    set: { mode: 3 }
  - text: 'هم‌پوشانی را از اجتماع $A \cup B$ کنار می‌گذارد و دقیقاً برابر با $(A \setminus B) \cup (B \setminus A)$ است.'
    color: '#7c3aed'
    style: square
    tag: 'حالت ۴'
    when: 'mode == 4'
    set: { mode: 4 }
```
:::
::::

---

## ۳. تبیین

:::success[تبیین ریاضی]{foldable}
هر ناحیهٔ هاشورخورده دقیقاً متناظر با یک آزمون عضویت در [[set-intersection-union-and-difference|اشتراک، اجتماع و تفاضل مجموعه‌ها]] است: اشتراک $A \cap B$ مستلزم $x \in A \land x \in B$، اجتماع $A \cup B$ مستلزم $x \in A \lor x \in B$ و تفاضل $A \setminus B$ مستلزم $x \in A \land x \notin B$ است. جابه‌جایی میان حالت‌های ۲، ۱ و ۴ به‌صورت دیداری نشان می‌دهد چرا [[symmetric-difference|تفاضل متقارن]] در تساوی $(A \cup B) \setminus (A \cap B) = (A \setminus B) \cup (B \setminus A)$ صدق می‌کند، در حالی که اثبات صوری اتحادهای کلی با هم‌ارزی‌های منطقی در [[set-algebra-laws|قوانین جبر مجموعه‌ها]] انجام می‌شود.
:::
