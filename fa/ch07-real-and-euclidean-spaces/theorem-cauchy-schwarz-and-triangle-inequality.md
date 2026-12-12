---
uid: MK-YGJM0P
kind: assertion
subtype: theorem
slug: theorem-cauchy-schwarz-and-triangle-inequality
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:0576d9124286"
translators:
  - "process:ai-translator/2.0"
title_fa: ۱.۳۷ — نامساوی کوشی–شوارتز و نامساوی مثلثی در فضای اقلیدسی
title_en: 1.37 — Cauchy-Schwarz and Triangle Inequalities in R^k
aliases:
  - نامساوی کوشی-شوارتز
  - نامساوی مثلثی
  - قضیه ۱.۳۷ رودین
slogan_fa: کران‌داری ضرب داخلی با حاصل‌ضرب نُرم‌ها و خواص متری نُرم اقلیدسی در R^k
slogan_en: Inner product bound by product of norms and metric norm properties in Euclidean space R^k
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
  - rudin-pma-3e#Sec1.37:p16-17
  - silvia-companion-1999#Sec3.1:p75-77
  - bergman-rudin-notes#p16
authors:
  - human:arsalan-dalvand
created: '2026-12-03T22:47:29Z'
updated: '2026-12-06T01:30:00Z'
rel_requires:
  - euclidean-space-inner-product-and-norm
tags:
  - نامساوی_کوشی_شوارتز
  - نامساوی_مثلثی
  - نرم_اقلیدسی
  - فضای_متری
  - رودین
---

:::abstract[پیام محوری و شهود]
چگونه فهرست‌های عددی در [[euclidean-space-inner-product-and-norm|فضای اقلیدسی، ضرب داخلی و نُرم اقلیدسی]] را به هندسهٔ واقعی تبدیل کنیم؟ قضیهٔ ۱.۳۷ رودین شش نامساوی نُرم را در $\mathbb{R}^k$ برقرار می‌سازد که طول، هم‌راستایی زاویه و فاصلهٔ مستقیم را تثبیت می‌کنند. بخش‌های (الف)، (ب) و (ج) دقیقاً اصول فضای متری را برای $(\mathbb{R}^k, d)$ فراهم می‌آورند.
:::

**به زبان ساده:** ضرب داخلی دو بردار هرگز از حاصل‌ضرب نُرم‌هایشان بیشتر نمی‌شود، و حرکت مستقیم از $\mathbf{x}$ به $\mathbf{z}$ هرگز از گذر از $\mathbf{y}$ طولانی‌تر نیست. در بازی منطقی، حریف هر بُعد $k$ و هر سه نقطهٔ $\mathbf{x}, \mathbf{y}, \mathbf{z} \in \mathbb{R}^k$ را برمی‌گزیند و هر شش کران بی‌استثنا برقرار می‌مانند.:sidenote[سیلویا (بخش ۳.۱، تذکر ۳.۱.۷) یادآور می‌شود در $\mathbb{R}^2$ داریم $\mathbf{x}\cdot\mathbf{y} = |\mathbf{x}||\mathbf{y}|\cos\theta$؛ پس کوشی–شوارتز بازتاب $|\cos\theta| \le 1$ است.]

---

## ۱. بیان صوری (قضیهٔ ۱.۳۷ رودین)

