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
source_hash: "sha256:9814ceb01762"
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
authors:
  - human:arsalan-dalvand
created: '2026-12-03T22:47:29Z'
updated: '2026-12-03T22:47:29Z'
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
* **استراتژی اصلی:** بررسی مستقیم بخش‌های (الف) تا (پ)، برهان خودبسندهٔ نامنفی بودن عبارت درجهٔ دوم برای نامساوی کوشی–شوارتز حقیقی (ت)، و بسط دقیق رودین برای نامساوی‌های مثلثی (ث) و (ج) (قضیهٔ ۱.۳۷ رودین، ص ۱۶ تا ۱۷).
* **نقشهٔ سه‌خطی:** بررسی نامنفی بودن، معین بودن و همگنی از $\sum_{i=1}^k x_i^2$ $\leftarrow$ بسط $|\mathbf{x} - t\mathbf{y}|^2 \ge 0$ در $t = (\mathbf{x}\cdot\mathbf{y})/|\mathbf{y}|^2$ برای اثبات $|\mathbf{x}\cdot\mathbf{y}| \le |\mathbf{x}||\mathbf{y}|$ $\leftarrow$ بسط $|\mathbf{x}+\mathbf{y}|^2$ برای دستیابی به (ث) و جایگذاری تفاضل‌ها برای (ج).
* **انگیزه:** کمینه کردن مربع فاصلهٔ نامنفی $|\mathbf{x} - t\mathbf{y}|^2$ در امتداد خط تولیدشده توسط $\mathbf{y}$ بلافاصله کران کوشی–شوارتز را نتیجه می‌دهد.
:::

---

## ۱. برهان صوری تعاملی (قضیهٔ ۱.۳۷ رودین، ص ۱۶ تا ۱۷)

:::::proof[برهان خواص نرم اقلیدسی، نامساوی کوشی-شوارتز و نامساوی‌های مثلثی]

::::step[گام ۱: بررسی نامنفی بودن، معین بودن و مقیاس‌پذیری]{uses="H1,H2" cites="euclidean-space-inner-product-and-norm,ordered-field-and-order-props,theorem-existence-of-nth-roots"}
فرض کنید $\mathbf{x}, \mathbf{y}, \mathbf{z} \in \mathbb{R}^k$ ($H1$) و $\alpha \in \mathbb{R}$ ($H2$). بنا بر [[ordered-field-and-order-props|خواص میدان مرتب]]، برای هر $i$ داریم $x_i^2 \ge 0$؛ بنابراین $\sum_{i=1}^k x_i^2 \ge 0$ و ریشهٔ دوم نامنفی آن در $|\mathbf{x}| \ge 0$ صدق می‌کند که بخش (الف) را ثابت می‌کند.

مجموع اعداد حقیقی نامنفی برابر $0$ است اگر و تنها اگر هر جمله برابر $0$ باشد؛ پس $|\mathbf{x}| = 0 \iff \sum_{i=1}^k x_i^2 = 0 \iff x_i = 0$ برای هر $i \iff \mathbf{x} = \mathbf{0}$، که بخش (ب) را ثابت می‌کند. برای (پ)، بنا بر [[theorem-existence-of-nth-roots|قضیهٔ وجود و یکتایی ریشهٔ nام]] داریم:

$$
\begin{aligned}
|\alpha\mathbf{x}| &= \left(\sum_{i=1}^{k} (\alpha x_i)^2\right)^{1/2} \\
&= \left(\alpha^2 \sum_{i=1}^{k} x_i^2\right)^{1/2} = |\alpha||\mathbf{x}|.
\end{aligned}
$$
::::

::::step[گام ۲: اثبات نامساوی کوشی-شوارتز حقیقی]{uses="H1" cites="ordered-field-and-order-props"}
اگر $\mathbf{y} = \mathbf{0}$ باشد، هر دو طرف نامساوی (ت) برابر $0$ هستند و نامساوی $0 \le 0$ برقرار است. فرض می‌کنیم $\mathbf{y} \ne \mathbf{0}$، پس بنا بر بخش (ب) داریم $|\mathbf{y}|^2 > 0$. برای هر عدد حقیقی $t \in \mathbb{R}$، بخش (الف) و دوخطی بودن ضرب داخلی نتیجه می‌دهند:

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

