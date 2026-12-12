---
uid: MK-Z6XVAH
kind: problem
subtype: university_proof
slug: rudin-ch2-ex-24
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:2a275c4b29fa"
translators:
  - "process:ai-translator/2.0"
title_fa: تمرین ۲.۲۴ رودین — جدایی‌پذیری فضای متری با خاصیت وجود نقطهٔ حدی برای هر زیرمجموعهٔ نامتناهی
title_en: Rudin Ex. 2.24 — Limit-Point Compactness Implies Separability in Metric Spaces
aliases: []
slogan_fa: اثبات جدایی‌پذیری هر فضای متری که هر زیرمجموعهٔ نامتناهی آن نقطهٔ حدی دارد، با پوشش متناهی گوی‌های ۱/n
slogan_en: Proving that a metric space in which every infinite subset has a limit point is separable via finite 1/n-nets
msc_primary: '54E35'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: analyze
bloom_knowledge: conceptual
dok: 3
sources:
  - rudin-pma-3e#Ex2.24:p45
authors:
  - human:arsalan-dalvand
created: '2026-12-04T15:20:00Z'
updated: '2026-12-04T15:20:00Z'
rel_requires:
  - metric-spaces-and-standard-examples
  - neighborhoods-limit-points-and-open-closed-sets
  - neighborhoods-open-and-infinite-limit-points
  - countable-union-and-countability-of-q
  - archimedean-property-and-density-of-q
rel_applies_theorem:
  - neighborhoods-open-and-infinite-limit-points
  - countable-union-and-countability-of-q
  - archimedean-property-and-density-of-q
rel_uses_technique:
  - strategy-reexpressing-negations-and-contradiction
  - strategy-proving-existential-goals
tags:
  - فضای_جدایی‌پذیر
  - نقطه_حدی
  - فشردگی
  - فضای_متری
  - رودین_فصل_۲
---

