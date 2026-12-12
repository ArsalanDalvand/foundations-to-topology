---
uid: MK-75AT18
kind: problem
subtype: university_proof
slug: rudin-ch2-ex-21
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:a81bab83e980"
translators:
  - "process:ai-translator/2.0"
title_fa: تمرین ۲.۲۱ رودین — مجموعه‌های جداشده، پارهٔ خط و همبندی مجموعه‌های محدب در R^k
title_en: Rudin Ex. 2.21 — Separated Sets, Line Segments, and Connectedness of Convex Sets
aliases: []
slogan_fa: پیش‌تصویر دو مجموعهٔ جداشده در R^k روی یک خط در R^1 جداشده می‌ماند و در نتیجه هر مجموعهٔ محدب در R^k همبند است
slogan_en: Preimages of separated sets along a line segment remain separated in R^1, forcing every convex subset of R^k to be connected
msc_primary: '54D05'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: analyze
bloom_knowledge: conceptual
dok: 3
sources:
  - rudin-pma-3e#Ex2.21:p44-45
authors:
  - human:arsalan-dalvand
created: '2026-12-04T15:20:00Z'
updated: '2026-12-04T15:20:00Z'
rel_requires:
  - separated-sets-and-connectedness
  - theorem-connected-subsets-of-r
  - metric-spaces-and-standard-examples
  - closure-of-a-set-and-supremum-membership
rel_applies_theorem:
  - theorem-connected-subsets-of-r
rel_uses_technique:
  - strategy-reexpressing-negations-and-contradiction
  - strategy-proving-existential-goals
tags:
  - مجموعه‌های_جداشده
  - همبندی
  - مجموعه_محدب
  - فضای_اقلیدسی
  - رودین_فصل_۲
---

