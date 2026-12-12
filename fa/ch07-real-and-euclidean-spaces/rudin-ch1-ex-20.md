---
uid: MK-YZMW2W
kind: problem
subtype: university_proof
slug: rudin-ch1-ex-20
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:f1701818221c"
translators:
  - "process:ai-translator/2.0"
title_fa: تمرین ۱.۲۰ رودین — حذف شرط (III) از بریدگی ددکیند و شکست اصل (A5)
title_en: Rudin Ex. 20 — Dedekind Cuts Without Property (III) and Failure of (A5)
aliases: []
slogan_fa: بررسی پیامدهای حذف شرط نبود بزرگ‌ترین عضو از بریدگی ددکیند؛ حفظ خاصیت سوپریمم و اصول (A1) تا (A4) با صفر جدید 0^# و شکست وارون جمعی (A5)
slogan_en: Omitting property (III) from Dedekind cuts preserves LUB and (A1)-(A4) with zero 0^# = {r <= 0}, while breaking additive inverses (A5)
msc_primary: '26A03'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: evaluate
bloom_knowledge: conceptual
dok: 4
sources:
  - rudin-pma-3e#Ex1.20:p23
authors:
  - human:arsalan-dalvand
created: '2026-12-04T15:10:00Z'
updated: '2026-12-04T15:10:00Z'
rel_requires:
  - dedekind-cuts-construction-of-r
  - ordered-set-and-least-upper-bound-property
  - field-axioms-and-arithmetic-props
rel_applies_theorem:
  - real-field-existence-theorem
  - dedekind-cuts-construction-of-r
rel_uses_technique:
  - strategy-reexpressing-negations-and-contradiction
tags:
  - بریدگی_ددکیند
  - کوچک‌ترین_کران_بالا
  - اصول_میدان
  - مثال_نقض
  - رودین_فصل_۱
---

