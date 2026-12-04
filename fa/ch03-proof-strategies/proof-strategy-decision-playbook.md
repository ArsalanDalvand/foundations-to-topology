---
uid: MK-3QQRDZ
kind: technique
subtype: proof_strategy
slug: proof-strategy-decision-playbook
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:07fa91f3ce2e"
translators:
  - "process:ai-translator/2.0"
title_fa: راهنمای تصمیم‌گیری استراتژی برهان
title_en: Proof Strategy Decision Playbook
aliases:
  - فلوچارت انتخاب استراتژی برهان
  - راهنمای انتخاب روش اثبات
slogan_fa: انتخاب روش برهان بر اساس صورت منطقی هدف و مفروض‌ها
slogan_en: Selecting proof strategies from logical form of goals and givens
msc_primary: '03B10'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: analyze
bloom_knowledge: metacognitive
dok: 3
sources:
  - velleman-3e#Sec3.7:p162-170
  - velleman-3e#Summary:p453-454
authors:
  - human:arsalan-dalvand
created: '2026-12-03T20:37:01Z'
updated: '2026-12-03T20:37:01Z'
rel_requires:
  - strategy-proof-by-contrapositive
  - strategy-reexpressing-negations-and-contradiction
  - strategy-using-quantified-givens
  - strategy-conjunction-and-biconditional-proofs
  - strategy-disjunction-and-proof-by-cases
  - strategy-existence-and-uniqueness
tags:
  - استراتژی‌های_برهان
  - راهنمای_تصمیم‌گیری
  - جمع‌بندی
---

:::abstract[تکنیک محوری و نشانه‌های فعال‌سازی]
ساخت برهان بر پایهٔ بیرونی‌ترین رابط منطقی یا سور در **هدف** (goal) کنونی هدایت می‌شود و با قواعد استنتاج روی **مفروض‌ها (داده‌ها)** (givens) تکمیل می‌گردد (ولمن، بخش ۳.۷، صص ۱۶۲–۱۷۰؛ خلاصهٔ فنون برهان، صص ۴۵۳–۴۵۴). این راهنما همهٔ استراتژی‌های پایهٔ برهان را در یک نمودار تصمیم‌گیری و دو جدول مرجع یکپارچه می‌کند.
:::

---

## ۱. نمودار محوری تصمیم‌گیری استراتژی برهان

نخست بیرونی‌ترین تعریف موجود در هدف را تنها به اندازه‌ای باز کنید که صورت منطقی سطح بالای آن آشکار شود، سپس شاخهٔ متناظر را دنبال کنید:

```mermaid
flowchart TD
    S["بررسی بیرونی‌ترین صورت منطقی هدف"] --> Q1{"آیا نقیض not P است؟"}
    Q1 -->|بله| A1["بازبیان مثبت یا برهان خلف"]
    Q1 -->|خیر| Q2{"آیا شرطی یا دوشرطی است؟"}
    Q2 -->|بله| A2["برهان مستقیم، عکس نقیض یا دوطرفه"]
    Q2 -->|خیر| Q3{"آیا عطف یا فصل است؟"}
    Q3 -->|بله| A3["تفکیک زیرهدف‌ها، حالت‌بندی یا فرض نقیض P"]
    Q3 -->|خیر| Q4{"آیا سور عمومی، وجودی یا یکتا دارد؟"}
    Q4 -->|بله| A4["عضو دلخواه، ارائهٔ شاهد، یا وجود و یکتایی"]
    Q4 -->|خیر| A5["بررسی مفروض‌ها یا بسط تعریف‌ها"]
    A5 --> A6["راهکار پشتیبان: برهان خلف یا حالت‌بندی فراگیر"]
```

---

## ۲. جدول کامل استراتژی‌های هدف‌محور (ولمن، ص ۴۵۳)

