---
uid: MK-93H2HM
kind: collection
subtype: chapter_handout
slug: ch02-quantificational-logic-handout
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:d969b3bb8dcb"
translators:
  - "process:ai-translator/2.0"
title_fa: جزوهٔ جمع‌بندی فصل ۲ منطق سوری
title_en: Chapter 2 Handout — Quantificational Logic
aliases: []
slogan_fa: 'مسیر خطی فصل دوم وِلمن از سورهای عمومی و وجودی تا مجموعهٔ توانی و خانواده‌های اندیس‌دار'
slogan_en: 'Linear guide to Velleman Chapter 2 from quantifiers and equivalences through power sets and indexed families'
msc_primary: '03E02'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: understand
bloom_knowledge: conceptual
dok: 2
sources:
  - velleman-3e#Ch2:p58-88
authors:
  - human:arsalan-dalvand
created: '2026-12-03T20:26:10Z'
updated: '2026-12-03T20:26:10Z'
rel_requires:
  - ch01-sentential-logic-handout
tags:
  - جزوه_فصل
  - منطق_سوری
  - chapter-handout
  - quantificational-logic
  - velleman-ch2
---

:::abstract[نقشهٔ فصل و هدف‌های یادگیری]
فصل دوم کتاب وِلمن (*چگونه اثبات کنیم*، ویراست سوم، ص ۵۸–۸۸) چارچوب منطق گزاره‌ای [[ch01-sentential-logic-handout|جزوهٔ جمع‌بندی فصل ۱ منطق گزاره‌ای]] را با سور عمومی ($\forall$) و سور وجودی ($\exists$)، هم‌ارزی‌های نقیض و پخش‌پذیری آن‌ها، و عمل‌های مرتبه‌بالای مجموعه‌ای (مجموعه‌های توانی و خانواده‌های دلخواه و اندیس‌دار) گسترش می‌دهد. قراردادهای ثابت دوره در [[theory-foundations-to-topology|نظریهٔ مبانی تا توپولوژی]] آمده است.
:::

```mermaid
flowchart LR
    S1["۲.۱ سورها و ترتیب آن‌ها"] --> S2["۲.۲ هم‌ارزی‌های سوری"]
    S2 --> S3["۲.۳ زیرمجموعه‌ها، مجموعهٔ توانی و خانواده‌ها"]
```

---

## ۱. سورها و ترتیب تودرتو (وِلمن، §۲.۱، ص ۵۸–۶۷)

سورهای $\forall$ و $\exists$ را معرفی می‌کنیم تا بیان کنیم چه تعداد از اعضای دامنهٔ سخن $U$ در گزاره‌نمای $P(x)$ صدق می‌کنند؛ این کار متغیرهای آزاد را مقید می‌سازد و نشان می‌دهد چگونه وارونه کردن ترتیب سورهای ناهم‌نوع معنا را تغییر می‌دهد:

* [[universal-quantifier|سور عمومی]] — گزارهٔ $\forall x P(x)$، برابری مجموعهٔ درستی با $U$ و الگوی معیار $\forall x (P(x) \to Q(x))$.
* [[existential-quantifier|سور وجودی]] — گزارهٔ $\exists x P(x)$، ناتهی بودن مجموعهٔ درستی و الگوی معیار $\exists x (P(x) \land Q(x))$.
* [[nested-quantifiers-and-order|سورهای تودرتو و ترتیب آن‌ها]] — خوانش فرمول‌های چندسوری گام‌به‌گام و چرایی تفاوت $\forall x \exists y (x + y = 5)$ با $\exists y \forall x (x + y = 5)$.
* [[quantifier-order-interactive-lab|آزمایشگاه تعاملی ترتیب سورها]] — کاوش تعاملی GeoGebra برای مقایسهٔ هندسی $\forall x \exists y$ و $\exists y \forall x$.

---

## ۲. هم‌ارزی‌های شامل سورها (وِلمن، §۲.۲، ص ۶۸–۷۷)

هم‌ارزی‌های سوری به ما امکان می‌دهند نقیض را به درون فرمول برانیم تا گزاره‌های ایجابی بسازیم، سورهای هم‌نوع را جابه‌جا کنیم، وجود یکتا ($\exists!$) و سورهای مقید را به‌کار بریم و از مغالطه‌های کلاسیک سورها بپرهیزیم:

* [[quantifier-negation-laws|قوانین نقیض سورها]] — هم‌ارزی‌های $\neg \exists x P(x) \equiv \forall x \neg P(x)$، $\neg \forall x P(x) \equiv \exists x \neg P(x)$ و نقیض سورهای مقید.
* [[quantifier-distribution-laws|قوانین پخش‌پذیری سورها]] — پخش‌پذیری $\forall$ روی $\land$، چرایی شکست پخش $\exists$ روی $\land$ و هم‌ارزی حاصلِ $A = B \iff (A \subseteq B \land B \subseteq A)$.
* [[pitfall-quantifier-traps|دام‌های رایج در سورها]] — حذف سورها (متغیرهای آزاد ناخواسته)، جابه‌جایی سورهای ناهم‌نوع، فرض خودکار نابرابری متغیرها و پخش نادرست $\exists$ روی $\land$.

