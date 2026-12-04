---
uid: MK-RSA4NF
kind: pitfall
subtype: misconception
slug: pitfall-vacuous-truth
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:9cc995f9225e"
translators:
  - "process:ai-translator/2.0"
title_fa: "دام درستیِ تهی"
title_en: "Pitfall - Vacuous Truth"
aliases: []
slogan_fa: "چرا گزارهٔ شرطی با مقدم نادرست همیشه درست است"
slogan_en: "Why a conditional with a false antecedent is always true"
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
  - velleman-3e#Sec1.5:p46-50
authors:
  - human:arsalan-dalvand
created: '2026-12-03T20:06:37Z'
updated: '2026-12-03T20:06:37Z'
rel_requires:
  - conditional-connective
tags:
  - منطق_گزاره‌ای
  - دام_آموزشی
  - درستی_تهی
---

:::pitfall[بدفهمی — نادرست بودن مقدم، گزارهٔ شرطی را نادرست می‌کند]{#pitfall}
* **خطای رایج:** این پندار که هرگاه **مقدم** (antecedent) $P$ نادرست باشد، گزارهٔ شرطی $P \to Q$ باید نادرست (یا بی‌معنا) باشد؛ به‌ویژه هنگامی که $P$ نادرست و $Q$ درست است.
* **ریشهٔ خطا:** تلقی کردن $P \to Q$ به‌عنوان یک ادعای علی به‌جای یک تعهد ارزش‌تابعی مبنی بر اینکه $P$ هرگز بدون $Q$ رخ نمی‌دهد (یعنی $\neg(P \land \neg Q)$).
:::

---

## ۱. بررسی عینی وِلمن (صص ۴۶–۴۸)

گزارهٔ ریاضی «اگر $x > 2$ آنگاه $x^2 > 4$» را در نظر بگیرید و آن را به صورت $P(x) \to Q(x)$ بنویسید که $P(x)$ همان $x > 2$ و $Q(x)$ همان $x^2 > 4$ است. این گزارهٔ شرطی باید برای هر عدد حقیقی $x$ درست باشد. آزمودن سه مقدار، ردیف‌های ۱ و ۲ جدول ارزش در [[conditional-connective|رابط شرطی]] را ناگزیر می‌سازد:

| مقدار آزمون | $P(x): x > 2$ | $Q(x): x^2 > 4$ | ردیف جدول ارزش | ارزش لازم برای $P(x) \to Q(x)$ |
| :---: | :---: | :---: | :--- | :---: |
| $x = 3$ | T ($3 > 2$) | T ($9 > 4$) | ردیف ۴ ($T \to T$) | T |
| $x = 1$ | F ($1 < 2$) | F ($1 < 4$) | ردیف ۱ ($F \to F$) | T |
| $x = -5$ | F ($-5 < 2$) | T ($25 > 4$) | ردیف ۲ ($F \to T$) | T |

هیچ عدد حقیقی $x$ در ردیف ۳ ($T \to F$) قرار نمی‌گیرد، زیرا هرگز نمی‌توان هم‌زمان $x > 2$ و $x^2 \le 4$ داشت. بیان اینکه «$P(x) \to Q(x)$ همواره درست است» دقیقاً یعنی ردیف ۳ هرگز رخ نمی‌دهد؛ بدین سبب گزارهٔ شرطی با مقدم نادرست دارای **درستیِ تهی (بی‌موضوع)** (vacuous truth) است.

---

## ۲. چرا تغییر دادن ردیف ۱ استنتاج را برهم می‌زند (وِلمن، صص ۴۹–۵۰)

اگر به‌جای این قرارداد، ارزش $F \to F$ را $F$ بگذاریم، آنگاه از تک‌مقدمهٔ $P \to Q$، گزارهٔ $Q$ در هر دو ردیف باقی‌مانده‌ای که $P \to Q$ درست است (ردیف‌های ۲ و ۴) درست می‌شود. در این صورت می‌توانستیم تنها از «اگر جان به فروشگاه نرفته باشد، تخم‌مرغ نداریم» نتیجه بگیریم «تخم‌مرغ نداریم»، بی‌آنکه بدانیم جان به فروشگاه رفته است یا نه.

:::quick-check[درست یا نادرست: برای $x = -5$، گزارهٔ شرطی «اگر $x > 2$ آنگاه $x^2 > 4$» درست است.]{answer="true"}
درست است. چون مقدم شرط یعنی $-5 > 2$ نادرست است، گزارهٔ شرطی به‌صورت تهی درست است (گذشته از اینکه تالی یعنی $(-5)^2 = 25 > 4$ هم در اینجا درست است).
:::
