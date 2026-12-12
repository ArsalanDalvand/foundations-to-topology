---
uid: MK-W21NDQ
kind: proof
subtype: rigorous
slug: proof-cauchy-schwarz-and-triangle-inequality
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:d660b97fe6b2"
translators:
  - "process:ai-translator/2.0"
title_fa: ۱.۳۷ — برهان نامساوی کوشی–شوارتز و نامساوی مثلثی
title_en: 1.37 — Proof of Cauchy-Schwarz and Triangle Inequalities
aliases:
  - برهان نامساوی شوارتز
  - برهان نامساوی مثلثی
  - برهان قضیه ۱.۳۷ رودین
slogan_fa: اثبات نامساوی کوشی–شوارتز با نامنفی بودن مجموع مربعات و استنتاج نامساوی مثلثی از بسط نُرم
slogan_en: Proving Cauchy-Schwarz via nonnegativity of sums of squares and deducing the triangle inequality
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
sources:
  - rudin-pma-3e#Sec1.37:p16-17
  - silvia-companion-1999#Sec3.1:p76
authors:
  - human:arsalan-dalvand
created: '2026-12-03T22:47:29Z'
updated: '2026-12-06T01:30:00Z'
rel_proves:
  - theorem-cauchy-schwarz-and-triangle-inequality
rel_requires:
  - theorem-cauchy-schwarz-and-triangle-inequality
tags:
  - نامساوی_کوشی_شوارتز
  - نامساوی_مثلثی
  - نرم_اقلیدسی
  - برهان_مستقیم
  - رودین
---

:::abstract[نقشهٔ راه برهان و انگیزه]
* **استراتژی اصلی:** بررسی مستقیم بندهای (الف) تا (پ)، اثبات نامنفی بودن عبارت درجه‌دوم برای کوشی–شوارتز (ت) همراه با کاوش ۳.۱.۶ سیلویا، و بسط رودین برای نامساوی‌های مثلثی (ث) و (ج).
* **نقشهٔ سه‌خطی:** بررسی نامنفی بودن، معین بودن و مقیاس‌پذیری نُرم $\leftarrow$ بسط $|\mathbf{x} - t\mathbf{y}|^2 \ge 0$ در $t = (\mathbf{x}\cdot\mathbf{y})/|\mathbf{y}|^2$ برای اثبات $|\mathbf{x}\cdot\mathbf{y}| \le |\mathbf{x}||\mathbf{y}|$ $\leftarrow$ کران‌دار کردن $|\mathbf{x}+\mathbf{y}|^2$ و جایگذاری تفاضل‌ها برای (ج).
:::

**به زبان ساده:** نقطهٔ $t\mathbf{y}$ را روی خط راست امتداد $\mathbf{y}$ بلغزانید تا بیشترین نزدیکی به $\mathbf{x}$ را پیدا کنید. چون مربع فاصلهٔ $|\mathbf{x} - t\mathbf{y}|^2$ هرگز منفی نمی‌شود، کمترین فاصله فوراً نامساوی کوشی–شوارتز را به دست می‌دهد.:sidenote[از دید هندسی، مقدار $t = (\mathbf{x}\cdot\mathbf{y})/|\mathbf{y}|^2$ ضریب تصویر متعامد $\mathbf{x}$ روی خط تولیدشده با $\mathbf{y}$ است.]

---

:::remark[روی چرک‌نویس: چرا عبارت درجه‌دوم |\mathbf{x} - t\mathbf{y}|^2 >= 0 را می‌سازیم؟]{foldable}
اگر بخواهید این برهان را خودتان کشف کنید، چگونه به ترکیب $|\mathbf{x} - t\mathbf{y}|^2$ می‌رسید؟

1. **آزمودن یک ترکیب خطی:** بردار خطای $\mathbf{x} - t\mathbf{y}$ را با پارامتر آزاد $t \in \mathbb{R}$ بسازید. چون مربع نُرم همواره نامنفی است، برای هر $t$ داریم $0 \le |\mathbf{x} - t\mathbf{y}|^2$.
2. **بسط به یک چندجمله‌ای درجه‌دوم بر حسب $t$:** قرار دهید $A = |\mathbf{y}|^2$، $C = \mathbf{x}\cdot\mathbf{y}$ و $B = |\mathbf{x}|^2$. بسط عبارت می‌دهد:
   $$
   q(t) = A t^2 - 2C t + B = \sum_{j=1}^k (x_j - t y_j)^2 \ge 0 \quad \forall t \in \mathbb{R}.
   $$
