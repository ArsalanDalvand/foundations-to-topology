---
uid: MK-1E4913
kind: problem
subtype: university_proof
slug: rudin-ch1-ex-18
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:afa99678a7c7"
translators:
  - "process:ai-translator/2.0"
title_fa: تمرین ۱.۱۸ رودین — وجود بردار متعامد ناصفر در R^k و بررسی k = 1
title_en: Rudin Ex. 1.18 — Existence of a Nonzero Orthogonal Vector in R^k
aliases: []
slogan_fa: ساخت صریح بردار ناصفر y متعامد بر x برای k >= 2 (در دو حالت x = 0 و x != 0) و تحلیل شکست گزاره در k = 1
slogan_en: Constructing y != 0 with x . y = 0 for k >= 2 (covering x = 0 and x != 0) and resolving k = 1
msc_primary: '15A03'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: apply
bloom_knowledge: conceptual
dok: 2
sources:
  - rudin-pma-3e#Ex1.18:p23
authors:
  - human:arsalan-dalvand
created: '2026-12-04T15:10:00Z'
updated: '2026-12-04T15:10:00Z'
rel_requires:
  - euclidean-space-inner-product-and-norm
  - field-axioms-and-arithmetic-props
rel_applies_theorem:
  - euclidean-space-inner-product-and-norm
  - field-axioms-and-arithmetic-props
rel_uses_technique:
  - strategy-disjunction-and-proof-by-cases
tags:
  - تعامد
  - فضای_اقلیدسی
  - ضرب_داخلی
  - بعد
  - رودین_فصل_۱
---

