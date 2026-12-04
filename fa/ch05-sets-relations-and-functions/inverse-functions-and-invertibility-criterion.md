---
uid: MK-XJRNZ6
kind: assertion
subtype: theorem
slug: inverse-functions-and-invertibility-criterion
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:717a7145feda"
translators:
  - "process:ai-translator/2.0"
title_fa: تابع وارون و معیار وارون‌پذیری
title_en: Inverse Functions and Invertibility Criterion
aliases: []
slogan_fa: یک تابع دقیقاً زمانی وارون‌پذیر است که دوسویی باشد
slogan_en: A function is invertible if and only if it is bijective
msc_primary: '03E20'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: analyze
bloom_knowledge: conceptual
dok: 3
verification_tier: L0_schema
sources:
  - halmos-nst#Sec10
authors:
  - human:arsalan-dalvand
created: '2026-12-03T21:28:44Z'
updated: '2026-12-03T21:28:44Z'
rel_depends_sig:
  - injections-surjections-and-bijections
  - function-composition-and-associativity
rel_requires:
  - injections-surjections-and-bijections
  - direct-and-inverse-images
  - axiom-of-extension
tags:
  - inverse-function
  - invertibility
  - bijection
  - composition
---

:::abstract[پیام اصلی و شهود]
هر تابع $f: X \to Y$ یک نگاشت مجموعه‌ایِ معکوس $f^{-1}: \mathcal{P}(Y) \to \mathcal{P}(X)$ (از طریق تصویر وارون) و یک رابطهٔ معکوس $f^{-1}$ از $Y$ به $X$ القا می‌کند. بااین‌حال، این رابطهٔ معکوس خود دقیقاً زمانی یک **تابع از $Y$ به $X$** است — که اثر $f$ را نقطه‌به‌نقطه و به‌طور یکتا خنثی کند — که $f$ **دوسویی** (bijective) باشد؛ افزون بر این، وارون‌گیری ترتیب ترکیب توابع را برعکس می‌کند: $(g \circ f)^{-1} = f^{-1} \circ g^{-1}$ (هالموس، بخش ۱۰).
:::

---

## ۱. بیان صوری

در بخش ۱۰ هالموس، برای یک تابع یک‌به‌یک $f: X \to Y$، نماد $f^{-1}$ تعبیر دومی می‌یابد: تابعی با دامنهٔ $\operatorname{ran} f$ که هر $y \in \operatorname{ran} f$ را به یگانه $x \in X$ با خاصیت $f(x) = y$ می‌فرستد. افزودن شرط $\operatorname{dom} f^{-1} = Y$ دقیقاً معیار وارون‌پذیری را به‌دست می‌دهد.

