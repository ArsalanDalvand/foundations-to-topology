---
uid: MK-Z3MJMR
kind: concept
subtype: structure
slug: complex-field-and-modulus
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:9fd242b4bbe9"
translators:
  - "process:ai-translator/2.0"
title_fa: ۱.۲۴–۱.۳۴ — میدان اعداد مختلط، مزدوج مختلط و قدر مطلق
title_en: 1.24–1.34 — The Complex Field, Conjugate, and Modulus
aliases:
  - اعداد مختلط
  - میدان مختلط
  - بخش ۱.۲۴ تا ۱.۳۴ رودین
slogan_fa: ساخت میدان اعداد مختلط از زوج‌های مرتب حقیقی، جایگذاری زیرمیدان حقیقی، مزدوج مختلط و خواص قدر مطلق
slogan_en: Constructing the complex field from ordered pairs of real numbers, subfield embedding of R, complex conjugation, and properties of the modulus
msc_primary: '30A99'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: understand
bloom_knowledge: conceptual
dok: 3
verification_tier: L0_schema
sources:
  - rudin-pma-3e#Sec1.24-1.34:p12-15
authors:
  - human:arsalan-dalvand
created: '2026-12-04T15:10:00Z'
updated: '2026-12-04T15:10:00Z'
rel_requires:
  - field-axioms-and-arithmetic-props
  - ordered-field-and-order-props
  - real-field-existence-theorem
  - theorem-existence-of-nth-roots
tags:
  - اعداد_مختلط
  - مزدوج_مختلط
  - قدر_مطلق
  - نامساوی_مثلثی
  - اصول_موضوع_میدان
  - رودین
---

:::abstract[انگیزه و تصویر ذهنی]
رودین در بخش‌های ۱.۲۴ تا ۱.۲۹ به‌جای توسل تحکمی به «جذر مرموزِ $-1$»، میدان اعداد مختلط $\mathbb{C}$ را به‌صورت جبری از **زوج‌های مرتب** $(a, b)$ اعداد حقیقی می‌سازد. یکی‌انگاری $(a, 0)$ با $a \in \mathbb{R}$ میدان $\mathbb{R}$ را به‌عنوان زیرمیدان در $\mathbb{C}$ می‌نشاند و $i = (0, 1)$ در $i^2 = -1$ صدق می‌کند. آنگاه مزدوج مختلط و قدر مطلق اقلیدسی $|z| = (z\overline{z})^{1/2}$ هندسهٔ متری و ضرب داخلی را در $\mathbb{C}$ فراهم می‌سازند.
:::

---

## ۱. ساخت میدان اعداد مختلط (رودین ۱.۲۴–۱.۲۹)

