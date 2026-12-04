---
uid: MK-KPY1J3
kind: technique
subtype: proof_strategy
slug: strategy-proving-universal-goals
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:062703a381f8"
translators:
  - "process:ai-translator/2.0"
title_fa: استراتژی اثبات هدف‌های عمومی
title_en: Proving Universal Goals Strategy
aliases: []
slogan_fa: انتخاب شیء دلخواه برای اثبات گزاره‌های دارای سور عمومی
slogan_en: Proving universal goals by introducing an arbitrary object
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
- velleman-3e#Sec3.3:p113-118
authors:
- human:arsalan-dalvand
created: '2026-12-03T20:37:01Z'
updated: '2026-12-03T20:37:01Z'
rel_requires:
- universal-quantifier
- givens-goal-proof-framework
tags:
- استراتژی‌های_برهان
- سور_عمومی
- عضو_دلخواه
- proof-strategies
- universal-quantifier
- arbitrary-element
---

:::abstract[ایدهٔ اصلی و زمان کاربرد]
برای اثبات یک گزارهٔ عمومی به صورت $\forall x\, P(x)$، هر شیء دامنهٔ سخن را یک‌به‌یک بررسی نمی‌کنید. در عوض، دربارهٔ یک **شیء دلخواه** (arbitrary object) مانند $x$ بدون هیچ فرض اضافه‌ای استدلال می‌کنید و $P(x)$ را ثابت می‌نمایید (وِلمن، §۳.۳، ص ۱۱۳–۱۱۶). چون استدلال فارغ از مقدار $x$ معتبر است، گزاره برای همهٔ $x$ها برقرار خواهد بود.
:::

---

## ۱. نشانه‌های آغازگر و شیوه‌نامهٔ اجرا

### هدف عمومیِ نامقید

وقتی هدف شما به صورت $\forall x\, P(x)$ است (بنگرید به [[universal-quantifier|سور عمومی]])، متغیری **تازه** مانند $x$ را به نمایندگی از یک شیء دلخواه معرفی کنید و هدف را به $P(x)$ جایگزین نمایید (وِلمن، §۳.۳، ص ۱۱۴).

::::split
:::pane[پیش از استراتژی]
* **مفروض‌ها:** —
* **هدف:** $\forall x\, P(x)$
:::

:::pane[پس از استراتژی]
* **مفروض‌ها:** — *(بدون هیچ فرضی دربارهٔ $x$)*
* **هدف:** $P(x)$
:::
::::

**قالب برهان نهایی:**

> فرض کنید $x$ دلخواه باشد.
> *[برهانِ $P(x)$ در اینجا می‌آید.]*
> از آنجا که $x$ دلخواه بود، نتیجه می‌گیریم $\forall x\, P(x)$.

اگر حرف $x$ پیش‌تر به عنوان متغیر آزاد در برهان به کار رفته است، متغیر استفاده‌نشده‌ای مانند $y$ برگزینید، هدف را به صورت $\forall y\, P(y)$ بازنویسی کنید، $y$ را دلخواه فرض نمایید و $P(y)$ را ثابت کنید ([[free-and-bound-variables|متغیرهای آزاد و مقید]]؛ وِلمن، §۳.۳، ص ۱۱۴).

### هدف‌های عمومی-شرطی و هدف‌های عمومی مقید

بسیاری از هدف‌های ریاضی به صورت $\forall x\,(P(x) \to Q(x))$ یا به شکل مقید $\forall x \in A\, P(x)$ هستند که به معنای $\forall x\,(x \in A \to P(x))$ است ([[universal-quantifier|سور عمومی]]). این استراتژی را با [[givens-goal-proof-framework|چارچوب مفروض‌ها و هدف در برهان]] ترکیب کنید (وِلمن، §۳.۳، ص ۱۱۶):

1. فرض کنید $x$ شیئی دلخواه باشد (این جمله هنگام معرفی $x$ اغلب به شکل ضمنی می‌آید).
2. گزارهٔ $P(x)$ (یا $x \in A$) را به عنوان مفروض تازه بپذیرید.
3. گزارهٔ $Q(x)$ (یا $P(x)$) را ثابت کنید.

ریاضی‌دانان اغلب به اختصار می‌نویسند «فرض کنید $x \in A$» و پس از روشن شدن ساختار برهان، جمله‌های جمع‌بندی پایانی را فشرده یا حذف می‌کنند (وِلمن، §۳.۳، ص ۱۱۶).

---

## ۲. مثال‌های حل‌شده از وِلمن

