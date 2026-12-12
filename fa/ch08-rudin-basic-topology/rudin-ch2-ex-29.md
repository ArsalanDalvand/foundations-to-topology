---
uid: MK-ZZXYXH
kind: problem
subtype: university_proof
slug: rudin-ch2-ex-29
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:47d3fc84d323"
translators:
  - "process:ai-translator/2.0"
title_fa: تمرین ۲.۲۹ رودین — ساختار مجموعه‌های باز در R^1 به‌صورت اجتماع شمارا از قطعات مجزا
title_en: Rudin Ex. 2.29 — Open Sets in R^1 as Countable Unions of Disjoint Segments
aliases: []
slogan_fa: اثبات اینکه هر مجموعهٔ باز در R^1 اجتماع خانواده‌ای حداکثر شمارا از قطعات بازِ دو‌به‌دو مجزا است با ساخت بازه‌های بیشینه (a_x, b_x) و شمارش‌پذیری Q
slogan_en: Every open subset of R^1 is the union of an at most countable collection of pairwise disjoint open segments, proved via maximal intervals and density of Q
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
  - rudin-pma-3e#Ex2.29:p45
authors:
  - human:arsalan-dalvand
created: '2026-12-04T15:20:00Z'
updated: '2026-12-04T15:20:00Z'
rel_requires:
  - neighborhoods-limit-points-and-open-closed-sets
  - decimals-and-extended-real-system
  - archimedean-property-and-density-of-q
  - rudin-ch2-ex-22
rel_applies_theorem:
  - archimedean-property-and-density-of-q
  - countable-union-and-countability-of-q
rel_uses_technique:
  - strategy-proving-universal-goals
  - strategy-reexpressing-negations-and-contradiction
tags:
  - مجموعه_باز
  - قطعه
  - خط_حقیقی
  - شمارش‌پذیری
  - همبندی
  - رودین_فصل_۲
---