:::definition[اعداد مختلط و عملیات آن‌ها (رودین ۱.۲۴)]{#def-complex}
یک :cloze[عدد مختلط]{hint="زوج مرتب اعداد حقیقی با جمع مؤلفه‌به‌مؤلفه و ضرب پیچیده"} یک **زوج مرتب** $(a, b)$ از اعداد حقیقی است؛ منظور از «مرتب» آن است که هرگاه $a \neq b$ باشد، $(a, b)$ و $(b, a)$ متمایزند. برای $x = (a, b)$ و $y = (c, d)$، می‌نویسیم $x = y$ اگر و تنها اگر $a = c$ و $b = d$. **جمع** و **ضرب** را چنین تعریف می‌کنیم:
$$
x + y = (a + c, b + d), \qquad xy = (ac - bd, ad + bc).
$$
:::

:::theorem[ساختار میدانی C (رودین ۱.۲۵)]{#thm-1-25}
تعریف‌های جمع و ضرب در تعریف ۱.۲۴ مجموعهٔ $\mathbb{C}$ شامل همهٔ اعداد مختلط را به یک میدان ([[field-axioms-and-arithmetic-props|اصول موضوع میدان]]) تبدیل می‌کنند، به‌طوری که $(0, 0)$ در نقش $0$ و $(1, 0)$ در نقش $1$ قرار دارند.
:::

:::proof[بررسی اصول موضوع میدان (رودین ۱.۲۵)]{foldable}
فرض کنید $x = (a, b)$، $y = (c, d)$ و $z = (e, f)$ عضوهای دلخواهی از $\mathbb{C}$ با $a, b, c, d, e, f \in \mathbb{R}$ باشند. تک‌تک اصول موضوع تعریف ۱.۱۲ را با استفاده از ساختار میدانی $\mathbb{R}$ بررسی می‌کنیم:

* **(A1) بسته بودن جمع:** چون $a + c, b + d \in \mathbb{R}$، داریم $x + y = (a + c, b + d) \in \mathbb{C}$.
* **(A2) جابه‌جایی جمع:** $x + y = (a + c, b + d) = (c + a, d + b) = y + x$.
* **(A3) شرکت‌پذیری جمع:** $(x + y) + z = (a + c, b + d) + (e, f) = (a + c + e, b + d + f) = (a, b) + (c + e, d + f) = x + (y + z)$.
* **(A4) عضو همانی جمع:** $x + (0, 0) = (a + 0, b + 0) = (a, b) = x$ و بنا بر (A2) داریم $(0, 0) + x = x$.
* **(A5) قرینهٔ جمعی:** قرار دهید $-x = (-a, -b) \in \mathbb{C}$. آنگاه $x + (-x) = (a - a, b - b) = (0, 0)$.
* **(M1) بسته بودن ضرب:** چون $ac - bd, ad + bc \in \mathbb{R}$، داریم $xy = (ac - bd, ad + bc) \in \mathbb{C}$.
* **(M2) جابه‌جایی ضرب:** $xy = (ac - bd, ad + bc) = (ca - db, da + cb) = yx$.
* **(M3) شرکت‌پذیری ضرب:** بسط مستقیم نتیجه می‌دهد:
  $$
  \begin{aligned}
  (xy)z &= (ac - bd, ad + bc)(e, f) \\
  &= (ace - bde - adf - bcf, acf - bdf + ade + bce) \\
  &= (a(ce - df) - b(cf + de), a(cf + de) + b(ce - df)) \\
  &= (a, b)(ce - df, cf + de) = x(yz).
  \end{aligned}
  $$
* **(M4) عضو همانی ضرب:** چون در $\mathbb{R}$ داریم $1 \neq 0$، پس $(1, 0) \neq (0, 0)$، و $(1, 0)(a, b) = (1 \cdot a - 0 \cdot b, 1 \cdot b + 0 \cdot a) = (a, b) = x$.
* **(M5) وارون ضربی:** اگر $x \neq (0, 0)$ باشد، دست‌کم یکی از دو عدد حقیقی $a, b$ مخالف $0$ است. بنا بر گزارهٔ ۱.۱۸(ت) در [[ordered-field-and-order-props|خواص میدان مرتب]]، داریم $a^2 + b^2 > 0$، پس می‌توانیم تعریف کنیم:
  $$
  x^{-1} = \left(\frac{a}{a^2 + b^2}, \frac{-b}{a^2 + b^2}\right) \in \mathbb{C}.
  $$
  با ضرب کردن به دست می‌آوریم:
  $$
  x \cdot x^{-1} = \left(\frac{a^2 + b^2}{a^2 + b^2}, \frac{-ab + ba}{a^2 + b^2}\right) = (1, 0).
  $$
* **(D) توزیع‌پذیری:** بسط دو طرف نشان می‌دهد:
  $$
  \begin{aligned}
  x(y + z) &= (a, b)(c + e, d + f) \\
  &= (ac + ae - bd - bf, ad + af + bc + be) \\
  &= (ac - bd, ad + bc) + (ae - bf, af + be) = xy + xz. \quad \blacksquare
  \end{aligned}
  $$
:::

:::theorem[نشاندن زیرمیدان R در C (رودین ۱.۲۶)]{#thm-1-26}
برای هر دو عدد حقیقی $a$ و $b$ داریم:
$$
(a, 0) + (b, 0) = (a + b, 0), \qquad (a, 0)(b, 0) = (ab, 0).
$$
:::

از آنجا که $(a, 0) + (b, 0) = (a + b, 0)$ و $(a, 0)(b, 0) = (ab, 0)$ مستقیماً از تعریف ۱.۲۴ (با بخش‌های موهومی $0 + 0 = 0$ و $a \cdot 0 + 0 \cdot b = 0$) به دست می‌آیند، اعداد مختلط به صورت $(a, 0)$ دقیقاً دارای همان خواص حسابی اعداد حقیقی $a$ هستند. یکی‌انگاری $(a, 0)$ با $a$ میدان $\mathbb{R}$ را به‌عنوان یک **زیرمیدان** در $\mathbb{C}$ می‌نشاند.

:::definition[واحد موهومی i (رودین ۱.۲۷)]{#def-i}
تعریف می‌کنیم $i = (0, 1) \in \mathbb{C}$.
:::

:::theorem[مربع i و صورت استاندارد a + bi (رودین ۱.۲۸–۱.۲۹)]{#thm-1-28-29}
1. **(رودین ۱.۲۸):** $i^2 = -1$.
2. **(رودین ۱.۲۹):** اگر $a$ و $b$ حقیقی باشند، آنگاه $(a, b) = a + bi$.
:::

:::proof[برهان قضیه‌های ۱.۲۸ و ۱.۲۹]{foldable}
برای ۱.۲۸، تعریف ۱.۲۴ می‌دهد $i^2 = (0, 1)(0, 1) = (0 \cdot 0 - 1 \cdot 1, 0 \cdot 1 + 1 \cdot 0) = (-1, 0) = -1$ تحت یکی‌انگاری $(-1, 0) \leftrightarrow -1$.

برای ۱.۲۹، با استفاده از یکی‌انگاری $a \leftrightarrow (a, 0)$ و $b \leftrightarrow (b, 0)$ همراه با $i = (0, 1)$ داریم:
$$
a + bi = (a, 0) + (b, 0)(0, 1) = (a, 0) + (0, b) = (a, b). \quad \blacksquare
$$
:::

---

## ۲. مزدوج مختلط و قدر مطلق (رودین ۱.۳۰–۱.۳۴)

:::definition[مزدوج مختلط، بخش حقیقی و بخش موهومی (رودین ۱.۳۰)]{#def-conjugate}
اگر $a, b \in \mathbb{R}$ و $z = a + bi$ باشد، عدد مختلط
$$
\overline{z} = a - bi
$$
**مزدوج مختلط** (conjugate) عدد $z$ نامیده می‌شود. عددهای حقیقی $a$ و $b$ به ترتیب **بخش حقیقی** (real part) و **بخش موهومی** (imaginary part) عدد $z$ نام دارند و با نمادهای زیر نوشته می‌شوند:
$$
a = \operatorname{Re}(z), \qquad b = \operatorname{Im}(z).
$$
:::

:::theorem[خواص مزدوج‌گیری (رودین ۱.۳۱)]{#thm-1-31}
اگر $z$ و $w$ دو عدد مختلط باشند، آنگاه:
* **(الف)** $\overline{z + w} = \overline{z} + \overline{w}$؛
* **(ب)** $\overline{zw} = \overline{z} \cdot \overline{w}$؛
* **(پ)** $z + \overline{z} = 2\operatorname{Re}(z)$ و $z - \overline{z} = 2i\operatorname{Im}(z)$؛
* **(ت)** $z\overline{z}$ عددی حقیقی و مثبت است (مگر آنکه $z = 0$ باشد که در این صورت $0\overline{0} = 0$).
:::

:::proof[برهان قضیهٔ ۱.۳۱ رودین]{foldable}
بنویسید $z = a + bi$ و $w = c + di$ با $a, b, c, d \in \mathbb{R}$.

* **(الف)** $\overline{z + w} = \overline{(a + c) + (b + d)i} = (a + c) - (b + d)i = (a - bi) + (c - di) = \overline{z} + \overline{w}$.
* **(ب)** $\overline{zw} = \overline{(ac - bd) + (ad + bc)i} = (ac - bd) - (ad + bc)i$، حال آنکه $\overline{z} \cdot \overline{w} = (a - bi)(c - di) = (ac - bd) - (ad + bc)i$.
* **(پ)** $z + \overline{z} = (a + bi) + (a - bi) = 2a = 2\operatorname{Re}(z)$ و $z - \overline{z} = (a + bi) - (a - bi) = 2bi = 2i\operatorname{Im}(z)$.
* **(ت)** $z\overline{z} = (a + bi)(a - bi) = a^2 + b^2 \in \mathbb{R}$. بنا بر گزارهٔ ۱.۱۸(ت) در [[ordered-field-and-order-props|خواص میدان مرتب]]، هرگاه $a \neq 0$ یا $b \neq 0$ (یعنی $z \neq 0$) باشد، داریم $a^2 + b^2 > 0$، و همچنین $0\overline{0} = 0$. $\blacksquare$
:::

:::definition[قدر مطلق / اندازه (رودین ۱.۳۲)]{#def-modulus}
اگر $z$ یک عدد مختلط باشد، **قدر مطلق** (absolute value یا **اندازه**) آن، یعنی $|z|$، ریشهٔ دوم نامنفی عدد $z\overline{z}$ است؛ یعنی
$$
|z| = (z\overline{z})^{1/2}.
$$
وجود و یکتایی $|z|$ از [[theorem-existence-of-nth-roots|قضیهٔ وجود و یکتایی ریشهٔ nام]] (با قرارداد $0^{1/2} = 0$) و قضیهٔ ۱.۳۱(ت) نتیجه می‌شود. هنگامی که $x$ حقیقی باشد، $\overline{x} = x$ است؛ پس $|x| = \sqrt{x^2}$ با قدر مطلق حقیقی منطبق می‌شود ($|x| = x$ اگر $x \ge 0$ و $|x| = -x$ اگر $x < 0$).
:::

:::theorem[خواص قدر مطلق مختلط (رودین ۱.۳۳)]{#thm-1-33}
فرض کنید $z$ و $w$ دو عدد مختلط باشند. آنگاه:
* **(الف)** $|z| > 0$ مگر آنکه $z = 0$ باشد، و $|0| = 0$؛
* **(ب)** $|\overline{z}| = |z|$؛
* **(پ)** $|zw| = |z||w|$؛
* **(ت)** $|\operatorname{Re} z| \le |z|$ (و به همان ترتیب $|\operatorname{Im} z| \le |z|$)؛
* **(ث)** $|z + w| \le |z| + |w|$ *(نامساوی مثلثی مختلط)*.
:::

:::proof[برهان قضیهٔ ۱.۳۳ رودین]{foldable}
قرار دهید $z = a + bi$ و $w = c + di$ با $a, b, c, d \in \mathbb{R}$.

* **(الف)** بنا بر قضیهٔ ۱.۳۱(ت)، اگر $z \neq 0$ باشد داریم $z\overline{z} > 0$، و $0\overline{0} = 0$؛ با گرفتن ریشهٔ دوم نامنفی نتیجه می‌شود $|z| > 0$ برای $z \neq 0$ و $|0| = 0$.
* **(ب)** $|\overline{z}|^2 = \overline{z}\,\overline{\overline{z}} = \overline{z}z = z\overline{z} = |z|^2$؛ چون هر دو مقدار $|\overline{z}|$ و $|z|$ نامنفی‌اند، یکتایی در [[theorem-existence-of-nth-roots|قضیهٔ ریشهٔ nام]] نتیجه می‌دهد $|\overline{z}| = |z|$.
* **(پ)** با بسط عبارت داریم:
  $$
  |zw|^2 = (ac - bd)^2 + (ad + bc)^2 = (a^2 + b^2)(c^2 + d^2) = |z|^2 |w|^2 = (|z||w|)^2.
  $$
  چون $|zw| \ge 0$ و $|z||w| \ge 0$ هستند، یکتایی ریشهٔ دوم نامنفی می‌دهد $|zw| = |z||w|$.
* **(ت)** چون $b^2 \ge 0$ است، داریم $a^2 \le a^2 + b^2$. با گرفتن ریشهٔ دوم نامنفی نتیجه می‌شود $|\operatorname{Re} z| = |a| = \sqrt{a^2} \le \sqrt{a^2 + b^2} = |z|$ (و به‌طور مشابه $b^2 \le a^2 + b^2$ می‌دهد $|\operatorname{Im} z| \le |z|$).
* **(ث)** چون بنا بر قضیهٔ ۱.۳۱(ب) داریم $\overline{z\overline{w}} = \overline{z}w$، قضیهٔ ۱.۳۱(پ) نتیجه می‌دهد $z\overline{w} + \overline{z}w = 2\operatorname{Re}(z\overline{w})$. پس بنا بر قضیهٔ ۱.۳۱(الف)، بخش‌های (ب) تا (ت) و تساوی $|z\overline{w}| = |z||\overline{w}| = |z||w|$ داریم:
  $$
  \begin{aligned}
  |z + w|^2 &= (z + w)\overline{(z + w)} = (z + w)(\overline{z} + \overline{w}) \\
  &= z\overline{z} + z\overline{w} + \overline{z}w + w\overline{w} \\
  &= |z|^2 + 2\operatorname{Re}(z\overline{w}) + |w|^2 \\
  &\le |z|^2 + 2|z\overline{w}| + |w|^2 \\
  &= |z|^2 + 2|z||w| + |w|^2 = (|z| + |w|)^2.
  \end{aligned}
  $$
  چون $|z + w| \ge 0$ و $|z| + |w| \ge 0$ هستند، با گرفتن ریشهٔ دوم نامنفی به $|z + w| \le |z| + |w|$ می‌رسیم. $\blacksquare$
:::

:::note[نمادگذاری مجموع (رودین ۱.۳۴)]
اگر $x_1, \dots, x_n$ اعداد مختلط باشند، می‌نویسیم:
$$
x_1 + x_2 + \dots + x_n = \sum_{j=1}^{n} x_j.
$$
:::

---

## ۳. آزمون سریع تشخیص، مانع ترتیب‌پذیری و مثال‌ها

1. **نبود ترتیب سازگار روی $\mathbb{C}$:** آیا می‌توان $\mathbb{C}$ را به یک میدان مرتب ([[ordered-field-and-order-props|میدان مرتب]]) تبدیل کرد؟ خیر؛ در هر میدان مرتب $1 > 0$ است و مربع هر عضو ناصفر مثبت است، در حالی که $i \neq 0$ در $i^2 = -1 < 0$ صدق می‌کند.
2. **بخش موهومی حقیقی است:** برای $z = a + bi$، داریم $\operatorname{Im}(z) = b \in \mathbb{R}$، نه $bi$.
3. **مربع حقیقی در برابر مربع مختلط:** برای $x$ حقیقی، $x^2 = |x|^2 \ge 0$ است؛ ولی برای $z$ مختلط کلی، $z^2$ می‌تواند منفی یا غیرحقیقی باشد، حال آنکه $|z|^2 = z\overline{z}$ همواره عددی حقیقی و نامنفی است.

| کمیت | فرمول بر حسب $(a, b)$ یا $a + bi$ | مثال ($z = 3 - 4i$) |
| :--- | :--- | :--- |
| مزدوج مختلط $\overline{z}$ | $a - bi$ | $3 + 4i$ |
| بخش‌های حقیقی و موهومی | $\operatorname{Re}(z) = a$، $\operatorname{Im}(z) = b$ | $\operatorname{Re}(z) = 3$، $\operatorname{Im}(z) = -4$ |
| قدر مطلق $\lvert z \rvert$ | $(a^2 + b^2)^{1/2}$ | $\sqrt{9 + 16} = 5$ |
| وارون ضربی $z^{-1}$ ($z \neq 0$) | $\overline{z} / \lvert z \rvert^2$ | $\frac{3}{25} + \frac{4}{25}i$ |

:::question[چالش ساخت مثال توسط یادگیرنده]
دو عدد مختلط ناصفر $z$ و $w$ بیابید که در $|z + w| = |z| + |w|$ صدق کنند، و دو عدد مختلط ناصفر $z'$ و $w'$ بیابید که $|z' + w'| < |z'| + |w'|$ باشد؛ سپس گام دقیقی از برهان قضیهٔ ۱.۳۳(ث) را که در آن تساوی رخ می‌دهد یا می‌شکند بررسی کنید.
:::
