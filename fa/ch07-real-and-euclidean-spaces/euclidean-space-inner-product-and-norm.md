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
source_hash: "sha256:099df1e7ad2d"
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
verification_tier: L0_schema
sources:
  - rudin-pma-3e#Sec1.36:p16
  - silvia-companion-1999#Sec3.1:p74-77
  - bergman-rudin-notes#p16
authors:
  - human:arsalan-dalvand
created: '2026-12-03T22:47:29Z'
updated: '2026-12-06T01:30:00Z'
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
آنالیز حقیقی به صحنه‌ای هندسی نیاز دارد که در آن حدها، گوی‌ها و پیوستگی در هر بُعدی کار کنند. رودین در بخش ۱.۳۶ فضای $\mathbb{R}^k$ را از $k$-تایی‌های مرتب حقیقی می‌سازد و با کمک [[theorem-existence-of-nth-roots|قضیهٔ وجود ریشهٔ nام]]، ضرب داخلی و نُرم اقلیدسی را بر آن تعریف می‌کند. همین گام، فهرست‌های عددی را به هندسهٔ متری تبدیل می‌کند.
:::

**به زبان ساده:** هر نقطه در $\mathbb{R}^k$ فهرستی از $k$ مختصه است. جمع بردارها جایگاه را جابه‌جا می‌کند، ضرب داخلی میزان هم‌راستایی دو جهت را می‌سنجد و نُرم اقلیدسی فاصلهٔ مستقیم تا مبدأ را به دست می‌دهد.:sidenote[رودین به جای نماد $\|\mathbf{x}\|_2$ برای نُرم اقلیدسی از $|\mathbf{x}|$ استفاده می‌کند و نُرم‌های دوخطی را به فضاهای عمومی‌تر می‌سپارد.]

---

## ۱. تعریف صوری (رودین ۱.۳۶)

