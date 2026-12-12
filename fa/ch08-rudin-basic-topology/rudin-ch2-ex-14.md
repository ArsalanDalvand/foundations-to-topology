---
uid: MK-VJAKGV
kind: problem
subtype: university_proof
slug: rudin-ch2-ex-14
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:c2a041919d44"
translators:
  - "process:ai-translator/2.0"
title_fa: تمرین ۲.۱۴ رودین — پوشش باز قطعهٔ (0, 1) بدون زیرپوشش متناهی
title_en: "Rudin Ex. 2.14 — Open Cover of (0, 1) with No Finite Subcover"
slogan_fa: خانوادهٔ بازهای (1/n, 1) برای n >= 2 کل قطعهٔ (0, 1) را می‌پوشاند اما هر زیرخانوادهٔ متناهی آن نقطه‌ای نزدیک به صفر را جا می‌گذارد
slogan_en: The open intervals (1/n, 1) for n >= 2 cover (0, 1), yet any finite subcollection misses points sufficiently close to 0.
msc_primary: '54D30'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: apply
bloom_knowledge: conceptual
dok: 3
sources:
  - rudin-pma-3e#Ch2.Ex14:p44
authors:
  - human:arsalan-dalvand
created: '2026-12-04T15:15:00Z'
updated: '2026-12-04T15:15:00Z'
rel_requires:
  - open-covers-and-compact-sets
  - neighborhoods-limit-points-and-open-closed-sets
  - archimedean-property-and-density-of-q
rel_uses_technique:
  - strategy-proving-existential-goals
  - strategy-reexpressing-negations-and-contradiction
tags:
  - پوشش_باز
  - فشردگی
  - زیرپوشش_متناهی
  - مثال_نقض
  - رودین
---

