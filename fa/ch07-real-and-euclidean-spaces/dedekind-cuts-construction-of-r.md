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
source_hash: "sha256:277fc09583f2"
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
قضیهٔ ۱.۱۹ ([[real-field-existence-theorem|قضیهٔ وجود میدان حقیقی]]) بیان می‌کند که میدان مرتب $\mathbb{R}$ دارای خاصیت کوچک‌ترین کران بالا و دربردارندهٔ $\mathbb{Q}$ به‌عنوان زیرمیدان وجود دارد. پیوست فصل ۱ رودین (ص ۱۷ تا ۲۱) به‌جای پذیرش $\mathbb{R}$ به‌عنوان یک اصل موضوعِ بی‌پشتوانه، $\mathbb{R}$ را مستقیماً در نُه گام از روی $\mathbb{Q}$ می‌سازد: هر عدد حقیقی به‌صورت یک زیرمجموعهٔ بسته از پایین و بدون بزرگ‌ترین عضو از $\mathbb{Q}$ — یعنی یک **بریدگی ددکیند** (Dedekind cut) — تعریف می‌شود، به‌گونه‌ای که گرفتن سوپریمم به اجتماع مجموعه‌ای فروکاسته می‌شود.
:::

---

## ۱. بریدگی‌ها، ترتیب و خاصیت کوچک‌ترین کران بالا (گام‌های ۱ تا ۳)

در سراسر این ساخت، $p, q, r, s, t, \dots$ بیانگر اعداد گویا در $\mathbb{Q}$ و $\alpha, \beta, \gamma, \delta, \dots$ بیانگر بریدگی‌ها هستند.

