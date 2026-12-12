---
uid: MK-NR6K1E
kind: problem
subtype: university_proof
slug: rudin-ch1-ex-13
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:bdc8162ae44f"
translators:
  - "process:ai-translator/2.0"
title_fa: «تمرین ۱.۱۳ رودین — نامساوی مثلثی معکوس برای اعداد مختلط»
title_en: "Rudin Ex. 1.13 — Reverse Triangle Inequality in C"
slogan_fa: اثبات ||x| - |y|| <= |x - y| با کاربرد متقارن نامساوی مثلثی و نتیجه‌گیری پیوستگی لیپشیتسی قدر مطلق
slogan_en: Proving ||x| - |y|| <= |x - y| by applying the triangle inequality symmetrically to x = (x - y) + y and y = (y - x) + x.
msc_primary: '26A03'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: analyze
bloom_knowledge: procedural
dok: 2
sources:
  - rudin-pma-3e#Ch1.Ex13:p23
authors:
  - human:arsalan-dalvand
created: '2026-12-04T12:00:00Z'
updated: '2026-12-04T12:00:00Z'
rel_requires:
  - complex-field-and-modulus
rel_applies_theorem:
  - complex-field-and-modulus
tags:
  - اعداد_مختلط
  - نامساوی_مثلثی_معکوس
  - قدر_مطلق
  - رودین
---

