---
uid: MK-0ZQCFR
kind: problem
subtype: university_proof
slug: rudin-ch2-ex-17
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:41f325a07c17"
translators:
  - "process:ai-translator/2.0"
title_fa: تمرین ۲.۱۷ رودین — اعداد اعشاری با ارقام ۴ و ۷ در [۰, ۱]
title_en: Rudin Ex. 2.17 — Decimals Using Only Digits 4 and 7
aliases: []
slogan_fa: بررسی شماراپذیری، چگالی، فشردگی و کامل بودن مجموعهٔ اعداد [0, 1] که بسط اعشاری آن‌ها فقط شامل ارقام 4 و 7 است
slogan_en: Determining countability, density, compactness, and perfection for the Cantor-like set of decimals in [0, 1] using only 4 and 7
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
  - rudin-pma-3e#Ex2.17:p44
authors:
  - human:arsalan-dalvand
created: '2026-12-04T15:30:00Z'
updated: '2026-12-04T15:30:00Z'
rel_requires:
  - decimals-and-extended-real-system
  - theorem-heine-borel
  - open-closed-duality-and-arbitrary-unions
  - archimedean-property-and-density-of-q
rel_applies_theorem:
  - theorem-heine-borel
  - theorem-uncountability-of-perfect-sets
rel_uses_technique:
  - strategy-reexpressing-negations-and-contradiction
  - strategy-proving-universal-goals
tags:
  - بسط_اعشاری
  - استدلال_قطری_کانتور
  - فشردگی
  - مجموعه_کامل
  - چگالی
  - رودین_فصل_۲
---

