---
uid: MK-QWFH8Q
kind: concept
subtype: role_concept
slug: logical-equivalence
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:2b723b2369a7"
translators:
  - "process:ai-translator/2.0"
title_fa: هم‌ارزی منطقی
title_en: Logical Equivalence
aliases:
  - هم‌ارزی گزاره‌ها
  - فرمول‌های هم‌ارز
slogan_fa: دو فرمول با جدول ارزش یکسان و قاعدهٔ جایگذاری هم‌ارزها
slogan_en: Logical Equivalence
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
  - velleman-3e#Sec1.2:p18-20
  - velleman-3e#Sec1.2:p22
authors:
  - human:arsalan-dalvand
created: '2026-12-03T20:06:37Z'
updated: '2026-12-03T20:06:37Z'
rel_requires:
  - truth-tables-and-tautologies
tags:
  - منطق_گزاره‌ای
  - هم‌ارزی_منطقی
---

:::abstract[جدول ارزش یکسان، معنای یکسان]
دو فرمول با ظاهر متفاوت می‌توانند دقیقاً یک معنا را بیان کنند. هم‌ارزی منطقی (logical equivalence) به ما امکان می‌دهد یک مقدمهٔ پیچیده را با صورت ساده‌تری جایگزین کنیم؛ چنان‌که در تحلیل ولمن از استدلال «باهوش و خوش‌شانس» می‌بینیم.
:::

---

## ۱. تعریف

:::definition[فرمول‌های هم‌ارز]{#definition}
دو فرمول :cloze[هم‌ارز منطقی]{hint="همواره دارای ارزش راستی یکسان"} هستند هرگاه صرف‌نظر از اینکه حروف نمایندهٔ چه گزاره‌هایی باشند و ارزش راستی آن گزاره‌ها چه باشد، همواره ارزش راستی یکسانی داشته باشند. به زبان جدول ارزش، ستون‌های آن‌ها عیناً یکسان است. این رابطه را با نماد $\equiv$ نشان می‌دهیم.
:::

---

## ۲. مثال: خواندن یک هم‌ارزی از جدول ارزش

در مثال ۱.۲.۳(۱) ولمن، فرمول $(\neg S \land L) \lor S$ تنها هنگامی نادرست است که هر دو گزارهٔ $S$ و $L$ نادرست باشند، و در سایر حالت‌ها درست است:

| $S$ | $L$ | $(\neg S \land L) \lor S$ | $L \lor S$ |
| :-: | :-: | :-: | :-: |
| نادرست | نادرست | نادرست | نادرست |
| نادرست | درست | درست | درست |
| درست | نادرست | درست | درست |
| درست | درست | درست | درست |

بنابراین $(\neg S \land L) \lor S \equiv L \lor S$. این مقدمه صرفاً می‌گوید جان خوش‌شانس است یا باهوش (یا هر دو). همین نکته روشن می‌کند چرا استدلال «جان باهوش است، بنابراین خوش‌شانس نیست» نامعتبر است.

---

## ۳. جایگذاری

ولمن دو پیامد مهم را بیان می‌کند:

* هر حرف در یک هم‌ارزی را می‌توان با فرمولی پیچیده‌تر جایگزین کرد و حاصل همچنان یک هم‌ارزی خواهد بود.
* اگر دو فرمول هم‌ارز باشند، می‌توان یکی را درون هر عبارتی به‌جای دیگری قرار داد و دو عبارت حاصل با هم هم‌ارز خواهند بود.

:::quick-check[آیا نقیض یک ترکیب عطفی با عطف نقیض‌ها هم‌ارز است؟]{answer="false"}
خیر. بنا بر مثال ۱.۲.۴ ولمن، هنگامی که $P$ درست و $Q$ نادرست باشد، $\neg(P \land Q)$ درست است اما $\neg P \land \neg Q$ نادرست است.
:::

برای فهرست معیار هم‌ارزی‌ها، [[de-morgans-and-algebraic-logic-laws|قوانین دمورگان و جبر منطق]] را ببینید.
