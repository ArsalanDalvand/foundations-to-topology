---
uid: MK-ZSJZYQ
kind: concept
subtype: structure
slug: dedekind-cuts-construction-of-r
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:9b64614d171f"
translators:
  - "process:ai-translator/2.0"
title_fa: ضمیمهٔ ۱ — ساخت اعداد حقیقی با بریدگی‌های ددکیند
title_en: 1.App — Construction of the Real Numbers via Dedekind Cuts
aliases:
  - بریدگی ددکیند
  - پیوست فصل ۱ رودین
  - ساخت R از روی Q
slogan_fa: ساخت صریح میدان مرتب کامل اعداد حقیقی از روی اعداد گویا در نُه گام به روش ددکیند
slogan_en: Explicit nine-step construction of the complete ordered field R from Q using Dedekind cuts
msc_primary: '26A03'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: analyze
bloom_knowledge: conceptual
dok: 3
verification_tier: L0_schema
sources:
  - rudin-pma-3e#Ch1-Appendix:p17-21
  - bergman-m104-qa#bqa-23,24,25,26:p17-21
  - cummings-real-analysis#AppA.5:p323-324
  - su-real-analysis-lectures#Lec03-04
  - tao-analysis1-2023#Sec5.1-5.3:p82-95
authors:
  - human:arsalan-dalvand
created: '2026-12-04T15:10:00Z'
updated: '2026-12-04T15:10:00Z'
rel_requires:
  - real-field-existence-theorem
  - ordered-set-and-least-upper-bound-property
  - field-axioms-and-arithmetic-props
  - ordered-field-and-order-props
tags:
  - بریدگی_ددکیند
  - اعداد_حقیقی
  - خاصیت_کوچک‌ترین_کران_بالا
  - میدان_مرتب
  - رودین
---

:::abstract[انگیزه و تصویر ذهنی]
قضیهٔ ۱.۱۹ ([[real-field-existence-theorem|قضیهٔ وجود میدان حقیقی]]) بیان می‌کند که میدان مرتب و کامل $\mathbb{R}$ شامل $\mathbb{Q}$ وجود دارد. پیوست فصل ۱ رودین (ص ۱۷ تا ۲۱) به‌جای پذیرفتن $\mathbb{R}$ به‌صورت یک اصل بی‌ساخت، آن را در نُه گام از روی $\mathbb{Q}$ می‌سازد: هر عدد حقیقی یک زیرمجموعهٔ بسته از پایین از $\mathbb{Q}$ بدون بزرگ‌ترین عضو — یعنی یک **بریدگی ددکیند** (Dedekind cut) — است، که سوپریمم را به اجتماع ساده تبدیل می‌کند.
:::

---

## ۱. انگیزه، بریدگی‌ها، ترتیب و خاصیت سوپریمم (گام‌های ۱ تا ۳)

در [[theorem-irrationality-of-sqrt2|قضیهٔ گنگ بودن جذر دو]] دیدیم که $\mathbb{Q}$ چگال است (میان $p$ و $q$ همیشه $(p+q)/2$ هست)، اما همچنان شکاف دارد. به گفتهٔ برگمن (bqa-26)، مجموعهٔ کران‌دار $A \subseteq \mathbb{Q}$ می‌تواند سوپریمم نداشته باشد در حالی که کران‌های بالای آن $B$ اینفیمم ندارند؛ بستن $A$ از پایین شیئی می‌سازد که درست درون همان شکاف می‌نشیند.:sidenote[در سراسر این ساخت، حروف p, q, r, s, t اعداد گویا در Q و حروف یونانی alpha, beta, gamma, delta بریدگی‌ها در R هستند.]

