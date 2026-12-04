---
uid: MK-X6DWYE
kind: technique
subtype: proof_strategy
slug: strategy-existence-and-uniqueness
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:87f07f96074b"
translators:
  - "process:ai-translator/2.0"
title_fa: استراتژی برهان وجود و یکتایی
title_en: Existence and Uniqueness Proof Strategy
aliases:
  - اثبات وجود و یکتایی
  - سور وجودی یکتا
slogan_fa: اثبات وجود شاهد و نشان دادن یکتا بودن آن
slogan_en: Proving existence and uniqueness in two distinct parts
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
  - velleman-3e#Sec3.6:p153-160
authors:
  - human:arsalan-dalvand
created: '2026-12-03T20:37:01Z'
updated: '2026-12-03T20:37:01Z'
rel_requires:
  - existential-quantifier
  - strategy-proving-existential-goals
  - strategy-proving-universal-goals
tags:
  - استراتژی‌های_برهان
  - وجود_و_یکتایی
  - سورها
---

:::abstract[تکنیک محوری و نشانه‌های فعال‌سازی]
هدفی به صورت $\exists! x\, P(x)$ («یک $x$ یکتا وجود دارد به طوری که $P(x)$») هم‌زمان ادعا می‌کند که دست‌کم یک شاهد در $P$ صدق می‌کند و هیچ دو شیء متمایزی چنین نیستند. ولمن در بخش ۳.۶ (صص ۱۵۳–۱۶۰) دو الگوی استاندارد برهان برای **وجود و یکتایی** (existence and uniqueness) در $\exists! x\, P(x)$ و یک قاعده برای استفاده از مفروض $\exists! x\, P(x)$ ارائه می‌دهد.
:::

---

## ۱. سه صورت هم‌ارز از $\exists! x\, P(x)$ (مثال ۳.۶.۱، صص ۱۵۳–۱۵۶)

با آغاز از تعریف $\exists x\,(P(x) \land \neg \exists y\,(P(y) \land y \neq x))$ و راندن نقیض به درون با [[quantifier-negation-laws|قوانین نقیض سور]]، [[de-morgans-and-algebraic-logic-laws|قوانین دمورگان و جبر منطق]] و [[conditional-laws|قوانین شرطی]]، به فرمول $\exists x\,(P(x) \land \forall y\,(P(y) \to y = x))$ می‌رسیم.

**مثال ۳.۶.۱ (ولمن، صص ۱۵۴–۱۵۶).** سه فرمول زیر هم‌ارز منطقی هستند:

1. $\exists x\,(P(x) \land \forall y\,(P(y) \to y = x))$.
2. $\exists x \forall y\,(P(y) \leftrightarrow y = x)$.
3. $\exists x\, P(x) \land \forall y \forall z\,((P(y) \land P(z)) \to y = z)$.

ولمن این هم‌ارزی را با **میان‌بُر چرخه‌ای** (cyclic shortcut) یعنی $1 \to 2$، $2 \to 3$ و $3 \to 1$ ثابت می‌کند (سه برهان شرطی به جای شش برهان):

* **$1 \to 2$:** شاهد $x_0$ را با $P(x_0)$ و $\forall y\,(P(y) \to y = x_0)$ مصداق‌گیری می‌کنیم. برای هر $y$ دلخواه، $P(y) \to y = x_0$ مفروض است و $y = x_0 \to P(y)$ از $P(x_0)$ نتیجه می‌شود.
* **$2 \to 3$:** شاهد $x_0$ را با $\forall y\,(P(y) \leftrightarrow y = x_0)$ مصداق‌گیری می‌کنیم. قرار دادن $y = x_0$ نتیجهٔ $P(x_0)$ را می‌دهد که $\exists x\, P(x)$ را ثابت می‌کند. اگر $P(y)$ و $P(z)$ برقرار باشند، آنگاه $y = x_0$ و $z = x_0$، پس $y = z$.
* **$3 \to 1$:** شاهد $x_0$ را با $P(x_0)$ از مؤلفهٔ اول عطف مصداق‌گیری می‌کنیم. برای هر $y$ دلخواه با $P(y)$، اعمال مؤلفهٔ دوم بر $x_0$ و $y$ می‌دهد $y = x_0$. $\blacksquare$

