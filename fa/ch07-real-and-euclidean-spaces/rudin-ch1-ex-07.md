---
uid: MK-DSKQ77
kind: problem
subtype: university_proof
slug: rudin-ch1-ex-07
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:4a0144938c76"
translators:
  - "process:ai-translator/2.0"
title_fa: 'تمرین ۱.۷ رودین — وجود و یکتایی لگاریتم در مبنای b > 1'
title_en: 'Rudin Exercise 1.7 — Existence and Uniqueness of Logarithms'
aliases:
  - تمرین ۷ فصل ۱ رودین
slogan_fa: 'اثبات وجود و یکتایی x حقیقی برای معادلهٔ b^x = y با سوپریمم، نامساوی برنولی و خاصیت ارشمیدسی'
slogan_en: 'Proving existence and uniqueness of log_b(y) for b > 1 and y > 0 via Bernoulli bounds and suprema.'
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
  - 'rudin-pma-3e#Ch1.Ex7:p22'
authors:
  - 'human:arsalan-dalvand'
created: '2026-12-04T12:00:00Z'
updated: '2026-12-04T12:00:00Z'
rel_requires:
  - rudin-ch1-ex-06
  - archimedean-property-and-density-of-q
  - real-field-existence-theorem
  - principle-of-mathematical-induction
rel_applies_theorem:
  - archimedean-property-and-density-of-q
  - real-field-existence-theorem
tags:
  - لگاریتم
  - توان_حقیقی
  - سوپریمم
  - خاصیت_ارشمیدسی
  - وجود_و_یکتایی
  - رودین
---

