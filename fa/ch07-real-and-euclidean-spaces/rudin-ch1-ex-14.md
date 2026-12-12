---
uid: MK-FQVHY4
kind: problem
subtype: university_calc
slug: rudin-ch1-ex-14
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:e5bcf50721da"
translators:
  - "process:ai-translator/2.0"
title_fa: «تمرین ۱.۱۴ رودین — محاسبهٔ |1+z|^2 + |1-z|^2 روی دایرهٔ یکه»
title_en: "Rudin Ex. 1.14 — Computing |1 + z|^2 + |1 - z|^2 on the Unit Circle"
slogan_fa: بسط مزدوج مختلط و قانون متوازی‌الاضلاع مقدار ثابت ۴ را برای |1+z|^2 + |1-z|^2 به ازای هر |z| = 1 به دست می‌دهند
slogan_en: Conjugate expansion and the parallelogram law show |1 + z|^2 + |1 - z|^2 equals 4 for every z with |z| = 1.
msc_primary: '26A03'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: apply
bloom_knowledge: procedural
dok: 2
sources:
  - rudin-pma-3e#Ch1.Ex14:p23
authors:
  - human:arsalan-dalvand
created: '2026-12-04T12:00:00Z'
updated: '2026-12-04T12:00:00Z'
rel_requires:
  - complex-field-and-modulus
rel_applies_theorem:
  - complex-field-and-modulus
tags:
  - اعداد_مختلط
  - مزدوج_مختلط
  - قانون_متوازی‌الاضلاع
  - محاسبه
  - رودین
---