با ضرب دو طرف در $|\mathbf{y}|^2 > 0$ نتیجه می‌شود $(\mathbf{x} \cdot \mathbf{y})^2 \le |\mathbf{x}|^2 |\mathbf{y}|^2$، و با گرفتن ریشهٔ دوم نامنفی به $|\mathbf{x} \cdot \mathbf{y}| \le |\mathbf{x}| |\mathbf{y}|$ می‌رسیم که بخش (ت) را ثابت می‌کند.

:::warrant[چرا این انتخاب برای t بهینه است؟]
عبارت $q(t) = |\mathbf{y}|^2 t^2 - 2(\mathbf{x}\cdot\mathbf{y})t + |\mathbf{x}|^2$ یک چندجمله‌ای درجهٔ دوم بر حسب $t$ با ضریب پیشروی مثبت $|\mathbf{y}|^2$ است. کمینهٔ آن در $t = (\mathbf{x}\cdot\mathbf{y})/|\mathbf{y}|^2$ رخ می‌دهد و شرط $q(t) \ge 0$ در این نقطه هم‌ارز با شرط مبین $4(\mathbf{x}\cdot\mathbf{y})^2 - 4|\mathbf{x}|^2|\mathbf{y}|^2 \le 0$ است.
:::
::::

::::step[گام ۳: استنتاج نامساوی مثلثی]{uses="H1"}
با استفاده از دوخطی بودن ضرب داخلی و بخش (ت) (به صورت $\mathbf{x} \cdot \mathbf{y} \le |\mathbf{x} \cdot \mathbf{y}| \le |\mathbf{x}| |\mathbf{y}|$)، عیناً به شیوهٔ رودین (ص ۱۷) محاسبه می‌کنیم:

$$
\begin{aligned}
|\mathbf{x} + \mathbf{y}|^2 &= (\mathbf{x} + \mathbf{y}) \cdot (\mathbf{x} + \mathbf{y}) \\
&= \mathbf{x} \cdot \mathbf{x} + 2\mathbf{x} \cdot \mathbf{y} + \mathbf{y} \cdot \mathbf{y} \\
&\le |\mathbf{x}|^2 + 2|\mathbf{x}| |\mathbf{y}| + |\mathbf{y}|^2 \\
&= (|\mathbf{x}| + |\mathbf{y}|)^2.
\end{aligned}
$$

چون هر دو عبارت $|\mathbf{x} + \mathbf{y}| \ge 0$ و $|\mathbf{x}| + |\mathbf{y}| \ge 0$ نامنفی‌اند، با گرفتن ریشهٔ دوم به $|\mathbf{x} + \mathbf{y}| \le |\mathbf{x}| + |\mathbf{y}|$ می‌رسیم که بخش (ث) را ثابت می‌کند.
::::

::::step[گام ۴: استنتاج نامساوی مثلثی متری]{uses="H1" proves="G"}
با جایگزین کردن $\mathbf{x} - \mathbf{y}$ به‌جای $\mathbf{x}$ و $\mathbf{y} - \mathbf{z}$ به‌جای $\mathbf{y}$ در بخش (ث)، و با توجه به اینکه $(\mathbf{x} - \mathbf{y}) + (\mathbf{y} - \mathbf{z}) = \mathbf{x} - \mathbf{z}$، به دست می‌آوریم:
$$
|\mathbf{x} - \mathbf{z}| \le |\mathbf{x} - \mathbf{y}| + |\mathbf{y} - \mathbf{z}|,
$$
که بخش (ج) را ثابت و هر شش حکم ($G$) را کامل می‌کند. $\blacksquare$
::::

::::step[گام انحرافی: حذف جمله متقاطع ضرب داخلی هنگام به توان دو رساندن]{distractor reason="اتحاد فیثاغورس تنها زمانی برقرار است که x و y متعامد باشند؛ در حالت کلی بسط مربع نرم شامل جمله متقاطع 2(x . y) است که باید با نامساوی کوشی-شوارتز کران‌دار شود."}
مستقیماً بدون استفاده از نامساوی کوشی–شوارتز بنویسید $|\mathbf{x} + \mathbf{y}|^2 = |\mathbf{x}|^2 + |\mathbf{y}|^2 \le (|\mathbf{x}| + |\mathbf{y}|)^2$.
::::

:::::

---

* **ماهیت برهان:** برهان مستقیم جبری (هر گام یک اتحاد یا نامساوی صریح و معتبر در $\mathbb{R}^k$ برای همهٔ $k \ge 1$ است).
