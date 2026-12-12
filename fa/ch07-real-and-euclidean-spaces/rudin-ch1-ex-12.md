---
uid: MK-3T9X7K
kind: problem
subtype: university_proof
slug: rudin-ch1-ex-12
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:2fd3e91c4602"
translators:
  - "process:ai-translator/2.0"
title_fa: «تمرین ۱.۱۲ رودین — تعمیم نامساوی مثلثی به مجموع n جمله در C»
title_en: "Rudin Ex. 1.12 — Generalized Triangle Inequality in C"
slogan_fa: اثبات نامساوی مثلثی تعمیم‌یافته برای مجموع متناهی n عدد مختلط به کمک استقرای ریاضی از پایه n = 1 و نامساوی دوجمله‌ای
slogan_en: Proving the n-term triangle inequality in C by induction from the n = 2 base inequality.
msc_primary: '26A03'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: analyze
bloom_knowledge: procedural
dok: 3
sources:
  - rudin-pma-3e#Ch1.Ex12:p23
authors:
  - human:arsalan-dalvand
created: '2026-12-04T12:00:00Z'
updated: '2026-12-04T12:00:00Z'
rel_requires:
  - complex-field-and-modulus
  - principle-of-mathematical-induction
rel_applies_theorem:
  - complex-field-and-modulus
rel_uses_technique:
  - principle-of-mathematical-induction
tags:
  - اعداد_مختلط
  - نامساوی_مثلثی
  - استقرای_ریاضی
  - رودین
---

