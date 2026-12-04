---
uid: MK-928Q1W
kind: proof
subtype: rigorous
slug: proof-complex-schwarz-inequality
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:bff37d6a3a32"
translators:
  - "process:ai-translator/2.0"
title_fa: ۱.۳۵ — برهان نامساوی شوارتز برای اعداد مختلط
title_en: 1.35 — Proof of the Complex Schwarz Inequality
aliases:
  - برهان قضیه ۱.۳۵ رودین
  - برهان نامساوی شوارتز مختلط
slogan_fa: اثبات نامساوی شوارتز مختلط با تعریف کمیت‌های A و B و C و تجزیه به دو حالت B = 0 و B > 0
slogan_en: Proving the complex Schwarz inequality using A, B, C and splitting into B = 0 and B > 0 via nonnegativity of squared moduli
msc_primary: '26D15'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: analyze
bloom_knowledge: procedural
dok: 4
verification_tier: L0_schema
proof_methods:
  - direct
  - algebraic
sources:
  - rudin-pma-3e#Sec1.35:p15-16
authors:
  - human:arsalan-dalvand
created: '2026-12-04T15:10:00Z'
updated: '2026-12-04T15:10:00Z'
rel_proves:
  - theorem-complex-schwarz-inequality
rel_requires:
  - theorem-complex-schwarz-inequality
  - complex-field-and-modulus
tags:
  - نامساوی_شوارتز
  - اعداد_مختلط
  - برهان_مستقیم
  - برهان_حالت‌بندی
  - رودین
---

:::abstract[نقشهٔ راه برهان و انگیزه]
* **استراتژی اصلی:** بسط مستقیم جبری همراه با حالت‌بندی دوتایی ($B = 0$ در برابر $B > 0$) مطابق قضیهٔ ۱.۳۵ رودین (ص ۱۵ تا ۱۶).
* **نقشهٔ سه‌خطی:** تعریف $A = \sum |a_j|^2$، $B = \sum |b_j|^2$ و $C = \sum a_j \overline{b_j}$ $\leftarrow$ بررسی مستقیم حالت $B = 0$ از آنجا که همهٔ $b_j = 0$ می‌شوند $\leftarrow$ در حالت $B > 0$، بسط $\sum |B a_j - C b_j|^2 = B(AB - |C|^2) \ge 0$ و تقسیم بر $B$.
* **انگیزه:** ساختن ترکیب $B a_j - C b_j$ از تقسیم بر $B$ در درون قدر مطلق پرهیز می‌کند و جملهٔ خطای دقیق $B(AB - |C|^2)$ را آشکار می‌سازد.
:::

---

## ۱. برهان صوری تعاملی (قضیهٔ ۱.۳۵ رودین، ص ۱۵ تا ۱۶)

:::::proof[برهان نامساوی شوارتز برای اعداد مختلط]

::::step[گام ۱: تعریف مجموع‌های کمکی A و B و C]{uses="H1" cites="complex-field-and-modulus"}
فرض کنید $a_1, \dots, a_n \in \mathbb{C}$ و $b_1, \dots, b_n \in \mathbb{C}$ ($H1$). در سراسر این برهان، همهٔ مجموع‌ها روی $j = 1, \dots, n$ بسته می‌شوند. قرار دهید:
$$
A = \sum_{j=1}^n |a_j|^2, \qquad B = \sum_{j=1}^n |b_j|^2, \qquad C = \sum_{j=1}^n a_j \overline{b_j}.
$$
بنا بر [[complex-field-and-modulus|میدان مختلط و قدر مطلق]] (قضیهٔ ۱.۳۳(الف))، برای هر $j$ داریم $|a_j| \ge 0$ و $|b_j| \ge 0$؛ بنابراین $A \ge 0$ و $B \ge 0$ اعداد حقیقی نامنفی‌اند. به‌ویژه، $\overline{B} = B$.
::::

::::step[گام ۲: بررسی حالت تبهگن B = 0]{uses="H1" cites="complex-field-and-modulus"}
ابتدا فرض کنید $B = 0$. چون برای هر $j \in \{1, \dots, n\}$ داریم $|b_j|^2 \ge 0$ و $\sum_{j=1}^n |b_j|^2 = 0$، ناگزیر برای هر $j$ داریم $|b_j|^2 = 0$ و در نتیجه $|b_j| = 0$. بنا بر قضیهٔ ۱.۳۳(الف) در [[complex-field-and-modulus|میدان مختلط و قدر مطلق]]، این امر نتیجه می‌دهد $b_1 = \dots = b_n = 0$ و پس برای همهٔ $j$ها داریم $\overline{b_j} = 0$. بنابراین:
$$
|C|^2 = \left|\sum_{j=1}^n a_j \overline{b_j}\right|^2 = |0|^2 = 0 \le A \cdot 0 = AB,
$$
که نامساوی را در حالت $B = 0$ ثابت می‌کند.
::::

