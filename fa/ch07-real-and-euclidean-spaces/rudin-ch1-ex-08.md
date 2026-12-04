---
uid: MK-VN0PCG
kind: problem
subtype: university_proof
slug: rudin-ch1-ex-08
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:1cfd5211a7f1"
translators:
  - "process:ai-translator/2.0"
title_fa: «تمرین ۱.۸ رودین — مرتب‌ناپذیری میدان مختلط»
title_en: "Rudin Ex. 1.8 — Impossibility of Ordering the Complex Field"
slogan_fa: در هر میدان مرتب مربع هر عضو ناصفر مثبت است و بنابراین تساوی i^2 = -1 با ترتیب سازگار با اعمال میدان ناسازگار است
slogan_en: Every nonzero square is positive in an ordered field, so i^2 = -1 obstructs any ordered-field structure on C.
msc_primary: '26A03'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: evaluate
bloom_knowledge: conceptual
dok: 3
sources:
  - rudin-pma-3e#Ch1.Ex8:p22
authors:
  - human:arsalan-dalvand
created: '2026-12-04T12:00:00Z'
updated: '2026-12-04T12:00:00Z'
rel_requires:
  - complex-field-and-modulus
  - ordered-field-and-order-props
rel_applies_theorem:
  - ordered-field-and-order-props
rel_uses_technique:
  - strategy-reexpressing-negations-and-contradiction
tags:
  - اعداد_مختلط
  - میدان_مرتب
  - برهان_خلف
  - رودین
---