:::question[تمرین ۱.۱۴ — مجموع مربع‌ها روی دایرهٔ یکه]{#problem}
اگر :hyp[$z$ عدد مختلطی باشد که در $|z| = 1$ یعنی $z\overline{z} = 1$ صدق کند]{#H1}، مقدار زیر را محاسبه کنید:
$$
|1 + z|^2 + |1 - z|^2.
$$
:::

:::hint[راهنمایی ۱: صورت‌بندی و چیدمان]{#tier-1 tier=1 foldable}
از تعریف ۱.۳۲ در [[complex-field-and-modulus|میدان مختلط و قدر مطلق]] استفاده کنید: برای هر $w \in \mathbb{C}$ داریم $|w|^2 = w\overline{w}$ و نه $w^2$. این رابطه را برای $w = 1 + z$ و $w = 1 - z$ به کار برید.
:::

:::hint[راهنمایی ۲: ایدهٔ کلیدی و ابزارها]{#tier-2 tier=2 foldable}
بنا بر قضیهٔ ۱.۳۱(الف) رودین ([[complex-field-and-modulus|میدان مختلط و قدر مطلق]])، چون $\overline{1} = 1$ است، داریم $\overline{1 + z} = 1 + \overline{z}$ و $\overline{1 - z} = 1 - \overline{z}$. هر دو حاصل‌ضرب $(1 + z)(1 + \overline{z})$ و $(1 - z)(1 - \overline{z})$ را باز کنید و ببینید جملات متقاطع چگونه حذف می‌شوند.
:::

:::hint[راهنمایی ۳: اسکلت برهان]{#tier-3 tier=3 foldable}
1. رابطه‌های $|1 + z|^2 = 1 + z + \overline{z} + z\overline{z}$ و $|1 - z|^2 = 1 - z - \overline{z} + z\overline{z}$ را حساب کنید.
2. آن‌ها را جمع بزنید تا اتحاد کلی $|1 + z|^2 + |1 - z|^2 = 2 + 2|z|^2$ به دست آید.
3. شرط $|z| = 1$ (یعنی $z\overline{z} = 1$) را جایگذاری کنید تا مقدار $4$ حاصل شود.
:::

::::::solution[راه‌حل کامل و استوار]{#solution foldable}

**پاسخ:** $|1 + z|^2 + |1 - z|^2 = 4$.

:::tip[جرقهٔ کلیدی]
به‌جای $w^2$ از $|w|^2 = w\overline{w}$ بهره بگیرید؛ جمع کردن $(1 + z)(1 + \overline{z})$ و $(1 - z)(1 - \overline{z})$ بلافاصله جمله‌های متقاطع $\pm(z + \overline{z})$ را خنثی می‌کند.
:::

:::::proof[بسط مستقیم مزدوج مختلط و تفسیر هندسی]

::::step[گام ۱: بسط هر یک از مربع‌های قدر مطلق با مزدوج مختلط]{uses="H1" cites="complex-field-and-modulus"}
بنا بر تعریف ۱.۳۲ در [[complex-field-and-modulus|میدان مختلط و قدر مطلق]]، برای هر $w \in \mathbb{C}$ داریم $|w|^2 = w\overline{w}$. افزون بر این، چون $1 \in \mathbb{R}$ است، داریم $\overline{1} = 1$، و قضیهٔ ۱.۳۱(الف) نتیجه می‌دهد $\overline{1 + z} = 1 + \overline{z}$ و $\overline{1 - z} = 1 - \overline{z}$. با بسط دادن هر دو مربع قدر مطلق داریم:
$$
\begin{aligned}
|1 + z|^2 &= (1 + z)\overline{(1 + z)} = (1 + z)(1 + \overline{z}) = 1 + z + \overline{z} + z\overline{z}, \\
|1 - z|^2 &= (1 - z)\overline{(1 - z)} = (1 - z)(1 - \overline{z}) = 1 - z - \overline{z} + z\overline{z}.
\end{aligned}
$$
::::

::::step[گام ۲: جمع کردن و حذف جملات متقاطع]{uses="H1" cites="complex-field-and-modulus,field-axioms-and-arithmetic-props"}
با جمع کردن این دو عبارت، جملهٔ $+z + \overline{z}$ با $-z - \overline{z}$ خنثی می‌شود:
$$
\begin{aligned}
|1 + z|^2 + |1 - z|^2 &= (1 + 1) + (z + \overline{z} - z - \overline{z}) + 2 z\overline{z} \\
&= 2 + 2 z\overline{z}.
\end{aligned}
$$
با جایگذاری فرض $z\overline{z} = |z|^2 = 1$ به دست می‌آوریم:
$$
|1 + z|^2 + |1 - z|^2 = 2 + 2(1) = 4. \quad \blacksquare
$$

:::warrant[چرا این تساوی از نظر هندسی برابر ۴ است؟]
برای هر $u, v \in \mathbb{C}$ دلخواه، همین محاسبهٔ مزدوج مختلط قانون متوازی‌الاضلاع $|u + v|^2 + |u - v|^2 = 2|u|^2 + 2|v|^2$ را ثابت می‌کند. در اینجا $u = 1$ و $v = z$ دارای اندازهٔ $|u| = |v| = 1$ هستند؛ پس متوازی‌الاضلاع ساخته‌شده با $1$ و $z$ یک لوزی به ضلع $1$ است که قطرهایش در $|1 + z|^2 + |1 - z|^2 = 4 \cdot 1^2 = 4$ صدق می‌کنند.

به‌طور هم‌ارز، برای $z \neq \pm 1$، مثلث با رئوس $-1, z, 1$ محاط در دایرهٔ یکه و روی قطر $[-1, 1]$ به طول $2$ است. بنا بر قضیهٔ تالس زاویهٔ رأس $z$ قائمه است و قضیهٔ فیثاغورس نتیجه می‌دهد $|z - (-1)|^2 + |1 - z|^2 = |1 - (-1)|^2 = 2^2 = 4$.
:::
::::

:::::

:::example[بررسی عددی عینی]
نقطهٔ غیرمحوری $z = \frac{3}{5} + \frac{4}{5}i$ را روی دایرهٔ یکه بیازمایید، که در $|z|^2 = \left(\frac{3}{5}\right)^2 + \left(\frac{4}{5}\right)^2 = \frac{9 + 16}{25} = 1$ صدق می‌کند:
$$
\begin{aligned}
|1 + z|^2 &= \left|\frac{8}{5} + \frac{4}{5}i\right|^2 = \left(\frac{8}{5}\right)^2 + \left(\frac{4}{5}\right)^2 = \frac{64 + 16}{25} = \frac{80}{25}, \\
|1 - z|^2 &= \left|\frac{2}{5} - \frac{4}{5}i\right|^2 = \left(\frac{2}{5}\right)^2 + \left(-\frac{4}{5}\right)^2 = \frac{4 + 16}{25} = \frac{20}{25}.
\end{aligned}
$$
جمع کردن دو جمله می‌دهد $|1 + z|^2 + |1 - z|^2 = \frac{80}{25} + \frac{20}{25} = \frac{100}{25} = 4$، که نتیجهٔ کلی را تأیید می‌کند.
:::

::::::

:::pitfall[خطاهای رایج و حالت‌های مرزی]
1. **اشتباه گرفتن $|w|^2$ با $w^2$:** نوشتن $|1 + z|^2 = (1 + z)^2 = 1 + 2z + z^2$ برای هر $z \notin \mathbb{R}$ نادرست است (مثلاً برای $z = i$، داریم $|1 + i|^2 = 2$، حال آنکه $(1 + i)^2 = 2i$ است). همواره از $|w|^2 = w\overline{w}$ استفاده کنید.
2. **امتحان کردن تنها در چند نقطهٔ نمونه:** آزمایش $z = 1$ ($2^2 + 0^2 = 4$) یا $z = i$ ($2 + 2 = 4$) مقدار $4$ را پیش‌بینی می‌کند. با این حال، یک محاسبهٔ معتبر باید درستی تساوی را برای *همهٔ* $z$هایی که در $z\overline{z} = 1$ صدق می‌کنند ثابت کند.
3. **حالت‌های تباهیدهٔ $z = \pm 1$:** در تصویر مثلث قائم‌الزاویهٔ تالس، نقاط $z = 1$ و $z = -1$ مثلث را به یک پاره‌خط تقلیل می‌دهند، با این حال استخراج جبری بدون هیچ شرط اضافی برقرار است ($|1 + 1|^2 + |1 - 1|^2 = 4 + 0 = 4$).
:::

:::remark[نگرش کلان و پیوندها]
این محاسبه حالت خاص روی دایرهٔ یکه از **قانون متوازی‌الاضلاع** در $\mathbb{R}^k$ است (نک. [[rudin-ch1-ex-17|تمرین ۱.۱۷]]): $|x + y|^2 + |x - y|^2 = 2|x|^2 + 2|y|^2$. در آنالیز تابعی، قضیهٔ جردن–فون نویمان ثابت می‌کند که یک فضای برداری نُرم‌دار از یک ضرب داخلی به دست می‌آید اگر و تنها اگر نُرم آن در این قانون متوازی‌الاضلاع صدق کند.
:::
