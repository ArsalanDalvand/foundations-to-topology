---
uid: MK-1SC03Z
kind: concept
subtype: role_concept
slug: nested-quantifiers-and-order
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:7fedff402212"
translators:
  - "process:ai-translator/2.0"
title_fa: سورهای تودرتو و ترتیب آن‌ها
title_en: Nested Quantifiers and Order
aliases: []
slogan_fa: 'خوانش گام‌به‌گام سورهای تودرتو و اثر جابه‌جایی ترتیب سورهای هم‌نوع و ناهم‌نوع'
slogan_en: 'Reading nested quantifiers step by step and when quantifier order changes meaning'
msc_primary: '03B10'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: analyze
bloom_knowledge: conceptual
dok: 3
sources:
  - velleman-3e#Sec2.1:p61-66
  - velleman-3e#Sec2.2:p70-71
authors:
  - human:arsalan-dalvand
created: '2026-12-03T20:26:09Z'
updated: '2026-12-03T20:26:09Z'
rel_requires:
  - universal-quantifier
  - existential-quantifier
tags:
  - منطق_سوری
  - سورهای_تودرتو
  - ترتیب_سورها
  - quantificational-logic
  - nested-quantifiers
  - quantifier-order
---

:::abstract[انگیزه و شهود]
گزاره‌های مربوط به رابطه‌های میان دو یا چند شیء—مانند وارون جمعی، ترتیب یا حد—به چند سور نیاز دارند. خواندن **سورهای تودرتو** (nested quantifiers) از بیرون به درون، گام‌به‌گام، عدم تقارنی اساسی را آشکار می‌کند: جابه‌جا کردن دو سور هم‌نوع معنا را حفظ می‌کند، اما جابه‌جا کردن $\forall$ و $\exists$ می‌تواند گزاره‌ای درست را به گزاره‌ای نادرست تبدیل کند (وِلمن، §۲.۱، ص ۶۳–۶۶؛ §۲.۲، ص ۷۰–۷۱).
:::

---

## ۱. خوانش سورهای تودرتو و قواعد ترتیب

