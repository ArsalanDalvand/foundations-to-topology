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
source_hash: "sha256:78380d3707dc"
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
  - bergman-rudin-notes#p15
authors:
  - human:arsalan-dalvand
created: '2026-12-04T15:10:00Z'
updated: '2026-12-06T01:30:00Z'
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
* **نقشهٔ سه‌خطی:** تعریف $A = \sum |a_j|^2$، $B = \sum |b_j|^2$ و $C = \sum a_j \overline{b_j}$ $\leftarrow$ بررسی مستقیم حالت $B = 0$ چون همهٔ $b_j = 0$ می‌شوند $\leftarrow$ در حالت $B > 0$، بسط $\sum |B a_j - C b_j|^2 = B(AB - |C|^2) \ge 0$ و تقسیم بر $B$.
:::

**به زبان ساده:** برای اثبات $|C|^2 \le AB$، بردار ترکیبی $B a_j - C b_j$ را می‌سازیم که مجموع مربع اندازه‌هایش دقیقاً برابر $B(AB - |C|^2)$ می‌شود. چون مربع اندازه هرگز منفی نیست، برای $B > 0$ ناگزیر داریم $AB - |C|^2 \ge 0$.:sidenote[در این برهان مخرج $B$ از همان ابتدا در صورت ضرب می‌شود تا هیچ تقسیمی درون مجموع رخ ندهد.]

---

:::remark[روی چرک‌نویس و پرسش برگمن: عبارت B a_j - C b_j از کجا می‌آید؟]{foldable}
**پرسش دانشجو (پرسش‌وپاسخ برکلی M104 برگمن):** *چرا روی $b_j$ مزدوج ظاهر می‌شود و چگونه می‌توان عبارت $\sum_{j=1}^n |B a_j - C b_j|^2$ را حدس زد؟*

**پشت صحنه:** فرض کنید $B > 0$ و مربع فاصلهٔ $(a_j)$ تا مضرب مختلط $\lambda (b_j)$ را بیازمایید:
$$
0 \le \sum_{j=1}^n |a_j - \lambda b_j|^2 = A - \overline{\lambda} C - \lambda \overline{C} + |\lambda|^2 B.
$$
با تکمیل مربع به $A - \frac{|C|^2}{B} + B\left|\lambda - \frac{C}{B}\right|^2 \ge 0$ می‌رسیم که کمینهٔ آن در $\lambda = C/B$ رخ می‌دهد و $A - |C|^2/B \ge 0$ را می‌دهد. مخرج‌زدایی $B$ از $a_j - (C/B)b_j$ دقیقاً ترکیب $B a_j - C b_j$ رودین را می‌سازد! مزدوج گرفتن از $b_j$ سبب می‌شود در $\sum (a_j - \lambda b_j)\overline{(a_j - \lambda b_j)}$، جملات مربع به $A$ و $B$ حقیقی تبدیل شوند و جملات متقاطع به $C$ و $\overline{C}$ جمع شوند.
:::

---

## ۱. برهان صوری تعاملی (قضیهٔ ۱.۳۵ رودین، ص ۱۵ تا ۱۶)

:::::proof[برهان نامساوی شوارتز برای اعداد مختلط]

::::step[[باز کردن تعریف] گام ۱: تعریف مجموع‌های کمکی A و B و C]{uses="H1" cites="complex-field-and-modulus"}
فرض کنید $a_1, \dots, a_n \in \mathbb{C}$ و $b_1, \dots, b_n \in \mathbb{C}$ ($H1$). همهٔ مجموع‌ها روی $j = 1, \dots, n$ هستند. قرار دهید:
$$
A = \sum_{j=1}^n |a_j|^2, \qquad B = \sum_{j=1}^n |b_j|^2, \qquad C = \sum_{j=1}^n a_j \overline{b_j}.
$$
بنا بر [[complex-field-and-modulus|میدان مختلط و قدر مطلق]] (قضیهٔ ۱.۳۳(الف))، برای هر $j$ داریم $|a_j| \ge 0$ و $|b_j| \ge 0$؛ پس $A \ge 0$ و $B \ge 0$ اعداد حقیقی‌اند و به‌ویژه $\overline{B} = B$.
::::

::::step[[حالت‌بندی] گام ۲: بررسی حالت تبهگن B = 0]{uses="H1" cites="complex-field-and-modulus"}
ابتدا فرض کنید $B = 0$. چون برای هر $j$ داریم $|b_j|^2 \ge 0$ و $\sum_{j=1}^n |b_j|^2 = 0$، ناگزیر $|b_j|^2 = 0$ و در نتیجه $|b_j| = 0$ است. بنا بر قضیهٔ ۱.۳۳(الف) در [[complex-field-and-modulus|میدان مختلط و قدر مطلق]]، داریم $b_1 = \dots = b_n = 0$ و لذا $\overline{b_j} = 0$ برای همهٔ $j$. بنابراین:
$$
|C|^2 = \left|\sum_{j=1}^n a_j \overline{b_j}\right|^2 = |0|^2 = 0 \le A \cdot 0 = AB,
$$
که نامساوی را در حالت $B = 0$ ثابت می‌کند.:sidenote[جدا کردن حالت مرزی $B = 0$ ضروری است چون گام ۴ بر $B$ تقسیم می‌کند؛ در $B = 0$ عبارت $B a_j - C b_j = 0$ اطلاعی دربارهٔ $AB - |C|^2$ نمی‌دهد.]
::::

