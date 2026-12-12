---
uid: MK-X647QK
kind: problem
subtype: university_proof
slug: rudin-ch2-ex-25
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:651ca586b801"
translators:
  - "process:ai-translator/2.0"
title_fa: تمرین ۲.۲۵ رودین — پایهٔ شمارا و جدایی‌پذیری هر فضای متری فشرده
title_en: Rudin Ex. 2.25 — Countable Base and Separability of Compact Metric Spaces
aliases: []
slogan_fa: اثبات وجود پایهٔ شمارا و در نتیجه جدایی‌پذیری هر فضای متری فشرده از راه پوشش‌های متناهی با شعاع ۱/n
slogan_en: Every compact metric space has a countable base (via finite 1/n-covers) and is therefore separable
msc_primary: '54D30'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: analyze
bloom_knowledge: conceptual
dok: 3
sources:
  - rudin-pma-3e#Ex2.25:p45
authors:
  - human:arsalan-dalvand
created: '2026-12-04T15:20:00Z'
updated: '2026-12-04T15:20:00Z'
rel_requires:
  - open-covers-and-compact-sets
  - neighborhoods-open-and-infinite-limit-points
  - neighborhoods-limit-points-and-open-closed-sets
  - countable-union-and-countability-of-q
  - archimedean-property-and-density-of-q
  - rudin-ch2-ex-23
rel_applies_theorem:
  - open-covers-and-compact-sets
  - neighborhoods-open-and-infinite-limit-points
  - countable-union-and-countability-of-q
  - archimedean-property-and-density-of-q
rel_uses_technique:
  - strategy-proving-existential-goals
  - strategy-proving-universal-goals
tags:
  - فشردگی
  - پایه_شمارا
  - فضای_جدایی‌پذیر
  - فضای_متری
  - رودین_فصل_۲
---

