---
uid: MK-R1YWWV
kind: problem
subtype: university_proof
slug: rudin-ch1-ex-17
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:f71c56951a0e"
translators:
  - "process:ai-translator/2.0"
title_fa: تمرین ۱.۱۷ رودین — قانون متوازی‌الاضلاع در فضای اقلیدسی R^k
title_en: Rudin Ex. 1.17 — The Parallelogram Law in R^k
aliases: []
slogan_fa: اثبات اتحاد متوازی‌الاضلاع با بسط ضرب داخلی و تفسیر هندسی آن بر حسب قطرها و ضلع‌های متوازی‌الاضلاع
slogan_en: Proving the parallelogram identity via inner-product expansion and interpreting diagonals vs. sides geometrically
msc_primary: '51M05'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: apply
bloom_knowledge: conceptual
dok: 2
sources:
  - rudin-pma-3e#Ex1.17:p23
authors:
  - human:arsalan-dalvand
created: '2026-12-04T15:10:00Z'
updated: '2026-12-04T15:10:00Z'
rel_requires:
  - euclidean-space-inner-product-and-norm
rel_applies_theorem:
  - euclidean-space-inner-product-and-norm
  - theorem-cauchy-schwarz-and-triangle-inequality
tags:
  - قانون_متوازی_الاضلاع
  - فضای_اقلیدسی
  - ضرب_داخلی
  - هندسه
  - رودین_فصل_۱
---

