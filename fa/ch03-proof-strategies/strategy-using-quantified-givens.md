---
uid: MK-7P4473
kind: technique
subtype: proof_strategy
slug: strategy-using-quantified-givens
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:fd054cc108c0"
translators:
  - "process:ai-translator/2.0"
title_fa: استراتژی استفاده از مفروض‌های سوری
title_en: Using Quantified Givens Strategy
aliases: []
slogan_fa: نمونه‌سازی از سور عمومی و معرفی متغیر تازه از سور وجودی
slogan_en: Instantiating universal givens and naming existential witnesses
msc_primary: '03B10'
tracks:
- pure_university
- cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: apply
bloom_knowledge: procedural
dok: 2
sources:
- velleman-3e#Sec3.3:p120-127
authors:
- human:arsalan-dalvand
created: '2026-12-03T20:37:01Z'
updated: '2026-12-03T20:37:01Z'
rel_requires:
- universal-quantifier
- existential-quantifier
- strategy-proving-universal-goals
tags:
- استراتژی‌های_برهان
- نمونه‌سازی_عمومی
- نمونه‌سازی_وجودی
- proof-strategies
- universal-instantiation
- existential-instantiation
---

:::abstract[ایدهٔ اصلی و زمان کاربرد]
هنگامی که یک گزارهٔ سوری در میان **مفروض‌ها** (givens) ظاهر می‌شود، نقش‌های $\forall$ و $\exists$ نسبت به هدف‌ها وارونه می‌گردد (وِلمن، §۳.۳، ص ۱۲۰–۱۲۱). مفروض $\exists x\, P(x)$ اجازه می‌دهد بی‌درنگ شیئی مانند $x_0$ را که در $P(x_0)$ صدق می‌کند نام‌گذاری کنید بی‌آنکه مقدارش را برگزینید (**نمونه‌سازی وجودی**؛ existential instantiation)، در حالی که مفروض $\forall x\, P(x)$ به شما امکان می‌دهد *هر* شیء دلخواهی مانند $a$ را جایگذاری کنید و $P(a)$ را نتیجه بگیرید (**نمونه‌سازی عمومی**؛ universal instantiation).
:::

---

## ۱. نمونه‌سازی وجودی در برابر نمونه‌سازی عمومی

### نمونه‌سازی وجودی (مفروض $\exists x\, P(x)$)

اگر $\exists x\, P(x)$ در میان مفروض‌ها باشد ([[existential-quantifier|سور وجودی]])، نام متغیری **تازه و استفاده‌نشده** مانند $x_0$ را برای شیئی که $P(x_0)$ را درست می‌کند معرفی نمایید و $P(x_0)$ را به مفروض‌ها بیفزایید (وِلمن، §۳.۳، ص ۱۲۰). شما نمی‌توانید مقدار $x_0$ را انتخاب کنید یا چیزی فراتر از $P(x_0)$ دربارهٔ آن فرض نمایید.

* **قاعدهٔ زمان‌بندی:** نمونه‌سازی وجودی را **بی‌درنگ** انجام دهید — «اگر می‌دانید چیزی وجود دارد، برایش نامی بگذارید» (وِلمن، §۳.۳، ص ۱۲۱).

### نمونه‌سازی عمومی (مفروض $\forall x\, P(x)$)

اگر $\forall x\, P(x)$ در میان مفروض‌ها باشد ([[universal-quantifier|سور عمومی]])، می‌توانید **هر** شیء $a$ را که پیش‌تر در بحث وارد شده به جای $x$ بگذارید و $P(a)$ را استنتاج کنید (وِلمن، §۳.۳، ص ۱۲۱).

* **قاعدهٔ زمان‌بندی:** صبر کنید تا شیء کارآمدی مانند $a$ در برهان پدیدار شود. برای گزارهٔ عمومی-شرطی $\forall x\,(P(x) \to Q(x))$، در انتظار $a$-ای بمانید که در $P(a)$ یا $\neg Q(a)$ صدق کند و سپس [[rules-modus-ponens-and-modus-tollens|قواعد قیاس استثنایی و قیاس دفع]] را به کار ببرید.

### جمع‌بندی نقش‌های سورها

| صورت | نقش | چه کسی شیء را برمی‌گزیند؟ | نیاز به متغیر تازه؟ | زمان‌بندی |
| :--- | :--- | :--- | :--- | :--- |
| $\forall x\, P(x)$ | هدف | حریف ($x$ دلخواه) | آری ($x$ تازه) | بی‌درنگ |
| $\exists x\, P(x)$ | هدف | شما (انتخاب شاهد) | آری (در صورت نام‌گذاری) | پس از یافتن شاهد |
| $\exists x\, P(x)$ | مفروض | حریف (نمونه‌سازی وجودی) | **آری ($x_0$ اکیداً تازه)** | **بی‌درنگ** |
| $\forall x\, P(x)$ | مفروض | شما (نمونه‌سازی عمومی) | خیر (جایگذاری هر $a$) | در انتظار $a$ کارآمد |

**انضباط متغیرها (وِلمن، §۳.۳، ص ۱۲۳–۱۲۴):** همواره هر متغیر را پیش از به‌کارگیری به عنوان متغیر آزاد معرفی کنید و پیوسته مراقب نوع ریاضی آن (عدد، مجموعه یا خانوادهٔ مجموعه‌ها) باشید.

---

