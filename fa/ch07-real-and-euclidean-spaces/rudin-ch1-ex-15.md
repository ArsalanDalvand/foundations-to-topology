---
uid: MK-5X9F38
kind: problem
subtype: university_proof
slug: rudin-ch1-ex-15
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:2e35bec95c77"
translators:
  - "process:ai-translator/2.0"
title_fa: تمرین ۱.۱۵ رودین — شرط تساوی در نامساوی کوشی–شوارتز
title_en: Rudin Ex. 1.15 — Equality Condition in the Cauchy–Schwarz Inequality
aliases: []
slogan_fa: مشخص‌سازی کامل تساوی در نامساوی شوارتز با چندجمله‌ای مجموع مربعات قضیهٔ ۱.۳۵ و هم‌ارزی آن با وابستگی خطی
slogan_en: Complete characterization of equality in Schwarz's inequality via Theorem 1.35's sum-of-squares identity and linear dependence
msc_primary: '26D15'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: analyze
bloom_knowledge: conceptual
dok: 3
sources:
  - rudin-pma-3e#Ex1.15:p23
authors:
  - human:arsalan-dalvand
created: '2026-12-04T15:10:00Z'
updated: '2026-12-04T15:10:00Z'
rel_requires:
  - complex-field-and-modulus
  - theorem-complex-schwarz-inequality
  - proof-complex-schwarz-inequality
rel_applies_theorem:
  - theorem-complex-schwarz-inequality
  - theorem-cauchy-schwarz-and-triangle-inequality
rel_uses_technique:
  - strategy-conjunction-and-biconditional-proofs
  - strategy-disjunction-and-proof-by-cases
tags:
  - نامساوی_کوشی_شوارتز
  - اعداد_مختلط
  - وابستگی_خطی
  - نامساوی
  - رودین_فصل_۱
---