:::question[تمرین ۲.۲۹ — ساختار مجموعه‌های باز در $\mathbb{R}^1$]{#problem}
ثابت کنید هر مجموعهٔ باز در $\mathbb{R}^1$ اجتماع خانواده‌ای حداکثر شمارا از قطعاتِ از هم جدا (مجزا) است.

*راهنمایی:* از تمرین ۲۲ ([[rudin-ch2-ex-22]]) استفاده کنید.
:::

:::hint[راهنمایی ۱: صورت‌بندی و چیدمان]{#tier-1 tier=1 foldable}
اگر $G = \emptyset$ باشد، خانوادهٔ تهی پاسخ‌گو است. در غیر این صورت، برای هر $x \in G$ به دنبال *بزرگ‌ترین* بازهٔ باز $I_x = (a_x, b_x)$ شامل $x$ و مشمول در $G$ بگردید. با استفاده از دستگاه گسترش‌یافتهٔ اعداد حقیقی $[-\infty, +\infty]$ ([[decimals-and-extended-real-system]])، تعریف کنید:
$$
\begin{aligned}
a_x &= \inf\{a \in \mathbb{R} : a < x \text{ and } (a, x) \subseteq G\}, \\
b_x &= \sup\{b \in \mathbb{R} : b > x \text{ and } (x, b) \subseteq G\}.
\end{aligned}
$$
:::

:::hint[راهنمایی ۲: ایدهٔ کلیدی و ابزارها]{#tier-2 tier=2 foldable}
چهار نکته را بررسی کنید: (۱) $I_x = (a_x, b_x)$ در $x \in I_x \subseteq G$ صدق می‌کند؛ (۲) اگر $a_x \in \mathbb{R}$ باشد آنگاه $a_x \notin G$ و اگر $b_x \in \mathbb{R}$ باشد آنگاه $b_x \notin G$. (۳) اگر $I_x \cap I_y \ne \emptyset$ باشد آنگاه $a_x = a_y$ و $b_x = b_y$، پس $I_x = I_y$. (۴) هر قطعهٔ ناتهی $I_x$ شامل یک عدد گویا است ([[archimedean-property-and-density-of-q]]، [[rudin-ch2-ex-22]]) که نگاشت پوشایی از $\mathbb{Q} \cap G$ بر روی $\{I_x : x \in G\}$ می‌سازد.
:::

:::hint[راهنمایی ۳: اسکلت برهان]{#tier-3 tier=3 foldable}
1. حالت $G = \emptyset$ را کنار بگذارید. برای $G \ne \emptyset$ و $x \in G$، از باز بودن $G$ نشان دهید $A_x = \{a < x : (a, x) \subseteq G\}$ و $B_x = \{b > x : (x, b) \subseteq G\}$ ناتهی هستند، پس $a_x = \inf A_x$ و $b_x = \sup B_x$ خوش‌تعریف‌اند.

2. ثابت کنید $I_x = (a_x, b_x) \subseteq G$ است و با برهان خلف از باز بودن $G$ نشان دهید نقاط انتهایی متناهی $a_x, b_x$ نمی‌توانند در $G$ باشند.

3. ثابت کنید اگر $I_x \cap I_y \ne \emptyset$ باشد، آنگاه $a_x = a_y$ و $b_x = b_y$ (اگر $a_x < a_y$ باشد، $a_y \in I_x \subseteq G$ با $a_y \notin G$ تناقض دارد).

4. نتیجه بگیرید $\mathcal{C} = \{I_x : x \in G\}$ دو‌به‌دو مجزا و $G = \bigcup_{I \in \mathcal{C}} I$ است، و نگاشت پوشای $q \mapsto I_q$ از $\mathbb{Q} \cap G$ به $\mathcal{C}$ شمارایی $\mathcal{C}$ را ثابت می‌کند.
:::

::::::solution[راه‌حل کامل و استوار]{#solution foldable}

:::tip[جرقهٔ کلیدی]
گرداگرد هر $x \in G$، بازهٔ باز درون $G$ را تا جای ممکن به چپ و راست می‌کشیم تا قطعهٔ بیشینهٔ $I_x = (a_x, b_x)$ ساخته شود. چون نقاط انتهایی متناهی نمی‌توانند در $G$ باشند، هر دو قطعهٔ متلاقی یکی می‌شوند و انتخاب یک عدد گویا در هر قطعه شمارایی آن‌ها را ثابت می‌کند.
:::

در سراسر این برهان، نقاط انتهایی گسترش‌یافتهٔ $-\infty \le a < b \le +\infty$ را مجاز می‌دانیم. بدین ترتیب «قطعه» در $\mathbb{R}^1$ افزون بر بازه‌های باز کران‌دار $(a, b)$ ($a, b \in \mathbb{R}$)، نیم‌خط‌های باز $(-\infty, b)$، $(a, +\infty)$ و $(-\infty, +\infty) = \mathbb{R}^1$ را نیز در بر می‌گیرد.

اگر $G = \emptyset$ باشد، آنگاه $G$ اجتماع خانوادهٔ تهی از قطعات است که حداکثر شمارا است. از این پس فرض می‌کنیم $G \subseteq \mathbb{R}^1$ ناتهی و باز باشد.

:::::proof[قطعات باز بیشینه و اندیس‌گذاری با اعداد گویا]{#proof-open-sets-r1}

::::step[گام ۱: تعریف نقاط انتهایی بیشینهٔ $a_x$ و $b_x$]{#step-1 cites="decimals-and-extended-real-system,neighborhoods-limit-points-and-open-closed-sets"}
عضو دلخواهی چون $x \in G$ را ثابت بگیرید. چون $G$ باز است، عددی چون $\delta > 0$ وجود دارد به‌طوری که $(x - \delta, x + \delta) \subseteq G$. به‌ویژه، $(x - \delta, x) \subseteq G$ و $(x, x + \delta) \subseteq G$؛ پس مجموعه‌های زیر ناتهی هستند (به ترتیب شامل $x - \delta$ و $x + \delta$اند):
$$
\begin{aligned}
A_x &= \{a \in \mathbb{R} : a < x \text{ and } (a, x) \subseteq G\}, \\
B_x &= \{b \in \mathbb{R} : b > x \text{ and } (x, b) \subseteq G\}
\end{aligned}.
$$
در دستگاه گسترش‌یافتهٔ اعداد حقیقی $[-\infty, +\infty]$، تعریف کنید:
$$
a_x = \inf A_x \in [-\infty, x), \qquad b_x = \sup B_x \in (x, +\infty],
$$
و قرار دهید $I_x = (a_x, b_x) = \{t \in \mathbb{R} : a_x < t < b_x\}$. چون $a_x \le x - \delta < x < x + \delta \le b_x$ است، داریم $x \in I_x$.
::::

::::step[گام ۲: اثبات $I_x \subseteq G$ و عضو نبودن نقاط انتهایی در $G$]{#step-2 uses="step-1" cites="strategy-reexpressing-negations-and-contradiction"}
نخست نشان می‌دهیم $I_x \subseteq G$. فرض کنید $t \in (a_x, b_x)$ باشد.
* اگر $t = x$ باشد، بنا بر انتخاب $x$ داریم $t \in G$.
* اگر $a_x < t < x$ باشد، بنا بر تعریف اینفیمم، $t$ کران پایین $A_x$ نیست؛ پس عضوی چون $a \in A_x$ با $a_x \le a < t < x$ هست و از $(a, x) \subseteq G$ نتیجه می‌شود $t \in G$.
* اگر $x < t < b_x$ باشد، $t$ کران بالای $B_x$ نیست؛ پس عضوی چون $b \in B_x$ با $x < t < b \le b_x$ هست و از $(x, b) \subseteq G$ نتیجه می‌شود $t \in G$.

بنابراین برای هر $x \in G$ داریم $x \in I_x \subseteq G$ و در نتیجه:
$$
G = \bigcup_{x \in G} I_x.
$$

:::warrant[بیشینه بودن نقاط انتهایی]{#warrant-endpoints-outside}
اگر $a_x > -\infty$ (یعنی $a_x \in \mathbb{R}$) باشد، آنگاه $a_x \notin G$. به برهان خلف فرض کنید $a_x \in G$ باشد؛ از باز بودن $G$ عددی چون $\varepsilon > 0$ با $(a_x - \varepsilon, a_x + \varepsilon) \subseteq G$ می‌یابیم. نقطه‌ای چون $t$ با $a_x < t < \min(a_x + \varepsilon, x)$ برگزینید. چون $(a_x, x) \subseteq I_x \subseteq G$ است، هر $u \in (a_x - \varepsilon, x)$ یا در $(a_x - \varepsilon, a_x + \varepsilon) \subseteq G$ است یا در $(a_x, x) \subseteq G$. پس $(a_x - \varepsilon, x) \subseteq G$ و $a_x - \varepsilon \in A_x$ است که با $a_x = \inf A_x$ تناقض دارد. به‌طور متقارن، اگر $b_x < +\infty$ باشد، آنگاه $b_x \notin G$.
:::
::::

::::step[گام ۳: مجزا بودن دو‌به‌دوی قطعات متمایز]{#step-3 uses="step-2"}
خانوادهٔ همهٔ قطعات متمایزِ به دست آمده را $\mathcal{C} = \{I_x : x \in G\}$ بنامید. ادعا می‌کنیم برای هر $x, y \in G$، یا $I_x = I_y$ یا $I_x \cap I_y = \emptyset$.

فرض کنید $I_x \cap I_y \ne \emptyset$ باشد و نقطه‌ای چون $z \in I_x \cap I_y$ را برگزینید. آنگاه $a_x < z < b_x$ و $a_y < z < b_y$.
* اگر $a_x < a_y$ باشد، آنگاه $a_y \in \mathbb{R}$ (زیرا $-\infty \le a_x < a_y < z < +\infty$) و $a_x < a_y < z < b_x$ است، پس $a_y \in (a_x, b_x) = I_x \subseteq G$ که با گام ۲ ($a_y \notin G$) در تناقض است. به قرینه، $a_y < a_x$ نیز ناممکن است. پس $a_x = a_y$.
* به‌همین ترتیب، اگر $b_x < b_y$ باشد، آنگاه $b_x \in \mathbb{R}$ و $a_y < z < b_x < b_y$ است، پس $b_x \in (a_y, b_y) = I_y \subseteq G$ که با $b_x \notin G$ در تناقض است. به قرینه $b_y < b_x$ نیز ناممکن است، پس $b_x = b_y$.

در نتیجه $I_x = (a_x, b_x) = (a_y, b_y) = I_y$. پس اعضای $\mathcal{C}$ دو‌به‌دو مجزا هستند و $G = \bigcup_{I \in \mathcal{C}} I$.
::::

::::step[گام ۴: شمارش‌پذیری $\mathcal{C}$ با استفاده از چگالی $\mathbb{Q}$]{#step-4 uses="step-3" cites="rudin-ch2-ex-22,archimedean-property-and-density-of-q,countable-union-and-countability-of-q"}
بنا بر [[rudin-ch2-ex-22]] (یا قضیهٔ ۱.۲۰(ب)، [[archimedean-property-and-density-of-q]])، مجموعهٔ $\mathbb{Q}$ در $\mathbb{R}^1$ شمارا و چگال است. بنابراین هر قطعهٔ بازِ ناتهی $I \in \mathcal{C}$ دست‌کم شامل یک عدد گویای $q \in \mathbb{Q} \cap I \subseteq \mathbb{Q} \cap G$ است.

نگاشت $f : \mathbb{Q} \cap G \to \mathcal{C}$ را با ضابطهٔ $f(q) = I_q$ تعریف کنید. برای هر $I \in \mathcal{C}$، عضوی چون $q \in \mathbb{Q} \cap I$ برگزینید؛ آنگاه $q \in I_q \cap I$، پس بنا بر گام ۳ داریم $I_q = I$ یعنی $f(q) = I$. بنابراین $f$ نگاشتی پوشا بر روی $\mathcal{C}$ است. از آنجا که $\mathbb{Q} \cap G \subseteq \mathbb{Q}$ حداکثر شمارا است، خانوادهٔ $\mathcal{C}$ نیز حداکثر شمارا است.

:::example[وارسی عددی ملموس: $G = (0, \sqrt{2}) \cup (\pi, 5)$]
برای مجموعهٔ باز $G = (0, \sqrt{2}) \cup (\pi, 5) \subseteq \mathbb{R}^1$، گام ۱ به ازای هر $x \in (0, \sqrt{2})$ بازهٔ $I_x = (0, \sqrt{2})$ و به ازای هر $x \in (\pi, 5)$ بازهٔ $I_x = (\pi, 5)$ را می‌سازد. پس $\mathcal{C} = \{(0, \sqrt{2}), (\pi, 5)\}$ شامل دو قطعهٔ بازِ مجزا است. انتخاب شاهدهای گویای $q_1 = 1 \in (0, \sqrt{2})$ و $q_2 = 4 \in (\pi, 5)$ نگاشتی یک‌به‌یک از $\mathcal{C}$ به $\mathbb{Q}$ به دست می‌دهد (به‌طور هم‌ارز، $f(1) = (0, \sqrt{2})$ و $f(4) = (\pi, 5)$).
:::
::::

:::::

::::::

:::pitfall[خطاهای رایج و حالت‌های مرزی]
1. **فرض کردن کران‌دار بودن همهٔ قطعات در این تجزیه:** اگر «قطعه» تنها به $(a, b)$ با $a, b \in \mathbb{R}$ متناهی محدود می‌شد، حکم برای $G = \mathbb{R}^1$، $(0, +\infty)$ و $(-\infty, 0)$ نادرست می‌بود. اگر $\mathbb{R}^1$ اجتماع قطعات کران‌دار مجزا می‌بود و $(a, b)$ یکی از آن‌ها بود، آنگاه $b$ در قطعهٔ دیگری چون $(c, d)$ می‌افتاد. از $c < b < d$ نتیجه می‌شد هر $t \in (\max(a, c), b)$ در $(a, b) \cap (c, d)$ است که تناقض دارد.

2. **انتخاب اعداد گویا بدون بررسی مجزا بودن یا پوشایی:** نگاشتن هر $I \in \mathcal{C}$ به یک عدد گویای $q_I \in I$ دقیقاً *به سبب* دو‌به‌دو مجزا بودن بازه‌ها در $\mathcal{C}$ یک‌به‌یک است. بدون گام ۳، دو بازهٔ متداخل می‌توانستند عدد گویای مشترکی داشته باشند. به‌کارگیری $f : \mathbb{Q} \cap G \to \mathcal{C}$ نیاز به اصل موضوع انتخاب را نیز برطرف می‌کند.

3. **شکست در ابعاد بالاتر $\mathbb{R}^k$ ($k \ge 2$):** یک قرص باز در $\mathbb{R}^2$ را نمی‌توان به‌صورت اجتماع شمارایی از مستطیل‌ها یا گوی‌های بازِ مجزا نوشت، زیرا مجموعه‌های بازِ همبند در $\mathbb{R}^2$ تجزیه نمی‌شوند. این بازنمایی یک‌بعدی بر قضیهٔ ۲.۴۷ ([[theorem-connected-subsets-of-r]]) استوار است که مؤلفه‌های همبندی در $\mathbb{R}^1$ بازه‌های بازند.
:::

:::remark[نگرش کلان و پیوندها]
قطعات بیشینهٔ $I_x$ که در بالا ساخته شدند، دقیقاً **مؤلفه‌های همبندی** مجموعهٔ باز $G \subseteq \mathbb{R}^1$ هستند. بنا بر [[theorem-connected-subsets-of-r|قضیهٔ ۲.۴۷]] هر قطعه همبند است، و چون $a_x, b_x \notin G$ است، هیچ زیرمجموعهٔ همبندی از $G$ شامل $x$ از $I_x$ فراتر نمی‌رود.

این تجزیهٔ کانونی ستون فقرات نظریهٔ اندازهٔ لبگ روی $\mathbb{R}^1$ است، که در آن اندازهٔ خارجی یک مجموعهٔ باز برابر با مجموع طول بازه‌های مؤلفهٔ مجزای آن تعریف می‌شود.
:::
