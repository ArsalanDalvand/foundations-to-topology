---
uid: MK-47X4SF
kind: proof
subtype: rigorous
slug: proof-existence-of-nth-roots
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:168cef69cc3c"
translators:
  - "process:ai-translator/2.0"
title_fa: ۱.۲۱ — برهان قضیهٔ وجود ریشهٔ nام
title_en: 1.21 — Proof of Existence of Positive nth Roots
aliases:
  - برهان وجود ریشه nام
  - برهان قضیه ۱.۲۱ رودین
slogan_fa: ساخت ریشه با سوپریمم مجموعهٔ کران‌دار و رد نامساوی‌های اکید با اتحاد تفاضل توان‌ها
slogan_en: Constructing the root via supremum and ruling out strict inequalities with the binomial difference bound
msc_primary: '26A03'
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
  - contradiction
sources:
  - rudin-pma-3e#Sec1.21:p10-11
authors:
  - human:arsalan-dalvand
created: '2026-12-03T22:47:29Z'
updated: '2026-12-03T22:47:29Z'
rel_proves:
  - theorem-existence-of-nth-roots
rel_requires:
  - theorem-existence-of-nth-roots
tags:
  - ریشه_nام
  - خاصیت_کوچک‌ترین_کران_بالا
  - برهان_خلف
  - سوپریمم
  - رودین
---

:::abstract[نقشهٔ راه برهان و انگیزه]
* **استراتژی اصلی:** ساخت مستقیم نامزد ریشه $y = \sup E$ از طریق [[real-field-existence-theorem|قضیهٔ وجود میدان اعداد حقیقی]] و سپس استفاده از [[strategy-reexpressing-negations-and-contradiction|برهان خلف]] برای رد کردن هر دو حالت $y^n < x$ و $y^n > x$ (قضیهٔ ۱.۲۱ رودین، ص ۱۰ تا ۱۱).
* **نقشهٔ سه‌خطی:** اثبات یکتایی از یکنوایی اکید $t \mapsto t^n$ $\leftarrow$ تعریف $E = \{t > 0 \mid t^n < x\}$ و نمایش وجود $y = \sup E$ $\leftarrow$ استفاده از کران جبری $b^n - a^n < (b - a) n b^{n-1}$ برای افزایش اندک $y$ در حالت $y^n < x$ یا کاهش اندک آن در حالت $y^n > x$.
* **انگیزه:** یک اختلال کوچک $y \pm \delta$ مقدار $y^n$ را حداکثر به اندازهٔ ضریبی خطی از $\delta$ تغییر می‌دهد و فضای کافی برای تناقض با خواص تعریفی $\sup E$ فراهم می‌آورد.
:::

---

## ۱. برهان صوری تعاملی (قضیهٔ ۱.۲۱ رودین، ص ۱۰ تا ۱۱)

:::::proof[برهان با سوپریمم برای وجود و یکتایی ریشه‌های nام مثبت]

::::step[گام ۱: اثبات یکتایی ریشه مثبت]{uses="H1,H2" cites="ordered-field-and-order-props"}
فرض کنید $x > 0$ ($H1$) و $n \in \mathbb{N}$ ($H2$). اگر $0 < y_1 < y_2$ باشد، ضرب مکرر نامساوی‌های مثبت ([[ordered-field-and-order-props|خواص میدان مرتب]]) نتیجه می‌دهد $y_1^n < y_2^n$. بنابراین حداکثر یک عدد حقیقی مثبت $y$ می‌تواند در $y^n = x$ صدق کند.
::::

::::step[گام ۲: تعریف مجموعه پایینی E و به دست آوردن سوپریمم آن]{uses="H1,H2" cites="real-field-existence-theorem,ordered-field-and-order-props"}
مجموعهٔ $E$ را شامل همهٔ اعداد حقیقی مثبت $t$ قرار دهید که $t^n < x$:

$$
E = \{\, t \in \mathbb{R} \mid t > 0,\ t^n < x \,\}.
$$

اگر $t = x/(1 + x)$ باشد، آنگاه $0 < t < 1$ است؛ پس $t^n \le t < x$ (تصحیح دقیق برگمن برای حالت $n = 1$)؛ بنابراین $t \in E$ و $E$ ناتهی است. اگر $t > 1 + x$ باشد، آنگاه $t > 1$ است؛ پس $t^n \ge t > x$ و $t \notin E$؛ بنابراین $1 + x$ کران بالای $E$ است.

