---
uid: MK-5QPS2K
kind: concept
subtype: structure
slug: indexed-families-and-general-cartesian-products
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:aca5804bd589"
translators:
  - "process:ai-translator/2.0"
title_fa: خانواده‌های اندیس‌دار و ضرب دکارتی تعمیم‌یافته
title_en: Indexed Families and General Cartesian Products
aliases: []
slogan_fa: تعمیم ضرب دکارتی به خانواده‌های دلخواه از مجموعه‌ها با توابع انتخاب
slogan_en: Generalizing Cartesian products to arbitrary indexed families via choice functions
msc_primary: '03E20'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: understand
bloom_knowledge: conceptual
dok: 2
sources:
  - halmos-nst#Sec8
  - halmos-nst#Sec9
authors:
  - human:arsalan-dalvand
created: '2026-12-03T21:28:44Z'
updated: '2026-12-03T21:28:44Z'
rel_requires:
  - functions-domain-range-and-restriction
  - indexed-families-of-sets
  - kuratowski-ordered-pair-and-cartesian-product
  - axiom-of-unions-and-arbitrary-intersections
tags:
  - indexed-families
  - cartesian-product
  - function-space
  - projections
---

:::abstract[انگیزه و تصویر ذهنی]
هنگامی که برد یک تابع از ضابطهٔ انتساب آن مهم‌تر است، نظریهٔ مجموعه‌ها نمادگذاری را تغییر می‌دهد و آن تابع را یک **خانوادهٔ اندیس‌دار** (indexed family) به صورت $\{x_i\}_{i \in I}$ می‌نامد. نگریستن به خانواده‌ها در قالب تابع، اجتماع‌ها و اشتراک‌های دلخواه را یکپارچه می‌کند، قوانین توزیع‌پذیری و دمورگان تعمیم‌یافته را روشن می‌سازد و ضرب دکارتی دوتایی $X \times Y$ را به **ضرب دکارتی تعمیم‌یافته** (general Cartesian product) $\prod_{i \in I} X_i$ بسط می‌دهد (هالموس، بخش ۹).
:::

---

## ۱. تعریف صوری

به پیروی از [[functions-domain-range-and-restriction|توابع، دامنه، برد و تحدید]] و [[indexed-families-of-sets|خانواده‌های اندیس‌دار مجموعه‌ها]]، هالموس در بخش ۹ خانوادهٔ اندیس‌دار را مستقیماً به‌عنوان تابعی تعریف می‌کند که دامنه‌اش نقش مجموعهٔ برچسب‌ها را دارد.