:::question[تمرین ۱.۸ — ناممکن بودن تعریف میدان مرتب روی C]{#problem}
ثابت کنید :hyp[هیچ ترتیبی را نمی‌توان روی میدان مختلط $\mathbb{C}$ تعریف کرد که آن را به یک میدان مرتب تبدیل کند]{#H1}. *(راهنمایی: $-1$ یک مربع است.)*
:::

:::hint[راهنمایی ۱: صورت‌بندی و چیدمان]{#tier-1 tier=1 foldable}
به برهان خلف فرض کنید رابطه‌ای مانند $<$ ساختار $(\mathbb{C}, +, \cdot, <)$ را به یک میدان مرتب در معنای تعریف ۱.۱۷ رودین ([[ordered-field-and-order-props|میدان مرتب و خواص آن]]) تبدیل کند. علامت $1$ و $-1$ در *هر* میدان مرتبی چگونه باید باشد؟
:::

:::hint[راهنمایی ۲: ایدهٔ کلیدی و ابزارها]{#tier-2 tier=2 foldable}
بنا بر گزارهٔ ۱.۱۸(d) رودین ([[ordered-field-and-order-props|میدان مرتب و خواص آن]])، در هر میدان مرتب برای هر عضو ناصفر $x$ داریم $x^2 > 0$ و به‌ویژه $1 > 0$. این نتیجه را هم‌زمان برای $x = 1$ و $x = i$ به کار برید.
:::

:::hint[راهنمایی ۳: اسکلت برهان]{#tier-3 tier=3 foldable}
1. از $1 \neq 0$ و $1 = 1^2$ نتیجه بگیرید $1 > 0$ و در پی آن بنا بر گزارهٔ ۱.۱۸(a) داریم $-1 < 0$.
2. از $i \neq 0$ و $i^2 = -1$ (قضیهٔ ۱.۲۸ در [[complex-field-and-modulus|میدان مختلط و قدر مطلق]]) نتیجه بگیرید $-1 = i^2 > 0$.
3. نشان دهید که برقراری هم‌زمان $-1 < 0$ و $-1 > 0$ با سه‌گانگی (تعریف ۱.۵(i) در [[ordered-set-and-least-upper-bound-property|مجموعهٔ مرتب و خاصیت کوچک‌ترین کران بالا]]) در تناقض است.
:::

::::::solution[راه‌حل کامل و استوار]{#solution foldable}

:::::proof[برهان خلف از طریق مثبت بودن مربع‌ها]

::::step[گام ۱: فرض وجود رابطهٔ ترتیب میدان مرتب روی C]{uses="H1" cites="ordered-field-and-order-props,strategy-reexpressing-negations-and-contradiction"}
به برهان خلف فرض می‌کنیم رابطه‌ای مانند $<$ روی $\mathbb{C}$ وجود دارد که $(\mathbb{C}, +, \cdot, <)$ را به یک میدان مرتب تبدیل می‌کند (تعریف ۱.۱۷ رودین در [[ordered-field-and-order-props|میدان مرتب و خواص آن]]).
::::

::::step[گام ۲: اثبات 1 > 0 و -1 < 0]{cites="ordered-field-and-order-props,field-axioms-and-arithmetic-props"}
بنا بر اصل موضوع (M4) میدان‌ها در [[field-axioms-and-arithmetic-props|اصول موضوع میدان]]، عضو همانی ضرب شرط $1 \neq 0$ را دارد. چون $1 = 1^2$ است، گزارهٔ ۱.۱۸(d) رودین ([[ordered-field-and-order-props|میدان مرتب و خواص آن]]) نتیجه می‌دهد:
$$
1 > 0.
$$
بنا بر گزارهٔ ۱.۱۸(a) رودین (یا با جمع کردن $-1$ به دو سوی $1 > 0$ بنا بر تعریف ۱.۱۷(i))، به دست می‌آوریم:
$$
-1 < 0.
$$
::::

::::step[گام ۳: استنتاج -1 > 0 از i^2 = -1]{cites="complex-field-and-modulus,ordered-field-and-order-props"}
در $\mathbb{C}$، یکهٔ موهومی $i = (0, 1)$ شرط $i \neq 0 = (0, 0)$ را دارد و بنا بر قضیهٔ ۱.۲۸ در [[complex-field-and-modulus|میدان مختلط و قدر مطلق]]،
$$
i^2 = -1.
$$
به کار بردن گزارهٔ ۱.۱۸(d) رودین برای عضو ناصفر $i \in \mathbb{C}$ می‌دهد:
$$
-1 = i^2 > 0.
$$

:::warrant[چگونه این تناقض مستقیماً از تعریف ۱.۱۷ بدون استناد به گزارهٔ ۱.۱۸ دیده می‌شود؟]
بنا بر سه‌گانگی، یا $i > 0$ است یا $i < 0$. اگر $i > 0$ باشد، تعریف ۱.۱۷(ii) می‌دهد $-1 = i \cdot i > 0$. اگر $i < 0$ باشد، افزودن $-i$ با تعریف ۱.۱۷(i) می‌دهد $0 < -i$، پس تعریف ۱.۱۷(ii) و گزارهٔ ۱.۱۶(d) نتیجه می‌دهند $-1 = i^2 = (-i)^2 > 0$. در هر دو حالت $-1 > 0$ است؛ افزودن $1$ به دو سوی $-1 > 0$ با تعریف ۱.۱۷(i) می‌دهد $0 > 1$، در حالی که با همین استدلال مربع، $1 = 1^2 > 0$ است (زیرا هر کدام از $1 > 0$ یا $-1 > 0$ نتیجه می‌دهد $(-1)^2 = 1 > 0$). پس هم $0 < 1$ و هم $1 < 0$ برقرار می‌شوند.
:::
::::

::::step[گام ۴: رسیدن به تناقض با سه‌گانگی]{cites="ordered-set-and-least-upper-bound-property"}
گام‌های ۲ و ۳ هم‌زمان دو نامساوی $-1 < 0$ و $-1 > 0$ را می‌دهند که با اصل موضوع سه‌گانگی برای یک مجموعهٔ مرتب (تعریف ۱.۵(i) رودین در [[ordered-set-and-least-upper-bound-property|مجموعهٔ مرتب و خاصیت کوچک‌ترین کران بالا]]) در تناقض است. بنابراین هیچ رابطه‌ای نمی‌تواند $\mathbb{C}$ را به یک میدان مرتب تبدیل کند. $\blacksquare$
::::

:::::

::::::

:::pitfall[خطاهای رایج و حالت‌های مرزی]
1. **خلط مجموعهٔ مرتب با میدان مرتب:** این تمرین نمی‌گوید که $\mathbb{C}$ را نمی‌توان به‌عنوان یک مجموعه مرتب کرد. در واقع، [[rudin-ch1-ex-09|تمرین ۱.۹]] یک ترتیب کلی معتبر روی $\mathbb{C}$ (ترتیب واژه‌نامه‌ای) می‌سازد. آنچه در $\mathbb{C}$ ناممکن است، سازگاری *هم‌زمان* ترتیب با جمع و ضرب میدان (تعریف ۱.۱۷) است.
2. **فرض کردن $1 > 0$ بدون استدلال:** در یک میدان کلی، $1 > 0$ یک اصل موضوع نیست؛ بلکه قضیه‌ای است که از $1 \neq 0$ و $1 = 1^2$ به کمک گزارهٔ ۱.۱۸(d) نتیجه می‌شود.
3. **فراموش کردن بررسی $i \neq 0$:** گزارهٔ ۱.۱۸(d) نیازمند شرط $x \neq 0$ است؛ در اینجا $i = (0, 1) \neq (0, 0) = 0$ (یا $i^2 = -1 \neq 0$ زیرا $0^2 = 0$).
:::

:::remark[نگرش کلان و پیوندها]
بنا بر قضیهٔ آرتین–شرایر در نظریهٔ میدان‌ها، یک میدان $F$ را می‌توان به میدان مرتب تبدیل کرد اگر و تنها اگر $F$ *صوری حقیقی* باشد، یعنی $-1$ به صورت مجموع مربع‌هایی در $F$ قابل نوشتن نباشد. برای $\mathbb{C}$، مانع فوری است زیرا $-1 = i^2$ خود یک مربع تک‌جمله‌ای است. از همین جهت، آنالیز مختلط به‌جای نامساوی‌های ترتیبی میان اعداد مختلط، از نامساوی‌ها روی قدر مطلق حقیقی آن‌ها یعنی $|z|$ بهره می‌برد ([[complex-field-and-modulus|میدان مختلط و قدر مطلق]]).
:::
