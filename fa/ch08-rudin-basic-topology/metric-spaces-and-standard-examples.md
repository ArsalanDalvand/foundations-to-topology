---
uid: MK-AS59GX
kind: concept
subtype: structure
slug: metric-spaces-and-standard-examples
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:3e8c8817eea2"
translators:
  - "process:ai-translator/2.0"
title_fa: ۲.۱۵–۲.۱۷ — فضای متری و مثال‌های استاندارد
title_en: 2.15–2.17 — Metric Spaces and Standard Examples
aliases:
  - فضای متری
  - متریک و مثال‌های استاندارد
slogan_fa: تعریف تابع فاصله، اصول نامنفی بودن، تقارن و نامساوی مثلثی همراه با متریک‌های اقلیدسی، گسسته و lp
slogan_en: Definition of metric space axioms with Euclidean, discrete, and lp metric examples
msc_primary: '54E35'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: understand
bloom_knowledge: conceptual
dok: 2
sources:
  - rudin-pma-3e#Sec2.15-2.17:p30-31
authors:
  - human:arsalan-dalvand
created: '2026-12-03T23:03:30Z'
updated: '2026-12-03T23:03:30Z'
rel_requires:
  - rudin-countability-bridge
  - euclidean-space-inner-product-and-norm
  - theorem-cauchy-schwarz-and-triangle-inequality
tags:
  - فضای_متری
  - تابع_فاصله
  - متریک_اقلیدسی
  - حجره
  - مجموعه_محدب
  - رودین
---

:::abstract[انگیزه و تصویر ذهنی]
آنالیز حقیقی به مفهومی یکپارچه از نزدیکی نیاز دارد که بر خط حقیقی $\mathbb{R}$، در $\mathbb{R}^k$، روی زیرمجموعه‌هایی مانند $\mathbb{Q}$ و حتی در فضاهای توابع کارآمد باشد. فضای متری مفهوم فاصله را به سه اصل موضوع — مثبت بودن، تقارن و نامساوی مثلثی — فرو می‌کاهد که برای تعریف گوی‌ها، حدها، مجموعه‌های باز و فشردگی در کلی‌ترین حالت کفایت می‌کنند.
:::

---

## ۱. تعریف‌های صوری (رودین ۲.۱۵–۲.۱۷)