::::step[گام ۳: بسط مجموع نامنفی هنگام B > 0]{uses="H1" cites="complex-field-and-modulus"}
اکنون فرض کنید $B > 0$. بنا بر تعریف ۱.۳۲ ($|z|^2 = z\overline{z}$) و قضیهٔ ۱.۳۱ در [[complex-field-and-modulus|میدان مختلط و قدر مطلق]] (خطی بودن و ضربی بودن مزدوج‌گیری همراه با $\overline{B} = B$ و $\overline{a_j\overline{b_j}} = \overline{a_j}b_j$)، بسط می‌دهیم:
$$
\begin{aligned}
\sum_{j=1}^n |B a_j - C b_j|^2 &= \sum_{j=1}^n (B a_j - C b_j)\overline{(B a_j - C b_j)} \\
&= \sum_{j=1}^n (B a_j - C b_j)(B \overline{a_j} - \overline{C}\,\overline{b_j}) \\
&= B^2 \sum_{j=1}^n |a_j|^2 - B \overline{C} \sum_{j=1}^n a_j \overline{b_j} - B C \sum_{j=1}^n \overline{a_j} b_j + |C|^2 \sum_{j=1}^n |b_j|^2 \\
&= B^2 A - B \overline{C} C - B C \overline{C} + |C|^2 B \\
&= B^2 A - 2B|C|^2 + B|C|^2 \\
&= B^2 A - B|C|^2 = B(AB - |C|^2).
\end{aligned}
$$

:::warrant[چرا مجموع سوم به مزدوجِ C تبدیل می‌شود؟]
بنا بر قضیهٔ ۱.۳۱(الف) و (ب) در [[complex-field-and-modulus|میدان مختلط و قدر مطلق]] و تساوی $\overline{\overline{b_j}} = b_j$، داریم $\sum_{j=1}^n \overline{a_j} b_j = \sum_{j=1}^n \overline{a_j \overline{b_j}} = \overline{\sum_{j=1}^n a_j \overline{b_j}} = \overline{C}$. افزون بر این، $C\overline{C} = \overline{C}C = |C|^2$.
:::
::::

::::step[گام ۴: استنتاج AB - |C|^2 >= 0 از نامنفی بودن]{uses="H1" cites="ordered-field-and-order-props" proves="G"}
برای هر $j \in \{1, \dots, n\}$ داریم $|B a_j - C b_j| \ge 0$، پس $|B a_j - C b_j|^2 \ge 0$. در نتیجه مجموع آن‌ها نامنفی است:
$$
B(AB - |C|^2) = \sum_{j=1}^n |B a_j - C b_j|^2 \ge 0.
$$
چون $B > 0$ است، ضرب کردن دو طرف در $1/B > 0$ (گزارهٔ ۱.۱۸(ب) و (ث) در [[ordered-field-and-order-props|خواص میدان مرتب]]) به دست می‌دهد:
$$
AB - |C|^2 \ge 0,
$$
یعنی
$$
\left|\sum_{j=1}^n a_j \overline{b_j}\right|^2 = |C|^2 \le AB = \sum_{j=1}^n |a_j|^2 \sum_{j=1}^n |b_j|^2,
$$
که برهان حکم ($G$) را کامل می‌کند. $\blacksquare$
::::

::::step[گام انحرافی: حذف مزدوج‌گیری در درون عبارت به توان دو رسیده]{distractor reason="برای یک عدد مختلط کلی z، مقدار z^2 عددی مختلط است و لزوماً حقیقی یا نامنفی نیست؛ باید به‌جای z^2 از بسط |z|^2 = z * conjugate(z) استفاده کرد و نیز نمی‌توان B(AB - |C|^2) >= 0 را بدون بررسی جداگانه حالت B = 0 بر B تقسیم کرد."}
عبارت $\sum_{j=1}^n (B a_j - C b_j)^2 \ge 0$ را بدون مزدوج‌گیری بسط دهید، یا نامساوی $B(AB - |C|^2) \ge 0$ را بدون بررسی اینکه آیا $B = 0$ است بر $B$ تقسیم کنید.
::::

:::::

---

* **ماهیت برهان:** اتحاد جبری مستقیم همراه با حالت‌بندی کامل به دو حالت ($B = 0$ در برابر $B > 0$).
