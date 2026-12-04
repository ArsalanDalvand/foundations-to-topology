---
uid: MK-J1JRXS
kind: assertion
subtype: theorem
slug: theorem-cantor-power-set
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:700645b15410"
translators:
  - "process:ai-translator/2.0"
title_fa: "قضیهٔ کانتور دربارهٔ مجموعهٔ توانی و ناشمارایی"
title_en: "Cantor's Theorem on Power Sets and Uncountability"
aliases: []
slogan_fa: "هیچ مجموعه‌ای با مجموعهٔ توانی خود هم‌توان نیست و مجموعهٔ دنباله‌های دودویی ناشماراست"
slogan_en: "No set is equipotent to its power set, and binary sequences are uncountable"
msc_primary: '03E10'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: understand
bloom_knowledge: conceptual
dok: 3
verification_tier: L0_schema
sources:
  - halmos-nst#Sec23
  - rudin-pma-3e#Sec2.14
authors:
  - human:arsalan-dalvand
created: '2026-12-03T21:45:01Z'
updated: '2026-12-03T21:45:01Z'
rel_requires:
  - equipotence-and-dominance
  - countable-sets-and-infinite-subsets
tags:
  - قضیه_کانتور
  - مجموعه_توانی
  - استدلال_قطری
  - مجموعه‌های_ناشمارا
  - هالموس
  - رودین
---

:::abstract[پیام محوری و شهود]
پس از دیدن شمارا بودن $\mathbb{Z}$، $\mathbb{N} \times \mathbb{N}$ و $\mathbb{Q}$ ([[countable-union-and-countability-of-q|اجتماع شمارای مجموعه‌های شمارا و شمارایی اعداد گویا]])، ممکن است حدس بزنید که هر مجموعهٔ نامتناهی شماراست. قضیهٔ کانتور (هالموس بخش ۲۳) این حدس را در هم می‌شکند: گرفتن **مجموعهٔ توانی** (power set) $\mathcal{P}(X)$ همواره عدد اصلی اکیداً بزرگ‌تری می‌سازد، سلسله‌مراتبی بی‌پایان از نامتناهی‌ها پدید می‌آورد و بی‌درنگ ثابت می‌کند که $\{0, 1\}^{\mathbb{N}}$ ناشماراست (قضیهٔ ۲.۱۴ رودین).
:::

---

## ۱. بیان صوری (هالموس بخش ۲۳)

از [[equipotence-and-dominance|هم‌توانی و برتری کاردینالی]] به‌یاد بیاورید که $Y$ *اکیداً بر $X$ غلبه دارد* (می‌نویسیم $X \prec Y$) هرگاه $X \precsim Y$ و $X$ با $Y$ هم‌توان نباشد.

:::theorem[قضیهٔ کانتور]{#statement}
فرض کنید :hyp[$X$ مجموعه‌ای دلخواه باشد]{#H1}. آنگاه :goal[مجموعهٔ توانی $\mathcal{P}(X)$ اکیداً بر $X$ غلبه دارد، یعنی $X \prec \mathcal{P}(X)$]{#G} (هالموس بخش ۲۳).
:::

---

## ۲. ناشمارایی دنباله‌های دودویی (قضیهٔ ۲.۱۴ رودین و هالموس بخش ۲۳)

چون هر زیرمجموعهٔ $S \subseteq X$ به‌طور دوسویی متناظر با تابع مشخصهٔ $\chi_S : X \to \{0, 1\}$ است ([[functions-domain-range-and-restriction|توابع، دامنه، برد و تحدید]])، داریم $\mathcal{P}(X) \sim \{0, 1\}^X$؛ در نتیجه قضیهٔ کانتور برای هر مجموعهٔ $X$ حکم $X \prec \{0, 1\}^X$ را نتیجه می‌دهد.

:::corollary[ناشمارایی دنباله‌های دودویی]{#cor-binary-sequences}
فرض کنید $A = \{0, 1\}^{\mathbb{N}}$ مجموعهٔ همهٔ دنباله‌های نامتناهی باشد که جمله‌های آن‌ها رقم‌های $0$ و $1$ هستند (مانند $1, 0, 0, 1, 0, 1, 1, 1, \dots$). آنگاه $A$ **ناشمارا** است (قضیهٔ ۲.۱۴ رودین، ص ۳۰؛ هالموس بخش ۲۳ برای $2^\omega$).
:::

* **نبود بزرگ‌ترین عدد اصلی:** تکرار عملگر $\mathcal{P}$ روی $\mathbb{N}$ زنجیر اکیداً صعودی نامتناهی $\mathbb{N} \prec \mathcal{P}(\mathbb{N}) \prec \mathcal{P}(\mathcal{P}(\mathbb{N})) \prec \cdots$ را تولید می‌کند و نشان می‌دهد هیچ بزرگ‌ترین مجموعه‌ای وجود ندارد.
* **پیوند با $\mathbb{R}$ (رودین ص ۳۰):** از طریق بسط دودویی اعداد حقیقی، قضیهٔ ۲.۱۴ رودین نتیجه می‌دهد که مجموعهٔ اعداد حقیقی $\mathbb{R}$ ناشماراست.
* **توان کاردینالی در برابر توان ترتیبی (هالموس بخش ۲۳):** در اینجا $2^\omega$ نشانگر مجموعهٔ همهٔ توابع از $\omega$ به $2 = \{0, 1\}$ است که ناشماراست؛ اما در حساب اعداد ترتیبی، $2^\omega$ نشانگر توان ترتیبی است که برابر با $\omega$ و شماراست.

---

## ۳. برهان صوری

:::proof[برهان صوری کامل]{foldable}
![[proof-cantor-power-set]]
:::
