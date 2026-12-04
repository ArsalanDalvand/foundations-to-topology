---
uid: MK-YA1VVT
kind: proof
subtype: rigorous
slug: proof-induction-example-6-1-1
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:accbd35a1908"
translators:
  - "process:ai-translator/2.0"
title_fa: "برهان مجموع توان‌های دو با استقرا"
title_en: "Proof of Sum of Powers of Two by Induction"
aliases: []
slogan_fa: "اثبات فرمول مجموع توان‌های دو با پایه و گام استقرای ریاضی"
slogan_en: "Inductive proof of the sum of powers of two formula"
msc_primary: '11A05'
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
  - induction
is_constructive: false
sources:
  - velleman-3e#Sec6.1:p274-276
authors:
  - human:arsalan-dalvand
created: '2026-12-03T20:50:22Z'
updated: '2026-12-03T20:50:22Z'
rel_proves:
  - theorem-induction-example-6-1-1
rel_uses_technique:
  - principle-of-mathematical-induction
tags:
  - استقرای_ریاضی
  - توان‌های_دو
  - برهان_دقیق
---

:::abstract[نقشهٔ راه و انگیزهٔ برهان]
* **راهبرد اصلی:** استقرای ریاضی ([[principle-of-mathematical-induction|اصل استقرای ریاضی]]).
* **نقشهٔ سه‌خطی:** بررسی مستقیم **پایهٔ استقرا** (base case) در $n = 0$ $\leftarrow$ پذیرش اتحاد برای $n \in \mathbb{N}_0$ دلخواه $\leftarrow$ افزودن $2^{n+1}$ به دو طرف و ساده‌سازی $2 \cdot 2^{n+1} - 1 = 2^{n+2} - 1$.
* **انگیزه:** سمت چپ برای $n + 1$ برابر است با سمت چپ برای $n$ به اضافهٔ تک‌جملهٔ $2^{n+1}$ (وِلمن §۶.۱، مثال ۶.۱.۱، صص ۲۷۴–۲۷۵).
:::

---

## ۱. چرک‌نویس استراتژی مفروض‌ها و هدف (وِلمن صص ۲۷۴–۲۷۵)

فرض کنید $P(n)$ گزارهٔ $2^0 + 2^1 + \cdots + 2^n = 2^{n+1} - 1$ باشد. پس از بررسی $P(0)$، **گام استقرا** (induction step) از ما می‌خواهد $\forall n \in \mathbb{N}_0\,(P(n) \to P(n + 1))$ را اثبات کنیم:

::::split{ratio="50:50"}
:::pane[مفروض‌های گام استقرا]
* $n \in \mathbb{N}_0$
* $2^0 + 2^1 + \cdots + 2^n = 2^{n+1} - 1$
:::

:::pane[هدف گام استقرا]
* $2^0 + 2^1 + \cdots + 2^{n+1} = 2^{n+2} - 1$
:::
::::

مقایسهٔ دو سمت چپ نشان می‌دهد که افزودن $2^{n+1}$ به دو طرف **فرض استقرا** (induction hypothesis)، تساوی مفروض را مستقیماً به هدف تبدیل می‌کند.

---

## ۲. برهان صوری تعاملی

:::::proof[برهان استقرایی کامل]

::::step[گام ۱: بررسی پایهٔ استقرا در صفر]{uses="H1" cites="principle-of-mathematical-induction"}
از [[principle-of-mathematical-induction|اصل استقرای ریاضی]] روی $\mathbb{N}_0$ ($H1$) استفاده می‌کنیم. با قرار دادن $n = 0$ داریم

$$
2^0 = 1 = 2^1 - 1,
$$

پس پایهٔ استقرا یعنی $P(0)$ مطابق مطلوب برقرار است.

:::warrant[چرا پایهٔ استقرا از صفر آغاز می‌شود؟]
بنا بر فرض $H1$، دامنه برابر $\mathbb{N}_0 = \{0, 1, 2, \dots\}$ است. بررسی کوچک‌ترین عضو یعنی $n = 0$، زنجیرهٔ استلزام‌ها را در [[principle-of-mathematical-induction|اصل استقرای ریاضی]] مهار می‌کند.
:::
::::

::::step[گام ۲: بیان فرض استقرا برای عدد دلخواه]{uses="H1" cites="strategy-proving-universal-goals"}
برای گام استقرا، فرض کنید $n \in \mathbb{N}_0$ عددی طبیعی و دلخواه باشد ($H1$) و بپذیرید که

$$
2^0 + 2^1 + \cdots + 2^n = 2^{n+1} - 1.
$$

:::warrant[چرا فرض کردن گزاره برای n در اینجا مجاز است؟]
برای اثبات $\forall n \in \mathbb{N}_0\,(P(n) \to P(n + 1))$، [[strategy-proving-universal-goals|راهبرد اثبات هدف‌های سوری عمومی]] اجازه می‌دهد یک $n \in \mathbb{N}_0$ دلخواه ثابت بگیریم و مقدم $P(n)$ را به‌عنوان مفروض موقت برای استنتاج $P(n + 1)$ بپذیریم.
:::
::::

::::step[گام ۳: گسترش مجموع به گام بعدی و نتیجه‌گیری]{uses="H1" cites="principle-of-mathematical-induction" proves="G"}
با جدا کردن جملهٔ پایانی $2^{n+1}$ و جایگذاری فرض استقرا به دست می‌آوریم:

$$
\begin{aligned}
2^0 + 2^1 + \cdots + 2^{n+1} &= (2^0 + 2^1 + \cdots + 2^n) + 2^{n+1} \\
&= (2^{n+1} - 1) + 2^{n+1} \\
&= 2 \cdot 2^{n+1} - 1 \\
&= 2^{n+2} - 1.
\end{aligned}
$$

بنابراین $P(n) \to P(n + 1)$ برای هر $n \in \mathbb{N}_0$ ($H1$) برقرار است. بنا بر [[principle-of-mathematical-induction|اصل استقرای ریاضی]]، برای هر $n \in \mathbb{N}_0$ داریم $2^0 + 2^1 + \cdots + 2^n = 2^{n+1} - 1$. $\blacksquare$

:::warrant[چرا پایه و گام استقرا هدف را برای همهٔ اعداد ثابت می‌کنند؟]
در کنار هم، $P(0)$ و $\forall n \in \mathbb{N}_0\,(P(n) \to P(n + 1))$ با کاربردهای پی‌درپی **قیاس استثنایی (وضع مقدم)** ([[rules-modus-ponens-and-modus-tollens|قواعد قیاس استثنایی و قیاس دفع]]) درستی $P(1), P(2), P(3), \dots$ را نتیجه می‌دهند.
:::
::::

::::step[گام انحرافی: فرض درستی فرمول برای همهٔ اعداد طبیعی]{distractor reason="فرض درستی فرمول برای همهٔ اعداد طبیعی در گام استقرا استدلال دوری است زیرا هدف را از پیش مفروض می‌گیرد؛ فرض استقرا باید فقط برای یک n دلخواه و ثابت باشد."}
فرض کنید تساوی $2^0 + 2^1 + \cdots + 2^k = 2^{k+1} - 1$ برای هر $k \in \mathbb{N}_0$ برقرار باشد؛ به‌ویژه با قرار دادن $k = n + 1$ بی‌درنگ نتیجه می‌شود $2^0 + 2^1 + \cdots + 2^{n+1} = 2^{n+2} - 1$.
::::

:::::

---

* **ماهیت برهان:** غیرسازنده (یک اتحاد جبری عمومی را با استقرا اثبات می‌کند و شیء ریاضی تازه‌ای نمی‌سازد).