---

## ۲. روش ۱ — جداسازی وجود و یکتایی (صص ۱۵۶–۱۵۸)

رایج‌ترین استراتژی، گزارهٔ ۳ از مثال ۳.۶.۱ را به صورت دو زیرهدف مستقل و از طریق [[strategy-conjunction-and-biconditional-proofs|استراتژی برهان عطف و دوشرطی]] ثابت می‌کند:

::::split
:::pane[زیرهدف وجود]
* **هدف:** $\exists x\, P(x)$.
* **روش:** شاهد مشخصی مانند $x$ معرفی کنید و $P(x)$ را با [[strategy-proving-existential-goals|استراتژی اثبات هدف‌های وجودی]] ثابت کنید.
:::
:::pane[زیرهدف یکتایی]
* **هدف:** $\forall y \forall z\,((P(y) \land P(z)) \to y = z)$.
* **روش:** فرض کنید $y$ و $z$ دلخواه باشند، $P(y)$ و $P(z)$ را فرض کنید، و $y = z$ را با [[strategy-proving-universal-goals|استراتژی اثبات هدف‌های عمومی]] ثابت کنید.
:::
::::

### مثال حل‌شدهٔ ۳.۶.۲ (ولمن، صص ۱۵۷–۱۵۸)

**قضیه.** مجموعهٔ یکتایی مانند $A$ وجود دارد به طوری که برای هر مجموعهٔ $B$، $A \cup B = B$.

:::::proof[برهان مثال ۳.۶.۲]
::::step[وجود]
قرار می‌دهیم $A = \emptyset$. آشکارا $\forall B\,(\emptyset \cup B = B)$، پس $\emptyset$ خاصیت مطلوب را دارد.
:::warrant
شاهد $A = \emptyset$ را برای $\exists A \forall B\,(A \cup B = B)$ ارائه می‌دهد.
:::
::::
::::step[یکتایی]
فرض کنید $C$ و $D$ مجموعه‌هایی باشند که $\forall B\,(C \cup B = B)$ و $\forall B\,(D \cup B = B)$. اعمال فرض اول بر $B = D$ می‌دهد $C \cup D = D$، و اعمال فرض دوم بر $B = C$ می‌دهد $D \cup C = C$. از آنجا که $C \cup D = D \cup C$ است، نتیجه می‌گیریم $C = D$. $\blacksquare$
:::warrant
مصداق‌گیری عمومی ([[strategy-using-quantified-givens|استراتژی استفاده از مفروض‌های سوری]]) با جایگذاری متقابل ($B = D$ و $B = C$) و خاصیت جابه‌جایی اجتماع ([[set-algebra-laws|قوانین جبر مجموعه‌ها]]) را به کار می‌برد.
:::
::::
:::::

---

## ۳. روش ۲ — ترکیب شاهد و یکتایی (صص ۱۵۸–۱۵۹)

به عنوان جایگزین، می‌توان گزارهٔ ۱ از مثال ۳.۶.۱ را مستقیم اثبات کرد: شاهد مشخصی مانند $x$ برگزینید، $P(x)$ را بررسی کنید و سپس $\forall y\,(P(y) \to y = x)$ را ثابت کنید. اغلب محاسبات جبری چرک‌نویس استراتژی که $x$ را کشف می‌کنند، هم‌زمان ثابت می‌کنند که هر جواب $z$ ناگزیر برابر $x$ است.

### مثال حل‌شدهٔ ۳.۶.۳ (ولمن، صص ۱۵۸–۱۵۹)

**قضیه.** برای هر عدد حقیقی $x$، اگر $x \neq 2$، آنگاه عدد حقیقی یکتایی مانند $y$ وجود دارد به طوری که $2y / (y + 1) = x$.

:::::proof[برهان مثال ۳.۶.۳]
::::step[ساخت شاهد و بررسی وجود]
فرض کنید $x \in \mathbb{R}$ و $x \neq 2$. قرار می‌دهیم $y = x / (2 - x)$ که چون $x \neq 2$ است خوش‌تعریف می‌باشد. آنگاه:

$$\frac{2y}{y + 1} = \frac{\frac{2x}{2 - x}}{\frac{x}{2 - x} + 1} = \frac{\frac{2x}{2 - x}}{\frac{2}{2 - x}} = x.$$
:::warrant
چرک‌نویس استراتژی معادلهٔ $2y / (y + 1) = x$ را بر حسب $y$ حل می‌کند و $y = x / (2 - x)$ را می‌یابد؛ در گام وجود تنها راستی‌آزمایی مستقیم ظاهر می‌شود.
:::
::::
::::step[بررسی یکتایی نسبت به شاهد انتخاب‌شده]
برای دیدن یکتایی $y$، فرض کنید $z \in \mathbb{R}$ در $2z / (z + 1) = x$ صدق کند. آنگاه $2z = x(z + 1)$، پس $z(2 - x) = x$. از آنجا که $x \neq 2$ است، تقسیم دو طرف بر $2 - x$ می‌دهد $z = x / (2 - x) = y$. $\blacksquare$
:::warrant
گزارهٔ $\forall z\,(2z/(z+1) = x \to z = y)$ را با همان گام‌های جبری چرک‌نویس استراتژی ثابت می‌کند.
:::
::::
:::::

---

## ۴. استفاده از مفروضی به صورت $\exists! x\, P(x)$ (صص ۱۵۹–۱۶۰)

برای استفاده از مفروض $\exists! x\, P(x)$، آن را به دو مفروض تفکیک کنید: $\exists x\, P(x)$ و $\forall y \forall z\,((P(y) \land P(z)) \to y = z)$. اولی را با نامی تازه مانند $x_0$ دارای ویژگی $P(x_0)$ مصداق‌گیری کنید، و از دومی هرگاه دو شیء $y$ و $z$ هر دو در $P$ صدق کنند برای نتیجه‌گیری $y = z$ بهره ببرید.

### مثال حل‌شدهٔ ۳.۶.۴ (ولمن، ص ۱۶۰)

**قضیه.** فرض کنید $A$، $B$ و $C$ مجموعه‌اند، $A \cap B \neq \emptyset$، $A \cap C \neq \emptyset$، و $A$ دقیقاً یک عضو دارد. آنگاه $B \cap C \neq \emptyset$.

*برهان (ولمن).* چون $A \cap B \neq \emptyset$، عضوی مانند $b$ برمی‌گزینیم که $b \in A$ و $b \in B$. چون $A \cap C \neq \emptyset$، عضوی مانند $c$ برمی‌گزینیم که $c \in A$ و $c \in C$. از آنجا که $A$ دقیقاً یک عضو دارد ($\exists! x\,(x \in A)$)، دو رابطهٔ $b \in A$ و $c \in A$ ناگزیر می‌دهند $b = c$. پس $b = c \in B \cap C$ و در نتیجه $B \cap C \neq \emptyset$. $\blacksquare$

---

## ۵. مرزهای اعتبار و دام‌های رایج

:::warning[خطاهای رایج در برهان‌های یکتایی]
1. **اثبات یکتایی بدون وجود:** نشان دادن $P(y) \land P(z) \to y = z$ تنها ثابت می‌کند *حداکثر یک* $x$ وجود دارد (و هنگامی که هیچ شاهدی نباشد به درستیِ تهی برقرار است). همچنان باید $\exists x\, P(x)$ را جداگانه اثبات کنید.
2. **حذف بررسی وجود در روش ۲:** حل جبری $P(z)$ برای رسیدن به $z = x$ تنها یکتایی ($P(z) \to z = x$) را اثبات می‌کند، نه اینکه $x$ واقعاً در $P(x)$ صدق کند (ضرب در عبارت‌هایی مانند $z + 1$ می‌تواند جواب‌های اضافی پدید آورد).
3. **استفادهٔ مجدد از نام یک متغیر:** هنگام مصداق‌گیری دو مفروض وجودی (مانند $b$ و $c$ در مثال ۳.۶.۴)، همواره نام‌های تازه و متمایز انتخاب کنید؛ نک. [[pitfall-variable-reuse-and-proof-scope|دام استفادهٔ مجدد از متغیر و دامنهٔ برهان]].
:::