:::question[تمرین ۲.۱۷ — اعداد اعشاری با ارقام ۴ و ۷]{#problem}
فرض کنید $E$ مجموعهٔ تمام $x \in [0, 1]$هایی باشد که بسط اعشاری آن‌ها تنها شامل ارقام $4$ و $7$ است. آیا $E$ شمارا است؟ آیا $E$ در $[0, 1]$ چگال است؟ آیا $E$ فشرده است؟ آیا $E$ کامل است؟
:::

:::hint[راهنمایی ۱: صورت‌بندی و چیدمان]{#tier-1 tier=1 foldable}
مجموعهٔ $E$ را با [[decimals-and-extended-real-system|بخش ۱.۲۲ رودین]] صورت‌بندی کنید: هر دنبالهٔ $d = (d_1, d_2, \dots) \in \{4, 7\}^{\mathbb{N}}$ عدد $x = \sup_{M \ge 1} \sum_{n=1}^M d_n 10^{-n}$ را می‌سازد. از آنجا که ارقام $0$ و $9$ هرگز ظاهر نمی‌شوند، نخست ثابت کنید دنباله‌های متمایز در $\{4, 7\}^{\mathbb{N}}$ اعداد حقیقی متمایز را نمایش می‌دهند.
:::

:::hint[راهنمایی ۲: ایدهٔ کلیدی و ابزارها]{#tier-2 tier=2 foldable}
نشان دهید همهٔ نقاط $E$ که در $k$ رقم نخست $(d_1, \dots, d_k)$ مشترکند در بازهٔ بستهٔ $I(d_1, \dots, d_k) = \left[s_k + \frac{4}{9 \cdot 10^k},\, s_k + \frac{7}{9 \cdot 10^k}\right]$ قرار می‌گیرند، که در آن $s_k = \sum_{n=1}^k d_n 10^{-n}$ است. ثابت کنید $E = \bigcap_{k=1}^\infty F_k$، که در آن $F_k$ اجتماع همهٔ $2^k$ بازهٔ بسته از این دست است.
:::

:::hint[راهنمایی ۳: اسکلت برهان]{#tier-3 tier=3 foldable}
1. **ناشمارا:** با استفاده از یک‌به‌یک بودن نگاشت اعشاری $\Phi$، استدلال قطری کانتور را بر $\{4, 7\}^{\mathbb{N}}$ اعمال کنید (جایگزینی $4 \leftrightarrow 7$ روی قطر).
2. **ناچگال در $[0, 1]$:** هر $x \in E$ در $4/9 \le x \le 7/9$ صدق می‌کند، پس $N_{0.1}(0.2) \cap E = \emptyset$.
3. **فشرده:** هر $F_k$ اجتماع متناهی مجموعه‌های بسته و لذا بسته است؛ پس $E = \bigcap_{k=1}^\infty F_k$ در $\mathbb{R}^1$ بسته و کران‌دار و بنا بر [[theorem-heine-borel|قضیهٔ هاینه–بورل]] فشرده است.
4. **کامل:** به ازای $x \in E$ و $\varepsilon > 0$، عدد $k$ را با $10^{-k} < \varepsilon$ برگزینید و رقم $(k+1)$-ام را عوض کنید ($4 \leftrightarrow 7$) تا $y \in E \setminus \{x\}$ درون $I(d_1, \dots, d_k) \subseteq N_\varepsilon(x)$ به دست آید.
:::

::::::solution[راه‌حل کامل و استوار]{#solution foldable}

**خلاصهٔ پاسخ‌ها:** مجموعهٔ $E$ **ناشمارا** (نه شمارا)، در $[0, 1]$ **ناچگال**، **فشرده** و **کامل** است.

مطابق [[decimals-and-extended-real-system|بخش ۱.۲۲ رودین]]، به ازای هر دنبالهٔ $d = (d_1, d_2, \dots) \in \{4, 7\}^{\mathbb{N}}$ تعریف می‌کنیم:

$$
\Phi(d) = \sup_{M \ge 1} s_M(d), \qquad s_M(d) = \sum_{n=1}^M \frac{d_n}{10^n}.
$$

چون $s_M(d) \le \sum_{n=1}^M \frac{7}{10^n} < \frac{7}{9} < 1$ است، $\Phi(d) \in [0, 1]$ خوش‌تعریف است و $E = \Phi\bigl(\{4, 7\}^{\mathbb{N}}\bigr)$. به ازای هر پیشوند متناهی $(d_1, \dots, d_k) \in \{4, 7\}^k$، قرار دهید $s_k = \sum_{n=1}^k d_n 10^{-n}$ و بازهٔ بستهٔ

$$
I(d_1, \dots, d_k) = \left[s_k + \frac{4}{9 \cdot 10^k},\; s_k + \frac{7}{9 \cdot 10^k}\right]
$$

را در نظر بگیرید که طول آن $\frac{1}{3 \cdot 10^k}$ است.

:::tip[جرقهٔ کلیدی]
حذف ارقام $0$ و $9$ نمایش اعشاری را در $\{4, 7\}^{\mathbb{N}}$ یکتا می‌کند و $E$ را در هر رقم به دو زیربازهٔ بسته و مجزا با مقیاس $1/10$ می‌شکند. از این نظر $E$ رفتاری هم‌سان با مجموعهٔ کانتور دارد: بسته، کران‌دار، کامل، ناشمارا و هیچ‌کجا چگال در $[0, 1]$.
:::

:::::proof[اثبات کامل یکتایی و هر چهار ویژگی]{#proof-ex-17}

::::step[گام ۱: دربرگیری بازه‌ای و یکتایی نمایش]{#step-1 cites="decimals-and-extended-real-system,ordered-set-and-least-upper-bound-property"}
دنبالهٔ $d \in \{4, 7\}^{\mathbb{N}}$ و عدد $k \ge 1$ را ثابت بگیرید. به ازای هر $M \ge k + 1$، مجموع متناهی هندسی $\sum_{n=k+1}^M 10^{-n} = \frac{1}{9 \cdot 10^k}(1 - 10^{-(M-k)})$ نتیجه می‌دهد:

$$
s_k + \frac{4}{9 \cdot 10^k}\bigl(1 - 10^{-(M-k)}\bigr)
\le s_M(d)
\le s_k + \frac{7}{9 \cdot 10^k}\bigl(1 - 10^{-(M-k)}\bigr).
$$

با گرفتن سوپریمم روی $M \ge k + 1$ (که چون $s_M(d)$ صعودی است با $\sup_{M \ge 1} s_M(d)$ برابر است) به دست می‌آوریم:

$$
s_k + \frac{4}{9 \cdot 10^k} \le \Phi(d) \le s_k + \frac{7}{9 \cdot 10^k},
$$

پس $\Phi(d) \in I(d_1, \dots, d_k)$ برای هر $k \ge 1$ برقرار است.

اکنون فرض کنید $d, d' \in \{4, 7\}^{\mathbb{N}}$ دو دنباله با $d \neq d'$ باشند و $m \ge 1$ کوچک‌ترین اندیسی باشد که در آن $d_m \neq d'_m$. بدون از دست دادن کلیت، $d_m = 4$ و $d'_m = 7$ است و $s_{m-1}(d) = s_{m-1}(d') = s$. آنگاه $\Phi(d) \in I(d_1, \dots, d_m)$ و $\Phi(d') \in I(d'_1, \dots, d'_m)$، بنابراین:

$$
\begin{aligned}
\Phi(d) \le s + \frac{4}{10^m} + \frac{7}{9 \cdot 10^m}
&= s + \frac{43}{9 \cdot 10^m} \\
&< s + \frac{67}{9 \cdot 10^m} = s + \frac{7}{10^m} + \frac{4}{9 \cdot 10^m} \le \Phi(d').
\end{aligned}
$$

پس $\Phi$ یک‌به‌یک است (هر $x \in E$ دنبالهٔ یکتایی در $\{4, 7\}^{\mathbb{N}}$ دارد) و به ازای هر $k \ge 1$، این $2^k$ بازهٔ $I(d_1, \dots, d_k)$ دو به دو مجزا هستند (و فاصله‌شان دست‌کم $\frac{24}{9 \cdot 10^k} > 0$ است).
::::

::::step[گام ۲: آیا E شمارا است؟ — خیر (ناشمارا)]{#step-2 uses="step-1" cites="strategy-reexpressing-negations-and-contradiction"}
نخست توجه کنید که $E$ نامتناهی است (برای نمونه اعداد $\Phi(7, 4, 4, \dots)$، $\Phi(4, 7, 4, \dots)$ و $\Phi(4, 4, 7, \dots)$ بنا بر گام ۱ دو به دو متمایزند). به برهان خلف فرض کنید $E$ شمارا باشد تا اعضای آن به صورت یک دنباله چون $E = \{x_1, x_2, x_3, \dots\}$ فهرست شوند.

برای هر $k \ge 1$، فرض کنید $(d_{k,1}, d_{k,2}, \dots) \in \{4, 7\}^{\mathbb{N}}$ دنبالهٔ یکتایی باشد که $x_k = \Phi(d_{k,1}, d_{k,2}, \dots)$. دنبالهٔ $e = (e_1, e_2, \dots) \in \{4, 7\}^{\mathbb{N}}$ را چنین تعریف کنید:

$$
e_n = \begin{cases}
7 & \text{if } d_{n,n} = 4, \\
4 & \text{if } d_{n,n} = 7,
\end{cases}
\qquad (n = 1, 2, 3, \dots).
$$

قرار دهید $y = \Phi(e) \in E$. به ازای هر $n \ge 1$ داریم $e_n \neq d_{n,n}$، پس دنبالهٔ $e$ با دنبالهٔ $(d_{n,k})_{k \ge 1}$ متفاوت است. بنا بر یک‌به‌یک بودن $\Phi$ در گام ۱، برای هر $n \ge 1$ داریم $y \neq x_n$ که با $E = \{x_1, x_2, \dots\}$ تناقض دارد. پس $E$ ناشمارا است.
::::

::::step[گام ۳: آیا E در [0, 1] چگال است؟ — خیر]{#step-3 uses="step-1"}
قرار دادن $k = 1$ در گام ۱ می‌دهد $E \subseteq I(4) \cup I(7) = \left[\frac{4}{9}, \frac{43}{90}\right] \cup \left[\frac{67}{90}, \frac{7}{9}\right]$. به‌ویژه هر $x \in E$ در $x \ge \frac{4}{9} > 0.4$ صدق می‌کند.

نقطهٔ $0.2 \in [0, 1]$ و همسایگی آن $N_{0.1}(0.2) = (0.1, 0.3)$ را در نظر بگیرید. از آنجا که $0.3 < \frac{4}{9}$ است، داریم $N_{0.1}(0.2) \cap E = \emptyset$ و لذا $0.2 \notin \overline{E}$. پس $\overline{E} \neq [0, 1]$ و $E$ در $[0, 1]$ چگال نیست.
::::

::::step[گام ۴: آیا E فشرده است؟ — بله]{#step-4 uses="step-1" cites="theorem-heine-borel,open-closed-duality-and-arbitrary-unions,archimedean-property-and-density-of-q"}
برای هر $k \ge 1$ تعریف کنید:

$$
F_k = \bigcup_{(d_1, \dots, d_k) \in \{4, 7\}^k} I(d_1, \dots, d_k).
$$

ادعا می‌کنیم $E = \bigcap_{k=1}^\infty F_k$. بنا بر گام ۱، برای هر $k \ge 1$ داریم $E \subseteq F_k$ و پس $E \subseteq \bigcap_{k=1}^\infty F_k$. برعکس، فرض کنید $x \in \bigcap_{k=1}^\infty F_k$. چون $2^k$ بازهٔ سازندهٔ $F_k$ دو به دو مجزا هستند (گام ۱)، به ازای هر $k$ چندتاییِ یکتایی چون $t_k \in \{4, 7\}^k$ وجود دارد که $x \in I(t_k)$. افزون بر این، برای هر $t_k = (d_1, \dots, d_k)$ محاسبهٔ مستقیم سرها می‌دهد:

$$
I(d_1, \dots, d_k, 4) \cup I(d_1, \dots, d_k, 7) \subseteq I(d_1, \dots, d_k),
$$

زیرا $s_k + \frac{4}{10^{k+1}} + \frac{4}{9 \cdot 10^{k+1}} = s_k + \frac{4}{9 \cdot 10^k}$ و $s_k + \frac{7}{10^{k+1}} + \frac{7}{9 \cdot 10^{k+1}} = s_k + \frac{7}{9 \cdot 10^k}$. بنا بر مجزا بودن در سطح $k$، چندتایی $t_{k+1}$ ناگزیر توسیع $t_k$ است و دنبالهٔ نامتناهی $d = (d_1, d_2, \dots) \in \{4, 7\}^{\mathbb{N}}$ را با $x \in I(d_1, \dots, d_k)$ برای همهٔ $k \ge 1$ می‌سازد. از آنجا که $\Phi(d) \in I(d_1, \dots, d_k)$ نیز برقرار است و طول $I(d_1, \dots, d_k)$ برابر $\frac{1}{3 \cdot 10^k}$ است، داریم:

$$
|x - \Phi(d)| \le \frac{1}{3 \cdot 10^k} \qquad \text{for all } k \ge 1.
$$

بنا بر خاصیت ارشمیدسی، این امر ایجاب می‌کند $x = \Phi(d) \in E$. پس $E = \bigcap_{k=1}^\infty F_k$.

هر $I(d_1, \dots, d_k)$ یک بازهٔ بسته در $\mathbb{R}^1$ و لذا بسته است. هر $F_k$ اجتماع متناهی مجموعه‌های بسته و بنابراین بسته است (قضیهٔ ۲.۲۴). در نتیجه $E = \bigcap_{k=1}^\infty F_k$ اشتراک مجموعه‌های بسته و پس در $\mathbb{R}^1$ بسته است (قضیهٔ ۲.۲۴(پ)). چون $E \subseteq [0, 1]$ کران‌دار نیز هست، بنا بر قضیهٔ هاینه–بورل ([[theorem-heine-borel|قضیهٔ ۲.۴۱]]) $E$ فشرده است.
::::

::::step[گام ۵: آیا E کامل است؟ — بله]{#step-5 uses="step-1,step-4" cites="neighborhoods-limit-points-and-open-closed-sets,archimedean-property-and-density-of-q"}
بنا بر گام ۴، مجموعهٔ $E$ بسته (و ناتهی، زیرا $4/9 = \Phi(4, 4, 4, \dots) \in E$) است. فرض کنید $x = \Phi(d_1, d_2, \dots) \in E$ و $\varepsilon > 0$ دلخواه باشد. بنا بر خاصیت ارشمیدسی ([[archimedean-property-and-density-of-q|قضیهٔ ۱.۲۰(الف)]])، عدد طبیعی $k \in \mathbb{N}$ را چنان برگزینید که $10^{-k} < \varepsilon$.

دنبالهٔ جدید $d' = (d'_n)_{n=1}^\infty \in \{4, 7\}^{\mathbb{N}}$ را چنان تعریف کنید که به ازای هر $n \neq k + 1$ داشته باشیم $d'_n = d_n$ و

$$
d'_{k+1} = \begin{cases}
7 & \text{if } d_{k+1} = 4, \\
4 & \text{if } d_{k+1} = 7.
\end{cases}
$$

قرار دهید $y = \Phi(d') \in E$. چون $d'_{k+1} \neq d_{k+1}$ است، یک‌به‌یک بودن $\Phi$ (گام ۱) می‌دهد $y \neq x$. از آنجا که برای $1 \le n \le k$ داریم $d'_n = d_n$، هر دو نقطهٔ $x$ و $y$ در $I(d_1, \dots, d_k)$ قرار دارند که طول آن $\frac{1}{3 \cdot 10^k}$ است. بنابراین:

$$
|y - x| \le \frac{1}{3 \cdot 10^k} < 10^{-k} < \varepsilon,
$$

پس $y \in N_\varepsilon(x) \cap E$ و $y \neq x$. لذا هر نقطهٔ $E$ نقطهٔ حدی $E$ است. این امر در کنار بسته بودن نشان می‌دهد $E$ کامل است.
::::

:::::

::::::

:::pitfall[خطاهای رایج و حالت‌های مرزی]
1. **نادیده گرفتن نایکتایی بسط اعشاری در حالت کلی:** به‌طور کلی $0.4999\dots = 0.5000\dots$ است، پس دنباله‌های اعشاری متفاوت می‌توانند یک عدد حقیقی یکسان بدهند. در $E$ هیچ‌یک از ارقام $0$ و $9$ ظاهر نمی‌شود، و گام ۱ اثبات می‌کند که $\Phi$ واقعاً یک‌به‌یک است.
2. **اثبات بسته بودن با آزمون رقم‌های غیراز ۴ و ۷ بدون دقت کافی:** اگر برای $y \notin E$ دنبالهٔ ارقام آن را بررسی کنید، باید با ابهام $0.4999\dots = 0.5000\dots$ با احتیاط برخورد کنید. نوشتن $E = \bigcap_{k=1}^\infty F_k$ به شکل اشتراک اجتماعات متناهی بازه‌های بسته، تمام حالت‌های مرزیِ نقاط بیرون از $E$ را به‌یک‌باره دور می‌زند.
:::

:::remark[نگرش کلان و پیوندها]
مجموعهٔ $E$ همتای مبنای $10$ برای مجموعهٔ کانتور در مبنای $3$ است ([[cantor-set-construction-and-properties]]). در هر مرحله به‌جای نگه داشتن یک‌سوم اول و سوم از $[0, 1]$، دو زیربازهٔ بسته با مقیاس $\frac{1}{10}$ نگه می‌داریم (متناظر با ارقام $4$ و $7$ از میان $\{0, 1, \dots, 9\}$).

درست مانند مجموعهٔ کانتور، $E$ ناتهی، فشرده، کامل، ناشمارا و هیچ‌کجا چگال است (متممش باز و چگال است). همچنین پس از اثبات ناتهی و کامل بودن $E$ در گام‌های ۴ و ۵، ناشمارا بودن $E$ بی‌درنگ از [[theorem-uncountability-of-perfect-sets|قضیهٔ ۲.۴۳]] نیز نتیجه می‌شود.
:::