:::quick-check[درست یا نادرست: سور وجودی روی عطف پخش می‌شود؛ یعنی $\exists x (P(x) \land Q(x))$ هم‌ارز منطقی $\exists x P(x) \land \exists x Q(x)$ است.]{answer="false"}
نادرست است. فقط پیامد یک‌طرفهٔ $\exists x\,(P(x) \land Q(x)) \to (\exists x\, P(x) \land \exists x\, Q(x))$ برقرار است؛ در سمت راست ممکن است شاهد $P$ و شاهد $Q$ دو عضو متفاوت باشند (مانند «$x$ زوج است» و «$x$ فرد است» روی $\mathbb{Z}$).
:::

---

## ۳. عمل‌های بیشتر روی مجموعه‌ها (وِلمن، §۲.۳، ص ۷۸–۸۸)

با در دست داشتن سورها، مفهوم زیرمجموعه و برابری مجموعه‌ها را صوری می‌کنیم، زیرمجموعه‌ها را به مجموعهٔ توانی ارتقا می‌دهیم، و اجتماع و اشتراک دوتایی را به خانواده‌های دلخواه و اندیس‌دار تعمیم می‌دهیم:

* [[subset-and-set-equality|زیرمجموعه و برابری مجموعه‌ها]] — صورت‌های سوری $A \subseteq B$، $A \not\subseteq B$، شمول تهی $\emptyset \subseteq B$ و $A = B \iff (A \subseteq B \land B \subseteq A)$.
* [[power-set|مجموعهٔ توانی]] — تعریف ۲.۳.۲ ($\mathcal{P}(A) = \{x \mid x \subseteq A\}$)، برابری $\mathcal{P}(\emptyset) = \{\emptyset\}$ و قاعدهٔ باز کردن بیرونی‌ترین نماد در وِلمن.
* [[union-and-intersection-of-a-family|اجتماع و اشتراک یک خانواده از مجموعه‌ها]] — تعریف ۲.۳.۵ برای $\bigcap \mathcal{F}$ (با $\mathcal{F} \neq \emptyset$) و $\bigcup \mathcal{F}$، به‌عنوان تعمیم $A \cap B$ و $A \cup B$.
* [[indexed-families-of-sets|خانواده‌های اندیس‌دار مجموعه‌ها]] — مجموعه‌های اندیس $I$، نمادگذاری جایگزینی $\{x_i \mid i \in I\}$ و عمل‌های اندیس‌دار $\bigcap_{i \in I} A_i$ و $\bigcup_{i \in I} A_i$.
* [[pitfall-element-vs-subset-in-power-sets|تفاوت عضو بودن و زیرمجموعه بودن در مجموعهٔ توانی]] — ردیابی سطح مجموعه‌ها برای پرهیز از اشتباه گرفتن $\in$ با $\subseteq$ در خانواده‌های مجموعه‌ها و مجموعهٔ توانی.

:::remark[چرا اشتراک خانوادهٔ تهی محدود شده است]{foldable}
در §۲.۳ (ص ۸۲، ۸۷–۸۸)، وِلمن $\bigcap \mathcal{F}$ را به خانواده‌های ناتهی $\mathcal{F} \neq \emptyset$ محدود می‌کند، زیرا $\forall A \in \emptyset (x \in A)$ برای هر $x$ به‌طور تهی درست است و این کار $\bigcap \emptyset$ را به دامنهٔ سخن وابسته می‌کند؛ افزون بر این، پارادوکس راسل (مذکور در تمرین ۱۶ §۲.۳، ص ۸۸) نشان می‌دهد که «مجموعهٔ همهٔ مجموعه‌ها» وجود ندارد.
:::

---

## ۴. مروری بر تمرین‌های برگزیدهٔ فصل ۲ (وِلمن، §§۲.۱–۲.۳)

* **§۲.۱ (ص ۶۶–۶۷):** ترجمهٔ جمله‌های چندسوری زبان طبیعی و ریاضی به نماد، تشخیص متغیرهای آزاد و مقید، و آزمون ارزش راستی روی $\mathbb{N}$، $\mathbb{Z}$ و $\mathbb{R}$.
* **§۲.۲ (ص ۷۶–۷۷):** نفی گزاره‌های سوری به صورت‌های ایجابی هم‌ارز، بررسی هم‌ارزی‌های سورهای مقید و پخش‌پذیری، و تحلیل گزاره‌های وجود و یکتایی ($\exists!$).
* **§۲.۳ (ص ۸۶–۸۸):** باز کردن صورت منطقی عبارت‌های مجموعهٔ توانی و خانواده‌ها، محاسبهٔ نمونه‌های عینی $\bigcap \mathcal{F}$، $\bigcup \mathcal{F}$ و خانواده‌های دواندیسی، و بررسی اشتراک خانوادهٔ تهی و پارادوکس راسل.