:::definition[بریدگی ددکیند (پیوست رودین، گام ۱)]{#def-dedekind-cut}
یک :cloze[بریدگی]{hint="زیرمجموعه اکید ناتهی و بسته از پایین از Q بدون بزرگ‌ترین عضو"} (یا **بریدگی ددکیند**) هر مجموعهٔ $\alpha \subseteq \mathbb{Q}$ است که در سه خاصیت زیر صدق کند:
* **(I)** $\alpha$ تهی نیست و $\alpha \neq \mathbb{Q}$.
* **(II)** اگر $p \in \alpha$، $q \in \mathbb{Q}$ و $q < p$ باشد، آنگاه $q \in \alpha$.
* **(III)** اگر $p \in \alpha$ باشد، آنگاه $p < r$ برای برخی $r \in \alpha$ برقرار است *(یعنی $\alpha$ بزرگ‌ترین عضو ندارد)*.

مجموعهٔ همهٔ بریدگی‌ها را با $\mathbb{R}$ نشان می‌دهیم.
:::

خاصیت **(II)** بلافاصله دو قاعدهٔ مقایسه را برای هر بریدگی $\alpha$ نتیجه می‌دهد:
1. اگر $p \in \alpha$ و $q \notin \alpha$ باشد، آنگاه $p < q$ است (زیرا $q \le p$ بنا بر (II) نتیجه می‌داد $q \in \alpha$).
2. اگر $r \notin \alpha$ و $r < s$ باشد، آنگاه $s \notin \alpha$ است (زیرا $s \in \alpha$ بنا بر (II) نتیجه می‌داد $r \in \alpha$).

### گام ۲: ترتیب روی $\mathbb{R}$

رابطهٔ $\alpha < \beta$ را به این معنا تعریف می‌کنیم که $\alpha$ **زیرمجموعهٔ اکید** (در ترجمهٔ عالم‌زاده: زیرمجموعهٔ حقیقی) $\beta$ باشد ($\alpha \subsetneq \beta$). دو شرط یک مجموعهٔ مرتب ([[ordered-set-and-least-upper-bound-property|مجموعهٔ مرتب و خاصیت کوچک‌ترین کران بالا]]) را بررسی می‌کنیم:
* **تعدی:** اگر $\alpha < \beta$ و $\beta < \gamma$ باشد، آنگاه $\alpha \subsetneq \beta \subsetneq \gamma$ است؛ پس $\alpha \subsetneq \gamma$، یعنی $\alpha < \gamma$.
* **تثلیث:** چون رابطه‌های $\alpha \subsetneq \beta$، $\alpha = \beta$ و $\beta \subsetneq \alpha$ مانع جمع‌اند، حداکثر یکی از آن‌ها برقرار است. برای اثبات اینکه دست‌کم یکی برقرار است، فرض می‌کنیم $\alpha \not< \beta$ و $\alpha \neq \beta$. آنگاه $\alpha$ زیرمجموعهٔ $\beta$ نیست؛ پس عضوی مانند $p \in \alpha$ وجود دارد که $p \notin \beta$. برای هر $q \in \beta$، چون $p \notin \beta$ است، خاصیت (II) برای $\beta$ نتیجه می‌دهد $q < p$؛ و چون $p \in \alpha$ است، خاصیت (II) برای $\alpha$ می‌دهد $q \in \alpha$. پس $\beta \subseteq \alpha$ و چون $\beta \neq \alpha$ است، نتیجه می‌گیریم $\beta < \alpha$.

بدین ترتیب $\mathbb{R}$ یک مجموعهٔ مرتب است.

### گام ۳: خاصیت کوچک‌ترین کران بالا در $\mathbb{R}$

فرض کنید $A$ زیرمجموعه‌ای ناتهی از $\mathbb{R}$ باشد و $\beta \in \mathbb{R}$ کران بالای $A$ باشد. بریدگی $\gamma$ را اجتماع همهٔ بریدگی‌های عضو $A$ تعریف می‌کنیم:
$$
\gamma = \bigcup_{\alpha \in A} \alpha = \{p \in \mathbb{Q} : p \in \alpha \text{ for some } \alpha \in A\}.
$$
نشان می‌دهیم $\gamma \in \mathbb{R}$ و $\gamma = \sup A$:
1. **خاصیت (I):** چون $A \neq \emptyset$ است، عضوی مانند $\alpha_0 \in A$ وجود دارد. از آنجا که $\alpha_0$ ناتهی و $\alpha_0 \subseteq \gamma$ است، $\gamma$ ناتهی است. چون برای هر $\alpha \in A$ داریم $\alpha \subseteq \beta$، نتیجه می‌شود $\gamma \subseteq \beta$؛ و از آنجا که $\beta \neq \mathbb{Q}$، داریم $\gamma \neq \mathbb{Q}$.
2. **خاصیت (II):** اگر $p \in \gamma$، آنگاه $p \in \alpha_1$ برای برخی $\alpha_1 \in A$. برای هر $q \in \mathbb{Q}$ با $q < p$، داریم $q \in \alpha_1 \subseteq \gamma$.
3. **خاصیت (III):** با همین $p \in \alpha_1$، خاصیت (III) برای $\alpha_1$ عضوی مانند $r \in \alpha_1$ با $r > p$ فراهم می‌کند؛ پس $r \in \gamma$. بنابراین $\gamma \in \mathbb{R}$.
4. **اثبات سوپریمم بودن:** برای هر $\alpha \in A$ داریم $\alpha \subseteq \gamma$، پس $\alpha \le \gamma$ و $\gamma$ کران بالای $A$ است. اگر $\delta \in \mathbb{R}$ در $\delta < \gamma$ صدق کند، آنگاه $\delta \subsetneq \gamma$، پس عضوی مانند $s \in \gamma$ وجود دارد که $s \notin \delta$. چون $s \in \gamma$ است، برای برخی $\alpha \in A$ داریم $s \in \alpha$؛ پس $\alpha \not\subseteq \delta$ که بنا بر تثلیث به معنای $\delta < \alpha$ است. بنابراین $\delta$ کران بالای $A$ نیست و ثابت می‌شود $\gamma = \sup A$.

---

## ۲. جمع و ضرب بریدگی‌ها (گام‌های ۴ تا ۷)

### گام ۴: جمع و اصول موضوع (A1) تا (A5)

برای $\alpha, \beta \in \mathbb{R}$ تعریف می‌کنیم:
$$
\begin{aligned}
\alpha + \beta &= \{r + s : r \in \alpha,\, s \in \beta\}, \\
0^* &= \{q \in \mathbb{Q} : q < 0\}.
\end{aligned}
$$
توجه کنید که $0^*$ یک بریدگی است: $-1 \in 0^*$ و $0 \notin 0^*$ خاصیت (I) را می‌دهند؛ $q < p < 0 \implies q < 0$ خاصیت (II) را می‌دهد؛ و $p < p/2 < 0$ خاصیت (III) را می‌دهد. اصول موضوع جمع در [[field-axioms-and-arithmetic-props|اصول موضوع میدان]] را با $0^*$ در نقش عضو همانی جمع بررسی می‌کنیم:

* **(A1) بسته بودن ($\alpha + \beta \in \mathbb{R}$):** چون $\alpha$ و $\beta$ ناتهی‌اند، $\alpha + \beta$ ناتهی است. دو عدد $r' \notin \alpha$ و $s' \notin \beta$ برگزینید؛ برای هر $r \in \alpha$ و $s \in \beta$ داریم $r < r'$ و $s < s'$، پس $r + s < r' + s'$. بنابراین $r' + s' \notin \alpha + \beta$ که (I) را ثابت می‌کند. حال اگر $p = r + s \in \alpha + \beta$ (با $r \in \alpha, s \in \beta$) و $q < p$ باشد، آنگاه $q - s < r$ است؛ پس $q - s \in \alpha$ و $q = (q - s) + s \in \alpha + \beta$ که (II) را ثابت می‌کند. با انتخاب $t \in \alpha$ با $t > r$ داریم $p < t + s \in \alpha + \beta$ که (III) را ثابت می‌کند.
* **(A2) جابه‌جایی:** چون در $\mathbb{Q}$ داریم $r + s = s + r$، پس $\alpha + \beta = \{r + s : r \in \alpha, s \in \beta\} = \{s + r : s \in \beta, r \in \alpha\} = \beta + \alpha$.
* **(A3) شرکت‌پذیری:** هر دو مجموعهٔ $(\alpha + \beta) + \gamma$ و $\alpha + (\beta + \gamma)$ بنا بر شرکت‌پذیری جمع در $\mathbb{Q}$ برابر $\{r + s + t : r \in \alpha, s \in \beta, t \in \gamma\}$ هستند.
* **(A4) عضو همانی جمع ($\alpha + 0^* = \alpha$):** اگر $r \in \alpha$ و $s \in 0^*$ باشد، آنگاه $s < 0$، پس $r + s < r$ و در نتیجه $r + s \in \alpha$؛ بنابراین $\alpha + 0^* \subseteq \alpha$. برعکس، برای هر $p \in \alpha$، عضوی مانند $r \in \alpha$ با $r > p$ برگزینید؛ آنگاه $p - r < 0$ است، پس $p - r \in 0^*$ و $p = r + (p - r) \in \alpha + 0^*$. پس $\alpha + 0^* = \alpha$.
* **(A5) قرینهٔ جمعی:** $\alpha \in \mathbb{R}$ را ثابت بگیرید و تعریف کنید:
  $$
  \begin{aligned}
  \beta = \{p \in \mathbb{Q} :\; &\exists r \in \mathbb{Q},\, r > 0 \\
  &\text{such that } -p - r \notin \alpha\}.
  \end{aligned}
  $$
  *نشان می‌دهیم $\beta \in \mathbb{R}$:* عضوی مانند $s \notin \alpha$ برگزینید و بگذارید $p = -s - 1$؛ آنگاه $-p - 1 = s \notin \alpha$، پس $p \in \beta$ ($\beta \neq \emptyset$). اگر $q \in \alpha$ باشد، برای هر $r > 0$ داریم $-(-q) - r = q - r < q$ که می‌دهد $q - r \in \alpha$؛ پس $-q \notin \beta$ ($\beta \neq \mathbb{Q}$). اگر $p \in \beta$ با $-p - r \notin \alpha$ ($r > 0$) و $q < p$ باشد، آنگاه $-q - r > -p - r \notin \alpha$، پس $-q - r \notin \alpha$ و $q \in \beta$ (خاصیت (II)). با قرار دادن $t = p + r/2 > p$ داریم $-t - r/2 = -p - r \notin \alpha$، پس $t \in \beta$ (خاصیت (III)).

  *نشان می‌دهیم $\alpha + \beta = 0^*$:* اگر $r \in \alpha$ و $s \in \beta$ باشد، $\delta > 0$ وجود دارد به‌طوری که $-s - \delta \notin \alpha$، پس $-s \notin \alpha$ نیز برقرار است؛ بنابراین $r < -s$ که می‌دهد $r + s < 0$ و لذا $\alpha + \beta \subseteq 0^*$. برعکس، $v \in 0^*$ را انتخاب کنید و بگذارید $w = -v/2 > 0$. بنا بر خاصیت ارشمیدسی $\mathbb{Q}$ (امری مقدماتی برای گویاها: اگر $w = a/b$ با $a, b \in \mathbb{N}$ و $p_0 \in \alpha$، $q_0 \notin \alpha$ باشد، مضرب‌های صحیح $nw$ سرانجام از $q_0$ بزرگ‌تر و از $p_0$ کوچک‌تر می‌شوند)، عدد صحیحی مانند $n \in \mathbb{Z}$ وجود دارد که $nw \in \alpha$ و $(n + 1)w \notin \alpha$. با قرار دادن $p = -(n + 2)w$، داریم $-p - w = (n + 1)w \notin \alpha$، پس $p \in \beta$، و $v = nw + p \in \alpha + \beta$. بنابراین $0^* \subseteq \alpha + \beta$ و در نتیجه $\alpha + \beta = 0^*$. این بریدگی $\beta$ را با $-\alpha$ نشان می‌دهیم.

### گام ۵: سازگاری جمع با ترتیب

چون اصول (A1) تا (A5) برقرارند، گزارهٔ ۱.۱۴ (قانون حذف) از [[field-axioms-and-arithmetic-props|اصول موضوع میدان]] در $\mathbb{R}$ معتبر است. اگر $\alpha, \beta, \gamma \in \mathbb{R}$ و $\beta < \gamma$ باشد، آنگاه $\beta \subsetneq \gamma$ نتیجه می‌دهد $\alpha + \beta \subseteq \alpha + \gamma$. تساوی $\alpha + \beta = \alpha + \gamma$ بنا بر قانون حذف به $\beta = \gamma$ می‌انجامید؛ پس $\alpha + \beta \subsetneq \alpha + \gamma$، یعنی $\alpha + \beta < \alpha + \gamma$. این امر اصل موضوع (i) در [[ordered-field-and-order-props|خواص میدان مرتب]] را برقرار می‌سازد. به‌طور خاص، $\alpha > 0^*$ است اگر و تنها اگر $-\alpha < 0^*$ باشد.

### گام ۶: ضرب روی $\mathbb{R}^+$

قرار دهید $\mathbb{R}^+ = \{\alpha \in \mathbb{R} : \alpha > 0^*\}$. برای $\alpha, \beta \in \mathbb{R}^+$ تعریف می‌کنیم:
$$
\begin{aligned}
\alpha\beta = \{p \in \mathbb{Q} :\; &p < rs \text{ for some } r \in \alpha,\, s \in \beta \\
&\text{with } r > 0,\, s > 0\},
\end{aligned}
$$
و $1^* = \{q \in \mathbb{Q} : q < 1\}$. توجه کنید که $\alpha\beta \in \mathbb{R}^+$ است (همهٔ اعداد گویای منفی در $\alpha\beta$ قرار دارند زیرا $rs > 0$، در حالی که برای هر $r' \notin \alpha$ و $s' \notin \beta$ داریم $r's' \notin \alpha\beta$ زیرا $r, s > 0$ نتیجه می‌دهد $rs < r's'$)؛ بنابراین اصل موضوع (ii) در [[ordered-field-and-order-props|خواص میدان مرتب]] روی $\mathbb{R}^+$ برقرار است. بررسی اصول (M1) تا (M5) و (D) روی $\mathbb{R}^+$ با $1^*$ در نقش $1$ عیناً شبیه گام ۴ است (برای (M5) در مورد $\alpha \in \mathbb{R}^+$ قرار می‌دهند $\alpha^{-1} = \{p \in \mathbb{Q} : p \le 0\} \cup \{p > 0 : \exists r > 0,\, (p+r)^{-1} \notin \alpha\}$).

### گام ۷: ضرب روی کل $\mathbb{R}$ و توزیع‌پذیری

ضرب را به همهٔ $\alpha, \beta \in \mathbb{R}$ با قرار دادن $\alpha 0^* = 0^* \alpha = 0^*$ و
$$
\alpha\beta = \begin{cases}
(-\alpha)(-\beta) & \text{if } \alpha < 0^*,\, \beta < 0^*, \\
-[(-\alpha)\beta] & \text{if } \alpha < 0^*,\, \beta > 0^*, \\
-[\alpha(-\beta)] & \text{if } \alpha > 0^*,\, \beta < 0^*,
\end{cases}
$$
گسترش می‌دهیم، که حاصل‌ضرب‌های سمت راست پیش‌تر در گام ۶ تعریف شده‌اند. چون $1^* > 0^*$ است، داریم $1^* \neq 0^*$. اصول (M1) تا (M5) روی کل $\mathbb{R}$ از گام ۶ و اتحاد $-(-\gamma) = \gamma$ (گزارهٔ ۱.۱۴(ت)) نتیجه می‌شوند. قانون توزیع‌پذیری $\alpha(\beta + \gamma) = \alpha\beta + \alpha\gamma$ با حالت‌بندی علامت‌ها ثابت می‌شود: برای نمونه، اگر $\alpha > 0^*$، $\beta < 0^*$ و $\beta + \gamma > 0^*$ باشد، آنگاه $\gamma = (\beta + \gamma) + (-\beta)$ همگی در $\mathbb{R}^+$ قرار دارند؛ بنابراین توزیع‌پذیری در $\mathbb{R}^+$ نتیجه می‌دهد $\alpha\gamma = \alpha(\beta + \gamma) + \alpha(-\beta) = \alpha(\beta + \gamma) - \alpha\beta$ و بنابراین $\alpha\beta + \alpha\gamma = \alpha(\beta + \gamma)$. سایر ترکیب‌های علامت به همین روش بررسی می‌شوند.

بدین ترتیب اثبات اینکه $\mathbb{R}$ یک میدان مرتب دارای خاصیت کوچک‌ترین کران بالا است کامل می‌شود.

---

## ۳. نشاندن میدان اعداد گویا (گام‌های ۸ و ۹)

### گام ۸: بریدگی‌های گویا $r^*$

به ازای هر $r \in \mathbb{Q}$، **بریدگی گویای** $r^*$ را چنین تعریف می‌کنیم:
$$
r^* = \{p \in \mathbb{Q} : p < r\}.
$$
هر $r^*$ در (I) تا (III) صدق می‌کند، پس $r^* \in \mathbb{R}$. این بریدگی‌ها در سه اتحاد حفاظتی زیر صدق می‌کنند:
* **(الف)** $r^* + s^* = (r + s)^*$؛
* **(ب)** $r^* s^* = (rs)^*$؛
* **(پ)** $r^* < s^*$ اگر و تنها اگر $r < s$.

:::proof[برهان اتحادهای بریدگی گویا (گام ۸)]{foldable}
**(الف)** اگر $p \in r^* + s^*$ باشد، آنگاه $p = u + v$ با $u < r$ و $v < s$ است؛ پس $p < r + s$ و $p \in (r + s)^*$. برعکس، اگر $p \in (r + s)^*$ باشد، آنگاه $p < r + s$ است؛ با قرار دادن $t = (r + s - p)/2 > 0$، $r' = r - t < r$ و $s' = s - t < s$، داریم $r' \in r^*$، $s' \in s^*$ و $r' + s' = r + s - 2t = p \in r^* + s^*$.

**(ب)** برای $r, s > 0$، اگر $p \in r^* s^*$ باشد، آنگاه $p < uv < rs$ برای برخی $0 < u < r$ و $0 < v < s$ برقرار است، پس $p \in (rs)^*$؛ برعکس، اگر $0 < p < rs$ باشد، با انتخاب $u \in \mathbb{Q}$ بین $p/s$ و $r$ و سپس $v \in \mathbb{Q}$ بین $p/u$ و $s$، داریم $u \in r^*$ و $v \in s^*$ با $p < uv$، در حالی که هر $p \le 0$ هم در $r^* s^*$ و هم در $(rs)^*$ عضو است. حالت‌بندی علامت‌ها این حکم را به همهٔ $r, s \in \mathbb{Q}$ تعمیم می‌دهد.

**(پ)** اگر $r < s$ باشد، آنگاه $r \in s^*$ در حالی که $r \notin r^*$، پس $r^* \subsetneq s^*$ (زیرا $p < r \implies p < s$ می‌دهد $r^* \subseteq s^*$) و لذا $r^* < s^*$. برعکس، اگر $r^* < s^*$ باشد، عضوی مانند $p \in s^*$ وجود دارد که $p \notin r^*$؛ پس $r \le p < s$ و در نتیجه $r < s$. $\blacksquare$
:::

### گام ۹: یکریختی با $\mathbb{Q}^*$ و یکتایی

گام ۸ نشان می‌دهد که نگاشت $r \mapsto r^*$ جمع، ضرب و ترتیب را حفظ می‌کند؛ بنابراین، میدان مرتب $\mathbb{Q}$ با زیرمیدان $\mathbb{Q}^* = \{r^* : r \in \mathbb{Q}\} \subseteq \mathbb{R}$ یکریخت است. یکی‌انگاری هر عدد گویای $r$ با بریدگی گویای $r^*$، میدان $\mathbb{Q}$ را به‌عنوان زیرمیدانی از $\mathbb{R}$ می‌نشاند و برهان قضیهٔ ۱.۱۹ ([[real-field-existence-theorem|قضیهٔ وجود میدان حقیقی]]) را کامل می‌کند.

:::remark[یادداشت تاریخی: ددکیند در برابر کانتور (۱۸۷۲)]
ریشارد ددکیند (بریدگی‌ها در $\mathbb{Q}$) و گئورگ کانتور (رده‌های هم‌ارزی دنباله‌های کوشی اعداد گویا که از رهگذر تمامیت متری در فصل ۳ بررسی می‌شود) هر دو ساخت‌های خود از $\mathbb{R}$ را در سال **۱۸۷۲** منتشر کردند. افزون بر این، هر دو میدان مرتب دارای خاصیت کوچک‌ترین کران بالا به‌عنوان میدان مرتب با هم یکریخت‌اند؛ بنابراین $\mathbb{R}$ با قضیهٔ ۱.۱۹ تا یکریختی به‌طور یکتا مشخص می‌شود.
:::

---

## ۴. جدول جمع‌بندی و سنجش مفهومی

| گام | عنصر ساخت | سازوکار کلیدی ریاضی |
| :--- | :--- | :--- |
| گام ۱ | بریدگی $\alpha \subseteq \mathbb{Q}$ | زیرمجموعهٔ اکید ناتهی و بسته از پایین بدون ماکسیمم |
| گام ۲ | ترتیب $\alpha < \beta$ | زیرمجموعهٔ اکید $\alpha \subsetneq \beta$ |
| گام ۳ | سوپریمم $\sup A$ | اجتماع مجموعه‌ای $\gamma = \bigcup_{\alpha \in A} \alpha$ |
| گام‌های ۴ تا ۵ | جمع $\alpha + \beta$ و همانی $0^*$ | مجموع‌های زوجی؛ $(-\alpha)$ از خاصیت ارشمیدسی $\mathbb{Q}$ بهره می‌گیرد |
| گام‌های ۶ تا ۷ | ضرب $\alpha\beta$ و همانی $1^*$ | حاصل‌ضرب‌های مثبت $p < rs$ روی $\mathbb{R}^+$ و گسترش با علامت‌ها |
| گام‌های ۸ تا ۹ | نشاندن گویاها $r \mapsto r^*$ | یکریختی میدان مرتب $\mathbb{Q} \cong \mathbb{Q}^* \subseteq \mathbb{R}$ |

:::question[چالش ساخت مثال توسط یادگیرنده]
تحقیق کنید که مجموعهٔ $\alpha = \{q \in \mathbb{Q} : q \le 0 \text{ or } (q > 0 \text{ and } q^2 < 2)\}$ در اصول بریدگی (I)، (II) و (III) صدق می‌کند، و توضیح دهید با وجود آنکه $\sqrt{2} \notin \mathbb{Q}$ است، $\alpha$ نمایندهٔ چه عدد حقیقی‌ای در $\mathbb{R}$ است.
:::
