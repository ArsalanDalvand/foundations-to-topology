---
uid: MK-WDPZZG
kind: concept
subtype: type_concept
slug: universal-quantifier
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:3dddbef10ae0"
translators:
  - "process:ai-translator/2.0"
title_fa: سور عمومی
title_en: Universal Quantifier
aliases: []
slogan_fa: 'بیان درستی یک گزاره‌نما برای تمام اعضای دامنهٔ سخن با نماد ∀'
slogan_en: 'Expressing that a predicate holds for every element in the universe of discourse'
msc_primary: '03B10'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: understand
bloom_knowledge: conceptual
dok: 2
sources:
  - velleman-3e#Sec2.1:p58-61
  - velleman-3e#Sec2.2:p72-74
authors:
  - human:arsalan-dalvand
created: '2026-12-03T20:26:09Z'
updated: '2026-12-03T20:26:09Z'
rel_requires:
  - free-and-bound-variables
  - truth-sets-and-elementhood-test
  - conditional-connective
tags:
  - منطق_سوری
  - سور_عمومی
  - quantificational-logic
  - universal-quantifier
---

:::abstract[انگیزه و شهود]
گزاره‌نمایی مانند $P(x)$ که دارای متغیر آزاد $x$ است، ممکن است برای برخی مقدارهای $x$ درست و برای برخی دیگر نادرست باشد. برای بیان اینکه $P(x)$ بی‌هیچ استثنایی در سراسر دامنهٔ سخن $U$ برقرار است، ریاضیات **سور عمومی** (universal quantifier) $\forall$ را به‌کار می‌برد؛ نمادی که وارونهٔ حرف «A» به معنای *همه* (all) است (وِلمن، §۲.۱، ص ۵۸).
:::

---

## ۱. تعریف رسمی

:::definition[سور عمومی و صورت مقید آن]{#definition}
فرض کنید $U$ یک دامنهٔ سخن (عالم سخن) و $P(x)$ گزاره‌نمایی با متغیر آزاد $x$ باشد. :cloze[سور عمومی]{hint="بیان می‌کند که P(x) برای هر x در U برقرار است"} $\forall$ گزارهٔ $\forall x\, P(x)$ را می‌سازد که «برای هر $x$، $P(x)$» خوانده می‌شود و درست است اگر و تنها اگر $P(x)$ به ازای هر مقدار $x$ در $U$ درست باشد. به بیان هم‌ارز، مجموعهٔ درستیِ $P(x)$ برابر با کل دامنهٔ سخن است:

$$
\forall x\, P(x) \iff \{x \in U \mid P(x)\} = U.
$$

برای هر زیرمجموعهٔ $A \subseteq U$، **سور عمومی مقید** (bounded universal quantifier) متغیر $x$ را به $A$ محدود می‌کند (وِلمن، §۲.۲، ص ۷۲–۷۳):

$$
\forall x \in A\, P(x) \iff \forall x\,(x \in A \to P(x)).
$$
:::

همان‌گونه که در [[free-and-bound-variables|متغیرهای آزاد و مقید]] دیدیم، سور $\forall x$ متغیر $x$ را مقید می‌کند: حتی اگر $x$ در $P(x)$ آزاد باشد، در $\forall x\, P(x)$ مقید است و می‌توان آن را بی‌تغییر معنا به هر حرف تازه‌ای (مانند $\forall w\, P(w)$) تغییر نام داد (وِلمن، ص ۶۰). بنا بر قرارداد دامنهٔ اثر، $\forall x$ تنها بر گزارهٔ بلافاصله پس از خود اثر می‌گذارد؛ بنابراین $\forall x\, P(x) \to Q(x)$ به معنای $(\forall x\, P(x)) \to Q(x)$ است، نه $\forall x\,(P(x) \to Q(x))$.

---

## ۲. آزمون سریع تشخیص

1. **آزمون مجموعهٔ درستی:** آیا مجموعهٔ درستی $\{x \in U \mid P(x)\}$ با کل $U$ برابر است؟ اگر حتی یک عضو در $P(x)$ صدق نکند، گزارهٔ $\forall x\, P(x)$ نادرست است.
2. **صورت دامنهٔ محدودشده:** جمله‌هایی مانند «همهٔ مردان موی قهوه‌ای دارند» یا «هرچه در آن فروشگاه است گران یا کم‌کیفیت است»، به‌صورت سور عمومیِ اعمالی بر یک [[conditional-connective|رابط شرطی]] ترجمه می‌شوند: $\forall x\,(S(x) \to R(x))$.
3. **درستیِ تهی روی $\emptyset$:** اگر $A = \emptyset$ باشد، آنگاه $\forall x \in A\, P(x)$ به ازای هر گزاره‌نمای $P(x)$ به‌طور تهی (بی‌موضوع) درست است، زیرا هیچ $x$ای در $x \in \emptyset$ صدق نمی‌کند (وِلمن، §۲.۲، ص ۷۳–۷۴؛ بنگرید به [[pitfall-vacuous-truth|دام درستیِ تهی]]).

---

## ۳. مثال‌های کانونی و چالش یادگیرنده

* **مثال‌های کانونی (وِلمن، مثال‌های ۲.۱.۱ و ۲.۱.۲، ص ۵۸–۶۱):**
  * گزارهٔ $\forall x\,(x^2 \ge 0)$ روی $\mathbb{R}$ **درست** است؛ مجموعهٔ درستی آن کل $\mathbb{R}$ است.
  * گزارهٔ $\forall x\,(x > 2 \to x^2 > 4)$ روی $\mathbb{R}$ **درست** است؛ هیچ عدد حقیقی‌ای هم‌زمان $x > 2$ و $x^2 \le 4$ را برآورده نمی‌کند.
  * گزارهٔ $\forall x\,(M(x) \to B(x))$ روی همهٔ انسان‌ها («همهٔ مردان موی قهوه‌ای دارند») **نادرست** است، زیرا دست‌کم یک مرد هست که موی قهوه‌ای ندارد.
  * رابطهٔ $A \subseteq B$ صورت منطقی $\forall x\,(x \in A \to x \in B)$ یا $\forall x \in A\,(x \in B)$ دارد (ص ۶۱، ص ۷۳).
  * روی همهٔ انسان‌ها، در $\forall x\, L(x, y)$ («همه $y$ را دوست دارند») متغیر $x$ مقید و $y$ آزاد است؛ ارزش راستی آن وابسته به $y$ است.
* **مثال درستیِ تهی (وِلمن، ص ۷۴):** گزارهٔ $\forall x \in \emptyset\,(x \in B)$ به‌طور تهی درست است و نشان می‌دهد که برای هر مجموعهٔ $B$ داریم $\emptyset \subseteq B$.

:::question[مثال ساخت یادگیرنده]
گزاره‌نمایی چون $P(x)$ برگزینید که در آن $\forall x \in \mathbb{N}\, P(x)$ درست باشد (با قرارداد $\mathbb{N} = \{1, 2, 3, \dots\}$)، اما $\forall x \in \mathbb{R}\, P(x)$ نادرست شود.
:::
