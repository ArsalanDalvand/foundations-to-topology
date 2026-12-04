---
uid: MK-HWM09Y
kind: concept
subtype: structure
slug: relations-domain-and-range
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:10ce89906051"
translators:
  - "process:ai-translator/2.0"
title_fa: روابط، دامنه و برد
title_en: Relations, Domain, and Range
aliases: []
slogan_fa: رابطه به‌عنوان زیرمجموعه‌ای از ضرب دکارتی همراه با دامنه و برد آن
slogan_en: Relations as sets of ordered pairs with their domain and range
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
  - halmos-nst#Sec7
authors:
  - human:arsalan-dalvand
created: '2026-12-03T21:28:44Z'
updated: '2026-12-03T21:28:44Z'
rel_requires:
  - kuratowski-ordered-pair-and-cartesian-product
tags:
  - set-theory
  - relations
  - domain
  - range
---

:::abstract[انگیزه و شهود]
روابط دوتایی روزمره — مانند همسری میان انسان‌ها یا عضویت میان اشیا و مجموعه‌ها — گردایهٔ زوج‌های مرتب $(x, y)$ را که در آن $x$ با $y$ در آن رابطه است به‌طور یکتا تعیین می‌کنند. به پیروی از هالموس (بخش ۷)، نظریهٔ مجموعه‌ها این شهود را به تعریف تبدیل می‌کند و هر **رابطهٔ دوتایی** (binary relation) را مستقیماً با مجموعهٔ زوج‌های مرتب آن یکی می‌انگارد (بنگرید به [[kuratowski-ordered-pair-and-cartesian-product|زوج مرتب کوراتوفسکی و ضرب دکارتی]]).
:::

---

## ۱. تعریف‌های صوری

:::definition[رابطهٔ دوتایی، دامنه و برد]{#definition}
یک :cloze[رابطه]{hint="مجموعه‌ای که هر عضوش یک زوج مرتب است"} (به بیان دقیق‌تر، یک رابطهٔ *دوتایی*) مجموعه‌ای مانند $R$ از زوج‌های مرتب است: اگر $z \in R$، آنگاه $x$ و $y$ وجود دارند که $z = (x, y)$. اغلب به‌جای $(x, y) \in R$ می‌نویسیم $xRy$.

:cloze[دامنه]{hint="تصویر R بر مختصهٔ اول"} (domain) و :cloze[برد]{hint="تصویر R بر مختصهٔ دوم"} (range) رابطهٔ $R$، که با $\operatorname{dom} R$ و $\operatorname{ran} R$ نمایش داده می‌شوند، تصویرهای $R$ بر مختصهٔ اول و مختصهٔ دوم آن هستند:

$$
\begin{aligned}
\operatorname{dom} R &= \{x : \exists y\,(xRy)\}, \\
\operatorname{ran} R &= \{y : \exists x\,(xRy)\}.
\end{aligned}
$$
:::

هرگاه $R \subseteq X \times Y$ باشد (پس $\operatorname{dom} R \subseteq X$ و $\operatorname{ran} R \subseteq Y$)، هالموس (بخش ۷) رابطهٔ $R$ را رابطه‌ای *از* $X$ *به* $Y$ می‌نامد؛ و هنگامی که $Y = X$ باشد، آن را رابطه‌ای *در* $X$ می‌خوانیم.

---

## ۲. بازتابی، متقارن و متعدی بودن

برای یک رابطهٔ $R$ در مجموعهٔ $X$، هالموس (بخش ۷) سه ویژگی ساختاری را برمی‌گزیند:

1. **بازتابی** (reflexive): برای هر $x \in X$، داریم $xRx$.
2. **متقارن** (symmetric): برای همهٔ $x, y \in X$، رابطهٔ $xRy$ نتیجه می‌دهد $yRx$.
3. **متعدی** (transitive): برای همهٔ $x, y, z \in X$، رابطه‌های $xRy$ و $yRz$ نتیجه می‌دهند $xRz$.

رابطه‌ای در $X$ که هر سه ویژگی را داشته باشد، یک **رابطهٔ هم‌ارزی** (equivalence relation) است (که در [[equivalence-relations-and-partitions|روابط هم‌ارزی و افرازها]] بررسی می‌شود). کوچک‌ترین رابطهٔ هم‌ارزی در $X$ رابطهٔ تساوی در $X$ و بزرگ‌ترین آن $X \times X$ است.

---

## ۳. مثال‌های کانونی از هالموس

* **رابطهٔ تهی:** مجموعهٔ $\emptyset$ به‌طور بی‌موضوع مجموعه‌ای از زوج‌های مرتب است (هیچ عضوی ندارد که زوج مرتب نباشد)، با $\operatorname{dom} \emptyset = \operatorname{ran} \emptyset = \emptyset$.
* **حاصل‌ضرب دکارتی:** برای مجموعه‌های ناتهی $X$ و $Y$، مجموعهٔ $R = X \times Y$ رابطه‌ای از $X$ به $Y$ است با $\operatorname{dom} R = X$ و $\operatorname{ran} R = Y$.
* **تساوی در $X$:** رابطهٔ $R = \{(x, y) \in X \times X : x = y\}$ دارای $\operatorname{dom} R = \operatorname{ran} R = X$ است؛ در اینجا $xRy$ یعنی $x = y$.
* **عضویت از $X$ به $\mathcal{P}(X)$:** رابطهٔ $R = \{(x, A) \in X \times \mathcal{P}(X) : x \in A\}$ دارای $\operatorname{dom} R = X$ و $\operatorname{ran} R = \mathcal{P}(X) \setminus \{\emptyset\}$ است (زیرا $\emptyset$ هیچ عضوی ندارد).

:::question[ساخت مثال توسط یادگیرنده]
فرض کنید $X = \{0, 1\}$. رابطه‌ای مانند $R$ در $X$ بنویسید که اکیداً بزرگ‌تر از رابطهٔ تساوی در $X$ و اکیداً کوچک‌تر از $X \times X$ باشد، و $\operatorname{dom} R$ و $\operatorname{ran} R$ را تعیین کنید.
:::