:::question[تمرین ۲.۱۴ — پوشش باز قطعهٔ (0, 1) بدون زیرپوشش متناهی]{#problem}
مثالی از :goal[یک پوشش باز از قطعهٔ $(0, 1)$ بدهید که هیچ زیرپوشش متناهی نداشته باشد]{#G1}.
:::

:::hint[راهنمایی ۱: صورت‌بندی و چیدمان]{#tier-1 tier=1 foldable}
برای برآوردن تعاریف ۲.۳۱ و ۲.۳۲ رودین ([[open-covers-and-compact-sets|پوشش باز و مجموعه‌های فشرده]])، خانوادهٔ $\mathcal{U} = \{G_n\}$ باید سه شرط را برقرار کند. باید (۱) هر $G_n$ در $\mathbb{R}^1$ باز باشد، (۲) $(0, 1) \subseteq \bigcup_n G_n$ برقرار باشد، و (۳) هیچ زیرخانوادهٔ متناهی از $\mathcal{U}$ قطعهٔ $(0, 1)$ را نپوشاند.
:::

:::hint[راهنمایی ۲: ایدهٔ کلیدی و ابزارها]{#tier-2 tier=2 foldable}
یک دنبالهٔ گسترش‌یابنده از قطعه‌های باز درون $(0, 1)$ را برگزینید که کران چپ آن‌ها به نقطهٔ مرزی غایب $0$ نزدیک می‌شود، مانند $G_n = (1/n, 1)$ برای $n = 2, 3, 4, \dots$. هر اجتماع *متناهی* از این قطعه‌ها در کران چپ اکیداً مثبت $1/M$ متوقف می‌شود.
:::

:::hint[راهنمایی ۳: اسکلت برهان]{#tier-3 tier=3 foldable}
1. برای هر عدد صحیح $n \ge 2$ تعریف کنید $G_n = (1/n, 1)$.
2. نشان دهید هر $G_n$ در $\mathbb{R}^1$ باز است (یا به‌عنوان گوی باز یا مستقیماً از تعریف ۲.۱۸(ج)).
3. برای هر $x \in (0, 1)$، از خاصیت ارشمیدسی ([[archimedean-property-and-density-of-q|خاصیت ارشمیدسی و چگالی Q]]) استفاده کنید تا $n \ge 2$ با شرط $1/n < x < 1$ بیابید و نتیجه بگیرید $(0, 1) \subseteq \bigcup_{n=2}^\infty G_n$.
4. برای هر زیرخانوادهٔ متناهی $\{G_{n_1}, \dots, G_{n_k}\}$، قرار دهید $M = \max\{n_1, \dots, n_k\}$ (برای $k \ge 1$) و نشان دهید $\bigcup_{i=1}^k G_{n_i} = (1/M, 1)$ نقطهٔ $x_0 = \frac{1}{2M} \in (0, 1)$ را در بر نمی‌گیرد.
:::

::::::solution[راه‌حل کامل و استوار]{#solution foldable}

:::tip[جرقهٔ کلیدی]
از آنجا که نقطهٔ مرزی $0$ در $(0, 1)$ وجود ندارد، یک پوشش باز می‌تواند به سوی $0$ گسترش یابد بی‌آنکه هرگز آن را در بر بگیرد. هر زیرخانوادهٔ متناهی در کران چپ مثبتی چون $1/M$ متوقف می‌شود و تمام نقاط $(0, 1/M]$ را جا می‌گذارد.
:::

:::::proof[ساخت و اثبات کامل پوشش باز]{proves="G1"}

::::step[گام ۱: تعریف خانواده و اثبات باز بودن مجموعه‌ها]{cites="neighborhoods-limit-points-and-open-closed-sets,neighborhoods-open-and-infinite-limit-points"}
برای هر عدد صحیح $n \ge 2$، قطعهٔ زیر را تعریف کنید:
$$
\begin{aligned}
G_n &= \left(\frac{1}{n},\, 1\right) \\
    &= \left\{\, x \in \mathbb{R}^1 \;\middle|\; \frac{1}{n} < x < 1 \,\right\},
\end{aligned}
$$
و قرار دهید $\mathcal{U} = \{\, G_n \mid n \in \mathbb{Z}^+,\ n \ge 2 \,\}$.

هر $G_n$ در $\mathbb{R}^1$ باز است: در حقیقت، برای هر $x \in G_n$ داریم $\frac{1}{n} < x < 1$، پس $r = \min\bigl(x - \frac{1}{n},\, 1 - x\bigr) > 0$ است و هر $y \in N_r(x) = (x - r, x + r)$ در نامساوی زیر صدق می‌کند:
$$
\frac{1}{n} \le x - r < y < x + r \le 1,
$$
که می‌دهد $N_r(x) \subseteq G_n$. (به بیان هم‌ارز، $G_n = N_{r_n}(c_n)$ خود یک همسایگی باز به مرکز $c_n = \frac{1}{2}(1 + \frac{1}{n})$ و شعاع $r_n = \frac{1}{2}(1 - \frac{1}{n}) > 0$ است که بنا بر قضیهٔ ۲.۱۹ رودین در [[neighborhoods-open-and-infinite-limit-points|همسایگی‌های باز و نقاط حدی نامتناهی]] باز است.)
::::

::::step[گام ۲: اثبات پوشاندن قطعهٔ (0, 1)]{cites="open-covers-and-compact-sets,archimedean-property-and-density-of-q"}
فرض کنید $x \in (0, 1)$ دلخواه باشد، پس $0 < x < 1$. چون $x > 0$ است، بنا بر خاصیت ارشمیدسی در $\mathbb{R}$ (قضیهٔ ۱.۲۰(الف) رودین در [[archimedean-property-and-density-of-q|خاصیت ارشمیدسی و چگالی Q]]) عدد صحیح مثبت $n \in \mathbb{Z}^+$ وجود دارد به‌طوری که $n x > 1$، یعنی $\frac{1}{n} < x$. از آنجا که $x < 1$ است، داریم $\frac{1}{n} < 1$، پس $n \ge 2$. با ترکیب این نامساوی‌ها به دست می‌آوریم:
$$
\frac{1}{n} < x < 1,
$$
یعنی $x \in G_n$. بنابراین
$$
(0, 1) \subseteq \bigcup_{n=2}^{\infty} G_n,
$$
که ثابت می‌کند $\mathcal{U}$ یک پوشش باز از $(0, 1)$ است (در واقع $\bigcup_{n=2}^\infty G_n = (0, 1)$ برقرار است).
::::

::::step[گام ۳: اثبات نداشتن زیرپوشش متناهی]{cites="open-covers-and-compact-sets,strategy-reexpressing-negations-and-contradiction" proves="G1"}
فرض کنید $\{G_{n_1}, G_{n_2}, \dots, G_{n_k}\}$ یک زیرخانوادهٔ متناهی دلخواه از $\mathcal{U}$ باشد ($k \ge 0$).
1. اگر $k = 0$ باشد، اجتماع زیرخانوادهٔ تهی برابر $\varnothing$ است که شامل $\frac{1}{2} \in (0, 1)$ نیست.
2. اگر $k \ge 1$ باشد، قرار دهید $M = \max\{n_1, n_2, \dots, n_k\}$. چون هر $n_i \ge 2$ است، داریم $M \ge 2$ و از $n_i \le M$ نتیجه می‌شود $\frac{1}{M} \le \frac{1}{n_i}$؛ پس هر $G_{n_i}$ در شمول زیر صدق می‌کند:
   $$
   G_{n_i} = \left(\frac{1}{n_i},\, 1\right) \subseteq \left(\frac{1}{M},\, 1\right) = G_M.
   $$
   بنابراین
   $$
   \bigcup_{i=1}^k G_{n_i} = \left(\frac{1}{M},\, 1\right).
   $$
   اکنون نقطهٔ $x_0 = \frac{1}{2M}$ را در نظر بگیرید. چون $M \ge 2$ است، داریم $0 < \frac{1}{2M} < \frac{1}{M} < 1$. پس $x_0 \in (0, 1)$ است، در حالی که $x_0 \notin (\frac{1}{M}, 1) = \bigcup_{i=1}^k G_{n_i}$.

در نتیجه، هیچ زیرخانوادهٔ متناهی از $\mathcal{U}$ قطعهٔ $(0, 1)$ را نمی‌پوشاند. پس $\mathcal{U}$ یک پوشش باز از $(0, 1)$ است که زیرپوشش متناهی ندارد (و به‌طور خاص $(0, 1)$ فشرده نیست). $\blacksquare$

:::warrant[گونهٔ متقارن برای پرهیز از کران‌های نامتقارن]
به‌طور یکسان می‌توان $H_n = (\frac{1}{n}, 1 - \frac{1}{n})$ را برای $n = 3, 4, 5, \dots$ گرفت. برای هر $x \in (0, 1)$، انتخاب $n \ge 3$ با $n > \max(1/x, 1/(1 - x))$ عضویت $x \in H_n$ را تضمین می‌کند، در حالی که اجتماع هر زیرخانوادهٔ متناهی با $M = \max\{n_1, \dots, n_k\}$ برابر $(\frac{1}{M}, 1 - \frac{1}{M})$ است و نقطهٔ $x_0 = \frac{1}{2M} \in (0, 1)$ را از دست می‌دهد.
:::
::::

:::::

::::::

:::pitfall[خطاهای رایج و حالت‌های مرزی]
1. **استفاده از مجموعه‌های بسته به‌جای مجموعه‌های باز:** انتخاب $F_n = [1/n, 1 - 1/n]$ تعریف ۲.۳۱ را نقض می‌کند زیرا $F_n$ در $\mathbb{R}^1$ *بسته* است، نه *باز* (و در فضای $(0, 1)$ نیز بسته است و باز نیست). یک پوشش باز باید از مجموعه‌های *باز* تشکیل شده باشد.
2. **انتخاب خانواده‌ای که اصلاً $(0, 1)$ را نمی‌پوشاند:** برای نمونه، $\{(1/n, 1/2) \mid n \ge 3\}$ زیرپوشش متناهی از $(0, 1)$ ندارد، اما نه به سبب نافشردگی، بلکه چون از ابتدا $[1/2, 1)$ را نمی‌پوشاند. همیشه شمول کامل پوشش یعنی $(0, 1) \subseteq \bigcup_n G_n$ را بررسی کنید.
3. **آغاز کردن از $n = 1$ با $G_1 = (1, 1)$:** هرچند $(1, 1) = \varnothing$ از نظر فنی باز است، آغاز از $n \ge 2$ تضمین می‌کند که هر مجموعه در پوشش یک قطعهٔ ناتهی واقعی باشد.
:::

:::remark[نگرش کلان و پیوندها]
این تمرین برهان مستقیم معیار را برای نافشرده بودن مجموعهٔ کران‌دار و نابستهٔ $(0, 1) \subseteq \mathbb{R}^1$ ارائه می‌دهد. همچنین نشان می‌دهد چرا فرض *بسته بودن* در قضیهٔ هاینه–بورل ([[theorem-heine-borel|قضیهٔ هاینه–بورل]]) قابل حذف نیست (ببینید [[pitfall-closed-bounded-not-compact|دام: بسته و کران‌دار همیشه فشرده نیست]]).

به سازوکار دقیق توجه کنید: پوشش باز دقیقاً به این سبب از داشتن زیرپوشش متناهی بازمی‌ماند که می‌تواند به سوی نقطهٔ حدی غایب $0 \notin (0, 1)$ «بگریزد». در مقابل، افزودن دو نقطهٔ مرزی برای ساخت $[0, 1]$ دست‌کم یکی از مجموعه‌های $G_{\alpha_0}$ را ناچار می‌کند $0$ را در بر بگیرد و کل یک همسایگی $(-r, r)$ را ببلعد و فشردگی را دقیقاً همانند [[rudin-ch2-ex-12|تمرین ۲.۱۲]] بازگرداند.
:::
