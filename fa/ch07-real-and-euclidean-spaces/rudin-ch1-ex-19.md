---
uid: MK-FZNRWK
kind: problem
subtype: university_calc
slug: rudin-ch1-ex-19
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:82a4f91f05ed"
translators:
  - "process:ai-translator/2.0"
title_fa: تمرین ۱.۱۹ رودین — کرهٔ آپولونیوس در فضای اقلیدسی R^k
title_en: Rudin Ex. 1.19 — Apollonius Sphere in Euclidean Space R^k
aliases: []
slogan_fa: تبدیل معادلهٔ فاصله‌ای |x - a| = 2|x - b| به معادلهٔ استاندارد کرهٔ |x - c| = r با تکمیل مربع در R^k
slogan_en: Transforming |x - a| = 2|x - b| into the standard sphere |x - c| = r by completing the square in R^k
msc_primary: '51M05'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: apply
bloom_knowledge: procedural
dok: 2
sources:
  - rudin-pma-3e#Ex1.19:p23
authors:
  - human:arsalan-dalvand
created: '2026-12-04T15:10:00Z'
updated: '2026-12-04T15:10:00Z'
rel_requires:
  - euclidean-space-inner-product-and-norm
  - ordered-field-and-order-props
rel_applies_theorem:
  - euclidean-space-inner-product-and-norm
  - theorem-existence-of-nth-roots
tags:
  - کره_آپولونیوس
  - فضای_اقلیدسی
  - تکمیل_مربع
  - کره
  - رودین_فصل_۱
---