:::definition[خانوادهٔ اندیس‌دار، اجتماع، اشتراک و ضرب دکارتی تعمیم‌یافته]{#definition}
فرض کنید $I$ و $X$ دو مجموعه باشند. یک :cloze[خانواده]{hint="تابعی که از دریچهٔ برد خود نگریسته می‌شود"} در $X$ با اندیس‌گذاری بر $I$، تابعی مانند $x: I \to X$ است. هر $i \in I$ یک **اندیس** (index)، $I$ **مجموعهٔ اندیس‌ها** (index set)، مقدار $x_i = x(i)$ یک **جمله** (term) و برد تابع $x$ یک **مجموعهٔ اندیس‌دار** (indexed set) است که با $\{x_i\}_{i \in I}$ یا $\{x_i\}$ نمایش داده می‌شود.

1. **خانوادهٔ زیرمجموعه‌ها، اجتماع و اشتراک:** خانوادهٔ $\{A_i\}_{i \in I}$ از زیرمجموعه‌های $X$ تابعی به صورت $A: I \to \mathcal{P}(X)$ است. **اجتماع** (union) و (برای $I \neq \emptyset$) **اشتراک** (intersection) آن برابر با اجتماع و اشتراک برد این تابع است:
   $$
   \begin{aligned}
   \bigcup_{i \in I} A_i &= \{x \in X \mid \exists i \in I\,(x \in A_i)\}, \\
   \bigcap_{i \in I} A_i &= \{x \in X \mid \forall i \in I\,(x \in A_i)\}\quad (I \neq \emptyset).
   \end{aligned}
   $$
2. **ضرب دکارتی تعمیم‌یافته:** برای خانوادهٔ مجموعه‌های $\{X_i\}_{i \in I}$، **حاصل‌ضرب دکارتی** (Cartesian product) $\prod_{i \in I} X_i$ مجموعهٔ تمام خانواده‌های $\{x_i\}_{i \in I}$ (یعنی توابع $x: I \to \bigcup_{i \in I} X_i$) است به‌طوری‌که برای هر $i \in I$ داشته باشیم $x_i \in X_i$:
   $$
   \begin{aligned}
   \prod_{i \in I} X_i = \Bigl\{&x: I \to \bigcup_{i \in I} X_i \\
   &\;\Bigm|\; \forall i \in I\,(x(i) \in X_i)\Bigr\}.
   \end{aligned}
   $$
:::

هر گردایهٔ $\mathcal{C}$ از مجموعه‌ها برد یک خانواده است: کافی است $I = \mathcal{C}$ را بگیریم و تابع همانی بر $\mathcal{C}$ را به‌عنوان خانواده در نظر بگیریم. بنابراین کار با خانواده‌های اندیس‌دار هیچ‌گونه کاهش کلیتی نسبت به گردایه‌های دلخواه ایجاد نمی‌کند (هالموس، بخش ۹).

::::tabs
:::tab[حالت‌های خاص و فضای توابع]
* **عامل‌های ثابت ($X_i = X$):** هرگاه همهٔ $X_i$ها با یک مجموعهٔ واحد $X$ برابر باشند، حاصل‌ضرب $\prod_{i \in I} X_i$ همان **فضای توابع** (function space) $X^I$، یعنی مجموعهٔ همهٔ توابع از $I$ به $X$ است (هم‌خوان با $Y^X \subseteq \mathcal{P}(X \times Y)$ در بخش ۸ هالموس).
* **جفت‌ها و تک‌عضوی‌ها:** برای جفت نامرتب $I = \{a, b\}$ ($a \neq b$)، نگاشت $z \mapsto (z_a, z_b)$ یک تناظر یک‌به‌یک میان $\prod_{i \in I} X_i$ و $X_a \times X_b$ برقرار می‌کند ([[kuratowski-ordered-pair-and-cartesian-product|زوج مرتب کوراتوفسکی و ضرب دکارتی]]). برای $I = \{a\}$، حاصل‌ضرب $\prod_{i \in I} X_i$ با $X_a$ یکی انگاشته می‌شود.
* **چندتایی‌های مرتب:** سه‌تایی‌های مرتب، چهارتایی‌های مرتب و مانند آن‌ها به‌عنوان خانواده‌هایی تعریف می‌شوند که مجموعهٔ اندیس‌هایشان سه‌تایی نامرتب، چهارتایی نامرتب و جز آن است.
:::

:::tab[تصویرها و مختصات]
فرض کنید $X = \prod_{i \in I} X_i$ و $J \subseteq I$ باشد. تحدید هر تابع $x \in X$ به $J$، **نگاشت تصویر** (projection) $f_J: X \to \prod_{i \in J} X_i$ را با ضابطهٔ $(f_J(x))_i = x_i$ برای هر $i \in J$ تعریف می‌کند.

هنگامی که $J = \{j\}$ تک‌عضوی باشد، می‌نویسیم $f_j: X \to X_j$ و مقدار $f_j(x) = x_j$ را **تصویر $x$ بر $X_j$** یا **مختصهٔ $j$-ام** (coordinate) عضو $x$ می‌نامیم. تابعی را که دامنه‌اش $\prod_{i \in I} X_i$ باشد تابع **چندمتغیره** (و بر $X_a \times X_b$، تابع **دومتغیره**) می‌گویند.
:::
::::

---

## ۲. قوانین جبری خانواده‌های اندیس‌دار (هالموس، بخش ۹)

قوانین دوتایی در [[set-algebra-laws|قوانین جبر مجموعه‌ها]] و [[complements-de-morgan-and-axiom-of-powers|متمم‌ها، قوانین دمورگان و اصل موضوع توان]] مستقیماً به خانواده‌های اندیس‌دار دلخواه تعمیم می‌یابند:

1. **قانون شرکت‌پذیری تعمیم‌یافته برای اجتماع:** اگر $\{I_j\}_{j \in J}$ خانواده‌ای از مجموعه‌های اندیس، $K = \bigcup_{j \in J} I_j$ و $\{A_k\}_{k \in K}$ خانواده‌ای از مجموعه‌ها باشد، آنگاه:
   $$
   \bigcup_{k \in K} A_k = \bigcup_{j \in J}\left(\bigcup_{i \in I_j} A_i\right).
   $$
2. **قوانین توزیع‌پذیری تعمیم‌یافته:** اگر $\{A_i\}_{i \in I}$ خانواده‌ای از زیرمجموعه‌های $X$ و $B \subseteq X$ باشد، آنگاه:
   $$
   \begin{aligned}
   B \cap \bigcup_{i \in I} A_i &= \bigcup_{i \in I}(B \cap A_i), \\
   B \cup \bigcap_{i \in I} A_i &= \bigcap_{i \in I}(B \cup A_i)\quad (I \neq \emptyset).
   \end{aligned}
   $$
3. **قوانین دمورگان برای خانواده‌ها:** درون مجموعهٔ مرجع $X$، متمم‌گیری اجتماع خانواده‌ها را به اشتراک و اشتراک را به اجتماع تبدیل می‌کند ([[complements-de-morgan-and-axiom-of-powers|متمم‌ها، قوانین دمورگان و اصل موضوع توان]]). هالموس یادآور می‌شود که از همین راه می‌توان قوانین شرکت‌پذیری و جابه‌جایی تعمیم‌یافتهٔ اشتراک را نیز از قوانین متناظر اجتماع نتیجه گرفت:
   $$
   \begin{aligned}
   X \setminus \bigcup_{i \in I} A_i &= \bigcap_{i \in I} (X \setminus A_i), \\
   X \setminus \bigcap_{i \in I} A_i &= \bigcup_{i \in I} (X \setminus A_i)\quad (I \neq \emptyset).
   \end{aligned}
   $$

---

## ۳. آزمون محک سریع

1. **بررسی تابع بودن:** آیا خانوادهٔ $\{x_i\}_{i \in I}$ به‌عنوان تابعی که به هر $i \in I$ دقیقاً یک مقدار $x_i$ نسبت می‌دهد خوش‌تعریف است؟
2. **ناتهی بودن در اشتراک‌ها:** پیش از نوشتن $\bigcap_{i \in I} A_i$، آیا از $I \neq \emptyset$ اطمینان یافته‌اید؟ (اجتماع تهی برابر $\emptyset$ است، اما اشتراک تهی تعریف‌نشده است؛ بنگرید به [[pitfall-unrestricted-comprehension-and-empty-intersection|دام ادراک نامحدود و اشتراک تهی]].)
3. **عضویت مختصه‌ای:** آیا عضو پیشنهادی $x \in \prod_{i \in I} X_i$ برای *همهٔ* $i \in I$ در شرط $x(i) \in X_i$ صدق می‌کند؟

---

## ۴. مثال‌ها، غیرمثال‌ها و مقایسه

* **مثال کانونی (اجتماع دوتایی با $I = 2$):** با قرارداد هالموس $2 = \{0, 1\} = \{\emptyset, \{\emptyset\}\}$ (بخش ۸)، خانوادهٔ $\{A_i\}_{i \in 2}$ دارای برد $\{A_0, A_1\}$ و اجتماع $\bigcup_{i \in 2} A_i = A_0 \cup A_1$ است.
* **مثال کانونی (فضای توابع $2^X$):** اگر برای هر $x \in X$ قرار دهیم $X_x = 2 = \{0, 1\}$، حاصل‌ضرب $\prod_{x \in X} 2 = 2^X$ همان مجموعهٔ تمام توابع مشخصهٔ $\chi_A: X \to 2$ خواهد بود (هالموس، بخش ۸).
* **غیرمثال (نقض قید مختصه‌ای):** فرض کنید $I = \{0, 1\}$، $X_0 = \{a\}$ و $X_1 = \{b\}$ باشد. تابع ثابت $x(0) = a$ و $x(1) = a$ عضوی از $(X_0 \cup X_1)^I$ است، اما عضو $\prod_{i \in I} X_i$ **نیست**؛ زیرا $x(1) = a \notin X_1$.

:::question[چالش ساخت مثال توسط یادگیرنده]
خانواده‌ای مانند $\{X_i\}_{i \in I}$ با مجموعهٔ اندیس‌های $I = \{0, 1, 2\}$ بسازید به‌طوری‌که همهٔ $X_i$ها ناتهی باشند؛ سپس یک تابع صریح $x \in \prod_{i \in I} X_i$ را همراه با تصویر جزئی آن $f_{\{0, 2\}}(x)$ بنویسید.
:::

| معیار | ضرب دکارتی دوتایی $X \times Y$ | ضرب دکارتی تعمیم‌یافته $\prod_{i \in I} X_i$ |
| :--- | :--- | :--- |
| اعضا | زوج‌های مرتب کوراتوفسکی $(x, y)$ | توابع $x: I \to \bigcup_{i \in I} X_i$ با شرط $x(i) \in X_i$ |
| تعداد عامل‌ها | دقیقاً دو عامل ($X$ و $Y$) | هر مجموعهٔ اندیس دلخواه $I$ (متناهی یا نامتناهی) |
| استخراج مختصات | تصویر اول و تصویر دوم | نگاشت‌های تصویر $f_j(x) = x_j$ و تصویرهای جزئی $f_J$ |