:::question[تمرین ۱.۲۰ — بریدگی ددکیند بدون خاصیت (III)]{#problem}
با ارجاع به پیوست ([[dedekind-cuts-construction-of-r|گام‌های ۱ تا ۴]]، صفحات ۱۷ تا ۱۹)، فرض کنید خاصیت (III) از تعریف بریدگی ددکیند حذف شود. تعریف‌های ترتیب و جمع را بدون تغییر نگه دارید.

نشان دهید مجموعهٔ مرتب حاصل دارای خاصیت کوچک‌ترین کران بالا است، عمل جمع در اصول (A1) تا (A4) صدق می‌کند (با یک عضو صفر اندکی متفاوت!)، اما اصل (A5) نقض می‌شود.
:::

:::hint[راهنمایی ۱: صورت‌بندی و چیدمان]{#tier-1 tier=1 foldable}
$\mathbb{R}^\#$ را مجموعهٔ همهٔ زیرمجموعه‌های $\alpha \subseteq \mathbb{Q}$ بنامید که تنها در (I) $\alpha \ne \emptyset, \alpha \ne \mathbb{Q}$ و (II) اگر $p \in \alpha$، $q \in \mathbb{Q}$ و $q < p$ آنگاه $q \in \alpha$ صدق می‌کنند. توجه کنید $\mathbb{R}^\#$ اکنون شامل مجموعه‌های دارای بزرگ‌ترین عضو نیز هست، مانند $0^\# = \{r \in \mathbb{Q} : r \le 0\}$.
:::

:::hint[راهنمایی ۲: ایدهٔ کلیدی و ابزارها]{#tier-2 tier=2 foldable}
گام‌های ۲، ۳ و ۴ پیوست رودین را خط‌به‌خط بررسی کنید: سه‌حالتی بودن ترتیب، قرار دادن $\gamma = \bigcup_{\alpha \in A} \alpha$ برای $\sup A$ و اصول (A1) تا (A3) هرگز از (III) استفاده نکرده‌اند! برای (A4)، مجموعهٔ $0^\# = \{r \in \mathbb{Q} : r \le 0\}$ را به‌عنوان عضو همانی جمعی جدید بیازمایید. برای (A5)، بریدگی $\alpha = \{r \in \mathbb{Q} : r < 0\}$ را بررسی کنید.
:::

:::hint[راهنمایی ۳: اسکلت برهان]{#tier-3 tier=3 foldable}
1. بررسی کنید که $\mathbb{R}^\#$ با رابطهٔ $\alpha < \beta \iff \alpha \subsetneq \beta$ یک مجموعهٔ مرتب است و $\gamma = \bigcup_{\alpha \in A} \alpha$ در (I)، (II) و $\gamma = \sup A$ صدق می‌کند.
2. اصول (A1) تا (A3) را برای $\alpha + \beta = \{r + s : r \in \alpha, s \in \beta\}$ تحقیق کنید و ثابت کنید $\alpha + 0^\# = \alpha$ برای هر $\alpha \in \mathbb{R}^\#$ با $0^\# = \{r \in \mathbb{Q} : r \le 0\}$ برقرار است.
3. بریدگی $\alpha = \{r \in \mathbb{Q} : r < 0\} \in \mathbb{R}^\#$ را بگیرید و به برهان خلف ثابت کنید هیچ $\beta \in \mathbb{R}^\#$ در $\alpha + \beta = 0^\#$ صدق نمی‌کند (هر چنین $\beta$ایی نتیجه می‌دهد $q \le 0$ برای همهٔ $q \in \beta$ باشد و بنابراین $0 \notin \alpha + \beta$).
:::

::::::solution[راه‌حل کامل و استوار]{#solution foldable}

فرض کنید $\mathbb{R}^\#$ مجموعهٔ همهٔ زیرمجموعه‌های $\alpha \subseteq \mathbb{Q}$ با شرایط زیر باشد:

* **(I)** $\alpha \ne \emptyset$ و $\alpha \ne \mathbb{Q}$؛
* **(II)** اگر $p \in \alpha$، $q \in \mathbb{Q}$ و $q < p$، آنگاه $q \in \alpha$.

همچون [[dedekind-cuts-construction-of-r|پیوست رودین]]، تعریف کنید $\alpha < \beta$ به معنای $\alpha \subsetneq \beta$ (زیرمجموعهٔ اکید) و $\alpha + \beta = \{r + s : r \in \alpha, s \in \beta\}$.

:::tip[جرقهٔ کلیدی]
ساخت سوپریمم با اجتماع و اصول (A1) تا (A3) هرگز از خاصیت (III) استفاده نمی‌کنند، و مجموعهٔ $0^\# = \{r \in \mathbb{Q} : r \le 0\}$ نقش صفر جدید را می‌گیرد که بریدگی‌های بدون ماکزیمم مانند $\{r < 0\}$ با جمع به آن نمی‌رسند.
:::

:::::proof[بررسی ترتیب، خاصیت سوپریمم، اصول (A1)–(A4) و شکست (A5)]{#proof-cuts-no-iii}

::::step[گام ۱: اصول ترتیب و خاصیت کوچک‌ترین کران بالا]{#step-1 cites="ordered-set-and-least-upper-bound-property,dedekind-cuts-construction-of-r"}
* **ترتیب:** تعدی برقرار است زیرا زیرمجموعهٔ اکیدِ یک زیرمجموعهٔ اکید، زیرمجموعه‌ای اکید است. حداکثر یکی از سه رابطهٔ $\alpha < \beta$، $\alpha = \beta$ و $\beta < \alpha$ می‌تواند برقرار باشد.
  اگر $\alpha \not\subsetneq \beta$ و $\alpha \ne \beta$ باشد، آنگاه $\alpha \not\subseteq \beta$ است و عضوی چون $p \in \alpha$ با $p \notin \beta$ وجود دارد. برای هر $q \in \beta$ نمی‌توانیم $p \le q$ داشته باشیم (وگرنه بنا بر (II) برای $\beta$ می‌داشتیم $p \in \beta$)، پس $q < p$ و بنا بر (II) برای $\alpha$ داریم $q \in \alpha$. پس $\beta \subseteq \alpha$ و $\beta \ne \alpha$ است، یعنی $\beta < \alpha$.
* **خاصیت کوچک‌ترین کران بالا:** فرض کنید $A \subseteq \mathbb{R}^\#$ ناتهی و از بالا کران‌دار با $\beta \in \mathbb{R}^\#$ باشد، و قرار دهید $\gamma = \bigcup_{\alpha \in A} \alpha$. با انتخاب $\alpha_0 \in A$ داریم $\emptyset \ne \alpha_0 \subseteq \gamma \subseteq \beta \subsetneq \mathbb{Q}$، پس $\gamma$ در (I) صدق می‌کند. اگر $p \in \gamma$ و $q < p$ باشد، آنگاه $p \in \alpha_1$ برای برخی $\alpha_1 \in A$، پس بنا بر (II) برای $\alpha_1$ داریم $q \in \alpha_1 \subseteq \gamma$ و در نتیجه $\gamma \in \mathbb{R}^\#$.

اکنون برای هر $\alpha \in A$ داریم $\alpha \subseteq \gamma$، پس $\gamma$ کران بالای $A$ است. اگر $\delta \in \mathbb{R}^\#$ در $\delta < \gamma$ صدق کند، آنگاه عضوی چون $s \in \gamma \setminus \delta$ وجود دارد؛ با انتخاب $\alpha \in A$ به‌طوری که $s \in \alpha$، داریم $\alpha \not\subseteq \delta$ و پس $\delta < \alpha$، بنابراین $\delta$ کران بالای $A$ نیست. نتیجه می‌شود $\gamma = \sup A$.
::::

::::step[گام ۲: صدق جمع در اصول (A1) تا (A3)]{#step-2 cites="field-axioms-and-arithmetic-props,dedekind-cuts-construction-of-r"}
* **(A1) بستار ($\alpha + \beta \in \mathbb{R}^\#$):** انتخاب $r_0 \in \alpha$ و $s_0 \in \beta$ می‌دهد $r_0 + s_0 \in \alpha + \beta \ne \emptyset$. اعضای $r' \in \mathbb{Q} \setminus \alpha$ و $s' \in \mathbb{Q} \setminus \beta$ را برگزینید. برای هر $r \in \alpha$ و $s \in \beta$، خاصیت (II) می‌دهد $r < r'$ و $s < s'$، پس $r + s < r' + s'$ و در نتیجه $r' + s' \notin \alpha + \beta$ و (I) برقرار است.
  برای (II)، اگر $p = r + s \in \alpha + \beta$ ($r \in \alpha, s \in \beta$) و $q < p$ باشد، آنگاه $q - s < r$، پس بنا بر (II) برای $\alpha$ داریم $q - s \in \alpha$ و بنابراین $q = (q - s) + s \in \alpha + \beta$.
* **(A2) جابه‌جایی:** چون در $\mathbb{Q}$ داریم $r + s = s + r$، مجموعهٔ $\{r + s : r \in \alpha, s \in \beta\}$ با $\{s + r : s \in \beta, r \in \alpha\}$ برابر است، پس $\alpha + \beta = \beta + \alpha$.
* **(A3) شرکت‌پذیری:** چون در $\mathbb{Q}$ داریم $(r + s) + t = r + (s + t)$، داریم $(\alpha + \beta) + \gamma = \{r + s + t : r \in \alpha, s \in \beta, t \in \gamma\} = \alpha + (\beta + \gamma)$.
::::

::::step[گام ۳: برقراری اصل (A4) با عضو صفر جدید 0^\#]{#step-3 uses="step-2" cites="dedekind-cuts-construction-of-r"}
تعریف کنید:
$$
0^\# = \{r \in \mathbb{Q} : r \le 0\}.
$$
این مجموعه عضو $\mathbb{R}^\#$ است زیرا $0 \in 0^\#$، $1 \notin 0^\#$ و $q < p \le 0 \implies q \le 0$. فرض کنید $\alpha \in \mathbb{R}^\#$ دلخواه باشد:

* اگر $r \in \alpha$ و $s \in 0^\#$ باشد، آنگاه $s \le 0$ و پس $r + s \le r$. یا $s = 0$ است (که $r + s = r \in \alpha$ را می‌دهد) یا $s < 0$ است (که $r + s < r$ و بنا بر (II) نتیجهٔ $r + s \in \alpha$ را می‌دهد). پس $\alpha + 0^\# \subseteq \alpha$.
* برعکس، برای هر $r \in \alpha$، از آنجا که $0 \in 0^\#$ است، داریم $r = r + 0 \in \alpha + 0^\#$. پس $\alpha \subseteq \alpha + 0^\#$.

از دو شمول بالا نتیجه می‌شود $\alpha + 0^\# = \alpha$؛ پس (A4) با عضو صفر $0^\#$ برقرار است.
::::

::::step[گام ۴: شکست اصل (A5)]{#step-4 uses="step-3" cites="strategy-reexpressing-negations-and-contradiction"}
عضو زیر را در نظر بگیرید:
$$
\alpha = \{r \in \mathbb{Q} : r < 0\}.
$$
این مجموعه در $\mathbb{R}^\#$ است زیرا $-1 \in \alpha$، $0 \notin \alpha$ و $q < p < 0 \implies q < 0$.

به برهان خلف فرض می‌کنیم عضوی چون $\beta \in \mathbb{R}^\#$ وجود دارد به‌طوری که $\alpha + \beta = 0^\#$.

:::warrant[کران‌دار شدن اعضای beta از بالا]{#warrant-beta-bound}
اگر عضوی چون $q \in \beta$ در $q > 0$ صدق می‌کرد، آنگاه با قرار دادن $r = -q/2 \in \mathbb{Q}$ داشتیم $r < 0$، پس $r \in \alpha$. آنگاه $r + q = q/2 > 0$، یعنی $r + q \in \alpha + \beta$ در حالی که $r + q \notin 0^\#$، که با $\alpha + \beta \subseteq 0^\#$ در تناقض است.
:::

در نتیجه، هر $q \in \beta$ ناگزیر در $q \le 0$ صدق می‌کند. از سوی دیگر، هر $r \in \alpha$ در $r < 0$ صدق می‌کند. بنابراین برای هر $r \in \alpha$ و هر $q \in \beta$:

$$
r + q < 0 + 0 = 0.
$$

به‌ویژه، $0 \notin \alpha + \beta$. اما $0 \in 0^\#$ است، پس $\alpha + \beta \ne 0^\#$ که تناقض است. بنابراین $\alpha$ در $\mathbb{R}^\#$ هیچ وارون جمعی‌ای ندارد و اصل (A5) نقض می‌شود.
::::

:::::

::::::

:::pitfall[خطاهای رایج و حالت‌های مرزی]
1. **به کار بردن $0^* = \{r \in \mathbb{Q} : r < 0\}$ قدیمی به‌عنوان عضو صفر:** در $\mathbb{R}^\#$، مجموعهٔ $0^*$ دیگر عضو همانی جمعی نیست! زیرا $0^\# + 0^* = 0^* \ne 0^\#$، چون جمع هر $r \le 0$ و $s < 0$ اکیداً منفی است و بنابراین $0 \notin 0^\# + 0^*$.
2. **پنداشتن اینکه $\alpha$ تنها عضو بدون وارون است:** در واقع، *هر* عضو $\mathbb{R}^\#$ که بزرگ‌ترین عضو نداشته باشد (از جمله همهٔ بریدگی‌های گنگ و همهٔ بریدگی‌های گویای استاندارد $r^* = \{q \in \mathbb{Q} : q < r\}$) در $\mathbb{R}^\#$ فاقد وارون جمعی است! تنها مجموعه‌های $r^\# = \{q \in \mathbb{Q} : q \le r\}$ ($r \in \mathbb{Q}$) دارای وارون‌اند که برابر $(-r)^\#$ است.
:::

:::remark[نگرش کلان و پیوندها]
حذف خاصیت (III) هر عدد گویا را به دو عضو متمایز در $\mathbb{R}^\#$ دوپاره می‌کند: بریدگی باز $r^* = \{q \in \mathbb{Q} : q < r\}$ و بریدگی بسته $r^\# = \{q \in \mathbb{Q} : q \le r\}$ که $r^* < r^\#$ است و هیچ عضوی اکیداً میان آن دو قرار ندارد.

تحت عمل جمع، $\mathbb{R}^\#$ به یک تکوارهٔ جابه‌جایی تبدیل می‌شود که در آن بریدگی‌های بستهٔ گویای $r^\#$ نقش یکه‌ها را دارند. در مقابل، برای هر بریدگی $\alpha$ بدون ماکزیمم، شرط $\alpha + \beta \subseteq 0^\#$ نتیجه می‌دهد سوپریمم $\alpha + \beta$ یعنی $0$ هرگز درون $\alpha + \beta$ حاصل نشود.

خاصیت (III) در تعریف ددکیند دقیقاً همان چیزی است که هر جفت گویای $\{r^*, r^\#\}$ را به یک بریدگی یگانه فرو می‌کاهد و ساختار گروه جمعی (A5) را بازمی‌گرداند.
:::