3. **خواندن مبین یا رأس سهمی:** سهمی $At^2 - 2Ct + B \ge 0$ با $A > 0$ باید مبین نامثبت $\Delta = 4C^2 - 4AB \le 0$ داشته باشد، یعنی $C^2 \le AB$. به‌طور معادل، قرار دادن رأس $t = C/A$ می‌دهد $B - C^2/A \ge 0$ و ضرب در $A$ صورتِ $|A\mathbf{x} - C\mathbf{y}|^2 \ge 0$ را می‌سازد.
:::

---

## ۱. برهان صوری تعاملی (قضیهٔ ۱.۳۷ رودین، ص ۱۶ تا ۱۷)

:::::proof[برهان خواص نرم اقلیدسی، نامساوی کوشی-شوارتز و نامساوی‌های مثلثی]

::::step[[باز کردن تعریف] گام ۱: بررسی نامنفی بودن، معین بودن و مقیاس‌پذیری]{uses="H1,H2" cites="euclidean-space-inner-product-and-norm,ordered-field-and-order-props,theorem-existence-of-nth-roots"}
فرض کنید $\mathbf{x}, \mathbf{y}, \mathbf{z} \in \mathbb{R}^k$ ($H1$) و $\alpha \in \mathbb{R}$ ($H2$). بنا بر [[ordered-field-and-order-props|خواص میدان مرتب]]، برای هر $i$ داریم $x_i^2 \ge 0$؛ پس $\sum_{i=1}^k x_i^2 \ge 0$ و ریشهٔ دوم نامنفی آن می‌دهد $|\mathbf{x}| \ge 0$ که بند (الف) را ثابت می‌کند.

مجموع اعداد حقیقی نامنفی برابر $0$ است اگر و تنها اگر تک‌تک جملات صفر باشند. پس $|\mathbf{x}| = 0 \iff \sum_{i=1}^k x_i^2 = 0 \iff x_i = 0$ برای هر $i \iff \mathbf{x} = \mathbf{0}$ که بند (ب) است. برای (پ)، [[theorem-existence-of-nth-roots|قضیهٔ وجود ریشهٔ nام]] می‌دهد:

$$
\begin{aligned}
|\alpha\mathbf{x}| &= \left(\sum_{i=1}^{k} (\alpha x_i)^2\right)^{1/2} \\
&= \left(\alpha^2 \sum_{i=1}^{k} x_i^2\right)^{1/2} = |\alpha||\mathbf{x}|.
\end{aligned}
$$
::::

::::step[[انتخاب کلیدی] گام ۲: کمینه‌سازی عبارت درجه‌دوم برای نامساوی کوشی–شوارتز]{uses="H1" cites="ordered-field-and-order-props,theorem-complex-schwarz-inequality"}
اگر $\mathbf{y} = \mathbf{0}$ باشد، هر دو طرف (ت) برابر $0$ هستند و نامساوی برقرار است. فرض کنید $\mathbf{y} \ne \mathbf{0}$؛ پس بنا بر بند (ب) داریم $|\mathbf{y}|^2 > 0$. برای هر $t \in \mathbb{R}$، بند (الف) و دوخطی بودن ضرب داخلی می‌دهند:

$$
\begin{aligned}
0 \le |\mathbf{x} - t\mathbf{y}|^2 &= (\mathbf{x} - t\mathbf{y}) \cdot (\mathbf{x} - t\mathbf{y}) \\
&= |\mathbf{x}|^2 - 2t(\mathbf{x} \cdot \mathbf{y}) + t^2 |\mathbf{y}|^2.
\end{aligned}
$$

با قرار دادن $t = (\mathbf{x} \cdot \mathbf{y}) / |\mathbf{y}|^2$ به دست می‌آوریم:

$$
\begin{aligned}
0 &\le |\mathbf{x}|^2 - 2\frac{(\mathbf{x} \cdot \mathbf{y})^2}{|\mathbf{y}|^2}
+ \frac{(\mathbf{x} \cdot \mathbf{y})^2}{|\mathbf{y}|^2} \\
&= |\mathbf{x}|^2 - \frac{(\mathbf{x} \cdot \mathbf{y})^2}{|\mathbf{y}|^2}.
\end{aligned}
$$

ضرب دو طرف در $|\mathbf{y}|^2 > 0$ نتیجه می‌دهد $(\mathbf{x} \cdot \mathbf{y})^2 \le |\mathbf{x}|^2 |\mathbf{y}|^2$، و با گرفتن ریشهٔ دوم نامنفی به $|\mathbf{x} \cdot \mathbf{y}| \le |\mathbf{x}| |\mathbf{y}|$ می‌رسیم که بند (ت) را ثابت می‌کند.

:::warrant[مسیر جایگزین: کاوش ۳.۱.۶ سیلویا از راه شوارتز مختلط]
سیلویا (بخش ۳.۱، کاوش ۳.۱.۶) بند (ت) را در دو خط از [[theorem-complex-schwarz-inequality|نامساوی شوارتز مختلط]] (قضیهٔ ۱.۳۵ رودین) نتیجه می‌گیرد: قرار دهید $a_j = x_j$ و $b_j = y_j$ در $\mathbb{R} \subseteq \mathbb{C}$؛ آنگاه $\overline{b_j} = y_j$ و $|\mathbf{x} \cdot \mathbf{y}|^2 = \left|\sum_{j=1}^k x_j \overline{y_j}\right|^2 \le \left(\sum_{j=1}^k x_j^2\right)\left(\sum_{j=1}^k y_j^2\right) = |\mathbf{x}|^2 |\mathbf{y}|^2$.
:::
::::

::::step[[کران جبری] گام ۳: استنتاج نامساوی مثلثی]{uses="H1"}
با استفاده از دوخطی بودن ضرب داخلی و بند (ت) (به صورت $\mathbf{x} \cdot \mathbf{y} \le |\mathbf{x} \cdot \mathbf{y}| \le |\mathbf{x}| |\mathbf{y}|$)، عیناً مانند رودین (ص ۱۷) محاسبه می‌کنیم:

$$
\begin{aligned}
|\mathbf{x} + \mathbf{y}|^2 &= (\mathbf{x} + \mathbf{y}) \cdot (\mathbf{x} + \mathbf{y}) \\
&= \mathbf{x} \cdot \mathbf{x} + 2\mathbf{x} \cdot \mathbf{y} + \mathbf{y} \cdot \mathbf{y} \\
&\le |\mathbf{x}|^2 + 2|\mathbf{x}| |\mathbf{y}| + |\mathbf{y}|^2 \\
&= (|\mathbf{x}| + |\mathbf{y}|)^2.
\end{aligned}
$$

چون $|\mathbf{x} + \mathbf{y}| \ge 0$ و $|\mathbf{x}| + |\mathbf{y}| \ge 0$ نامنفی‌اند، ریشه‌گیری نامنفی می‌دهد $|\mathbf{x} + \mathbf{y}| \le |\mathbf{x}| + |\mathbf{y}|$ که بند (ث) را ثابت می‌کند.:sidenote[توان دو گرفتن در آغاز، ریشه‌های دوم را از محاسبه حذف می‌کند و جمع نُرم‌ها را به بسط سادهٔ ضرب داخلی برمی‌گرداند.]
::::

::::step[[نتیجه‌گیری] گام ۴: استنتاج نامساوی مثلثی متری]{uses="H1" proves="G"}
با جایگزین کردن $\mathbf{x} - \mathbf{y}$ به‌جای $\mathbf{x}$ و $\mathbf{y} - \mathbf{z}$ به‌جای $\mathbf{y}$ در بند (ث)، و با توجه به اینکه $(\mathbf{x} - \mathbf{y}) + (\mathbf{y} - \mathbf{z}) = \mathbf{x} - \mathbf{z}$، به دست می‌آوریم:
$$
|\mathbf{x} - \mathbf{z}| \le |\mathbf{x} - \mathbf{y}| + |\mathbf{y} - \mathbf{z}|,
$$
که بند (ج) را ثابت و هر شش حکم ($G$) را کامل می‌کند. $\blacksquare$
::::

