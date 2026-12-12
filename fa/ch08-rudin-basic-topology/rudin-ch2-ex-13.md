---
uid: MK-EG6XYB
kind: problem
subtype: university_proof
slug: rudin-ch2-ex-13
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:936689e2283c"
translators:
  - "process:ai-translator/2.0"
title_fa: تمرین ۲.۱۳ رودین — مجموعهٔ فشرده با نقاط حدی شمارای نامتناهی
title_en: "Rudin Ex. 2.13 — Compact Set with Countably Many Limit Points"
slogan_fa: افزودن خوشه‌های همگرا به هر نقطهٔ 2^{-m} در مجموعهٔ {0} U {2^{-m}} یک مجموعهٔ فشرده با شمارا بی‌نهایت نقطهٔ حدی می‌سازد
slogan_en: Attaching a sequence converging to each 2^{-m} inside {0} U {2^{-m}} yields a compact set whose limit points are precisely {0} U {2^{-m}}.
msc_primary: '54D30'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: create
bloom_knowledge: conceptual
dok: 3
sources:
  - rudin-pma-3e#Ch2.Ex13:p44
authors:
  - human:arsalan-dalvand
created: '2026-12-04T15:15:00Z'
updated: '2026-12-04T15:15:00Z'
rel_requires:
  - open-covers-and-compact-sets
  - neighborhoods-limit-points-and-open-closed-sets
  - rudin-countability-bridge
  - theorem-heine-borel
  - well-ordering-principle
rel_applies_theorem:
  - theorem-heine-borel
rel_uses_technique:
  - strategy-disjunction-and-proof-by-cases
  - strategy-proving-existential-goals
tags:
  - فشردگی
  - نقطه_حدی
  - مجموعه_شمارا
  - قضیه_هاینه_بورل
  - رودین
---

