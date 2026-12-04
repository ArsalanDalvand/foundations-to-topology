---
uid: MK-ME31QC
kind: concept
subtype: structure
slug: euclidean-space-inner-product-and-norm
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:351437a6422e"
translators:
  - "process:ai-translator/2.0"
title_fa: ۱.۳۶ — فضای اقلیدسی، ضرب داخلی و نُرم اقلیدسی
title_en: 1.36 — Euclidean Space, Inner Product, and Norm
aliases:
  - فضای اقلیدسی
  - ضرب داخلی
  - نُرم اقلیدسی
slogan_fa: تعریف فضای برداری R^k، ضرب داخلی استاندارد و نُرم اقلیدسی بردارها
slogan_en: Definition of the k-dimensional real vector space R^k, standard inner product, and Euclidean norm
msc_primary: '26B99'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: understand
bloom_knowledge: conceptual
dok: 2
sources:
  - rudin-pma-3e#Sec1.36:p16
authors:
  - human:arsalan-dalvand
created: '2026-12-03T22:47:29Z'
updated: '2026-12-03T22:47:29Z'
rel_requires:
  - real-field-existence-theorem
  - theorem-existence-of-nth-roots
tags:
  - فضای_اقلیدسی
  - ضرب_داخلی
  - نرم_اقلیدسی
  - فضای_برداری
  - رودین
---

:::abstract[انگیزه و تصویر ذهنی]
آنالیز حقیقی به‌آسانی از خط حقیقی $\mathbb{R}$ به فضاهای با بُعد بالاتر $\mathbb{R}^k$ گسترش می‌یابد. رودین در بخش ۱.۳۶ مجموعهٔ $k$-تایی‌های مرتب اعداد حقیقی را به عملیات برداری مؤلفه‌به‌مؤلفه، یک ضرب داخلی اسکالرمقدار و یک **نُرم اقلیدسی** (Euclidean norm) مجهز می‌کند که وجود آن مستقیماً به [[theorem-existence-of-nth-roots|قضیهٔ وجود و یکتایی ریشهٔ nام]] متکی است. این ساختار الگوی هندسی کانونی برای فضاهای متری را فراهم می‌کند.
:::

---

## ۱. تعریف صوری (رودین ۱.۳۶)

