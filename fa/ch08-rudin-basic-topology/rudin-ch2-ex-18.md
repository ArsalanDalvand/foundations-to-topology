---
uid: MK-ZAEFY4
kind: problem
subtype: university_proof
slug: rudin-ch2-ex-18
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:69bb0b144867"
translators:
  - "process:ai-translator/2.0"
title_fa: تمرین ۲.۱۸ رودین — وجود مجموعهٔ کاملِ ناتهی بدون عدد گویا در R^1
title_en: Rudin Ex. 2.18 — Nonempty Perfect Set Containing No Rational Number
aliases: []
slogan_fa: ساخت صریح یک مجموعهٔ کامل ناتهی در R^1 با تقاطع بازه‌های بسته‌ٔ دودویی تودرتو که تک‌تک اعضای شمارش‌شدهٔ Q را دور می‌زند
slogan_en: Explicit construction of a nonempty perfect subset of R^1 avoiding all rationals via a binary tree of nested closed intervals
msc_primary: '54E35'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: create
bloom_knowledge: conceptual
dok: 3
sources:
  - rudin-pma-3e#Ex2.18:p44
authors:
  - human:arsalan-dalvand
created: '2026-12-04T15:30:00Z'
updated: '2026-12-04T15:30:00Z'
rel_requires:
  - cantor-intersection-theorem-compact
  - closed-subsets-of-compact-sets
  - countable-union-and-countability-of-q
  - theorem-heine-borel
rel_applies_theorem:
  - cantor-intersection-theorem-compact
  - closed-subsets-of-compact-sets
  - theorem-heine-borel
  - theorem-uncountability-of-perfect-sets
rel_uses_technique:
  - strategy-proving-existential-goals
  - strategy-proving-universal-goals
tags:
  - مجموعه_کامل
  - اعداد_گنگ
  - قضیه_اشتراک_کانتور
  - درخت_دودویی
  - رودین_فصل_۲
---