:::definition[بریدگی ددکیند (پیوست رودین، گام ۱)]{#def-dedekind-cut}
یک :cloze[بریدگی]{hint="زیرمجموعه اکید ناتهی و بسته از پایین از Q بدون بزرگ‌ترین عضو"} (یا **بریدگی ددکیند**) زیرمجموعهٔ $\alpha \subseteq \mathbb{Q}$ است که در سه اصل زیر صدق کند:
* **(I)** $\alpha$ تهی نیست و $\alpha \neq \mathbb{Q}$.
* **(II)** اگر $p \in \alpha$، $q \in \mathbb{Q}$ و $q < p$ باشد، آنگاه $q \in \alpha$.
* **(III)** اگر $p \in \alpha$ باشد، آنگاه $p < r$ برای برخی $r \in \alpha$ برقرار است *(یعنی $\alpha$ بزرگ‌ترین عضو ندارد)*.

مجموعهٔ همهٔ بریدگی‌ها را با $\mathbb{R}$ نشان می‌دهیم.
:::

**به زبان ساده:** هر عدد حقیقی $x$ را با نیم‌خط باز چپِ $(-\infty, x) \cap \mathbb{Q}$ شامل همهٔ اعداد گویای اکیداً کوچک‌تر از $x$ یکی بگیرید. بنا بر اصل **(II)**، اگر $p \in \alpha$ و $q \notin \alpha$ باشد، داریم $p < q$؛ و اگر $r \notin \alpha$ با $r < s$ باشد، داریم $s \notin \alpha$.

* **معناشناسی بازی (نبود ماکزیمم در (III) و سوپریمم در گام ۳):** برای اصل (III)، اگر **حریف** ($\forall$) هر $p \in \alpha$ را بدهد، **اثبات‌گر** ($\exists$) عضوی مانند $r \in \alpha$ با $p < r$ می‌آورد. برای $\gamma = \sup A$ در گام ۳، اگر حریف $\delta < \gamma$ را برگزیند، اثبات‌گر $s \in \gamma \setminus \delta$ را می‌یابد، $\alpha \in A$ شامل $s$ را پیدا می‌کند و نشان می‌دهد $\delta < \alpha$.

### گام ۲: ترتیب روی $\mathbb{R}$

رابطهٔ $\alpha < \beta$ را به معنای زیرمجموعهٔ اکید بودن $\alpha \subsetneq \beta$ تعریف می‌کنیم. دو شرط [[ordered-set-and-least-upper-bound-property|مجموعهٔ مرتب]] برقرارند:

* **تعدی:** اگر $\alpha \subsetneq \beta$ و $\beta \subsetneq \gamma$ باشد، آنگاه $\alpha \subsetneq \gamma$ است، پس $\alpha < \gamma$.
* **تثلیث:** حالت‌های $\alpha \subsetneq \beta$، $\alpha = \beta$ و $\beta \subsetneq \alpha$ مانع جمع‌اند. اگر $\alpha \not< \beta$ و $\alpha \neq \beta$ باشد، $p \in \alpha \setminus \beta$ را بگیرید. برای هر $q \in \beta$، خاصیت (II) برای $\beta$ می‌دهد $q < p$ و خاصیت (II) برای $\alpha$ می‌دهد $q \in \alpha$؛ پس $\beta \subsetneq \alpha$ یا $\beta < \alpha$.

### گام ۳: خاصیت کوچک‌ترین کران بالا در $\mathbb{R}$

فرض کنید $A \subseteq \mathbb{R}$ ناتهی و از بالا به $\beta \in \mathbb{R}$ کران‌دار باشد. $\gamma$ را اجتماع همهٔ بریدگی‌های عضو $A$ تعریف می‌کنیم:
$$
\gamma = \bigcup_{\alpha \in A} \alpha = \{p \in \mathbb{Q} : p \in \alpha \text{ for some } \alpha \in A\}.
$$

* **چرا $\gamma \in \mathbb{R}$:** یک $\alpha_0 \in A$ برگزینید؛ چون $\emptyset \neq \alpha_0 \subseteq \gamma \subseteq \beta \neq \mathbb{Q}$، اصل (I) برقرار است. اگر $p \in \gamma$، برای برخی $\alpha_1 \in A$ داریم $p \in \alpha_1$؛ پس هر $q < p$ در $\alpha_1 \subseteq \gamma$ می‌افتد (اصل II) و عضوی مانند $r > p$ در $\alpha_1 \subseteq \gamma$ وجود دارد (اصل III).
* **چرا $\gamma = \sup A$:** هر $\alpha \in A$ زیرمجموعهٔ $\gamma$ است، پس $\gamma$ کران بالای $A$ است. اگر $\delta < \gamma$ باشد، عضوی مانند $s \in \gamma \setminus \delta$ هست که به یکی از $\alpha \in A$ تعلق دارد؛ پس $\delta < \alpha$ و $\delta$ کران بالای $A$ نیست.:sidenote[پرسش و پاسخ برگمن (bqa-23): هر بریدگی یک مجموعه از گویاها است که نقش یک عدد حقیقی واحد را بازی می‌کند؛ پس sup A بریدگی یکتای حاصل از اجتماع است. برای inf A، اشتراک بریدگی‌های A تقریباً کار می‌کند، مگر آنکه بزرگ‌ترین عضو گویا داشته باشد که باید حذف شود.]

---

## ۲. مقایسهٔ بریدگی‌های ددکیند و دنباله‌های کوشی (تائو فصل ۵)

رودین (بریدگی‌های ددکیند) و ترنس تائو (فصل ۵، بخش‌های ۵.۱ تا ۵.۳، ص ۸۲ تا ۹۵؛ دنباله‌های کوشی کانتور) دو ساخت هم‌ارز را از سال **۱۸۷۲** بازتاب می‌دهند که جای دشواری‌ها را عوض می‌کنند:

| ویژگی | رودین: بریدگی ددکیند (پیوست فصل ۱) | تائو / کانتور: دنباله‌های کوشی (تائو فصل ۵) |
| :--- | :--- | :--- |
| **عدد حقیقی چیست؟** | زیرمجموعهٔ بسته از پایین $\alpha \subsetneq \mathbb{Q}$ بدون ماکزیمم | ردهٔ هم‌ارزی $\operatorname{LIM}_{n\to\infty} a_n$ از دنباله‌های کوشی گویا |
| **ترتیب و سوپریمم** | بسیار ساده: $\alpha < \beta \iff \alpha \subsetneq \beta$ و $\sup A = \bigcup_{\alpha \in A} \alpha$ | نیازمند زحمت: تعریف مثبت بودن با دنباله‌های دور از صفر |
| **حساب ($+$, $\times$, $-$)** | پرحالت‌بندی: $-\alpha$ و $\alpha\beta$ مراقبت مرزی می‌خواهند | بسیار ساده: جمع و ضرب جمله‌به‌جمله $(a_n) + (b_n)$ و $(a_n)(b_n)$ |
| **تعمیم‌پذیری** | متکی بر ترتیب کلی؛ در $\mathbb{R}$ متوقف می‌شود | به *هر* فضای متری ($\mathbb{C}$، $\mathbb{R}^k$، $C([0,1])$) تعمیم می‌یابد |

---

## ۳. جمع و ضرب بریدگی‌ها (گام‌های ۴ تا ۷)

### گام ۴: جمع و اصول موضوع (A1) تا (A5)

برای بریدگی‌های $\alpha, \beta \in \mathbb{R}$ تعریف می‌کنیم:
$$
\alpha + \beta = \{r + s : r \in \alpha,\, s \in \beta\}, \qquad 0^* = \{q \in \mathbb{Q} : q < 0\}.
$$
توجه کنید $0^* \in \mathbb{R}$ است ($-1 \in 0^*$، $0 \notin 0^*$، از پایین بسته، و $p < p/2 < 0$).

* **(A1) بسته بودن:** $r' \notin \alpha$ و $s' \notin \beta$ را بگیرید؛ برای هر $r \in \alpha, s \in \beta$ داریم $r + s < r' + s'$، پس $r' + s' \notin \alpha + \beta$ (اصل I). اگر $q < r + s$ باشد، آنگاه $q - s < r$ عضو $\alpha$ است و $q = (q - s) + s \in \alpha + \beta$ (اصل II). انتخاب $t \in \alpha$ با $t > r$ می‌دهد $r + s < t + s \in \alpha + \beta$ (اصل III).
* **(A2)–(A3) جابه‌جایی و شرکت‌پذیری:** مستقیماً از جمع در $\mathbb{Q}$ به ارث می‌رسند.
* **(A4) همانی جمع ($\alpha + 0^* = \alpha$):** اگر $r \in \alpha$ و $s < 0$، آنگاه $r + s < r$ در $\alpha$ است. برعکس، برای $p \in \alpha$ عضوی مانند $r \in \alpha$ با $r > p$ بگیرید؛ آنگاه $p - r \in 0^*$ و $p = r + (p - r) \in \alpha + 0^*$.
* **(A5) قرینهٔ جمعی:** $\alpha \in \mathbb{R}$ را ثابت بگیرید و تعریف کنید:
  $$
  \beta = \{p \in \mathbb{Q} : \exists r \in \mathbb{Q},\, r > 0 \text{ with } -p - r \notin \alpha\}.
  $$
  چرا حاشیهٔ امن $r > 0$ لازم است؟ همان‌طور که برگمن (bqa-24) توضیح می‌دهد، اگر $\mathbb{Q} \setminus \alpha$ دارای کوچک‌ترین عضو $q_0$ باشد (مانند بریدگی‌های گویا)، قرینه‌گیری ساده نقطهٔ $-q_0$ را به‌عنوان ماکزیممِ ممنوع نگه می‌داشت. شرط $-p - r \notin \alpha$ نقطهٔ $-q_0$ را یکنواخت و بدون حالت‌بندی حذف می‌کند و $t = p + r/2 > p$ در $-t - r/2 = -p - r \notin \alpha$ برای اصل (III) صدق می‌کند.:sidenote[برای اثبات alpha + beta = 0*، عدد v در 0* را بگیرید، بگذارید w = -v/2 > 0، و با خاصیت ارشمیدسی مقدماتی Q عدد صحیح n را چنان بیابید که nw در alpha و (n+1)w بیرون alpha باشد؛ آنگاه p = -(n+2)w عضو beta و v = nw + p است.]

### گام ۵: سازگاری جمع با ترتیب

با برقراری (A1) تا (A5)، قانون حذف در [[field-axioms-and-arithmetic-props|اصول موضوع میدان]] معتبر است. اگر $\beta < \gamma$ باشد، آنگاه $\beta \subsetneq \gamma$ نتیجه می‌دهد $\alpha + \beta \subseteq \alpha + \gamma$؛ تساوی با قانون حذف ناممکن است، پس $\alpha + \beta < \alpha + \gamma$. به‌ویژه $\alpha > 0^* \iff -\alpha < 0^*$.

### گام ۶: ضرب روی $\mathbb{R}^+$

قرار دهید $\mathbb{R}^+ = \{\alpha \in \mathbb{R} : \alpha > 0^*\}$. برای $\alpha, \beta \in \mathbb{R}^+$ تعریف می‌کنیم:
$$
\begin{aligned}
\alpha\beta &= \{p \in \mathbb{Q} : p < rs \text{ for some } r \in \alpha,\, s \in \beta \text{ with } r > 0,\, s > 0\}, \\
1^* &= \{q \in \mathbb{Q} : q < 1\}.
\end{aligned}
$$
به اشارهٔ برگمن (bqa-25)، ضرب کردن عضوهای دلخواه $\alpha$ و $\beta$ خراب می‌شود زیرا عددهای منفیِ بزرگ حاصل‌ضرب‌های مثبتِ دلخواه می‌سازند، و محدود کردن به عضوهای نامنفی روی $0^*$ (که عضو مثبت ندارد) می‌شکند. تعریف $p < rs$ برای $r, s > 0$ به‌طور خودکار $0$ و همهٔ عددهای گویای منفی را دربرمی‌گیرد. بررسی (M1) تا (M5) و (D) روی $\mathbb{R}^+$ هم‌الگوی گام ۴ است.:sidenote[برای (M5) روی alpha در R+، وارون ضربی برابر {p in Q : p <= 0} اجتماع {p > 0 : exists r > 0 با (p+r)^{-1} بیرون alpha} تعریف می‌شود.]

### گام ۷: ضرب روی کل $\mathbb{R}$ و توزیع‌پذیری

ضرب را با $\alpha 0^* = 0^* \alpha = 0^*$ و قواعد علامت به کل $\mathbb{R}$ گسترش می‌دهیم:
$$
\alpha\beta = \begin{cases}
(-\alpha)(-\beta) & \text{if } \alpha < 0^*,\, \beta < 0^*, \\
-[(-\alpha)\beta] & \text{if } \alpha < 0^*,\, \beta > 0^*, \\
-[\alpha(-\beta)] & \text{if } \alpha > 0^*,\, \beta < 0^*.
\end{cases}
$$
چون $1^* > 0^*$ است، داریم $1^* \neq 0^*$. اصول (M1) تا (M5) از گام ۶ و اتحاد $-(-\gamma) = \gamma$ نتیجه می‌شوند. توزیع‌پذیری $\alpha(\beta + \gamma) = \alpha\beta + \alpha\gamma$ با حالت‌بندی علامت‌ها ثابت می‌شود (مثلاً اگر $\alpha > 0^*$، $\beta < 0^*$ و $\beta + \gamma > 0^*$ باشد، بنویسید $\gamma = (\beta + \gamma) + (-\beta)$ تا همهٔ جمله‌ها در $\mathbb{R}^+$ بیفتند).

---

## ۴. نشاندن میدان گویاها (گام‌های ۸ و ۹) و سه‌گانهٔ مثال‌ها

### گام ۸: بریدگی‌های گویا $r^*$

برای هر $r \in \mathbb{Q}$، بریدگی گویای $r^* = \{p \in \mathbb{Q} : p < r\}$ در $\mathbb{R}$ قرار دارد و در سه اتحاد زیر صدق می‌کند:
* **(الف)** $r^* + s^* = (r + s)^*$؛
* **(ب)** $r^* s^* = (rs)^*$؛
* **(پ)** $r^* < s^*$ اگر و تنها اگر $r < s$.

:::proof[برهان اتحادهای بریدگی گویا (گام ۸)]{foldable}
**(الف)** اگر $p \in r^* + s^*$ باشد، $p = u + v < r + s$ است؛ پس $p \in (r + s)^*$. برعکس، اگر $p < r + s$ باشد، قرار دهید $t = (r + s - p)/2 > 0$؛ آنگاه $r - t \in r^*$، $s - t \in s^*$ و $(r - t) + (s - t) = p$.

**(ب)** برای $r, s > 0$، هر $p \in r^* s^*$ در $p < uv < rs$ صدق می‌کند؛ پس $p \in (rs)^*$. برعکس، اگر $0 < p < rs$ باشد، $u \in \mathbb{Q}$ را بین $p/s$ و $r$ و سپس $v \in \mathbb{Q}$ را بین $p/u$ و $s$ برگزینید؛ آنگاه $u \in r^*$، $v \in s^*$ و $p < uv$ است و همهٔ $p \le 0$ در هر دو مجموعه هستند. حالت‌بندی علامت‌ها حکم را به کل $\mathbb{Q}$ می‌رساند.

**(پ)** اگر $r < s$ باشد، $r \in s^* \setminus r^*$ و $r^* \subseteq s^*$ است؛ پس $r^* < s^*$. برعکس، اگر $r^* < s^*$ باشد، $p \in s^* \setminus r^*$ را بگیرید؛ آنگاه $r \le p < s$ و در نتیجه $r < s$. $\blacksquare$
:::

### گام ۹: یکریختی با $\mathbb{Q}^*$ و یکتایی

نگاشت $r \mapsto r^*$ میدان $\mathbb{Q}$ را به‌صورت یک زیرمیدان مرتب روی $\mathbb{Q}^* = \{r^* : r \in \mathbb{Q}\} \subseteq \mathbb{R}$ می‌نشاند و برهان قضیهٔ ۱.۱۹ ([[real-field-existence-theorem|قضیهٔ وجود میدان حقیقی]]) را کامل می‌کند. هر دو میدان مرتبِ کامل با هم یکریخت‌اند؛ پس $\mathbb{R}$ تا یکریختی یکتا است.

### سه‌گانهٔ مثال‌ها و آزمون تنش فرض‌ها

| نقش | زیرمجموعهٔ $\mathbb{Q}$ | بریدگی معتبر؟ | معنا / تشخیص |
| :--- | :--- | :--- | :--- |
| **استاندارد (گنگ)** | $\alpha = \{q \in \mathbb{Q} : q \le 0 \text{ or } (q > 0,\, q^2 < 2)\}$ | بله | نمایندهٔ $\sqrt{2} \in \mathbb{R}$ با وجود $\sqrt{2} \notin \mathbb{Q}$ |
| **مرزی (گویا)** | $0^* = \{q \in \mathbb{Q} : q < 0\}$ | بله | نمایندهٔ $0 \in \mathbb{R}$؛ خود $0$ به سبب (III) حذف است |
| **نزدیک‌خطا (نقض III)** | $S = \{q \in \mathbb{Q} : q \le 1\}$ | خیر | بزرگ‌ترین عضو $1$ دارد و در صورت پذیرش $1^*$ را تکرار می‌کرد |

| اصل حذف‌شده از بریدگی | مثال نقض | چه چیزی می‌شکند؟ |
| :--- | :--- | :--- |
| حذف (I) ($\alpha \neq \emptyset, \mathbb{Q}$) | $\alpha = \emptyset$ یا $\alpha = \mathbb{Q}$ | نمادهای $-\infty$ و $+\infty$ وارد می‌شوند و اصول میدان می‌شکند |
| حذف (II) (بسته از پایین) | $\alpha = (0, 1) \cap \mathbb{Q}$ | شمول $\subsetneq$ تثلیث را از دست می‌دهد و ترتیب می‌شکند |
| حذف (III) (نبود ماکزیمم) | $S = \{q \in \mathbb{Q} : q \le 1\}$ | هر دو مجموعهٔ $1^*$ و $S$ نمایندهٔ $1$ می‌شوند و $r \mapsto r^*$ می‌شکند |

* **آیا عکس قضیه درست است؟** هر بریدگی ددکیند متناظر با یک عدد حقیقی یکتای $x \in \mathbb{R}$ است، و برعکس هر عدد حقیقی $x$ متناظر با بریدگی یکتای $\alpha_x = \{q \in \mathbb{Q} : q < x\}$ است.

:::question[چالش ساخت مثال توسط یادگیرنده]
تحقیق کنید که مجموعهٔ $\alpha = \{q \in \mathbb{Q} : q \le 0 \text{ or } (q > 0 \text{ and } q^2 < 2)\}$ در اصول بریدگی (I)، (II) و (III) صدق می‌کند، و توضیح دهید با وجود آنکه $\sqrt{2} \notin \mathbb{Q}$ است، $\alpha$ نمایندهٔ چه عدد حقیقی‌ای در $\mathbb{R}$ است.
:::

:::tip[جمع‌بندی ۳۰ ثانیه‌ای]
بریدگی ددکیند هر عدد حقیقی را با نیم‌خط باز چپِ گویاهای کوچک‌تر از آن مدل می‌کند؛ این روش ترتیب ($\subsetneq$) و سوپریمم ($\bigcup \alpha$) را بی‌زحمت می‌سازد و دشواری را به $-\alpha$ و ضرب منتقل می‌کند. بر خلاف دنباله‌های کوشی تائو در فصل ۵ (که به هر فضای متری تعمیم می‌یابند)، بریدگی‌های ددکیند مستقیماً از ترتیب خطی $\mathbb{Q}$ برای اثبات قضیهٔ ۱.۱۹ بهره می‌برند.
:::