:::question[تمرین ۱.۱۸ — وجود بردار متعامد ناصفر]{#problem}
اگر $k \ge 2$ و $\mathbf{x} \in \mathbb{R}^k$ باشد، ثابت کنید $\mathbf{y} \in \mathbb{R}^k$ وجود دارد به‌طوری که $\mathbf{y} \ne \mathbf{0}$ اما $\mathbf{x} \cdot \mathbf{y} = 0$.

آیا این حکم برای $k = 1$ نیز درست است؟
:::

:::hint[راهنمایی ۱: صورت‌بندی و چیدمان]{#tier-1 tier=1 foldable}
بنویسید $\mathbf{x} = (x_1, x_2, \dots, x_k)$. توجه کنید جابه‌جا کردن دو مؤلفهٔ نخست با یک قرینه‌سازی بردار $(-x_2, x_1, 0, \dots, 0)$ را می‌دهد که ضرب داخلی‌اش با $\mathbf{x}$ همواره صفر است؛ مگر آنکه $x_1 = x_2 = 0$ باشد که در آن صورت این بردار برابر $\mathbf{0}$ می‌شود!
:::

:::hint[راهنمایی ۲: ایدهٔ کلیدی و ابزارها]{#tier-2 tier=2 foldable}
برای تضمین $\mathbf{y} \ne \mathbf{0}$ حالت‌بندی کنید: حالت $\mathbf{x} = \mathbf{0}$ (و هر $\mathbf{x}$ با $x_1 = x_2 = 0$) را با $\mathbf{y} = (1, 0, \dots, 0)$، و حالت $(x_1, x_2) \ne (0, 0)$ را با $\mathbf{y} = (-x_2, x_1, 0, \dots, 0)$ پوشش دهید. برای $k = 1$ از گزارهٔ ۱.۱۶(ب) (نبود مقسوم‌علیه صفر در $\mathbb{R}$) بهره بگیرید.
:::

:::hint[راهنمایی ۳: اسکلت برهان]{#tier-3 tier=3 foldable}
1. برای $k \ge 2$، حالت $\mathbf{x} = \mathbf{0}$ را مستقیماً با انتخاب $\mathbf{y} = \mathbf{e}_1 = (1, 0, \dots, 0) \ne \mathbf{0}$ حل کنید.
2. برای $\mathbf{x} \ne \mathbf{0}$، دو زیرحالت $(x_1, x_2) \ne (0, 0)$ (انتخاب $\mathbf{y} = (-x_2, x_1, 0, \dots, 0)$) و $x_1 = x_2 = 0$ (انتخاب $\mathbf{y} = (1, 0, \dots, 0)$) را جداگانه بررسی کنید.
3. برای $k = 1$، نشان دهید حکم در $x = 0$ برقرار است و برای هر $x \ne 0$ شکست می‌خورد؛ بنابراین گزارهٔ عمومی روی $x \in \mathbb{R}^1$ نادرست است.
:::

::::::solution[راه‌حل کامل و استوار]{#solution foldable}

:::tip[جرقهٔ کلیدی]
جابه‌جایی دو مؤلفهٔ نخست همراه با قرینه کردن یکی از آن‌ها بردار متعامد $(-x_2, x_1, 0, \dots, 0)$ را می‌سازد، و در حالت $x_1 = x_2 = 0$ انتخاب $\mathbf{e}_1 = (1, 0, \dots, 0)$ ناصفر بودن $\mathbf{y}$ را تضمین می‌کند.
:::

:::::proof[ساخت بردار برای k >= 2 و تحلیل مثال نقض در k = 1]{#proof-ortho}

::::step[گام ۱: حالت k >= 2 و x = 0]{#step-1 cites="euclidean-space-inner-product-and-norm"}
فرض کنید $k \ge 2$ و $\mathbf{x} = \mathbf{0} = (0, 0, \dots, 0) \in \mathbb{R}^k$. نخستین بردار پایهٔ استاندارد را انتخاب کنید:

$$
\mathbf{y} = (1, 0, \dots, 0) \in \mathbb{R}^k.
$$

چون $y_1 = 1 \ne 0$ است، داریم $\mathbf{y} \ne \mathbf{0}$ و همچنین

$$
\mathbf{x} \cdot \mathbf{y} = 0 \cdot 1 + \sum_{i=2}^k 0 \cdot 0 = 0.
$$
::::

::::step[گام ۲: حالت k >= 2 و x != 0]{#step-2 cites="euclidean-space-inner-product-and-norm"}
فرض کنید $k \ge 2$ و $\mathbf{x} = (x_1, x_2, \dots, x_k) \ne \mathbf{0}$. دو زیرحالت جامع زیر را برای دو مؤلفهٔ نخست $(x_1, x_2)$ در نظر می‌گیریم:

* **زیرحالت ۲الف ($(x_1, x_2) \ne (0, 0)$):** دست‌کم یکی از $x_1$ یا $x_2$ ناصفر است. چون $k \ge 2$ است، می‌توانیم تعریف کنیم:

$$
\mathbf{y} = (-x_2, x_1, 0, \dots, 0) \in \mathbb{R}^k,
$$

که در آن مؤلفه‌های $y_3, \dots, y_k$ برابر $0$ هستند (و اگر $k = 2$ باشد وجود ندارند). زیرا $-x_2 \ne 0$ یا $x_1 \ne 0$ است، داریم $\mathbf{y} \ne \mathbf{0}$ و

$$
\mathbf{x} \cdot \mathbf{y} = x_1(-x_2) + x_2 x_1 + \sum_{i=3}^k x_i \cdot 0 = -x_1 x_2 + x_1 x_2 = 0.
$$

* **زیرحالت ۲ب ($x_1 = x_2 = 0$):** بردار $\mathbf{y} = (1, 0, \dots, 0) \in \mathbb{R}^k$ را برگزینید. آنگاه $y_1 = 1 \ne 0$ می‌دهد $\mathbf{y} \ne \mathbf{0}$ و

$$
\mathbf{x} \cdot \mathbf{y} = 0 \cdot 1 + 0 \cdot 0 + \sum_{i=3}^k x_i \cdot 0 = 0.
$$

بنابراین در هر حالت برای $k \ge 2$، برداری چون $\mathbf{y} \in \mathbb{R}^k$ با $\mathbf{y} \ne \mathbf{0}$ و $\mathbf{x} \cdot \mathbf{y} = 0$ وجود دارد.
::::

::::step[گام ۳: بررسی حالت k = 1]{#step-3 cites="field-axioms-and-arithmetic-props"}
**خیر**، این گزاره هنگامی که $k = 1$ باشد **نادرست** است (و برای هر $x \ne 0$ نقض می‌شود). در $\mathbb{R}^1 = \mathbb{R}$، ضرب داخلی همان ضرب عادی اعداد حقیقی است: $\mathbf{x} \cdot \mathbf{y} = x y$.

* اگر $x = 0$ باشد، انتخاب $y = 1 \ne 0$ می‌دهد $x \cdot y = 0 \cdot 1 = 0$، پس در $x = 0$ بردار متعامد ناصفر وجود دارد.
* اگر $x \ne 0$ باشد (برای نمونه $x = 1$)، آنگاه برای هر $y \in \mathbb{R}^1$ با $y \ne 0$، [[field-axioms-and-arithmetic-props|گزارهٔ ۱.۱۶(ب)]] (نبود مقسوم‌علیه‌های صفر در میدان) نتیجه می‌دهد $x y \ne 0$. پس **هیچ** $y \in \mathbb{R}^1$ ناصفری در $x \cdot y = 0$ صدق نمی‌کند.
::::

:::::

::::::

:::pitfall[خطاهای رایج و حالت‌های مرزی]
1. **نوشتن بی‌قیدوشرط $\mathbf{y} = (-x_2, x_1, 0, \dots, 0)$:** اگر $\mathbf{x} = \mathbf{0}$ باشد، یا حتی اگر $\mathbf{x} = (0, 0, 5) \in \mathbb{R}^3$ ($k \ge 3$ با $x_1 = x_2 = 0$) باشد، فرمول $(-x_2, x_1, 0, \dots, 0)$ بردار $\mathbf{0}$ را تولید می‌کند که شرط $\mathbf{y} \ne \mathbf{0}$ را نقض می‌کند. همواره حالت $x_1 = x_2 = 0$ را جدا کنید (یا وقتی $\mathbf{x} \ne \mathbf{0}$ است اندیسی چون $m$ با $x_m \ne 0$ برگزینید).
2. **گفتن اینکه «برای $k = 1$ هرگز برقرار نیست»:** در کاربرد سورها دقیق باشید. گزارهٔ عمومی («برای هر $x \in \mathbb{R}^1$، یک $y \ne 0$ با $x y = 0$ وجود دارد») نادرست است زیرا برای هر $x \ne 0$ شکست می‌خورد؛ اما در $x = 0$ مقدار $y = 1$ همچنان جواب است.
:::

:::remark[نگرش کلان و پیوندها]
به زبان جبر خطی، متمم متعامد $\mathbf{x}^\perp = \{\mathbf{y} \in \mathbb{R}^k : \mathbf{x} \cdot \mathbf{y} = 0\}$ هستهٔ تابعک خطی $\mathbf{y} \mapsto \mathbf{x} \cdot \mathbf{y}$ است. بنا بر قضیهٔ رتبه–پوچی، اگر $\mathbf{x} = \mathbf{0}$ باشد $\dim(\mathbf{x}^\perp) = k$ و اگر $\mathbf{x} \ne \mathbf{0}$ باشد $\dim(\mathbf{x}^\perp) = k - 1$ است.

بنابراین برای هر $k \ge 2$ داریم $\dim(\mathbf{x}^\perp) \ge k - 1 \ge 1$ که وجود بردارهای ناصفر در $\mathbf{x}^\perp$ را تضمین می‌کند؛ در حالی که برای $k = 1$ و $x \ne 0$ داریم $\dim(\mathbf{x}^\perp) = 0$ و $\mathbf{x}^\perp = \{0\}$. دقیقاً همین واقعیت امکان ساخت بی‌شمار جواب در [[rudin-ch1-ex-16|تمرین ۱.۱۶]] را برای $k \ge 3$ ($\dim(\mathbf{u}^\perp) = k - 1 \ge 2$) فراهم می‌آورد.
:::
