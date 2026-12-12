---
uid: MK-J99MFM
kind: problem
subtype: university_proof
slug: rudin-ch2-ex-22
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:2c5995937e5d"
translators:
  - "process:ai-translator/2.0"
title_fa: تمرین ۲.۲۲ رودین — جدایی‌پذیری فضای اقلیدسی R^k با استفاده از Q^k
title_en: Rudin Ex. 2.22 — Separability of Euclidean Space R^k via Rational Tuples Q^k
aliases: []
slogan_fa: اثبات شمارا بودن و چگال بودن مجموعهٔ نقطه‌های با مختصات گویا برای نشان دادن جدایی‌پذیری فضای R^k
slogan_en: Proving that R^k is separable by showing Q^k is both countable and dense in R^k
msc_primary: '54E35'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: apply
bloom_knowledge: conceptual
dok: 2
sources:
  - rudin-pma-3e#Ex2.22:p45
authors:
  - human:arsalan-dalvand
created: '2026-12-04T15:20:00Z'
updated: '2026-12-04T15:20:00Z'
rel_requires:
  - countable-union-and-countability-of-q
  - archimedean-property-and-density-of-q
  - neighborhoods-limit-points-and-open-closed-sets
  - euclidean-space-inner-product-and-norm
rel_applies_theorem:
  - countable-union-and-countability-of-q
  - archimedean-property-and-density-of-q
rel_uses_technique:
  - strategy-proving-universal-goals
  - strategy-conjunction-and-biconditional-proofs
tags:
  - فضای_جدایی‌پذیر
  - مجموعه_چگال
  - شمارایی
  - فضای_اقلیدسی
  - رودین_فصل_۲
---

