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
source_hash: "sha256:8d2115f220d9"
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
  - silvia-companion-1999#Sec1.4:p34-42
authors:
  - human:arsalan-dalvand
created: '2026-12-04T15:10:00Z'
updated: '2026-12-06T01:30:00Z'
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
رودین پیش از تعریف ضرب داخلی در $\mathbb{R}^k$ ([[theorem-cauchy-schwarz-and-triangle-inequality|نامساوی کوشی–شوارتز و نامساوی مثلثی]])، **نامساوی شوارتز** را برای دنباله‌های متناهی مختلط ثابت می‌کند. مزدوج گرفتن از $b_j$ ساختار ضرب داخلی را حفظ می‌کند و در عین حال مربعات اندازه را حقیقی و نامنفی نگه می‌دارد: $|z|^2 = z\overline{z} \ge 0$.
:::

**به زبان ساده:** دو دنبالهٔ $(a_1, \dots, a_n)$ و $(b_1, \dots, b_n)$ را بردارهایی در $\mathbb{C}^n$ بدانید. قدر مطلق ضرب داخلی هرمیتی آن‌ها یعنی $\sum a_j \overline{b_j}$ هرگز از حاصل‌ضرب نُرم‌های اقلیدسی‌شان، یعنی $(\sum |a_j|^2)^{1/2}$ و $(\sum |b_j|^2)^{1/2}$، بیشتر نمی‌شود.:sidenote[در بازی منطقی، حریف هر طول $n$ و هر دو دنبالهٔ مختلط دلخواه $a_j, b_j \in \mathbb{C}$ را انتخاب می‌کند و مجموع هرمیتی همواره زیر حاصل‌ضرب نُرم‌ها محدود می‌ماند.]

---

## ۱. بیان صوری (قضیهٔ ۱.۳۵ رودین)

