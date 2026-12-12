---
uid: MK-0EK6JE
kind: problem
subtype: university_proof
slug: rudin-ch1-ex-11
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:a7331c9ee2ed"
translators:
  - "process:ai-translator/2.0"
title_fa: «تمرین ۱.۱۱ رودین — تجزیهٔ قطبی در C و تحلیل یکتایی»
title_en: "Rudin Ex. 1.11 — Polar Decomposition in C and Uniqueness"
slogan_fa: هر عدد مختلط به صورت z = rw با r >= 0 و |w| = 1 نوشته می‌شود؛ r همواره یکتاست اما w برای z = 0 دلخواه است
slogan_en: Every complex number factors as z = rw with r >= 0 and |w| = 1; r = |z| is always unique, while w fails uniqueness at z = 0.
msc_primary: '26A03'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: evaluate
bloom_knowledge: conceptual
dok: 3
sources:
  - rudin-pma-3e#Ch1.Ex11:p23
authors:
  - human:arsalan-dalvand
created: '2026-12-04T12:00:00Z'
updated: '2026-12-04T12:00:00Z'
rel_requires:
  - complex-field-and-modulus
rel_applies_theorem:
  - complex-field-and-modulus
rel_uses_technique:
  - strategy-disjunction-and-proof-by-cases
  - strategy-existence-and-uniqueness
tags:
  - اعداد_مختلط
  - تجزیه_قطبی
  - یکتایی
  - رودین
---