| صورت هدف | استراتژی اصلی برهان | استراتژی جایگزین | یادداشت استراتژی |
| :--- | :--- | :--- | :--- |
| $\neg P$ | بازبیان به صورت گزارهٔ مثبت هم‌ارز | فرض $P$ و استنتاج تناقض | [[strategy-reexpressing-negations-and-contradiction]] |
| $P \to Q$ | فرض $P$ و اثبات $Q$ (برهان مستقیم) | فرض $\neg Q$ و اثبات $\neg P$ (برهان به عکس نقیض) | [[givens-goal-proof-framework]]، [[strategy-proof-by-contrapositive]] |
| $P \land Q$ | اثبات جداگانهٔ $P$ و $Q$ به عنوان دو زیرهدف | — | [[strategy-conjunction-and-biconditional-proofs]] |
| $P \lor Q$ | فرض $\neg P$ و اثبات $Q$ (یا $\neg Q \to P$) | تقسیم به حالت‌های فراگیر و اثبات $P$ یا $Q$ در هر حالت | [[strategy-disjunction-and-proof-by-cases]] |
| $P \leftrightarrow Q$ | اثبات جداگانهٔ $P \to Q$ و $Q \to P$ | زنجیرهٔ هم‌ارزی‌ها یا چرخهٔ $1 \to 2 \to 3 \to 1$ | [[strategy-conjunction-and-biconditional-proofs]] |
| $\forall x\, P(x)$ | انتخاب شیء دلخواه تازهٔ $x$ و اثبات $P(x)$ | — | [[strategy-proving-universal-goals]] |
| $\exists x\, P(x)$ | معرفی شاهد $x$ و اثبات $P(x)$ | استخراج شاهد از مفروض‌ها یا چرک‌نویس استراتژی | [[strategy-proving-existential-goals]] |
| $\exists! x\, P(x)$ | اثبات $\exists x\, P(x)$ و $\forall y \forall z\,((P(y) \land P(z)) \to y = z)$ | اثبات $\exists x\,(P(x) \land \forall y\,(P(y) \to y = x))$ | [[strategy-existence-and-uniqueness]] |

---

## ۳. جدول کامل استراتژی‌های مفروض‌محور (ولمن، ص ۴۵۴)

| صورت مفروض | عمل استنتاجی روی مفروض‌ها | یادداشت استراتژی |
| :--- | :--- | :--- |
| $\neg P$ | بازبیان مثبت، یا اثبات $P$ برای رسیدن به تناقض | [[strategy-reexpressing-negations-and-contradiction]] |
| $P \to Q$ | از $P$ نتیجهٔ $Q$ (قیاس استثنایی)؛ از $\neg Q$ نتیجهٔ $\neg P$ (قیاس دفع) | [[rules-modus-ponens-and-modus-tollens]] |
| $P \land Q$ | تفکیک به دو مفروض جداگانه: $P$ و $Q$ | [[strategy-conjunction-and-biconditional-proofs]] |
| $P \lor Q$ | تفکیک به حالت ۱ ($P$) و حالت ۲ ($Q$)، یا اعمال قیاس فصلی | [[strategy-disjunction-and-proof-by-cases]] |
| $P \leftrightarrow Q$ | تفکیک به دو مفروض شرطی: $P \to Q$ و $Q \to P$ | [[strategy-conjunction-and-biconditional-proofs]] |
| $\forall x\, P(x)$ | جایگذاری هر شیء دلخواه $a$ (مصداق‌گیری عمومی) برای استنتاج $P(a)$ | [[strategy-using-quantified-givens]] |
| $\exists x\, P(x)$ | نام‌گذاری فوری شاهد تازهٔ $x_0$ با $P(x_0)$ (مصداق‌گیری وجودی) | [[strategy-using-quantified-givens]] |
| $\exists! x\, P(x)$ | نام‌گذاری $x_0$ با $P(x_0)$ و استفاده از $\forall y\,(P(y) \to y = x_0)$ | [[strategy-existence-and-uniqueness]] |

دو **تکنیک پشتیبان همگانی** (ولمن، ص ۴۵۴) برای *هر* هدفی فارغ از صورت منطقی آن به کار می‌آیند: **برهان خلف** (proof by contradiction؛ فرض نقیض هدف و استنتاج تناقض) و **برهان با بررسی حالت‌ها** (proof by cases؛ معرفی افرازی فراگیر از حالت‌ها و اثبات هدف در هر حالت).

---

## ۴. ترکیب استراتژی‌ها در برهان‌های چندگامه (ولمن، بخش ۳.۷، صص ۱۶۲–۱۷۰)