:::theorem[نامساوی شوارتز برای اعداد مختلط]{#statement}
اگر :hyp[$a_1, \dots, a_n$ و $b_1, \dots, b_n$ اعداد مختلط باشند]{#H1}، آنگاه :goal[نامساوی شوارتز مختلط برقرار است]{#G}:
$$
\left|\sum_{j=1}^n a_j \overline{b_j}\right|^2 \le \sum_{j=1}^n |a_j|^2 \sum_{j=1}^n |b_j|^2.
$$

(قضیهٔ ۱.۳۵ رودین، ص ۱۵.)
:::

با گرفتن ریشهٔ دوم نامنفی بنا بر [[theorem-existence-of-nth-roots|قضیهٔ وجود ریشهٔ nام]]، صورت هم‌ارز زیر به دست می‌آید:
$$
\begin{aligned}
\left|\sum_{j=1}^n a_j \overline{b_j}\right|
&\le \left(\sum_{j=1}^n |a_j|^2\right)^{1/2} \\
&\quad \cdot \left(\sum_{j=1}^n |b_j|^2\right)^{1/2}.
\end{aligned}
$$

### شهود: پیوند با ضرب داخلی و قدر مطلق

در $\mathbb{R}^k$، ضرب داخلی $\mathbf{x}\cdot\mathbf{y} = \sum x_j y_j$ در تساوی $\mathbf{x}\cdot\mathbf{x} = |\mathbf{x}|^2 \ge 0$ صدق می‌کند. در $\mathbb{C}$، توان دوم می‌تواند منفی شود ($i^2 = -1$)؛ پس $\sum a_j^2$ طول را نمی‌سنجد. مزدوج گرفتن از عامل دوم، عبارت $\sum a_j \overline{a_j}$ را به $\sum |a_j|^2 \ge 0$ تبدیل می‌کند و معنای هندسی $|\sum a_j \overline{b_j}|$ را به‌عنوان اندازهٔ تصویر حفظ می‌کند.:sidenote[با جایگذاری $\overline{b_j}$ به‌جای $b_j$ در قضیهٔ ۱.۳۵ (و استفاده از $|\overline{b_j}| = |b_j|$)، نامساوی بدون مزدوج $|\sum a_j b_j|^2 \le \sum |a_j|^2 \sum |b_j|^2$ نیز به‌دست می‌آید.]

---

## ۲. شرط تساوی و حالت خاص اعداد حقیقی

* **معیار تساوی (بنگرید به [[rudin-ch1-ex-15|تمرین ۱.۱۵ رودین]]):** تساوی در قضیهٔ ۱.۳۵ برقرار است اگر و تنها اگر دو $n$-تایی $(a_1, \dots, a_n)$ و $(b_1, \dots, b_n)$ **از نظر مختلط وابستهٔ خطی** باشند. یعنی یا $b_1 = \dots = b_n = 0$ است، یا عددی مانند $\lambda \in \mathbb{C}$ (دقیقاً $\lambda = C/B$ در برهان) وجود دارد که $a_j = \lambda b_j$ برای هر $j \in \{1, \dots, n\}$.
* **حالت خاص اعداد حقیقی:** وقتی $a_j, b_j \in \mathbb{R}$ باشند، داریم $\overline{b_j} = b_j$؛ بنابراین قضیهٔ ۱.۳۵ فوراً نامساوی کوشی–شوارتز حقیقی $|\mathbf{x} \cdot \mathbf{y}| \le |\mathbf{x}||\mathbf{y}|$ را در [[theorem-cauchy-schwarz-and-triangle-inequality|نامساوی کوشی–شوارتز در فضای اقلیدسی]] نتیجه می‌دهد.

:::remark[چرا مزدوج مختلط در برهان ضروری است؟]{foldable}
اگر به‌جای $\sum_{j=1}^n a_j \overline{b_j}$ عبارت $\sum_{j=1}^n a_j b_j$ را در ترکیب $B a_j - C b_j$ به کار ببریم، جملات متقاطع در $|B a_j - C b_j|^2$ دیگر به $-2B|C|^2$ فروکاسته نمی‌شوند و اتحاد $\sum_{j=1}^n |B a_j - C b_j|^2 = B(AB - |C|^2)$ از هم می‌پاشد.
:::

---

## ۳. سه‌گانهٔ مثال‌ها، محک فرض‌ها و بررسی عکس قضیه

1. **بُعد $n = 1$ (همواره تساوی):** قرار دهید $a_1 = 3 + 4i$ و $b_1 = 1 - i$. آنگاه $|a_1 \overline{b_1}|^2 = |(3 + 4i)(1 + i)|^2 = |-1 + 7i|^2 = 50 = 25 \cdot 2 = |a_1|^2 |b_1|^2$.
2. **جفت مختلط متعامد ($n = 2$، نامساوی اکید):** قرار دهید $\mathbf{a} = (1, i)$ و $\mathbf{b} = (i, 1)$. آنگاه $\sum a_j \overline{b_j} = 1(-i) + i(1) = 0$ و لذا $0 < 2 \cdot 2 = 4$.
3. **تناسب مختلط ($n = 2$، تساوی با $\lambda \in \mathbb{C} \setminus \mathbb{R}$):** قرار دهید $\mathbf{a} = (2i, -2)$ و $\mathbf{b} = (1, i)$؛ در اینجا $\mathbf{a} = 2i\,\mathbf{b}$. پس $|\sum a_j \overline{b_j}|^2 = |2i(1) + (-2)(-i)|^2 = |4i|^2 = 16 = 8 \cdot 2$.

### جدول محک فرض‌ها و بررسی عکس گزاره

| شرط | اگر حذف شود چه می‌شکند؟ | مثال نقض / نکته |
| :--- | :--- | :--- |
| قدر مطلق $\lvert \cdot \rvert$ روی مجموع | حاصل می‌تواند غیرحقیقی باشد و ترتیب $\le$ بی‌معنا شود | $\mathbf{a} = (1, i), \mathbf{b} = (1, 1) \implies \sum a_j \overline{b_j} = 1 + i \notin \mathbb{R}$ |
| مزدوج در $B a_j - C b_j$ | اتحاد برهان $B(AB - \lvert C \rvert^2)$ برقرار نمی‌ماند | جملات متقاطع بدون $\overline{b_j}$ ساده نمی‌شوند |
| متناهی بودن $n \in \mathbb{N}$ | مجموع نامتناهی بدون همگرایی $\sum \lvert a_j \rvert^2 < \infty$ واگراست | برای $a_j = b_j = 1$ سری $\sum 1$ واگرا می‌شود |

**آیا عکس گزاره برقرار است؟** اگر تساوی در قضیهٔ ۱.۳۵ رخ دهد، آیا $(a_1, \dots, a_n)$ ناگزیر مضرب *حقیقی* $(b_1, \dots, b_n)$ است؟ **خیر** — مثال ۳ نشان می‌دهد $\mathbf{a} = 2i\,\mathbf{b}$ با اسکالر موهومی $\lambda = 2i$ به تساوی می‌رسد. همچنین از نامساوی مثلثی داریم $|\sum a_j \overline{b_j}| \le \sum |a_j||b_j|$؛ پس تساوی شوارتز هم هم‌فازی مختلط و هم تناسب اندازه‌ها را می‌طلبد.:sidenote[مقایسه کنید: تساوی شوارتز مختلط ضریب مختلط $\lambda \in \mathbb{C}$ می‌خواهد، حال آنکه تساوی کوشی–شوارتز حقیقی فقط $\lambda \in \mathbb{R}$ را می‌پذیرد.]

---

## ۴. برهان صوری

:::proof[برهان صوری کامل]{foldable}
![[proof-complex-schwarz-inequality]]
:::

:::tip[جمع‌بندی ۳۰ ثانیه‌ای]
نامساوی شوارتز مختلط مربع قدر مطلق $\sum a_j \overline{b_j}$ را با $(\sum |a_j|^2)(\sum |b_j|^2)$ کران‌دار می‌کند. مزدوج‌گیری مثبت‌معین بودن را حفظ می‌کند، تساوی معادل وابستگی خطی مختلط ($a_j = \lambda b_j$ یا $\mathbf{b} = \mathbf{0}$) است، و حالت حقیقی همان کوشی–شوارتز روی $\mathbb{R}^k$ است.
:::