:::question[تمرین ۱.۱۲ — نامساوی مثلثی تعمیم‌یافته]{#problem}
اگر :hyp[$z_1, \dots, z_n$ اعداد مختلط باشند ($n \in \mathbb{N}$)]{#H1}، ثابت کنید:
$$
|z_1 + z_2 + \cdots + z_n| \le |z_1| + |z_2| + \cdots + |z_n|.
$$
:::

:::hint[راهنمایی ۱: صورت‌بندی و چیدمان]{#tier-1 tier=1 foldable}
ادعا را به صورت یک گزاره‌نمای دارای سور عمومی $P(n)$ روی اعداد صحیح مثبت $n \ge 1$ صورت‌بندی کنید (به یاد داشته باشید که $P(n)$ روی *همهٔ* $n$-تایی‌های $(z_1, \dots, z_n) \in \mathbb{C}^n$ سوربندی می‌شود).
:::

:::hint[راهنمایی ۲: ایدهٔ کلیدی و ابزارها]{#tier-2 tier=2 foldable}
مجموع $n + 1$ عدد مختلط را به کمک شرکت‌پذیری جمع به شکل $(z_1 + \cdots + z_n) + z_{n+1}$ دسته‌بندی کنید و سپس یک بار نامساوی مثلثی دوجمله‌ای (قضیهٔ ۱.۳۳(ث) رودین در [[complex-field-and-modulus|میدان مختلط و قدر مطلق]]) را به کار برید.
:::

:::hint[راهنمایی ۳: اسکلت برهان]{#tier-3 tier=3 foldable}
1. پایهٔ استقرا $n = 1$ را بررسی کنید (حالت $n = 2$ همان قضیهٔ ۱.۳۳(ث) است).
2. فرض کنید $P(n)$ برای همهٔ $z_1, \dots, z_n \in \mathbb{C}$ برقرار است.
3. برای $z_1, \dots, z_{n+1} \in \mathbb{C}$ دلخواه، قرار دهید $u = z_1 + \cdots + z_n$، نامساوی $|u + z_{n+1}| \le |u| + |z_{n+1}|$ را به کار برید و فرض استقرا را روی $|u|$ اعمال کنید.
:::

::::::solution[راه‌حل کامل و استوار]{#solution foldable}

:::tip[جرقهٔ کلیدی]
مجموع $\sum_{k=1}^n z_k$ را همچون یک عدد مختلط واحد $u$ ببینید؛ آنگاه هر گام استقرا تنها یک بار نامساوی مثلثی دوجمله‌ای را به $u + z_{n+1}$ اعمال می‌کند.
:::

:::::proof[برهان با استقرای ریاضی از حالت دوجمله‌ای]

::::step[گام ۱: صورت‌بندی گزاره‌نمای استقرایی P(n) و بررسی پایهٔ استقرا]{uses="H1" cites="principle-of-mathematical-induction,complex-field-and-modulus"}
برای هر عدد صحیح مثبت $n \ge 1$، گزارهٔ $P(n)$ را چنین تعریف می‌کنیم:
$$
\forall z_1, \dots, z_n \in \mathbb{C}, \qquad \left|\sum_{k=1}^n z_k\right| \le \sum_{k=1}^n |z_k|.
$$

* **پایهٔ استقرا ($n = 1$):** برای هر $z_1 \in \mathbb{C}$، سمت چپ برابر $|z_1|$ و سمت راست نیز برابر $|z_1|$ است؛ پس $|z_1| \le |z_1|$ با تساوی برقرار است.
* *(بنیان دوجمله‌ای، $n = 2$):* بنا بر قضیهٔ ۱.۳۳(ث) رودین در [[complex-field-and-modulus|میدان مختلط و قدر مطلق]]، نامساوی $|z_1 + z_2| \le |z_1| + |z_2|$ برای همهٔ $z_1, z_2 \in \mathbb{C}$ برقرار است.
::::

::::step[گام ۲: اجرای گام استقرا از n به n + 1]{uses="H1" cites="complex-field-and-modulus,field-axioms-and-arithmetic-props,ordered-field-and-order-props"}
عدد $n \ge 1$ را ثابت بگیرید و فرض کنید $P(n)$ برقرار است (فرض استقرا). فرض کنید $z_1, \dots, z_n, z_{n+1} \in \mathbb{C}$ دلخواه باشند. بنا بر شرکت‌پذیری جمع در میدان $\mathbb{C}$ ([[field-axioms-and-arithmetic-props|اصول موضوع میدان]])، قرار می‌دهیم $u = \sum_{k=1}^n z_k \in \mathbb{C}$، پس $\sum_{k=1}^{n+1} z_k = u + z_{n+1}$.
با به کار بردن نامساوی مثلثی دوجمله‌ای (قضیهٔ ۱.۳۳(ث) در [[complex-field-and-modulus|میدان مختلط و قدر مطلق]]) برای زوج $u, z_{n+1} \in \mathbb{C}$ به دست می‌آوریم:
$$
\begin{aligned}
\left|\sum_{k=1}^{n+1} z_k\right| &= |u + z_{n+1}| \\
&\le |u| + |z_{n+1}| = \left|\sum_{k=1}^n z_k\right| + |z_{n+1}|.
\end{aligned}
$$

بنا بر فرض استقرا $P(n)$، داریم $\left|\sum_{k=1}^n z_k\right| \le \sum_{k=1}^n |z_k|$. افزودن $|z_{n+1}|$ به دو طرف (ناوردایی نسبت به انتقال در $\mathbb{R}$، تعریف ۱.۱۷(i) در [[ordered-field-and-order-props|میدان مرتب و خواص آن]]) و استفاده از تعدی $\le$ نتیجه می‌دهد:
$$
\left|\sum_{k=1}^{n+1} z_k\right| \le \sum_{k=1}^n |z_k| + |z_{n+1}| = \sum_{k=1}^{n+1} |z_k|.
$$
بنابراین $P(n+1)$ برقرار است.

:::warrant[چرا حالت n = 2 در درون گام استقرا لازم است و نه صرفاً به‌عنوان پایهٔ دوم؟]
گذار از $n = 1$ به $n = 2$ پیامد حسابی $P(1)$ نیست؛ بلکه خود قضیهٔ ۱.۳۳(ث) است. در حقیقت، *هر* گذار استقرایی $P(n) \implies P(n+1)$ یک بار نامساوی $n = 2$ را روی مجموع دوجمله‌ای $u + z_{n+1}$ فراخوانی می‌کند.
:::
::::

::::step[گام ۳: نتیجه‌گیری با استقرای ریاضی]{cites="principle-of-mathematical-induction"}
از آنجا که هم پایهٔ استقرا $P(1)$ و هم استلزام $P(n) \implies P(n+1)$ برای همهٔ $n \ge 1$ برقرارند، اصل استقرای ریاضی ([[principle-of-mathematical-induction|اصل استقرای ریاضی]]) نتیجه می‌دهد که $P(n)$ برای همهٔ اعداد صحیح مثبت $n \ge 1$ درست است. $\blacksquare$
::::

:::::

::::::

:::pitfall[خطاهای رایج و حالت‌های مرزی]
1. **تثبیت یک چندتایی در فرض استقرا:** گزارهٔ $P(n)$ پیش از گذار به $n + 1$ باید روی *همهٔ* $z_1, \dots, z_n \in \mathbb{C}$ سوربندی شود، هرچند در اینجا $z_1, \dots, z_n$ در $u = \sum_{k=1}^n z_k$ تغییر نمی‌کنند (نک. [[pitfall-induction-base-and-step-errors|دام‌های پایه و گام استقرا]]).
2. **حذف استناد به قضیهٔ ۱.۳۳(ث):** نمی‌توان بدون به کار بردن نامساوی مثلثی برای $n = 2$ روی $\left(\sum_{k=1}^n z_k\right) + z_{n+1}$، از $P(n)$ به $P(n+1)$ رسید.
3. **به توان دو رساندن مستقیم مجموع $n$-جمله‌ای:** باز کردن $\left|\sum_{k=1}^n z_k\right|^2$ تعداد $n(n-1)/2$ جملهٔ متقاطع $2\operatorname{Re}(z_j\overline{z_k})$ تولید می‌کند که هرچند با قضیهٔ ۱.۳۳(ت) قابل کنترل است، در قیاس با استقرا از $n = 2$ بی‌دلیل پرزحمت است.
:::

:::remark[نگرش کلان و پیوندها]
به زبان هندسی در $\mathbb{C} \cong \mathbb{R}^2$، این نامساوی بیان می‌کند که جابه‌جایی مستقیم از $0$ به $\sum_{k=1}^n z_k$ طولی حداکثر برابر طول کل مسیر چندضلعی $n$-تکه‌ایِ ساخته‌شده با بردارهای $z_1, \dots, z_n$ دارد. همین برهان استقرایی عیناً در هر فضای نُرم‌داری (از جمله $\mathbb{R}^k$ از طریق قضیهٔ ۱.۳۷(ث) رودین) برقرار است و ستون فقرات متناهیِ آزمون‌های همگرایی مطلق سری‌های نامتناهی و کران‌های انتگرال در فصل‌های بعدی را می‌سازد.
:::
