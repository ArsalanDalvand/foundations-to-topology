---
uid: MK-5N33RF
kind: problem
subtype: university_proof
slug: rudin-ch2-ex-11
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:e43f77876e18"
translators:
  - "process:ai-translator/2.0"
title_fa: تمرین ۲.۱۱ رودین — بررسی پنج تابع به‌عنوان متریک روی R^1
title_en: "Rudin Ex. 2.11 — Testing Five Candidate Metrics on R^1"
slogan_fa: توابع d_2 و d_5 متریک‌اند، اما d_1، d_3 و d_4 به ترتیب اصول نامساوی مثلثی، مثبت بودن و هر سه اصل متریک را نقض می‌کنند
slogan_en: While d_2 and d_5 are genuine metrics on R^1, d_1 fails the triangle inequality, d_3 fails positivity, and d_4 violates all three metric axioms.
msc_primary: '54E35'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: evaluate
bloom_knowledge: conceptual
dok: 3
sources:
  - rudin-pma-3e#Ch2.Ex11:p44
authors:
  - human:arsalan-dalvand
created: '2026-12-04T15:15:00Z'
updated: '2026-12-04T15:15:00Z'
rel_requires:
  - metric-spaces-and-standard-examples
  - ordered-field-and-order-props
  - theorem-cauchy-schwarz-and-triangle-inequality
rel_uses_technique:
  - strategy-proving-universal-goals
  - strategy-disjunction-and-proof-by-cases
tags:
  - فضای_متری
  - اصول_متریک
  - نامساوی_مثلثی
  - زیرجمع‌پذیری
  - مثال_نقض
  - رودین
---

