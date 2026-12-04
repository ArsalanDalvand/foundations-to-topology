---
uid: MK-4M5AEV
kind: concept
subtype: structure
slug: kuratowski-ordered-pair-and-cartesian-product
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:0cf1eb435fe2"
translators:
  - "process:ai-translator/2.0"
title_fa: زوج مرتب کوراتوفسکی و ضرب دکارتی
title_en: Kuratowski Ordered Pair and Cartesian Product
aliases: []
slogan_fa: ساخت مجموعه‌نظری زوج مرتب و تعریف ضرب دکارتی دو مجموعه
slogan_en: Set-theoretic construction of ordered pairs and Cartesian products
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
  - halmos-nst#Sec6
authors:
  - human:arsalan-dalvand
created: '2026-12-03T21:28:44Z'
updated: '2026-12-03T21:28:44Z'
rel_requires:
  - axiom-of-pairing
  - complements-de-morgan-and-axiom-of-powers
tags:
  - set-theory
  - ordered-pair
  - cartesian-product
---

:::abstract[انگیزه و شهود]
مجموعه‌های نامرتب ترتیب اعضای خود را نادیده می‌گیرند: $\{a, b\} = \{b, a\}$. به پیروی از هالموس (بخش ۶)، برای کدگذاری ترتیب اعضا، همهٔ قطعه‌های آغازین آن ترتیب را در یک مجموعهٔ ساده گرد می‌آوریم — برای نمونه، ترتیب چهارتایی $c\,b\,d\,a$ به‌طور یکتا از $\mathcal{C} = \{\{a, b, c, d\}, \{b, c\}, \{b, c, d\}, \{c\}\}$ بازیابی می‌شود. در حالت دو عضو، این ایده به زوج مرتب کوراتوفسکی می‌انجامد.
:::

---

## ۱. تعریف‌های صوری

