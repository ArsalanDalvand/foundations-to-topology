---
uid: MK-E0EK7R
kind: concept
subtype: type_concept
slug: existential-quantifier
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:59b1020dde77"
translators:
  - "process:ai-translator/2.0"
title_fa: سور وجودی
title_en: Existential Quantifier
aliases: []
slogan_fa: 'بیان وجود دست‌کم یک عضو (∃) یا دقیقاً یک عضو یکتا (∃!) با ویژگی مشخص'
slogan_en: 'Expressing that a predicate holds for at least one element or a unique element'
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
  - velleman-3e#Sec2.2:p71-73
authors:
  - human:arsalan-dalvand
created: '2026-12-03T20:26:09Z'
updated: '2026-12-03T20:26:09Z'
rel_requires:
  - free-and-bound-variables
  - truth-sets-and-elementhood-test
  - basic-logical-connectives
tags:
  - منطق_سوری
  - سور_وجودی
  - وجود_و_یکتایی
  - quantificational-logic
  - existential-quantifier
  - unique-existence
---

:::abstract[انگیزه و شهود]
بسیاری از گزاره‌های ریاضی ادعای برقراری یک خاصیت برای همهٔ اعضا را ندارند، بلکه صرفاً وجود دست‌کم یک شاهد را بیان می‌کنند؛ برای نمونه اینکه معادله‌ای ریشهٔ حقیقی دارد. **سور وجودی** (existential quantifier) $\exists$ (وارونهٔ افقی حرف «E» به معنای *وجود دارد*) این مفهوم را بیان می‌کند و گونهٔ ویژهٔ آن $\exists!$ بر وجود و یکتاییِ شاهد دلالت دارد (وِلمن، §۲.۱، ص ۵۸؛ §۲.۲، ص ۷۱–۷۲).
:::

---

## ۱. تعریف رسمی

:::definition[سور وجودی، مقید و وجود یکتا]{#definition}
فرض کنید $U$ دامنهٔ سخن و $P(x)$ گزاره‌نمایی با متغیر آزاد $x$ باشد.

1. **سور وجودی ($\exists$):** گزارهٔ :cloze[$\exists x\, P(x)$]{hint="دست‌کم یک x در U وجود دارد به طوری که P(x) برقرار باشد"} («وجود دارد $x$ای به طوری که $P(x)$») درست است اگر و تنها اگر $P(x)$ دست‌کم برای یک عضو $x \in U$ درست باشد؛ یعنی مجموعهٔ درستی آن ناتهی باشد:
   $$
   \exists x\, P(x) \iff \{x \in U \mid P(x)\} \neq \emptyset.
   $$
2. **سور وجودی مقید ($\exists x \in A$):** برای هر زیرمجموعهٔ $A \subseteq U$ (وِلمن، §۲.۲، ص ۷۲):
   $$
   \exists x \in A\, P(x) \iff \exists x\,(x \in A \land P(x)).
   $$
3. **سور وجود و یکتایی ($\exists!$):** گزارهٔ $\exists! x\, P(x)$ («$x$ یکتایی وجود دارد به طوری که $P(x)$» یا «دقیقاً یک $x$ وجود دارد که $P(x)$») نماد اختصاری زیر است (وِلمن، §۲.۲، ص ۷۱–۷۲):
   $$
   \exists! x\, P(x) \iff \exists x\,\bigl(P(x) \land \neg \exists y\,(P(y) \land y \neq x)\bigr).
   $$
:::

درست مانند $\forall x$، سورهای $\exists x$ و $\exists! x$ نیز متغیر $x$ را مقید می‌کنند و تنها بر فرمول بلافاصله پس از خود اثر می‌گذارند (وِلمن، ص ۶۰). برخلاف سور عمومی مقید، اگر $A = \emptyset$ باشد، گزارهٔ $\exists x \in A\, P(x)$ مستقل از $P(x)$ همواره **نادرست** است (وِلمن، ص ۷۳).

---

## ۲. آزمون سریع تشخیص

1. **آزمون شاهد:** آیا می‌توانید دست‌کم یک عضو $a \in U$ معرفی کنید که $P(a)$ را درست کند؟ یک شاهد برای تأیید $\exists x\, P(x)$ کافی است.
2. **رابطِ دامنهٔ محدودشده:** گزاره‌های وجودی مقید از **عطف** استفاده می‌کنند ($\exists x\,(x \in A \land P(x))$)، در حالی که گزاره‌های عمومی مقید با رابط شرطی بیان می‌شوند ($\forall x\,(x \in A \to P(x))$).
3. **آزمون یکتایی:** برای تأیید $\exists! x\, P(x)$ هم باید وجود را نشان دهید (دست‌کم یک $x$ در $P(x)$ صدق می‌کند) و هم یکتایی را (هیچ $y \neq x$ در $P(y)$ صدق نمی‌کند).

---

## ۳. مثال‌های کانونی و مقایسه

* **مثال‌های کانونی (وِلمن، مثال‌های ۲.۱.۱، ۲.۱.۲ و ۲.۲.۲، ص ۵۹–۶۱، ۷۱–۷۲):**
  * گزارهٔ $\exists x\,(x^2 - 2x + 3 = 0)$ روی $\mathbb{R}$ **نادرست** است، زیرا این معادله ریشهٔ حقیقی ندارد.
  * گزارهٔ $\exists x\,(M(x) \land B(x))$ روی همهٔ انسان‌ها («دست‌کم یک مرد با موی قهوه‌ای وجود دارد») **درست** است.
  * جملهٔ «کسی تکلیف را انجام نداده است» به‌صورت $\exists x\,\neg H(x)$ و جملهٔ «هیچ‌کس بی‌نقص نیست» به‌صورت $\neg \exists x\, P(x)$ ترجمه می‌شود.
  * جملهٔ «جان دقیقاً یک نفر را دوست دارد» به صورت $\exists! x\, L(j, x)$ نوشته می‌شود که کوتاه‌شدهٔ $\exists x\,(L(j, x) \land \neg \exists y\,(L(j, y) \land y \neq x))$ است.

| ویژگی | $\exists x \in A\, P(x)$ | $\forall x \in A\, P(x)$ |
| :--- | :--- | :--- |
| صورت بازشدهٔ نامقید | $\exists x\,(x \in A \land P(x))$ | $\forall x\,(x \in A \to P(x))$ |
| شرط مجموعهٔ درستی | $\{x \in A \mid P(x)\} \neq \emptyset$ | $\{x \in A \mid P(x)\} = A$ |
| ارزش هنگامی که $A = \emptyset$ | همواره **نادرست** | همواره **درست** (به‌طور تهی) |

:::question[مثال ساخت یادگیرنده]
گزاره‌نمایی مانند $P(x)$ روی $\mathbb{R}$ مثال بزنید که برای آن $\exists x\, P(x)$ درست باشد، اما $\exists! x\, P(x)$ نادرست شود.
:::