:::question[تمرین ۱.۱۱ — نمایش قطبی z = rw و یکتایی]{#problem}
اگر :hyp[$z$ یک عدد مختلط باشد]{#H1}، ثابت کنید عددی حقیقی مانند $r \ge 0$ و عدد مختلطی مانند $w$ با $|w| = 1$ وجود دارند به طوری که $z = rw$. آیا $w$ و $r$ همواره به‌طور یکتا برحسب $z$ تعیین می‌شوند؟
:::

:::hint[راهنمایی ۱: صورت‌بندی و چیدمان]{#tier-1 tier=1 foldable}
برهان وجود را به دو حالت $z \neq 0$ و $z = 0$ تقسیم کنید. وقتی $z \neq 0$ باشد، چه انتخاب‌های طبیعی برای $r$ و $w$ عدد $z$ را به دایرهٔ یکه $\{w \in \mathbb{C} \mid |w| = 1\}$ هنجار می‌کنند؟
:::

:::hint[راهنمایی ۲: ایدهٔ کلیدی و ابزارها]{#tier-2 tier=2 foldable}
از ضرب‌پذیری قدر مطلق (قضیهٔ ۱.۳۳(پ) در [[complex-field-and-modulus|میدان مختلط و قدر مطلق]]) بهره بگیرید. اگر $z = rw$ با $r \ge 0$ و $|w| = 1$ باشد، گرفتن قدر مطلق از دو طرف می‌دهد $|z| = r|w| = r$ که مقدار $r$ را بی‌قیدوشرط تثبیت می‌کند!
:::

:::hint[راهنمایی ۳: اسکلت برهان]{#tier-3 tier=3 foldable}
1. **وجود برای $z \neq 0$:** قرار دهید $r = |z| > 0$ و $w = z/|z|$. درستی $z = rw$ و $|w| = 1$ را بررسی کنید.
2. **وجود برای $z = 0$:** قرار دهید $r = 0$ و $w = 1$ (زیرا $|1| = 1$ و $0 \cdot 1 = 0$).
3. **یکتایی $r$:** از $z = rw$، $r \ge 0$ و $|w| = 1$ نتیجه بگیرید $|z| = r$ برای *هر* $z \in \mathbb{C}$ (از جمله $z = 0$).
4. **یکتایی $w$:** نشان دهید برای $z \neq 0$ مقدار $w = z/|z|$ یکتاست، در حالی که برای $z = 0$ *هر* $w \in \mathbb{C}$ با $|w| = 1$ در $0 = 0 \cdot w$ صدق می‌کند.
:::

::::::solution[راه‌حل کامل و استوار]{#solution foldable}

:::tip[جرقهٔ کلیدی]
برای هر $z \neq 0$، تقسیم $z$ بر اندازهٔ خودش یعنی $r = |z|$ آن را روی دایرهٔ یکه تصویر می‌کند؛ اما برای $z = 0$ همچنان $r = 0$ یکتا می‌ماند در حالی که هر $w$ یکه صدق می‌کند.
:::

:::::proof[وجود و بررسی حالت‌به‌حالت یکتایی تجزیهٔ قطبی]

::::step[گام ۱: اثبات وجود در حالتی که z ناصفر است]{uses="H1" cites="complex-field-and-modulus,strategy-disjunction-and-proof-by-cases"}
فرض کنید $z \neq 0$. بنا بر قضیهٔ ۱.۳۳(الف) در [[complex-field-and-modulus|میدان مختلط و قدر مطلق]]، داریم $r = |z| > 0$ (پس $r \ge 0$ و $r \neq 0$). چون $r \in \mathbb{R} \subseteq \mathbb{C}$ ناصفر است، وارون ضربی $1/r$ در $\mathbb{C}$ وجود دارد و می‌توانیم قرار دهیم:
$$
w = \frac{z}{r} = \frac{z}{|z|}.
$$
آنگاه $rw = |z| \cdot \frac{z}{|z|} = z$، و بنا بر قضیهٔ ۱.۳۳(پ) همراه با $|1/r| = 1/r$ (زیرا $r > 0$)،
$$
|w| = \left|\frac{1}{r} \cdot z\right| = \left|\frac{1}{r}\right| |z| = \frac{1}{|z|} |z| = 1.
$$
::::

::::step[گام ۲: اثبات وجود در حالتی که z = 0 است]{uses="H1" cites="complex-field-and-modulus"}
فرض کنید $z = 0$. قرار دهید $r = 0 \ge 0$ و $w = 1$. آنگاه $|w| = |1| = 1$ و $rw = 0 \cdot 1 = 0 = z$. پس وجود برای هر $z \in \mathbb{C}$ برقرار است.
::::

::::step[گام ۳: تعیین یکتایی r برای همهٔ z]{uses="H1" cites="complex-field-and-modulus,strategy-existence-and-uniqueness"}
**پاسخ به پرسش یکتایی:** مقدار $r$ **همواره به‌طور یکتا** با $z$ تعیین می‌شود (یعنی $r = |z|$)، در حالی که $w$ به‌طور یکتا تعیین می‌شود **اگر و تنها اگر $z \neq 0$**.

در واقع، فرض کنید $z = rw$ با $r \ge 0$ و $|w| = 1$. با گرفتن قدر مطلق از دو طرف و به کار بردن قضیهٔ ۱.۳۳(پ) در [[complex-field-and-modulus|میدان مختلط و قدر مطلق]]، به دست می‌آوریم:
$$
|z| = |rw| = |r| \cdot |w| = r \cdot 1 = r,
$$
که در آن $|r| = r$ است زیرا $r \ge 0$. پس $r = |z|$ برای *هر* $z \in \mathbb{C}$، از جمله $z = 0$ (که $r = |0| = 0$ می‌شود)، به‌طور یکتا تعیین می‌شود.
::::

::::step[گام ۴: تعیین یکتایی w به تفکیک حالت‌ها]{uses="H1" cites="field-axioms-and-arithmetic-props,strategy-disjunction-and-proof-by-cases"}
* **حالت ۱ ($z \neq 0$):** بنا بر گام ۳، داریم $r = |z| > 0$، پس $r$ وارون‌پذیر است. ضرب کردن $z = rw$ در $1/r$ به‌طور یکتا نتیجه می‌دهد:
  $$
  w = \frac{z}{r} = \frac{z}{|z|}.
  $$
  بنابراین وقتی $z \neq 0$ باشد، هم $r$ و هم $w$ به‌طور یکتا تعیین می‌شوند.
* **حالت ۲ ($z = 0$):** بنا بر گام ۳، داریم $r = 0$. برای *هر* عدد مختلط $w$ با $|w| = 1$ (مثلاً $w = 1$، $w = i$ یا $w = -1$)، بنا بر گزارهٔ ۱.۱۶(الف) در [[field-axioms-and-arithmetic-props|اصول موضوع میدان]] داریم:
  $$
  0 \cdot w = 0 = z.
  $$
  چون $1 \neq i$ است (و بی‌شمار $w$ در $|w| = 1$ صدق می‌کنند)، $w$ در حالت $z = 0$ **یکتا نیست**. $\blacksquare$

:::warrant[چرا شرط روی r باید r >= 0 باشد و نه r > 0؟]
توجه کنید اگر به‌جای $r \ge 0$ شرط اکید $r > 0$ قرار داده می‌شد، برای $z = 0$ اصلاً هیچ نمایش $z = rw$ با $|w| = 1$ وجود نمی‌داشت، زیرا $|rw| = r|w| = r > 0$ مانع از $rw = 0$ می‌شد. پذیرفتن $r \ge 0$ برقراری وجود را روی تمام $\mathbb{C}$ تضمین می‌کند و تباهیدگی در $z = 0$ را یکسره به یکتایی‌نداشتن $w$ منتقل می‌سازد.
:::
::::

:::::

::::::

:::pitfall[خطاهای رایج و حالت‌های مرزی]
1. **تقسیم بر $|z|$ بدون جدا کردن $z = 0$:** تعریف مستقیم $w = z/|z|$ هنگامی که $z = 0$ باشد به دلیل تعریف‌نشده بودن $1/|0|$ فرو می‌پاشد.
2. **ادعای اینکه «در $z = 0$ نه $r$ یکتاست و نه $w$»:** حتی در $z = 0$ نیز ضریب شعاعی $r = |0| = 0$ *یکتاست*؛ تنها جهت یکهٔ $w$ یکتایی خود را از دست می‌دهد.
3. **خواندن $r > 0$ به‌جای $r \ge 0$:** در برخی نسخه‌های بازخوانی‌شده (OCR) از کتاب رودین، خط افقی زیر $\ge$ حذف شده و $r > 0$ چاپ می‌شود. با $r > 0$ وجود برای $z = 0$ نقض می‌شود؛ فرض اصلی رودین $r \ge 0$ است.
:::

:::remark[نگرش کلان و پیوندها]
نوشتن $z = rw$ با $r = |z|$ و $|w| = 1$ صورتِ بدونِ مختصاتِ نمایش قطبی در $\mathbb{C} \cong \mathbb{R}^2$ است که رودین آن را در فصل اول، پیش از ساختن تابع نمایی $e^{i\theta}$ و آرگومان $\theta$ در فصل هشتم، معرفی می‌کند. یکتا نبودن $w$ در $z = 0$ بازتاب این واقعیت هندسی بنیادین است که مبدأ شعاع خوش‌تعریف $r = 0$ دارد اما زاویهٔ جهت خوش‌تعریفی ندارد.
:::
