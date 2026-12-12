---
uid: MK-9V62JD
kind: problem
subtype: university_proof
slug: rudin-ch2-ex-15
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:b8b368f8c0c7"
translators:
  - "process:ai-translator/2.0"
title_fa: تمرین ۲.۱۵ رودین — شکست قضیهٔ اشتراک کانتور بدون فشردگی
title_en: Rudin Ex. 2.15 — Failure of Theorem 2.36 and Corollary Without Compactness
aliases: []
slogan_fa: ارائهٔ مثال‌های نقض صریح در R^1 برای نشان دادن اینکه جایگزینی «فشرده» با «بسته» یا «کران‌دار» در قضیهٔ ۲.۳۶ و نتیجهٔ آن نادرست است
slogan_en: Explicit counterexamples in R^1 showing Theorem 2.36 and its Corollary fail when compact is replaced by closed or by bounded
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
  - rudin-pma-3e#Ex2.15:p44
authors:
  - human:arsalan-dalvand
created: '2026-12-04T15:30:00Z'
updated: '2026-12-04T15:30:00Z'
rel_requires:
  - cantor-intersection-theorem-compact
  - archimedean-property-and-density-of-q
  - open-closed-duality-and-arbitrary-unions
rel_applies_theorem:
  - cantor-intersection-theorem-compact
  - theorem-heine-borel
rel_uses_technique:
  - strategy-proving-existential-goals
  - strategy-reexpressing-negations-and-contradiction
tags:
  - فشردگی
  - قضیه_اشتراک_کانتور
  - مثال_نقض
  - خاصیت_اشتراک_متناهی
  - رودین_فصل_۲
---