:::question[تمرین ۲.۱۳ — مجموعهٔ فشرده با مجموعهٔ نقاط حدی شمارا]{#problem}
:goal[یک مجموعهٔ فشردهٔ $K$ از اعداد حقیقی بسازید که نقاط حدی آن یک مجموعهٔ شمارا تشکیل دهند]{#G1}.
:::

:::hint[راهنمایی ۱: صورت‌بندی و چیدمان]{#tier-1 tier=1 foldable}
قرارداد رودین در تعریف ۲.۴ ([[rudin-countability-bridge|پل شمارایی رودین]]) را به یاد داشته باشید: **شمارا** به معنای *شمارای نامتناهی* (هم‌توان با $\mathbb{Z}^+$) است، نه متناهی! اگر تنها از $\{0\} \cup \{1/n\}$ استفاده کنید، مجموعهٔ نقاط حدی آن $\{0\}$ است که متناهی است. به یک لایهٔ دوم از دنباله‌ها نیاز دارید تا بی‌نهایت نقطه به نقطهٔ حدی تبدیل شوند؛ و این نقاط حدی نیز باید به نقطه‌ای در $K$ همگرا شوند تا $K$ بسته بماند.
:::

:::hint[راهنمایی ۲: ایدهٔ کلیدی و ابزارها]{#tier-2 tier=2 foldable}
با مجموعهٔ فشردهٔ $\{0\} \cup \{2^{-m} \mid m \in \mathbb{Z}^+\}$ (مشابه [[rudin-ch2-ex-12|تمرین ۲.۱۲]]) آغاز کنید. پیرامون هر $2^{-m}$، دنبالهٔ $a_{m, n} = 2^{-m} + 2^{-m-n}$ ($n \ge 2$) را بیفزایید که از راست به $2^{-m}$ همگرا شود بی‌آن‌که به $2^{-(m-1)}$ برسد. بررسی کنید که بازه‌های $I_m = [2^{-m}, \frac{5}{4}\cdot 2^{-m}]$ دوبه‌دو مجزا هستند!
:::

:::hint[راهنمایی ۳: اسکلت برهان]{#tier-3 tier=3 foldable}
1. تعریف کنید $K = \{0\} \cup \{2^{-m} \mid m \in \mathbb{Z}^+\} \cup \{2^{-m} + 2^{-m-n} \mid m, n \in \mathbb{Z}^+,\ n \ge 2\}$ و نشان دهید $K \subseteq [0, 5/8]$ و بازه‌های $I_m = [2^{-m}, \frac{5}{4}\cdot 2^{-m}]$ در $\max I_{m+1} < \min I_m$ صدق می‌کنند.
2. ثابت کنید $K' = L$ است، که در آن $L = \{0\} \cup \{2^{-m} \mid m \in \mathbb{Z}^+\}$: شمول $L \subseteq K'$ را مستقیم نشان دهید و نشان دهید هر $p \notin L$ دارای یک همسایگی جداکنندهٔ $N_r(p)$ است که اشتراکش با $K$ حداکثر $\{p\}$ است.
3. چون $K' = L \subseteq K$ و $K \subseteq [0, 1]$ است، $K$ بسته و کران‌دار و در نتیجه بنا بر [[theorem-heine-borel|قضیهٔ هاینه–بورل]] فشرده است (یا مستقیماً با پوشش باز).
4. یک تناظر یک‌به‌یک $\mathbb{Z}^+ \to K'$ معرفی کنید تا شمارای نامتناهی بودن $K'$ تأیید شود.
:::

::::::solution[راه‌حل کامل و استوار]{#solution foldable}

:::tip[جرقهٔ کلیدی]
یک دنبالهٔ همگرا تنها یک نقطهٔ حدی می‌سازد، پس پیرامون هر جملهٔ $2^{-m}$ از دنبالهٔ نخست $2^{-m} \to 0$ یک دنبالهٔ ثانویهٔ همگرا می‌چینیم. کوچک گرفتن گام‌های ثانویه به اندازهٔ $2^{-m-n}$ خوشه‌ها را در بازه‌های مجزای $I_m$ نگه می‌دارد تا هم $K$ بسته و کران‌دار بماند و هم نقطهٔ حدی ناخواسته‌ای پدید نیاید.
:::

:::::proof[ساخت و اثبات کامل ویژگی‌های K]{proves="G1"}

::::step[گام ۱: تعریف K و هندسهٔ بلوک‌های آن]{cites="archimedean-property-and-density-of-q,strategy-proving-existential-goals"}
زیرمجموعهٔ $K \subseteq \mathbb{R}^1$ را به صورت زیر تعریف کنید:
$$
\begin{aligned}
K = \{0\} &\cup \left\{\, 2^{-m} \;\middle|\; m \in \mathbb{Z}^+ \,\right\} \\
          &\cup \left\{\, 2^{-m} + 2^{-m-n} \;\middle|\; m, n \in \mathbb{Z}^+,\ n \ge 2 \,\right\},
\end{aligned}
$$
و قرار دهید
$$
L = \{0\} \cup \left\{\, 2^{-m} \;\middle|\; m \in \mathbb{Z}^+ \,\right\}.
$$
برای هر $m \in \mathbb{Z}^+$، بازهٔ بستهٔ $I_m = [2^{-m}, \frac{5}{4}\cdot 2^{-m}]$ را تعریف کنید و برای $n \ge 2$ بنویسید $a_{m, n} = 2^{-m} + 2^{-m-n}$. به سه واقعیت ساختاری زیر توجه کنید:
1. **محصور بودن در $I_m$:** برای هر $m \ge 1$ و $n \ge 2$، چون $2^{-m-n} \le 2^{-m-2} = \frac{1}{4}\cdot 2^{-m}$ است، داریم
   $$
   2^{-m} < a_{m, n} \le 2^{-m} + 2^{-m-2} = \frac{5}{4}\cdot 2^{-m},
   $$
   پس $\{2^{-m}\} \cup \{a_{m, n} \mid n \ge 2\} \subseteq I_m$.
2. **جدایی اکید بلوک‌های $I_m$:** برای هر $m \ge 1$،
   $$
   \max I_{m+1} = \frac{5}{4}\cdot 2^{-(m+1)} = \frac{5}{8}\cdot 2^{-m} < 2^{-m} = \min I_m.
   $$
   بنابراین بازه‌های $I_1, I_2, I_3, \dots$ دوبه‌دو مجزا هستند و به صورت اکید به سوی $0$ پایین می‌آیند.
3. **کران‌دار بودن:** هر $x \in K$ در $0 \le x \le \max I_1 = \frac{5}{4}\cdot \frac{1}{2} = \frac{5}{8} < 1$ صدق می‌کند، پس $K \subseteq [0, 1]$.
::::

::::step[گام ۲: اثبات K' = L]{cites="neighborhoods-limit-points-and-open-closed-sets,well-ordering-principle,archimedean-property-and-density-of-q,strategy-disjunction-and-proof-by-cases"}
ابتدا نامساوی مقدماتی $2^k > k$ را برای همهٔ $k \in \mathbb{Z}^+$ یادآوری می‌کنیم (با استقرا: $2^1 = 2 > 1$ و از $2^k > k$ نتیجه می‌شود $2^{k+1} = 2\cdot 2^k > 2k \ge k + 1$).

**شمول $L \subseteq K'$:**
1. **$0 \in K'$:** فرض کنید $r > 0$ دلخواه باشد. بنا بر خاصیت ارشمیدسی ([[archimedean-property-and-density-of-q|خاصیت ارشمیدسی و چگالی Q]])، $m \in \mathbb{Z}^+$ را چنان برگزینید که $m > 1/r$. آنگاه $2^m > m > 1/r$، پس $0 < 2^{-m} < r$. چون $2^{-m} \in K$ و $2^{-m} \neq 0$ است، داریم $2^{-m} \in N_r(0) \cap K$. پس $0 \in K'$.
2. **$2^{-m} \in K'$ برای هر $m \in \mathbb{Z}^+$:** فرض کنید $r > 0$ دلخواه باشد. عدد صحیح $n \ge 2$ را چنان برگزینید که $n > 1/r$. آنگاه $2^{m+n} > m + n > n > 1/r$، پس $2^{-m-n} < r$. در نتیجه عضو $a_{m, n} = 2^{-m} + 2^{-m-n} \in K$ در $a_{m, n} \neq 2^{-m}$ و $|a_{m, n} - 2^{-m}| = 2^{-m-n} < r$ صدق می‌کند و لذا $a_{m, n} \in N_r(2^{-m}) \cap K$. پس $2^{-m} \in K'$.

**شمول $K' \subseteq L$:** فرض کنید $p \in \mathbb{R}^1 \setminus L$ دلخواه باشد. نشان می‌دهیم $p \notin K'$ و بدین منظور $r > 0$ را چنان می‌یابیم که $N_r(p) \cap K \subseteq \{p\}$:
1. **حالت ۱ ($p < 0$):** قرار دهید $r = -p > 0$. چون $K \subseteq [0, 5/8]$ است، $N_r(p) = (2p, 0)$ و $N_r(p) \cap K = \varnothing$.
2. **حالت ۲ ($p > 5/8$):** قرار دهید $r = p - 5/8 > 0$. چون $K \subseteq [0, 5/8]$ است، $N_r(p) \subseteq (5/8, \infty)$ و $N_r(p) \cap K = \varnothing$.
3. **حالت ۳ ($0 < p \le 5/8$ و $p \notin L$):** عدد $k \in \mathbb{Z}^+$ را با $k > 1/p$ برگزینید، پس $2^{-k} < k^{-1} < p$. بنا بر [[well-ordering-principle|اصل خوش‌ترتیبی]]، مجموعهٔ ناتهی $\{k \in \mathbb{Z}^+ \mid 2^{-k} < p\}$ دارای کوچک‌ترین عضو $m \in \mathbb{Z}^+$ است.
   * اگر $m = 1$ باشد، آنگاه $2^{-1} < p \le 5/8 < 1 = 2^0$.
   * اگر $m \ge 2$ باشد، کمینگی $m$ می‌دهد $2^{-(m-1)} \ge p$ و چون $p \notin L$ است، $p \neq 2^{-(m-1)}$، پس $2^{-m} < p < 2^{-(m-1)}$.

   در هر دو زیرحالت داریم $2^{-m} < p < 2^{-(m-1)}$ و $p \le 5/8$. همهٔ نقاط $K \setminus I_m$ یا در $x \le \max I_{m+1} = \frac{5}{8}\cdot 2^{-m} < 2^{-m}$ صدق می‌کنند (اگر $x = 0$ یا $x \in I_j$ برای $j > m$) یا در $x \ge 2^{-(m-1)}$ (اگر $m \ge 2$ و $x \in I_j$ برای $j < m$).
   * **زیرحالت ۳(الف) ($p > \frac{5}{4}\cdot 2^{-m}$):** چون $p \le 5/8 = \frac{5}{4}\cdot 2^{-1}$ است، این حالت ایجاب می‌کند که $m \ge 2$. قطعهٔ باز $(\frac{5}{4}\cdot 2^{-m}, 2^{-(m-1)})$ شامل $p$ است و هم از $I_m$ و هم از $K \setminus I_m$ مجزاست. با قرار دادن $r = \min(p - \frac{5}{4}\cdot 2^{-m},\, 2^{-(m-1)} - p) > 0$ داریم $N_r(p) \cap K = \varnothing$.
   * **زیرحالت ۳(ب) ($2^{-m} < p \le \frac{5}{4}\cdot 2^{-m}$):** اینجا $p - 2^{-m} > 0$ است، پس بنا بر خاصیت ارشمیدسی مجموعهٔ $\{n \in \mathbb{Z} \mid n \ge 2,\ 2^{-m-n} < p - 2^{-m}\}$ ناتهی است؛ کوچک‌ترین عضو آن را $n_0$ بنامید. چون $2^{-m-2} = \frac{5}{4}\cdot 2^{-m} - 2^{-m} \ge p - 2^{-m}$ است، $n = 2$ در این مجموعه نیست، پس $n_0 \ge 3$. بنا بر کمینگی $n_0$، داریم
     $$
     a_{m, n_0} = 2^{-m} + 2^{-m-n_0} < p \le 2^{-m} + 2^{-m-(n_0 - 1)} = a_{m, n_0 - 1}.
     $$
     درون $I_m$، دنبالهٔ $a_{m, n}$ بر حسب $n$ اکیداً نزولی است، پس $(a_{m, n_0}, a_{m, n_0 - 1}) \cap K = \varnothing$.
     * اگر $p < a_{m, n_0 - 1}$ باشد، قرار دهید $r = \min(p - a_{m, n_0},\, a_{m, n_0 - 1} - p) > 0$؛ آنگاه $N_r(p) \cap K = \varnothing$.
     * اگر $p = a_{m, n_0 - 1}$ و $n_0 \ge 4$ باشد، قرار دهید $r = \min(p - a_{m, n_0},\, a_{m, n_0 - 2} - p) > 0$؛ آنگاه $N_r(p) \cap K = \{p\}$.
     * اگر $p = a_{m, n_0 - 1}$ و $n_0 = 3$ باشد (یعنی $p = a_{m, 2} = \frac{5}{4}\cdot 2^{-m}$)، قرار دهید $r = \min(p - a_{m, 3},\, 2^{-(m-1)} - p) > 0$؛ آنگاه $N_r(p) \cap K = \{p\}$.

در هر حالت، $N_r(p) \cap K$ هیچ نقطه‌ای متمایز از $p$ ندارد، پس $p \notin K'$. بنابراین $K' = L$.
::::

::::step[گام ۳: اثبات فشردگی K]{cites="theorem-heine-borel,neighborhoods-limit-points-and-open-closed-sets"}
بنا بر گام ۲، $K' = L \subseteq K$، پس هر نقطهٔ حدی $K$ در $K$ قرار دارد؛ در نتیجه $K$ بسته است (تعریف ۲.۱۸(ت) در [[neighborhoods-limit-points-and-open-closed-sets|همسایگی، نقطهٔ حدی و مجموعه‌های باز و بسته]]). بنا بر گام ۱، $K \subseteq [0, 1]$، پس $K$ کران‌دار است. بنا بر قضیهٔ هاینه–بورل ([[theorem-heine-borel|قضیهٔ هاینه–بورل]]، قضیهٔ ۲.۴۱ رودین)، هر زیرمجموعهٔ بسته و کران‌دار از $\mathbb{R}^1$ فشرده است؛ بنابراین $K$ فشرده است.

:::warrant[برهان مستقیم پوشش باز برای فشردگی K (بدون قضیهٔ هاینه–بورل)]
فرض کنید $\{G_\alpha\}$ هر پوشش باز دلخواه از $K$ باشد. اندیس $\alpha_0$ را با $0 \in G_{\alpha_0}$ و شعاع $r > 0$ را با $(-r, r) \subseteq G_{\alpha_0}$ برگزینید. عدد $M \in \mathbb{Z}^+$ را چنان بیابید که $\frac{5}{4}\cdot 2^{-M} < r$؛ آنگاه برای همهٔ $m \ge M$ داریم $I_m \subseteq (0, r) \subseteq G_{\alpha_0}$.

برای هر $m \in \{1, \dots, M - 1\}$، بلوک $K \cap I_m = \{2^{-m}\} \cup \{a_{m, n} \mid n \ge 2\}$ با همان استدلال «یک همسایگی پیرامون حد به اضافهٔ تعداد متناهی عضو باقی‌مانده» در [[rudin-ch2-ex-12|تمرین ۲.۱۲]] فشرده است. پس هر یک از مجموعه‌های متناهیِ $K \cap I_1, \dots, K \cap I_{M-1}$ با تعداد متناهی مجموعه از $\{G_\alpha\}$ پوشانده می‌شود، و اجتماع آن‌ها همراه با $G_{\alpha_0}$ یک زیرپوشش متناهی برای $K$ می‌سازد.
:::
::::

::::step[گام ۴: اثبات شمارای نامتناهی بودن K']{cites="rudin-countability-bridge" proves="G1"}
نگاشت $f : \mathbb{Z}^+ \to K'$ را به صورت زیر تعریف کنید:
$$
f(1) = 0, \qquad f(k) = 2^{-(k - 1)} \quad (k = 2, 3, 4, \dots).
$$
آنگاه $f$ پوشا بر $K' = \{0\} \cup \{2^{-m} \mid m \in \mathbb{Z}^+\}$ است. افزون بر این، $f$ یک‌به‌یک است زیرا برای همهٔ $k \ge 2$ داریم $f(k) > 0 = f(1)$ و نگاشت $k \mapsto 2^{-(k - 1)}$ روی $\{2, 3, 4, \dots\}$ اکیداً نزولی است. بنابراین $K' \sim \mathbb{Z}^+$ است و لذا $K'$ به معنای تعریف ۲.۴ رودین ([[rudin-countability-bridge|پل شمارایی رودین]]) شمارا (شمارای نامتناهی) است. $\blacksquare$
::::

:::::

::::::

:::pitfall[خطاهای رایج و حالت‌های مرزی]
1. **ساختن مجموعه‌ای با تنها تعداد متناهی نقطهٔ حدی:** در اصطلاح‌شناسی رودین ([[rudin-countability-bridge|پل شمارایی رودین]])، «شمارا» به‌طور اکید مجموعه‌های متناهی را کنار می‌گذارد. بنابراین $K = \{0\} \cup \{1/n\}$ (که $K' = \{0\}$ دارد) یا $K = [0, 1]$ (که $K' = [0, 1]$ و ناشماراست) هر دو شرط را برآورده نمی‌کنند.
2. **اجازه دادن به برخورد یا خروج دنباله‌های ثانویه از $[0, 1]$:** اگر کسی بدون کوچک کردن گام‌ها $a_{m, n} = \frac{1}{m} + \frac{1}{n}$ بگیرد، نقاط هم‌پوشانی می‌کنند و نقاط حدی اضافی می‌سازند! کاهش دادن جابه‌جایی به $2^{-m-n}$ ($n \ge 2$) هر خوشه را درون $I_m = [2^{-m}, \frac{5}{4}\cdot 2^{-m}]$ نگه می‌دارد و خوشه‌ها را دوبه‌دو مجزا می‌کند.
3. **فراموش کردن گنجاندن $0$ در $K$:** اگر $0$ از $K$ حذف شود، همچنان $0$ نقطهٔ حدی $K$ است (زیرا $2^{-m} \to 0$)، پس $K$ بسته نیست و در نتیجه فشرده نخواهد بود.
:::

:::remark[نگرش کلان و پیوندها]
این ساخت یک مجموعه با رتبهٔ کانتور–بندیکسون $2$ را در $\mathbb{R}^1$ پیاده‌سازی می‌کند: $K' = \{0\} \cup \{2^{-m} \mid m \in \mathbb{Z}^+\}$ شماراست و خود یک نقطهٔ حدی یعنی $K'' = (K')' = \{0\}$ دارد، در حالی که $K''' = \varnothing$ است. به‌طور کلی‌تر، می‌توان زیرمجموعه‌های فشردهٔ شمارایی از $\mathbb{R}$ برای هر رتبهٔ اردینال شمارا ساخت. همچنین بنا بر تمرین ۲.۲۸، هر مجموعهٔ بستهٔ شمارا در $\mathbb{R}$ دارای نقاط تنهاست و هرگز نمی‌تواند کامل باشد (هم‌راستا با [[theorem-uncountability-of-perfect-sets|قضیهٔ ناشمارایی مجموعه‌های کامل]]).
:::
