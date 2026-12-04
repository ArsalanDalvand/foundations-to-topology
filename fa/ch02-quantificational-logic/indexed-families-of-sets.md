---
uid: MK-FWM9BH
kind: concept
subtype: structure
slug: indexed-families-of-sets
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:49ab92cc41c9"
translators:
  - "process:ai-translator/2.0"
title_fa: خانواده‌های اندیس‌دار مجموعه‌ها
title_en: Indexed Families of Sets
aliases: []
slogan_fa: 'برچسب‌گذاری اعضای یک خانواده با مجموعهٔ اندیس و نمادگذاری اشتراک و اجتماع اندیس‌دار'
slogan_en: 'Labeling sets by an index set and writing indexed intersections and unions'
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
  - velleman-3e#Sec2.3:p78-80,84-86
authors:
  - human:arsalan-dalvand
created: '2026-12-03T20:26:09Z'
updated: '2026-12-03T20:26:09Z'
rel_requires:
  - union-and-intersection-of-a-family
tags:
  - منطق_سوری
  - نظریه_مجموعه‌ها
  - خانواده_اندیس‌دار
  - quantificational-logic
  - set-theory
  - indexed-family
---

:::abstract[انگیزه و شهود]
به‌جای آزمودن تک‌تک اشیای نامزد با یک گزاره‌نما در قالب $\{x \mid P(x)\}$، اغلب یک مجموعه یا خانواده را با تغییر دادن برچسب $i$ روی یک **مجموعهٔ اندیس** (index set) $I$ می‌سازیم. **خانواده‌های اندیس‌دار مجموعه‌ها** (indexed families of sets) نمادگذاری استاندارد $\bigcap_{i \in I} A_i$ و $\bigcup_{i \in I} A_i$ را که در سراسر آنالیز و توپولوژی به‌کار می‌رود، مستقیماً بر پایهٔ [[union-and-intersection-of-a-family|اجتماع و اشتراک یک خانواده از مجموعه‌ها]] فراهم می‌کنند.
:::

---

## ۱. تعریف رسمی

:::definition[خانوادهٔ اندیس‌دار و عمل‌های اندیس‌دار]{#definition}
فرض کنید $I$ مجموعه‌ای باشد که آن را :cloze[مجموعهٔ اندیس]{hint="مجموعهٔ برچسب‌های i که اعضا یا مجموعه‌ها را اندیس‌گذاری می‌کنند"} می‌نامیم (وِلمن، §۲.۳، ص ۷۸، ۸۴).

1. **خانوادهٔ اندیس‌دار اشیا:** اگر به ازای هر $i \in I$ شیء $x_i$ داده شده باشد، خانوادهٔ اندیس‌دار $A = \{x_i \mid i \in I\}$ چنین تعریف می‌شود:
   $$
   \begin{aligned}
   A &= \{x \mid \exists i \in I (x = x_i)\}, \\
   x \in \{x_i \mid i \in I\} &\iff \exists i \in I (x = x_i).
   \end{aligned}
   $$
2. **اجتماع و اشتراک اندیس‌دار مجموعه‌ها:** برای خانوادهٔ اندیس‌دار $\mathcal{F} = \{A_i \mid i \in I\}$ از مجموعه‌ها داریم:
   $$
   \bigcap_{i \in I} A_i = \bigcap \mathcal{F} = \{x \mid \forall i \in I (x \in A_i)\} \quad (I \neq \emptyset),
   $$
   $$
   \bigcup_{i \in I} A_i = \bigcup \mathcal{F} = \{x \mid \exists i \in I (x \in A_i)\}.
   $$
:::

اندیس‌ها لزوماً عدد نیستند: وِلمن (§۲.۳، ص ۷۸–۸۰) مجموعهٔ مادران $M = \{m_s \mid s \in S\}$ و مجموعهٔ درس‌ها $\mathcal{F} = \{C_s \mid s \in S\}$ را با مجموعهٔ $S$ از همهٔ دانشجویان اندیس‌گذاری می‌کند.

---

## ۲. آزمون سریع تشخیص

1. **صورت جایگزینی:** عبارت‌هایی مانند $\{n^2 \mid n \in \mathbb{N}_0\}$ به معنای $\{x \mid \exists n \in \mathbb{N}_0 (x = n^2)\}$ هستند (توجه کنید که $\mathbb{N}$ در وِلمن شامل $0$ است که ما مطابق قرارداد ثابت [[theory-foundations-to-topology|نظریهٔ مبانی تا توپولوژی]] آن را با $\mathbb{N}_0$ نشان می‌دهیم).
2. **متغیرهای اندیس متمایز:** برای بیان اینکه $\{n^2 \mid n \in \mathbb{N}_0\}$ و $\{n^3 \mid n \in \mathbb{N}_0\}$ مجزا نیستند، از دو متغیر جداگانه استفاده می‌کنیم: $\exists n \in \mathbb{N}_0 \exists m \in \mathbb{N}_0 (n^2 = m^3)$ با شاهد $64 = 8^2 = 4^3$ (وِلمن، مثال ۲.۳.۱(۳)، ص ۷۹).
3. **ترتیب سور و عمل مجموعه‌ای:** همواره بررسی کنید که آیا تفاضل مجموعه‌ها درون $\bigcup_{i \in I}$ قرار دارد یا بیرون آن.

---

## ۳. مثال‌های حل‌شده از کتاب درسی

* **خانوادهٔ اندیس‌دار عددی (وِلمن، §۲.۳ مثال ۲.۳.۷، ص ۸۴):** فرض کنید $I = \{1, 2, 3\}$ و $A_i = \{i, i+1, i+2, i+3\}$ باشد. با نوشتن $A_1 = \{1, 2, 3, 4\}$، $A_2 = \{2, 3, 4, 5\}$ و $A_3 = \{3, 4, 5, 6\}$ به‌دست می‌آوریم $\bigcap_{i \in I} A_i = \{3, 4\}$ و $\bigcup_{i \in I} A_i = \{1, 2, 3, 4, 5, 6\}$.
* **حساسیت به ترتیب عمل‌ها (وِلمن، §۲.۳ مثال ۲.۳.۸(۳)–(۶)، ص ۸۵):** فرض کنید روی مجموعهٔ دانشجویان $S$، مجموعهٔ $L_s$ دانشجویان مورد علاقهٔ $s$ و $A_s$ دانشجویان مورد تحسین $s$ باشد:
  * مجموعهٔ $\bigcup_{s \in S} L_s \setminus \bigcup_{s \in S} A_s$ دربرگیرندهٔ دانشجویانی است که کسی آنان را دوست دارد اما **هیچ‌کس** تحسینشان نمی‌کند؛ در حالی که $\bigcup_{s \in S} (L_s \setminus A_s)$ شامل دانشجویانی است که دست‌کم یک $s$ آنان را دوست دارد ولی تحسین نمی‌کند (هرچند ممکن است دیگران تحسینشان کنند).
  * در مقابل، با پخش‌پذیری $\forall$ روی $\land$ داریم $(\bigcap_{s \in S} L_s) \cap (\bigcap_{s \in S} A_s) = \bigcap_{s \in S} (L_s \cap A_s)$.

:::question[مثال ساخت یادگیرنده]
برای $I = \{1, 2\}$ دو مجموعهٔ کوچک $A_1$ و $A_2$ تعریف کنید به‌طوری که $\bigcap_{i \in I} A_i = \{0\}$ و $\bigcup_{i \in I} A_i = \{-1, 0, 1\}$ شود.
:::