::::step[[دام] حذف جمله متقاطع ضرب داخلی هنگام به توان دو رساندن]{distractor reason="اتحاد فیثاغورس تنها زمانی برقرار است که x و y متعامد باشند؛ در حالت کلی بسط مربع نرم شامل جمله متقاطع 2(x . y) است که باید با نامساوی کوشی-شوارتز کران‌دار شود."}
مستقیماً بدون استفاده از نامساوی کوشی–شوارتز بنویسید $|\mathbf{x} + \mathbf{y}|^2 = |\mathbf{x}|^2 + |\mathbf{y}|^2 \le (|\mathbf{x}| + |\mathbf{y}|)^2$.
::::

:::::

---

## ۲. ردگیری عددی برهان در $\mathbb{R}^2$: $\mathbf{x} = (1, 2)$، $\mathbf{y} = (3, 4)$

کارکرد دقیق گام‌های ۲ و ۳ را روی $\mathbf{x} = (1, 2)$ و $\mathbf{y} = (3, 4)$ دنبال کنیم:

1. **محاسبهٔ نُرم‌ها و ضرب داخلی:** $|\mathbf{x}|^2 = 1^2 + 2^2 = 5$، $|\mathbf{y}|^2 = 3^2 + 4^2 = 25$، و $\mathbf{x} \cdot \mathbf{y} = 1\cdot 3 + 2\cdot 4 = 11$.
2. **محاسبهٔ $t$ بهینه در گام ۲:** قرار می‌دهیم $t = \frac{11}{25}$. آنگاه $t\mathbf{y} = \left(\frac{33}{25}, \frac{44}{25}\right)$ و بردار باقیمانده $\mathbf{x} - t\mathbf{y} = \left(-\frac{8}{25}, \frac{6}{25}\right)$ است. مربع نُرم آن برابر است با:
   $$
   |\mathbf{x} - t\mathbf{y}|^2 = \frac{64 + 36}{625} = \frac{4}{25} = 5 - \frac{121}{25} \ge 0.
   $$
   ضرب در $25$ می‌دهد $11^2 = 121 \le 5 \cdot 25 = 125$، پس $|\mathbf{x} \cdot \mathbf{y}| = 11 < 5\sqrt{5} \approx 11.18$.
3. **بررسی گام ۳ (نامساوی مثلثی):** داریم $\mathbf{x} + \mathbf{y} = (4, 6)$؛ پس $|\mathbf{x} + \mathbf{y}| = \sqrt{52} \approx 7.211 < \sqrt{5} + 5 \approx 7.236$.:sidenote[اختلاف باقی‌ماندهٔ $4/25$ دقیقاً از مربع مؤلفهٔ عمودی $\mathbf{x}$ نسبت به راستای $\mathbf{y}$ می‌آید.]

* **ماهیت برهان:** برهان مستقیم جبری (هر گام یک اتحاد یا نامساوی صریح و معتبر در $\mathbb{R}^k$ برای همهٔ $k \ge 1$ است).

:::tip[جمع‌بندی ۳۰ ثانیه‌ای]
کل قضیهٔ ۱.۳۷ بر یک ایده استوار است: بسط $|\mathbf{x} - t\mathbf{y}|^2 \ge 0$ در $t = (\mathbf{x}\cdot\mathbf{y})/|\mathbf{y}|^2$ نامساوی کوشی–شوارتز را ثابت می‌کند (یا در دو خط با کاوش ۳.۱.۶ سیلویا از شوارتز مختلط به دست می‌آید)، و کران‌دار کردن جملهٔ متقاطع $2(\mathbf{x}\cdot\mathbf{y})$ درون $|\mathbf{x}+\mathbf{y}|^2$ هر دو نامساوی مثلثی را نتیجه می‌دهد.
:::