:::definition[فضای اقلیدسی kبعدی، ضرب داخلی و نُرم]{#definition}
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
این عملیات از قوانین جابه‌جایی، شرکت‌پذیری و توزیع‌پذیری در [[field-axioms-and-arithmetic-props|اصول موضوع میدان]] پیروی می‌کنند و $\mathbb{R}^k$ را به یک :cloze[فضای برداری]{hint="ساختار جبری روی میدان اعداد حقیقی"} روی $\mathbb{R}$ تبدیل می‌سازند. بردار صفر برابر $\mathbf{0} = (0, \dots, 0)$ است.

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

چون برای هر $x_i \in \mathbb{R}$ داریم $x_i^2 \ge 0$ ([[ordered-field-and-order-props|خواص میدان مرتب]])، مجموع $\sum_{i=1}^k x_i^2$ نامنفی است. وقتی این مجموع مثبت باشد، ریشهٔ دوم مثبت یکتای آن بنا بر [[theorem-existence-of-nth-roots|قضیهٔ وجود ریشهٔ nام]] وجود دارد؛ وقتی برابر $0$ باشد، قرار می‌دهیم $0^{1/2} = 0$.

### شهود متریک و نُرم (رودین ۱.۳۸)

نُرم اقلیدسی $|\mathbf{x}|$ فاصلهٔ $\mathbf{x}$ تا مبدأ را می‌سنجد؛ بنابراین $|\mathbf{x} - \mathbf{y}|$ فاصلهٔ مستقیم $d(\mathbf{x}, \mathbf{y})$ میان دو نقطهٔ $\mathbf{x}$ و $\mathbf{y}$ است. در بازی منطقی، حریف هر $\mathbf{x}, \mathbf{y} \in \mathbb{R}^k$ و اسکالر $\alpha \in \mathbb{R}$ را برمی‌گزیند و نُرم همواره فاصله‌ای نامنفی با مقیاس‌پذیری $|\alpha \mathbf{x}| = |\alpha||\mathbf{x}|$ به دست می‌دهد.:sidenote[سیلویا (بخش ۳.۱، تذکر ۳.۱.۳) یادآور می‌شود تعریف دقیق زوج مرتب $(a,b)=\{\{a\},\{a,b\}\}$ نیازمند قراردادهای تودرتو برای تعریف $n$-تایی است.]

---

## ۲. پرسش‌وپاسخ برگمن: بردارها در برابر میدان‌ها و بردار صفر

:::question[پرسش ۱ برگمن: چرا فضای برداری R^k (برای k >= 3) یک میدان نیست؟]{foldable}
**پرسش دانشجو:** *فضای $\mathbb{R}^k$ در اصول جمع (A1) تا (A5) صدق می‌کند و ضرب داخلی $\mathbf{x} \cdot \mathbf{y}$ (و در $\mathbb{R}^3$ ضرب خارجی) هم داریم؛ پس چرا میدان نیست؟*

**پاسخ برگمن (درس‌گفتار برکلی M104):** خیر؛ یک میدان به ضرب درونی $F \times F \to F$ با اصول (M1) تا (M5) و (D) نیاز دارد. فضای برداری تنها ضرب اسکالر بیرونی $\mathbb{R} \times \mathbb{R}^k \to \mathbb{R}^k$ دارد. خروجی ضرب داخلی یک اسکالر در $\mathbb{R}$ است نه برداری در $\mathbb{R}^k$، و ضرب خارجی در $\mathbb{R}^3$ جابه‌جایی‌پذیری، شرکت‌پذیری و وارون ضربی ندارد. در میان فضاهای اقلیدسی، تنها $\mathbb{R}^1$ و $\mathbb{R}^2 \cong \mathbb{C}$ ساختار میدان می‌پذیرند.
:::

:::question[پرسش ۲ برگمن: آیا بردار صفر در R^k همان بردار صفر در R^m است؟]{foldable}
**پرسش دانشجو:** *برای $k < m$، آیا بردار صفر $\mathbf{0} \in \mathbb{R}^k$ دقیقاً همان شیء ریاضی $\mathbf{0} \in \mathbb{R}^m$ است؟*

**پاسخ برگمن (بر تعریف ۱.۳۶ رودین، ص ۱۶):** به معنای دقیق کلمه خیر؛ یکی $k$-تایی و دیگری $m$-تایی است. نویسندگان تنها پس از نشاندن صریح $\mathbb{R}^k$ در زیرفضایی از $\mathbb{R}^m$ که $m - k$ مختصهٔ پایانی آن صفر است، آن دو را یکی می‌انگارند.:sidenote[برای تفاوت هندسی حاصل‌ضرب‌های دکارتی $C \times I$ و $I \times C$ در $\mathbb{R}^3$ بنگرید به سیلویا (بخش ۳.۱، مثال ۳.۱.۹).]
:::

---

## ۳. سه‌گانهٔ مثال‌ها ($\mathbb{R}^1$، $\mathbb{R}^2$، $\mathbb{R}^k$) و آزمون مرزها

1. **خط حقیقی $\mathbb{R}^1$ (رودین ۱.۳۸):** در اینجا $k = 1$ و $\mathbf{x} = (x)$ است. نُرم $|x| = (x^2)^{1/2}$ همان قدر مطلق معمولی و $x \cdot y = xy$ همان ضرب عادی است.
2. **صفحهٔ $\mathbb{R}^2$ (دو بردار ناصفر متعامد):** قرار دهید $\mathbf{x} = (3, -4)$ و $\mathbf{y} = (4, 3)$. هر دو نُرم $|\mathbf{x}| = |\mathbf{y}| = \sqrt{9 + 16} = 5$ دارند، اما $\mathbf{x} \cdot \mathbf{y} = 12 - 12 = 0$ است.
3. **فضای $\mathbb{R}^k$ برای $k = 3$:** در $\mathbb{R}^3$ قرار دهید $\mathbf{x} = (1, 2, -2)$ و $\mathbf{y} = (2, 1, 2)$. نُرم هر دو برابر $\sqrt{1 + 4 + 4} = 3$ و ضرب داخلی $\mathbf{x} \cdot \mathbf{y} = 2 + 2 - 4 = 0$ است.

### جدول محک فرض‌ها و بررسی عکس گزاره‌ها

| شرط | اگر حذف شود چه می‌شکند؟ | شاهد مشخص |
| :--- | :--- | :--- |
| یکسان بودن بُعد $k$ | جمع برداری و ضرب داخلی تعریف نمی‌شوند | $(1, 2) \in \mathbb{R}^2$ در برابر $(1, 2, 0) \in \mathbb{R}^3$ |
| حقیقی بودن مختصه‌ها $x_i \in \mathbb{R}$ | مجموع $\sum x_i^2$ می‌تواند صفر یا غیرحقیقی شود | $(1, i) \in \mathbb{C}^2$ می‌دهد $1^2 + i^2 = 0 \neq \lVert (1,i) \rVert^2$ |
| $k \in \mathbb{N}$ ($k \ge 1$) | مختصه‌ای برای ساخت $k$-تایی وجود ندارد | فضای تهی‌بُعد $\mathbb{R}^0 = \{()\}$ جهت یکه ندارد |

**آیا عکس گزاره‌ها برقرار است؟** آیا $\mathbf{x} \cdot \mathbf{y} = 0$ نتیجه می‌دهد $\mathbf{x} = \mathbf{0}$ یا $\mathbf{y} = \mathbf{0}$؟ خیر: $(3, -4) \cdot (4, 3) = 0$ با آنکه هر دو ناصفرند. همچنین $|\mathbf{x}| = |\mathbf{y}|$ تساوی $\mathbf{x} = \mathbf{y}$ را نتیجه نمی‌دهد؛ همهٔ نقاط دایرهٔ واحد نُرم $1$ دارند.

:::question[چالش ساخت مثال یادگیرنده]
دو بردار ناصفر $\mathbf{x}, \mathbf{y} \in \mathbb{R}^3$ بسازید به‌گونه‌ای که $\mathbf{x} \cdot \mathbf{y} = 0$ و $|\mathbf{x}| = |\mathbf{y}| = 1$.
:::

| عمل | ورودی‌ها | فضای خروجی | مثال در $\mathbb{R}^2$ |
| :--- | :--- | :--- | :--- |
| جمع برداری $\mathbf{x} + \mathbf{y}$ | $\mathbf{x}, \mathbf{y} \in \mathbb{R}^k$ | $\mathbb{R}^k$ | $(1, 2) + (3, -1) = (4, 1)$ |
| ضرب اسکالر $\alpha\mathbf{x}$ | $\alpha \in \mathbb{R}$، $\mathbf{x} \in \mathbb{R}^k$ | $\mathbb{R}^k$ | $-2(1, 3) = (-2, -6)$ |
| ضرب داخلی $\mathbf{x} \cdot \mathbf{y}$ | $\mathbf{x}, \mathbf{y} \in \mathbb{R}^k$ | $\mathbb{R}$ | $(3, -4) \cdot (4, 3) = 0$ |
| نُرم اقلیدسی $\lvert \mathbf{x} \rvert$ | $\mathbf{x} \in \mathbb{R}^k$ | $[0, \infty) \subseteq \mathbb{R}$ | $\lvert (3, -4) \rvert = 5$ |

:::tip[جمع‌بندی ۳۰ ثانیه‌ای]
فضای اقلیدسی $\mathbb{R}^k$ ساختار فضای برداری حقیقی را با ضرب داخلی $\mathbf{x} \cdot \mathbf{y} \in \mathbb{R}$ و نُرم $|\mathbf{x}| = (\mathbf{x}\cdot\mathbf{x})^{1/2} \ge 0$ ترکیب می‌کند. به نوع خروجی‌ها ($\mathbb{R}^k$ در برابر $\mathbb{R}$) دقت کنید، به یاد داشته باشید بردارهای ناصفر متعامد ضرب داخلی صفر دارند، و $\mathbb{R}^k$ ($k \ge 3$) را میدان نپندارید.
:::
