---
uid: MK-BQKMSN
kind: concept
subtype: structure
slug: set-intersection-union-and-difference
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:63421f84463e"
translators:
  - "process:ai-translator/2.0"
title_fa: "اشتراک، اجتماع و تفاضل مجموعه‌ها"
title_en: "Set Intersection, Union, and Difference"
aliases: []
slogan_fa: "عملگرهای پایهٔ مجموعه‌ای متناظر با عطف، فصل و نقیض در منطق"
slogan_en: "Core set operations corresponding to logical conjunction, disjunction, and negation"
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
  - velleman-3e#Sec1.4:p35-39
authors:
  - human:arsalan-dalvand
created: '2026-12-03T20:06:37Z'
updated: '2026-12-03T20:06:37Z'
rel_requires:
  - truth-sets-and-elementhood-test
tags:
  - نظریه_مجموعه‌ها
  - عملگرهای_مجموعه‌ای
---

:::abstract[انگیزه و شهود]
اگر $A$ مجموعهٔ درستی گزاره‌نمای $P(x)$ و $B$ مجموعهٔ درستی $Q(x)$ باشد، مجموعه‌های درستی $P(x) \land Q(x)$، $P(x) \lor Q(x)$ و $\neg P(x)$ چه هستند؟ اشتراک، اجتماع و تفاضل مجموعه‌ها با ارتقای رابط‌های منطقی در [[basic-logical-connectives|رابط‌های منطقی پایه]] به عملگرهای روی مجموعه‌ها، به این پرسش پاسخ مستقیم می‌دهند.
:::

---

## ۱. تعریف صوری

:::definition[اشتراک، اجتماع و تفاضل مجموعه‌ها]{#definition}
فرض کنید $A$ و $B$ دو مجموعه باشند (وِلمن، تعریف ۱.۴.۱).

1. **اشتراک** (intersection): :cloze[اشتراک]{hint="عضوهای مشترک بین A و B"} دو مجموعهٔ $A$ و $B$ عبارت است از
   $$
   A \cap B = \{x \mid x \in A \land x \in B\}.
   $$
2. **اجتماع** (union): :cloze[اجتماع]{hint="عضوهای موجود در A یا B یا هر دو"} دو مجموعهٔ $A$ و $B$ (با «یای» شمولی) عبارت است از
   $$
   A \cup B = \{x \mid x \in A \lor x \in B\}.
   $$
3. **تفاضل** (set difference): :cloze[تفاضل]{hint="عضوهای A که در B نیستند"} مجموعهٔ $A$ منهای $B$ عبارت است از
   $$
   A \setminus B = \{x \mid x \in A \land x \notin B\}.
   $$
:::

هنگامی که $A = \{x \mid P(x)\}$ و $B = \{x \mid Q(x)\}$ بر دامنهٔ سخن $U$ تعریف شده باشند، مجموعه‌های درستی $P(x) \land Q(x)$، $P(x) \lor Q(x)$ و $\neg P(x)$ به‌ترتیب برابر $A \cap B$، $A \cup B$ و $U \setminus A$ هستند. برای مشاهدهٔ دیداری هر ناحیه، بنگرید به [[venn-diagram-set-operations-lab|آزمایشگاه نمودار ون عملیات مجموعه‌ای]].

---

## ۲. آزمون سریع تشخیص

1. **بسط عضویت:** گزارهٔ $x \in A \cap B$ را به $x \in A \land x \in B$، گزارهٔ $x \in A \cup B$ را به $x \in A \lor x \in B$ و گزارهٔ $x \in A \setminus B$ را به $x \in A \land \neg(x \in B)$ ترجمه کنید.
2. **شمولی بودن اجتماع:** به یاد داشته باشید که «یا» در تعریف $A \cup B$ همواره شمولی است (بنگرید به [[pitfall-exclusive-vs-inclusive-or|دام یای شمولی و یای طردی]])؛ عضوهای مشترکِ $A$ و $B$ نیز به $A \cup B$ تعلق دارند.
3. **انضباط نوعی:** رابط‌های منطقی ($\land, \lor, \neg$) **گزاره‌ها** را ترکیب می‌کنند، اما عملگرهای مجموعه‌ای ($\cap, \cup, \setminus$) **مجموعه‌ها** را ترکیب می‌کنند.

---

## ۳. مثال‌ها، نامثال‌ها و چالش یادگیرنده

* **مثال‌های کانونی (وِلمن، مثال‌های ۱.۴.۲ و ۱.۴.۳):**
  * برای $A = \{1, 2, 3, 4, 5\}$ و $B = \{2, 4, 6, 8, 10\}$ داریم: $A \cap B = \{2, 4\}$، $A \cup B = \{1, 2, 3, 4, 5, 6, 8, 10\}$ و $A \setminus B = \{1, 3, 5\}$.
  * فرض کنید $M(x)$ گزارهٔ «$x$ مرد است» و $H(x)$ گزارهٔ «$x$ موی قهوه‌ای دارد» باشد. اگر $A = \{x \mid M(x)\}$ و $B = \{x \mid H(x)\}$، آنگاه $A \setminus B = \{x \mid M(x) \land \neg H(x)\}$ مجموعهٔ مردانی است که موی قهوه‌ای ندارند.
* **نامثال‌ها (خطاهای مقولهٔ نحوی):** عبارت‌هایی مانند $A \land B$ یا $P(x) \cap Q(x)$ کاملاً بی‌معنا هستند و هرگز نباید نوشته شوند.

:::question[مثال ساخت یادگیرنده]
دو مجموعهٔ ناتهی $A$ و $B$ بیابید به‌طوری که $A \setminus B = A$ و $A \cap B = \emptyset$ باشد و پاسخ خود را با آزمون‌های عضویت راستی‌آزمایی کنید.
:::

| عملگر مجموعه‌ای | صورت آزمون عضویت | رابط منطقی متناظر |
| :--- | :--- | :--- |
| $A \cap B$ | $x \in A \land x \in B$ | عطف ($\land$) |
| $A \cup B$ | $x \in A \lor x \in B$ | فصل شمولی ($\lor$) |
| $A \setminus B$ | $x \in A \land \neg(x \in B)$ | عطف همراه با نقیض ($\land, \neg$) |