:::question[تمرین ۱.۱۵ — شرط تساوی در نامساوی شوارتز]{#problem}
تحت چه شرایطی در نامساوی شوارتز ([[theorem-complex-schwarz-inequality|قضیهٔ ۱.۳۵]]) تساوی برقرار می‌شود؟ به عبارت دیگر، برای اعداد مختلط $a_1, \dots, a_n$ و $b_1, \dots, b_n$ به‌طور کامل مشخص کنید چه زمانی

$$
\begin{aligned}
\left| \sum_{j=1}^n a_j \overline{b_j} \right|^2
= \left( \sum_{j=1}^n |a_j|^2 \right) \left( \sum_{j=1}^n |b_j|^2 \right).
\end{aligned}
$$
:::

:::hint[راهنمایی ۱: صورت‌بندی و چیدمان]{#tier-1 tier=1 foldable}
به [[proof-complex-schwarz-inequality|برهان قضیهٔ ۱.۳۵]] بازگردید و بررسی کنید که نامساوی $\ge 0$ دقیقاً کجا وارد برهان می‌شود. مقادیر $A = \sum_{j=1}^n |a_j|^2$، $B = \sum_{j=1}^n |b_j|^2$ و $C = \sum_{j=1}^n a_j \overline{b_j}$ را تعریف کنید و حالت $B = 0$ را از حالت اصلی $B > 0$ جدا سازید.
:::

:::hint[راهنمایی ۲: ایدهٔ کلیدی و ابزارها]{#tier-2 tier=2 foldable}
وقتی $B > 0$ باشد، اتحاد جبری رودین بیان می‌کند که $\sum_{j=1}^n |B a_j - C b_j|^2 = B(AB - |C|^2)$. یک مجموع متناهی از اعداد حقیقی نامنفی صفر می‌شود اگر و تنها اگر هر تک‌جمله به‌طور جداگانه صفر شود.
:::

:::hint[راهنمایی ۳: اسکلت برهان]{#tier-3 tier=3 foldable}
1. فرض کنید $|C|^2 = AB$. اگر $B = 0$ باشد، نتیجه بگیرید برای همهٔ $j$ها $b_j = 0$ است. اگر $B > 0$ باشد، نتیجه بگیرید $B a_j - C b_j = 0$ برای همهٔ $j$ها برقرار است که $a_j = \lambda b_j$ را با $\lambda = C/B$ به دست می‌دهد.
2. برعکس، فرض کنید یا همهٔ $b_j = 0$ هستند یا برای برخی $\lambda \in \mathbb{C}$ داریم $a_j = \lambda b_j$، و مقادیر $A$، $B$ و $|C|^2$ را مستقیماً محاسبه کنید.
3. نشان دهید این فصل منطقی با وابستگی خطی بردارهای $\mathbf{a} = (a_1, \dots, a_n)$ و $\mathbf{b} = (b_1, \dots, b_n)$ روی $\mathbb{C}$ هم‌ارز است.
:::

::::::solution[راه‌حل کامل و استوار]{#solution foldable}

**مشخص‌سازی:** تساوی در نامساوی شوارتز مختلط برقرار است اگر و تنها اگر $n$-تایی‌های مرتب $\mathbf{a} = (a_1, \dots, a_n)$ و $\mathbf{b} = (b_1, \dots, b_n)$ روی $\mathbb{C}$ وابستهٔ خطی باشند؛ یعنی دقیقاً وقتی که یکی از دو حالت زیر برقرار باشد:

1. برای همهٔ $j \in \{1, \dots, n\}$ داشته باشیم $b_j = 0$، یا
2. عدد مختلط $\lambda \in \mathbb{C}$ وجود داشته باشد به‌طوری که برای همهٔ $j \in \{1, \dots, n\}$ داشته باشیم $a_j = \lambda b_j$.

(به‌طور هم‌ارز: یا همهٔ $a_j = 0$ هستند، یا همهٔ $b_j = 0$ هستند، یا $\mathbf{a} = \lambda \mathbf{b}$ برای عدد ناصفری چون $\lambda \in \mathbb{C}$ برقرار است.)

:::tip[جرقهٔ کلیدی]
اتحاد $\sum_{j=1}^n |Ba_j - Cb_j|^2 = B(AB - |C|^2)$ رودین تمام شکاف کوشی–شوارتز را در یک مجموع مربعات جای می‌دهد؛ به همین دلیل برای $B > 0$ برقراری تساوی صفر شدن تک‌تک جمله‌های $Ba_j - Cb_j$ را نتیجه می‌دهد.
:::

:::::proof[اثبات شرایط لازم و کافی]{#proof-schwarz-eq}

::::step[گام ۱: یادآوری اتحاد مجموع مربعات در قضیهٔ ۱.۳۵ رودین]{#step-1 cites="theorem-complex-schwarz-inequality,proof-complex-schwarz-inequality,complex-field-and-modulus"}
قرار دهید
$$
A = \sum_{j=1}^n |a_j|^2, \qquad B = \sum_{j=1}^n |b_j|^2, \qquad C = \sum_{j=1}^n a_j \overline{b_j}.
$$
چون $|z|^2 = z\overline{z}$ و مزدوج مختلط نسبت به جمع و ضرب پخش می‌شود، بسط دادن $|B a_j - C b_j|^2$ برای $B \in \mathbb{R}$ و $C \in \mathbb{C}$ نتیجه می‌دهد:

$$
\begin{aligned}
\sum_{j=1}^n |B a_j - C b_j|^2
&= \sum_{j=1}^n (B a_j - C b_j)\bigl(B \overline{a_j} - \overline{C} \, \overline{b_j}\bigr) \\
&= B^2 \sum_{j=1}^n |a_j|^2 - B \overline{C} \sum_{j=1}^n a_j \overline{b_j} - B C \sum_{j=1}^n \overline{a_j} b_j + |C|^2 \sum_{j=1}^n |b_j|^2 \\
&= B^2 A - B|C|^2 - B|C|^2 + |C|^2 B \\
&= B\bigl(AB - |C|^2\bigr),
\end{aligned}
$$

که در آن از $\sum_{j=1}^n \overline{a_j} b_j = \overline{\sum_{j=1}^n a_j \overline{b_j}} = \overline{C}$ استفاده کردیم.
::::

::::step[گام ۲: شرط لازم — تساوی نتیجه می‌دهد همهٔ b_j = 0 یا a_j = lambda b_j]{#step-2 uses="step-1" cites="field-axioms-and-arithmetic-props"}
فرض کنید $|C|^2 = AB$. از آنجا که $B = \sum_{j=1}^n |b_j|^2 \ge 0$ است، دو حالت جامع زیر را داریم:

* **حالت ۱ ($B = 0$):** هر جملهٔ $|b_j|^2$ نامنفی است. اگر برای اندیسی چون $j_0$ داشتیم $|b_{j_0}|^2 > 0$، آنگاه $\sum_{j=1}^n |b_j|^2 \ge |b_{j_0}|^2 > 0$ می‌شد که با $B = 0$ تناقض دارد. پس $|b_j|^2 = 0$ و در نتیجه $b_j = 0$ برای همهٔ $j \in \{1, \dots, n\}$.
* **حالت ۲ ($B > 0$):** چون $AB - |C|^2 = 0$ است، گام ۱ می‌دهد $\sum_{j=1}^n |B a_j - C b_j|^2 = 0$.

:::warrant[صفر شدن مجموع جملات نامنفی]{#warrant-zero-sum}
برای اعداد حقیقی نامنفی $u_1, \dots, u_n \ge 0$، تساوی $\sum_{j=1}^n u_j = 0$ نتیجه می‌دهد $u_j = 0$ برای هر $j$. اعمال این نتیجه بر $u_j = |B a_j - C b_j|^2$ می‌دهد $B a_j - C b_j = 0$ برای همهٔ $j \in \{1, \dots, n\}$.
:::

زیرا $B \ne 0$ است، تقسیم بر $B$ و انتخاب $\lambda = C/B \in \mathbb{C}$ نتیجه می‌دهد $a_j = \lambda b_j$ برای همهٔ $j \in \{1, \dots, n\}$.
::::

::::step[گام ۳: شرط کافی — هر دو حالت تساوی را نتیجه می‌دهند]{#step-3 cites="complex-field-and-modulus"}
برعکس، هر دو حالت مشخص‌سازی را بررسی می‌کنیم:

* **حالت ۱ ($b_j = 0$ برای همهٔ $j$):** در این صورت $B = \sum_{j=1}^n 0 = 0$ و $C = \sum_{j=1}^n a_j \cdot 0 = 0$ است، پس $|C|^2 = 0 = A \cdot 0 = AB$.
* **حالت ۲ ($a_j = \lambda b_j$ برای همهٔ $j$ و عددی چون $\lambda \in \mathbb{C}$):** جایگذاری مستقیم در $C$ و $A$ می‌دهد:

$$
C = \sum_{j=1}^n (\lambda b_j)\overline{b_j} = \lambda \sum_{j=1}^n |b_j|^2 = \lambda B,
\qquad
A = \sum_{j=1}^n |\lambda b_j|^2 = |\lambda|^2 \sum_{j=1}^n |b_j|^2 = |\lambda|^2 B.
$$

بنابراین $|C|^2 = |\lambda B|^2 = |\lambda|^2 B^2 = (|\lambda|^2 B)B = AB$. با ریشه‌گیری نامنفی داریم $|C| = A^{1/2} B^{1/2}$.
::::

::::step[گام ۴: هم‌ارزی با وابستگی خطی در C^n]{#step-4 uses="step-2,step-3"}
دو بردار $\mathbf{a}, \mathbf{b} \in \mathbb{C}^n$ روی $\mathbb{C}$ وابستهٔ خطی‌اند اگر و تنها اگر اسکالرهای $\alpha, \beta \in \mathbb{C}$ وجود داشته باشند که هر دو صفر نباشند و $\alpha \mathbf{a} + \beta \mathbf{b} = \mathbf{0}$.

* اگر $\mathbf{b} = \mathbf{0}$ باشد، $(\alpha, \beta) = (0, 1)$ را بگیرید؛ و اگر $\mathbf{a} = \lambda \mathbf{b}$ باشد، $(\alpha, \beta) = (1, -\lambda) \ne (0,0)$ را انتخاب کنید.
* برعکس، اگر $\alpha \mathbf{a} + \beta \mathbf{b} = \mathbf{0}$ با $(\alpha, \beta) \ne (0, 0)$ برقرار باشد: هنگامی که $\alpha \ne 0$ است داریم $\mathbf{a} = (-\beta/\alpha)\mathbf{b}$؛ و هنگامی که $\alpha = 0$ است ناگزیر $\beta \ne 0$ بوده و در نتیجه $\mathbf{b} = \mathbf{0}$ می‌شود.

پس تساوی در قضیهٔ ۱.۳۵ برقرار است اگر و تنها اگر $\mathbf{a}$ و $\mathbf{b}$ روی $\mathbb{C}$ وابستهٔ خطی باشند.
::::

:::::

::::::

:::pitfall[خطاهای رایج و حالت‌های مرزی]
1. **فراموش کردن بردار صفر ($\mathbf{b} = \mathbf{0}$ یا $\mathbf{a} = \mathbf{0}$):** گفتن اینکه «تساوی برقرار است اگر و تنها اگر $a_j = \lambda b_j$» حالت $\mathbf{b} = \mathbf{0}$ همراه با $\mathbf{a} \ne \mathbf{0}$ را از قلم می‌اندازد! توجه کنید که $\mathbf{a} = \mathbf{0}$ خود زیرمجموعهٔ $a_j = \lambda b_j$ با $\lambda = 0$ است، اما $\mathbf{b} = \mathbf{0}$ وقتی $\mathbf{a} \ne \mathbf{0}$ باشد به شکل $\mathbf{a} = \lambda \mathbf{b}$ نوشته نمی‌شود.
2. **ضرب داخلی حقیقی بدون قدر مطلق:** در [[theorem-cauchy-schwarz-and-triangle-inequality|قضیهٔ ۱.۳۷(ت)]] برای $\mathbf{x}, \mathbf{y} \in \mathbb{R}^k$، تساوی $|\mathbf{x}\cdot\mathbf{y}| = |\mathbf{x}||\mathbf{y}|$ برقرار است اگر و تنها اگر $\mathbf{x}$ و $\mathbf{y}$ روی $\mathbb{R}$ وابستهٔ خطی باشند. اما تساوی $\mathbf{x}\cdot\mathbf{y} = |\mathbf{x}||\mathbf{y}|$ (بدون قدر مطلق) شرط قوی‌تر هم‌جهت بودن را می‌طلبد: یعنی $\mathbf{x}=\mathbf{0}$ یا $\mathbf{y}=\mathbf{0}$ یا $\mathbf{x} = \lambda \mathbf{y}$ با $\lambda > 0$.
:::

:::remark[نگرش کلان و پیوندها]
از دیدگاه هندسی در $\mathbb{C}^n$ (یا $\mathbb{R}^k$)، هرگاه $B > 0$ باشد بردار $\mathbf{v} = \mathbf{a} - \frac{C}{B}\mathbf{b}$ خطای تصویر متعامد $\mathbf{a}$ بر زیرفضای تولیدشده با $\mathbf{b}$ است. اتحاد رودین بیان می‌کند که $B^2 |\mathbf{v}|^2 = B(AB - |C|^2)$، پس تساوی دقیقاً هنگامی رخ می‌دهد که مؤلفهٔ متعامد $\mathbf{v}$ صفر شود.

این شرط همچنین تساوی در نامساوی‌های مثلثی مختلط و اقلیدسی (تمرین ۱.۱۲ و قضیهٔ ۱.۳۳(ث)) را توصیف می‌کند، که در آن‌ها $|z_1 + z_2| = |z_1| + |z_2|$ است اگر و تنها اگر $z_1 \overline{z_2} \ge 0$ باشد.
:::
