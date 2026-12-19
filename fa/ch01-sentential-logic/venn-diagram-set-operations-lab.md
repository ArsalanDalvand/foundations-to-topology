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
equalAxes: true
showToolBar: false
showAlgebraInput: false
showResetIcon: false
showZoomButtons: true
preventFocus: true
posterState: { mode: 4 }

commands:
  - "mode = Slider(1, 4, 1)"
  - "SetValue(mode, 1)"
  - "SetVisibleInView(mode, 1, false)"
  - "ShowAxes(false)"
  - "ShowGrid(false)"
  - "U = Polygon((-4.5, -2.85), (4.5, -2.85), (4.5, 2.85), (-4.5, 2.85))"
  - "SetColor(U, \"#64748b\")"
  - "SetFilling(U, 0.03)"
  - "SetLineThickness(U, 3)"
  - "ShowLabel(U, false)"
  - "SetFixed(U, true, false)"
  - "cA = Circle((-1.1, 0.1), 2.05)"
  - "cB = Circle((1.1, 0.1), 2.05)"
  - "SetColor(cA, \"#2563eb\")"
  - "SetColor(cB, \"#dc2626\")"
  - "SetLineThickness(cA, 4)"
  - "SetLineThickness(cB, 4)"
  - "ShowLabel(cA, false)"
  - "ShowLabel(cB, false)"
  - "SetFixed(cA, true, false)"
  - "SetFixed(cB, true, false)"
  - "rInter: (x + 1.1)^2 + (y - 0.1)^2 <= 4.2025 && (x - 1.1)^2 + (y - 0.1)^2 <= 4.2025"
  - "rUnion: (x + 1.1)^2 + (y - 0.1)^2 <= 4.2025 || (x - 1.1)^2 + (y - 0.1)^2 <= 4.2025"
  - "rDiff: (x + 1.1)^2 + (y - 0.1)^2 <= 4.2025 && (x - 1.1)^2 + (y - 0.1)^2 >= 4.2025"
  - "rSym: ((x + 1.1)^2 + (y - 0.1)^2 <= 4.2025 && (x - 1.1)^2 + (y - 0.1)^2 >= 4.2025) || ((x - 1.1)^2 + (y - 0.1)^2 <= 4.2025 && (x + 1.1)^2 + (y - 0.1)^2 >= 4.2025)"
  - "SetColor(rInter, \"#2563eb\")"
  - "SetColor(rUnion, \"#0d9488\")"
  - "SetColor(rDiff, \"#d97706\")"
  - "SetColor(rSym, \"#7c3aed\")"
  - "SetFilling(rInter, 0.34)"
  - "SetFilling(rUnion, 0.28)"
  - "SetFilling(rDiff, 0.34)"
  - "SetFilling(rSym, 0.32)"
  - "ShowLabel(rInter, false)"
  - "ShowLabel(rUnion, false)"
  - "ShowLabel(rDiff, false)"
  - "ShowLabel(rSym, false)"
  - "SetConditionToShowObject(rInter, mode == 1)"
  - "SetConditionToShowObject(rUnion, mode == 2)"
  - "SetConditionToShowObject(rDiff, mode == 3)"
  - "SetConditionToShowObject(rSym, mode == 4)"
  - "X = (0, 0.1)"
  - "inA = If((x(X) + 1.1)^2 + (y(X) - 0.1)^2 <= 4.2025, 1, 0)"
  - "inB = If((x(X) - 1.1)^2 + (y(X) - 0.1)^2 <= 4.2025, 1, 0)"
  - "inRes = If(mode == 1, If(inA == 1 && inB == 1, 1, 0), If(mode == 2, If(inA == 1 || inB == 1, 1, 0), If(mode == 3, If(inA == 1 && inB == 0, 1, 0), If(inA + inB == 1, 1, 0))))"
  - "XHalo = Circle(X, 0.25)"
  - "SetDynamicColor(XHalo, If(inRes == 1, 0.02, 0.86), If(inRes == 1, 0.59, 0.15), If(inRes == 1, 0.41, 0.15))"
  - "SetFilling(XHalo, 0.22)"
  - "SetLineThickness(XHalo, 3)"
  - "ShowLabel(XHalo, false)"
  - "SetDynamicColor(X, If(inRes == 1, 0.02, 0.86), If(inRes == 1, 0.59, 0.15), If(inRes == 1, 0.41, 0.15))"
  - "SetPointSize(X, 7)"
  - "SetCaption(X, \"x\")"
  - "SetLabelMode(X, 3)"
  - "lblU = Text(\"U\", (-4.22, 2.38), false, true)"
  - "lblA = Text(\"A\", (-2.75, 1.98), false, true)"
  - "lblB = Text(\"B\", (2.42, 1.98), false, true)"
  - "lblM1 = Text(\"A \\cap B\", (-0.55, -2.42), false, true)"
  - "lblM2 = Text(\"A \\cup B\", (-0.55, -2.42), false, true)"
  - "lblM3 = Text(\"A \\setminus B\", (-0.72, -2.42), false, true)"
  - "lblM4 = Text(\"A \\triangle B\", (-0.65, -2.42), false, true)"
  - "SetColor(lblU, \"#475569\")"
  - "SetColor(lblA, \"#1d4ed8\")"
  - "SetColor(lblB, \"#b91c1c\")"
  - "SetColor(lblM1, \"#1d4ed8\")"
  - "SetColor(lblM2, \"#0f766e\")"
  - "SetColor(lblM3, \"#b45309\")"
  - "SetColor(lblM4, \"#6d28d9\")"
  - "SetConditionToShowObject(lblM1, mode == 1)"
  - "SetConditionToShowObject(lblM2, mode == 2)"
  - "SetConditionToShowObject(lblM3, mode == 3)"
  - "SetConditionToShowObject(lblM4, mode == 4)"