:::definition[فضای متری و تابع فاصله]{#definition}
(رودین ۲.۱۵، ص ۳۰.) مجموعهٔ $X$ را که اعضای آن را **نقطه** (point) می‌نامیم، یک :cloze[فضای متری]{hint="مجموعه‌ای مجهز به تابع فاصله"} (metric space) گوییم هرگاه به هر دو نقطهٔ $p$ و $q$ از $X$ عدد حقیقی $d(p, q)$، موسوم به **فاصله** (distance) از $p$ تا $q$، نسبت داده شود به گونه‌ای که:

1. **(الف) مثبت بودن:** اگر $p \neq q$، آنگاه $d(p, q) > 0$؛ و $d(p, p) = 0$؛
2. **(ب) تقارن:** $d(p, q) = d(q, p)$؛
3. **(پ) نامساوی مثلثی:** برای هر $r \in X$ داریم $d(p, q) \le d(p, r) + d(r, q)$.

هر تابعی با این سه ویژگی را **تابع فاصله** (distance function) یا **متریک** (metric) می‌نامند.
:::

:::definition[قطعه، بازه، حجرهٔ k-بعدی، گوی و مجموعهٔ محدب]{#euclidean-building-blocks}
(رودین ۲.۱۷، ص ۳۱.) در $\mathbb{R}$ و $\mathbb{R}^k$:

* **قطعه** (segment) با نماد $(a, b)$ مجموعهٔ همهٔ اعداد حقیقی $x$ است که $a < x < b$.
* **بازه** (interval) با نماد $[a, b]$ مجموعهٔ همهٔ اعداد حقیقی $x$ است که $a \le x \le b$.
* **بازه‌های نیم‌باز** (half-open intervals) با نمادهای $[a, b)$ و $(a, b]$ به‌ترتیب شامل همهٔ $x \in \mathbb{R}$ با شرط $a \le x < b$ و $a < x \le b$ هستند.
* اگر برای $i = 1, \dots, k$ داشته باشیم $a_i < b_i$، مجموعهٔ همهٔ نقاط $\mathbf{x} = (x_1, \dots, x_k) \in \mathbb{R}^k$ با شرط $a_i \le x_i \le b_i$ ($1 \le i \le k$) را یک **حجرهٔ $k$-بعدی** ($k$-cell؛ که گاهی «$k$-سلول» نیز نامیده می‌شود) می‌نامند (حجرهٔ $1$-بعدی همان بازه و حجرهٔ $2$-بعدی مستطیل است).
* اگر $\mathbf{x} \in \mathbb{R}^k$ و $r > 0$، **گوی باز** (open ball) یا **گوی بسته** (closed ball) به مرکز $\mathbf{x}$ و شعاع $r$ مجموعهٔ همهٔ نقاط $\mathbf{y} \in \mathbb{R}^k$ است که به‌ترتیب $|\mathbf{y} - \mathbf{x}| < r$ یا $|\mathbf{y} - \mathbf{x}| \le r$.
* مجموعهٔ $E \subseteq \mathbb{R}^k$ را **مجموعهٔ محدب** (convex set) گوییم هرگاه برای هر $\mathbf{x} \in E$، هر $\mathbf{y} \in E$ و هر $0 < \lambda < 1$ داشته باشیم:
$$
\lambda \mathbf{x} + (1 - \lambda)\mathbf{y} \in E.
$$
:::

:::remark[تذکر برگمن دربارهٔ نقاط پایانی]{foldable}
*توضیح تکمیلی (برگمن، اصلاحات ص ۳۱):* برای قطعه‌های $(a, b)$ فرض می‌شود $a < b$ تا قطعه ناتهی باشد، در حالی که برای بازه‌های بستهٔ $[a, b]$ پذیرش $a \le b$ بازه‌های تک‌نقطه‌ایِ تباهیدهٔ $[a, a] = \{a\}$ را نیز در بر می‌گیرد.
:::

---

## ۲. مثال‌های استاندارد رودین و تحدب گوی‌ها (رودین ۲.۱۶–۲.۱۷)

1. **فضاهای اقلیدسی $\mathbb{R}^k$ (رودین ۲.۱۶، معادلهٔ ۱۹):** فاصله در $\mathbb{R}^k$ چنین تعریف می‌شود:
$$
d(\mathbf{x}, \mathbf{y}) = |\mathbf{x} - \mathbf{y}| \qquad (\mathbf{x}, \mathbf{y} \in \mathbb{R}^k).
$$
بنا بر [[theorem-cauchy-schwarz-and-triangle-inequality|قضیهٔ کوشی–شوارتز و نامساوی مثلثی]] (رودین ۱.۳۷)، این تابع اصول (الف)–(پ) از تعریف ۲.۱۵ را برآورده می‌کند. به‌ویژه، $\mathbb{R}^1$ خط حقیقی و $\mathbb{R}^2$ صفحهٔ مختلط است.
2. **زیرفضاهای متری (رودین ۲.۱۶):** هر زیرمجموعهٔ $Y$ از یک فضای متری $X$ با همان تابع فاصلهٔ $d$ خود یک **زیرفضای متری** (subspace) است، زیرا اصول (الف)–(پ) در $X$ هنگام تحدید به $p, q, r \in Y$ همچنان برقرارند. بنابراین هر زیرمجموعهٔ $\mathbb{R}^k$ (مانند $\mathbb{Q} \subseteq \mathbb{R}$) یک فضای متری است.
3. **فضاهای توابع (رودین ۲.۱۶):** رودین فضاهای $\mathcal{C}(K)$ و $\mathcal{L}^2(\mu)$ را به‌عنوان مثال‌های بی‌نهایت‌بعدیِ فصل‌های آینده معرفی می‌کند.

:::proof[تحدب گوی‌های باز و بسته در فضای اقلیدسی]{foldable}
(رودین ۲.۱۷، ص ۳۱.) اگر $|\mathbf{y} - \mathbf{x}| < r$، $|\mathbf{z} - \mathbf{x}| < r$ و $0 < \lambda < 1$، آنگاه
$$
\begin{aligned}
|\lambda \mathbf{y} + (1 - \lambda)\mathbf{z} - \mathbf{x}|
&= |\lambda(\mathbf{y} - \mathbf{x}) + (1 - \lambda)(\mathbf{z} - \mathbf{x})| \\
&\le \lambda|\mathbf{y} - \mathbf{x}| + (1 - \lambda)|\mathbf{z} - \mathbf{x}| \\
&< \lambda r + (1 - \lambda)r = r.
\end{aligned}
$$
با جایگزینی $<$ به $\le$ همین برهان برای گوی‌های بسته نیز برقرار است. به‌طور مشابه، حجره‌های $k$-بعدی محدب‌اند.
:::

---

## ۳. مجموعهٔ تکمیلی متریک‌ها (فصل ۲ پیو و مثال‌های همراه استاندارد)

*مثال‌های تکمیلی (فراتر از رودین ۲.۱۶) که تنوع رفتار متریک‌ها را نشان می‌دهند:*

| فضا و متریک | فرمول $d(p, q)$ | ویژگی هندسی |
| :--- | :--- | :--- |
| متریک تاکسی در $\mathbb{R}^k$ | $d_1(\mathbf{x}, \mathbf{y}) = \sum_{i=1}^k \lvert x_i - y_i \rvert$ | گوی واحد در $\mathbb{R}^2$ یک لوزیِ چرخیده است |
| متریک سوپریمم در $\mathbb{R}^k$ | $d_\infty(\mathbf{x}, \mathbf{y}) = \max_{1 \le i \le k} \lvert x_i - y_i \rvert$ | گوی واحد در $\mathbb{R}^2$ یک مربعِ هم‌راستا با محورها است |
| متریک گسسته روی هر مجموعهٔ $X$ | برای $p = q$ برابر $0$ و برای $p \neq q$ برابر $1$ | فاصلهٔ هر دو نقطهٔ متمایز برابر $1$ است |
| زیرفضای گویا $\mathbb{Q} \subseteq \mathbb{R}$ | $d(p, q) = \lvert p - q \rvert$ | فاصلهٔ اقلیدسی را به ارث می‌برد؛ فاقد تام بودن است |
| توابع پیوستهٔ $C([0, 1])$ | $d_\infty(f, g) = \sup_{t \in [0, 1]} \lvert f(t) - g(t) \rvert$ | بیشینهٔ شکاف عمودی میان نمودارها را می‌سنجد |

هندسهٔ متریک‌های $d_1$، $d_2$ و $d_\infty$ را به‌صورت تعاملی در [[lp-unit-balls-visual-lab|آزمایشگاه بصری گوی‌های واحد متریک‌های lp]] کاوش کنید.

---

## ۴. آزمون سریع و مثال‌های نقض

1. آیا $d(p, q) = 0$ **تنها** زمانی رخ می‌دهد که $p = q$ باشد (نه صرفاً $d(p, p) = 0$)?
2. آیا $d(p, q) = d(q, p)$ نسبت به هر دو ورودی متقارن است؟
3. آیا نامساوی مثلثی $d(p, q) \le d(p, r) + d(r, q)$ برای هر نقطهٔ میانی $r$ برقرار است؟

* **مثال نقض (شکست نامساوی مثلثی):** روی $\mathbb{R}$، تابع $D(x, y) = (x - y)^2$ اصول (الف) و (ب) را ارضا می‌کند، اما $D(0, 2) = 4 > 1 + 1 = D(0, 1) + D(1, 2)$.
* **مثال نقض (شکست مثبت بودن):** روی $\mathbb{R}^2$، تابع $D((x_1, x_2), (y_1, y_2)) = |x_1 - y_1|$ اصول (ب) و (پ) را ارضا می‌کند، اما $D((0, 0), (0, 1)) = 0$ برای دو نقطهٔ متمایز.

:::question[مثال‌سازی یادگیرنده]
تابعی مانند $D \colon \mathbb{R} \times \mathbb{R} \to \mathbb{R}$ بسازید که برای همهٔ $x, y, z \in \mathbb{R}$ اصول مثبت بودن (الف) و نامساوی مثلثی (پ) را برآورده کند، اما تقارن (ب) را نقض نماید.
:::

:::tip[تمرین‌های قابل حل تا اینجا]
پس از آشنایی با اصول موضوع فضای متری و متریک‌های استاندارد، تمرین‌های ۱۰ و ۱۱ بلافاصله قابل حل هستند: [[rudin-ch2-ex-10]] و [[rudin-ch2-ex-11]].
:::