:::definition[زوج مرتب کوراتوفسکی و حاصل‌ضرب دکارتی]{#definition}
فرض کنید $a$ و $b$ دو مجموعه باشند (هالموس، بخش ۶). :cloze[زوج مرتب]{hint="مجموعهٔ کوراتوفسکی متشکل از تک‌عضوی a و جفت نامرتب a و b"} (ordered pair) حاصل از $a$ و $b$ با *مختصهٔ اول* $a$ و *مختصهٔ دوم* $b$، مجموعهٔ $(a, b)$ است که به‌صورت زیر تعریف می‌شود:

$$
(a, b) = \{\{a\}, \{a, b\}\}.
$$

برای هر دو مجموعهٔ $A$ و $B$، :cloze[حاصل‌ضرب دکارتی]{hint="مجموعهٔ همهٔ زوج‌های مرتب با مؤلفهٔ اول در A و مؤلفهٔ دوم در B"} (Cartesian product) دو مجموعهٔ $A$ و $B$ که با $A \times B$ نشان داده می‌شود، یگانه مجموعه‌ای است که چنین مشخص می‌شود:

$$
A \times B = \{x : \exists a \in A\,\exists b \in B\,(x = (a, b))\}.
$$
:::

هالموس (بخش ۶) با تکیه بر [[axiom-of-pairing|اصل موضوع جفت‌سازی]]، [[axiom-of-unions-and-arbitrary-intersections|اصل موضوع اجتماع و اشتراک‌های دلخواه]]، [[complements-de-morgan-and-axiom-of-powers|متمم‌ها، قوانین دمورگان و اصل موضوع توان]]، [[axiom-of-specification-and-russells-paradox|اصل موضوع تصریح و پارادوکس راسل]] و [[axiom-of-extension|اصل موضوع گسترش]] نشان می‌دهد که $A \times B$ به‌راستی یک مجموعه است: اگر $a \in A$ و $b \in B$، آنگاه $\{a\} \subseteq A \cup B$ و $\{a, b\} \subseteq A \cup B$، پس هر دو عضو $\mathcal{P}(A \cup B)$ هستند. بنابراین $(a, b) \subseteq \mathcal{P}(A \cup B)$، یعنی $(a, b) \in \mathcal{P}(\mathcal{P}(A \cup B))$، و اصل موضوع تصریح اجازه می‌دهد $A \times B$ را از آن جدا کنیم.

---

## ۲. خاصیت تعیین‌کنندهٔ زوج‌های مرتب

ساخت صریح $(a, b)$ تنها زمانی شایستهٔ نام *زوج مرتب* است که هر زوج به‌طور یکتا با مختصاتش مشخص شود:

$$
(a, b) = (x, y) \iff a = x \land b = y.
$$

:::proof[برهان یکتایی مختصات در بخش ۶ هالموس]{foldable}
برگشت ($\Leftarrow$) بدیهی است. برای جهت ($\Rightarrow$) نخست توجه کنید که اگر $a = b$ باشد، آنگاه $(a, b) = \{\{a\}\}$ تک‌عضوی است؛ و برعکس، اگر $(a, b)$ تک‌عضوی باشد، آنگاه $\{a\} = \{a, b\}$، پس $b \in \{a\}$ و در نتیجه $a = b$.

اکنون فرض کنید $(a, b) = (x, y)$. اگر $a = b$ باشد، هر دو مجموعهٔ $(a, b)$ و $(x, y)$ تک‌عضوی‌اند، پس $x = y$؛ و چون $\{x\} \in (a, b)$ و $\{a\} \in (x, y)$، نتیجه می‌شود $a = b = x = y$.

اگر $a \neq b$ باشد، هر دو مجموعهٔ $(a, b)$ و $(x, y)$ دقیقاً یک مجموعهٔ تک‌عضوی دارند — به‌ترتیب $\{a\}$ و $\{x\}$ — پس $a = x$. همچنین هر دو دقیقاً یک جفت نامرتبِ غیرتک‌عضوی دارند — به‌ترتیب $\{a, b\}$ و $\{x, y\}$ — بنابراین $\{a, b\} = \{x, y\}$ و در نتیجه $b \in \{x, y\}$. از آنجا که $b \neq x$ (وگرنه $a = x = b$ می‌شد)، ناگزیر $b = y$ است. $\blacksquare$
:::

---

## ۳. مجموعه‌های زوج‌های مرتب، تصویرها و صرفه‌جویی مفهومی

هر زیرمجموعهٔ $A \times B$ مجموعه‌ای از زوج‌های مرتب است. هالموس (بخش ۶) عکس این مطلب را نیز ثابت می‌کند: اگر $R$ مجموعه‌ای باشد که هر عضوش یک زوج مرتب است، آنگاه مجموعه‌های $A$ و $B$ وجود دارند که $R \subseteq A \times B$. به‌راستی، برای هر $x = \{\{a\}, \{a, b\}\} \in R$ داریم $\{a, b\} \in \bigcup R$ و در نتیجه $a, b \in \bigcup\bigcup R$؛ پس می‌توان گرفت $A = B = \bigcup\bigcup R$.

با به‌کارگیری اصل موضوع تصریح، کوچک‌ترین چنین مجموعه‌هایی به‌دست می‌آیند که **تصویرهای** (projections) $R$ بر مختصهٔ اول و دوم نامیده می‌شوند:

$$
A = \{a : \exists b\,((a, b) \in R)\}, \qquad B = \{b : \exists a\,((a, b) \in R)\}.
$$

هالموس یادآور می‌شود که تعریف کوراتوفسکی ویژگی‌های عارضی نیز دارد — مانند $\{a, b\} \in (a, b)$ — که صرفاً محصول شیوهٔ کدگذاری‌اند و نه خصلت‌های ذاتی زوج مرتب. این ساختگی بودن بهای اندکی است که برای صرفه‌جویی مفهومی می‌پردازیم: همین که یکتایی مختصات، حاصل‌ضرب دکارتی و تصویرها اثبات شدند، دیگر هرگز نیازی به باز کردن آکولادهای صریح تعریف نخواهد بود.

:::question[ساخت مثال توسط یادگیرنده]
برای $a = \emptyset$ و $b = \{\emptyset\}$ اعضای $(a, b)$ و $(b, a)$ را به‌طور صریح بنویسید و نشان دهید که $(a, b) \neq (b, a)$.
:::