:::definition[سورهای تودرتو و قواعد جابه‌جایی]{#definition}
فرض کنید $P(x, y)$ گزاره‌نمایی روی دامنهٔ سخن $U$ باشد. یک فرمول دارای سورهای تودرتو از چپ به راست و سوربه‌سور ارزیابی می‌شود:

1. **ترتیب ناهم‌نوع ($\forall x \exists y$ در برابر $\exists y \forall x$):** در :cloze[$\forall x \exists y\, P(x, y)$]{hint="مقدار y می‌تواند به x انتخاب‌شده وابسته باشد"}، برای هر $x \in U$ عضوی چون $y \in U$ (که ممکن است با تغییر $x$ عوض شود) وجود دارد تا $P(x, y)$ درست شود. اما در :cloze[$\exists y \forall x\, P(x, y)$]{hint="یک y ثابت باید برای همهٔ xها کار کند"}، یک عضو ثابتِ یگانه $y \in U$ باید $P(x, y)$ را به ازای همهٔ $x \in U$ درست کند. بنابراین سورهای ناهم‌نوع به‌طور کلی **جابه‌جایی‌پذیر نیستند**.
2. **جابه‌جایی سورهای هم‌نوع (وِلمن، §۲.۲، ص ۷۰–۷۱):** دو سور مجاورِ هم‌نوع همواره با یکدیگر جابه‌جا می‌شوند:
   $$
   \forall x \forall y\, P(x, y) \equiv \forall y \forall x\, P(x, y), \qquad
   \exists x \exists y\, P(x, y) \equiv \exists y \exists x\, P(x, y).
   $$
3. **قرارداد عدم الزام به تمایز (وِلمن، ص ۷۱):** گفتن «برای هر $x$ و $y$» یا «$x$ و $y$ای وجود دارند» حالت $x = y$ را کنار **نمی‌گذارد**. برای تحمیل متمایز بودن دو شیء، باید شرط $x \neq y$ را به‌صراحت افزود.
:::

---

## ۲. تقابل محوری ترتیب سورها در وِلمن (ص ۶۳–۶۵)

روی مجموعهٔ اعداد حقیقی $\mathbb{R}$، دو گزارهٔ $\forall x \exists y\,(x + y = 5)$ و $\exists y \forall x\,(x + y = 5)$ را مقایسه کنید:

* **$\forall x \exists y\,(x + y = 5)$ درست است:** برای $x = 2$ مقدار $y = 3$ و برای $x = 7$ مقدار $y = -2$ را برمی‌گزینیم؛ به‌طور کلی $y = 5 - x$ به $x$ وابسته است.
* **$\exists y \forall x\,(x + y = 5)$ نادرست است:** اگر $y = 4$ باشد، معادلهٔ $x + 4 = 5$ تنها برای $x = 1$ برقرار است و برای $y = 9$ تنها برای $x = -4$. هیچ $y$ واحدی نیست که به ازای همهٔ $x \in \mathbb{R}$ در $x + y = 5$ صدق کند.

روی مجموعهٔ انسان‌ها با گزاره‌نمای $L(x, y)$ به معنای «$x$ شخص $y$ را دوست دارد»، گزارهٔ $\forall x \exists y\, L(x, y)$ می‌گوید «هرکس کسی را دوست دارد»، در حالی که $\exists y \forall x\, L(x, y)$ می‌گوید «کسی هست که همه او را دوست دارند» (وِلمن، ص ۶۵). این تقابل را به‌صورت هندسی در [[quantifier-order-interactive-lab|آزمایشگاه تعاملی ترتیب سورها]] بیازمایید.

---

## ۳. مقایسهٔ حل‌شده: شش ترتیب برای $x < y$ (وِلمن، مثال ۲.۱.۴، ص ۶۵–۶۶)

مطابق قرارداد دورهٔ ما $\mathbb{N} = \{1, 2, 3, \dots\}$ است؛ اما دامنهٔ وِلمن در مثال ۲.۱.۴ مجموعهٔ $\mathbb{N}_0 = \{0, 1, 2, \dots\}$ است که در آن $0$ کوچک‌ترین عضو است (روی $\mathbb{N}$ عدد $1$ دقیقاً همین نقش کوچک‌ترین عضو را دارد و ارزش راستی هر شش گزاره یکسان می‌ماند):

| فرمول (روی $\mathbb{N}_0$) | معنا | ارزش راستی | دلیل (وِلمن، ص ۶۵–۶۶) |
| :--- | :--- | :---: | :--- |
| $\forall x \exists y\,(x < y)$ | هر $x$ عضوی بزرگ‌تر از خود دارد | **درست** | کافی است $y = x + 1$ بگیرید |
| $\exists y \forall x\,(x < y)$ | عضوی از همهٔ $x$ها بزرگ‌تر است | **نادرست** | بزرگ‌ترین عضو وجود ندارد |
| $\exists x \forall y\,(x < y)$ | عضوی اکیداً از همهٔ $y$ها کوچک‌تر است | **نادرست** | در $y = x$ نقض می‌شود (حتی برای $x = 0$، رابطهٔ $0 < 0$ نادرست است) |
| $\forall y \exists x\,(x < y)$ | هر $y$ عضوی کوچک‌تر از خود دارد | **نادرست** | در کوچک‌ترین عضو $y = 0$ نقض می‌شود |
| $\exists x \exists y\,(x < y)$ | دست‌کم یک جفت با $x < y$ وجود دارد | **درست** | هر $x$ با $y = x + 1$ شاهد است |
| $\forall x \forall y\,(x < y)$ | هر جفت در $x < y$ صدق می‌کند | **نادرست** | هرگاه $x \ge y$ باشد نقض می‌شود |

:::question[مثال ساخت یادگیرنده]
در ردیف چهارم جدول بالا، دامنهٔ سخن را از $\mathbb{N}_0$ به $\mathbb{Z}$ تغییر دهید: آیا $\forall y \exists x\,(x < y)$ درست می‌شود یا همچنان نادرست می‌ماند؟ چرا؟
:::