:::question[تمرین ۱.۷ — وجود و یکتایی لگاریتم]{#problem}
اعداد :hyp[$b > 1$]{#H1} و :hyp[$y > 0$]{#H2} را ثابت بگیرید و با تکمیل طرح برهان زیر ثابت کنید :goal[عدد حقیقی یکتایی $x$ وجود دارد که در $b^x = y$ صدق کند]{#G}. (این $x$ را **لگاریتم** $y$ در مبنای $b$ می‌نامند.)

* **(a)** برای هر عدد صحیح مثبت $n$، داریم $b^n - 1 \ge n(b - 1)$.
* **(b)** در نتیجه $b - 1 \ge n(b^{1/n} - 1)$.
* **(c)** اگر $t > 1$ و $n > (b - 1)/(t - 1)$ باشد، آنگاه $b^{1/n} < t$.
* **(d)** اگر $w$ چنان باشد که $b^w < y$، آنگاه برای $n$ به اندازهٔ کافی بزرگ داریم $b^{w + (1/n)} < y$؛ برای دیدن این امر، قسمت (c) را با $t = y \cdot b^{-w}$ به کار ببرید.
* **(e)** اگر $b^w > y$ باشد، آنگاه برای $n$ به اندازهٔ کافی بزرگ داریم $b^{w - (1/n)} > y$.
* **(f)** مجموعهٔ $A$ را شامل همهٔ $w$-هایی بگیرید که $b^w < y$، و نشان دهید $x = \sup A$ در $b^x = y$ صدق می‌کند.
* **(g)** ثابت کنید این $x$ یکتا است.
:::

:::hint[راهنمایی ۱: صورت‌بندی و چیدمان]{#tier-1 tier=1 foldable}
این تمرین تابع $\log_b(y)$ را به‌عنوان وارون تابع نمایی حقیقی $x \mapsto b^x$ از [[rudin-ch1-ex-06|تمرین ۱.۶]] می‌سازد. قسمت‌های (a) تا (c) نشان می‌دهند $b^{1/n} \to 1$ به صورت کمّی؛ قسمت‌های (d) و (e) نشان می‌دهند نه $b^w < y$ و نه $b^w > y$ تحت جابه‌جایی کوچک $w \pm 1/n$ تغییر علامت نمی‌دهند؛ و قسمت‌های (f) و (g) تساوی $b^{\sup A} = y$ و یکتایی را نتیجه می‌گیرند.
:::

:::hint[راهنمایی ۲: ایدهٔ کلیدی و ابزارها]{#tier-2 tier=2 foldable}
* در **(a)**، عبارت $b^n - 1 = (b - 1)(b^{n-1} + \cdots + b + 1)$ را تجزیه کنید و هر توان $b^k \ge 1$ را از پایین کران‌دار کنید.
* در **(f)**، فراموش نکنید پیش از گرفتن $x = \sup A$ با [[real-field-existence-theorem|قضیهٔ وجود میدان حقیقی]]، **یکنوایی اکید** $z \mapsto b^z$ روی $\mathbb{R}$ و همچنین **ناتهی** و **از بالا کران‌دار** بودن $A$ را (با قسمت (a) و [[archimedean-property-and-density-of-q|خاصیت ارشمیدسی]]) ثابت کنید.
:::

:::hint[راهنمایی ۳: اسکلت برهان]{#tier-3 tier=3 foldable}
1. **(a)–(c)** ثابت کنید $b^n - 1 \ge n(b - 1)$، در آن $b^{1/n} > 1$ را به جای $b$ بگذارید تا $b - 1 \ge n(b^{1/n} - 1)$ به دست آید، و با $n > (b - 1)/(t - 1)$ نتیجه بگیرید $b^{1/n} < t$.
2. **(d)–(e)** از $b^{w \pm (1/n)} = b^w b^{\pm 1/n}$ (از [[rudin-ch1-ex-06|تمرین ۱.۶]]) همراه با قسمت (c) برای $t = y \cdot b^{-w} > 1$ در (d) و $t = b^w / y > 1$ در (e) استفاده کنید.
3. **(f)** نشان دهید $u < v \implies b^u < b^v$، ناتهی و از بالا کران‌دار بودن $A$ را بررسی کنید، قرار دهید $x = \sup A$، و حالت‌های $b^x < y$ و $b^x > y$ را با (d) و (e) رد کنید.
4. **(g)** یکتایی را مستقیماً از یکنوایی اکید $z \mapsto b^z$ نتیجه بگیرید.
:::

:::::solution[راه‌حل کامل و استوار]{#solution foldable}

::::proof[برهان هفت‌مرحله‌ای وجود و یکتایی لگاریتم]

:::step[گام ۱: قسمت (a) — کران پایین برای b^n - 1]{uses="H1" cites="ordered-field-and-order-props"}
فرض کنید $n \in \mathbb{N}$ عددی صحیح و مثبت باشد. چون $b > 1$ ($H1$)، داریم $b - 1 > 0$ و برای هر عدد صحیح $k \ge 0$ داریم $b^k \ge 1$ ($b^0 = 1$ و برای $k \ge 1$ به استقرا $b^k > 1$). با به کار بردن اتحاد جبری تلسکوپی
$$
b^n - 1 = (b - 1)\bigl(b^{n-1} + b^{n-2} + \cdots + b + 1\bigr),
$$
در عامل دوم $n$ جمله وجود دارد که هر یک دست‌کم برابر $1$ است، پس مجموع آن‌ها دست‌کم $n$ است. چون $b - 1 > 0$، گزارهٔ ۱.۱۸(b) ([[ordered-field-and-order-props|میدان مرتب]]) نتیجه می‌دهد:
$$
b^n - 1 \ge n(b - 1).
$$
:::

:::step[گام ۲: قسمت (b) — کران بالا برای b^{1/n} - 1]{uses="H1" cites="theorem-existence-of-nth-roots"}
عدد $n \in \mathbb{N}$ را ثابت بگیرید. بنا بر [[theorem-existence-of-nth-roots|قضیهٔ وجود ریشهٔ nام]]، عدد $b^{1/n} > 0$ در $(b^{1/n})^n = b$ صدق می‌کند. توجه کنید که $b^{1/n} > 1$ است: اگر $b^{1/n} \le 1$ می‌بود، آنگاه $(b^{1/n})^n \le 1^n = 1$ که با $b > 1$ ($H1$) در تناقض است. به کار بردن قسمت (a) با $b^{1/n} > 1$ به جای $b$ نتیجه می‌دهد:
$$
b - 1 = (b^{1/n})^n - 1 \ge n(b^{1/n} - 1).
$$
:::

:::step[گام ۳: قسمت (c) — کوچک‌تر شدن b^{1/n} از هر t > 1]{uses="H1"}
فرض کنید $t > 1$ و $n \in \mathbb{N}$ در $n > (b - 1)/(t - 1)$ صدق کند. چون $t - 1 > 0$ و $n > 0$ است، ضرب در $(t - 1)/n > 0$ می‌دهد $(b - 1)/n < t - 1$. تقسیم نامساوی قسمت (b) بر $n > 0$ نتیجه می‌دهد:
$$
b^{1/n} - 1 \le \frac{b - 1}{n} < t - 1.
$$
با افزودن $1$ به دو طرف داریم $b^{1/n} < t$.
:::

:::step[گام ۴: قسمت (d) — جابه‌جایی روبه‌بالا هنگام b^w < y]{uses="H1,H2" cites="rudin-ch1-ex-06,archimedean-property-and-density-of-q"}
فرض کنید $w \in \mathbb{R}$ در $b^w < y$ صدق کند. بنا بر [[rudin-ch1-ex-06|تمرین ۱.۶]]، داریم $b^w > 0$ و $b^w b^{-w} = b^0 = 1$، پس $b^{-w} = 1/b^w > 0$. تعریف کنید:
$$
t = y \cdot b^{-w} = \frac{y}{b^w}.
$$
چون $0 < b^w < y$ است، داریم $t > 1$. بنا بر [[archimedean-property-and-density-of-q|خاصیت ارشمیدسی]]، عددی طبیعی $N \in \mathbb{N}$ وجود دارد که $N > (b - 1)/(t - 1)$. برای هر عدد صحیح $n \ge N$ نیز داریم $n > (b - 1)/(t - 1)$، پس قسمت (c) ایجاب می‌کند $b^{1/n} < t = y \cdot b^{-w}$. ضرب دو طرف در $b^w > 0$ و استفاده از تمرین ۱.۶(d) نتیجه می‌دهد:
$$
b^{w + (1/n)} = b^w b^{1/n} < b^w (y \cdot b^{-w}) = y \cdot 1 = y
$$
برای همهٔ اعداد صحیح $n \ge N$.
:::

:::step[گام ۵: قسمت (e) — جابه‌جایی روبه‌پایین هنگام b^w > y]{uses="H1,H2" cites="rudin-ch1-ex-06,archimedean-property-and-density-of-q"}
فرض کنید $w \in \mathbb{R}$ در $b^w > y$ صدق کند. چون $y > 0$ ($H2$) است، تعریف کنید:
$$
t = \frac{b^w}{y} > 1.
$$
بنا بر [[archimedean-property-and-density-of-q|خاصیت ارشمیدسی]]، عددی $N \in \mathbb{N}$ برگزینید که $N > (b - 1)/(t - 1)$. برای هر عدد صحیح $n \ge N$، قسمت (c) نتیجه می‌دهد $b^{1/n} < t = b^w / y$، پس $y \cdot b^{1/n} < b^w$. ضرب دو طرف در $b^{-1/n} = 1/b^{1/n} > 0$ و استفاده از تمرین ۱.۶(d) می‌دهد:
$$
y < b^w b^{-1/n} = b^{w - (1/n)}
$$
برای همهٔ اعداد صحیح $n \ge N$.
:::

:::step[گام ۶: قسمت (f) — اثبات اینکه x = sup A در b^x = y صدق می‌کند]{uses="H1,H2" cites="real-field-existence-theorem,rudin-ch1-ex-06,archimedean-property-and-density-of-q"}
نخست یکنوایی اکید $z \mapsto b^z$ روی $\mathbb{R}$ را ثابت می‌کنیم: اگر $u, v \in \mathbb{R}$ در $u < v$ صدق کنند، آنگاه $v - u > 0$. بنا بر [[archimedean-property-and-density-of-q|خاصیت ارشمیدسی]]، عددی $n \in \mathbb{N}$ وجود دارد که $1/n < v - u$. چون $1/n \in \mathbb{Q}$ و $1/n \le v - u$ است، داریم $b^{1/n} \in B(v - u)$، پس $b^{v - u} = \sup B(v - u) \ge b^{1/n} > 1$. ضرب در $b^u > 0$ و استفاده از تمرین ۱.۶(d) می‌دهد $b^v = b^u b^{v - u} > b^u$.

اکنون $A = \{w \in \mathbb{R} \mid b^w < y\}$ را در نظر بگیرید. ناتهی و از بالا کران‌دار بودن $A$ را بررسی می‌کنیم:
1. بنا بر قسمت (a)، برای هر $n \in \mathbb{N}$ داریم $b^n \ge 1 + n(b - 1)$. چون $b - 1 > 0$، [[archimedean-property-and-density-of-q|خاصیت ارشمیدسی]] اعداد $n_1, n_2 \in \mathbb{N}$ را به دست می‌دهد به‌گونه‌ای که $n_1(b - 1) > y - 1$ و $n_2(b - 1) > (1/y) - 1$.
2. آنگاه $b^{n_1} \ge 1 + n_1(b - 1) > y$ و $b^{n_2} \ge 1 + n_2(b - 1) > 1/y$. معکوس کردن می‌دهد $b^{-n_2} = 1/b^{n_2} < y$، پس $-n_2 \in A$ و $A$ ناتهی است.
3. برای هر $w \in A$، داریم $b^w < y < b^{n_1}$. بنا بر یکنوایی اکید $z \mapsto b^z$ (اگر $w \ge n_1$ باشد، آنگاه $b^w \ge b^{n_1}$)، نتیجه می‌شود $w < n_1$. پس $n_1$ کران بالای $A$ است.

بنا بر خاصیت کوچک‌ترین کران بالای $\mathbb{R}$ ([[real-field-existence-theorem|قضیهٔ وجود میدان حقیقی]])، مقدار $x = \sup A$ در $\mathbb{R}$ وجود دارد. هر دو نامساوی اکید برای $b^x$ را رد می‌کنیم:
1. فرض کنید $b^x < y$. بنا بر قسمت (d) با $w = x$، عددی $n \in \mathbb{N}$ وجود دارد که $b^{x + (1/n)} < y$، یعنی $x + 1/n \in A$. چون $x + 1/n > x$ است، این با کران بالا بودن $x$ برای $A$ تناقض دارد.
2. فرض کنید $b^x > y$. بنا بر قسمت (e) با $w = x$، عددی $n \in \mathbb{N}$ وجود دارد که $b^{x - (1/n)} > y$. برای هر $w \in A$ داریم $b^w < y < b^{x - (1/n)}$؛ بنا بر یکنوایی اکید $z \mapsto b^z$، این ایجاب می‌کند $w < x - 1/n$. پس $x - 1/n$ کران بالای $A$ و اکیداً کوچک‌تر از $x$ است، که با $x = \sup A$ تناقض دارد.

بنا بر سه‌گانگی در $\mathbb{R}$، نتیجه می‌شود $b^x = y$.
:::

:::step[گام ۷: قسمت (g) — یکتایی x]{uses="H1,H2" proves="G" cites="strategy-existence-and-uniqueness"}
فرض کنید $x_1, x_2 \in \mathbb{R}$ در $b^{x_1} = y$ و $b^{x_2} = y$ صدق کنند. اگر $x_1 < x_2$ باشد، آنگاه یکنوایی اکید $z \mapsto b^z$ که در گام ۶ ثابت شد نتیجه می‌دهد $b^{x_1} < b^{x_2}$، که با $b^{x_1} = b^{x_2} = y$ تناقض دارد. به همین ترتیب، $x_2 < x_1$ نتیجه می‌دهد $b^{x_2} < b^{x_1}$ که باز هم تناقض است. بنا بر سه‌گانگی، $x_1 = x_2$. پس عدد حقیقی یکتای $x$ با $b^x = y$ وجود دارد و ($G$) ثابت می‌شود. $\blacksquare$
:::

::::

:::::

:::pitfall[خطاهای رایج و حالت‌های مرزی]
1. **گرفتن $\sup A$ بدون اثبات ناتهی و از بالا کران‌دار بودن $A$:** هر دو شرط [[real-field-existence-theorem|خاصیت کوچک‌ترین کران بالا]] باید صریحاً بررسی شوند. توجه کنید که فرض $y > 0$ دقیقاً شرطی است که $A \neq \emptyset$ را تضمین می‌کند: اگر $y \le 0$ باشد، برای همهٔ $w \in \mathbb{R}$ داریم $b^w > 0 \ge y$، پس $A = \emptyset$ و هیچ لگاریتمی وجود ندارد.
2. **فرض یکنوایی اکید $b^x$ بدون برهان:** یکنوایی اکید $z \mapsto b^z$ روی همهٔ $\mathbb{R}$ (و نه فقط روی $\mathbb{Q}$) هم برای اثبات کران بالا بودن $n_1$ برای $A$، هم برای نتیجه گرفتن $w < x - 1/n$ از $b^w < b^{x - 1/n}$ در قسمت (f)، و هم برای اثبات یکتایی در قسمت (g) ضروری است.
3. **فراموش کردن $n \ge 1$ یا $t > 1$ در قسمت (c):** اگر $t \le 1$ باشد، عبارت $(b - 1)/(t - 1)$ یا تعریف‌نشده ($t = 1$) یا منفی ($t < 1$) است و $b^{1/n} > 1 \ge t$ برای همهٔ $n \in \mathbb{N}$ برقرار است.
:::

:::remark[نگرش کلان و پیوندها]
ترکیب [[rudin-ch1-ex-06|تمرین ۱.۶]] و این تمرین نشان می‌دهد که برای هر $b > 1$ ثابت، نگاشت $\exp_b(x) = b^x$ یک تناظر دوسویی و اکیداً صعودی از $(\mathbb{R}, +)$ بر $(\mathbb{R}_{>0}, \cdot)$ است که وارون آن $\log_b \colon (0, \infty) \to \mathbb{R}$ نام دارد. از قانون $b^{x_1 + x_2} = b^{x_1} b^{x_2}$ و یکتایی فوراً برمی‌آید که $\log_b(uv) = \log_b(u) + \log_b(v)$ و $\log_b(1) = 0$ — و همهٔ این‌ها پیش از آغاز حسابان، مستقیماً از خاصیت کوچک‌ترین کران بالای $\mathbb{R}$ نتیجه می‌شوند.
:::