:::question[تمرین ۲.۲۱ — مجموعه‌های جداشده روی یک خط و همبندی مجموعه‌های محدب]{#problem}
فرض کنید $A$ و $B$ زیرمجموعه‌های جداشده‌ای از یک فضای $\mathbb{R}^k$ باشند، $\mathbf{a} \in A$ و $\mathbf{b} \in B$، و برای $t \in \mathbb{R}^1$ تعریف کنید:

$$
\mathbf{p}(t) = (1 - t)\mathbf{a} + t\mathbf{b}.
$$

قرار دهید $A_0 = \mathbf{p}^{-1}(A)$ و $B_0 = \mathbf{p}^{-1}(B)$. [بدین ترتیب $t \in A_0$ اگر و تنها اگر $\mathbf{p}(t) \in A$.]

**(الف)** ثابت کنید $A_0$ و $B_0$ زیرمجموعه‌های جداشده‌ای از $\mathbb{R}^1$ هستند.

**(ب)** ثابت کنید $t_0 \in (0, 1)$ای وجود دارد به‌طوری که $\mathbf{p}(t_0) \notin A \cup B$.

**(پ)** ثابت کنید هر زیرمجموعهٔ محدب از $\mathbb{R}^k$ همبند است.
:::

:::hint[راهنمایی ۱: صورت‌بندی و چیدمان]{#tier-1 tier=1 foldable}
ابتدا توجه کنید که $\mathbf{a} \in A$ و $\mathbf{b} \in B$ همراه با جداشده بودن $A$ و $B$ نتیجه می‌دهد $A \cap B = \emptyset$، پس $\mathbf{a} \neq \mathbf{b}$ و $d = |\mathbf{b} - \mathbf{a}| > 0$. افزون بر این، برای هر $s, t \in \mathbb{R}^1$ نگاشت آفین $\mathbf{p}$ فاصله‌ها را در ضریب ثابت $d$ مقیاس می‌کند: $|\mathbf{p}(s) - \mathbf{p}(t)| = |s - t|\,|\mathbf{b} - \mathbf{a}|$.
:::

:::hint[راهنمایی ۲: ایدهٔ کلیدی و ابزارها]{#tier-2 tier=2 foldable}
* برای **(الف)**، مستقیماً از تعریف بستار و نقطهٔ حدی نشان دهید $\mathbf{p}(\overline{A_0}) \subseteq \overline{A}$ و $\mathbf{p}(\overline{B_0}) \subseteq \overline{B}$ (بی‌نیاز از قضایای پیوستگی فصل ۴).

* برای **(ب)**، توجه کنید $0 \in A_0$ و $1 \in B_0$؛ اگر $[0, 1] \subseteq A_0 \cup B_0$ بود، $A_0 \cap [0, 1]$ و $B_0 \cap [0, 1]$ بازهٔ $[0, 1]$ را جدا می‌کردند، که با [[theorem-connected-subsets-of-r|قضیهٔ همبندی زیرمجموعه‌های $\mathbb{R}$]] تناقض دارد.

* برای **(پ)**، از برهان خلف بهره ببرید: اگر مجموعهٔ محدب $E$ به دو مجموعهٔ ناتهی و جداشدهٔ $A$ و $B$ افراز شود، $\mathbf{a} \in A$ و $\mathbf{b} \in B$ برگزینید و **(ب)** را به کار ببرید.
:::

:::hint[راهنمایی ۳: اسکلت برهان]{#tier-3 tier=3 foldable}
1. رابطهٔ $|\mathbf{p}(s) - \mathbf{p}(t)| = d|s - t|$ را با $d = |\mathbf{b} - \mathbf{a}| > 0$ حساب کنید. از آن نتیجه بگیرید $t \in \overline{B_0} \implies \mathbf{p}(t) \in \overline{B}$ (و به طور متقارن برای $A_0, A$) تا $A_0 \cap \overline{B_0} = \emptyset$ و $\overline{A_0} \cap B_0 = \emptyset$ به دست آید.

2. برای **(ب)**، به خلف فرض کنید برای هر $t \in (0, 1)$ داریم $\mathbf{p}(t) \in A \cup B$. آنگاه $[0, 1] = (A_0 \cap [0, 1]) \cup (B_0 \cap [0, 1])$ می‌شود که با همبندی $[0, 1]$ در قضیهٔ ۲.۴۷ رودین تناقض دارد.

3. برای **(پ)**، به خلف فرض کنید مجموعهٔ محدب $E \subseteq \mathbb{R}^k$ برابر با $A \cup B$ است که در آن $A, B$ ناتهی و جداشده‌اند. با انتخاب $\mathbf{a} \in A, \mathbf{b} \in B$، از **(ب)** نقطهٔ $\mathbf{p}(t_0) \in E \setminus (A \cup B)$ به دست می‌آید که تناقض است.
:::

::::::solution[راه‌حل کامل و استوار]{#solution foldable}

:::tip[جرقهٔ کلیدی]
نگاشت آفین $\mathbf{p}(t) = (1 - t)\mathbf{a} + t\mathbf{b}$ فاصله‌ها را در ثابت مثبت $d = |\mathbf{b} - \mathbf{a}|$ مقیاس می‌کند و مجموعه‌های جداشده در $\mathbb{R}^k$ را به مجموعه‌های جداشده در $\mathbb{R}^1$ برمی‌گرداند. چون $[0, 1]$ همبند است، هیچ پارهٔ خطی که $A$ و $B$ را به هم وصل کند نمی‌تواند یکسره درون $A \cup B$ بماند.
:::

:::::proof[برهان کامل قسمت‌های (الف)، (ب) و (پ)]{#proof-ex21}

::::step[گام ۱: مقیاس‌شدن فاصله در امتداد نگاشت خطی]{#step-1 cites="euclidean-space-inner-product-and-norm,separated-sets-and-connectedness"}
چون $A$ و $B$ زیرمجموعه‌های جداشدهٔ $\mathbb{R}^k$ هستند، داریم $A \cap \overline{B} = \emptyset$ و $\overline{A} \cap B = \emptyset$. از آنجا که $A \subseteq \overline{A}$ ([[closure-of-a-set-and-supremum-membership|بستار مجموعه]])، نتیجه می‌شود $A \cap B \subseteq \overline{A} \cap B = \emptyset$، پس $A$ و $B$ مجزا هستند. به‌ویژه از $\mathbf{a} \in A$ و $\mathbf{b} \in B$ نتیجه می‌شود $\mathbf{a} \neq \mathbf{b}$، بنابراین

$$
d = |\mathbf{b} - \mathbf{a}| > 0.
$$

برای هر $s, t \in \mathbb{R}^1$ محاسبه می‌کنیم:

$$
|\mathbf{p}(s) - \mathbf{p}(t)|
= \bigl|((1 - s)\mathbf{a} + s\mathbf{b}) - ((1 - t)\mathbf{a} + t\mathbf{b})\bigr|
= |(s - t)(\mathbf{b} - \mathbf{a})|
= d\,|s - t|.
$$
::::

::::step[گام ۲: اثبات (الف) — جداشده بودن $A_0$ و $B_0$ در $\mathbb{R}^1$]{#step-2 uses="step-1" cites="neighborhoods-limit-points-and-open-closed-sets,closure-of-a-set-and-supremum-membership"}
ابتدا ثابت می‌کنیم اگر $t \in \overline{B_0}$ باشد، آنگاه $\mathbf{p}(t) \in \overline{B}$ (یعنی $\mathbf{p}(\overline{B_0}) \subseteq \overline{B}$). فرض کنید $t \in \overline{B_0} = B_0 \cup B_0'$.

* اگر $t \in B_0$ باشد، بنا بر تعریف $B_0 = \mathbf{p}^{-1}(B)$ داریم $\mathbf{p}(t) \in B \subseteq \overline{B}$.
* اگر $t \in B_0'$ باشد، فرض کنید $r > 0$ دلخواه باشد. از آنجا که $d > 0$ است، شعاع $\delta = r/d$ مثبت خواهد بود. چون $t$ نقطهٔ حدی $B_0$ است، همسایگی $N_\delta(t) = (t - \delta, t + \delta)$ در $\mathbb{R}^1$ شامل نقطه‌ای چون $s \in B_0$ با $s \neq t$ است. پس $0 < |s - t| < \delta$ و بنا بر گام ۱ داریم:

$$
0 < |\mathbf{p}(s) - \mathbf{p}(t)| = d\,|s - t| < d \cdot \frac{r}{d} = r.
$$

از $s \in B_0$ داریم $\mathbf{p}(s) \in B$، و کران پایین اکید $|\mathbf{p}(s) - \mathbf{p}(t)| > 0$ تضمین می‌کند $\mathbf{p}(s) \neq \mathbf{p}(t)$. چون $r > 0$ دلخواه بود، هر همسایگی $N_r(\mathbf{p}(t))$ در $\mathbb{R}^k$ شامل نقطه‌ای از $B$ متمایز از $\mathbf{p}(t)$ است؛ بنابراین $\mathbf{p}(t) \in B' \subseteq \overline{B}$.

بنابراین در هر دو حالت $\mathbf{p}(\overline{B_0}) \subseteq \overline{B}$ برقرار است. حال به برهان خلف فرض می‌کنیم $t \in A_0 \cap \overline{B_0}$. آنگاه $\mathbf{p}(t) \in A$ (چون $t \in A_0$) و $\mathbf{p}(t) \in \overline{B}$ (چون $t \in \overline{B_0}$)، پس $\mathbf{p}(t) \in A \cap \overline{B}$ که با $A \cap \overline{B} = \emptyset$ در تناقض است. بنابراین

$$
A_0 \cap \overline{B_0} = \emptyset.
$$

با جابه‌جا کردن نقش $A$ و $B$ (و $A_0$ و $B_0$)، عین همین استدلال می‌دهد $\mathbf{p}(\overline{A_0}) \subseteq \overline{A}$ و چون $\overline{A} \cap B = \emptyset$ است، نتیجه می‌شود $\overline{A_0} \cap B_0 = \emptyset$. پس $A_0$ و $B_0$ زیرمجموعه‌های جداشدهٔ $\mathbb{R}^1$ هستند.
::::

::::step[گام ۳: اثبات (ب) — وجود نقطه‌ای بیرون از $A \cup B$ روی پارهٔ خط]{#step-3 uses="step-2" cites="theorem-connected-subsets-of-r,separated-sets-and-connectedness"}
توجه کنید $\mathbf{p}(0) = \mathbf{a} \in A$ و $\mathbf{p}(1) = \mathbf{b} \in B$، پس $0 \in A_0$ و $1 \in B_0$.

به برهان خلف فرض می‌کنیم برای هر $t \in (0, 1)$ داشته باشیم $\mathbf{p}(t) \in A \cup B$. همراه با $0 \in A_0$ و $1 \in B_0$، این امر بدین معناست که برای هر $t \in [0, 1]$ داریم $\mathbf{p}(t) \in A \cup B$، یعنی $[0, 1] \subseteq A_0 \cup B_0$. قرار دهید:

$$
A_1 = A_0 \cap [0, 1], \qquad B_1 = B_0 \cap [0, 1].
$$

آنگاه:
1. $0 \in A_1$ و $1 \in B_1$، پس $A_1$ و $B_1$ ناتهی هستند.
2. $[0, 1] = [0, 1] \cap (A_0 \cup B_0) = A_1 \cup B_1$.
3. چون $A_1 \subseteq A_0$ و $B_1 \subseteq B_0$ است، داریم $\overline{A_1} \subseteq \overline{A_0}$ و $\overline{B_1} \subseteq \overline{B_0}$، در نتیجه

$$
\begin{aligned}
A_1 \cap \overline{B_1} &\subseteq A_0 \cap \overline{B_0} = \emptyset, \\
\overline{A_1} \cap B_1 &\subseteq \overline{A_0} \cap B_0 = \emptyset.
\end{aligned}
$$

بدین ترتیب $[0, 1]$ اجتماع دو مجموعهٔ ناتهی و جداشدهٔ $A_1$ و $B_1$ است، یعنی $[0, 1]$ همبند نیست. اما $[0, 1]$ یک بازه است (زیرا اگر $x, y \in [0, 1]$ و $x < z < y$ باشد، آنگاه $0 \le x < z < y \le 1$ و لذا $z \in [0, 1]$)، که بنا بر [[theorem-connected-subsets-of-r|قضیهٔ ۲.۴۷ رودین]] همبند است. این تناقض ثابت می‌کند $t_0 \in (0, 1)$ای وجود دارد به‌طوری که $\mathbf{p}(t_0) \notin A \cup B$.
::::

::::step[گام ۴: اثبات (پ) — هر زیرمجموعهٔ محدب از $\mathbb{R}^k$ همبند است]{#step-4 uses="step-3" cites="metric-spaces-and-standard-examples,separated-sets-and-connectedness"}
فرض کنید $E \subseteq \mathbb{R}^k$ محدب باشد؛ بنا بر [[metric-spaces-and-standard-examples|تعریف ۲.۱۷ رودین]]، هرگاه $\mathbf{a}, \mathbf{b} \in E$ و $0 < t < 1$ باشد، نقطهٔ $(1 - t)\mathbf{a} + t\mathbf{b}$ در $E$ قرار دارد.

به برهان خلف فرض می‌کنیم $E$ همبند نباشد. بنا بر [[separated-sets-and-connectedness|تعریف ۲.۴۵ رودین]]، زیرمجموعه‌های ناتهی و جداشدهٔ $A, B \subseteq \mathbb{R}^k$ وجود دارند به‌طوری که $E = A \cup B$. نقاط $\mathbf{a} \in A$ و $\mathbf{b} \in B$ را انتخاب کنید. چون $A \subseteq E$ و $B \subseteq E$ است، داریم $\mathbf{a}, \mathbf{b} \in E$.

با به کار بردن قسمت (ب) برای مجموعه‌های جداشدهٔ $A, B$ و نقاط $\mathbf{a} \in A, \mathbf{b} \in B$، نقطه‌ای چون $t_0 \in (0, 1)$ می‌یابیم که

$$
\mathbf{p}(t_0) = (1 - t_0)\mathbf{a} + t_0\mathbf{b} \notin A \cup B = E.
$$

از سوی دیگر، از آنجا که $E$ محدب است، $\mathbf{a}, \mathbf{b} \in E$ و $0 < t_0 < 1$، باید داشته باشیم $\mathbf{p}(t_0) \in E$ که تناقض است. بنابراین $E$ همبند است.
::::

:::::

::::::

:::pitfall[خطاهای رایج و حالت‌های مرزی]
1. **استفادهٔ زودهنگام از قضایای پیوستگی:** در فصل ۲ رودین هنوز توابع پیوسته تعریف نشده‌اند (این مبحث در فصل ۴ می‌آید). تکیه بر تساوی $|\mathbf{p}(s) - \mathbf{p}(t)| = |\mathbf{b} - \mathbf{a}|\,|s - t|$ برهان قسمت (الف) را کاملاً در چارچوب توپولوژی متری فصل ۲ نگه می‌دارد.

2. **فراموش کردن $\mathbf{a} \neq \mathbf{b}$ پیش از تقسیم بر $|\mathbf{b} - \mathbf{a}|$:** انتخاب $\delta = r / |\mathbf{b} - \mathbf{a}|$ نیازمند $|\mathbf{b} - \mathbf{a}| > 0$ است. این شرط به دلیل جداشده بودن (و لذا مجزا بودن) $A$ و $B$ برقرار است و مانع از برابری $\mathbf{a} \in A$ و $\mathbf{b} \in B$ می‌شود.

3. **خلط میان بستار $A_1, B_1$ در $[0, 1]$ و در $\mathbb{R}^1$:** چون $[0, 1]$ بسته است، بستارهای $A_1$ و $B_1$ در $\mathbb{R}^1$ درون $[0, 1]$ جای می‌گیرند. افزون بر این، یکنوایی بستار ($A_1 \subseteq A_0 \implies \overline{A_1} \subseteq \overline{A_0}$) جداشدگی را بی‌درنگ از $A_0, B_0$ به $A_1, B_1$ منتقل می‌کند.
:::

:::remark[نگرش کلان و پیوندها]
این تمرین سازوکار متری دقیقی را آشکار می‌سازد که چرا مسیرهمبندی در $\mathbb{R}^k$ به همبندی می‌انجامد. هر پارهٔ خط $\mathbf{p}([0, 1])$ از نظر توپولوژیکی مانند نسخه‌ای از بازهٔ $[0, 1]$ رفتار می‌کند و نمی‌تواند از شکاف میان دو مجموعهٔ جداشدهٔ $A$ و $B$ بپرد.

به‌ویژه، هر گوی باز، گوی بسته، حجرهٔ $k$-بعدی و خود $\mathbb{R}^k$ — که محدب بودنشان در [[metric-spaces-and-standard-examples|فضاهای متری و مثال‌های استاندارد]] ثابت شده است — به‌طور خودکار همبند هستند.
:::