# --- LAB-ENHANCED-START ---
bounds: [-4.9, 4.9, -3.25, 3.25]
summary: 'نمایش تعاملی نمودار ون با نقطهٔ آزمون قابل‌جابه‌جایی x برای اشتراک، اجتماع، تفاضل و تفاضل متقارن'
watch: ["mode", "inA", "inB", "inRes"]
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
  - label: 'عضویت نقطهٔ آزمون $x$'
    vars: ["inA", "inB", "inRes"]
    cases:
      - { when: 'inA == 1 && inB == 1 && inRes == 1', text: '$x \in A, x \in B \implies x \in$ نتیجه ✓' }
      - { when: 'inA == 1 && inB == 1 && inRes == 0', text: '$x \in A, x \in B \implies x \notin$ نتیجه ✗' }
      - { when: 'inA == 1 && inB == 0 && inRes == 1', text: '$x \in A, x \notin B \implies x \in$ نتیجه ✓' }
      - { when: 'inA == 1 && inB == 0 && inRes == 0', text: '$x \in A, x \notin B \implies x \notin$ نتیجه ✗' }
      - { when: 'inA == 0 && inB == 1 && inRes == 1', text: '$x \notin A, x \in B \implies x \in$ نتیجه ✓' }
      - { when: 'inA == 0 && inB == 1 && inRes == 0', text: '$x \notin A, x \in B \implies x \notin$ نتیجه ✗' }
      - { when: 'inA == 0 && inB == 0 && inRes == 0', text: '$x \notin A, x \notin B \implies x \notin$ نتیجه ✗' }
  - label: 'شرط منطقی عضویت'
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
    note: 'نقطه‌هایی که دقیقاً در یکی از دو مجموعهٔ $A$ یا $B$ قرار دارند (ناحیهٔ اشتراک حذف می‌شود).'
poe:
  prompt: 'هنگام گذار از اجتماع $A \cup B$ به تفاضل متقارن $A \triangle B$ کدام ناحیه حذف می‌شود؟'
  type: choice
  expected: 'inter'
  options:
    - { value: 'inter', label: 'فقط ناحیهٔ اشتراک $A \cap B$' }
    - { value: 'diffA', label: 'ناحیهٔ $A \setminus B$' }
    - { value: 'both', label: 'هر دو هلال بیرونی $A \setminus B$ و $B \setminus A$' }
  revealNote: 'تفاضل متقارن برابر $(A \cup B) \setminus (A \cap B)$ است؛ پس نقطهٔ $x$ در ناحیهٔ مشترک از $A \triangle B$ بیرون می‌ماند.'
missions:
  - id: sym-check
    title: 'آزمون حذف اشتراک در $A \triangle B$'
    prompt: 'عملیات را روی تفاضل متقارن ($A \triangle B$) قرار دهید و ببینید هالهٔ نقطهٔ $x$ درون اشتراک چگونه قرمز می‌شود.'
    check: "mode == 4"
    success: 'عالی! نقطهٔ $x \in A \cap B$ دیگر عضو $A \triangle B$ نیست.'
  - id: drag-diff
    title: 'کشف ناحیهٔ $A \setminus B$'
    prompt: 'حالت $A \setminus B$ را فعال کنید و نقطهٔ $x$ را با ماوس به هلال چپ ($A \setminus B$) بکشید تا هاله سبز شود.'
    check: "mode == 3 && inRes == 1"
    success: 'درست! در هلال چپ، $x \in A \land x \notin B$ برقرار است.'
# --- LAB-ENHANCED-END ---
caption: 'نمودار ون تعاملی با نقطهٔ آزمون قابل‌جابه‌جایی $x$ برای بررسی عضویت در $A \cap B$، $A \cup B$، $A \setminus B$ و $A \triangle B$'
explain:
  - text: 'ناحیهٔ هم‌پوشانی: $x \in A$ و $x \in B$ هم‌زمان برقرارند.'
    color: '#2563eb'
    style: square
    tag: 'اشتراک'
    when: 'mode == 1'
    set: { mode: 1 }
  - text: 'کل اجتماع دو دایره: $x \in A$ یا $x \in B$ (یا هر دو).'
    color: '#0d9488'
    style: square
    tag: 'اجتماع'
    when: 'mode == 2'
    set: { mode: 2 }
  - text: 'بخش‌هایی از $A$ که عضو $B$ نیستند ($x \in A \land x \notin B$).'
    color: '#d97706'
    style: square
    tag: 'تفاضل'
    when: 'mode == 3'
    set: { mode: 3 }
  - text: 'اجتماع دو هلال غیرمشترک: $(A \setminus B) \cup (B \setminus A)$.'
    color: '#7c3aed'
    style: square
    tag: 'متقارن'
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
