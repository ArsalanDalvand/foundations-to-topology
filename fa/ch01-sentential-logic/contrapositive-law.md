---
uid: MK-XYNYN4
kind: assertion
subtype: identity
slug: contrapositive-law
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:63d3ffa9c429"
translators:
  - "process:ai-translator/2.0"
title_fa: قانون عکس نقیض
title_en: Contrapositive Law
aliases:
  - هم‌ارزی عکس نقیض
slogan_fa: 'هم‌ارزی گزارهٔ شرطی با عکس نقیض و تمایز آن از عکس'
slogan_en: 'Equivalence of a conditional with its contrapositive, contrasted with its converse'
msc_primary: '03B05'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: understand
bloom_knowledge: conceptual
dok: 2
verification_tier: L0_schema
sources:
  - velleman-3e#Sec1.5:p51-52
authors:
  - human:arsalan-dalvand
created: '2026-12-03T20:06:37Z'
updated: '2026-12-03T20:06:37Z'
rel_depends_sig:
  - conditional-connective
  - logical-equivalence
rel_requires:
  - conditional-connective
  - conditional-laws
tags:
  - منطق_گزاره‌ای
  - عکس_نقیض
---

:::abstract[پیام اصلی و شهود]
وارونه کردن یک گزارهٔ شرطی $P \to Q$ برای ساختن عکس (converse) آن $Q \to P$ معنای گزاره را تغییر می‌دهد؛ اما وارونه و هم‌زمان نفی کردن هر دو جزء، عکس نقیض (contrapositive) آن $\neg Q \to \neg P$ را می‌سازد که با $P \to Q$ هم‌ارز منطقی است. این هم‌ارزی بنیان برهان به عکس نقیض را شکل می‌دهد.
:::

---

## ۱. بیان صوری

:::theorem[قانون عکس نقیض]{#statement}
برای هر دو گزارهٔ :hyp[$P$ و $Q$]{#H1}، گزارهٔ شرطی $P \to Q$ :goal[با عکس نقیض خود هم‌ارز منطقی است]{#G} (ولمن، ص ۵۱):

$$
P \to Q \equiv \neg Q \to \neg P.
$$
:::

---

## ۲. عکس نقیض در برابر عکس

* **عکس نقیض ($\neg Q \to \neg P$):** با $P \to Q$ هم‌ارز است. برای نمونه (ولمن، ص ۵۱)، «اگر جان چکی را که نوشته‌ام نقد کرده باشد، آنگاه حساب بانکی من بیش از موجودی برداشت شده است» دقیقاً همان معنای «اگر حساب بانکی من بیش از موجودی برداشت نشده باشد، آنگاه جان چک مرا نقد نکرده است» را دارد.
* **عکس ($Q \to P$):** با $P \to Q$ هم‌ارز نیست. اشتباه گرفتن گزارهٔ شرطی با عکس آن مستقیماً به مغالطه‌ای می‌انجامد که در [[pitfall-affirming-the-consequent|دام تصدیق تالی]] بررسی شده است.

---

## ۳. برهان

:::proof[اثبات جبری]{foldable}
با به‌کارگیری [[conditional-laws|قوانین شرطی]] و [[de-morgans-and-algebraic-logic-laws|قوانین دمورگان و جبر منطق]]، به‌ترتیب از قانون شرطی، قانون نقیض مضاعف، قانون جابه‌جایی و بار دیگر قانون شرطی نتیجه می‌گیریم:

$$
\begin{aligned}
\neg Q \to \neg P &\equiv \neg\neg Q \lor \neg P \\
&\equiv Q \lor \neg P \\
&\equiv \neg P \lor Q \\
&\equiv P \to Q.
\end{aligned}
$$
:::

---

## ۴. سنجش درک مطلب (مثال ۱.۵.۲ ولمن)

```quiz
prompt: 'در مثال ۱.۵.۲ ولمن، فرض کنید $R$ نشانهٔ «باران می‌بارد»، $S$ نشانهٔ «برف می‌بارد» و $C$ نشانهٔ «مسابقه لغو شده است» باشد. کدام گزاره با گزارهٔ ۱ یعنی $(R \lor S) \to C$ هم‌ارز منطقی نیست؟'
options:
  - text: 'گزارهٔ ۲: $\neg C \to (\neg R \land \neg S)$ («اگر مسابقه لغو نشده باشد، آنگاه نه باران می‌بارد و نه برف.»)'
    correct: false
    feedback: 'بنا بر قانون دمورگان، این گزاره با $\neg C \to \neg(R \lor S)$ هم‌ارز است که عکس نقیض گزارهٔ ۱ و بنابراین با آن هم‌ارز است.'
  - text: 'گزارهٔ ۳: $C \to (R \lor S)$ («اگر مسابقه لغو شده باشد، آنگاه یا باران می‌بارد یا برف.»)'
    correct: true
    feedback: 'درست است! گزارهٔ ۳ عکس گزارهٔ ۱ است که با آن هم‌ارز نیست (عکس نقیض خود آن گزارهٔ ۵ یعنی $\neg(R \lor S) \to \neg C$ است).'
  - text: 'گزارهٔ ۴: $(R \to C) \land (S \to C)$ («اگر باران ببارد مسابقه لغو شده است، و اگر برف ببارد مسابقه لغو شده است.»)'
    correct: false
    feedback: 'بنا بر قوانین شرطی، پخش‌پذیری و دمورگان داریم $(R \to C) \land (S \to C) \equiv (\neg R \land \neg S) \lor C \equiv (R \lor S) \to C$.'
```
