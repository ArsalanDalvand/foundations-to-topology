---
uid: MK-7PHF2Y
kind: concept
subtype: structure
slug: separated-sets-and-connectedness
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:5cb6a370ba57"
translators:
  - "process:ai-translator/2.0"
title_fa: "۲.۴۵–۲.۴۶ — مجموعه‌های جداشده و همبندی"
title_en: "2.45–2.46 — Separated Sets and Connectedness (2.45-2.46)"
aliases:
  - "مجموعه‌های جداشده"
  - "مجموعهٔ همبند"
slogan_fa: "تعریف دو مجموعهٔ جداشده و مجموعهٔ همبند همراه با تمایز میان مجزا بودن و جداشده بودن"
slogan_en: "Definition of separated sets and connected sets, distinguishing disjoint from separated"
msc_primary: '54D05'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: understand
bloom_knowledge: conceptual
dok: 2
sources:
  - rudin-pma-3e#Sec2.45-2.46:p42-43
authors:
  - human:arsalan-dalvand
created: '2026-12-03T23:03:31Z'
updated: '2026-12-03T23:03:31Z'
rel_requires:
  - closure-of-a-set-and-supremum-membership
tags:
  - مجموعه‌های_جداشده
  - همبندی
  - بستار
  - فضای_متری
  - رودین
---

:::abstract[انگیزه و شهود]
برای صورت‌بندی دقیق این مفهوم که زیرمجموعه‌ای از یک فضای متری یک‌پارچه است، **مجزا بودن** (disjointness) به‌تنهایی بیش از اندازه ضعیف است: بازهٔ $[0, 1]$ و قطعهٔ $(1, 2)$ مجزا هستند اما در نقطهٔ $1$ بی‌فاصله به هم می‌رسند. بخش‌های ۲.۴۵–۲.۴۶ رودین مجزا بودن را به **مجموعه‌های جداشده** (separated sets) تقویت می‌کنند تا هیچ‌یک از دو تکه شامل نقطهٔ حدی دیگری نباشد.
:::

---

## ۱. تعریف‌های صوری (رودین ۲.۴۵–۲.۴۶، صص ۴۲–۴۳)