:::question[تمرین ۲.۲۲ — جدایی‌پذیری $\mathbb{R}^k$]{#problem}
یک فضای متری را *جدایی‌پذیر* (separable) می‌نامند هرگاه شامل یک زیرمجموعهٔ شمارای چگال باشد. نشان دهید $\mathbb{R}^k$ جدایی‌پذیر است.

*راهنمایی:* مجموعهٔ نقاطی را در نظر بگیرید که تنها مختصات گویا دارند.
:::

:::hint[راهنمایی ۱: صورت‌بندی و چیدمان]{#tier-1 tier=1 foldable}
مجموعهٔ $\mathbb{Q}^k = \{\mathbf{q} = (q_1, \dots, q_k) \in \mathbb{R}^k : q_1, \dots, q_k \in \mathbb{Q}\}$ را تعریف کنید. باید دو خاصیت مستقل را برای $\mathbb{Q}^k$ بررسی کنید: (۱) شمارا بودن آن، و (۲) چگال بودن آن در $\mathbb{R}^k$ به معنای [[neighborhoods-limit-points-and-open-closed-sets|تعریف ۲.۱۸(د) رودین]].
:::

:::hint[راهنمایی ۲: ایدهٔ کلیدی و ابزارها]{#tier-2 tier=2 foldable}
شمارا بودن $\mathbb{Q}^k$ مستقیماً از قضیهٔ ۲.۱۳ رودین و نتیجهٔ آن ([[countable-union-and-countability-of-q|شمارایی اجتماع شمارا و شمارایی $\mathbb{Q}$]]) به دست می‌آید. برای چگالی، به ازای $\mathbf{x} = (x_1, \dots, x_k) \in \mathbb{R}^k$ و $r > 0$، چگالی $\mathbb{Q}$ در $\mathbb{R}$ ([[archimedean-property-and-density-of-q|قضیهٔ ۱.۲۰(ب) رودین]]) را مؤلفه‌به‌مؤلفه روی بازه‌هایی به پهنای $r/k$ (یا $r/\sqrt{k}$) به کار ببرید تا $|\mathbf{x} - \mathbf{q}| < r$ برقرار شود.
:::

:::hint[راهنمایی ۳: اسکلت برهان]{#tier-3 tier=3 foldable}
1. با اعمال قضیهٔ ۲.۱۳ رودین بر مجموعهٔ شمارای $\mathbb{Q}$ نشان دهید $\mathbb{Q}^k$ شمارا (شمارای نامتناهی) است.
2. $\mathbf{x} = (x_1, \dots, x_k) \in \mathbb{R}^k$ و $r > 0$ دلخواه را ثابت بگیرید؛ برای هر $i = 1, \dots, k$ عدد گویای $q_i \in \mathbb{Q}$ را چنان بیابید که $x_i < q_i < x_i + r/k$.
3. فاصلهٔ اقلیدسی را کران‌دار کنید: $|\mathbf{x} - \mathbf{q}| = \bigl(\sum_{i=1}^k |x_i - q_i|^2\bigr)^{1/2} < \bigl(k \cdot (r/k)^2\bigr)^{1/2} \le r$ با $\mathbf{q} \neq \mathbf{x}$، که نشان می‌دهد هر $\mathbf{x} \in \mathbb{R}^k$ نقطهٔ حدی $\mathbb{Q}^k$ است.
:::

::::::solution[راه‌حل کامل و استوار]{#solution foldable}

:::tip[جرقهٔ کلیدی]
با کوچک کردن خطای مجاز هر مؤلفه به $r/k$ به‌جای $r$، مجموع مربع‌های $k$ خطا از $k \cdot (r/k)^2 = r^2/k \le r^2$ فراتر نمی‌رود. بدین ترتیب شبکهٔ شمارای $\mathbb{Q}^k$ هر نقطهٔ $\mathbb{R}^k$ را با دقت دلخواه در فاصلهٔ اقلیدسی تقریب می‌زند.
:::

:::::proof[شمارا بودن و چگال بودن $\mathbb{Q}^k$ در $\mathbb{R}^k$]{#proof-ex22}

::::step[گام ۱: $\mathbb{Q}^k$ شمارا است]{#step-1 cites="countable-union-and-countability-of-q,rudin-countability-bridge"}
قرار دهید:

$$
\begin{aligned}
\mathbb{Q}^k = \{ \mathbf{q} &= (q_1, \dots, q_k) \in \mathbb{R}^k : \\
                             &q_i \in \mathbb{Q} \text{ for } i = 1, \dots, k \},
\end{aligned}
$$

یعنی مجموعهٔ تمام نقاط $\mathbb{R}^k$ که همهٔ مختصات آن‌ها گویا است. بنا بر [[countable-union-and-countability-of-q|نتیجهٔ قضیهٔ ۲.۱۳ رودین]]، $\mathbb{Q}$ شمارا (شمارای نامتناهی) است. بنا بر قضیهٔ ۲.۱۳ رودین (که با استقرا روی $k$ و با کمک قضیهٔ ۲.۱۲ ثابت می‌شود)، مجموعهٔ همهٔ $k$-تایی‌های مرتب با مؤلفه‌هایی در یک مجموعهٔ شمارای $A$ شمارا است. با انتخاب $A = \mathbb{Q}$ نتیجه می‌شود $\mathbb{Q}^k$ شمارا است.
::::

::::step[گام ۲: $\mathbb{Q}^k$ در $\mathbb{R}^k$ چگال است]{#step-2 cites="archimedean-property-and-density-of-q,neighborhoods-limit-points-and-open-closed-sets,euclidean-space-inner-product-and-norm"}
به یاد می‌آوریم که بنا بر [[neighborhoods-limit-points-and-open-closed-sets|تعریف ۲.۱۸(د) رودین]]، $\mathbb{Q}^k$ در $\mathbb{R}^k$ چگال است اگر هر نقطهٔ $\mathbf{x} \in \mathbb{R}^k$ یا نقطهٔ حدی $\mathbb{Q}^k$ باشد یا عضوی از آن.

فرض کنید $\mathbf{x} = (x_1, \dots, x_k) \in \mathbb{R}^k$ و $r > 0$ دلخواه باشد. از آنجا که $k \ge 1$ یک عدد صحیح مثبت است، داریم $r/k > 0$ و لذا برای هر $i \in \{1, \dots, k\}$ برقرار است $x_i < x_i + \frac{r}{k}$. بنا بر چگالی $\mathbb{Q}$ در $\mathbb{R}$ ([[archimedean-property-and-density-of-q|قضیهٔ ۱.۲۰(ب) رودین]])، برای هر $i \in \{1, \dots, k\}$ عدد گویای $q_i \in \mathbb{Q}$ وجود دارد به‌طوری که

$$
x_i < q_i < x_i + \frac{r}{k}.
$$

نقطهٔ $\mathbf{q} = (q_1, \dots, q_k) \in \mathbb{Q}^k$ را تعریف می‌کنیم. آنگاه برای هر $i \in \{1, \dots, k\}$ داریم $0 < q_i - x_i < r/k$، پس $\mathbf{q} \neq \mathbf{x}$ و $|x_i - q_i|^2 < r^2 / k^2$. با جمع کردن روی $i = 1, \dots, k$ به دست می‌آید:

$$
\begin{aligned}
|\mathbf{x} - \mathbf{q}|^2 &= \sum_{i=1}^k |x_i - q_i|^2 \\
                              &< \sum_{i=1}^k \frac{r^2}{k^2} = \frac{r^2}{k} \le r^2,
\end{aligned}
$$

زیرا $k \ge 1$ است. چون $|\mathbf{x} - \mathbf{q}| \ge 0$ و $r > 0$ است، با ریشه‌گیری مثبت می‌یابیم:

$$
d(\mathbf{x}, \mathbf{q}) = |\mathbf{x} - \mathbf{q}| < r.
$$

بدین ترتیب هر همسایگی $N_r(\mathbf{x})$ شامل نقطه‌ای چون $\mathbf{q} \in \mathbb{Q}^k$ با $\mathbf{q} \neq \mathbf{x}$ است. بنابراین هر نقطهٔ $\mathbf{x} \in \mathbb{R}^k$ نقطهٔ حدی $\mathbb{Q}^k$ است و در نتیجه $\mathbb{Q}^k$ در $\mathbb{R}^k$ چگال است.

:::example[وارسی عددی ملموس ($k = 2$، $r = 0.01$)]
نقطهٔ $\mathbf{x} = (\pi/10,\, e) = (0.314\dots,\, 2.718\dots) \in \mathbb{R}^2$ و شعاع $r = 0.01$ را در نظر بگیرید. گرد کردن تا دو رقم اعشار نقطهٔ $\mathbf{q} = (0.31,\, 2.72) \in \mathbb{Q}^2$ را می‌دهد که فاصله‌اش تا $\mathbf{x}$ برابر است با:
$$
|\mathbf{x} - \mathbf{q}| \approx \sqrt{(0.00416)^2 + (-0.00172)^2} \approx 0.00450 < 0.01 = r.
$$
همچنین، برای مطابقت با بازهٔ یک‌طرفهٔ $(x_i, x_i + r/2)$ در گام ۲ (با $r/2 = 0.005$) می‌توان $\mathbf{q}' = (0.315,\, 2.72) \in \mathbb{Q}^2$ را برگزید؛ آنگاه $x_1 < 0.315 < x_1 + 0.005$ و $x_2 < 2.72 < x_2 + 0.005$ است و $|\mathbf{x} - \mathbf{q}'| < 0.005\sqrt{2} < 0.01 = r$ برقرار می‌شود.
:::
::::

::::step[گام ۳: نتیجه‌گیری]{#step-3 uses="step-1,step-2"}
چون $\mathbb{Q}^k \subseteq \mathbb{R}^k$ هم شمارا و هم در $\mathbb{R}^k$ چگال است، فضای اقلیدسی $\mathbb{R}^k$ جدایی‌پذیر است.
::::

:::::

::::::

:::pitfall[خطاهای رایج و حالت‌های مرزی]
1. **فراموش کردن ضریب بعد $k$ (یا $\sqrt{k}$) در کران مؤلفه‌ها:** انتخاب $|x_i - q_i| < r$ در هر مؤلفه تنها $|\mathbf{x} - \mathbf{q}| < \sqrt{k}\,r$ را تضمین می‌کند که برای $k \ge 2$ از $r$ بزرگ‌تر است. مقیاس کردن خطای هر مؤلفه به $r/k$ (یا $r/\sqrt{k}$) برقراری $|\mathbf{x} - \mathbf{q}| < r$ را قطعی می‌سازد.

2. **بررسی صرف $q \in N_r(x)$ بدون توجه به تمایز نقطهٔ حدی و عضویت:** انتخاب بازهٔ باز یک‌طرفهٔ $(x_i, x_i + r/k)$ تضمین می‌کند $q_i \neq x_i$ و در نتیجه $\mathbf{q} \neq \mathbf{x}$. بنابراین هر $\mathbf{x} \in \mathbb{R}^k$ به‌طور اکید نقطهٔ حدی $\mathbb{Q}^k$ است.

3. **اشتباه گرفتن چگالی با پر بودن یا ناشمارا بودن:** مجموعهٔ $\mathbb{Q}^k$ شمارا است اما در فضای ناشمارای $\mathbb{R}^k$ چگال است. جدایی‌پذیری دقیقاً همین قابلیت تقریب یک فضای پیوستهٔ بزرگ با یک اسکلت شمارا را صورت‌بندی می‌کند.
:::

:::remark[نگرش کلان و پیوندها]
جدایی‌پذیری $\mathbb{R}^k$ موتور اصلی داشتن پایهٔ شمارا در فضاهای اقلیدسی است. ترکیب این تمرین با [[rudin-ch2-ex-23|تمرین ۲.۲۳ رودین]] بی‌درنگ پایهٔ شمارای گوی‌های با شعاع گویا و مرکز در $\mathbb{Q}^k$ را فراهم می‌کند. این پایه خود زیربنای قضیهٔ لیندلوف، تمرین‌های ۲.۲۷ تا ۲.۲۹ رودین و استدلال‌های تقریب‌پذیری شمارا در سرتاسر آنالیز ریاضی است.
:::