برهان‌های واقعی ریاضی چند استراتژی از جدول‌های بالا را به هم زنجیر می‌کنند و در عین حال نیازمند انتخاب‌های خلاقانه برای شاهدهای وجودی، مصداق‌گیری‌های عمومی یا حالت‌بندی‌ها هستند:

* **قضیهٔ ۳.۷.۱ (صص ۱۶۳–۱۶۴):** اگر $n > 1$ مرکب باشد ($n = ab$)، آنگاه $2^n - 1$ نیز مرکب است. هر دو نقیض («اول نیست») را به صورت گزارهٔ وجودی بازبیان می‌کند، $a$ و $b$ را مصداق‌گیری می‌نماید و شاهدهای $x = 2^b - 1$ و $y = 1 + 2^b + \dots + 2^{(a-1)b}$ را ارائه می‌دهد.
* **قضیهٔ ۳.۷.۲ (صص ۱۶۴–۱۶۵):** بی‌شمار عدد اول وجود دارد. از برهان خلف و مصداق‌گیری وجودی فهرست متناهی اعداد اول $p_1, \dots, p_n$ بهره می‌برد، عدد $m = p_1 \cdots p_n + 1$ را می‌سازد و با حالت‌بندی ($m$ اول در برابر $m$ حاصل‌ضرب اعداد اول) برهان را می‌بندد.
* **قضیهٔ ۳.۷.۳ (ص ۱۶۶):** برای هر عدد صحیح مثبت $n$، دنباله‌ای از $n$ عدد صحیح مثبت متوالی بدون هیچ عدد اول وجود دارد. این برهان $\forall n > 0$ ($n$ دلخواه)، $\exists x > 0$ (شاهد $x = (n+1)! + 2$) و $\forall i$ ($0 \le i \le n - 1$) را ترکیب می‌کند تا $x + i$ را بر $i + 2$ تجزیه کند.
* **مثال ۳.۷.۴ (صص ۱۶۶–۱۶۸):** یکتایی بزرگ‌ترین کران پایین $m = 2$ برای $x^2 + 2x + 3$. برای وجود، مربع کامل $(x + 1)^2 + 2 \ge 2$ می‌سازد، برای خاصیت دوم $x = -1$ را مصداق‌گیری می‌کند، و برای یکتایی از مصداق‌گیری متقابل $m_1$ و $m_2$ استفاده می‌کند.
* **مثال ۳.۷.۵ (صص ۱۶۹–۱۷۰):** اثبات حد $\lim_{x \to 3} (2x^2 - 5x - 3)/(x - 3) = 7$. ساختار $\forall \varepsilon > 0\,\exists \delta > 0\,\forall x$ را می‌گشاید، در چرک‌نویس استراتژی $(2x+1)(x-3)/(x-3) - 7 = 2(x-3)$ را تجزیه می‌کند و $\delta = \varepsilon / 2$ را برمی‌گزیند.

---

## ۵. مرزهای اعتبار و دام‌های رایج

:::warning[هنگامی که انتخاب مکانیکی استراتژی بسنده نیست]
1. **بسط زودهنگام تعریف‌ها:** تنها بیرونی‌ترین رابط یا تعریفی را باز کنید که برای حرکت بعدی لازم است؛ بسط شتاب‌زده جدول مفروض‌ها و هدف را شلوغ می‌کند (ولمن، ص ۱۲۲).
2. **گلوگاه‌های خلاقانه:** انتخاب شاهد برای $\exists x\, P(x)$، انتخاب مقدار مناسب برای جایگذاری در $\forall x\, P(x)$، و کشف حالت‌بندی‌های غیربدیهی نیازمند آزمایش در چرک‌نویس استراتژی در کنار منطق است (ولمن، ص ۱۶۳).
3. **دامنه و برخورد نام متغیرها:** هنگام تودرتو شدن چند استراتژی، تازگی متغیرها و دامنهٔ زیربرهان‌ها را به دقت ردیابی کنید؛ نک. [[pitfall-variable-reuse-and-proof-scope|دام استفادهٔ مجدد از متغیر و دامنهٔ برهان]].
:::