:::question[تمرین ۱.۱۳ — نامساوی مثلثی معکوس]{#problem}
اگر :hyp[$x, y$ دو عدد مختلط باشند]{#H1}، ثابت کنید:
$$
\bigl|\lvert x\rvert - \lvert y\rvert\bigr| \le \lvert x - y\rvert.
$$
:::

:::hint[راهنمایی ۱: صورت‌بندی و چیدمان]{#tier-1 tier=1 foldable}
عدد $x$ را به شکل $(x - y) + y$ بنویسید و نامساوی مثلثی (قضیهٔ ۱.۳۳(ث) رودین در [[complex-field-and-modulus|میدان مختلط و قدر مطلق]]) را به کار برید. این کار چه کران بالایی برای $|x| - |y|$ می‌دهد؟
:::

:::hint[راهنمایی ۲: ایدهٔ کلیدی و ابزارها]{#tier-2 tier=2 foldable}
برای کران‌دار کردن $\bigl||x| - |y|\bigr|$ هم به $|x| - |y| \le |x - y|$ نیاز دارید و هم به $-(|x| - |y|) = |y| - |x| \le |x - y|$. نامساوی دوم را با جابه‌جایی نقش $x$ و $y$ و توجه به $|y - x| = |x - y|$ به دست آورید.
:::

:::hint[راهنمایی ۳: اسکلت برهان]{#tier-3 tier=3 foldable}
1. از $x = (x - y) + y$ و قضیهٔ ۱.۳۳(ث) نتیجه بگیرید $|x| - |y| \le |x - y|$.
2. از $y = (y - x) + x$، قضیهٔ ۱.۳۳(ث) و تساوی $|y - x| = |-1|\cdot|x - y| = |x - y|$ (قضیهٔ ۱.۳۳(پ)) نتیجه بگیرید $|y| - |x| \le |x - y|$.
3. دو کران را با تعریف قدر مطلق حقیقی برای $t = |x| - |y|$ ترکیب کنید.
:::

::::::solution[راه‌حل کامل و استوار]{#solution foldable}

:::tip[جرقهٔ کلیدی]
نوشتن $x = (x - y) + y$ کران بالایی برای $|x| - |y|$ می‌سازد، و جابه‌جایی نقش $x$ و $y$ همین کران $|x - y|$ را برای $|y| - |x|$ نیز به دست می‌دهد.
:::

:::::proof[برهان با کاربرد متقارن نامساوی مثلثی]

::::step[گام ۱: کران بالا برای |x| - |y|]{uses="H1" cites="complex-field-and-modulus,ordered-field-and-order-props"}
می‌نویسیم $x = (x - y) + y$. نامساوی مثلثی (قضیهٔ ۱.۳۳(ث) رودین در [[complex-field-and-modulus|میدان مختلط و قدر مطلق]]) را برای $x - y$ و $y$ به کار می‌بریم:
$$
|x| = |(x - y) + y| \le |x - y| + |y|.
$$
افزودن $-|y|$ به دو طرف (تعریف ۱.۱۷(i) در [[ordered-field-and-order-props|میدان مرتب و خواص آن]]) نتیجه می‌دهد:
$$
|x| - |y| \le |x - y|.
$$
::::

::::step[گام ۲: کران بالا برای |y| - |x| با تقارن]{uses="H1" cites="complex-field-and-modulus,ordered-field-and-order-props"}
نخست توجه کنید که $y - x = (-1)(x - y)$ (بنا بر گزارهٔ ۱.۱۶(پ) در [[field-axioms-and-arithmetic-props|اصول موضوع میدان]]) و $|-1| = 1$ (تعریف ۱.۳۲)؛ بنابراین قضیهٔ ۱.۳۳(پ) در [[complex-field-and-modulus|میدان مختلط و قدر مطلق]] می‌دهد:
$$
|y - x| = |(-1)(x - y)| = |-1| \cdot |x - y| = |x - y|.
$$
حال می‌نویسیم $y = (y - x) + x$ و بار دیگر قضیهٔ ۱.۳۳(ث) را اعمال می‌کنیم:
$$
|y| = |(y - x) + x| \le |y - x| + |x| = |x - y| + |x|.
$$
با کم کردن $|x|$ از دو طرف به دست می‌آوریم:
$$
-(|x| - |y|) = |y| - |x| \le |x - y|.
$$
::::

::::step[گام ۳: ترکیب دو کران در قدر مطلق بیرونی]{uses="H1" cites="complex-field-and-modulus"}
قرار دهید $t = |x| - |y| \in \mathbb{R}$. بنا بر تعریف ۱.۳۲ در [[complex-field-and-modulus|میدان مختلط و قدر مطلق]]، اگر $t \ge 0$ باشد $|t| = t$ و اگر $t < 0$ باشد $|t| = -t$ است.
* اگر $|x| - |y| \ge 0$ باشد، بنا بر گام ۱ داریم $\bigl||x| - |y|\bigr| = |x| - |y| \le |x - y|$.
* اگر $|x| - |y| < 0$ باشد، بنا بر گام ۲ داریم $\bigl||x| - |y|\bigr| = |y| - |x| \le |x - y|$.

در هر دو حالت،
$$
\bigl|\lvert x\rvert - \lvert y\rvert\bigr| \le \lvert x - y\rvert. \quad \blacksquare
$$
::::

:::::

::::::

:::pitfall[خطاهای رایج و حالت‌های مرزی]
1. **اثبات تنها یک جهت:** نشان دادن $|x| - |y| \le |x - y|$ به‌تنهایی کافی نیست زیرا $|x| - |y|$ می‌تواند منفی باشد (مثلاً برای $x = 0, y = 1$ داریم $|x| - |y| = -1$ در حالی که $\bigl||x| - |y|\bigr| = 1$ است). برقراری هم‌زمان $t \le |x - y|$ و $-t \le |x - y|$ ضروری است.
2. **نادیده گرفتن توجیه $|y - x| = |x - y|$:** هرچند این تساوی آشناست، توجیه دقیق آن در فصل ۱ رودین از $y - x = (-1)(x - y)$ و $|zw| = |z||w|$ (قضیهٔ ۱.۳۳(پ)) به دست می‌آید.
3. **خلط با صورت $|x + y| \ge |x| - |y|$:** جایگزین کردن $y$ با $-y$ در گام ۱ نامساوی $|x + y| \ge |x| - |y|$ (و به‌طور متقارن $|x + y| \ge \bigl||x| - |y|\bigr|$) را می‌دهد که صورت جمعی نامساوی مثلثی معکوس است.
:::

:::remark[نگرش کلان و پیوندها]
نامساوی مثلثی معکوس در هر فضای متری $(X, d)$ به شکل $|d(x, z) - d(y, z)| \le d(x, y)$ برقرار است (که با انتخاب $z = 0$ و $d(x, y) = |x - y|$ در $\mathbb{C}$ حاصل می‌شود).

در آنالیز، این نامساوی نشان می‌دهد که نگاشت قدر مطلق $z \mapsto |z|$ روی $\mathbb{C}$ و $\mathbb{R}^k$ تابعی $1$-لیپشیتس و در نتیجه پیوستهٔ یکنواخت است؛ همچنین ابزار استاندارد برای استنتاج $|z_n| \to |z|$ از $z_n \to z$ به شمار می‌رود.
:::