:::question[تمرین ۱.۱۹ — کرهٔ آپولونیوس در R^k]{#problem}
فرض کنید $\mathbf{a} \in \mathbb{R}^k$ و $\mathbf{b} \in \mathbb{R}^k$. نقطه‌ای چون $\mathbf{c} \in \mathbb{R}^k$ و عددی چون $r > 0$ بیابید به‌طوری که

$$
|\mathbf{x} - \mathbf{a}| = 2|\mathbf{x} - \mathbf{b}|
$$

اگر و تنها اگر $|\mathbf{x} - \mathbf{c}| = r$.

*(پاسخ درج‌شده در رودین: $3\mathbf{c} = 4\mathbf{b} - \mathbf{a}$، $3r = 2|\mathbf{b} - \mathbf{a}|$.)*
:::

:::hint[راهنمایی ۱: صورت‌بندی و چیدمان]{#tier-1 tier=1 foldable}
از آنجا که نُرم‌های اقلیدسی نامنفی‌اند، تساوی $|\mathbf{x} - \mathbf{a}| = 2|\mathbf{x} - \mathbf{b}|$ با $|\mathbf{x} - \mathbf{a}|^2 = 4|\mathbf{x} - \mathbf{b}|^2$ هم‌ارز است. حالت $\mathbf{a} = \mathbf{b}$ را جدا از $\mathbf{a} \ne \mathbf{b}$ بررسی کنید.
:::

:::hint[راهنمایی ۲: ایدهٔ کلیدی و ابزارها]{#tier-2 tier=2 foldable}
هر دو عبارت $|\mathbf{x} - \mathbf{a}|^2$ و $4|\mathbf{x} - \mathbf{b}|^2$ را با اتحاد $|\mathbf{u} - \mathbf{v}|^2 = |\mathbf{u}|^2 - 2(\mathbf{u}\cdot\mathbf{v}) + |\mathbf{v}|^2$ بسط دهید، بر $3$ تقسیم کنید و بر حسب $\mathbf{x}$ تکمیل مربع انجام دهید.
:::

:::hint[راهنمایی ۳: اسکلت برهان]{#tier-3 tier=3 foldable}
1. دو طرف را به توان دو برسانید (با ذکر هم‌ارزی به دلیل نامنفی بودن) و جمله‌های $|\mathbf{x}|^2$، $\mathbf{x}$ و ثابت را مرتب کنید.
2. مرکز $\mathbf{c} = \frac{4\mathbf{b} - \mathbf{a}}{3}$ را استخراج کنید و $|\mathbf{c}|^2 - \frac{4|\mathbf{b}|^2 - |\mathbf{a}|^2}{3}$ را به $\frac{4}{9}|\mathbf{b} - \mathbf{a}|^2$ ساده سازید.
3. برای $\mathbf{a} \ne \mathbf{b}$ نتیجه بگیرید $3\mathbf{c} = 4\mathbf{b} - \mathbf{a}$ و $3r = 2|\mathbf{b} - \mathbf{a}| > 0$، و حالت تبهگن $\mathbf{a} = \mathbf{b}$ را نیز به‌صراحت ثبت کنید.
:::

::::::solution[راه‌حل کامل و استوار]{#solution foldable}

با فرض $\mathbf{a} \ne \mathbf{b}$ (که برای $r > 0$ لازم است؛ برای حالت تبهگن $\mathbf{a} = \mathbf{b}$ گام ۳ را ببینید)، مرکز یکتای $\mathbf{c}$ و شعاع $r > 0$ برابرند با:

$$
\mathbf{c} = \frac{4\mathbf{b} - \mathbf{a}}{3} \quad (3\mathbf{c} = 4\mathbf{b} - \mathbf{a}),
\qquad
r = \frac{2}{3}|\mathbf{b} - \mathbf{a}| \quad (3r = 2|\mathbf{b} - \mathbf{a}|).
$$

:::tip[جرقهٔ کلیدی]
به توان دو رساندن $|\mathbf{x} - \mathbf{a}| = 2|\mathbf{x} - \mathbf{b}|$ و تقسیم بر $4 - 1 = 3$ معادلهٔ نسبت فاصله را به یک فرم درجهٔ دوم استاندارد تبدیل می‌کند که با تکمیل مربع، مرکز $\mathbf{c}$ و شعاع $r$ به‌دست می‌آیند.
:::

:::::proof[استخراج با تکمیل مربع در R^k]{#proof-apollonius}

::::step[گام ۱: به توان دو رساندن و دسته‌بندی جمله‌ها]{#step-1 cites="euclidean-space-inner-product-and-norm,ordered-field-and-order-props"}
چون $|\mathbf{x} - \mathbf{a}| \ge 0$ و $2|\mathbf{x} - \mathbf{b}| \ge 0$ هستند، به توان دو رساندن هم‌ارزی را حفظ می‌کند:

$$
|\mathbf{x} - \mathbf{a}| = 2|\mathbf{x} - \mathbf{b}|
\iff
|\mathbf{x} - \mathbf{a}|^2 = 4|\mathbf{x} - \mathbf{b}|^2.
$$

بسط دادن دو طرف با $|\mathbf{u} - \mathbf{v}|^2 = |\mathbf{u}|^2 - 2(\mathbf{u}\cdot\mathbf{v}) + |\mathbf{v}|^2$ می‌دهد:

$$
|\mathbf{x}|^2 - 2(\mathbf{a}\cdot\mathbf{x}) + |\mathbf{a}|^2
= 4\bigl(|\mathbf{x}|^2 - 2(\mathbf{b}\cdot\mathbf{x}) + |\mathbf{b}|^2\bigr).
$$

با انتقال همهٔ جمله‌ها به سمت راست داریم:

$$
\begin{aligned}
3|\mathbf{x}|^2 - 2\bigl((4\mathbf{b} - \mathbf{a})\cdot\mathbf{x}\bigr)
+ \bigl(4|\mathbf{b}|^2 - |\mathbf{a}|^2\bigr) = 0,
\end{aligned}
$$

و تقسیم بر $3$ نتیجه می‌دهد:

$$
\begin{aligned}
|\mathbf{x}|^2 - 2\left(\frac{4\mathbf{b} - \mathbf{a}}{3}\cdot\mathbf{x}\right)
+ \frac{4|\mathbf{b}|^2 - |\mathbf{a}|^2}{3} = 0.
\end{aligned}
$$
::::

::::step[گام ۲: تکمیل مربع و محاسبهٔ r^2]{#step-2 uses="step-1" cites="euclidean-space-inner-product-and-norm"}
قرار دهید $\mathbf{c} = \frac{4\mathbf{b} - \mathbf{a}}{3}$، به‌طوری که $3\mathbf{c} = 4\mathbf{b} - \mathbf{a}$. با افزودن $|\mathbf{c}|^2$ به دو طرف معادلهٔ اخیر داریم:

$$
|\mathbf{x} - \mathbf{c}|^2
= |\mathbf{x}|^2 - 2(\mathbf{c}\cdot\mathbf{x}) + |\mathbf{c}|^2
= |\mathbf{c}|^2 - \frac{4|\mathbf{b}|^2 - |\mathbf{a}|^2}{3}.
$$

سمت راست را ساده می‌کنیم:

$$
\begin{aligned}
|\mathbf{c}|^2 - \frac{4|\mathbf{b}|^2 - |\mathbf{a}|^2}{3}
&= \frac{|4\mathbf{b} - \mathbf{a}|^2 - 3\bigl(4|\mathbf{b}|^2 - |\mathbf{a}|^2\bigr)}{9} \\
&= \frac{16|\mathbf{b}|^2 - 8(\mathbf{a}\cdot\mathbf{b}) + |\mathbf{a}|^2 - 12|\mathbf{b}|^2 + 3|\mathbf{a}|^2}{9} \\
&= \frac{4|\mathbf{b}|^2 - 8(\mathbf{a}\cdot\mathbf{b}) + 4|\mathbf{a}|^2}{9} \\
&= \frac{4|\mathbf{b} - \mathbf{a}|^2}{9}
= \left(\frac{2|\mathbf{b} - \mathbf{a}|}{3}\right)^2.
\end{aligned}
$$

قرار دهید $r = \frac{2}{3}|\mathbf{b} - \mathbf{a}| \ge 0$. از آنجا که $|\mathbf{x} - \mathbf{c}| \ge 0$ و $r \ge 0$ است، هر مرحله برگشت‌پذیر است:

$$
|\mathbf{x} - \mathbf{a}| = 2|\mathbf{x} - \mathbf{b}|
\iff
|\mathbf{x} - \mathbf{c}|^2 = r^2
\iff
|\mathbf{x} - \mathbf{c}| = r.
$$
::::

::::step[گام ۳: حالت غیرتبهگن (a != b) در برابر حالت تبهگن (a = b)]{#step-3 uses="step-2" cites="theorem-cauchy-schwarz-and-triangle-inequality"}
* **حالت غیرتبهگن ($\mathbf{a} \ne \mathbf{b}$):** در این صورت $|\mathbf{b} - \mathbf{a}| > 0$ و پس $r = \frac{2}{3}|\mathbf{b} - \mathbf{a}| > 0$ است، که با $3\mathbf{c} = 4\mathbf{b} - \mathbf{a}$ و $3r = 2|\mathbf{b} - \mathbf{a}|$ تمام خواسته‌های تمرین را برآورده می‌سازد.
* **حالت تبهگن ($\mathbf{a} = \mathbf{b}$):** معادله به $|\mathbf{x} - \mathbf{a}| = 2|\mathbf{x} - \mathbf{a}|$ تبدیل می‌شود که برقرار است اگر و تنها اگر $|\mathbf{x} - \mathbf{a}| = 0$، یعنی $\mathbf{x} = \mathbf{a}$. در اینجا فرمول بالا $\mathbf{c} = \mathbf{a}$ و $r = 0$ را می‌دهد.
  هیچ زوج $(\mathbf{c}, r)$ با $r > 0$ نمی‌تواند در $\mathbb{R}^k$ ($k \ge 1$) شرط $|\mathbf{x} - \mathbf{c}| = r \iff \mathbf{x} = \mathbf{a}$ را برقرار کند، زیرا هر کره به شعاع $r > 0$ دو نقطهٔ متمایز $\mathbf{c} \pm r\mathbf{e}_1$ را در بر دارد. پس $\mathbf{a} \ne \mathbf{b}$ یک فرض ضمنی برای $r > 0$ است.
::::

:::::

::::::

:::pitfall[خطاهای رایج و حالت‌های مرزی]
1. **نادیده گرفتن فرض ضمنی $\mathbf{a} \ne \mathbf{b}$:** رودین شرط $r > 0$ را خواسته است، اما اگر $\mathbf{a} = \mathbf{b}$ باشد مکان هندسی به تک‌نقطهٔ $\{\mathbf{a}\}$ ($r = 0$) فروکاسته می‌شود. همواره شرط $\mathbf{a} \ne \mathbf{b}$ را صریحاً ذکر کنید.
2. **اشتباه علامت در $\mathbf{c}$:** توجه کنید $\mathbf{c} = \frac{4\mathbf{b} - \mathbf{a}}{3} = \mathbf{b} + \frac{1}{3}(\mathbf{b} - \mathbf{a})$ روی نیم‌خط از $\mathbf{a}$ به سوی $\mathbf{b}$ *پس از* $\mathbf{b}$ قرار می‌گیرد. کره پیرامون $\mathbf{b}$ و نه $\mathbf{a}$ می‌چرخد، زیرا نقاط مکان هندسی دو برابر از $\mathbf{a}$ دورترند تا از $\mathbf{b}$.
   برای وارسی سریع، دو نقطهٔ $\mathbf{x}_1 = \mathbf{b} - \frac{1}{3}(\mathbf{b}-\mathbf{a})$ و $\mathbf{x}_2 = \mathbf{b} + (\mathbf{b}-\mathbf{a})$ هر دو در $|\mathbf{x}-\mathbf{a}| = 2|\mathbf{x}-\mathbf{b}|$ صدق می‌کنند و نقطهٔ میانی‌شان همان $\mathbf{c} = \frac{1}{2}(\mathbf{x}_1 + \mathbf{x}_2) = \frac{4\mathbf{b}-\mathbf{a}}{3}$ است.
:::

:::remark[نگرش کلان و پیوندها]
در حالت کلی، برای هر نسبت $\kappa > 0$ با $\kappa \ne 1$، مکان هندسی آپولونیوس $\{\mathbf{x} \in \mathbb{R}^k : |\mathbf{x} - \mathbf{a}| = \kappa|\mathbf{x} - \mathbf{b}|\}$ ($\mathbf{a} \ne \mathbf{b}$) یک کرهٔ $(k-1)$-بعدی با مرکز $\mathbf{c} = \frac{\kappa^2\mathbf{b} - \mathbf{a}}{\kappa^2 - 1}$ و شعاع $r = \frac{\kappa}{|\kappa^2 - 1|}|\mathbf{b} - \mathbf{a}|$ است. در حد $\kappa \to 1$، این کره به ابرصفحهٔ عمودمنصف $(\mathbf{b} - \mathbf{a})\cdot\mathbf{x} = \frac{1}{2}(|\mathbf{b}|^2 - |\mathbf{a}|^2)$ پهن می‌شود.

در آنالیز مختلط ($k = 2$)، این مکان هندسی مجموعهٔ تراز $|(z - a)/(z - b)| = \kappa$ برای یک تبدیل موبیوس است که نشان می‌دهد نگاشت‌های موبیوس دایره‌های تعمیم‌یافته را به دایره‌های تعمیم‌یافته می‌برند.
:::
