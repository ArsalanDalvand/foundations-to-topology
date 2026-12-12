---
uid: MK-CR1VX6
kind: problem
subtype: university_proof
slug: rudin-ch2-ex-12
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:a155d1fe50e9"
translators:
  - "process:ai-translator/2.0"
title_fa: تمرین ۲.۱۲ رودین — اثبات مستقیم فشردگی مجموعهٔ {0} U {1/n}
title_en: "Rudin Ex. 2.12 — Direct Proof That {0} U {1/n} Is Compact"
slogan_fa: هر پوشش باز مجموعهٔ K = {0} U {1/n} با یک مجموعهٔ پوشانندهٔ صفر به‌جز حداکثر متناهی عضو بقیهٔ نقاط را می‌پوشاند
slogan_en: Any open cover of K = {0} U {1/n} has one open set containing 0 that swallows all but finitely many points 1/n.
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
  - rudin-pma-3e#Ch2.Ex12:p44
authors:
  - human:arsalan-dalvand
created: '2026-12-04T15:15:00Z'
updated: '2026-12-04T15:15:00Z'
rel_requires:
  - open-covers-and-compact-sets
  - neighborhoods-limit-points-and-open-closed-sets
  - archimedean-property-and-density-of-q
rel_uses_technique:
  - strategy-proving-universal-goals
  - strategy-using-quantified-givens
tags:
  - فشردگی
  - پوشش_باز
  - زیرپوشش_متناهی
  - خاصیت_ارشمیدسی
  - رودین
---

