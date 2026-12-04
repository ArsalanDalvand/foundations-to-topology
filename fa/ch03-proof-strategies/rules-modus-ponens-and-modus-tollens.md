---
uid: MK-9NS35R
kind: technique
subtype: proof_strategy
slug: rules-modus-ponens-and-modus-tollens
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:72c439c531a5"
translators:
  - "process:ai-translator/2.0"
title_fa: قواعد قیاس استثنایی (وضع مقدم) و قیاس دفع (رفع تالی)
title_en: Modus Ponens and Modus Tollens Rules
aliases:
  - قواعد وضع مقدم و رفع تالی
  - قیاس استثنایی و قیاس دفع
slogan_fa: 'استنتاج از مفروض‌های شرطی با قواعد قیاس استثنایی، قیاس دفع و حرکت به عقب'
slogan_en: 'Drawing inferences from conditional givens via modus ponens, modus tollens, and working backward'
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
  - velleman-3e#Sec3.2:p108-111
authors:
  - human:arsalan-dalvand
created: '2026-12-03T20:37:01Z'
updated: '2026-12-03T20:37:01Z'
rel_requires:
  - conditional-connective
  - contrapositive-law
  - strategy-reexpressing-negations-and-contradiction
tags:
  - استراتژی‌های_برهان
  - قیاس_استثنایی
  - قیاس_دفع
  - قواعد_استنتاج
---

:::abstract[ایدهٔ محوری و زمان کاربرد]
استراتژی‌هایی که گزاره‌های تازه را از مفروض‌های کنونی استخراج می‌کنند **قواعد استنتاج** (rules of inference) نام دارند. با داشتن گزارهٔ شرطی $P \to Q$، قاعدهٔ **قیاس استثنایی (وضع مقدم)** (modus ponens) به محض معلوم شدن $P$ نتیجهٔ $Q$ را استنتاج می‌کند، و قاعدهٔ **قیاس دفع (رفع تالی)** (modus tollens) به محض معلوم شدن $\neg Q$ نتیجهٔ $\neg P$ را به دست می‌دهد. همچنین می‌توان قیاس استثنایی را به‌صورت معکوس به کار برد تا از هدف $Q$ به زیرهدف $P$ حرکت به عقب انجام داد (ولمن، بخش ۳.۲، صص ۱۰۸–۱۱۱).
:::

---

## ۱. قواعد استنتاج برای یک مفروض شرطی

یک مفروض شرطی $P \to Q$ به تنهایی به‌ندرت قابل استفاده است، مگر آنکه $P$ یا $\neg Q$ را در اختیار داشته باشید؛ به محض ظاهر شدن هر یک در فهرست مفروض‌ها، قاعدهٔ متناظر را بی‌درنگ اعمال کنید (ولمن، ص ۱۰۸).

| قاعدهٔ استنتاج | مفروض‌های لازم | نتیجهٔ استنتاج‌شده | مبنای منطقی |
| :--- | :--- | :--- | :--- |
| **قیاس استثنایی (وضع مقدم)** | $P \to Q$ و $P$ | $Q$ | جدول ارزش [[conditional-connective]] |
| **قیاس دفع (رفع تالی)** | $P \to Q$ و $\neg Q$ | $\neg P$ | هم‌ارزی $P \to Q \equiv \neg Q \to \neg P$ ([[contrapositive-law]]) |

---

## ۲. مثال حل‌شده — زنجیر کردن هر دو قاعده (ولمن، مثال ۳.۲.۴، صص ۱۰۹–۱۱۰)

:::::example[اثبات یک گزارهٔ شرطی تودرتو با قیاس استثنایی و قیاس دفع]
**قضیه.** فرض کنید $P \to (Q \to R)$. آنگاه $\neg R \to (P \to \neg Q)$.

::::split{ratio="50:50"}
:::pane
**پس از دو گام مستقیم شرطی:**

* **مفروض‌ها:** $P \to (Q \to R)$، $\neg R$، $P$
* **هدف:** $\neg Q$
:::

:::pane
**پس از قیاس استثنایی روی مفروض اول و سوم:**

* **مفروض‌ها:** $P \to (Q \to R)$، $\neg R$، $P$، $Q \to R$
* **هدف:** $\neg Q$
:::
::::

اکنون $Q \to R$ و $\neg R$ با قاعدهٔ قیاس دفع نتیجهٔ $\neg Q$ را می‌دهند.

**برهان (ولمن، ص ۱۱۰).** فرض کنید $\neg R$. فرض کنید $P$. از آنجا که $P$ و $P \to (Q \to R)$ برقرارند، نتیجه می‌شود $Q \to R$. سپس چون $\neg R$ برقرار است، نتیجه می‌گیریم $\neg Q$. بنابراین $P \to \neg Q$، و در نتیجه $\neg R \to (P \to \neg Q)$. $\blacksquare$
:::::

---

## ۳. حرکت به عقب با قواعد استنتاج

هنگامی که مفروض $P \to Q$ را در اختیار دارید و هدف شما $Q$ است، می‌توانید **حرکت به عقب** (working backward) انجام دهید: به‌طور موقت هدف $Q$ را با زیرهدف $P$ جایگزین کنید. به محض اثبات $P$، یک بار اعمال قیاس استثنایی هدف $Q$ را بازیابی می‌کند (ولمن، صص ۱۱۰–۱۱۱).

:::::example[بازبیان مفروض منفی و حرکت به عقب (ولمن، مثال ۳.۲.۵، ص ۱۱۱)]
**قضیه.** فرض کنید $A \subseteq B$، $a \in A$ و $a \notin B \setminus C$. آنگاه $a \in C$.

نخست مفروض منفی $a \notin B \setminus C$ را با استفاده از [[set-intersection-union-and-difference|تفاضل مجموعه‌ها]]، [[de-morgans-and-algebraic-logic-laws|قوانین دمورگان و جبر منطق]] و [[conditional-laws|قوانین شرطی]] بازبیان می‌کنیم:

$$
\begin{aligned}
a \notin B \setminus C
&\equiv \neg(a \in B \land a \notin C) \\
&\equiv a \notin B \lor a \in C \\
&\equiv (a \in B \to a \in C).
\end{aligned}
$$

::::split{ratio="50:50"}
:::pane
**پس از بازبیان مفروض منفی:**

* **مفروض‌ها:** $A \subseteq B$، $a \in A$، $a \in B \to a \in C$
* **هدف:** $a \in C$
:::

:::pane
**پس از حرکت به عقب با قیاس استثنایی:**

* **مفروض‌ها:** $A \subseteq B$، $a \in A$، $a \in B \to a \in C$
* **هدف:** $a \in B$
:::
::::

**برهان (ولمن، ص ۱۱۱).** از آنجا که $a \in A$ و $A \subseteq B$ است، نتیجه می‌گیریم $a \in B$. اما $a \notin B \setminus C$، پس نتیجه می‌شود $a \in C$. $\blacksquare$
:::::

---

## ۴. مرز کاربرد و دام‌های رایج

:::warning[وارون‌سازی‌های نامعتبر قیاس استثنایی و قیاس دفع]
از $P \to Q$ و $Q$ **نمی‌توانید** $P$ را استنتاج کنید ([[pitfall-affirming-the-consequent|مغالطهٔ تصدیق تالی]]). به همین ترتیب، از $P \to Q$ و $\neg P$ **نمی‌توانید** $\neg Q$ را نتیجه بگیرید. همواره بررسی کنید که مفروض شما دقیقاً با مقدم $P$ (برای قیاس استثنایی) یا با نقیض تالی $\neg Q$ (برای قیاس دفع) تطابق داشته باشد.
:::