:::question[تمرین ۲.۲۴ — فضاهای متری با خاصیت نقطهٔ حدی هر زیرمجموعهٔ نامتناهی جدایی‌پذیرند]{#problem}
فرض کنید $X$ یک فضای متری باشد که در آن هر زیرمجموعهٔ نامتناهی دارای یک نقطهٔ حدی است. ثابت کنید $X$ جدایی‌پذیر است.

*راهنمایی:* عدد $\delta > 0$ را ثابت بگیرید و $x_1 \in X$ را انتخاب کنید. پس از انتخاب $x_1, \dots, x_j \in X$، در صورت امکان $x_{j+1} \in X$ را طوری انتخاب کنید که به ازای $i = 1, \dots, j$ داشته باشیم $d(x_i, x_{j+1}) \ge \delta$. نشان دهید این فرایند باید پس از شمار متناهی گام متوقف شود و در نتیجه $X$ را می‌توان با شمار متناهی همسایگی به شعاع $\delta$ پوشاند. قرار دهید $\delta = 1/n$ ($n = 1, 2, 3, \dots$) و مرکزهای همسایگی‌های متناظر را در نظر بگیرید.
:::

:::hint[راهنمایی ۱: صورت‌بندی و چیدمان]{#tier-1 tier=1 foldable}
به ازای هر $\delta > 0$ ثابت، یک مجموعهٔ حریصانهٔ $\delta$-جداشوندهٔ $\{x_1, x_2, \dots\}$ بسازید. در گام $j+1$، تا زمانی که نقطه‌ای با فاصلهٔ دست‌کم $\delta$ از همهٔ نقاط پیشین $x_1, \dots, x_j$ وجود داشته باشد، یکی از آن‌ها را به عنوان $x_{j+1}$ برگزینید.
:::

:::hint[راهنمایی ۲: ایدهٔ کلیدی و ابزارها]{#tier-2 tier=2 foldable}
اگر انتخاب حریصانه هرگز متوقف نشود، $\{x_1, x_2, \dots\}$ زیرمجموعه‌ای نامتناهی از $X$ خواهد بود که فاصلهٔ هر دو نقطهٔ متمایز آن دست‌کم $\delta$ است. بنا بر فرض، این مجموعه نقطهٔ حدی $p \in X$ دارد و آنگاه $N_{\delta/2}(p)$ دست‌کم دو نقطهٔ متمایز $x_m, x_n$ را در بر می‌گیرد ([[neighborhoods-open-and-infinite-limit-points|قضیهٔ ۲.۲۰ رودین]])، که با نامساوی مثلثی $d(x_m, x_n) \le d(x_m, p) + d(p, x_n) < \delta$ در تناقض است.
:::

:::hint[راهنمایی ۳: اسکلت برهان]{#tier-3 tier=3 foldable}
1. به برهان خلف ثابت کنید به ازای هر $\delta > 0$ انتخاب حریصانهٔ $\delta$-جداشونده پس از شمار متناهی نقطهٔ $x_1, \dots, x_m$ متوقف می‌شود.

2. از توقف فرایند نتیجه بگیرید $X = \bigcup_{i=1}^m N_\delta(x_i)$. (اگر نقطه‌ای چون $x \in X$ بیرون از همهٔ این گوی‌های به شعاع $\delta$ بود، $d(x_i, x) \ge \delta$ برای همهٔ $i$ برقرار می‌ماند و فرایند ادامه می‌یافت.)

3. این نتیجه را برای $\delta = 1/n$ ($n \ge 1$) به کار ببرید تا مجموعه‌های متناهی $F_n \subseteq X$ با $X = \bigcup_{p \in F_n} N_{1/n}(p)$ به دست آیند، و ثابت کنید $D = \bigcup_{n=1}^\infty F_n$ شمارا و در $X$ چگال است.
:::

::::::solution[راه‌حل کامل و استوار]{#solution foldable}

:::tip[جرقهٔ کلیدی]
هر مجموعهٔ نامتناهی با فاصلهٔ دوتایی دست‌کم $\delta$ نقطهٔ حدی می‌سازد که همسایگی $\delta/2$-آن دو نقطهٔ متمایز را در فاصلهٔ کمتر از $\delta$ به دام می‌اندازد. پس انتخاب حریصانهٔ $\delta$-جداشونده ناگزیر پس از گام‌های متناهی متوقف می‌شود و شبکه‌های متناهی $1/n$ را برای ساخت زیرمجموعهٔ شمارای چگال به دست می‌دهد.
:::

:::::proof[جدایی‌پذیری فضای متری دارای نقطهٔ حدی برای هر زیرمجموعهٔ نامتناهی]{#proof-ex24}

::::step[گام ۱: توقف انتخاب حریصانهٔ $\delta$-جداشونده پس از شمار متناهی گام]{#step-1 cites="neighborhoods-open-and-infinite-limit-points,metric-spaces-and-standard-examples"}
اگر $X = \emptyset$ باشد، آنگاه $D = \emptyset$ به‌طور تهی یک زیرمجموعهٔ حداکثر شمارا و چگال است؛ از این پس فرض می‌کنیم $X \neq \emptyset$.

مقدار $\delta > 0$ را دلخواه ثابت بگیرید و $x_1 \in X$ را انتخاب کنید. به‌طور بازگشتی، پس از انتخاب $x_1, \dots, x_j \in X$، اگر نقطه‌ای چون $x \in X$ وجود داشته باشد به‌طوری که

$$
d(x_i, x) \ge \delta \qquad (i = 1, \dots, j),
$$

یکی از این نقاط را برگزینید و $x_{j+1} = x$ قرار دهید؛ در غیر این صورت متوقف شوید.

به برهان خلف ثابت می‌کنیم این فرایند باید پس از شمار متناهی گام متوقف شود. فرض کنید فرایند تا بی‌نهایت ادامه یابد و دنبالهٔ نامتناهی $x_1, x_2, x_3, \dots$ در $X$ تولید شود به‌طوری که به ازای هر $i < j$ داشته باشیم $d(x_i, x_j) \ge \delta$. بنا بر تقارن متریک $d$، داریم:

$$
d(x_i, x_j) \ge \delta \qquad \text{for all } i \neq j.
$$

به‌ویژه، چون $\delta > 0$ است، نقاط $x_1, x_2, x_3, \dots$ دوبه‌دو متمایزند و بنابراین $E = \{x_1, x_2, x_3, \dots\}$ یک زیرمجموعهٔ نامتناهی از $X$ است. بنا بر فرض مسئله، $E$ دارای یک نقطهٔ حدی $p \in X$ است.

همسایگی $N_{\delta/2}(p)$ را در نظر بگیرید. بنا بر [[neighborhoods-open-and-infinite-limit-points|قضیهٔ ۲.۲۰ رودین]]، هر همسایگی یک نقطهٔ حدی $E$ شامل بی‌شمار نقطه از $E$ است. به‌ویژه، $N_{\delta/2}(p)$ دست‌کم دو نقطهٔ متمایز $x_m, x_n \in E$ ($m \neq n$) را در بر می‌گیرد. آنگاه $d(p, x_m) < \delta / 2$ و $d(p, x_n) < \delta / 2$ است، پس بنا بر نامساوی مثلثی و تقارن $d$ داریم:

$$
d(x_m, x_n) \le d(x_m, p) + d(p, x_n) < \frac{\delta}{2} + \frac{\delta}{2} = \delta,
$$

که با $d(x_m, x_n) \ge \delta$ در تناقض است. بنابراین فرایند باید پس از شمار متناهی گام متوقف شود و زیرمجموعهٔ متناهی $F_\delta = \{x_1, \dots, x_m\} \subseteq X$ را به دست دهد.
::::

::::step[گام ۲: پوشش متناهی با همسایگی‌های به شعاع $\delta$]{#step-2 uses="step-1"}
چون انتخاب در گام $m$ متوقف شد، هیچ $x \in X$ای وجود ندارد که به ازای هر $i \in \{1, \dots, m\}$ در $d(x_i, x) \ge \delta$ صدق کند. با نقیض کردن این شرط، به ازای هر $x \in X$ دست‌کم یک اندیس $i \in \{1, \dots, m\}$ وجود دارد به‌طوری که $d(x_i, x) < \delta$، یعنی $x \in N_\delta(x_i)$. در نتیجه،

$$
X = \bigcup_{i=1}^m N_\delta(x_i) = \bigcup_{p \in F_\delta} N_\delta(p).
$$
::::

::::step[گام ۳: انتخاب $\delta = 1/n$ و بررسی شمارا بودن اجتماع مرکزها]{#step-3 uses="step-2" cites="countable-union-and-countability-of-q,archimedean-property-and-density-of-q,rudin-countability-bridge"}
به ازای هر عدد صحیح مثبت $n \in \mathbb{N}$، گام‌های ۱ و ۲ را با $\delta = 1/n$ به کار ببرید تا مجموعهٔ متناهی و ناتهی $F_n \subseteq X$ با شرط زیر به دست آید:

$$
X = \bigcup_{p \in F_n} N_{1/n}(p).
$$

تعریف کنید:

$$
D = \bigcup_{n=1}^\infty F_n \subseteq X.
$$

هر $F_n$ متناهی (و لذا حداکثر شمارا) است، و $D$ اجتماع شمارای مجموعه‌های متناهی است؛ پس بنا بر [[countable-union-and-countability-of-q|نتیجهٔ قضیهٔ ۲.۱۲ رودین]]، $D$ حداکثر شمارا است.

افزون بر این، هرگاه $X$ نامتناهی باشد، $D$ به‌راستی شمارای نامتناهی (مطابق تعریف ۲.۴ رودین) است. اگر $D$ متناهی و $X$ نامتناهی می‌بود، می‌توانستیم $x \in X \setminus D$ برگزینیم، $\eta = \min_{y \in D} d(x, y) > 0$ قرار دهیم و $n \in \mathbb{N}$ را با $1/n < \eta$ انتخاب کنیم ([[archimedean-property-and-density-of-q|قضیهٔ ۱.۲۰(الف) رودین]]). آنگاه $x \in N_{1/n}(p)$ برای عضوی چون $p \in F_n \subseteq D$ برقرار می‌شد و $d(x, p) < 1/n < \eta \le d(x, p)$ به تناقض می‌انجامید.
::::

::::step[گام ۴: بررسی چگالی $D$ در $X$]{#step-4 uses="step-3" cites="archimedean-property-and-density-of-q,neighborhoods-limit-points-and-open-closed-sets"}
فرض کنید $x \in X$ و $r > 0$ شعاع دلخواهی باشد. بنا بر خاصیت ارشمیدسی ([[archimedean-property-and-density-of-q|قضیهٔ ۱.۲۰(الف) رودین]])، عدد صحیح مثبت $n \in \mathbb{N}$ وجود دارد به‌طوری که $n > 1/r$، یعنی $1/n < r$.

از آنجا که $X = \bigcup_{p \in F_n} N_{1/n}(p)$ است، نقطه‌ای چون $p \in F_n \subseteq D$ وجود دارد به‌طوری که $x \in N_{1/n}(p)$، یعنی

$$
d(x, p) < \frac{1}{n} < r,
$$

پس $p \in N_r(x) \cap D$. اکنون یا $x \in D$ است یا $x \notin D$؛ در حالت دوم، به ازای هر $r > 0$ نقطه‌ای چون $p \in D$ با $p \neq x$ در $N_r(x)$ هست، پس $x$ نقطهٔ حدی $D$ است. بنابراین هر $x \in X$ یا عضوی از $D$ است یا نقطهٔ حدی آن، و بنا بر [[neighborhoods-limit-points-and-open-closed-sets|تعریف ۲.۱۸(د) رودین]]، $D$ در $X$ چگال است.

بنابراین $X$ دارای زیرمجموعهٔ شمارای چگال $D$ است، پس $X$ جدایی‌پذیر است.
::::

:::::

::::::

:::pitfall[خطاهای رایج و حالت‌های مرزی]
1. **به‌کارگیری نامساوی اکید $d(x_i, x_{j+1}) > \delta$ به جای $d(x_i, x_{j+1}) \ge \delta$:** اگر شرط انتخاب $d(x_i, x_{j+1}) > \delta$ بود، توقف فرایند تنها $d(x_i, x) \le \delta$ (گوی بسته) را تضمین می‌کرد و نه $x \in N_\delta(x_i)$. استفاده از $d(x_i, x_{j+1}) \ge \delta$ نقیض را دقیقاً به $d(x_i, x) < \delta$ تبدیل می‌کند و پوشش باز $X$ به دست می‌آید.

2. **گرفتن $N_\delta(p)$ به جای $N_{\delta/2}(p)$ در گام ۱:** در اطراف نقطهٔ حدی $p$ از $E$، همسایگی $N_\delta(p)$ تنها فاصلهٔ میان $x_m, x_n \in E$ را با $d(x_m, x_n) < 2\delta$ کران‌دار می‌کند که با $d(x_m, x_n) \ge \delta$ تناقض ندارد. حتماً باید شعاع را نصف کرده و $\delta/2$ بگیرید.

3. **فراموش کردن بررسی نامتناهی بودن $E$ در گام ۱:** اگر متمایز بودن نقاط $x_1, x_2, \dots$ بررسی نشود، ممکن است مجموعهٔ $\{x_1, x_2, \dots\}$ متناهی باشد. شرط $d(x_i, x_j) \ge \delta > 0$ برای $i \neq j$ متمایز بودن همهٔ جمله‌ها را تضمین می‌کند و نامتناهی بودن $E \subseteq X$ را مسلم می‌سازد.
:::

:::remark[نگرش کلان و پیوندها]
این تمرین گام توپولوژیکی کلیدی به سوی هم‌ارزی **فشردگی به معنای نقطهٔ حدی** و **فشردگی** در فضاهای متری را برمی‌دارد. همراه با [[rudin-ch2-ex-23|تمرین ۲.۲۳ رودین]] یک پایهٔ شمارا برای $X$ می‌سازد، که تمرین ۲.۲۶ رودین از آن برای استخراج زیرپوشش شمارا و سپس متناهی بهره می‌برد.

همچنین توجه کنید که گام ۲ دقیقاً **کران‌داری کلی** را ثابت می‌کند: به ازای هر $\delta > 0$، فضای $X$ با شمار متناهی گوی به شعاع $\delta$ پوشیده می‌شود.
:::
