---
uid: MK-H0462R
kind: concept
subtype: structure
slug: functions-domain-range-and-restriction
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:292a4181ce2c"
translators:
- "process:ai-translator/2.0"
title_fa: توابع، دامنه، هم‌دامنه و تحدید
title_en: Functions, Domain, Range, and Restriction
aliases: []
slogan_fa: تابع به‌عنوان رابطهٔ تک‌مقداری همراه با مفهوم تحدید و توسیع
slogan_en: Functions as single-valued relations with restriction and extension
msc_primary: '03E20'
tracks:
- pure_university
- cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: understand
bloom_knowledge: conceptual
dok: 2
sources:
- halmos-nst#Sec8
authors:
- human:arsalan-dalvand
created: '2026-12-03T21:28:44Z'
updated: '2026-12-03T21:28:44Z'
rel_requires:
- relations-domain-and-range
tags:
- set-theory
- functions
- restriction
- extension
- تابع
- تحدید
- توسیع
---

:::abstract[انگیزه و شهود]
به‌طور غیررسمی، یک تابع به هر ورودی یک خروجی معین نسبت می‌دهد، درست مانند دفترچهٔ راهنمای شهری که هر ساکن را با یک نشانی جفت می‌کند. هالموس (بخش ۸) این مفهوم را درون نظریهٔ مجموعه‌ها با تعریف تابع به‌عنوان یک رابطهٔ تک‌مقداری (بنگرید به [[relations-domain-and-range|روابط، دامنه و برد]]) که دامنه‌اش کل مجموعهٔ مبدأ $X$ است، به‌دقت صورت‌بندی می‌کند.
:::

---

## ۱. تعریف صوری

:::definition[تابع، دامنه، برد و فضای توابع]{#definition}
فرض کنید $X$ و $Y$ دو مجموعه باشند (هالموس، بخش ۸). یک :cloze[تابع]{hint="رابطه‌ای با دامنهٔ کامل و مقدار یکتا در هم‌دامنه برای هر عضو دامنه"} (function) از $X$ به $Y$ که با $f: X \to Y$ نشان داده می‌شود، رابطه‌ای مانند $f \subseteq X \times Y$ است که در دو شرط زیر صدق می‌کند:

1. **دامنهٔ کامل:** $\operatorname{dom} f = X$.
2. **یکتایی مقدارها:** برای هر $x \in X$، عضو یکتای $y \in Y$ وجود دارد که $(x, y) \in f$؛ به بیان صریح، اگر $(x, y) \in f$ و $(x, z) \in f$، آنگاه $y = z$.

به‌جای $(x, y) \in f$ می‌نویسیم $f(x) = y$ و $y$ را *مقدار* (value) تابع $f$ در *آرگومان* (argument) $x$ می‌نامیم. مجموعهٔ همهٔ توابع از $X$ به $Y$ زیرمجموعه‌ای از $\mathcal{P}(X \times Y)$ است که با $Y^X$ نشان داده می‌شود.
:::

**دامنه** (domain) تابع $f: X \to Y$ همواره $X$ است، در حالی که **برد** (range) آن یعنی $\operatorname{ran} f = \{y \in Y : \exists x \in X\,(f(x) = y)\}$ تنها کافی است زیرمجموعه‌ای از **هم‌دامنه** (codomain) $Y$ باشد. هرگاه $\operatorname{ran} f = Y$، می‌گوییم $f$ مجموعهٔ $X$ را به‌طور *پوشا* (onto) به $Y$ می‌نگارد. هالموس یادآور می‌شود که مترادف‌هایی مانند *نگاشت* (map/mapping)، *تبدیل* (transformation)، *تناظر* (correspondence) و *عملگر* (operator) رایج‌اند و هنگامی که واژهٔ *تابع* به‌طور غیررسمی برای قاعدهٔ فعال به‌کار می‌رود، مجموعهٔ زوج‌های مرتب را *نمودار* (graph) آن می‌نامند.

---

## ۲. تحدید و توسیع

هالموس (بخش ۸) روشی استاندارد برای ساخت توابع کوچک‌تر از توابع بزرگ‌تر معرفی می‌کند. اگر $f: Y \to Z$ تابعی و $A \subseteq Y$ باشد، :cloze[تحدید]{hint="تابعی بر زیرمجموعه که با تابع اصلی روی همهٔ اعضای آن زیرمجموعه هم‌مقدار است"} (restriction) $f$ به $A$ که با $f|_A$ نشان داده می‌شود (هالموس می‌نویسد $f \mid A$)، تابع $g: A \to Z$ با ضابطهٔ زیر است:

$$
(f|_A)(x) = f(x) \qquad (\forall x \in A).
$$

به‌طور هم‌ارز، $f$ را یک **توسیع** (extension) از $g$ به $Y$ می‌نامند. توجه کنید که $\operatorname{ran}(f|_A) = f(A)$، یعنی همان تصویر مستقیم $A$ تحت $f$ (بنگرید به [[direct-and-inverse-images|تصویر مستقیم و تصویر وارون]]).

---

## ۳. نمونه‌های کانونی از هالموس

* **نگاشت شمول و نگاشت همانی:** اگر $X \subseteq Y$، *نگاشت شمول* (inclusion map یا *نشانش*، embedding) $X \to Y$ با $f(x) = x$ برای همهٔ $x \in X$ تعریف می‌شود. هرگاه $X = Y$، این نگاشت همان *نگاشت همانی* (identity map) روی $X$ (یکسان با رابطهٔ برابری در $X$) است. هر نگاشت شمول، تحدید نگاشت همانی روی $Y$ به $X$ است.
* **تصویرها (افکنش‌ها):** برای دو مجموعهٔ $X$ و $Y$، *افکنش* (projection) از $X \times Y$ به $X$ با $(x, y) \mapsto x$ و افکنش به $Y$ با $(x, y) \mapsto y$ تعریف می‌شود.
* **نگاشت کانونی:** اگر $R$ یک رابطهٔ هم‌ارزی در $X$ باشد (بنگرید به [[equivalence-relations-and-partitions|روابط هم‌ارزی و افرازها]])، *نگاشت کانونی* (canonical map) از $X$ به $X/R$ با $x \mapsto x/R$ تعریف می‌شود.
* **تابع مشخصه:** با تعریف $0 = \emptyset$، $1 = \{\emptyset\}$ و $2 = \{0, 1\}$، **تابع مشخصه** (characteristic function) $\chi_A: X \to 2$ برای $A \subseteq X$ هر $x \in A$ را به $1$ و هر $x \in X \setminus A$ را به $0$ می‌برد. تناظر $A \mapsto \chi_A$ یک تناظر یک‌به‌یک میان $\mathcal{P}(X)$ و $2^X$ است.

:::question[نمونهٔ تمرین یادگیرنده]
فرض کنید $Y = \{0, 1\}$ و $A = \{0\}$. دو توسیع متمایز $f_1, f_2: Y \to Y$ از نگاشت شمول $g: A \to Y$ با ضابطهٔ $g(0) = 0$ مثال بزنید.
:::