:::question[تمرین ۲.۱۲ — اثبات مستقیم فشردگی با تعریف پوشش باز]{#problem}
فرض کنید :hyp[$K \subseteq \mathbb{R}^1$ شامل $0$ و اعداد $1/n$ برای $n = 1, 2, 3, \dots$ باشد]{#H1}. ثابت کنید :goal[$K$ مستقیماً بنا بر تعریف فشرده است]{#G1} *(بدون استفاده از قضیهٔ هاینه–بورل)*.
:::

:::hint[راهنمایی ۱: صورت‌بندی و چیدمان]{#tier-1 tier=1 foldable}
از [[theorem-heine-borel|قضیهٔ هاینه–بورل]] (بسته و کران‌دار $\implies$ فشرده) استفاده **نکنید**. به‌جای آن، مستقیماً از تعریف ۲.۳۲ رودین ([[open-covers-and-compact-sets|پوشش باز و مجموعه‌های فشرده]]) آغاز کنید: یک پوشش باز *دلخواه* $\{G_\alpha\}$ از $K$ در $\mathbb{R}^1$ بگیرید و به صورت صریح یک زیرپوشش متناهی بسازید.
:::

:::hint[راهنمایی ۲: ایدهٔ کلیدی و ابزارها]{#tier-2 tier=2 foldable}
چون $0 \in K$ است، یکی از مجموعه‌های پوشش مانند $G_{\alpha_0}$ باید شامل $0$ باشد. چون $G_{\alpha_0}$ باز است، شامل یک قطعهٔ باز کامل $(-r, r)$ پیرامون $0$ است. بنا بر خاصیت ارشمیدسی ([[archimedean-property-and-density-of-q|خاصیت ارشمیدسی و چگالی Q]])، تقریباً همهٔ نقاط $1/n$ درون $(-r, r) \subseteq G_{\alpha_0}$ می‌افتند.
:::

:::hint[راهنمایی ۳: اسکلت برهان]{#tier-3 tier=3 foldable}
1. پوشش باز دلخواه $\{G_\alpha\}$ از $K$ در $\mathbb{R}^1$ را بگیرید.
2. اندیس $\alpha_0$ را با $0 \in G_{\alpha_0}$ برگزینید و با استفاده از باز بودن $G_{\alpha_0}$، شعاع $r > 0$ را چنان بیابید که $(-r, r) \subseteq G_{\alpha_0}$.
3. با خاصیت ارشمیدسی عدد صحیح $N \ge 2$ را چنان بیابید که $N > 1/r$، پس برای هر $n \ge N$ داریم $0 < 1/n \le 1/N < r$ و بنابراین $\{1/n \mid n \ge N\} \subseteq G_{\alpha_0}$.
4. برای هر یک از نقاط متناهیِ باقی‌ماندهٔ $1, 1/2, \dots, 1/(N-1)$، اندیس $\alpha_k$ را با $1/k \in G_{\alpha_k}$ برگزینید. نتیجه بگیرید که $\{G_{\alpha_0}, G_{\alpha_1}, \dots, G_{\alpha_{N-1}}\}$ زیرپوشش متناهی $K$ است.
:::

::::::solution[راه‌حل کامل و استوار]{#solution foldable}

:::tip[جرقهٔ کلیدی]
چون $0 \in K$ حد دنبالهٔ $1/n$ است، هر مجموعهٔ باز $G_{\alpha_0}$ که $0$ را بپوشاند، یک بازهٔ باز کامل $(-r, r)$ پیرامون $0$ را در بر می‌گیرد. این تک‌مجموعهٔ باز همهٔ بی‌نهایت نقطهٔ $1/n < r$ را یک‌جا می‌پوشاند و تنها تعداد متناهی نقطه بیرون از آن می‌مانند.
:::

:::::proof[بررسی مستقیم فشردگی با تعریف پوشش باز]{proves="G1"}

::::step[گام ۱: باز کردن پوشش باز دلخواه و محصور کردن ۰ در یک همسایگی]{uses="H1" cites="open-covers-and-compact-sets,neighborhoods-limit-points-and-open-closed-sets,strategy-proving-universal-goals"}
فرض کنید $\{G_\alpha\}$ یک پوشش باز دلخواه از $K$ در $\mathbb{R}^1$ باشد (تعریف ۲.۳۱ رودین در [[open-covers-and-compact-sets|پوشش باز و مجموعه‌های فشرده]])؛ یعنی هر $G_\alpha$ یک زیرمجموعهٔ باز در $\mathbb{R}^1$ است و
$$
\begin{aligned}
K &= \{0\} \cup \left\{\, \frac{1}{n} \;\middle|\; n \in \mathbb{Z}^+ \,\right\} \\
  &\subseteq \bigcup_\alpha G_\alpha.
\end{aligned}
$$
چون $0 \in K$ و $K \subseteq \bigcup_\alpha G_\alpha$ است، دست‌کم یک اندیس $\alpha_0$ وجود دارد به‌طوری که $0 \in G_{\alpha_0}$.

از آنجا که $G_{\alpha_0}$ در $\mathbb{R}^1$ باز است (تعریف ۲.۱۸(ج) در [[neighborhoods-limit-points-and-open-closed-sets|همسایگی، نقطهٔ حدی و مجموعه‌های باز و بسته]])، $0$ یک نقطهٔ درونی $G_{\alpha_0}$ است. پس شعاع $r > 0$ وجود دارد به‌طوری که همسایگی باز $N_r(0) = (-r, r)$ در شرط زیر صدق کند:
$$
(-r, r) \subseteq G_{\alpha_0}.
$$
::::

::::step[گام ۲: پوشش دادن دنبالهٔ بی‌نهایت با خاصیت ارشمیدسی]{uses="H1" cites="archimedean-property-and-density-of-q,strategy-using-quantified-givens"}
چون $r > 0$ است، بنا بر خاصیت ارشمیدسی در $\mathbb{R}$ (قضیهٔ ۱.۲۰(الف) رودین در [[archimedean-property-and-density-of-q|خاصیت ارشمیدسی و چگالی Q]]) عدد صحیح مثبت $N_0 \in \mathbb{Z}^+$ وجود دارد به‌طوری که $N_0 r > 1$، یعنی $1/N_0 < r$. قرار دهید $N = \max(N_0, 2)$؛ آنگاه $N$ عددی صحیح با شرایط $N \ge 2$ و $1/N < r$ است.

برای هر عدد صحیح $n \ge N$ داریم
$$
0 < \frac{1}{n} \le \frac{1}{N} < r,
$$
و به‌طور خاص $-r < 0 < \frac{1}{n} < r$، پس $\frac{1}{n} \in (-r, r) \subseteq G_{\alpha_0}$. بنابراین، تمام دنبالهٔ $\{0\} \cup \{\, 1/n \mid n \ge N \,\}$ تنها با همین یک مجموعهٔ باز $G_{\alpha_0}$ پوشانده می‌شود:
$$
\{0\} \cup \left\{\, \frac{1}{n} \;\middle|\; n \ge N \,\right\} \subseteq G_{\alpha_0}.
$$
::::

::::step[گام ۳: پوشش دادن تعداد متناهی نقاط باقی‌مانده]{uses="H1" cites="open-covers-and-compact-sets" proves="G1"}
تنها نقاطی از $K$ که هنوز عضویتشان در $G_{\alpha_0}$ تضمین نشده، تعداد متناهی عضو زیرند:
$$
\frac{1}{1},\; \frac{1}{2},\; \dots,\; \frac{1}{N - 1}.
$$
چون $K \subseteq \bigcup_\alpha G_\alpha$ است، برای هر $k \in \{1, 2, \dots, N - 1\}$ می‌توانیم اندیس $\alpha_k$ را چنان برگزینیم که $\frac{1}{k} \in G_{\alpha_k}$.

آنگاه $\{G_{\alpha_0}, G_{\alpha_1}, \dots, G_{\alpha_{N-1}}\}$ زیرخانواده‌ای متناهی از $\{G_\alpha\}$ (شامل حداکثر $N$ مجموعه، در صورتی که برخی اندیس‌ها یکسان باشند) است که در شمول زیر صدق می‌کند:
$$
\begin{aligned}
K &= \bigl(\{0\} \cup \{1/n : n \ge N\}\bigr) \cup \{1/1, \dots, 1/(N - 1)\} \\
  &\subseteq G_{\alpha_0} \cup G_{\alpha_1} \cup \dots \cup G_{\alpha_{N-1}}.
\end{aligned}
$$
چون $\{G_\alpha\}$ یک پوشش باز دلخواه از $K$ بود، $K$ مستقیماً بنا بر تعریف ۲.۳۲ رودین فشرده است. $\blacksquare$
::::

:::::

:::example[ردیابی عددی ملموس: epsilon = 0.05]
فرض کنید مجموعهٔ پوشش $G_{\alpha_0}$ که شامل $0$ است، گوی $B_{0.05}(0) = (-0.05, 0.05)$ را در بر بگیرد؛ در این صورت $\varepsilon = 0.05 = \frac{1}{20}$ و آستانهٔ متناهی برابر $N = 20$ است. برای هر $n \ge 21$ داریم
$$
0 < \frac{1}{n} \le \frac{1}{21} \approx 0.0476 < 0.05,
$$
پس دنبالهٔ بی‌نهایت $\{0\} \cup \{\, 1/n \mid n \ge 21 \,\}$ درون تک‌گوی $B_{0.05}(0) \subseteq G_{\alpha_0}$ قرار می‌گیرد. بیرون از $B_{0.05}(0)$ حداکثر $20$ نقطهٔ تنها یعنی $\{1, \frac{1}{2}, \dots, \frac{1}{20}\}$ باقی می‌مانند که با حداکثر $20$ مجموعهٔ دیگر $G_{\alpha_1}, \dots, G_{\alpha_{20}}$ پوشانده می‌شوند.
:::

::::::

:::pitfall[خطاهای رایج و حالت‌های مرزی]
1. **استناد به قضیهٔ هاینه–بورل:** با وجود آن‌که $K$ واقعاً بسته ($K' = \{0\} \subseteq K$) و کران‌دار ($K \subseteq [0, 1]$) است، صورت تمرین به‌صراحت استفاده از قضیهٔ هاینه–بورل ([[theorem-heine-borel|قضیهٔ هاینه–بورل]]) را منع می‌کند. توسل به هاینه–بورل هدف اصلی تمرین را که دیدن سازوکار مستقیم پوشش‌های باز است از میان می‌برد.
2. **قطعه فرض کردن مجموعه‌های باز $G_\alpha$:** یک مجموعهٔ باز دلخواه $G_{\alpha_0}$ در $\mathbb{R}^1$ لزوماً یک تک‌قطعهٔ $(a, b)$ نیست. اما چون $0 \in G_{\alpha_0}$ و $G_{\alpha_0}$ باز است، *شامل* یک قطعهٔ متقارن $(-r, r)$ هست و برهان به چیزی بیش از این نیاز ندارد.
3. **بررسی نکردن حالت $N = 1$:** اگر $r > 1$ باشد، $N_0 = 1$ از پیش در $1/N_0 < r$ صدق می‌کند و کل مجموعهٔ $K$ درون خود $G_{\alpha_0}$ قرار می‌گیرد. قرار دادن $N = \max(N_0, 2)$ تضمین می‌کند بازهٔ اندیس $1 \le k \le N - 1$ همیشه ناتهی است و از نمادگذاری تهی جلوگیری می‌شود.
:::

:::remark[نگرش کلان و پیوندها]
این تمرین سازوکار دقیق فشردگی دنباله‌های همگرا همراه با حدشان را جدا و روشن می‌کند. در *هر* فضای متری $X$، اگر دنبالهٔ $\{p_n\}$ به $p$ همگرا شود، مجموعهٔ $K = \{p\} \cup \{p_n : n \in \mathbb{Z}^+\}$ دقیقاً با همین استدلال «یک همسایگی پیرامون حد به اضافهٔ تعداد متناهی عضو باقی‌مانده» فشرده است. تکرار این ایده در دو ترازِ نقاط حدی، ساخت [[rudin-ch2-ex-13|تمرین ۲.۱۳]] را نتیجه می‌دهد که یک مجموعهٔ فشرده با شمارا بی‌نهایت نقطهٔ حدی است.
:::
