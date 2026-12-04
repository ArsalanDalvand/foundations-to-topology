---
uid: MK-CZ3WHW
kind: assertion
subtype: identity
slug: conditional-laws
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:fb76a34d9820"
translators:
  - "process:ai-translator/2.0"
title_fa: قوانین شرطی
title_en: Conditional Laws
aliases:
  - هم‌ارزی‌های گزاره شرطی
slogan_fa: 'بازنویسی گزارهٔ شرطی بر حسب فصل، عطف و نقیض'
slogan_en: 'Rewriting a conditional using disjunction, conjunction, and negation'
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
  - velleman-3e#Sec1.5:p48-49
authors:
  - human:arsalan-dalvand
created: '2026-12-03T20:06:37Z'
updated: '2026-12-03T20:06:37Z'
rel_depends_sig:
  - conditional-connective
  - logical-equivalence
rel_requires:
  - conditional-connective
  - de-morgans-and-algebraic-logic-laws
tags:
  - منطق_گزاره‌ای
  - قوانین_شرطی
---

:::abstract[پیام اصلی و شهود]
قوانین شرطی، گزارهٔ $P \to Q$ را صرفاً بر حسب $\neg$، $\lor$ و $\land$ بیان می‌کنند. این قوانین امکان می‌دهند هر فرمول شرطی را به‌صورت جبری با قوانین دمورگان و پخش‌پذیری ساده کنیم و همچنین روشن می‌کنند که در برهان‌ها چگونه باید گزاره‌های شرطی را نفی کرد.
:::

---

## ۱. بیان صوری

:::theorem[قوانین شرطی]{#statement}
برای هر دو گزارهٔ :hyp[$P$ و $Q$]{#H1}، گزارهٔ شرطی $P \to Q$ در :goal[هم‌ارزی‌های منطقی]{#G} زیر صدق می‌کند (ولمن، ص ۴۸–۴۹):

$$
P \to Q \equiv \neg P \lor Q, \qquad P \to Q \equiv \neg(P \land \neg Q).
$$
:::

---

## ۲. تفسیرها در زبان روزمره (ولمن، ص ۴۸–۴۹)

* **صورت فصلی ($\neg P \lor Q$):** هشدار آموزگار که می‌گوید «در انجام تکالیفت کوتاهی نمی‌کنی، یا در درس مردود می‌شوی» صورت $\neg P \lor Q$ دارد و همان گزارهٔ شرطی «اگر در انجام تکالیفت کوتاهی کنی، آنگاه در درس مردود می‌شوی» ($P \to Q$) را می‌رساند. با جایگذاری $\neg P$ به‌جای $P$ نیز $\neg P \to Q \equiv P \lor Q$ به دست می‌آید («یا جان به فروشگاه رفته، یا تخم‌مرغ نداریم»).
* **صورت نقیض عطف ($\neg(P \land \neg Q)$):** گزارهٔ «اگر قرار باشد باران ببارد، چترم را برمی‌دارم» بیان می‌کند که بدون چتر در باران گیر نخواهم افتاد؛ یعنی $\neg(P \land \neg Q)$.

---

## ۳. برهان

:::proof[برهان با جدول ارزش و جبر منطق]{foldable}
نخست، شکل ۱.۱۸ ولمن جدول ارزش $\neg P \lor Q$ را محاسبه می‌کند:

| $P$ | $Q$ | $\neg P \lor Q$ |
| :---: | :---: | :---: |
| نادرست | نادرست | درست |
| نادرست | درست | درست |
| درست | نادرست | نادرست |
| درست | درست | درست |

این ستون در تمامی سطرها با جدول ارزش $P \to Q$ در [[conditional-connective|رابط شرطی]] (شکل ۱.۱۷) یکسان است؛ بنابراین $P \to Q \equiv \neg P \lor Q$ ثابت می‌شود.

دوم، با به‌کارگیری قوانین جبری [[de-morgans-and-algebraic-logic-laws|قوانین دمورگان و جبر منطق]] (ولمن، ص ۴۸)، به‌ترتیب از قانون اول شرطی، قانون نقیض مضاعف و قانون دمورگان نتیجه می‌گیریم:

$$
\begin{aligned}
P \to Q &\equiv \neg P \lor Q \\
&\equiv \neg P \lor \neg\neg Q \\
&\equiv \neg(P \land \neg Q).
\end{aligned}
$$
:::
