---
uid: MK-H5KEPX
kind: assertion
subtype: theorem
slug: function-composition-and-associativity
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:9abcea4fbb06"
translators:
- "process:ai-translator/2.0"
title_fa: ترکیب توابع و خاصیت شرکت‌پذیری
title_en: Function Composition and Associativity
aliases: []
slogan_fa: تعریف ترکیب دو تابع و اثبات شرکت‌پذیری ترکیب
slogan_en: Definition of function composition and proof of its associativity
msc_primary: '03E20'
tracks:
- pure_university
- cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: apply
bloom_knowledge: conceptual
dok: 2
verification_tier: L0_schema
sources:
- halmos-nst#Sec10
authors:
- human:arsalan-dalvand
created: '2026-12-03T21:28:44Z'
updated: '2026-12-03T21:28:44Z'
rel_depends_sig:
- functions-domain-range-and-restriction
rel_requires:
- functions-domain-range-and-restriction
- axiom-of-extension
- relations-domain-and-range
tags:
- composition
- associativity
- functions
- relations
- ترکیب_توابع
- شرکت‌پذیری
---

:::abstract[پیام محوری و شهود]
**ترکیب توابع** (function composition) در یک گام همان کاری را انجام می‌دهد که دو تابع $f: X \to Y$ و $g: Y \to Z$ پیاپی انجام می‌دهند: نخست $f$ اعمال می‌شود و سپس $g$. هرچند ترکیب به‌طور کلی جابه‌جایی **نیست**، هرگاه دامنه‌ها و هم‌دامنه‌ها سازگار باشند **همواره شرکت‌پذیر** است و حالت خاصی از حاصل‌ضرب نسبی روابط دوتایی به شمار می‌رود (هالموس، بخش ۱۰).
:::

---

## ۱. تعریف و بیان صوری

با رعایت قرارداد ترکیب توابع از راست به چپ ([[theory-foundations-to-topology|قراردادهای دوره]])، اگر $f: X \to Y$ و $g: Y \to Z$ توابعی باشند ([[functions-domain-range-and-restriction|توابع، دامنه، هم‌دامنه و تحدید]])، آنگاه هر عضو $\operatorname{ran} f$ به $\operatorname{dom} g = Y$ تعلق دارد؛ پس $g(f(x))$ برای هر $x \in X$ تعریف‌شده است. **ترکیب** $f$ و $g$ تابع $g \circ f: X \to Z$ (در هالموس، بخش ۱۰ به اختصار $gf$) است که برای هر $x \in X$ با ضابطهٔ زیر تعریف می‌شود:

$$
(g \circ f)(x) = g(f(x)) \qquad (\forall x \in X).
$$

:::theorem[شرکت‌پذیری ترکیب توابع (هالموس، بخش ۱۰)]{#statement}
فرض کنید :hyp[$f: X \to Y$، $g: Y \to Z$ و $h: Z \to U$ توابعی باشند]{#H1}. آنگاه هر دو ترکیب $h \circ (g \circ f)$ و $(h \circ g) \circ f$ توابعی خوش‌تعریف از $X$ به $U$ هستند و :goal[ترکیب توابع شرکت‌پذیر است]{#G}:

$$
h \circ (g \circ f) = (h \circ g) \circ f.
$$
:::

---

## ۲. تحلیل مرزی: ترتیب، ناجابه‌جایی و تابع همانی

* **سازگاری دامنه و برد (`#H1`):** برای ساختن $g \circ f$ شرط $\operatorname{ran} f \subseteq \operatorname{dom} g$ لازم است. این شرط ممکن است برای $g \circ f$ برقرار باشد بی‌آنکه برای $f \circ g$ برقرار باشد (برای نمونه، هنگامی که $X \neq Z$).
* **ناجابه‌جایی بودن:** حتی هنگامی که هر دو ترکیب $f \circ g$ و $g \circ f$ تعریف‌شده باشند (مثلاً $f: X \to Y$ و $g: Y \to X$ یا $f, g: X \to X$)، دو ترکیب لزوماً برابر نیستند. برای نمونه، روی $X = \{0, 1\}$ با $f(x) = 0$ و $g(x) = 1$ داریم $(f \circ g)(x) = 0$ در حالی که $(g \circ f)(x) = 1$.
* **عنصر همانی:** نگاشت همانی $I_X: X \to X$ نقش عنصر همانی ضربی را ایفا می‌کند: برای هر $f: X \to Y$ داریم $I_Y \circ f = f = f \circ I_X$.

---

## ۳. برهان صوری

در هالموس (بخش ۱۰)، شرکت‌پذیری بی‌درنگ با ارزیابی دو طرف در عضو دلخواه $x \in X$ و به‌کارگیری [[axiom-of-extension|اصل موضوع گسترش]] بر دو تابع (به‌عنوان مجموعه‌هایی از زوج‌های مرتب با دامنهٔ مشترک $X$) به‌دست می‌آید.

:::proof[برهان شرکت‌پذیری ترکیب توابع (هالموس، بخش ۱۰)]{foldable}
چون $f: X \to Y$ و $g: Y \to Z$، ترکیب $g \circ f: X \to Z$ تعریف‌شده است؛ و چون $h: Z \to U$، ترکیب $h \circ (g \circ f): X \to U$ تعریف‌شده است. به همین ترتیب، $h \circ g: Y \to U$ و $(h \circ g) \circ f: X \to U$ نیز تعریف‌شده‌اند.

فرض کنید $x \in X$ دلخواه باشد. دو بار به‌کارگیری تعریف ترکیب در هر طرف به‌دست می‌دهد:

$$
(h \circ (g \circ f))(x) = h((g \circ f)(x)) = h(g(f(x))) = (h \circ g)(f(x)) = ((h \circ g) \circ f)(x).
$$

از آنجا که $h \circ (g \circ f)$ و $(h \circ g) \circ f$ دارای دامنهٔ یکسان $X$ هستند و به هر $x \in X$ مقدار یکسانی نسبت می‌دهند، دقیقاً زوج‌های مرتب یکسانی دارند و بنابراین بنا بر اصل موضوع گسترش برابرند. $\blacksquare$
:::

:::remark[ترکیب روابط (حاصل‌ضرب نسبی) در هالموس، بخش ۱۰]{foldable}
ترکیب توابع حالت خاصی از **حاصل‌ضرب نسبی** (relative product) روابط است ([[relations-domain-and-range|روابط، دامنه و برد]]). برای رابطهٔ $R$ از $X$ به $Y$ و رابطهٔ $S$ از $Y$ به $Z$، هالموس (بخش ۱۰) رابطهٔ $T = S \circ R$ (با نماد $SR$) را به‌صورت $x T z \iff \exists y \in Y\,(x R y \land y S z)$ تعریف می‌کند.

در مثال هالموس روی مردان که $R$ به معنای «پسرِ» و $S$ به معنای «برادرِ» است، $S \circ R$ به معنای «برادرزادهٔ» خواهد بود. هرگاه $R$ و $S$ تابع باشند، $x R y$ و $y S z$ به $R(x) = y$ و $S(y) = z$ تبدیل می‌شوند و همان $S(R(x)) = z$ بازیابی می‌شود.
:::
