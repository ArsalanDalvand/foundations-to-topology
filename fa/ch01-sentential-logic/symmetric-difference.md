---
uid: MK-SPN07W
kind: concept
subtype: structure
slug: symmetric-difference
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:63600024f145"
translators:
  - "process:ai-translator/2.0"
title_fa: "تفاضل متقارن"
title_en: "Symmetric Difference"
aliases: []
slogan_fa: "مجموعهٔ عضوهایی که دقیقاً در یکی از دو مجموعه حضور دارند"
slogan_en: "The set of elements belonging to either A or B, but not both"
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
  - velleman-3e#Sec1.4:p36-41
authors:
  - human:arsalan-dalvand
created: '2026-12-03T20:06:37Z'
updated: '2026-12-03T20:06:37Z'
rel_requires:
  - set-intersection-union-and-difference
tags:
  - نظریه_مجموعه‌ها
  - تفاضل_متقارن
---

:::abstract[انگیزه و شهود]
در حالی که اجتماع $A \cup B$ متناظر با «یای» شمولی است، در ریاضیات بارها به مجموعهٔ عضوهایی نیاز داریم که **یا در $A$ و یا در $B$ باشند، اما نه در هر دو**. **تفاضل متقارن** (symmetric difference) با نماد $A \triangle B$ دقیقاً همین ناحیهٔ طردی را بیان می‌کند و دو فرمول جبری متفاوت اما همواره برابر دارد.
:::

---

## ۱. تعریف صوری

:::definition[تفاضل متقارن]{#definition}
فرض کنید $A$ و $B$ دو مجموعه باشند (وِلمن، بخش ۱.۴، صص ۳۷–۳۸). :cloze[تفاضل متقارن]{hint="عضوهای موجود در A یا B اما نه در هر دو"} دو مجموعهٔ $A$ و $B$، که با $A \triangle B$ نمایش داده می‌شود، مجموعهٔ همهٔ اشیایی است که عضو یکی از دو مجموعهٔ $A$ یا $B$ باشند، اما نه هر دو:

$$
A \triangle B = (A \setminus B) \cup (B \setminus A) = (A \cup B) \setminus (A \cap B).
$$
:::

این دو توصیف همواره برابرند؛ زیرا اگر $P$ را به‌جای $x \in A$ و $Q$ را به‌جای $x \in B$ بنویسیم، صورت‌های منطقی $(P \land \neg Q) \lor (Q \land \neg P)$ و $(P \lor Q) \land \neg(P \land Q)$ جدول‌های ارزش یکسانی دارند (وِلمن، شکل ۱.۱۳؛ بنگرید به [[logical-equivalence|هم‌ارزی منطقی]]).

| $P$ ($x \in A$) | $Q$ ($x \in B$) | $(P \lor Q) \land \neg(P \land Q)$ | $(P \land \neg Q) \lor (Q \land \neg P)$ |
| :--- | :--- | :--- | :--- |
| F | F | F | F |
| F | T | T | T |
| T | F | T | T |
| T | T | F | F |

---

## ۲. آزمون سریع تشخیص

1. **آزمون عضویت:** شیء $x$ در $A \triangle B$ قرار دارد اگر و تنها اگر $x$ دقیقاً عضو **یکی** از دو مجموعهٔ $A$ و $B$ باشد.
2. **حذف هم‌پوشانی:** هر عضو $A \cap B$ از $A \triangle B$ کنار گذاشته می‌شود؛ اگر $A$ و $B$ مجزا باشند، آنگاه $A \triangle B = A \cup B$.
3. **بررسی تقارن:** برخلاف تفاضل عادی $A \setminus B$، تفاضل متقارن خاصیت تقارن دارد: $A \triangle B = B \triangle A$.

---

## ۳. مثال‌ها، نامثال‌ها و چالش یادگیرنده

* **مثال کانونی (وِلمن، مثال ۱.۴.۲):** فرض کنید $A = \{1, 2, 3, 4, 5\}$ و $B = \{2, 4, 6, 8, 10\}$ باشد. آنگاه $A \cup B = \{1, 2, 3, 4, 5, 6, 8, 10\}$ و $A \cap B = \{2, 4\}$، پس $(A \cup B) \setminus (A \cap B) = \{1, 3, 5, 6, 8, 10\}$. به همین ترتیب $A \setminus B = \{1, 3, 5\}$ و $B \setminus A = \{6, 8, 10\}$، که دقیقاً همان اجتماع $(A \setminus B) \cup (B \setminus A) = \{1, 3, 5, 6, 8, 10\}$ را می‌دهد.
* **نامثال (خلط با $A \setminus B$):** برای همین دو مجموعه، $6 \in A \triangle B$ زیرا $6 \in B \setminus A$، در حالی که $6 \notin A \setminus B$. هر دو ناحیه را در [[venn-diagram-set-operations-lab|آزمایشگاه نمودار ون عملیات مجموعه‌ای]] مقایسه کنید.

:::question[مثال ساخت یادگیرنده]
دو مجموعهٔ ناتهی $A$ و $B$ بیابید به‌طوری که $A \triangle B = \emptyset$ باشد و توضیح دهید چه شرطی تهی شدن $A \triangle B$ را ایجاب می‌کند.
:::

| ویژگی | تفاضل مجموعه‌ها $A \setminus B$ | تفاضل متقارن $A \triangle B$ |
| :--- | :--- | :--- |
| حساسیت به ترتیب | نامتقارن (در حالت کلی $A \setminus B \neq B \setminus A$) | متقارن ($A \triangle B = B \triangle A$) |
| عضوهای مختص $B$ | حذف می‌شوند | شامل می‌شوند |
| عضوهای $A \cap B$ | حذف می‌شوند | حذف می‌شوند |