:::theorem[معیار وارون‌پذیری و وارون ترکیب توابع]{#statement}
فرض کنید :hyp[$f: X \to Y$ یک تابع باشد]{#H1} ([[functions-domain-range-and-restriction|توابع، دامنه، برد و تحدید]]).

1. **وجود و یکتایی تابع وارون:** :goal[تابع وارون یکتایی به صورت $f^{-1}: Y \to X$]{#G} (inverse function) با شرط
   $$
   f^{-1}(y) = x \iff f(x) = y \qquad (\forall x \in X,\,\forall y \in Y)
   $$
   (و به بیان هم‌ارز $f^{-1} \circ f = I_X$ و $f \circ f^{-1} = I_Y$) وجود دارد **اگر و تنها اگر** $f$ **دوسویی** (یک‌به‌یک و پوشای بر $Y$؛ بنگرید به [[injections-surjections-and-bijections|توابع یک‌به‌یک، پوشا و دوسویی]]) باشد.
2. **وارون ترکیب توابع:** اگر $f: X \to Y$ و $g: Y \to Z$ دو تابع باشند، نگاشت‌های تصویر وارون آن‌ها از $\mathcal{P}(Z)$ به $\mathcal{P}(X)$ در تساوی زیر صدق می‌کنند:
   $$
   (g \circ f)^{-1} = f^{-1} \circ g^{-1}.
   $$
   به‌ویژه، هرگاه $f$ و $g$ هر دو دوسویی باشند، ترکیب $g \circ f: X \to Z$ وارون‌پذیر است و تابع وارون نقطه‌ای آن برابر $f^{-1} \circ g^{-1}$ خواهد بود.
:::

---

## ۲. ضرورت هر دو شرط و هشدار نمادگذاری

* **چرا یک‌به‌یک بودن لازم است:** اگر $f$ یک‌به‌یک نباشد، دو عضو $x_1 \neq x_2$ در $X$ یافت می‌شوند که $f(x_1) = f(x_2) = y$. در این حالت رابطهٔ معکوس $f^{-1}$ هم زوج $(y, x_1)$ و هم زوج $(y, x_2)$ را در بر دارد و شرط تک‌مقداری بودن تابع را نقض می‌کند.
* **چرا پوشا بودن لازم است:** اگر $f$ یک‌به‌یک باشد ولی پوشای بر $Y$ نباشد، آنگاه $f^{-1}$ تنها بر $\operatorname{ran} f \subsetneq Y$ تابع خوش‌تعریفی است، نه بر تمام $Y$؛ زیرا هیچ عضوی در $Y \setminus \operatorname{ran} f$ پیش‌تصویر ندارد.
* **دو کاربرد نماد $f^{-1}$ (هالموس، بخش ۱۰):** برای *هر* تابع $f$، تصویر وارون $f^{-1}(B) \subseteq X$ برای زیرمجموعه‌های $B \subseteq Y$ تعریف شده است ([[direct-and-inverse-images|تصویر مستقیم و تصویر وارون]]). تنها زمانی که $f$ یک‌به‌یک باشد، نماد $f^{-1}(y) \in X$ برای $y \in \operatorname{ran} f$ به یک عضو یکتا اشاره دارد و در این صورت $f^{-1}(\{y\}) = \{f^{-1}(y)\}$ است.

---

## ۳. برهان صوری

این برهان، مشخصه‌سازی رابطهٔ معکوس در بخش ۱۰ هالموس ($\operatorname{dom} R^{-1} = \operatorname{ran} R$ و $\operatorname{ran} R^{-1} = \operatorname{dom} R$) را با برهان مستقیم هالموس برای تساوی $(g \circ f)^{-1} = f^{-1} \circ g^{-1}$ در هم می‌آمیزد.

:::proof[برهان معیار وارون‌پذیری و قانون وارون ترکیب]{foldable}
**بخش ۱ (وارون‌پذیری اگر و تنها اگر دوسویی بودن).** رابطهٔ معکوس $f^{-1} = \{(y, x) \in Y \times X \mid (x, y) \in f\}$ از $Y$ به $X$ را در نظر بگیرید. بنا بر بخش ۱۰ هالموس، $\operatorname{dom} f^{-1} = \operatorname{ran} f$ و $\operatorname{ran} f^{-1} = \operatorname{dom} f = X$ است.

($\Leftarrow$) فرض کنید $f$ دوسویی باشد. چون $f$ پوشای بر $Y$ است، داریم $\operatorname{dom} f^{-1} = \operatorname{ran} f = Y$. از سوی دیگر، چون $f$ یک‌به‌یک است، به ازای هر $y \in Y$ مجموعهٔ $f^{-1}(\{y\})$ تک‌عضوی است؛ پس عضو یکتایی مانند $x \in X$ وجود دارد که $(y, x) \in f^{-1}$.

در نتیجه $f^{-1}: Y \to X$ تابعی است که در $f^{-1}(y) = x \iff f(x) = y$ صدق می‌کند؛ بنابراین $f^{-1}(f(x)) = x$ و $f(f^{-1}(y)) = y$. یکتایی نیز از [[axiom-of-extension|اصل موضوع گسترش]] نتیجه می‌شود: هر تابع $h: Y \to X$ با خاصیت $h(y) = x \iff f(x) = y$ دقیقاً همان زوج‌های مرتب $f^{-1}$ را دارد.

($\Rightarrow$) برعکس، فرض کنید تابعی مانند $h: Y \to X$ برای همهٔ $x \in X$ و $y \in Y$ در شرط $h(y) = x \iff f(x) = y$ صدق کند. برای هر $y \in Y$، با انتخاب $x = h(y) \in X$ داریم $f(x) = y$؛ پس $f$ پوشای بر $Y$ است. اگر $f(x_1) = f(x_2) = y$ باشد، آنگاه $x_1 = h(y) = x_2$؛ پس $f$ یک‌به‌یک نیز هست. در نتیجه $f$ دوسویی است.

**بخش ۲ (وارون ترکیب توابع، به روایت بخش ۱۰ هالموس).** فرض کنید $f: X \to Y$، $g: Y \to Z$، $x \in X$ و $C \subseteq Z$ باشند. آنگاه:

$$
x \in (g \circ f)^{-1}(C) \iff g(f(x)) \in C \iff f(x) \in g^{-1}(C) \iff x \in f^{-1}(g^{-1}(C)).
$$

همهٔ گام‌ها برگشت‌پذیرند؛ بنابراین برای هر $C \subseteq Z$ داریم $(g \circ f)^{-1}(C) = (f^{-1} \circ g^{-1})(C)$ و در نتیجه $(g \circ f)^{-1} = f^{-1} \circ g^{-1}$ بر $\mathcal{P}(Z)$. هرگاه $f$ و $g$ دوسویی باشند، با قرار دادن $C = \{z\}$ به تساوی $(g \circ f)^{-1}(\{z\}) = \{f^{-1}(g^{-1}(z))\}$ می‌رسیم؛ پس تابع وارون نقطه‌ای $g \circ f$ همان $f^{-1} \circ g^{-1}$ است. $\blacksquare$
:::