:::question[تمرین ۲.۱۱ — بررسی پنج کاندیدای متریک روی R^1]{#problem}
برای $x \in \mathbb{R}^1$ و $y \in \mathbb{R}^1$، تعریف کنید:
1. :hyp[$d_1(x, y) = (x - y)^2$]{#H1}،
2. :hyp[$d_2(x, y) = \sqrt{|x - y|}$]{#H2}،
3. :hyp[$d_3(x, y) = |x^2 - y^2|$]{#H3}،
4. :hyp[$d_4(x, y) = |x - 2y|$]{#H4}،
5. :hyp[$d_5(x, y) = \dfrac{|x - y|}{1 + |x - y|}$]{#H5}.

برای هر یک از این توابع تعیین کنید که آیا یک متریک هست یا خیر.
:::

:::hint[راهنمایی ۱: صورت‌بندی و چیدمان]{#tier-1 tier=1 foldable}
هر تابع را با سه اصل موضوع تعریف ۲.۱۵ رودین ([[metric-spaces-and-standard-examples|فضای متری و مثال‌های استاندارد]]) بسنجید: **(a) مثبت بودن** ($d(x, y) > 0$ برای $x \neq y$ و $d(x, x) = 0$)؛ **(b) تقارن** ($d(x, y) = d(y, x)$)؛ و **(c) نامساوی مثلثی** ($d(x, y) \le d(x, z) + d(z, y)$). برای اثبات متریک بودن یک تابع، هر سه اصل را به صورت همگانی ثابت کنید؛ برای رد آن، کافی است یک نقض عددی صریح از یکی از اصول ارائه دهید.
:::

:::hint[راهنمایی ۲: ایدهٔ کلیدی و ابزارها]{#tier-2 tier=2 foldable}
هر گاه کاندیدایی به صورت $f(|x - y|)$ باشد که $f : [0, \infty) \to [0, \infty)$ در $f(0) = 0$ و $f(t) > 0$ برای $t > 0$ صدق کند، مثبت بودن و تقارن خودبه‌خود برقرارند. آنگاه نامساوی مثلثی هر گاه $f$ هم **صعودی** و هم **زیرجمع‌پذیر** ($f(a + b) \le f(a) + f(b)$ برای $a, b \ge 0$) باشد برقرار است — چنان‌که برای $f(t) = \sqrt{t}$ و $f(t) = \frac{t}{1+t}$ رخ می‌دهد — و برای تابع اکیداً محدب $f(t) = t^2$ شکست می‌خورد.
:::

:::hint[راهنمایی ۳: اسکلت برهان]{#tier-3 tier=3 foldable}
1. **$d_1$ (متریک نیست):** سه نقطهٔ $x = 0, z = 1, y = 2$ را در نامساوی مثلثی بیازمایید.
2. **$d_2$ (متریک است):** نامساوی $\sqrt{a + b} \le \sqrt{a} + \sqrt{b}$ را برای $a, b \ge 0$ با به توان دو رساندن ثابت کنید و با $|x - y| \le |x - z| + |z - y|$ ترکیب کنید.
3. **$d_3$ (متریک نیست):** دو نقطهٔ متمایز $x = 1$ و $y = -1$ را در اصل مثبت بودن بیازمایید.
4. **$d_4$ (متریک نیست):** مشاهده کنید که $d_4(1, 1) = 1 \neq 0$ است (و تقارن و نامساوی مثلثی نیز نقض می‌شوند).
5. **$d_5$ (متریک است):** نشان دهید $f(t) = \frac{t}{1+t}$ صعودی است و برای $a, b \ge 0$ در $f(a + b) = \frac{a}{1+a+b} + \frac{b}{1+a+b} \le \frac{a}{1+a} + \frac{b}{1+b}$ صدق می‌کند.
:::

::::::solution[راه‌حل کامل و استوار]{#solution foldable}

:::::proof[بررسی مورد به مورد پنج کاندیدای متریک]

::::step[۱. تابع d_1(x, y) = (x - y)^2 متریک نیست]{uses="H1" cites="metric-spaces-and-standard-examples"}
**نتیجه:** $d_1$ متریک **نیست**.

اگرچه $d_1$ در مثبت بودن و تقارن صدق می‌کند، اما **نامساوی مثلثی** (تعریف ۲.۱۵(c) در [[metric-spaces-and-standard-examples|فضای متری و مثال‌های استاندارد]]) را نقض می‌کند. نقاط $x = 0$، $z = 1$ و $y = 2$ را در نظر بگیرید. آنگاه
$$
d_1(0, 2) = (0 - 2)^2 = 4,
$$
در حالی که
$$
d_1(0, 1) + d_1(1, 2) = (0 - 1)^2 + (1 - 2)^2 = 1 + 1 = 2.
$$
چون $4 > 2$ است، داریم $d_1(0, 2) > d_1(0, 1) + d_1(1, 2)$؛ پس $d_1$ متریک نیست.
::::

::::step[۲. تابع d_2(x, y) = \sqrt{|x - y|} متریک است]{uses="H2" cites="metric-spaces-and-standard-examples,ordered-field-and-order-props,theorem-cauchy-schwarz-and-triangle-inequality"}
**نتیجه:** $d_2$ متریک **است**.

فرض کنید $x, y, z \in \mathbb{R}^1$ دلخواه باشند.
1. **مثبت بودن:** برای همهٔ $x, y \in \mathbb{R}^1$، داریم $|x - y| \ge 0$ و لذا $\sqrt{|x - y|} \ge 0$. اگر $x = y$ باشد، $d_2(x, x) = \sqrt{0} = 0$. اگر $x \neq y$ باشد، $|x - y| > 0$ است، پس $d_2(x, y) = \sqrt{|x - y|} > 0$.
2. **تقارن:** چون $|x - y| = |y - x|$ است، داریم
   $$
   d_2(x, y) = \sqrt{|x - y|} = \sqrt{|y - x|} = d_2(y, x).
   $$
3. **نامساوی مثلثی:** نخست ثابت می‌کنیم که برای همهٔ اعداد حقیقی $a \ge 0$ و $b \ge 0$ داریم $\sqrt{a + b} \le \sqrt{a} + \sqrt{b}$. در حقیقت، چون $\sqrt{ab} \ge 0$ است،
   $$
   (\sqrt{a} + \sqrt{b})^2 = a + 2\sqrt{ab} + b \ge a + b = (\sqrt{a + b})^2.
   $$
   از آنجا که هر دو طرف $\sqrt{a + b}$ و $\sqrt{a} + \sqrt{b}$ نامنفی‌اند و نگاشت $t \mapsto t^2$ روی $[0, \infty)$ اکیداً صعودی است ([[ordered-field-and-order-props|میدان مرتب و ویژگی‌های ترتیب]])، نتیجه می‌شود $\sqrt{a + b} \le \sqrt{a} + \sqrt{b}$.

   اکنون نامساوی مثلثی روی $\mathbb{R}^1$ ([[theorem-cauchy-schwarz-and-triangle-inequality|قضیهٔ کوشی–شوارتز و نامساوی مثلثی]]) را به کار ببرید: $|x - y| \le |x - z| + |z - y|$. چون $t \mapsto \sqrt{t}$ روی $[0, \infty)$ صعودی است،
   $$
   \begin{aligned}
   d_2(x, y) = \sqrt{|x - y|} &\le \sqrt{|x - z| + |z - y|} \\
                              &\le \sqrt{|x - z|} + \sqrt{|z - y|} = d_2(x, z) + d_2(z, y).
   \end{aligned}
   $$

هر سه اصل موضوع برقرارند، پس $d_2$ یک متریک روی $\mathbb{R}^1$ است.
::::

::::step[۳. تابع d_3(x, y) = |x^2 - y^2| متریک نیست]{uses="H3" cites="metric-spaces-and-standard-examples"}
**نتیجه:** $d_3$ متریک **نیست**.

این تابع اصل **مثبت بودن** (تعریف ۲.۱۵(a)) را نقض می‌کند: $x = 1$ و $y = -1$ را برگزینید. آنگاه $x \neq y$ است، در حالی که
$$
d_3(1, -1) = |1^2 - (-1)^2| = |1 - 1| = 0 \not> 0.
$$
بنابراین $d_3$ روی $\mathbb{R}^1$ متریک نیست.
::::

::::step[۴. تابع d_4(x, y) = |x - 2y| متریک نیست]{uses="H4" cites="metric-spaces-and-standard-examples"}
**نتیجه:** $d_4$ متریک **نیست**.

در حقیقت، $d_4$ **هر سه** اصل موضوع متریک را نقض می‌کند (و نقض هر یک به‌تنهایی برای رد متریک بودن بسنده است):
1. **نقض مثبت بودن:** برای $x = y = 1$ داریم $d_4(1, 1) = |1 - 2(1)| = 1 \neq 0$. (همچنین برای دو نقطهٔ متمایز $x = 2$ و $y = 1$ داریم $d_4(2, 1) = |2 - 2(1)| = 0$.)
2. **نقض تقارن:** $d_4(1, 0) = |1 - 0| = 1$، در حالی که $d_4(0, 1) = |0 - 2| = 2 \neq 1$.
3. **نقض نامساوی مثلثی:** قرار دهید $x = 4$، $z = 2$ و $y = 1$. آنگاه
   $$
   d_4(4, 1) = |4 - 2| = 2 > 0 + 0 = |4 - 4| + |2 - 2| = d_4(4, 2) + d_4(2, 1).
   $$

بنابراین $d_4$ متریک نیست.
::::

::::step[۵. تابع d_5(x, y) = |x - y| / (1 + |x - y|) متریک است]{uses="H5" cites="metric-spaces-and-standard-examples,ordered-field-and-order-props,theorem-cauchy-schwarz-and-triangle-inequality"}
**نتیجه:** $d_5$ متریک **است**.

فرض کنید $x, y, z \in \mathbb{R}^1$ دلخواه باشند.
1. **مثبت بودن:** چون $|x - y| \ge 0$ است، داریم $1 + |x - y| \ge 1 > 0$. بنابراین $d_5(x, x) = \frac{0}{1 + 0} = 0$ و هر گاه $x \neq y$ باشد، $|x - y| > 0$ ایجاب می‌کند که $d_5(x, y) = \frac{|x - y|}{1 + |x - y|} > 0$.
2. **تقارن:** چون $|x - y| = |y - x|$ است،
   $$
   d_5(x, y) = \frac{|x - y|}{1 + |x - y|} = \frac{|y - x|}{1 + |y - x|} = d_5(y, x).
   $$
3. **نامساوی مثلثی:** تابع $f : [0, \infty) \to [0, 1)$ را به صورت زیر تعریف کنید:
   $$
   f(t) = \frac{t}{1 + t} = 1 - \frac{1}{1 + t}.
   $$
   * **صعودی بودن:** اگر $0 \le u \le v$ باشد، آنگاه $1 \le 1 + u \le 1 + v$، پس $\frac{1}{1 + v} \le \frac{1}{1 + u}$ و در نتیجه
     $$
     f(u) = 1 - \frac{1}{1 + u} \le 1 - \frac{1}{1 + v} = f(v).
     $$
   * **زیرجمع‌پذیری:** برای هر $a \ge 0$ و $b \ge 0$ داریم $1 + a + b \ge 1 + a > 0$ و $1 + a + b \ge 1 + b > 0$، و بنابراین
     $$
     \begin{aligned}
     f(a + b) &= \frac{a + b}{1 + a + b} = \frac{a}{1 + a + b} + \frac{b}{1 + a + b} \\
              &\le \frac{a}{1 + a} + \frac{b}{1 + b} = f(a) + f(b).
     \end{aligned}
     $$

   اکنون قرار دهید $c = |x - y|$، $a = |x - z|$ و $b = |z - y|$. بنا بر نامساوی مثلثی در $\mathbb{R}^1$، داریم $0 \le c \le a + b$. با ترکیب صعودی بودن و زیرجمع‌پذیری $f$ نتیجه می‌شود:
   $$
   d_5(x, y) = f(c) \le f(a + b) \le f(a) + f(b) = d_5(x, z) + d_5(z, y).
   $$

بنابراین $d_5$ در هر سه اصل موضوع صدق می‌کند و یک متریک روی $\mathbb{R}^1$ است. $\blacksquare$
::::

:::::

::::::

:::pitfall[خطاهای رایج و حالت‌های مرزی]
1. **اشتباه گرفتن $d_1(x, y) = (x - y)^2$ با فاصلهٔ اقلیدسی در $\mathbb{R}^2$:** گرفتن ریشهٔ دوم $\sqrt{(x - y)^2} = |x - y|$ یک متریک است، اما حذف جذر سبب رشد بیش‌ازحدِ $d_1$ می‌شود ($f(t) = t^2$ محدب است نه مقعر) و نامساوی مثلثی را از بین می‌برد.
2. **تصور نقض نامساوی مثلثی در $d_3(x, y) = |x^2 - y^2|$:** در واقع $d_3$ در تقارن و نامساوی مثلثی صدق می‌کند ($|x^2 - y^2| \le |x^2 - z^2| + |z^2 - y^2|$) زیرا حاصل عقب‌کشیدن متریک $\mathbb{R}$ با نگاشت $x \mapsto x^2$ است؛ این تابع *فقط* اصل مثبت بودن را نقض می‌کند زیرا $x \mapsto x^2$ روی $\mathbb{R}^1$ یک‌به‌یک نیست. (روی $[0, \infty)$، $d_3$ متریک *است*.)
3. **لغزش جبری در اثبات $f(a + b) \le f(a) + f(b)$ برای $d_5$:** فرض $a \ge 0$ و $b \ge 0$ را از قلم نیندازید؛ بدون نامنفی بودن، نامساوی $1 + a + b \ge 1 + a$ برقرار نمی‌ماند.
:::

:::remark[نگرش کلان و پیوندها]
متریک $d_5(x, y) = \frac{|x - y|}{1 + |x - y|}$ یکی از پرکاربردترین ساخت‌ها در توپولوژی متری است: جایگزین کردن $|x - y|$ با هر متریک دلخواه $d(p, q)$، یک متریک *کران‌دار* $d'(p, q) = \frac{d(p, q)}{1 + d(p, q)} < 1$ روی همان مجموعهٔ $X$ می‌سازد که دقیقاً همان مجموعه‌های باز متریک $d$ را القا می‌کند. به همین ترتیب، $d_2$ نمونهٔ آغازین *متریک برف‌دانه‌ای* $d(p, q)^\alpha$ ($0 < \alpha \le 1$) است که توپولوژی را حفظ می‌کند اما تمامیت متری یا طول‌پذیری منحنی‌ها را تغییر می‌دهد.
:::
