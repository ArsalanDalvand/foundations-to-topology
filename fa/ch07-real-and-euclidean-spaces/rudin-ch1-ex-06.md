---
uid: MK-YRBQ8Y
kind: problem
subtype: university_proof
slug: rudin-ch1-ex-06
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:f733767123e7"
translators:
  - "process:ai-translator/2.0"
title_fa: 'تمرین ۱.۶ رودین — ساخت توان حقیقی b^x و قانون جمع توان‌ها'
title_en: 'Rudin Exercise 1.6 — Real Exponentiation and the Law of Exponents'
aliases:
  - تمرین ۶ فصل ۱ رودین
slogan_fa: 'تعریف خوش‌تعریف توان گویا و حقیقی b^x برای b > 1 با سوپریمم برش‌های گویا و اثبات b^{x+y} = b^x b^y'
slogan_en: 'Well-definedness of rational and real powers b^x (b > 1) via suprema and proof of b^{x+y} = b^x b^y.'
msc_primary: '26A03'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: analyze
bloom_knowledge: procedural
dok: 4
answer_type: proof
sources:
  - 'rudin-pma-3e#Ch1.Ex6:p22'
authors:
  - 'human:arsalan-dalvand'
created: '2026-12-04T12:00:00Z'
updated: '2026-12-04T12:00:00Z'
rel_requires:
  - theorem-existence-of-nth-roots
  - real-field-existence-theorem
  - archimedean-property-and-density-of-q
  - ordered-field-and-order-props
rel_applies_theorem:
  - theorem-existence-of-nth-roots
  - archimedean-property-and-density-of-q
tags:
  - توان_حقیقی
  - ریشه_nام
  - سوپریمم
  - چگالی_اعداد_گویا
  - اعداد_حقیقی
  - رودین
---

