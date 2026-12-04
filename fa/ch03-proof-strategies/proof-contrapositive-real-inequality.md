---
uid: MK-5NV5R7
kind: proof
subtype: rigorous
slug: proof-contrapositive-real-inequality
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:ba8bc96b1419"
translators:
  - "process:ai-translator/2.0"
title_fa: برهان قضیهٔ نابرابری حقیقی به عکس نقیض
title_en: Proof of Contrapositive Real Inequality Theorem
aliases:
  - برهان قضیه نابرابری حقیقی با عکس نقیض
slogan_fa: 'اثبات دقیق نابرابری حقیقی با فرض مثبت بودن c و ضرب در نابرابری مفروض'
slogan_en: 'Rigorous contrapositive proof of the real inequality via multiplying by c > 0'
msc_primary: '03B05'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: apply
bloom_knowledge: procedural
dok: 2
verification_tier: L0_schema
proof_methods:
  - contrapositive
is_constructive: false
sources:
  - velleman-3e#Sec3.1:p97
authors:
  - human:arsalan-dalvand
created: '2026-12-03T20:37:01Z'
updated: '2026-12-03T20:37:01Z'
rel_proves:
  - theorem-contrapositive-real-inequality
rel_depends_proof:
  - contrapositive-law
rel_uses_technique:
  - strategy-proof-by-contrapositive
tags:
  - استراتژی‌های_برهان
  - عکس_نقیض
  - نابرابری_حقیقی
---

:::abstract[نقشهٔ برهان و انگیزه]
* **استراتژی اصلی:** **برهان به عکس نقیض** (proof by contrapositive)؛ نک. [[strategy-proof-by-contrapositive|استراتژی برهان به عکس نقیض]].
* **نقشهٔ سه‌خطی:** جایگزینی $(ac \le bc) \to (c \le 0)$ با عکس نقیض آن یعنی $(c > 0) \to (ac > bc)$ $\leftarrow$ فرض کردن $c > 0$ $\leftarrow$ ضرب نابرابری $a > b$ در عدد مثبت $c$ برای دستیابی به $ac > bc$.
* **انگیزه:** فرض مستقیم $ac \le bc$ علامت $c$ را نامعلوم می‌گذارد، در حالی که نفی کردن $c \le 0$ بی‌درنگ شرط $c > 0$ را در اختیار ما قرار می‌دهد (ولمن، بخش ۳.۱، مثال ۳.۱.۳، ص ۹۷).
:::

---

## ۱. چرک‌نویس مفروض‌ها و هدف (ولمن، ص ۹۷)

::::split{ratio="50:50"}
:::pane
**پیش از استراتژی عکس نقیض:**

* **مفروض‌ها:** $a, b, c \in \mathbb{R}$، $a > b$
* **هدف:** $(ac \le bc) \to (c \le 0)$
:::

:::pane
**پس از استراتژی عکس نقیض:**

* **مفروض‌ها:** $a, b, c \in \mathbb{R}$، $a > b$، $c > 0$
* **هدف:** $ac > bc$
:::
::::

---

## ۲. برهان صوری تعاملی

:::::proof[برهان کامل به عکس نقیض]

::::step[گام ۱ — بازنویسی هدف شرطی به صورت عکس نقیض]{uses="H1" cites="contrapositive-law,strategy-proof-by-contrapositive"}
عکس نقیض گزارهٔ $(ac \le bc) \to (c \le 0)$ را اثبات می‌کنیم. بنا بر [[contrapositive-law|قانون عکس نقیض]] و [[strategy-proof-by-contrapositive|استراتژی برهان به عکس نقیض]]، کافی است $\neg(c \le 0)$ را فرض کنیم و $\neg(ac \le bc)$ را نتیجه بگیریم. از آنجا که $a, b, c \in \mathbb{R}$ ($H1$)، فرض می‌کنیم $c > 0$.

:::warrant[چرا نفی نامثبت بودن به مثبت بودن اکید می‌انجامد؟]
برای هر عدد حقیقی $c \in \mathbb{R}$ ($H1$)، ترتیب خطی روی $\mathbb{R}$ تضمین می‌کند که $\neg(c \le 0)$ هم‌ارز با $c > 0$ و به همین ترتیب $\neg(ac \le bc)$ هم‌ارز با $ac > bc$ است.
:::
::::

::::step[گام ۲ — ضرب نابرابری مفروض در عدد مثبت]{uses="H1,H2" proves="G"}
چون $a, b, c \in \mathbb{R}$ ($H1$)، $a > b$ ($H2$) و $c > 0$ است، می‌توانیم دو طرف نابرابری مفروض $a > b$ را در عدد حقیقی مثبت $c$ ضرب کنیم تا به دست آوریم:

$$
ac > bc.
$$

با اثبات عکس نقیض $(c > 0) \to (ac > bc)$، نتیجه می‌گیریم که اگر $ac \le bc$ باشد، آنگاه $c \le 0$. $\blacksquare$

:::warrant[چرا ضرب در عدد مثبت جهت نابرابری را حفظ می‌کند؟]
ضرب دو طرف نابرابری اکید حقیقی $a > b$ در عدد حقیقی اکیداً مثبت $c > 0$ جهت نابرابری را حفظ می‌کند؛ اگر $c$ منفی یا صفر بود، این گام برقرار نبود.
:::
::::

::::step[گام انحرافی — تقسیم مستقیم دو طرف نابرابری بر c]{distractor reason="تقسیم مستقیم ac <= bc بر c بدون دانستن علامت c نامعتبر است، زیرا ممکن است c برابر صفر (تقسیم تعریف‌نشده) یا منفی (برعکس شدن جهت نابرابری) باشد."}
فرض کنید $ac \le bc$ و دو طرف را بر $c$ تقسیم کنید تا $a \le b$ به دست آید، که با $a > b$ در تناقض است.
::::

:::::

---

* **ماهیت برهان:** غیرسازنده (برای اثبات گزارهٔ شرطی بدون ساخت شاهد صریح، بر هم‌ارزی عکس نقیض تکیه می‌کند).