::::step[[اتحاد کلیدی] گام ۳: بسط مجموع نامنفی هنگام B > 0]{uses="H1" cites="complex-field-and-modulus"}
اکنون فرض کنید $B > 0$. بنا بر تعریف ۱.۳۲ ($|z|^2 = z\overline{z}$) و قضیهٔ ۱.۳۱ در [[complex-field-and-modulus|میدان مختلط و قدر مطلق]] (با $\overline{B} = B$ و $\overline{a_j\overline{b_j}} = \overline{a_j}b_j$)، بسط می‌دهیم:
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

::::step[[نتیجه‌گیری] گام ۴: استنتاج AB - |C|^2 >= 0 از نامنفی بودن]{uses="H1" cites="ordered-field-and-order-props" proves="G"}
برای هر $j \in \{1, \dots, n\}$ داریم $|B a_j - C b_j| \ge 0$، پس $|B a_j - C b_j|^2 \ge 0$. در نتیجه مجموع آن‌ها نامنفی است:
$$
B(AB - |C|^2) = \sum_{j=1}^n |B a_j - C b_j|^2 \ge 0.
$$
چون $B > 0$ است، ضرب کردن دو طرف در $1/B > 0$ (گزارهٔ ۱.۱۸(ب) و (ث) در [[ordered-field-and-order-props|خواص میدان مرتب]]) به دست می‌دهد $AB - |C|^2 \ge 0$، یعنی
$$
\left|\sum_{j=1}^n a_j \overline{b_j}\right|^2 = |C|^2 \le AB = \sum_{j=1}^n |a_j|^2 \sum_{j=1}^n |b_j|^2,
$$
که برهان حکم ($G$) را کامل می‌کند. $\blacksquare$
::::

::::step[[دام] حذف مزدوج‌گیری در درون عبارت به توان دو رسیده]{distractor reason="برای یک عدد مختلط کلی z، مقدار z^2 عددی مختلط است و لزوماً حقیقی یا نامنفی نیست؛ باید به‌جای z^2 از بسط |z|^2 = z * conjugate(z) استفاده کرد و نیز نمی‌توان B(AB - |C|^2) >= 0 را بدون بررسی جداگانه حالت B = 0 بر B تقسیم کرد."}
عبارت $\sum_{j=1}^n (B a_j - C b_j)^2 \ge 0$ را بدون مزدوج‌گیری بسط دهید، یا نامساوی $B(AB - |C|^2) \ge 0$ را بدون بررسی اینکه آیا $B = 0$ است بر $B$ تقسیم کنید.
::::

:::::

---

## ۲. ردگیری عددی برهان ($n = 2$): $\mathbf{a} = (1 + i, 1)$، $\mathbf{b} = (1, 1 - i)$

اعداد را در گام‌های ۱ تا ۴ برای $\mathbf{a} = (1 + i, 1)$ و $\mathbf{b} = (1, 1 - i)$ دنبال کنید:

1. **محاسبهٔ $A$، $B$ و $C$ (گام ۱):**
   $$
   \begin{aligned}
   A &= |1+i|^2 + |1|^2 = 2 + 1 = 3, \\
   B &= |1|^2 + |1-i|^2 = 1 + 2 = 3 > 0, \\
   C &= (1+i)\overline{1} + 1\cdot\overline{(1-i)} = (1+i) + (1+i) = 2 + 2i.
   \end{aligned}
   $$
   بنابراین $|C|^2 = 2^2 + 2^2 = 8$ و $AB = 3 \cdot 3 = 9$ است.
2. **محاسبهٔ $B a_j - C b_j$ و بررسی گام ۳:**
   * برای $j = 1$: $3(1 + i) - (2 + 2i)(1) = 1 + i$ با مربع اندازهٔ $|1 + i|^2 = 2$.
   * برای $j = 2$: $3(1) - (2 + 2i)(1 - i) = 3 - 4 = -1$ با مربع اندازهٔ $|-1|^2 = 1$.
   مجموع برابر $\sum_{j=1}^2 |B a_j - C b_j|^2 = 2 + 1 = 3$ است که دقیقاً با $B(AB - |C|^2) = 3(9 - 8) = 3$ برابر می‌شود.
3. **نتیجه‌گیری (گام ۴):** تقسیم بر $B = 3 > 0$ می‌دهد $AB - |C|^2 = 9 - 8 = 1 \ge 0$ و لذا $|C|^2 = 8 < 9 = AB$.:sidenote[دقت کنید تساوی تنها وقتی رخ می‌دهد که تک‌تک جملات $B a_j - C b_j$ صفر شوند؛ اینجا $1+i \neq 0$ و $-1 \neq 0$ اختلاف اکید $1 > 0$ را می‌سازند.]

* **ماهیت برهان:** اتحاد جبری مستقیم همراه با حالت‌بندی کامل به دو حالت ($B = 0$ در برابر $B > 0$).

:::tip[جمع‌بندی ۳۰ ثانیه‌ای]
برای اثبات شوارتز مختلط بدون تقسیم بر صفر، نخست حالت $B = 0$ را جدا کنید که در آن همهٔ $b_j = 0$ می‌شوند. سپس برای $B > 0$ عبارت $\sum |B a_j - C b_j|^2 = B(AB - |C|^2) \ge 0$ را بسط دهید و بر $B$ تقسیم کنید. همین یک اتحاد هم نامساوی و هم شرط تساوی را ثابت می‌کند.
:::
