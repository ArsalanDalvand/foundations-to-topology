---
uid: MK-TYFK95
kind: technique
subtype: proof_strategy
slug: strategy-proof-by-contrapositive
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:4a2fae5a6a71"
translators:
  - "process:ai-translator/2.0"
title_fa: استراتژی برهان به عکس نقیض
title_en: Proof by Contrapositive Strategy
aliases: []
slogan_fa: 'اثبات هدف شرطی از راه فرض نقیض تالی و استنتاج نقیض مقدم'
slogan_en: 'Proving a conditional goal by assuming the negated consequent and proving the negated antecedent'
msc_primary: '03B05'
tracks:
- pure_university
- cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: apply
bloom_knowledge: procedural
dok: 2
sources:
- velleman-3e#Sec3.1:p96-98
authors:
- human:arsalan-dalvand
created: '2026-12-03T20:37:01Z'
updated: '2026-12-03T20:37:01Z'
rel_requires:
- givens-goal-proof-framework
- contrapositive-law
tags:
- استراتژی‌های_برهان
- عکس_نقیض
- برهان_شرطی
- proof-strategies
- contrapositive
- conditional-proof
---

:::abstract[ایدهٔ اصلی و زمان کاربرد]
از آنجا که هر گزارهٔ شرطی $P \to Q$ با **عکس نقیض** (contrapositive) خود یعنی $\neg Q \to \neg P$ هم‌ارز منطقی است ([[contrapositive-law|قانون عکس نقیض]])، می‌توان هدف شرطی $P \to Q$ را با فرض نادرستی $Q$ و اثبات نادرستی $P$ ثابت کرد. هرگاه $\neg Q$ نسبت به $P$ اهرم جبری یا ساختاری کارآمدتری در اختیار بگذارد، از **برهان به عکس نقیض** (proof by contrapositive) بهره می‌بریم (وِلمن، §۳.۱، ص ۹۶–۹۸).
:::

---

## ۱. نشانه‌های آغازگر و شیوه‌نامهٔ اجرا

هرگاه در اثبات هدف $P \to Q$ یکی از شرایط زیر رخ دهد، تغییر مسیر از برهان مستقیم ([[givens-goal-proof-framework|چارچوب مفروض‌ها و هدف در برهان]]) به برهان به عکس نقیض سودمند است:

1. **نشانهٔ ۱ (نقیض کارآمد):** نقیض تالی یعنی $\neg Q$ به شرطی ایجابی و ساده تبدیل می‌شود (برای نمونه، $\neg(c \le 0)$ به صورت $c > 0$ درمی‌آید).
2. **نشانهٔ ۲ (مقدمِ دست‌وپاگیر):** فرض مستقیم $P$ به حالت‌بندی‌های ناخواسته می‌انجامد یا هیچ گام جبریِ سرراستی به سوی $Q$ نمی‌گشاید.
3. **اصل آزمون و خطا:** وقتی چند استراتژی برای هدف $P \to Q$ در دسترس است، ریاضی‌دان یکی را می‌آزماید و اگر به بن‌بست رسید، به سراغ دیگری می‌رود (وِلمن، ص ۹۸).

::::split{ratio="50:50"}
:::pane
**پیش از به‌کارگیری استراتژی:**

* **مفروض‌ها:** مفروض‌های موجود
* **هدف:** $P \to Q$
:::

:::pane
**پس از به‌کارگیری استراتژی:**

* **مفروض‌ها:** مفروض‌های موجود، $\neg Q$
* **هدف:** $\neg P$
:::
::::

:::note[قالب برهان نهایی (وِلمن، ص ۹۷)]
عکس نقیض را ثابت می‌کنیم. فرض کنید $Q$ نادرست باشد.
[برهانِ $\neg P$ در اینجا می‌آید.]
بنابراین $P \to Q$.
:::

گرچه نمادهای منطقی مانند $\to$ و $\neg$ چرک‌نویس استراتژی را فشرده و روشن می‌کنند، در نگارش برهان نهایی باید تا حد ممکن از جمله‌های طبیعی و رسای فارسی بهره برد (وِلمن، ص ۹۸).

---

## ۲. نمونهٔ حل‌شدهٔ کانونی

نمونهٔ کامل کتاب درسی برای این استراتژی — شامل چرک‌نویس استراتژی (جدول مفروض‌ها و هدف) و برهان صوری گام‌به‌گام برای گزارهٔ *اگر $ac \le bc$ آنگاه $c \le 0$* به شرط $a > b$ (وِلمن، §۳.۱، مثال ۳.۱.۳، ص ۹۷) — در [[theorem-contrapositive-real-inequality|قضیهٔ نامساوی حقیقی با عکس نقیض]] و [[proof-contrapositive-real-inequality|برهان قضیهٔ نامساوی حقیقی با عکس نقیض]] آمده است.

در آن برهان، فرض مستقیم $ac \le bc$ تقسیم بر $c$ را پرخطر می‌کند زیرا $c$ می‌تواند صفر یا منفی باشد؛ در حالی که فرض $\neg(c \le 0)$ بی‌درنگ $c > 0$ را به دست می‌دهد و ضرب آن در $a > b$ نتیجه را در یک گام می‌سازد.

---

## ۳. مرزهای کاربرد و دام‌های رایج

:::warning[عکس شرطی را به جای عکس نقیض ثابت نکنید]
عکس نقیض $\neg Q \to \neg P$ با $P \to Q$ هم‌ارز منطقی است، اما **عکس** (converse) آن یعنی $Q \to P$ چنین نیست (بنگرید به [[pitfall-affirming-the-consequent|دام تصدیق تالی]]). اگر نه برهان مستقیم و نه عکس نقیض راه به جایی نبرد، به سراغ [[strategy-reexpressing-negations-and-contradiction|استراتژی بازنویسی نقیض و برهان خلف]] بروید تا هم $P$ و هم $\neg Q$ را فرض کنید و به تناقض برسید.
:::