:::question[تمرین ۱.۱۷ — قانون متوازی‌الاضلاع]{#problem}
ثابت کنید اگر $\mathbf{x} \in \mathbb{R}^k$ و $\mathbf{y} \in \mathbb{R}^k$، آنگاه

$$
|\mathbf{x} + \mathbf{y}|^2 + |\mathbf{x} - \mathbf{y}|^2 = 2|\mathbf{x}|^2 + 2|\mathbf{y}|^2.
$$

این تساوی را به‌صورت هندسی، به‌عنوان گزاره‌ای دربارهٔ متوازی‌الاضلاع‌ها، تفسیر کنید.
:::

:::hint[راهنمایی ۱: صورت‌بندی و چیدمان]{#tier-1 tier=1 foldable}
از [[euclidean-space-inner-product-and-norm|تعریف ۱.۳۶]] به یاد آورید که $|\mathbf{u}|^2 = \mathbf{u} \cdot \mathbf{u} = \sum_{i=1}^k u_i^2$.
:::

:::hint[راهنمایی ۲: ایدهٔ کلیدی و ابزارها]{#tier-2 tier=2 foldable}
از دوخطی بودن و تقارن ضرب داخلی اقلیدسی برای بسط دادن $|\mathbf{x} + \mathbf{y}|^2$ و $|\mathbf{x} - \mathbf{y}|^2$ استفاده کنید و ببینید جمله‌های میانی $\pm 2(\mathbf{x} \cdot \mathbf{y})$ هنگام جمع کردن چگونه حذف می‌شوند.
:::

:::hint[راهنمایی ۳: اسکلت برهان]{#tier-3 tier=3 foldable}
1. عبارت‌های $(\mathbf{x} + \mathbf{y}) \cdot (\mathbf{x} + \mathbf{y})$ و $(\mathbf{x} - \mathbf{y}) \cdot (\mathbf{x} - \mathbf{y})$ را بسط دهید (یا بر حسب مؤلفه‌ها بررسی کنید).
2. دو معادله را با هم جمع کنید تا $\pm 2(\mathbf{x} \cdot \mathbf{y})$ حذف شود.
3. چهار رأس $\mathbf{0}, \mathbf{x}, \mathbf{x}+\mathbf{y}, \mathbf{y}$ متوازی‌الاضلاع ساخته‌شده با $\mathbf{x}$ و $\mathbf{y}$ را مشخص کنید و $|\mathbf{x}+\mathbf{y}|$ و $|\mathbf{x}-\mathbf{y}|$ را به قطرهای آن ربط دهید.
:::

::::::solution[راه‌حل کامل و استوار]{#solution foldable}

:::tip[جرقهٔ کلیدی]
بسط $|\mathbf{x} \pm \mathbf{y}|^2 = |\mathbf{x}|^2 \pm 2(\mathbf{x} \cdot \mathbf{y}) + |\mathbf{y}|^2$ دو جملهٔ متقاطع هم‌اندازه و ناهم‌علامت $\pm 2(\mathbf{x} \cdot \mathbf{y})$ می‌سازد که با جمع کردن یکسره حذف می‌شوند.
:::

:::::proof[برهان جبری و تفسیر هندسی]{#proof-parallelogram}

::::step[گام ۱: بسط بر حسب ضرب داخلی]{#step-1 cites="euclidean-space-inner-product-and-norm"}
بنا بر تعریف ۱.۳۶، برای هر $\mathbf{u} \in \mathbb{R}^k$ داریم $|\mathbf{u}|^2 = \mathbf{u} \cdot \mathbf{u}$ و ضرب داخلی متقارن ($\mathbf{x} \cdot \mathbf{y} = \mathbf{y} \cdot \mathbf{x}$) و دوخطی است. بسط دادن $|\mathbf{x} + \mathbf{y}|^2$ و $|\mathbf{x} - \mathbf{y}|^2$ نتیجه می‌دهد:

$$
\begin{aligned}
|\mathbf{x} + \mathbf{y}|^2
&= (\mathbf{x} + \mathbf{y}) \cdot (\mathbf{x} + \mathbf{y}) \\
&= \mathbf{x} \cdot \mathbf{x} + \mathbf{x} \cdot \mathbf{y} + \mathbf{y} \cdot \mathbf{x} + \mathbf{y} \cdot \mathbf{y} \\
&= |\mathbf{x}|^2 + 2(\mathbf{x} \cdot \mathbf{y}) + |\mathbf{y}|^2,
\end{aligned}
$$

و به‌طور مشابه

$$
\begin{aligned}
|\mathbf{x} - \mathbf{y}|^2
&= (\mathbf{x} - \mathbf{y}) \cdot (\mathbf{x} - \mathbf{y}) \\
&= \mathbf{x} \cdot \mathbf{x} - \mathbf{x} \cdot \mathbf{y} - \mathbf{y} \cdot \mathbf{x} + \mathbf{y} \cdot \mathbf{y} \\
&= |\mathbf{x}|^2 - 2(\mathbf{x} \cdot \mathbf{y}) + |\mathbf{y}|^2.
\end{aligned}
$$
::::

::::step[گام ۲: حذف جمله‌های ضرب داخلی متقابل]{#step-2 uses="step-1"}
با جمع کردن دو تساوی بالا، جمله‌های $+2(\mathbf{x} \cdot \mathbf{y})$ و $-2(\mathbf{x} \cdot \mathbf{y})$ یکدیگر را خنثی می‌کنند و به دست می‌آوریم:

$$
|\mathbf{x} + \mathbf{y}|^2 + |\mathbf{x} - \mathbf{y}|^2 = 2|\mathbf{x}|^2 + 2|\mathbf{y}|^2.
$$

(از دیدگاه مؤلفه‌ای نیز این تساوی مستقیماً از جمع کردن $(x_i + y_i)^2 + (x_i - y_i)^2 = 2x_i^2 + 2y_i^2$ برای $i = 1, \dots, k$ حاصل می‌شود.)
::::

::::step[گام ۳: تفسیر هندسی برای متوازی‌الاضلاع]{#step-3 uses="step-2"}
هنگامی که $\mathbf{x}, \mathbf{y} \in \mathbb{R}^k$ ($k \ge 2$) هم‌راستا نباشند، نقاط $\mathbf{0}, \mathbf{x}, \mathbf{x} + \mathbf{y}, \mathbf{y}$ چهار رأس یک متوازی‌الاضلاع در صفحهٔ دوبعدی تولیدشده با $\mathbf{x}$ و $\mathbf{y}$ را تشکیل می‌دهند:

* دو جفت ضلع روبه‌روی آن با بردارهای $\mathbf{x}$ (از $\mathbf{0}$ به $\mathbf{x}$ و از $\mathbf{y}$ به $\mathbf{x} + \mathbf{y}$) و $\mathbf{y}$ (از $\mathbf{0}$ به $\mathbf{y}$ و از $\mathbf{x}$ به $\mathbf{x} + \mathbf{y}$) نمایش داده می‌شوند. طول این ضلع‌ها برابر $|\mathbf{x}|$ و $|\mathbf{y}|$ است.
* دو قطر آن $\mathbf{0}$ را به $\mathbf{x} + \mathbf{y}$ وصل می‌کند (بردار $\mathbf{x} + \mathbf{y}$ به طول $|\mathbf{x} + \mathbf{y}|$) و $\mathbf{y}$ را به $\mathbf{x}$ وصل می‌کند (بردار $\mathbf{x} - \mathbf{y}$ به طول $|\mathbf{x} - \mathbf{y}|$).

بنابراین این اتحاد بیان می‌کند که **در هر متوازی‌الاضلاع، مجموع مربع‌های طول دو قطر برابر با مجموع مربع‌های طول هر چهار ضلع آن است**:

$$
d_1^2 + d_2^2 = 2 a^2 + 2 b^2,
$$

که در آن $d_1, d_2$ طول دو قطر و $a, b$ طول دو ضلع مجاور هستند.
::::

:::::

:::example[بررسی عددی عینی]
1. **ضلع‌های عمود (مستطیل $3 \times 4$):** قرار دهید $\mathbf{x} = (3, 0)$ و $\mathbf{y} = (0, 4)$ در $\mathbb{R}^2$. قطرها برابر $\mathbf{x} + \mathbf{y} = (3, 4)$ و $\mathbf{x} - \mathbf{y} = (3, -4)$ هستند که هر دو طول $5$ دارند:
   $$
   \begin{aligned}
   |\mathbf{x} + \mathbf{y}|^2 + |\mathbf{x} - \mathbf{y}|^2
   &= 5^2 + 5^2 = 50 \\
   &= 2(9) + 2(16) = 2|\mathbf{x}|^2 + 2|\mathbf{y}|^2.
   \end{aligned}
   $$
2. **ضلع‌های غیرعمود:** قرار دهید $\mathbf{x} = (1, 2)$ و $\mathbf{y} = (2, 1)$ در $\mathbb{R}^2$. آنگاه $\mathbf{x} + \mathbf{y} = (3, 3)$ و $\mathbf{x} - \mathbf{y} = (-1, 1)$ است، پس
   $$
   \begin{aligned}
   |\mathbf{x} + \mathbf{y}|^2 + |\mathbf{x} - \mathbf{y}|^2
   &= (9 + 9) + (1 + 1) = 20 \\
   &= 2(5) + 2(5) = 2|\mathbf{x}|^2 + 2|\mathbf{y}|^2.
   \end{aligned}
   $$
:::

::::::

:::pitfall[خطاهای رایج و حالت‌های مرزی]
1. **اشتباه علامت در قطر دوم:** بردار واصل $\mathbf{y}$ به $\mathbf{x}$ برابر $\mathbf{x} - \mathbf{y}$ (یا از $\mathbf{x}$ به $\mathbf{y}$ برابر $\mathbf{y} - \mathbf{x}$) است که هر دو نُرم اقلیدسی یکسان $|\mathbf{x} - \mathbf{y}| = |\mathbf{y} - \mathbf{x}|$ دارند. اشتباه گرفتن $|\mathbf{x} - \mathbf{y}|^2$ با $|\mathbf{x}|^2 - |\mathbf{y}|^2$ در هر جایی که $\mathbf{x} \cdot \mathbf{y} \ne 0$ باشد تساوی را برهم می‌زند.
2. **انتظار برقراری قانون متوازی‌الاضلاع برای همهٔ نُرم‌ها:** هر نُرمی روی $\mathbb{R}^k$ در این اتحاد صدق نمی‌کند! برای مثال، نُرم $\ell^1$ به صورت $|\mathbf{x}|_1 = |x_1| + |x_2|$ در $\mathbb{R}^2$ می‌دهد $|(1,0) + (0,1)|_1^2 + |(1,0) - (0,1)|_1^2 = 2^2 + 2^2 = 8 \ne 2(1^2) + 2(1^2) = 4$.
:::

:::remark[نگرش کلان و پیوندها]
قانون متوازی‌الاضلاع یک سوی یک دوگانگی بنیادی در آنالیز تابعی است. اگر دو بسط گام ۱ را به جای جمع کردن از هم کم کنیم، **اتحاد قطبش** را به دست می‌آوریم:

$$
\begin{aligned}
\mathbf{x} \cdot \mathbf{y}
= \frac{1}{4}\bigl(|\mathbf{x} + \mathbf{y}|^2 - |\mathbf{x} - \mathbf{y}|^2\bigr),
\end{aligned}
$$

که ضرب داخلی را صرفاً از روی نُرم بازسازی می‌کند. بنا بر قضیهٔ یوردان–فون نویمان، یک نُرم روی فضای برداری حقیقی از یک ضرب داخلی ناشی می‌شود اگر و تنها اگر در قانون متوازی‌الاضلاع صدق کند. در حالت خاص مستطیل ($\mathbf{x} \cdot \mathbf{y} = 0$ که در آن $|\mathbf{x} + \mathbf{y}| = |\mathbf{x} - \mathbf{y}|$ است)، این اتحاد به قضیهٔ فیثاغورث $|\mathbf{x} + \mathbf{y}|^2 = |\mathbf{x}|^2 + |\mathbf{y}|^2$ فروکاسته می‌شود.
:::
