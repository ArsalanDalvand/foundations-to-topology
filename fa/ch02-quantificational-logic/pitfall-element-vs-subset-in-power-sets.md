---
uid: MK-HDFJ2W
kind: pitfall
subtype: misconception
slug: pitfall-element-vs-subset-in-power-sets
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:f16229489239"
translators:
  - "process:ai-translator/2.0"
title_fa: تفاوت عضو بودن و زیرمجموعه بودن در مجموعهٔ توانی
title_en: Element vs. Subset in Power Sets
aliases: []
slogan_fa: 'چرا عضو یک مجموعه، عضو خانواده یا مجموعهٔ توانی آن نیست و چرا تهی با مجموعهٔ تک‌عضوی تهی تفاوت دارد'
slogan_en: 'Why elements of a set are not elements of its family or power set, and why the empty set differs from its singleton'
msc_primary: '03E02'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: evaluate
bloom_knowledge: conceptual
dok: 3
sources:
  - velleman-3e#Sec2.3:p79-81
authors:
  - human:arsalan-dalvand
created: '2026-12-03T20:26:09Z'
updated: '2026-12-03T20:26:09Z'
rel_requires:
  - power-set
  - subset-and-set-equality
tags:
  - منطق_سوری
  - دام
  - مجموعه_توانی
  - quantificational-logic
  - pitfall
  - power-set
---

:::pitfall[بدفهمی رایج: یکی پنداشتن عضویت و زیرمجموعه بودن در مجموعهٔ توانی]{#pitfall}
* **خطای رایج:** نوشتن $7 \in \mathcal{P}(\{7, 12\})$، متعدی پنداشتن رابطهٔ عضویت (نتیجه گرفتن $1 \in \mathcal{F}$ از $1 \in A$ و $A \in \mathcal{F}$)، یا یکسان دانستن $\emptyset$ با $\{\emptyset\}$.
* **ریشهٔ خطا:** درهم‌ریختن سطح‌های مجموعه‌ها به‌جای ردیابی اینکه آیا یک شیء عضو $A$ است، زیرمجموعهٔ $A$ (و در نتیجه عضو $\mathcal{P}(A)$) است، یا خانواده‌ای از زیرمجموعه‌های $A$ (و در نتیجه زیرمجموعهٔ $\mathcal{P}(A)$) به شمار می‌رود.
:::

---

## ۱. شاهدهای عینی از وِلمن (ص ۷۹–۸۰)

* **عضویت متعدی نیست (ص ۷۹):** قرار دهید $A = \{1, 2, 3\}$، $B = \{4\}$، $C = \emptyset$ و $\mathcal{F} = \{A, B, C\} = \{\{1, 2, 3\}, \{4\}, \emptyset\}$. در اینجا $1 \in A$ و $A \in \mathcal{F}$، اما $1 \notin \mathcal{F}$؛ زیرا $\mathcal{F}$ تنها سه عضو دارد که همگی مجموعه هستند، نه عدد.
* **درس‌ها در برابر مجموعه‌های درس (ص ۸۰):** اگر مجموعهٔ درس‌های تینا برابر با $C_t = \{\text{Calculus}, \text{English Composition}, \text{American History}\}$ (حساب دیفرانسیل، انشای انگلیسی و تاریخ آمریکا) و $\mathcal{F} = \{C_s \mid s \in S\}$ باشد، آنگاه $C_t \in \mathcal{F}$ و $\text{Calculus} \in C_t$، اما $\text{Calculus} \notin \mathcal{F}$.
* **مجموعهٔ توانی یک مجموعهٔ دوعضوی (ص ۸۰):** برای $A = \{7, 12\}$ داریم $\mathcal{P}(A) = \{\emptyset, \{7\}, \{12\}, \{7, 12\}\}$. پس از $7 \in A$ نتیجه می‌شود $\{7\} \subseteq A$ و $\{7\} \in \mathcal{P}(A)$، اما $7 \notin \mathcal{P}(A)$ و $\{7\} \not\subseteq \mathcal{P}(A)$.
* **مجموعهٔ تهی در برابر مجموعهٔ توانی آن (ص ۸۰):** داریم $\mathcal{P}(\emptyset) = \{\emptyset\} \neq \emptyset$. در حالی که $\emptyset$ دارای $0$ عضو است، $\{\emptyset\}$ دارای $1$ عضو (یعنی خودِ $\emptyset$) است.

---

## ۲. چک‌لیست ردیابی سطح مجموعه‌ها

1. **ابتدا $\mathcal{P}(A)$ را باز کنید:** همواره $X \in \mathcal{P}(A)$ را با $X \subseteq A$ جایگزین کنید (بنگرید به [[power-set|مجموعهٔ توانی]] و [[subset-and-set-equality|زیرمجموعه و برابری مجموعه‌ها]]).
2. **یک زیرمجموعه را از خانواده‌ای از زیرمجموعه‌ها متمایز کنید:** مجموعهٔ درس‌های هر دانشجو در $C_s \subseteq C$ و در نتیجه $C_s \in \mathcal{P}(C)$ صدق می‌کند؛ گردآوری همهٔ آن‌ها می‌دهد $\mathcal{F} = \{C_s \mid s \in S\} \subseteq \mathcal{P}(C)$، نه $\mathcal{F} \in \mathcal{P}(C)$ (وِلمن، ص ۸۰).

| گزاره برای $A = \{7, 12\}$ | ارزش راستی | دلیل |
| :--- | :---: | :--- |
| $\{7\} \in \mathcal{P}(A)$ | درست | $\{7\} \subseteq A$ |
| $7 \in \mathcal{P}(A)$ | نادرست | $7$ زیرمجموعهٔ $A$ نیست |
| $\{\{7\}\} \subseteq \mathcal{P}(A)$ | درست | تنها عضو آن یعنی $\{7\}$ عضو $\mathcal{P}(A)$ است |
| $\emptyset \in \mathcal{P}(\emptyset)$ | درست | $\emptyset \subseteq \emptyset$، پس $\mathcal{P}(\emptyset) = \{\emptyset\}$ |

:::quick-check[درست یا نادرست: برای $A = \{7, 12\}$، چون $7 \in A$ است، داریم $\{7\} \subseteq \mathcal{P}(A)$.]{answer="false"}
نادرست است. از $7 \in A$ نتیجه می‌شود $\{7\} \subseteq A$، یعنی $\{7\} \in \mathcal{P}(A)$ و $\{\{7\}\} \subseteq \mathcal{P}(A)$؛ خود عدد $7$ عضو $\mathcal{P}(A)$ نیست، پس $\{7\} \subseteq \mathcal{P}(A)$ نادرست است.
:::