### مثال ۳.۳.۱: اثبات شمول مجموعه‌ها (وِلمن، §۳.۳، ص ۱۱۴–۱۱۵)

**قضیه.** فرض کنید $A$، $B$ و $C$ مجموعه باشند و $A \setminus B \subseteq C$. آنگاه $A \setminus C \subseteq B$.

**چرک‌نویس استراتژی.** باز کردن تعریف زیرمجموعه ([[subset-and-set-equality|زیرمجموعه و برابری مجموعه‌ها]]) نشان می‌دهد هدف $A \setminus C \subseteq B$ همان $\forall x\,(x \in A \setminus C \to x \in B)$ است. دلخواه گرفتن $x$ مسئله را مستقیماً به [[theorem-set-difference-contradiction|قضیهٔ تفاضل مجموعه‌ها با برهان خلف]] می‌کاهد:

::::split
:::pane[مفروض‌ها]
* $A \setminus B \subseteq C$
:::

:::pane[تبدیل هدف]
* $A \setminus C \subseteq B$
* $\forall x\,(x \in A \setminus C \to x \in B)$
* $x \in A \setminus C \to x \in B$ *(با $x$ دلخواه)*
:::
::::

**برهان.** فرض کنید $x$ دلخواه باشد. فرض کنید $x \in A \setminus C$. این بدان معناست که $x \in A$ و $x \notin C$. به برهان خلف فرض می‌کنیم $x \notin B$. آنگاه $x \in A \setminus B$، و چون $A \setminus B \subseteq C$، نتیجه می‌شود $x \in C$. اما این با $x \notin C$ در تناقض است. بنابراین $x \in B$. پس اگر $x \in A \setminus C$ آنگاه $x \in B$. از آنجا که $x$ دلخواه بود، نتیجه می‌گیریم $\forall x\,(x \in A \setminus C \to x \in B)$، یعنی $A \setminus C \subseteq B$. $\blacksquare$

### مثال ۳.۳.۲: گزارهٔ شرطی منتهی به هدف عمومی مقید (وِلمن، §۳.۳، ص ۱۱۶–۱۱۷)

**قضیه.** فرض کنید $A$ و $B$ مجموعه باشند. اگر $A \cap B = A$ آنگاه $A \subseteq B$.

**چرک‌نویس استراتژی.** نخست مقدم $A \cap B = A$ را فرض می‌کنیم. هدف باقی‌مانده یعنی $A \subseteq B$ به معنای $\forall x\,(x \in A \to x \in B)$ است؛ پس $x$ را دلخواه می‌گیریم، $x \in A$ را فرض می‌کنیم و هدف را $x \in B$ قرار می‌دهیم:

::::split
:::pane[مفروض‌ها]
* $A \cap B = A$
* $x \in A$
:::

:::pane[هدف]
* $x \in B$
:::
::::

**برهان.** فرض کنید $A \cap B = A$ و فرض کنید $x \in A$. آنگاه از $A \cap B = A$ نتیجه می‌شود $x \in A \cap B$ و در نتیجه $x \in B$. از آنجا که $x$ عضوی دلخواه از $A$ بود، نتیجه می‌گیریم $A \subseteq B$. $\blacksquare$

---

## ۳. مرزهای کاربرد و دام‌های رایج

:::warning[متغیر دلخواه را واقعاً دلخواه و تازه نگه دارید]
* **هرگز یک مثال مشخص جایگذاری نکنید:** راستی‌آزمایی $P(3)$ گزارهٔ $\forall x\, P(x)$ را ثابت نمی‌کند؛ مجاز به *هیچ* فرض اضافه‌ای دربارهٔ $x$ جز آنچه صراحتاً در سور مقید یا مقدم آمده نیستید.
* **هرگز متغیر فعال را دوباره به کار نبرید:** اگر $x$ پیش‌تر به شیئی ثابت در برهان اشاره داشته باشد، استفادهٔ مجدد از $x$ بی‌سروصدا شیء جدید را با شیء پیشین برابر می‌گیرد (بنگرید به [[pitfall-variable-reuse-and-proof-scope|دام بازاستفاده از متغیر و دامنهٔ برهان]]).
* **از استدلال یکجا دربارهٔ «همهٔ $x$ها» بپرهیزید:** اگر در پیش‌نویس خود پیوسته می‌نویسید «هر عضو $A \setminus C$»، در حال دور زدن این استراتژی هستید و برهان را بی‌جهت دشوار می‌کنید (وِلمن، §۳.۳، ص ۱۱۵–۱۱۶).
:::