بنا بر [[real-field-existence-theorem|قضیهٔ وجود میدان اعداد حقیقی]]، مجموعهٔ $E$ دارای کوچک‌ترین کران بالای $y = \sup E$ در $\mathbb{R}$ است. از آنجا که $x/(1 + x) \in E$، داریم $y \ge x/(1 + x) > 0$.
::::

::::step[گام ۳: برقراری کران تفاضل توان‌ها]{uses="H2" cites="ordered-field-and-order-props"}
برای هر دو عدد حقیقی $0 < a < b$، تجزیهٔ تلسکوپی

$$
b^n - a^n = (b - a)\bigl(b^{n-1} + b^{n-2}a + \cdots + a^{n-1}\bigr)
$$

شامل $n$ جملهٔ مثبت است که هر یک حداکثر برابر $b^{n-1}$ است (و برای $n \ge 2$ از جملهٔ دوم به بعد اکیداً کمتر از $b^{n-1}$ است). این نتیجه می‌دهد:

$$
b^n - a^n < (b - a) n b^{n-1} \quad (n \ge 2),
$$

و هنگامی که $n = 1$ باشد، تساوی $b^1 - a^1 = (b - a) \cdot 1 \cdot b^0$ برقرار است.

:::warrant[حالت n برابر ۱ چگونه بررسی می‌شود؟]
هنگامی که $n = 1$ باشد، قضیه بلافاصله با $y = x$ برقرار است (و در واقع $E = (0, x)$ دارای $\sup E = x$ است). برای $n \ge 2$، نامساوی اکید $b^n - a^n < (b - a) n b^{n-1}$ برای هر $0 < a < b$ برقرار است.
:::
::::

::::step[گام ۴: رد کردن نامساوی اکید پایینی]{uses="H1,H2" cites="archimedean-property-and-density-of-q,strategy-reexpressing-negations-and-contradiction"}
به برهان خلف فرض می‌کنیم $y^n < x$. بنا بر [[archimedean-property-and-density-of-q|خاصیت ارشمیدسی]]، می‌توانیم $h \in \mathbb{R}$ را به‌گونه‌ای برگزینیم که $0 < h < 1$ و

$$
h < \frac{x - y^n}{n(y + 1)^{n-1}}.
$$

قرار می‌دهیم $a = y$ و $b = y + h$. به کار بردن گام ۳ نتیجه می‌دهد:

$$
(y + h)^n - y^n \le h n (y + h)^{n-1} \le h n (y + 1)^{n-1} < x - y^n,
$$

که در آن دو نامساوی نخست هرگاه $n \ge 2$ باشد اکیدند. بنابراین $(y + h)^n < x$، پس $y + h \in E$. چون $y + h > y$، این با کران بالا بودن $y$ برای $E$ در تناقض است.
::::

::::step[گام ۵: رد کردن نامساوی اکید بالایی و نتیجه‌گیری]{uses="H1,H2" proves="G"}
به برهان خلف فرض می‌کنیم $y^n > x$ و قرار می‌دهیم:

$$
k = \frac{y^n - x}{n y^{n-1}}.
$$

آنگاه $k > 0$، و چون $y^n - x < y^n \le n y^n$، داریم $0 < k < y$. برای هر $t \ge y - k$ (در حالت $n \ge 2$)، گام ۳ با $a = y - k$ و $b = y$ نتیجه می‌دهد:

$$
y^n - t^n \le y^n - (y - k)^n < k n y^{n-1} = y^n - x,
$$

پس $t^n > x$ و $t \notin E$ (در حالی که برای $n = 1$، داریم $y - k = x$ که فوراً $t \ge x$ و در نتیجه $t \notin E$ را ایجاب می‌کند).

بنابراین $y - k$ کران بالای $E$ با شرط $y - k < y$ است که با $y = \sup E$ در تناقض است. بنا بر سه‌گانگی، $y^n = x$ ($G$). $\blacksquare$
::::

::::step[گام انحرافی: ادعای عضویت خودکار سوپریمم در E]{distractor reason="سوپریمم یک مجموعه از بالا کران‌دار لزوما عضو خود مجموعه نیست؛ در واقع y در تساوی y^n = x صدق می‌کند و هرگز عضو E نیست."}
چون $y = \sup E$ است، بلافاصله داریم $y \in E$، که نتیجه می‌دهد $y^n < x$ و نشان می‌دهد هیچ ریشهٔ $n$-امی وجود ندارد.
::::

:::::

---

* **ماهیت برهان:** برهان وجودیِ غیرساختی از طریق خاصیت کوچک‌ترین کران بالا ($y$ را به‌طور یکتا به صورت $\sup E$ مشخص می‌کند، بی‌آنکه فرمول جبری متناهی صریحی برای $y$ ارائه دهد).