:::theorem[خواص نرم اقلیدسی و نامساوی کوشی-شوارتز]{#statement}
فرض کنید :hyp[$\mathbf{x}, \mathbf{y}, \mathbf{z} \in \mathbb{R}^k$]{#H1} و :hyp[$\alpha \in \mathbb{R}$]{#H2}. آنگاه :goal[هر شش رابطهٔ زیر برقرارند]{#G}:

* **(الف)** $|\mathbf{x}| \ge 0$؛
* **(ب)** $|\mathbf{x}| = 0$ اگر و تنها اگر $\mathbf{x} = \mathbf{0}$؛
* **(پ)** $|\alpha\mathbf{x}| = |\alpha| |\mathbf{x}|$؛
* **(ت)** $|\mathbf{x} \cdot \mathbf{y}| \le |\mathbf{x}| |\mathbf{y}|$ *(نامساوی شوارتز / کوشی–شوارتز)*؛
* **(ث)** $|\mathbf{x} + \mathbf{y}| \le |\mathbf{x}| + |\mathbf{y}|$ *(نامساوی مثلثی)*؛
* **(ج)** $|\mathbf{x} - \mathbf{z}| \le |\mathbf{x} - \mathbf{y}| + |\mathbf{y} - \mathbf{z}|$ *(نامساوی مثلثی متری)*.

(قضیهٔ ۱.۳۷ رودین، ص ۱۶.)
:::

---

## ۲. شرط تساوی هندسی، نقش متری و ملحقهٔ برگمن

* **ساختار متری (رودین ۱.۳۸، ص ۱۷):** با تعریف $d(\mathbf{x}, \mathbf{y}) = |\mathbf{x} - \mathbf{y}|$، بخش‌های (الف)، (ب) و (ج) همراه با تقارن $|\mathbf{x} - \mathbf{y}| = |\mathbf{y} - \mathbf{x}|$ (از بخش (پ) با $\alpha = -1$) فضای $(\mathbb{R}^k, d)$ را به یک فضای متری تبدیل می‌کنند.
* **تساوی هندسی در کوشی–شوارتز ($\mathbf{x} \parallel \mathbf{y}$):** تساوی $|\mathbf{x} \cdot \mathbf{y}| = |\mathbf{x}| |\mathbf{y}|$ برقرار است اگر و تنها اگر $\mathbf{x}$ و $\mathbf{y}$ هم‌راستا باشند. یعنی $\mathbf{x} = \mathbf{0}$، $\mathbf{y} = \mathbf{0}$ یا $\mathbf{x} = \lambda \mathbf{y}$ برای یک $\lambda \in \mathbb{R}$ (سیلویا، تذکر ۳.۱.۷، متناظر با $\theta \in \{0, \pi\}$).:sidenote[تفاوت دو شرط تساوی را به خاطر بسپارید: کوشی–شوارتز هر $\lambda \in \mathbb{R}$ را می‌پذیرد، ولی نامساوی مثلثی شرط $\lambda \ge 0$ را می‌طلبد.]
* **تساوی هندسی در نامساوی مثلثی (قضیهٔ ۳.۱.۸ سیلویا):** تساوی $|\mathbf{x} + \mathbf{y}| = |\mathbf{x}| + |\mathbf{y}|$ برقرار است اگر و تنها اگر $\mathbf{x} = \mathbf{0}$ یا $\mathbf{y} = \lambda \mathbf{x}$ با **$\lambda \ge 0$** (هم‌جهت). در بخش (ج)، تساوی $|\mathbf{x} - \mathbf{z}| = |\mathbf{x} - \mathbf{y}| + |\mathbf{y} - \mathbf{z}|$ برقرار است اگر و تنها اگر $\mathbf{y} = r\mathbf{x} + (1 - r)\mathbf{z}$ برای یک $r \in [0, 1]$، یعنی $\mathbf{y}$ روی پاره‌خط واصل $\mathbf{x}$ و $\mathbf{z}$ قرار داشته باشد.

:::remark[ملحقه برگمن درباره بردارهای یکه جهت]{foldable}
جرج برگمن در غلط‌نامه و ملحقات خود (بر ص ۱۶)، گزارهٔ مکمل **(چ)** را به قضیهٔ ۱.۳۷ می‌افزاید: با فرض $k > 0$، برای هر $\mathbf{x} \in \mathbb{R}^k$ بردار یکه‌ای مانند $\mathbf{u} \in \mathbb{R}^k$ با $|\mathbf{u}| = 1$ وجود دارد به‌گونه‌ای که $\mathbf{u} \cdot \mathbf{x} = |\mathbf{x}|$. در واقع، اگر $\mathbf{x} \ne \mathbf{0}$ کافی است $\mathbf{u} = |\mathbf{x}|^{-1}\mathbf{x}$ را انتخاب کنیم؛ و اگر $\mathbf{x} = \mathbf{0}$ هر بردار یکه‌ای مانند $(1, 0, \dots, 0)$ پاسخ‌گو است.
:::

---

## ۳. سه‌گانهٔ مثال‌ها، محک فرض‌ها و بررسی عکس قضیه

1. **بردارهای هم‌جهت (تساوی در هر دو بند ت و ث):** قرار دهید $\mathbf{x} = (1, 2)$ و $\mathbf{y} = (2, 4) = 2\mathbf{x}$. آنگاه $|\mathbf{x} \cdot \mathbf{y}| = 10 = \sqrt{5} \cdot \sqrt{20} = |\mathbf{x}||\mathbf{y}|$ و نیز $|\mathbf{x} + \mathbf{y}| = |(3, 6)| = 3\sqrt{5} = |\mathbf{x}| + |\mathbf{y}|$.
2. **بردارهای متعامد (اکید در هر دو):** قرار دهید $\mathbf{x} = (3, 0)$ و $\mathbf{y} = (0, 4)$. در اینجا $|\mathbf{x} \cdot \mathbf{y}| = 0 < 12 = |\mathbf{x}||\mathbf{y}|$ و $|\mathbf{x} + \mathbf{y}| = 5 < 7 = |\mathbf{x}| + |\mathbf{y}|$ است.
3. **بردارهای خلاف‌جهت (تساوی در ت، اکید در ث):** قرار دهید $\mathbf{x} = (1, 0)$ و $\mathbf{y} = (-1, 0) = -\mathbf{x}$. هنوز $|\mathbf{x} \cdot \mathbf{y}| = 1 = |\mathbf{x}||\mathbf{y}|$ برقرار است، ولی $|\mathbf{x} + \mathbf{y}| = 0 < 2 = |\mathbf{x}| + |\mathbf{y}|$ می‌شود.

### جدول محک فرض‌ها و بررسی عکس گزاره‌ها

| شرط یا ادعا | اگر تغییر کند چه رخ می‌دهد؟ | مثال نقض / شاهد |
| :--- | :--- | :--- |
| قدر مطلق در بند (ت) | حذف $\lvert \cdot \rvert$ تساوی را در خلاف‌جهت‌ها می‌شکند | $\mathbf{x} = (1,0), \mathbf{y} = (-1,0) \implies \mathbf{x}\cdot\mathbf{y} = -1 < 1$ |
| هم‌جهت بودن $\lambda \ge 0$ در (ث) | $\lambda$ منفی تساوی مثلثی را از بین می‌برد | $\mathbf{x} = (1,0), \mathbf{y} = (-2,0) \implies \lvert \mathbf{x}+\mathbf{y} \rvert = 1 < 3$ |
| مختصه‌های حقیقی $\mathbb{R}^k$ | بردارهای مختلط به مزدوج $\overline{y_i}$ نیاز دارند | بدون مزدوج‌گیری، $(1, i) \cdot (1, i) = 0$ است |

**آیا عکس قضیه برقرار است؟** سه اشتباه رایج در عکس‌گرفتن رد می‌شوند:
* آیا $|\mathbf{x} \cdot \mathbf{y}| = |\mathbf{x}||\mathbf{y}|$ نتیجه می‌دهد $\mathbf{x} = \mathbf{y}$؟ **خیر** — تنها هم‌راستایی ($\mathbf{x} \parallel \mathbf{y}$) را نتیجه می‌دهد.
* آیا وابستگی خطی ($\mathbf{y} = \lambda \mathbf{x}$) تساوی $|\mathbf{x} + \mathbf{y}| = |\mathbf{x}| + |\mathbf{y}|$ را نتیجه می‌دهد؟ **خیر** — تنها $\lambda \ge 0$ کافی است؛ در $\lambda < 0$ نامساوی اکید می‌شود.
* آیا هر متریک $d$ با اصول (الف)، (ب) و (ج) از یک نُرم همگن مانند (پ) می‌آید؟ **خیر** — متریک گسستهٔ $d(x, y) = 1$ ($x \neq y$) کران‌دار است و با $|\alpha|$ مقیاس نمی‌خورد.:sidenote[این نکته در توپولوژی متری کلیدی است: هر نُرم یک متریک $d(\mathbf{x},\mathbf{y})=|\mathbf{x}-\mathbf{y}|$ می‌سازد، ولی عکس آن همواره درست نیست.]

---

## ۴. برهان صوری

:::proof[برهان صوری کامل]{foldable}
![[proof-cauchy-schwarz-and-triangle-inequality]]
:::

:::tip[جمع‌بندی ۳۰ ثانیه‌ای]
قضیهٔ ۱.۳۷ شش نامساوی را اثبات می‌کند که ساختار متری $\mathbb{R}^k$ را می‌سازند. تساوی در کوشی–شوارتز ($|\mathbf{x}\cdot\mathbf{y}| \le |\mathbf{x}||\mathbf{y}|$) برای هر جفت موازی $\mathbf{x} \parallel \mathbf{y}$ رخ می‌دهد، اما تساوی در نامساوی مثلثی ($|\mathbf{x}+\mathbf{y}| = |\mathbf{x}|+|\mathbf{y}|$) مستلزم **هم‌جهت بودن** ($\lambda \ge 0$) است.
:::
