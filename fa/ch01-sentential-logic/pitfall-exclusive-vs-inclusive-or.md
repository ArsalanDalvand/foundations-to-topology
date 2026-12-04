---
uid: MK-FPKDY1
kind: pitfall
subtype: misconception
slug: pitfall-exclusive-vs-inclusive-or
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:2acef941ac0d"
translators:
  - "process:ai-translator/2.0"
title_fa: "دام یای شمولی و یای طردی"
title_en: "Pitfall - Exclusive vs Inclusive Or"
aliases: []
slogan_fa: "تمایز میان یای شمولی در منطق ریاضی و یای طردی در زبان روزمره"
slogan_en: "Pitfall - Exclusive vs Inclusive Or"
msc_primary: '03B05'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: understand
bloom_knowledge: conceptual
dok: 2
sources:
  - velleman-3e#Sec1.1:p10-13
  - velleman-3e#Sec1.2:p15-16
  - velleman-3e#Sec1.2:p20
  - velleman-3e#Sec1.2:p24
authors:
  - human:arsalan-dalvand
created: '2026-12-03T20:06:37Z'
updated: '2026-12-03T20:06:37Z'
rel_requires:
  - basic-logical-connectives
  - de-morgans-and-algebraic-logic-laws
tags:
  - منطق_گزاره‌ای
  - دام_آموزشی
---

:::pitfall[برداشت نادرست از «یا» به معنای «اما نه هر دو»]{#pitfall}
* **برداشت نادرست رایج:** در زبان روزمره گاهی واژهٔ «یا» حالت برقراری هم‌زمان هر دو گزاره را کنار می‌گذارد؛ بنابراین بسیاری به اشتباه می‌پندارند وقتی $P$ و $Q$ هر دو درست‌اند، $P \lor Q$ باید نادرست باشد.
* **ریشهٔ خطا:** واژهٔ «یا» دو معنا دارد. در ریاضیات، مگر آنکه خلافش تصریح شود، «یا» همواره به معنای **یای شمولی** (inclusive or) است و نماد $\lor$ شمولی است.
:::

---

## ۱. دو معنای واژهٔ «یا»

**یای شمولی** به معنای «$P$ یا $Q$، یا هر دو» است، در حالی که **یای طردی (مانع جمع)** (exclusive or) به معنای «$P$ یا $Q$، اما نه هر دو» است. این دو رابط تنها در آخرین ردیف جدول ارزش، که $P$ و $Q$ هر دو درست‌اند، تفاوت دارند:

| $P$ | $Q$ | $P \lor Q$ (شمولی) | $P + Q$ (طردی) |
| :-: | :-: | :-: | :-: |
| F | F | F | F |
| F | T | T | T |
| T | F | T | T |
| T | T | T | F |

بیان یای طردی به نمادهای بیشتری نیاز دارد. وِلمن در تمرین ۳ بخش ۱.۲ نماد $P + Q$ را به معنای «$P$ یا $Q$، اما نه هر دو» تعریف می‌کند و فرمول هم‌ارز آن را صرفاً با $\land$، $\lor$ و $\neg$ می‌خواهد. در مثال ۱.۲.۳(۱)، $L \lor S$ به معنای «جان یا خوش‌شانس است یا باهوش (یا هر دو)» است؛ بنابراین دانستن $S$ هرگز $\neg L$ را نتیجه نمی‌دهد.

---

## ۲. راهکار پیشگیری

1. هرگاه در ریاضیات با واژهٔ «یا» مواجه می‌شوید، حالت «یا هر دو» را نیز مجاز بدانید، مگر آنکه خلاف آن تصریح شده باشد.
2. هرگاه به معنای «اما نه هر دو» نیاز دارید، آن را صریحاً به صورت $(B \land \neg J) \lor (J \land \neg B)$ بنویسید (مثال ۱.۱.۲(۳)).
3. همواره ردیفی از جدول ارزش را که در آن هر دو گزاره درست‌اند بازبینی کنید.

:::quick-check[آیا در ریاضیات، فصل دو گزاره هنگامی که هر دو درست باشند درست است؟]{answer="true"}
بله. مگر آنکه خلافش تصریح شود، «یا» در ریاضیات شمولی است؛ بنابراین وقتی $P$ و $Q$ هر دو درست باشند، $P \lor Q$ نیز درست است (شکل ۱.۴).
:::

همچنین بنگرید به [[basic-logical-connectives|رابط‌های منطقی پایه]] و [[de-morgans-and-algebraic-logic-laws|قوانین دمورگان و جبر منطق]].