:::question[تمرین ۲.۲۵ — پایهٔ شمارا و جدایی‌پذیری فضاهای متری فشرده]{#problem}
ثابت کنید هر فضای متری فشردهٔ $K$ دارای یک پایهٔ شمارا است، و بنابراین $K$ جدایی‌پذیر است.

*راهنمایی:* به ازای هر عدد صحیح مثبت $n$، شمار متناهی همسایگی به شعاع $1/n$ وجود دارد که اجتماع آن‌ها $K$ را می‌پوشاند.
:::

:::hint[راهنمایی ۱: صورت‌بندی و چیدمان]{#tier-1 tier=1 foldable}
به ازای هر عدد صحیح مثبت $n \in \mathbb{N}$، پوشش باز $\mathcal{U}_n = \{N_{1/n}(p) : p \in K\}$ از $K$ را در نظر بگیرید. بنا بر فشردگی ([[open-covers-and-compact-sets|تعریف ۲.۳۲ رودین]])، $\mathcal{U}_n$ دارای یک زیرپوشش متناهی است که با زیرمجموعهٔ متناهی $F_n \subseteq K$ اندیس‌گذاری می‌شود.
:::

:::hint[راهنمایی ۲: ایدهٔ کلیدی و ابزارها]{#tier-2 tier=2 foldable}
دو مسیر مکمل برهان را به‌تمامی کامل می‌کنند:

1. به‌طور مستقیم، خانوادهٔ $\mathcal{B}_0 = \{N_{1/n}(p) : n \in \mathbb{N},\; p \in F_n\}$ یک پایهٔ شمارا برای $K$ است. به ازای $x \in G$ با $N_\varepsilon(x) \subseteq G$، عدد $n > 2/\varepsilon$ و $p \in F_n$ با $x \in N_{1/n}(p)$ را برگزینید تا $x \in N_{1/n}(p) \subseteq N_\varepsilon(x) \subseteq G$ شود. هر فضای دارای پایهٔ شمارا با انتخاب یک نقطه از هر عضو ناتهی پایه جدایی‌پذیر است.

2. به‌طور هم‌ارز، $D = \bigcup_{n=1}^\infty F_n$ یک زیرمجموعهٔ شمارای چگال از $K$ است، و [[rudin-ch2-ex-23|تمرین ۲.۲۳ رودین]] پایهٔ شمارای $\{N_r(p) : p \in D,\; r \in \mathbb{Q}_+\}$ را می‌سازد.
:::

:::hint[راهنمایی ۳: اسکلت برهان]{#tier-3 tier=3 foldable}
1. برای هر $n \in \mathbb{N}$، با استفاده از فشردگی و قضیهٔ ۲.۱۹ رودین، زیرمجموعهٔ متناهی $F_n \subseteq K$ را چنان بیابید که $K = \bigcup_{p \in F_n} N_{1/n}(p)$.

2. نشان دهید $\mathcal{B}_0 = \{N_{1/n}(p) : n \in \mathbb{N},\; p \in F_n\}$ خانواده‌ای حداکثر شمارا از مجموعه‌های باز است و با نامساوی مثلثی ($2/n < \varepsilon$) پایهٔ $K$ را تشکیل می‌دهد.

3. حکم کلی «داشتن پایهٔ شمارا $\implies$ جدایی‌پذیری» را با برگزیدن یک نقطه از هر عضو ناتهی پایه ثابت کنید. همچنین نشان دهید $D = \bigcup_{n=1}^\infty F_n$ زیرمجموعهٔ شمارای چگال $K$ است (و کاربرد [[rudin-ch2-ex-23|تمرین ۲.۲۳]] روی $D$ را یادآور شوید).
:::

::::::solution[راه‌حل کامل و استوار]{#solution foldable}

:::tip[جرقهٔ کلیدی]
فشردگی هر پوشش باز $\{N_{1/n}(p) : p \in K\}$ را به مجموعهٔ متناهی $F_n \subseteq K$ فرومی‌کاهد. با تغییر $n \in \mathbb{N}$، اجتماع این شبکه‌های متناهی پایهٔ شمارای $\mathcal{B}_0$ را می‌سازد، زیرا $2/n < \varepsilon$ گوی $N_{1/n}(p)$ را درون $N_\varepsilon(x)$ نگه می‌دارد.
:::

:::::proof[فضاهای متری فشرده دارای پایهٔ شمارا و در نتیجه جدایی‌پذیرند]{#proof-ex25}

::::step[گام ۱: استخراج پوشش‌های متناهی به شعاع $1/n$ از راه فشردگی]{#step-1 cites="open-covers-and-compact-sets,neighborhoods-open-and-infinite-limit-points"}
فرض کنید $(K, d)$ یک فضای متری فشرده باشد. (همانند تمرین‌های ۲.۲۲ تا ۲.۲۴، اگر $K = \emptyset$ باشد، $\emptyset$ به‌طور تهی پایهٔ حداکثر شمارا و چگال است؛ برای $K$ متناهی نیز «شمارا» به معنای حداکثر شمارا است و برای $K$ نامتناهی هر دو ساخت شمارای نامتناهی‌اند. از این پس فرض می‌کنیم $K \neq \emptyset$.)

به ازای هر عدد صحیح مثبت $n \in \mathbb{N}$ ($n = 1, 2, 3, \dots$)، خانوادهٔ همسایگی‌های زیر را در نظر بگیرید:

$$
\mathcal{U}_n = \{ N_{1/n}(p) : p \in K \}.
$$

بنا بر [[neighborhoods-open-and-infinite-limit-points|قضیهٔ ۲.۱۹ رودین]]، هر $N_{1/n}(p)$ زیرمجموعهٔ بازی از $K$ است. از آنجا که به ازای هر $p \in K$ داریم $p \in N_{1/n}(p)$، برقرار است $K = \bigcup_{p \in K} N_{1/n}(p)$، پس $\mathcal{U}_n$ یک پوشش باز برای $K$ است. چون $K$ فشرده است ([[open-covers-and-compact-sets|تعریف ۲.۳۲ رودین]])، $\mathcal{U}_n$ شامل یک زیرپوشش متناهی است؛ یعنی زیرمجموعهٔ متناهی $F_n \subseteq K$ وجود دارد به‌طوری که

$$
K = \bigcup_{p \in F_n} N_{1/n}(p).
$$

:::example[وارسی عددی ملموس ($K = [0, 1]$، $\delta = 1/3$)]
برای فضای فشردهٔ $K = [0, 1]$ و $n = 3$ ($\delta = 1/3$)، شبکهٔ متناهی $F_3 = \{0, 1/3, 2/3, 1\}$ چهار همسایگی می‌دهد که $[0, 1]$ را می‌پوشانند:
$$
N_{1/3}(0) = [0, 1/3),\quad N_{1/3}(1/3) = (0, 2/3),\quad N_{1/3}(2/3) = (1/3, 1),\quad N_{1/3}(1) = (2/3, 1].
$$
هر نقطهٔ $[0, 1]$ دست‌کم در یکی از این چهار همسایگی می‌افتد (توجه کنید $1/3 \in N_{1/3}(1/3)$ و $2/3 \in N_{1/3}(2/3)$)؛ پس $F_3$ چهار گوی به $\mathcal{B}_0$ و چهار مرکز به $D = \bigcup_{n=1}^\infty F_n$ می‌افزاید.
:::
::::

::::step[گام ۲: ساخت مستقیم پایهٔ شمارا از پوشش‌های متناهی]{#step-2 uses="step-1" cites="countable-union-and-countability-of-q,archimedean-property-and-density-of-q,neighborhoods-limit-points-and-open-closed-sets"}
تعریف کنید:

$$
\begin{aligned}
\mathcal{B}_0 &= \{ N_{1/n}(p) : n \in \mathbb{N},\; p \in F_n \} \\
              &= \bigcup_{n=1}^\infty \{ N_{1/n}(p) : p \in F_n \}.
\end{aligned}
$$

هر عضو $\mathcal{B}_0$ یک مجموعهٔ باز در $K$ است ([[neighborhoods-open-and-infinite-limit-points|قضیهٔ ۲.۱۹ رودین]]). از آنجا که هر $\{N_{1/n}(p) : p \in F_n\}$ متناهی است و $\mathcal{B}_0$ اجتماع شمارای مجموعه‌های متناهی است، بنا بر [[countable-union-and-countability-of-q|نتیجهٔ قضیهٔ ۲.۱۲ رودین]]، $\mathcal{B}_0$ حداکثر شمارا است.

برای بررسی اینکه $\mathcal{B}_0$ یک پایه برای $K$ است ([[rudin-ch2-ex-23|تمرین ۲.۲۳ رودین]])، فرض کنید $x \in K$ و $G \subseteq K$ مجموعهٔ بازی با $x \in G$ باشد. چون $G$ باز است، $x$ نقطهٔ درونی $G$ است ([[neighborhoods-limit-points-and-open-closed-sets|تعریف ۲.۱۸(ث)–(ج) رودین]])، پس شعاعی چون $\varepsilon > 0$ با $N_\varepsilon(x) \subseteq G$ وجود دارد. بنا بر خاصیت ارشمیدسی ([[archimedean-property-and-density-of-q|قضیهٔ ۱.۲۰(الف) رودین]])، $n \in \mathbb{N}$ را طوری انتخاب کنید که $n > 2/\varepsilon$، یعنی

$$
\frac{2}{n} < \varepsilon.
$$

چون $K = \bigcup_{p \in F_n} N_{1/n}(p)$، نقطه‌ای چون $p \in F_n$ وجود دارد به‌طوری که $x \in N_{1/n}(p)$، یعنی $d(x, p) < 1/n$. برای هر $y \in N_{1/n}(p)$، نامساوی مثلثی می‌دهد:

$$
d(y, x) \le d(y, p) + d(p, x) < \frac{1}{n} + \frac{1}{n} = \frac{2}{n} < \varepsilon,
$$

پس $y \in N_\varepsilon(x) \subseteq G$. بنابراین $x \in N_{1/n}(p) \subseteq N_\varepsilon(x) \subseteq G$ و $N_{1/n}(p) \in \mathcal{B}_0$. پس $\mathcal{B}_0$ یک پایهٔ شمارا برای $K$ است.
::::

::::step[گام ۳: نتیجه گرفتن جدایی‌پذیری («و بنابراین $K$ جدایی‌پذیر است»)]{#step-3 uses="step-2" cites="neighborhoods-limit-points-and-open-closed-sets,countable-union-and-countability-of-q,archimedean-property-and-density-of-q"}
جدایی‌پذیری را به دو روش هم‌ارز نتیجه می‌گیریم:

1. **نتیجه‌گیری کلی از هر پایهٔ شمارا:** فرض کنید $\{V_m\}$ هر پایهٔ حداکثر شمارا برای $K$ باشد. از هر $V_m$ ناتهی یک نقطهٔ $q_m \in V_m$ برگزینید و $D_0 = \{q_m : V_m \neq \emptyset\}$ قرار دهید. چون نگاشتی پوشا از مجموعهٔ اندیس‌ها به $D_0$ هست، $D_0$ حداکثر شمارا است.

   به ازای هر $x \in K$ و $r > 0$، همسایگی باز $N_r(x)$ شامل یک $V_m$ با $x \in V_m \subseteq N_r(x)$ است. پس $q_m \in D_0 \cap N_r(x)$ است و $D_0$ بنا بر [[neighborhoods-limit-points-and-open-closed-sets|تعریف ۲.۱۸(د) رودین]] در $K$ چگال است.

2. **به‌صراحت از مرکزهای $D = \bigcup_{n=1}^\infty F_n$:** هر $F_n$ متناهی است، پس $D = \bigcup_{n=1}^\infty F_n$ بنا بر نتیجهٔ قضیهٔ ۲.۱۲ رودین حداکثر شمارا است. به ازای $x \in K$ و $r > 0$، عدد $n \in \mathbb{N}$ را با $1/n < r$ برگزینید؛ چون $K = \bigcup_{p \in F_n} N_{1/n}(p)$، نقطه‌ای چون $p \in F_n \subseteq D$ با $d(x, p) < 1/n < r$ وجود دارد و $D$ در $K$ چگال است.

(اعمال [[rudin-ch2-ex-23|تمرین ۲.۲۳]] بر $D$ نیز پایهٔ شمارای $\{N_r(p) : p \in D,\; r \in \mathbb{Q}_+\}$ را می‌سازد. افزون بر این، اگر $K$ نامتناهی باشد $D$ نمی‌تواند متناهی باشد — وگرنه انتخاب $x \in K \setminus D$ و $1/n < \min_{y \in D} d(x, y)$ تناقض می‌دهد — پس $D$ و پایه هر دو شمارای نامتناهی‌اند.)

در هر دو صورت‌بندی، $K$ جدایی‌پذیر است.
::::

:::::

::::::

:::pitfall[خطاهای رایج و حالت‌های مرزی]
1. **استفاده از $1/n < \varepsilon$ به جای $2/n < \varepsilon$ در گام ۲:** اگر تنها $1/n < \varepsilon$ باشد و $x \in N_{1/n}(p)$، فاصلهٔ $y \in N_{1/n}(p)$ از $x$ می‌تواند تا $2/n$ برسد و از $N_\varepsilon(x) \subseteq G$ بیرون بیفتد. شرط $2/n < \varepsilon$ شمول $N_{1/n}(p) \subseteq N_\varepsilon(x) \subseteq G$ را تضمین می‌کند.

2. **بی‌توجیه رها کردن قید «بنابراین»:** رودین می‌نویسد «دارای پایهٔ شمارا است، و *بنابراین* $K$ جدایی‌پذیر است». حتی اگر $D = \bigcup_{n=1}^\infty F_n$ را مستقیماً بسازید، اثبات گام «پایهٔ شمارا $\implies$ جدایی‌پذیری» روشن می‌کند چرا جدایی‌پذیری از خود پایه نتیجه می‌شود. ترکیب آن با [[rudin-ch2-ex-23|تمرین ۲.۲۳ رودین]] هم‌ارزی این دو ویژگی را در فضاهای متری نشان می‌دهد.

3. **فضاهای فشردهٔ متناهی:** فضای متری متناهی $K$ فشرده است و پایه و زیرمجموعهٔ چگال متناهی $D = K$ دارد و زیرمجموعهٔ شمارای نامتناهی ندارد. بنابراین «شمارا» در تمرین ۲.۲۵ فضاهای متناهی را هم در بر می‌گیرد، حال آنکه برای فضاهای فشردهٔ نامتناهی هم $D$ و هم پایهٔ تمرین ۲.۲۳ شمارای نامتناهی‌اند.
:::

:::remark[نگرش کلان و پیوندها]
مقایسهٔ تمرین‌های ۲.۲۴ و ۲.۲۵ تقارن ساختاری زیبایی را آشکار می‌سازد:
* در [[rudin-ch2-ex-24|تمرین ۲.۲۴ رودین]]، **فشردگی نقطه‌حدی** با انتخاب حریصانه و برهان خلف پوشش‌های متناهی به شعاع $1/n$ را تولید می‌کند.
* در تمرین ۲.۲۵، **فشردگی** پوشش‌های متناهی به شعاع $1/n$ را بی‌درنگ از تعریف نتیجه می‌دهد.

در هر دو حالت، پوشش‌های متناهی به شعاع $1/n$ **جدایی‌پذیری** و **پایهٔ شمارا** را می‌دهند. این دو همراه با [[rudin-ch2-ex-23|تمرین ۲.۲۳]] حلقهٔ برهان در تمرین ۲.۲۶ را برای اثبات هم‌ارزی فشردگی و فشردگی نقطه‌حدی در فضاهای متری کامل می‌کنند.
:::
