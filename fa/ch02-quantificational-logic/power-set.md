---
uid: MK-HEW71Y
kind: concept
subtype: structure
slug: power-set
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:4365929934fd"
translators:
  - "process:ai-translator/2.0"
title_fa: مجموعهٔ توانی
title_en: Power Set
aliases: []
slogan_fa: 'مجموعهٔ تمام زیرمجموعه‌های یک مجموعه و قاعدهٔ باز کردن نماد بیرونی‌تر'
slogan_en: 'The family of all subsets of a set and the outermost-symbol expansion rule'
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
  - velleman-3e#Sec2.3:p80-81
authors:
  - human:arsalan-dalvand
created: '2026-12-03T20:26:09Z'
updated: '2026-12-03T20:26:09Z'
rel_requires:
  - subset-and-set-equality
tags:
  - منطق_سوری
  - نظریه_مجموعه‌ها
  - مجموعه_توانی
  - quantificational-logic
  - set-theory
  - power-set
---

:::abstract[انگیزه و شهود]
هر چیزی—از جمله مجموعه‌های دیگر—می‌تواند عضو یک مجموعه باشد. گرد آوردن تمام زیرمجموعه‌های یک مجموعهٔ مفروض $A$ در یک خانواده، **مجموعهٔ توانی** (power set) $\mathcal{P}(A)$ را پدید می‌آورد و رابطهٔ زیرمجموعه بودن $x \subseteq A$ از [[subset-and-set-equality|زیرمجموعه و برابری مجموعه‌ها]] را به گزارهٔ عضویت $x \in \mathcal{P}(A)$ تبدیل می‌کند.
:::

---

## ۱. تعریف رسمی

:::definition[مجموعهٔ توانی]{#definition}
فرض کنید $A$ یک مجموعه باشد (وِلمن، §۲.۳ تعریف ۲.۳.۲، ص ۸۰). :cloze[مجموعهٔ توانی]{hint="مجموعه‌ای که اعضای آن تمام زیرمجموعه‌های A هستند"} مجموعهٔ $A$ که با $\mathcal{P}(A)$ نشان داده می‌شود، مجموعه‌ای است که اعضای آن تمام زیرمجموعه‌های $A$ باشند:
$$
\mathcal{P}(A) = \{x \mid x \subseteq A\}.
$$
:::

بنا بر آزمون عضویت (وِلمن، §۲.۳ مثال ۲.۳.۳(۱)، ص ۸۰)، گزارهٔ $x \in \mathcal{P}(A)$ دقیقاً به معنای $x \subseteq A$ است که به صورت $\forall y (y \in x \to y \in A)$ باز می‌شود.

---

## ۲. قاعدهٔ باز کردن نماد بیرونی‌تر

هنگام باز کردن عبارت‌های مرکبِ شامل مجموعهٔ توانی، وِلمن توصیه می‌کند همواره ابتدا **بیرونی‌ترین** نماد را باز کنید (§۲.۳، ص ۸۱):

1. **$x \in \mathcal{P}(A \cap B)$ (مثال ۲.۳.۳(۴)، ص ۸۱):** مجموعهٔ توانی بیرونی‌ترین نماد است؛ پس ابتدا $\forall y (y \in x \to y \in A \cap B)$ و سپس $\forall y [y \in x \to (y \in A \land y \in B)]$ را می‌نویسیم.
2. **$x \in \mathcal{P}(A) \cap \mathcal{P}(B)$ (مثال ۲.۳.۳(۵)، ص ۸۱):** اشتراک بیرونی‌ترین نماد است؛ پس ابتدا $(x \in \mathcal{P}(A)) \land (x \in \mathcal{P}(B))$ و سپس $\forall y (y \in x \to y \in A) \land \forall y (y \in x \to y \in B)$ به‌دست می‌آید.
3. **$\mathcal{P}(A) \subseteq \mathcal{P}(B)$ (مثال ۲.۳.۳(۲)، ص ۸۰):** زیرمجموعه بیرونی‌ترین نماد است؛ پس حاصل $\forall x [\forall y (y \in x \to y \in A) \to \forall y (y \in x \to y \in B)]$ می‌شود.

وِلمن یادآور می‌شود (ص ۸۱) که صورت‌های بازشدهٔ $x \in \mathcal{P}(A \cap B)$ و $x \in \mathcal{P}(A) \cap \mathcal{P}(B)$ هم‌ارز منطقی‌اند؛ بنابراین برای هر دو مجموعهٔ $A$ و $B$ داریم $\mathcal{P}(A \cap B) = \mathcal{P}(A) \cap \mathcal{P}(B)$ (در حالی که جایگزین کردن $\cap$ با $\cup$ به‌طور کلی نادرست است).

---

## ۳. مثال‌های کانونی و پیوند به دام رایج

* **مجموعهٔ دوعضوی (وِلمن، ص ۸۰):** برای $A = \{7, 12\}$، چهار زیرمجموعه عبارت‌اند از $\emptyset$، $\{7\}$، $\{12\}$ و $\{7, 12\}$؛ پس $\mathcal{P}(A) = \{\emptyset, \{7\}, \{12\}, \{7, 12\}\}$.
* **مجموعهٔ تهی (وِلمن، ص ۸۰):** هرچند $\emptyset$ هیچ عضوی ندارد، یک زیرمجموعه دارد (خودِ $\emptyset$)؛ پس $\mathcal{P}(\emptyset) = \{\emptyset\} \neq \emptyset$.
* **خانوادهٔ زیرمجموعه‌ها (وِلمن، ص ۸۰):** اگر $C$ مجموعهٔ همهٔ درس‌ها و $C_s \subseteq C$ مجموعهٔ درس‌های گرفته‌شده توسط دانشجوی $s \in S$ باشد، آنگاه برای هر $s$ داریم $C_s \in \mathcal{P}(C)$ و بنابراین $\mathcal{F} = \{C_s \mid s \in S\} \subseteq \mathcal{P}(C)$. برای مرز دقیق میان $\in$ و $\subseteq$ بنگرید به [[pitfall-element-vs-subset-in-power-sets|دام تفاوت عضو بودن و زیرمجموعه بودن در مجموعهٔ توانی]].

:::question[مثال ساخت یادگیرنده]
یک مجموعهٔ تک‌عضوی $A = \{a\}$ انتخاب کنید، تمام اعضای $\mathcal{P}(A)$ را فهرست کنید و بررسی نمایید کدام‌یک از گزاره‌های $a \in \mathcal{P}(A)$ و $\{a\} \in \mathcal{P}(A)$ درست است.
:::