:::question[تمرین ۲.۱۸ — مجموعهٔ کامل ناتهی بدون عدد گویا]{#problem}
آیا در $\mathbb{R}^1$ مجموعهٔ کاملِ ناتهی‌ای وجود دارد که شامل هیچ عدد گویایی نباشد؟
:::

:::hint[راهنمایی ۱: صورت‌بندی و چیدمان]{#tier-1 tier=1 foldable}
مجموعهٔ کاملی چون $P$ را برندارید و $\mathbb{Q}$ را از آن کم کنید: مجموعهٔ $P \setminus \mathbb{Q}$ معمولاً بسته نمی‌ماند. در عوض، مجموعهٔ کامل $P$ را از نو طوری بسازید که هر عدد گویا در جریان خودِ ساخت کنار گذاشته شود.
:::

:::hint[راهنمایی ۲: ایدهٔ کلیدی و ابزارها]{#tier-2 tier=2 foldable}
از آنجا که $\mathbb{Q}$ شمارا است ([[countable-union-and-countability-of-q|قضیهٔ ۲.۱۳]])، آن را به صورت $\mathbb{Q} = \{r_1, r_2, r_3, \dots\}$ بشمارید. درختی دودویی از بازه‌های بستهٔ کران‌دار و تودرتو $I_s$ ($s \in \{0, 1\}^n$) بسازید. در مرحلهٔ $n$، هر بازهٔ مرحلهٔ $(n-1)$ یعنی $I_s$ را به دو زیربازهٔ بستهٔ مجزای $I_{s0}$ و $I_{s1}$ با طول کمتر از $3^{-n}$ بشکنید که هر دو از $r_n$ پرهیز کنند.
:::

:::hint[راهنمایی ۳: اسکلت برهان]{#tier-3 tier=3 foldable}
1. قرار دهید $I_\emptyset = [0, 1]$ و $F_0 = I_\emptyset$. به‌طور استقرایی در مرحلهٔ $n \ge 1$، درون $I_s = [a, b]$ زیربازه‌ای چون $[a', b'] \subseteq [a, b] \setminus \{r_n\}$ به طول دست‌کم $\frac{3}{10}(b - a)$ برگزینید و دو زیربازهٔ بستهٔ مجزا $I_{s0}, I_{s1} \subseteq [a', b']$ با طول کمتر از $3^{-n}$ در آن جای دهید.
2. تعریف کنید $F_n = \bigcup_{s \in \{0, 1\}^n} I_s$ و $P = \bigcap_{n=0}^\infty F_n$.
3. با [[cantor-intersection-theorem-compact|نتیجهٔ قضیهٔ ۲.۳۶]] نشان دهید $P \neq \emptyset$ است و با قضیهٔ ۲.۲۴(پ) نشان دهید $P$ بسته است.
4. بررسی کنید برای هر $n \ge 1$ داریم $r_n \notin F_n \supseteq P$، پس $P \cap \mathbb{Q} = \emptyset$.
5. برای هر $x \in P$ و $\varepsilon > 0$، عدد $n \ge 1$ را با $3^{-n} < \varepsilon$ برگزینید. فرض کنید $x \in I_{si}$ ($s \in \{0,1\}^n$ و $i \in \{0,1\}$)؛ نتیجهٔ قضیهٔ ۲.۳۶ را بر $\{I_{s(1-i)} \cap F_m\}_{m \ge n+1}$ اعمال کنید تا نقطه‌ای چون $y \in I_{s(1-i)} \cap P \subseteq N_\varepsilon(x) \setminus \{x\}$ به دست آید.
:::

::::::solution[راه‌حل کامل و استوار]{#solution foldable}

**پاسخ:** **بله.** زیرمجموعهٔ کامل و ناتهی‌ای چون $P \subseteq \mathbb{R}^1$ وجود دارد که شامل هیچ عدد گویایی نیست.

:::tip[جرقهٔ کلیدی]
کم کردن $\mathbb{Q}$ از یک مجموعهٔ کامل، بسته بودن آن را از بین می‌برد؛ پس به‌جای آن، اعضای فهرست‌شدهٔ $\mathbb{Q} = \{r_1, r_2, \dots\}$ را گام‌به‌گام در یک درخت دودویی از بازه‌های بستهٔ کاهشی کنار می‌گذاریم. هر شاخه بنا بر قضیهٔ اشتراک کانتور ناتهی می‌ماند، از همهٔ $r_n$ها می‌گذرد و با دوشاخه‌شدن مداوم نقطهٔ تنها نمی‌سازد.
:::

:::::proof[ساخت استقرایی درخت دودویی و اثبات ویژگی‌ها]{#proof-ex-18}

::::step[گام ۱: شمارش Q و ساخت درخت بازه‌های تودرتو]{#step-1 cites="countable-union-and-countability-of-q"}
چون $\mathbb{Q}$ شمارا است ([[countable-union-and-countability-of-q|قضیهٔ ۲.۱۳]])، شمارشی چون $\mathbb{Q} = \{r_1, r_2, r_3, \dots\}$ را ثابت بگیرید.

به‌طور استقرایی برای همهٔ رشته‌های دودویی متناهی $s \in \{0, 1\}^n$ ($n = 0, 1, 2, \dots$) بازه‌های بستهٔ کران‌داری چون $I_s \subseteq [0, 1]$ می‌سازیم به‌طوری که برای هر $n \ge 1$ و هر $s \in \{0, 1\}^{n-1}$:

1. دو بازهٔ $I_{s0}$ و $I_{s1}$ بازه‌های بستهٔ کران‌دارِ ناتهی و مجزای مشمول در $I_s \setminus \{r_n\}$ باشند، و
2. $\operatorname{length}(I_{s0}) = \operatorname{length}(I_{s1}) < 3^{-n}$ برقرار باشد.

* **مرحلهٔ پایه ($n = 0$):** قرار دهید $\{0, 1\}^0 = \{\emptyset\}$ و $I_\emptyset = [0, 1]$ (با طول $1$).
* **گام استقرا ($n \ge 1$):** فرض کنید $I_s = [a, b]$ با طول $L = b - a > 0$ برای رشته‌ای چون $s \in \{0, 1\}^{n-1}$ تعریف شده باشد. بازهٔ بستهٔ کمکی $[a', b'] \subseteq [a, b] \setminus \{r_n\}$ را بدین صورت برگزینید:
  1. اگر $r_n \notin (a, b)$ باشد، قرار دهید $a' = a + \frac{L}{10}$ و $b' = b - \frac{L}{10}$. آنگاه $[a', b'] \subseteq (a, b) \subseteq [a, b] \setminus \{r_n\}$ و $b' - a' = \frac{4L}{5} \ge \frac{3L}{10}$.
  2. اگر $r_n \in (a, b)$ و $r_n - a \ge \frac{L}{2}$ باشد، قرار دهید $a' = a + \frac{L}{10}$ و $b' = a + \frac{4L}{10}$. چون $b' < a + \frac{L}{2} \le r_n$ است، داریم $[a', b'] \subseteq (a, r_n) \subseteq [a, b] \setminus \{r_n\}$ و $b' - a' = \frac{3L}{10}$.
  3. اگر $r_n \in (a, b)$ و $r_n - a < \frac{L}{2}$ (و پس $b - r_n > \frac{L}{2}$) باشد، قرار دهید $a' = b - \frac{4L}{10}$ و $b' = b - \frac{L}{10}$. چون $a' > b - \frac{L}{2} > r_n$ است، داریم $[a', b'] \subseteq (r_n, b) \subseteq [a, b] \setminus \{r_n\}$ و $b' - a' = \frac{3L}{10}$.

در هر سه حالت، $b' - a' \ge \frac{3L}{10} > 0$ و $r_n \notin [a', b']$. اکنون قرار دهید:

$$
\delta = \min\left(\frac{L}{10},\; \frac{1}{2 \cdot 3^n}\right) > 0,
\qquad
I_{s0} = [a', a' + \delta],
\qquad
I_{s1} = [b' - \delta, b'].
$$

از آنجا که $a' + \delta \le a' + \frac{L}{10} < a' + \frac{2L}{10} \le b' - \frac{L}{10} \le b' - \delta$ است، بازه‌های $I_{s0}$ و $I_{s1}$ مجزا، ناتهی، بسته، کران‌دار و مشمول در $[a', b'] \subseteq I_s \setminus \{r_n\}$ هستند و طول هر یک $\delta \le \frac{1}{2 \cdot 3^n} < 3^{-n}$ است.
::::

::::step[گام ۲: تعریف P و اثبات ناتهی و بسته بودن آن]{#step-2 uses="step-1" cites="cantor-intersection-theorem-compact,theorem-heine-borel,open-closed-duality-and-arbitrary-unions"}
برای هر $n \ge 0$ تعریف کنید:

$$
F_n = \bigcup_{s \in \{0, 1\}^n} I_s, \qquad P = \bigcap_{n=0}^\infty F_n.
$$

هر $F_n$ اجتماع متناهی $2^n$ بازهٔ بسته و کران‌دارِ ناتهی در $[0, 1]$ است. پس هر $F_n$ ناتهی، کران‌دار و بسته است (قضیهٔ ۲.۲۴) و در نتیجه بنا بر قضیهٔ هاینه–بورل ([[theorem-heine-borel|قضیهٔ ۲.۴۱]]) فشرده است. از آنجا که برای هر $s \in \{0, 1\}^{n-1}$ داریم $I_{s0} \cup I_{s1} \subseteq I_s$، برای همهٔ $n \ge 1$ رابطهٔ $F_{n-1} \supseteq F_n$ برقرار است.

بنا بر نتیجهٔ قضیهٔ ۲.۳۶ ([[cantor-intersection-theorem-compact|نتیجهٔ مجموعه‌های فشردهٔ تودرتو]])، اشتراک $P = \bigcap_{n=0}^\infty F_n$ ناتهی است. افزون بر این، چون هر $F_n$ بسته است، $P$ در $\mathbb{R}^1$ بسته است (قضیهٔ ۲.۲۴(پ)).
::::

::::step[گام ۳: اثبات نبود هیچ عدد گویایی در P]{#step-3 uses="step-1,step-2"}
فرض کنید $r \in \mathbb{Q}$ دلخواه باشد. از آنجا که $\mathbb{Q} = \{r_1, r_2, \dots\}$ است، عدد صحیحی چون $n \ge 1$ وجود دارد به‌طوری که $r = r_n$. بنا بر گام ۱، به ازای هر $s \in \{0, 1\}^{n-1}$ داریم $r_n \notin I_{s0}$ و $r_n \notin I_{s1}$، یعنی $r_n \notin F_n$. از آنجا که $P \subseteq F_n$ است، نتیجه می‌گیریم $r = r_n \notin P$. پس $P \cap \mathbb{Q} = \emptyset$.
::::

::::step[گام ۴: اثبات اینکه هر نقطهٔ P نقطهٔ حدی P است]{#step-4 uses="step-1,step-2" cites="cantor-intersection-theorem-compact,closed-subsets-of-compact-sets,archimedean-property-and-density-of-q"}
فرض کنید $x \in P$ و $\varepsilon > 0$ دلخواه باشد. بنا بر خاصیت ارشمیدسی ([[archimedean-property-and-density-of-q|قضیهٔ ۱.۲۰(الف)]])، عدد صحیح $n \ge 1$ را چنان انتخاب کنید که $3^{-n} < \varepsilon$.

چون $x \in P \subseteq F_{n+1} = \bigcup_{t \in \{0, 1\}^{n+1}} I_t$ است، رشتهٔ دودویی $t \in \{0, 1\}^{n+1}$ وجود دارد که $x \in I_t$. بنویسید $t = si$، که در آن $s \in \{0, 1\}^n$ و $i \in \{0, 1\}$ است، و رشتهٔ هم‌نیای $\tilde{t} = s(1 - i) \in \{0, 1\}^{n+1}$ را در نظر بگیرید که پیشوند $s$ را با $t$ مشترک دارد و در بیت آخر متفاوت است.

دنبالهٔ $K_m = I_{\tilde{t}} \cap F_m$ را برای $m \ge n + 1$ بررسی کنید. بنا به ساخت، $I_{\tilde{t}}$ شامل $2^{m-(n+1)} \ge 1$ بازه از $F_m$ است، پس هر $K_m$ ناتهی است. چون $I_{\tilde{t}}$ بسته و $F_m$ فشرده است، هر $K_m$ فشرده است ([[closed-subsets-of-compact-sets|قضیهٔ ۲.۳۵]]) و $K_m \supseteq K_{m+1}$. بنا بر نتیجهٔ قضیهٔ ۲.۳۶،

$$
I_{\tilde{t}} \cap P = \bigcap_{m=n+1}^\infty K_m \neq \emptyset.
$$

نقطه‌ای چون $y \in I_{\tilde{t}} \cap P$ برگزینید. از آنجا که $x \in I_t$، $y \in I_{\tilde{t}}$ و بنا بر گام ۱ داریم $I_t \cap I_{\tilde{t}} = \emptyset$، پس $y \neq x$. افزون بر این، هر دو بازهٔ $I_t$ و $I_{\tilde{t}}$ در $I_s$ جای دارند که طول آن کمتر از $3^{-n} < \varepsilon$ است (زیرا $n \ge 1$). بنابراین:

$$
|y - x| \le \operatorname{length}(I_s) < 3^{-n} < \varepsilon,
$$

پس $y \in N_\varepsilon(x) \cap P$ و $y \neq x$. در نتیجه هر $x \in P$ نقطهٔ حدی $P$ است. این امر همراه با گام ۲ ($P$ ناتهی و بسته است) نشان می‌دهد $P$ مجموعهٔ کاملی ناتهی است که هیچ عدد گویایی ندارد.
::::

:::::

::::::

:::pitfall[خطاهای رایج و حالت‌های مرزی]
1. **حذف $\mathbb{Q}$ از مجموعهٔ کانتور ($C \setminus \mathbb{Q}$):** یک میان‌بُر وسوسه‌انگیز آن است که مجموعهٔ کانتور $C$ ([[cantor-set-construction-and-properties]]) را برداریم و $\mathbb{Q}$ را از آن کم کنیم. این ایده **شکست می‌خورد** زیرا $C \setminus \mathbb{Q}$ بسته نیست: هر نقطهٔ گویا $q \in C \cap \mathbb{Q}$ (مانند $1/3$) نقطهٔ حدی $C \setminus \mathbb{Q}$ است، زیرا هر همسایگی $q$ مجموعهٔ $C$ را در مجموعه‌ای ناشمارا قطع می‌کند و لذا شامل نقاط گنگِ $C$ است.
2. **مغالطهٔ نادرستِ «شمارا بودن $C - \mathbb{Q}$»:** تلاش برای یافتن انتقال $t \in \mathbb{R}$ به‌طوری که $(C + t) \cap \mathbb{Q} = \emptyset$ مستلزم $t \notin \mathbb{Q} - C$ است. ادعای اینکه $\mathbb{Q} - C$ به علت شمارا بودن $\mathbb{Q}$ شمارا است نادرست است: چون $C$ ناشمارا است، $\mathbb{Q} - C$ نیز ناشمارا (با عدد اصلی پیوستار) است. (نشان دادن اینکه $\mathbb{Q} - C$ هنوز نقاطی از $\mathbb{R}$ را باقی می‌گذارد به نظریهٔ اندازهٔ لبگ نیاز دارد و بیرون از فصل ۲ است، در حالی که ساخت درخت دودویی تنها از ابزارهای فصل ۲ بهره می‌برد.)
3. **باقی ماندن $r_n$ به عنوان نقطهٔ انتهایی $I_{s0}$ یا $I_{s1}$:** در مرحلهٔ $n$، حتماً مطمئن شوید که $[a', b']$ به‌طور اکید از $r_n$ دوری می‌کند. این احتیاط زمانی نیز لازم است که $r_n$ یکی از دو سر $a$ یا $b$ در $I_s$ باشد.
:::

:::remark[نگرش کلان و پیوندها]
بنا بر [[theorem-uncountability-of-perfect-sets|قضیهٔ ۲.۴۳]]، هر مجموعهٔ کاملِ ناتهی در $\mathbb{R}^k$ ناگزیر ناشمارا است؛ پس $P$ به‌طور خودکار شامل ناشمارا بسیار عدد گنگ است. در حقیقت، $P$ فشرده، کاملاً ناهمبند، هیچ‌کجا چگال و از نظر توپولوژیک هم‌ریخت (همئومورف) با مجموعهٔ کانتور استاندارد است.

روش درخت دودویی یک مانع ظاهراً اندازه‌نظری (پرهیز از مجموعهٔ چگال و شمارای $\mathbb{Q}$ بی‌آنکه بسته بودن از دست برود) را به برهانی مقدماتی در سطح فصل ۲ تبدیل می‌کند. این روش تنها از شمارایی $\mathbb{Q}$ و مجموعه‌های فشردهٔ تودرتو بهره می‌برد.
:::
