---
uid: MK-EXGB9C
kind: assertion
subtype: theorem
slug: theorem-complex-schwarz-inequality
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:d4e7f255d3fe"
translators:
  - "process:ai-translator/2.0"
title_fa: ۱.۳۵ — نامساوی شوارتز برای اعداد مختلط
title_en: 1.35 — Complex Schwarz Inequality
aliases:
  - نامساوی شوارتز مختلط
  - نامساوی کوشی-شوارتز مختلط
  - قضیه ۱.۳۵ رودین
slogan_fa: کران بالای قدر مطلق مجموع حاصل‌ضرب‌های هرمیتی اعداد مختلط با حاصل‌ضرب مجموع مربع اندازه‌ها
slogan_en: Bounding the squared modulus of a Hermitian inner sum of complex numbers by the product of their squared moduli sums
msc_primary: '26D15'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: apply
bloom_knowledge: conceptual
dok: 3
verification_tier: L0_schema
sources:
  - rudin-pma-3e#Sec1.35:p15-16
authors:
  - human:arsalan-dalvand
created: '2026-12-04T15:10:00Z'
updated: '2026-12-04T15:10:00Z'
rel_requires:
  - complex-field-and-modulus
  - ordered-field-and-order-props
tags:
  - نامساوی_شوارتز
  - نامساوی_کوشی_شوارتز
  - اعداد_مختلط
  - نامساوی‌ها
  - رودین
---

:::abstract[پیام محوری و شهود]
رودین پیش از تعریف ضرب داخلی حقیقی روی $\mathbb{R}^k$ ([[theorem-cauchy-schwarz-and-triangle-inequality|نامساوی کوشی–شوارتز و نامساوی مثلثی در فضای اقلیدسی]])، **نامساوی شوارتز** را برای دنباله‌های متناهی دلخواه از اعداد مختلط ثابت می‌کند. مزدوج گرفتن از دنبالهٔ دوم $b_1, \dots, b_n$ تضمین می‌کند که جملات متقاطع هرمیتی هنگام بسط مجموع نامنفی $\sum_{j=1}^n |B a_j - C b_j|^2$ به‌دقت با هم ساده شوند.
:::

---

## ۱. بیان صوری (قضیهٔ ۱.۳۵ رودین)

:::theorem[نامساوی شوارتز برای اعداد مختلط]{#statement}
اگر :hyp[$a_1, \dots, a_n$ و $b_1, \dots, b_n$ اعداد مختلط باشند]{#H1}، آنگاه :goal[نامساوی شوارتز مختلط برقرار است]{#G}:
$$
\left|\sum_{j=1}^n a_j \overline{b_j}\right|^2 \le \sum_{j=1}^n |a_j|^2 \sum_{j=1}^n |b_j|^2.
$$

(قضیهٔ ۱.۳۵ رودین، ص ۱۵.)
:::

با گرفتن ریشهٔ دوم نامنفی بنا بر [[theorem-existence-of-nth-roots|قضیهٔ وجود و یکتایی ریشهٔ nام]]، صورت هم‌ارز زیر به دست می‌آید:
$$
\begin{aligned}
\left|\sum_{j=1}^n a_j \overline{b_j}\right|
&\le \left(\sum_{j=1}^n |a_j|^2\right)^{1/2} \\
&\quad \cdot \left(\sum_{j=1}^n |b_j|^2\right)^{1/2}.
\end{aligned}
$$

---

## ۲. شرط تساوی و تحدید به حالت حقیقی

* **معیار تساوی:** تساوی در قضیهٔ ۱.۳۵ رودین برقرار است اگر و تنها اگر دو $n$-تایی $(a_1, \dots, a_n)$ و $(b_1, \dots, b_n)$ **از نظر مختلط وابستهٔ خطی** باشند: یعنی یا $b_1 = \dots = b_n = 0$ باشد، یا عدد مختلطی مانند $\lambda \in \mathbb{C}$ (دقیقاً $\lambda = C/B$ در برهان) وجود داشته باشد به‌طوری که $a_j = \lambda b_j$ برای هر $j \in \{1, \dots, n\}$.
* **تحلیل به اعداد حقیقی:** هنگامی که $a_j, b_j \in \mathbb{R}$ باشند، داریم $\overline{b_j} = b_j$؛ بنابراین قضیهٔ ۱.۳۵ بلافاصله نامساوی کوشی–شوارتز حقیقی $|\mathbf{x} \cdot \mathbf{y}| \le |\mathbf{x}||\mathbf{y}|$ را در [[theorem-cauchy-schwarz-and-triangle-inequality|نامساوی کوشی–شوارتز در فضای اقلیدسی]] نتیجه می‌دهد.
* **ناوردایی نسبت به مزدوج:** با به‌کارگیری قضیهٔ ۱.۳۵ برای $\overline{b_j}$ به‌جای $b_j$ (و استفاده از $|\overline{b_j}| = |b_j|$ از [[complex-field-and-modulus|میدان مختلط و قدر مطلق]])، نامساوی $\left|\sum_{j=1}^n a_j b_j\right|^2 \le \sum_{j=1}^n |a_j|^2 \sum_{j=1}^n |b_j|^2$ نیز برقرار است.

:::remark[چرا مزدوج مختلط در برهان ضروری است؟]
اگر به‌جای $\sum_{j=1}^n a_j \overline{b_j}$ عبارت $\sum_{j=1}^n a_j b_j$ را در ترکیب $B a_j - C b_j$ به کار ببریم، جملات متقاطع در $|B a_j - C b_j|^2$ دیگر به $-2B|C|^2$ فروکاسته نمی‌شوند و اتحاد $\sum_{j=1}^n |B a_j - C b_j|^2 = B(AB - |C|^2)$ از هم می‌پاشد.
:::

---

## ۳. برهان صوری

:::proof[برهان صوری کامل]{foldable}
![[proof-complex-schwarz-inequality]]
:::