:::definition[مجموعه‌های جداشده و مجموعه‌های همبند]{#definition}
فرض کنید $X$ یک فضای متری باشد.

1. دو زیرمجموعهٔ $A$ و $B$ از $X$ را :cloze[جداشده]{hint="هیچ‌یک با بستار دیگری اشتراک ندارد"} می‌نامند هرگاه هر دو شرط زیر برقرار باشد:

$$
A \cap \overline{B} = \emptyset, \qquad \overline{A} \cap B = \emptyset,
$$

یعنی هیچ نقطه‌ای از $A$ در **بستار** (closure) مجموعهٔ $B$ قرار نگیرد و هیچ نقطه‌ای از $B$ در بستار مجموعهٔ $A$ نباشد ([[closure-of-a-set-and-supremum-membership|بستار مجموعه و عضویت سوپریمم در بستار]]).
2. مجموعهٔ $E \subseteq X$ را :cloze[همبند]{hint="اجتماع دو مجموعهٔ ناتهی و جداشده نیست"} (connected) می‌نامند هرگاه $E$ اجتماع دو مجموعهٔ ناتهی و جداشده نباشد.
:::

### تذکر ۲.۴۶ رودین: جداشده در برابر مجزا

مجموعه‌های جداشده همواره **مجزا** (از هم جدا) هستند؛ زیرا از $A \subseteq \overline{A}$ نتیجه می‌شود $A \cap B \subseteq \overline{A} \cap B = \emptyset$. با این حال، مجموعه‌های مجزا لزوماً جداشده **نیستند**:

* **مجزا اما نه جداشده:** بازهٔ $[0, 1]$ و قطعهٔ $(1, 2)$ در $\mathbb{R}^1$ در شرط $[0, 1] \cap (1, 2) = \emptyset$ صدق می‌کنند، اما جداشده نیستند؛ زیرا $1 \in [0, 1]$ نقطهٔ حدی $(1, 2)$ است و بنابراین $[0, 1] \cap \overline{(1, 2)} = \{1\} \neq \emptyset$.
* **جداشده (و مجزا):** قطعه‌های باز $(0, 1)$ و $(1, 2)$ در $\mathbb{R}^1$ جداشده *هستند*؛ زیرا $\overline{(0, 1)} \cap (1, 2) = [0, 1] \cap (1, 2) = \emptyset$ و $(0, 1) \cap \overline{(1, 2)} = (0, 1) \cap [1, 2] = \emptyset$.

---

## ۲. آزمون سریع تشخیص

برای بررسی اینکه آیا دو زیرمجموعهٔ $A, B \subseteq X$ جداشده هستند یا نه:

1. بررسی کنید $A \cap B = \emptyset$ باشد (اگر نقطهٔ مشترکی داشته باشند، بی‌درنگ جداشده نیستند).
2. بسنجید آیا هیچ نقطه‌ای از $A$ نقطهٔ حدی $B$ هست یا نه (یعنی $A \cap \overline{B} = \emptyset$).
3. بسنجید آیا هیچ نقطه‌ای از $B$ نقطهٔ حدی $A$ هست یا نه (یعنی $\overline{A} \cap B = \emptyset$).

---

## ۳. مثال‌های کانونی، نامثال‌ها و مقایسه

* **مجموعه‌های همبند کانونی:** هر تک‌عضوی $\{p\}$ و مجموعهٔ تهی $\emptyset$ به‌طور تهی همبند هستند (نمی‌توان آن‌ها را به دو زیرمجموعهٔ ناتهی افراز کرد). روی $\mathbb{R}^1$ هر بازه (مانند $[0, 1]$ یا $(a, b)$) همبند است ([[theorem-connected-subsets-of-r|قضیهٔ مشخصه‌سازی زیرمجموعه‌های همبند خط حقیقی]]).
* **مجموعه‌های ناهمبند کانونی:** مجموعهٔ $E = (0, 1) \cup (1, 2)$ با دو تکهٔ جداشدهٔ $A = (0, 1)$ و $B = (1, 2)$ ناهمبند است. اعداد گویا $\mathbb{Q} \subseteq \mathbb{R}^1$ با $A = \mathbb{Q} \cap (-\infty, \sqrt{2})$ و $B = \mathbb{Q} \cap (\sqrt{2}, \infty)$ ناهمبندند. مجموعهٔ کانتور $P$ ([[cantor-set-construction-and-properties|ساختار و خواص مجموعهٔ کانتور]]) نیز با $P \cap [0, 1/3]$ و $P \cap [2/3, 1]$ ناهمبند است.

| معیار | مجموعه‌های مجزا | مجموعه‌های جداشده |
| :--- | :--- | :--- |
| شرط تعریفی | $A \cap B = \emptyset$ | $A \cap \overline{B} = \emptyset$ و $\overline{A} \cap B = \emptyset$ |
| مجاز بودن تماس مرزی | بله ($1 \in [0, 1] \cap \overline{(1, 2)}$) | خیر |
| نمونهٔ متمایزکننده در $\mathbb{R}^1$ | $[0, 1]$ و $(1, 2)$ | $(0, 1)$ و $(1, 2)$ |

:::question[چالش مثال‌سازی فراگیر]
دو زیرمجموعهٔ ناتهی و مجزا مانند $A, B \subseteq \mathbb{R}^1$ بیابید که شرط $\overline{A} \cap B = \emptyset$ برقرار باشد اما $A \cap \overline{B} \neq \emptyset$ نقض شود (تا روشن شود چرا *هر دو* شرط تعریف ۲.۴۵ لازم هستند).
:::