:::definition[فضای اقلیدسی kبعدی، ضرب داخلی و نرم]{#definition}
برای هر عدد صحیح مثبت $k$، مجموعهٔ $\mathbb{R}^k$ را مجموعهٔ همهٔ **$k$-تایی‌های مرتب** (ordered $k$-tuples)
$$
\mathbf{x} = (x_1, x_2, \dots, x_k)
$$
قرار می‌دهیم که در آن $x_1, \dots, x_k \in \mathbb{R}$ **مختصه‌های** (coordinates) $\mathbf{x}$ نامیده می‌شوند. عضوهای $\mathbb{R}^k$ را **نقطه** یا **بردار** (به‌ویژه وقتی $k > 1$) می‌نامیم و با حروف پررنگ نشان می‌دهیم.

برای $\mathbf{y} = (y_1, \dots, y_k) \in \mathbb{R}^k$ و $\alpha \in \mathbb{R}$، **جمع برداری** و **ضرب اسکالر** را چنین تعریف می‌کنیم:
$$
\begin{aligned}
\mathbf{x} + \mathbf{y} &= (x_1 + y_1, \dots, x_k + y_k), \\
\alpha\mathbf{x} &= (\alpha x_1, \dots, \alpha x_k).
\end{aligned}
$$
این عملیات در قوانین جابه‌جایی، شرکت‌پذیری و توزیع‌پذیری (به ارث رسیده از [[field-axioms-and-arithmetic-props|اصول موضوع میدان]]) صدق می‌کنند و $\mathbb{R}^k$ را به یک :cloze[فضای برداری]{hint="ساختار جبری روی میدان اعداد حقیقی"} روی $\mathbb{R}$ تبدیل می‌سازند. عضو صفر (مبدأ یا بردار صفر) برابر $\mathbf{0} = (0, \dots, 0)$ است.

**ضرب داخلی** (inner product یا ضرب اسکالر) دو بردار $\mathbf{x}$ و $\mathbf{y}$ را با
$$
\mathbf{x} \cdot \mathbf{y} = \sum_{i=1}^{k} x_i y_i
$$
و **نُرم اقلیدسی** (Euclidean norm) بردار $\mathbf{x}$ را با
$$
|\mathbf{x}| = (\mathbf{x} \cdot \mathbf{x})^{1/2} = \left(\sum_{i=1}^{k} x_i^2\right)^{1/2}
$$
تعریف می‌کنیم. فضای برداری $\mathbb{R}^k$ مجهز به این ضرب داخلی و نُرم، **فضای اقلیدسی** (Euclidean space) $k$-بُعدی نامیده می‌شود (رودین ۱.۳۶، ص ۱۶).
:::

چون برای هر $x_i \in \mathbb{R}$ داریم $x_i^2 \ge 0$ (بنا بر [[ordered-field-and-order-props|خواص میدان مرتب]])، مجموع $\sum_{i=1}^k x_i^2$ نامنفی است. هنگامی که این مجموع مثبت است، ریشهٔ دوم مثبت یکتای آن بنا بر [[theorem-existence-of-nth-roots|قضیهٔ وجود و یکتایی ریشهٔ nام]] وجود دارد؛ و هنگامی که برابر $0$ است، قرار می‌دهیم $0^{1/2} = 0$.

---

## ۲. آزمون سریع تشخیص

1. **هم‌بُعد بودن بردارها:** هر دو بردار $\mathbf{x}$ و $\mathbf{y}$ پیش از تشکیل $\mathbf{x} + \mathbf{y}$ یا $\mathbf{x} \cdot \mathbf{y}$ باید عضو یک فضای $\mathbb{R}^k$ واحد باشند.
2. **انضباط نوع خروجی:** جمع برداری $\mathbf{x} + \mathbf{y}$ و ضرب اسکالر $\alpha\mathbf{x}$ بردارهایی در $\mathbb{R}^k$ تولید می‌کنند، حال آنکه $\mathbf{x} \cdot \mathbf{y} \in \mathbb{R}$ و $|\mathbf{x}| \in [0, \infty)$ اسکالرهای حقیقی‌اند.
3. **هشدار حاصل‌ضرب صفر:** برخلاف ضرب در $\mathbb{R}$، ضرب داخلی $\mathbf{x} \cdot \mathbf{y}$ می‌تواند برابر $0$ شود حتی اگر نه $\mathbf{x}$ و نه $\mathbf{y}$ برابر $\mathbf{0}$ نباشند.

---

## ۳. حالت‌های کانونی، مثال‌ها و مقایسه

* **خط حقیقی $\mathbb{R}^1$ و صفحهٔ $\mathbb{R}^2$ (رودین ۱.۳۸، ص ۱۷):** فضای $\mathbb{R}^1 = \mathbb{R}$ را *خط حقیقی* می‌نامند و در آن $|x| = (x^2)^{1/2}$ با قدرمطلق معمولی منطبق است. فضای $\mathbb{R}^2$ را *صفحه* می‌نامند و در آن $|\mathbf{x}| = (x_1^2 + x_2^2)^{1/2}$ فاصلهٔ فیثاغورسی از مبدأ $\mathbf{0}$ است.
* **بردارهای ناصفر متعامد:** در $\mathbb{R}^2$، قرار دهید $\mathbf{x} = (3, -4)$ و $\mathbf{y} = (4, 3)$. آنگاه $\mathbf{x} \cdot \mathbf{y} = 12 - 12 = 0$، در حالی که $|\mathbf{x}| = |\mathbf{y}| = \sqrt{9 + 16} = 5$.

:::question[چالش ساخت مثال توسط یادگیرنده]
دو بردار ناصفر $\mathbf{x}, \mathbf{y} \in \mathbb{R}^3$ بسازید به‌گونه‌ای که $\mathbf{x} \cdot \mathbf{y} = 0$ و $|\mathbf{x}| = |\mathbf{y}| = 1$.
:::

| عمل | ورودی‌ها | فضای خروجی | مثال در $\mathbb{R}^2$ |
| :--- | :--- | :--- | :--- |
| جمع برداری $\mathbf{x} + \mathbf{y}$ | $\mathbf{x}, \mathbf{y} \in \mathbb{R}^k$ | $\mathbb{R}^k$ | $(1, 2) + (3, -1) = (4, 1)$ |
| ضرب اسکالر $\alpha\mathbf{x}$ | $\alpha \in \mathbb{R}$، $\mathbf{x} \in \mathbb{R}^k$ | $\mathbb{R}^k$ | $-2(1, 3) = (-2, -6)$ |
| ضرب داخلی $\mathbf{x} \cdot \mathbf{y}$ | $\mathbf{x}, \mathbf{y} \in \mathbb{R}^k$ | $\mathbb{R}$ | $(3, -4) \cdot (4, 3) = 0$ |
| نُرم اقلیدسی $\lvert \mathbf{x} \rvert$ | $\mathbf{x} \in \mathbb{R}^k$ | $[0, \infty) \subseteq \mathbb{R}$ | $\lvert (3, -4) \rvert = 5$ |