:::question[تمرین ۲.۱۵ — شکست قضیهٔ ۲.۳۶ بدون فشردگی]{#problem}
نشان دهید قضیهٔ ۲.۳۶ و نتیجهٔ آن ([[cantor-intersection-theorem-compact]]) در صورت جایگزین کردن واژهٔ «فشرده» با «بسته» یا با «کران‌دار» (برای مثال در $\mathbb{R}^1$) نادرست می‌شوند.
:::

:::hint[راهنمایی ۱: صورت‌بندی و چیدمان]{#tier-1 tier=1 foldable}
به یاد آورید که قضیهٔ ۲.۳۶ دربارهٔ خانواده‌هایی با خاصیت اشتراک متناهی است و نتیجهٔ آن به دنباله‌های تودرتوی کاهشی $K_1 \supseteq K_2 \supseteq K_3 \supseteq \cdots$ از مجموعه‌های ناتهی می‌پردازد. هر دنبالهٔ تودرتوی کاهشی از مجموعه‌های ناتهی به‌طور خودکار خاصیت اشتراک متناهی را دارد؛ بنابراین یک مثال نقض تودرتو هم‌زمان هر دو گزاره را رد می‌کند.
:::

:::hint[راهنمایی ۲: ایدهٔ کلیدی و ابزارها]{#tier-2 tier=2 foldable}
بنا بر قضیهٔ هاینه–بورل ([[theorem-heine-borel|قضیهٔ ۲.۴۱]])، زیرمجموعه‌های فشردهٔ $\mathbb{R}^1$ دقیقاً همان مجموعه‌های بسته و کران‌دار هستند. برای شکستن فشردگی ضمن حفظ بسته بودن، اجازه دهید مجموعه‌ها به سمت $+\infty$ بگریزند؛ و برای شکستن فشردگی ضمن حفظ کران‌دار بودن، یک نقطهٔ حدی مشترک روی مرز را حذف کنید.
:::

:::hint[راهنمایی ۳: اسکلت برهان]{#tier-3 tier=3 foldable}
1. برای جایگزینی «بسته» به‌جای «فشرده»، مجموعه‌های $F_n = [n, \infty)$ را برای $n = 1, 2, 3, \dots$ در $\mathbb{R}^1$ بررسی کنید: نشان دهید هر $F_n$ ناتهی و بسته است، $F_n \supseteq F_{n+1}$ برقرار است و با خاصیت ارشمیدسی ([[archimedean-property-and-density-of-q|قضیهٔ ۱.۲۰(الف)]]) ثابت کنید $\bigcap_{n=1}^\infty F_n = \emptyset$.
2. برای جایگزینی «کران‌دار» به‌جای «فشرده»، قطعه‌های $K_n = (0, 1/n)$ را برای $n = 1, 2, 3, \dots$ در $\mathbb{R}^1$ در نظر بگیرید: نشان دهید هر $K_n$ ناتهی و کران‌دار است، $K_n \supseteq K_{n+1}$ برقرار است و با خاصیت ارشمیدسی نتیجه بگیرید $\bigcap_{n=1}^\infty K_n = \emptyset$.
:::

::::::solution[راه‌حل کامل و استوار]{#solution foldable}

دو دنبالهٔ تودرتوی کاهشیِ صریح از زیرمجموعه‌های ناتهی $X = \mathbb{R}^1$ (با متریک استاندارد اقلیدسی $d(x, y) = |x - y|$) می‌سازیم. نخست توجه کنید که برای هر دنبالهٔ تودرتوی کاهشی $S_1 \supseteq S_2 \supseteq S_3 \supseteq \cdots$ از مجموعه‌های ناتهی، هر زیرخانوادهٔ متناهی $\{S_{n_1}, \dots, S_{n_m}\}$ در رابطهٔ

$$
S_{n_1} \cap \dots \cap S_{n_m} = S_N \neq \emptyset, \qquad N = \max\{n_1, \dots, n_m\},
$$

صدق می‌کند؛ پس رد کردن صورتِ تغییریافتهٔ نتیجهٔ قضیه، صورتِ تغییریافتهٔ خود قضیهٔ ۲.۳۶ را نیز بی‌درنگ رد می‌کند.

:::tip[جرقهٔ کلیدی]
در $\mathbb{R}^1$، فشردگی مستلزم هم بسته بودن و هم کران‌دار بودن است؛ بنابراین حذف هر یک راه گریزی برای دنبالهٔ تودرتو می‌گشاید. نیم‌خط‌های بستهٔ $[n, \infty)$ به سوی $+\infty$ می‌گریزند و بازه‌های باز و کران‌دارِ $(0, 1/n)$ از نقطهٔ حدی غایب $0$ خارج می‌شوند.
:::

:::::proof[بخش ۱: جایگزینی «فشرده» با «بسته»]{#proof-closed}

::::step[گام ۱: تعریف دنباله و بررسی ناتهی و بسته بودن]{#step-closed-1 cites="neighborhoods-limit-points-and-open-closed-sets,open-closed-duality-and-arbitrary-unions"}
برای هر $n \in \{1, 2, 3, \dots\}$ تعریف کنید:

$$
F_n = [n, \infty) = \{x \in \mathbb{R} : x \ge n\}.
$$

هر $F_n$ ناتهی است زیرا $n \in F_n$. برای اثبات بسته بودن $F_n$ در $\mathbb{R}^1$ نشان می‌دهیم متمم آن یعنی $F_n^c = (-\infty, n)$ باز است. فرض کنید $x \in F_n^c$، پس $x < n$. قرار دهید $r = n - x > 0$. برای هر $y \in N_r(x)$ داریم $|y - x| < r = n - x$، که از آن نتیجه می‌شود $y < x + (n - x) = n$ و در نتیجه $y \in F_n^c$. پس $N_r(x) \subseteq F_n^c$، که باز بودن $F_n^c$ و در نتیجه بسته بودن $F_n$ را نتیجه می‌دهد (قضیهٔ ۲.۲۳).
::::

::::step[گام ۲: بررسی تودرتو بودن و تهی بودن اشتراک کل]{#step-closed-2 uses="step-closed-1" cites="archimedean-property-and-density-of-q"}
اگر $x \in F_{n+1}$ باشد، آنگاه $x \ge n + 1 > n$ و پس $x \in F_n$. بنابراین برای همهٔ $n \ge 1$ داریم $F_n \supseteq F_{n+1}$ و هر زیرخانوادهٔ متناهی از $\{F_n\}_{n=1}^\infty$ اشتراکی ناتهی دارد.

به برهان خلف فرض کنید عددی چون $x \in \bigcap_{n=1}^\infty F_n$ وجود داشته باشد. در این صورت برای هر عدد صحیح مثبت $n$ داریم $x \ge n$. اما بنا بر خاصیت ارشمیدسی $\mathbb{R}$ ([[archimedean-property-and-density-of-q|قضیهٔ ۱.۲۰(الف)]])، برای $1 > 0$ و $x \in \mathbb{R}$ عدد صحیح مثبتی چون $n$ وجود دارد که $n \cdot 1 > x$؛ این با $x \ge n$ در تناقض است. پس $\bigcap_{n=1}^\infty F_n = \emptyset$ است و با جایگزین کردن «فشرده» با «بسته»، هم قضیهٔ ۲.۳۶ و هم نتیجهٔ آن نادرست می‌شوند.
::::

:::::

:::::proof[بخش ۲: جایگزینی «فشرده» با «کران‌دار»]{#proof-bounded}

::::step[گام ۱: تعریف دنباله و بررسی ناتهی و کران‌دار بودن]{#step-bounded-1 cites="neighborhoods-limit-points-and-open-closed-sets"}
برای هر $n \in \{1, 2, 3, \dots\}$ تعریف کنید:

$$
K_n = \left(0, \frac{1}{n}\right) = \left\{x \in \mathbb{R} : 0 < x < \frac{1}{n}\right\}.
$$

هر $K_n$ ناتهی است زیرا $\frac{1}{2n} \in K_n$. افزون بر این، هر $K_n$ در $\mathbb{R}^1$ کران‌دار است: برای هر $x \in K_n$ داریم $0 < x < \frac{1}{n} \le 1$ و لذا $d(x, 0) = |x| < 1$، یعنی $K_n \subseteq N_1(0)$.
::::

::::step[گام ۲: بررسی تودرتو بودن و تهی بودن اشتراک کل]{#step-bounded-2 uses="step-bounded-1" cites="archimedean-property-and-density-of-q"}
چون برای هر $n \ge 1$ داریم $0 < \frac{1}{n+1} < \frac{1}{n}$، رابطهٔ $K_n \supseteq K_{n+1}$ برقرار است و هر زیرخانوادهٔ متناهی از $\{K_n\}_{n=1}^\infty$ اشتراک ناتهی دارد.

به برهان خلف فرض کنید $x \in \bigcap_{n=1}^\infty K_n$ وجود داشته باشد. آنگاه برای همهٔ $n \ge 1$ داریم $0 < x < \frac{1}{n}$. از آنجا که $x > 0$ است، خاصیت ارشمیدسی ([[archimedean-property-and-density-of-q|قضیهٔ ۱.۲۰(الف)]]) عدد صحیح مثبتی چون $n$ به دست می‌دهد که $nx > 1$، یعنی $\frac{1}{n} < x$، که با $x < \frac{1}{n}$ تناقض دارد. بنابراین $\bigcap_{n=1}^\infty K_n = \emptyset$ است و با جایگزین کردن «فشرده» با «کران‌دار» نیز قضیهٔ ۲.۳۶ و نتیجهٔ آن نادرست می‌شوند.
::::

:::::

::::::

:::pitfall[خطاهای رایج و حالت‌های مرزی]
1. **انتخاب خانواده‌ای بدون خاصیت اشتراک متناهی:** هر مثال نقض برای قضیهٔ ۲.۳۶ باید خاصیت اشتراک متناهی را برقرار نگه دارد؛ برای نمونه $F_1 = [0, 1]$ و $F_2 = [2, 3]$ مثال نقض معتبری نیست زیرا $F_1 \cap F_2 = \emptyset$ است.
2. **انتخاب بازهٔ $[0, 1/n]$ به‌جای قطعهٔ $(0, 1/n)$ در بخش ۲:** بازه‌های $[0, 1/n]$ هم بسته و هم کران‌دار (و پس در $\mathbb{R}^1$ فشرده) هستند و اشتراکشان $\{0\} \neq \emptyset$ است. باید نقطهٔ حدی مشترک $0$ را حذف کنید تا مجموعه‌ها کران‌دار باشند بی‌آنکه بسته باشند.
:::

:::remark[نگرش کلان و پیوندها]
بنا بر قضیهٔ هاینه–بورل ([[theorem-heine-borel|قضیهٔ ۲.۴۱]])، فشردگی در $\mathbb{R}^k$ به دو شرط **بسته بودن** و **کران‌دار بودن** تجزیه می‌شود. این تمرین نشان می‌دهد هیچ‌یک از این دو شرط به‌تنهایی خاصیت اشتراک کانتور را تضمین نمی‌کند. دنبالهٔ $F_n = [n, \infty)$ بسته بودن را حفظ می‌کند ولی کران‌دار نیست («جرم به بی‌نهایت می‌گریزد»)، در حالی که $K_n = (0, 1/n)$ کران‌دار بودن را نگه می‌دارد ولی بسته نیست («جرم از یک نقطهٔ مرزی غایب می‌گریزد»).

در فضاهای متری ناتام مانند $\mathbb{Q}$، حتی بسته بودن و کران‌دار بودن با هم نیز برای فشردگی کافی نیستند (ببینید [[rudin-ch2-ex-16|تمرین ۲.۱۶]] و [[pitfall-closed-bounded-not-compact]]).
:::
