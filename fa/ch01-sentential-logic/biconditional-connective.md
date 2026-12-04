---
uid: MK-56TX5Q
kind: concept
subtype: type_concept
slug: biconditional-connective
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:4de85a9bad58"
translators:
  - "process:ai-translator/2.0"
title_fa: رابط دوشرطی
title_en: The Biconditional Connective
aliases:
  - گزاره دوشرطی
  - اگر و تنها اگر
slogan_fa: 'ترکیب دو شرطی هم‌زمان با معنای اگر و تنها اگر'
slogan_en: 'Combining a conditional and its converse into if and only if'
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
  - velleman-3e#Sec1.5:p53-55
authors:
  - human:arsalan-dalvand
created: '2026-12-03T20:06:37Z'
updated: '2026-12-03T20:06:37Z'
rel_requires:
  - conditional-connective
  - contrapositive-law
tags:
  - منطق_گزاره‌ای
  - دوشرطی
---

:::abstract[انگیزه و شهود]
از آنجا که گزارهٔ شرطی $P \to Q$ و عکس آن $Q \to P$ هم‌ارز نیستند، در ریاضیات رابط دوشرطی (biconditional) با نماد $\leftrightarrow$ معرفی می‌شود تا برقراری هم‌زمان هر دو جهت را بیان کند. این رابط توصیف‌های دقیق و هم‌ارز («اگر و تنها اگر») را صورت‌بندی می‌کند.
:::

---

## ۱. تعریف صوری و جدول ارزش

:::definition[رابط دوشرطی]{#definition}
برای گزاره‌های $P$ و $Q$، :cloze[گزارهٔ دوشرطی]{hint="نام گزاره شرطی دوطرفه"} $P \leftrightarrow Q$ کوتاه‌شدهٔ ترکیب عطفی زیر است:

$$
(P \to Q) \land (Q \to P).
$$

بنا بر [[contrapositive-law|قانون عکس نقیض]]، گزارهٔ $P \leftrightarrow Q$ همچنین با $(P \to Q) \land (\neg P \to \neg Q)$ هم‌ارز منطقی است. جدول ارزش آن (شکل ۱.۲۱ ولمن) نشان می‌دهد که این گزاره دقیقاً زمانی درست است که $P$ و $Q$ ارزش راستی یکسانی داشته باشند:

| $P$ | $Q$ | $P \leftrightarrow Q$ |
| :---: | :---: | :---: |
| نادرست | نادرست | درست |
| نادرست | درست | نادرست |
| درست | نادرست | نادرست |
| درست | درست | درست |

:::

---

## ۲. بیان‌های معیار و هشدار زبان روزمره

از آنجا که $Q \to P$ به‌صورت «$P$ اگر $Q$» و $P \to Q$ به‌صورت «$P$ تنها اگر $Q$» خوانده می‌شود، گزارهٔ دوشرطی $P \leftrightarrow Q$ به سه شیوهٔ معیار بیان می‌شود (ولمن، ص ۵۴):

* «$P$ اگر و تنها اگر $Q$»
* «$P$ :cloze[آنگاه و تنها آنگاه که]{hint="عبارت معادل اگر و تنها اگر"} $Q$»
* «$P$ شرط لازم و کافی برای $Q$ است»

در زبان روزمره، گویندگان غالباً هنگام گفتن «اگر»، منظورشان «اگر و تنها اگر» است؛ برای نمونه، وقتی والدی می‌گوید «اگر شام خود را نخوری، دسر نخواهی داشت»، ضمنی می‌رساند که خوردن شام به دریافت دسر می‌انجامد (ولمن، ص ۵۵). در ریاضیات این درهم‌آمیزی هرگز پذیرفتنی نیست: هیچ گزارهٔ شرطی «اگر–آنگاه» را به‌عنوان دوشرطی تفسیر نکنید.

---

## ۳. مثال حل‌شده (مثال ۱.۵.۴ ولمن)

1. جملهٔ «مسابقه لغو خواهد شد اگر و تنها اگر باران یا برف ببارد» به $C \leftrightarrow (R \lor S)$ ترجمه می‌شود؛ در اینجا $C$ نشانهٔ «مسابقه لغو خواهد شد»، $R$ نشانهٔ «باران می‌بارد» و $S$ نشانهٔ «برف می‌بارد» است.
2. جملهٔ «حضور دست‌کم ده نفر شرط لازم و کافی برای برگزاری سخنرانی است» به $T \leftrightarrow L$ ترجمه می‌شود.
3. جملهٔ «اگر جان به فروشگاه رفته باشد تخم‌مرغ داریم، و اگر نرفته باشد نداریم» در ترجمهٔ مستقیم برابر با $(S \to E) \land (\neg S \to \neg E)$ است که با $S \leftrightarrow E$ هم‌ارز است.

:::quick-check[درست یا نادرست: هنگامی که هر دو گزارهٔ $P$ و $Q$ نادرست باشند، گزارهٔ دوشرطی $P \leftrightarrow Q$ درست است.]{answer="true"}
درست است. گزارهٔ دوشرطی $P \leftrightarrow Q$ هرگاه $P$ و $Q$ ارزش راستی یکسانی داشته باشند (هر دو درست یا هر دو نادرست) ارزش درست می‌گیرد.
:::