:::question[تمرین ۱.۶ — ساخت توان حقیقی و قانون جمع توان‌ها]{#problem}
عددی مانند :hyp[$b > 1$]{#H1} را ثابت بگیرید.

* **(الف)** اگر :hyp[$m, n, p, q$ اعدادی صحیح با $n > 0$، $q > 0$ و $r = m/n = p/q$]{#H2} باشند، ثابت کنید :goal[$(b^m)^{1/n} = (b^p)^{1/q}$]{#G1}. بنابراین تعریف $b^r = (b^m)^{1/n}$ معنادار است.
* **(ب)** ثابت کنید هرگاه :hyp[$r$ و $s$ گویا]{#H3} باشند، :goal[$b^{r+s} = b^r b^s$]{#G2}.
* **(پ)** برای هر عدد حقیقی $x$، مجموعهٔ $B(x)$ را برابر با مجموعهٔ همهٔ اعداد $b^t$ تعریف کنید که در آن $t$ گویا و $t \le x$ است. ثابت کنید هرگاه $r$ گویا باشد، :goal[$b^r = \sup B(r)$]{#G3}. بنابراین تعریف $b^x = \sup B(x)$ برای هر عدد حقیقی $x$ معنادار است.
* **(ت)** ثابت کنید :goal[$b^{x+y} = b^x b^y$ برای همهٔ $x$ و $y$ حقیقی]{#G4}.
:::

:::hint[راهنمایی ۱: صورت‌بندی و چیدمان]{#tier-1 tier=1 foldable}
این تمرین توان $b^x$ را از پایه در چهار مرحله می‌سازد: توان‌های صحیح $\to$ توان‌های گویا با [[theorem-existence-of-nth-roots|قضیهٔ وجود ریشهٔ nام]] $\to$ توان‌های حقیقی با سوپریمم تقریب‌های گویا $\to$ قانون جمعی توان‌ها. در هر گذار، خوش‌تعریف بودن و وجود سوپریمم را بررسی کنید.
:::

:::hint[راهنمایی ۲: ایدهٔ کلیدی و ابزارها]{#tier-2 tier=2 foldable}
* در **(الف)** و **(ب)**، یکتایی ریشه‌های $k$-ام مثبت ([[theorem-existence-of-nth-roots|قضیهٔ وجود ریشهٔ nام]]) اجازه می‌دهد برابری دو عدد مثبت $u = v$ را با اثبات $u^k = v^k$ برای یک $k \in \mathbb{N}$ مناسب ثابت کنید.
* در **(پ)**، هم حالت $t \le r$ (که $b^r \in B(r)$ را می‌دهد) و هم مجموعهٔ اکید $B_<(r) = \{b^t \mid t \in \mathbb{Q},\ t < r\}$ را با نامساوی برنولی $(1 + h)^n \ge 1 + nh$ و [[archimedean-property-and-density-of-q|خاصیت ارشمیدسی]] بررسی کنید.
* در **(ت)**، نامساوی $b^{x+y} \le b^x b^y$ را با چگالی $\mathbb{Q}$ در $\mathbb{R}$ و نامساوی $b^x b^y \le b^{x+y}$ را با سوپریمم گرفتن متغیر به متغیر ثابت کنید.
:::

:::hint[راهنمایی ۳: اسکلت برهان]{#tier-3 tier=3 foldable}
1. **(الف)** قرار دهید $u = (b^m)^{1/n}$ و $v = (b^p)^{1/q}$. از $mq = np$ تساوی $u^{nq} = v^{nq}$ را به دست آورید و از یکتایی ریشهٔ $(nq)$-ام نتیجه بگیرید $u = v$.
2. **(ب)** کسرها را با مخرج مشترک $k \in \mathbb{N}$ به صورت $r = a/k$ و $s = c/k$ بنویسید و $(b^r b^s)^k$ را با $(b^{r+s})^k$ مقایسه کنید؛ سپس یکنوایی $t \mapsto b^t$ روی $\mathbb{Q}$ را استنتاج کنید.
3. **(پ)** نشان دهید $b^r$ کران بالای $B(r)$ و عضو $B(r)$ است، و هر $u < b^r$ از برخی $b^t$ با $t \in \mathbb{Q}$ و $t < r$ کوچک‌تر است. سپس ناتهی و از بالا کران‌دار بودن $B(x)$ را برای هر $x \in \mathbb{R}$ بررسی کنید.
4. **(ت)** با $B_<(x+y)$ و چگالی $\mathbb{Q}$ نامساوی $b^{x+y} \le b^x b^y$، و با $r \le x, s \le y \implies b^r b^s \le b^{x+y}$ نامساوی $b^x b^y \le b^{x+y}$ را ثابت کنید.
:::

:::::solution[راه‌حل کامل و استوار]{#solution foldable}

:::tip[جرقهٔ کلیدی]
توان $b^x$ را پله‌پله بسازید: یکتایی ریشهٔ $k$-ام توان‌های گویا $b^r$ را تثبیت می‌کند و گرفتن $\sup\{b^t \mid t \in \mathbb{Q},\ t \le x\}$ (هم‌مقدار با برش اکید $\sup B_<(x)$) قانون $b^{x+y} = b^x b^y$ را به همهٔ اعداد حقیقی تعمیم می‌دهد.
:::

برای توان‌های صحیح ($k \in \mathbb{Z}$) یادآوری می‌کنیم: $b^0 = 1$، برای $k \in \mathbb{N}$ داریم $b^k = b \cdots b$ ($k$ عامل)، و $b^{-k} = 1/b^k$. چون $b > 1$ است، استقرا روی $k \in \mathbb{N}$ نشان می‌دهد $b^k > 1 > 0$، پس $b^m > 0$ برای همهٔ $m \in \mathbb{Z}$ است، و قوانین توان صحیح $b^{j+k} = b^j b^k$ و $(b^j)^k = b^{jk}$ برای همهٔ $j, k \in \mathbb{Z}$ برقرارند.

::::proof[ساخت چهارمرحله‌ای توان حقیقی]

:::step[گام ۱: قسمت (الف) — خوش‌تعریف بودن توان‌های گویا]{uses="H1,H2" proves="G1" cites="theorem-existence-of-nth-roots"}
چون $b > 1$ ($H1$)، داریم $b^m > 0$ و $b^p > 0$. بنا بر [[theorem-existence-of-nth-roots|قضیهٔ وجود ریشهٔ nام]] (قضیهٔ ۱.۲۱ رودین)، اعداد حقیقی مثبت و یکتای
$$
u = (b^m)^{1/n} > 0, \qquad v = (b^p)^{1/q} > 0
$$
وجود دارند که در $u^n = b^m$ و $v^q = b^p$ صدق می‌کنند.

از $m/n = p/q$ با $n, q > 0$ ($H2$)، با ضرب طرفین و وسطین به دست می‌آید $mq = np$. با قوانین توان صحیح داریم:
$$
\begin{aligned}
u^{nq} &= (u^n)^q = (b^m)^q = b^{mq} \\
       &= b^{np} = (b^p)^n = (v^q)^n = v^{qn} = v^{nq}.
\end{aligned}
$$
چون $u > 0$، $v > 0$ و $nq \in \mathbb{N}$، یکتایی ریشهٔ $(nq)$-ام مثبت نتیجه می‌دهد $u = v$، یعنی $(b^m)^{1/n} = (b^p)^{1/q}$ ($G1$). پس $b^r = (b^m)^{1/n} > 0$ تنها به $r \in \mathbb{Q}$ وابسته و خوش‌تعریف است.
:::

:::step[گام ۲: قسمت (ب) — قانون توان و ترتیب روی Q]{uses="H1,H3" proves="G2" cites="theorem-existence-of-nth-roots,ordered-field-and-order-props"}
فرض کنید $r, s \in \mathbb{Q}$ ($H3$). با نوشتن $r = m/n$ و $s = p/q$ که $m, p \in \mathbb{Z}$ و $n, q \in \mathbb{N}$، قرار دهید $k = nq \in \mathbb{N}$، $a = mq \in \mathbb{Z}$ و $c = np \in \mathbb{Z}$. آنگاه $r = a/k$، $s = c/k$ و $r + s = (a + c)/k$. بنا بر قسمت (الف):
$$
b^r = (b^a)^{1/k} > 0, \qquad b^s = (b^c)^{1/k} > 0, \qquad b^{r+s} = (b^{a+c})^{1/k} > 0.
$$
با جابه‌جایی و شرکت‌پذیری ضرب در $\mathbb{R}$ داریم:
$$
(b^r b^s)^k = (b^r)^k (b^s)^k = b^a b^c = b^{a+c} = (b^{r+s})^k.
$$
چون $b^r b^s > 0$ و $b^{r+s} > 0$، یکتایی ریشهٔ $k$-ام مثبت نتیجه می‌دهد $b^{r+s} = b^r b^s$ ($G2$).

دو پیامد فوری برای اعداد گویا به دست می‌آید:
1. گرفتن $r = 0 = 0/1$ می‌دهد $b^0 = 1$، و $b^r b^{-r} = b^0 = 1$ می‌دهد $b^{-r} = 1/b^r$.
2. اگر $t \in \mathbb{Q}$ و $t > 0$ باشد، بنویسید $t = m/n$ با $m, n \in \mathbb{N}$. چون $b > 1$ است، $(b^t)^n = b^m > 1 = 1^n$؛ یکنوایی اکید $z \mapsto z^n$ نتیجه می‌دهد $b^t > 1$. در نتیجه، اگر $t_1, t_2 \in \mathbb{Q}$ در $t_1 < t_2$ صدق کنند، آنگاه $t_2 - t_1 > 0$، پس $b^{t_2 - t_1} > 1$ و $b^{t_2} = b^{t_1} b^{t_2 - t_1} > b^{t_1}$.
:::

:::step[گام ۳: قسمت (پ) — فرمول سوپریمم برای توان‌های گویا و حقیقی]{uses="H1" proves="G3" cites="archimedean-property-and-density-of-q,real-field-existence-theorem"}
فرض کنید $r \in \mathbb{Q}$ و $B(r) = \{b^t \mid t \in \mathbb{Q},\ t \le r\}$.
1. **کران بالا و عضویت:** برای هر $t \in \mathbb{Q}$ با $t \le r$، یکنوایی روی $\mathbb{Q}$ از گام ۲ نتیجه می‌دهد $b^t \le b^r$. بنابراین $b^r$ کران بالای $B(r)$ است. چون $r \in \mathbb{Q}$ و $r \le r$، داریم $b^r \in B(r)$، پس هر کران بالای $u$ از $B(r)$ باید $u \ge b^r$ باشد. در نتیجه $b^r = \sup B(r)$ ($G3$).
2. **تقریب اکید از پایین برای $r$ (مورد نیاز در قسمت (ت)):** قرار دهید $B_<(x) = \{b^t \mid t \in \mathbb{Q},\ t < x\}$. نشان می‌دهیم برای هر $u < b^r$ عددی $t \in \mathbb{Q}$ با $t < r$ هست که $u < b^t$، پس $\sup B_<(r) = b^r$. اگر $u \le 0$، مقدار $t = r - 1 < r$ در $b^t > 0 \ge u$ صدق می‌کند.

   اگر $0 < u < b^r$ باشد، قرار دهید $c = b^r/u > 1$ و $h = c - 1 > 0$. با استقرا روی $n \in \mathbb{N}$، نامساوی برنولی $(1 + h)^n \ge 1 + nh$ برقرار است. بنا بر [[archimedean-property-and-density-of-q|خاصیت ارشمیدسی]]، $n \in \mathbb{N}$ را چنان برگزینید که $nh > b - 1$. آنگاه $c^n = (1 + h)^n \ge 1 + nh > b = (b^{1/n})^n$، پس $b^{1/n} < c = b^r/u$. ضرب در $u \cdot b^{-1/n} > 0$ می‌دهد $u < b^{r - 1/n}$ با $t = r - 1/n < r$.
3. **وجود $b^x$ برای همهٔ $x \in \mathbb{R}$:** بنا بر [[archimedean-property-and-density-of-q|خاصیت ارشمیدسی]]، اعداد صحیح $m, M \in \mathbb{Z}$ با $m < x < M$ وجود دارند. پس $b^m \in B_<(x) \subseteq B(x)$ و برای هر $t \le x < M$ داریم $b^t < b^M$. بنا بر [[real-field-existence-theorem|قضیهٔ وجود میدان حقیقی]]، مقدار $b^x = \sup B(x)$ در $\mathbb{R}$ وجود دارد و $b^x \ge b^m > 0$ است. برای $x \notin \mathbb{Q}$ داریم $B_<(x) = B(x)$ و برای $r \in \mathbb{Q}$ داریم $\sup B_<(r) = b^r = \sup B(r)$؛ پس $\sup B_<(z) = \sup B(z) = b^z$ برای هر $z \in \mathbb{R}$.
:::

:::step[گام ۴: قسمت (ت) — قانون توان‌ها برای همهٔ x و y حقیقی]{uses="H1" proves="G4" cites="archimedean-property-and-density-of-q"}
فرض کنید $x, y \in \mathbb{R}$. هر دو نامساوی $b^{x+y} \le b^x b^y$ و $b^x b^y \le b^{x+y}$ را ثابت می‌کنیم.

1. **نامساوی نخست ($b^{x+y} \le b^x b^y$):** فرض کنید $t \in \mathbb{Q}$ در $t < x + y$ صدق کند. آنگاه $t - x < y$. بنا بر چگالی $\mathbb{Q}$ در $\mathbb{R}$ ([[archimedean-property-and-density-of-q|قضیهٔ ۱.۲۰(ب) رودین]])، عددی گویا $s \in \mathbb{Q}$ وجود دارد که $t - x < s < y$. با گذاشتن $r = t - s \in \mathbb{Q}$، داریم $r < x$، $s < y$ و $r + s = t$. بنا بر قسمت (ب):
$$
b^t = b^{r+s} = b^r b^s.
$$
چون $0 < b^r \le b^x$ و $0 < b^s \le b^y$ است، ضرب نامساوی‌های مثبت می‌دهد $b^t \le b^x b^y$. پس $b^x b^y$ کران بالای $B_<(x + y)$ است و گام ۳ نتیجه می‌دهد:
$$
b^{x+y} = \sup B_<(x + y) \le b^x b^y.
$$
2. **نامساوی دوم ($b^x b^y \le b^{x+y}$):** فرض کنید $r, s \in \mathbb{Q}$ در $r \le x$ و $s \le y$ صدق کنند. آنگاه $r + s \in \mathbb{Q}$ و $r + s \le x + y$، پس $b^r b^s = b^{r+s} \in B(x + y)$ و بنابراین:
$$
b^r b^s \le b^{x+y}.
$$
عدد $r \in \mathbb{Q}$ با $r \le x$ را ثابت بگیرید. چون $b^r > 0$، تقسیم بر $b^r$ می‌دهد $b^s \le b^{x+y}/b^r$ برای هر $b^s \in B(y)$. پس $b^y = \sup B(y) \le b^{x+y}/b^r$ و در نتیجه $b^r b^y \le b^{x+y}$ برای هر $b^r \in B(x)$.

چون $b^y > 0$، تقسیم بر $b^y$ نشان می‌دهد $b^{x+y}/b^y$ کران بالای $B(x)$ است، پس $b^x = \sup B(x) \le b^{x+y}/b^y$، یعنی:
$$
b^x b^y \le b^{x+y}.
$$
ترکیب دو نامساوی نتیجه می‌دهد $b^{x+y} = b^x b^y$ و ($G4$) ثابت می‌شود. $\blacksquare$
:::

::::

:::example[ردیابی عددی نمونه: محصور کردن توان حقیقی]
بیایید با $b = 2 > 1$ و $x = \sqrt{2} \approx 1.4142$ مراحل تعریف را بیازماییم. چون $(7/5)^2 = 1.96 < 2 < 2.25 = (3/2)^2$ است، دو تقریب گویا برای $\sqrt{2}$ داریم:
$$
\frac{7}{5} < \sqrt{2} < \frac{3}{2}.
$$
بنا بر قسمت (الف) و یکنوایی روی $\mathbb{Q}$، مقدار $2^{7/5} = (2^7)^{1/5} = 128^{1/5} \approx 2.639$ عضو $B(\sqrt{2})$ است، در حالی که $2^{3/2} = 8^{1/2} = 2\sqrt{2} \approx 2.828$ کران بالای $B(\sqrt{2})$ است. بنابراین سوپریمم $2^{\sqrt{2}}$ میان این دو مقدار محصور می‌شود:
$$
2.639 < 2^{7/5} \le 2^{\sqrt{2}} \le 2^{3/2} < 2.829 \qquad (2^{\sqrt{2}} \approx 2.665).
$$
در قسمت (ت) برای $x = \sqrt{2}$ و $y = 2 - \sqrt{2} \approx 0.5858$، هر گویای $t < x + y = 2$ (مانند $t = 19/10$) به صورت $t = 7/5 + 1/2$ با $7/5 < \sqrt{2}$ و $1/2 < 2 - \sqrt{2}$ تجزیه می‌شود و داریم $2^{19/10} = 2^{7/5} \cdot 2^{1/2} \approx 3.732$.
:::

:::::

:::pitfall[خطاهای رایج و حالت‌های مرزی]
1. **حالت مرزی $x + y \in \mathbb{Q}$ در قسمت (ت):** فرض کنید $x = \sqrt{2}$ و $y = 2 - \sqrt{2}$ تا $x + y = 2 \in \mathbb{Q}$ شود. اگر بخواهیم هر $t \le x + y$ را به شکل $t = r + s$ با $r \le x$ و $s \le y$ بنویسیم، مقدار مرزی $t = 2$ تجزیه نمی‌شود. زیرا نامساوی‌های اکید $r < \sqrt{2}$ و $s < 2 - \sqrt{2}$ نتیجه می‌دهند $r + s < 2$. استفاده از $B_<(x + y)$ و اثبات $\sup B_<(r) = b^r$ این شکاف را به‌طور کامل پر می‌کند.
2. **سوپریمم گرفتن از حاصل‌ضرب بدون ثابت کردن یک متغیر:** نوشتن $\sup(B(x) \cdot B(y)) = \sup B(x) \cdot \sup B(y)$ بدون اثبات مجاز نیست. چون هر دو مجموعه از اعداد اکیداً مثبت تشکیل شده‌اند، ثابت نگه داشتن $b^r > 0$ و سوپریمم گرفتن روی $b^s \in B(y)$، و سپس سوپریمم گرفتن روی $b^r \in B(x)$، از نیاز به لم کمکی بی‌نیاز است.
3. **نادیده گرفتن $b > 1$:** اگر $0 < b < 1$ باشد، آنگاه $t_1 < t_2$ نتیجه می‌دهد $b^{t_1} > b^{t_2}$، پس $b^x$ باید با $\inf B(x)$ (یا $(1/b)^{-x}$) تعریف شود و نه $\sup B(x)$.
:::

:::remark[نگرش کلان و پیوندها]
این تمرین تابع نمایی $x \mapsto b^x$ را برای $b > 1$ صرفاً با ابزارهای نظریهٔ ترتیب و خاصیت کوچک‌ترین کران بالا می‌سازد—بسیار پیش از آنکه حد، سری یا انتگرال در آنالیز معرفی شوند. این نتیجه در کنار [[rudin-ch1-ex-07|تمرین ۱.۷]] یک یکریختی گروهیِ حافظ ترتیب $(\mathbb{R}, +) \xrightarrow{\sim} (\mathbb{R}_{>0}, \cdot)$ با ضابطهٔ $x \mapsto b^x$ برقرار می‌کند. توجه کنید که جایگزین کردن $t \le x$ با $t < x$ در تعریف $B(x)$ دقیقاً همان مقدار $b^x$ را برای همهٔ $x \in \mathbb{R}$ می‌دهد، همان‌طور که در گام ۳ ثابت شد.
:::