## ۲. مثال‌های حل‌شده از وِلمن

### مثال ۳.۳.۴: همراهی نمونه‌سازی وجودی و عمومی (وِلمن، §۳.۳، ص ۱۲۱–۱۲۳)

**قضیه.** فرض کنید $\mathcal{F}$ و $\mathcal{G}$ دو خانواده از مجموعه‌ها باشند و $\mathcal{F} \cap \mathcal{G} \neq \emptyset$. آنگاه $\bigcap \mathcal{F} \subseteq \bigcup \mathcal{G}$.

**چرک‌نویس استراتژی.** فرض کنید $x \in \bigcap \mathcal{F}$ دلخواه باشد؛ هدف ما $x \in \bigcup \mathcal{G}$ است، یعنی $\exists A \in \mathcal{G}\,(x \in A)$ ([[union-and-intersection-of-a-family|اجتماع و اشتراک یک خانواده از مجموعه‌ها]]). باز کردن مفروض‌ها گزاره‌های $\exists A\,(A \in \mathcal{F} \cap \mathcal{G})$ و $\forall A \in \mathcal{F}\,(x \in A)$ را به دست می‌دهد. اجرای بی‌درنگ نمونه‌سازی وجودی، مجموعهٔ $A_0 \in \mathcal{F} \cap \mathcal{G}$ را نام‌گذاری می‌کند:

::::split
:::pane[مفروض‌ها پس از نمونه‌سازی وجودی]
* $A_0 \in \mathcal{F}$ و $A_0 \in \mathcal{G}$
* $\forall A \in \mathcal{F}\,(x \in A)$
* *(با نمونه‌سازی عمومی به ازای $A = A_0$):* $x \in A_0$
:::

:::pane[هدف]
* $\exists A \in \mathcal{G}\,(x \in A)$
* *(شاهد: $A = A_0$)*
:::
::::

**برهان.** فرض کنید $x \in \bigcap \mathcal{F}$. چون $\mathcal{F} \cap \mathcal{G} \neq \emptyset$، می‌توانیم عضوی مانند $A_0$ از $\mathcal{F} \cap \mathcal{G}$ برگزینیم. بنابراین $A_0 \in \mathcal{F}$ و $A_0 \in \mathcal{G}$. از آنجا که $x \in \bigcap \mathcal{F}$ و $A_0 \in \mathcal{F}$، نتیجه می‌شود $x \in A_0$. چون همچنین می‌دانیم $A_0 \in \mathcal{G}$، نتیجه می‌گیریم $x \in \bigcup \mathcal{G}$. $\blacksquare$

### تعریف ۳.۳.۶ و قضیهٔ ۳.۳.۷: دو نمونه‌سازی وجودیِ متمایز (وِلمن، §۳.۳، ص ۱۲۶–۱۲۷)

برای اعداد صحیح $x$ و $y$، می‌گوییم **$x$ عدد $y$ را عاد می‌کند** (divides) و می‌نویسیم $x \mid y$ هرگاه $\exists k \in \mathbb{Z}\,(kx = y)$ (و $x \nmid y$ یعنی $x$ عدد $y$ را عاد نمی‌کند).

**قضیهٔ ۳.۳.۷.** برای همهٔ اعداد صحیح $a$، $b$ و $c$، اگر $a \mid b$ و $b \mid c$ آنگاه $a \mid c$.

**برهان.** فرض کنید $a$، $b$ و $c$ اعداد صحیح دلخواهی باشند و $a \mid b$ و $b \mid c$. چون $a \mid b$، عدد صحیحی مانند $m$ وجود دارد که $ma = b$. به‌طور مشابه، چون $b \mid c$، عدد صحیحی مانند $n$ وجود دارد که $nb = c$. بنابراین $c = nb = nma$؛ و از آنجا که $nm$ عددی صحیح است، نتیجه می‌شود $a \mid c$. $\blacksquare$

توجه کنید که هر دو گزارهٔ $a \mid b$ و $b \mid c$ با متغیر مقید $k$ تعریف شده‌اند، اما نمونه‌سازی وجودی **دو متغیر تازه و متمایز** $m$ و $n$ معرفی می‌کند تا هرگز به اشتباه دو خارج‌قسمت را برابر فرض نکنیم.

---

## ۳. مرزهای کاربرد و دام‌های رایج

:::warning[هرگز هنگام نمونه‌سازی وجودی نام متغیر را تکرار نکنید]
* **تداخل متغیر صحت برهان را ویران می‌کند:** در قضیهٔ ۳.۳.۷، اگر هر دو شاهد را $k$ می‌نامیدیم، ادعای بی‌دلیل $ka = b$ و $kb = c$ با *همان* $k$ پیش می‌آمد (بنگرید به [[pitfall-variable-reuse-and-proof-scope|دام بازاستفاده از متغیر و دامنهٔ برهان]]).
* **مفروض وجودی را با هدف وجودی اشتباه نگیرید:** در مفروض $\exists x\, P(x)$ نمی‌توانید مقدار $x_0$ را انتخاب کنید (مثلاً $x_0 = 1$ بگذارید)؛ تنها یک $x_0$ نامشخصِ صادق در $P(x_0)$ در اختیار دارید. برگزیدن شاهد مشخص منحصراً به [[strategy-proving-existential-goals|استراتژی اثبات هدف‌های وجودی]] تعلق دارد.
:::
