---
uid: MK-TDMRAB
kind: problem
subtype: university_proof
slug: rudin-ch1-ex-04
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:098eeba9b292"
translators:
  - "process:ai-translator/2.0"
title_fa: 'تمرین ۱.۴ رودین — مقایسهٔ کران پایین و کران بالای یک مجموعهٔ ناتهی'
title_en: 'Rudin Exercise 1.4 — Lower Bounds Never Exceed Upper Bounds'
aliases:
  - تمرین ۴ فصل ۱ رودین
slogan_fa: 'در هر مجموعهٔ مرتب، هر کران پایین یک زیرمجموعهٔ ناتهی کوچک‌تر یا مساوی هر کران بالای آن است'
slogan_en: 'For a nonempty subset E of an ordered set, any lower bound alpha and upper bound beta satisfy alpha <= beta.'
msc_primary: '26A03'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: apply
bloom_knowledge: conceptual
dok: 2
answer_type: proof
sources:
  - 'rudin-pma-3e#Ch1.Ex4:p22'
authors:
  - 'human:arsalan-dalvand'
created: '2026-12-04T12:00:00Z'
updated: '2026-12-04T12:00:00Z'
rel_requires:
  - ordered-set-and-least-upper-bound-property
rel_applies_theorem:
  - ordered-set-and-least-upper-bound-property
tags:
  - مجموعه_مرتب
  - کران_بالا
  - کران_پایین
  - رودین
---

:::question[تمرین ۱.۴ — مقایسهٔ کران پایین و کران بالای یک مجموعهٔ ناتهی]{#problem}
فرض کنید :hyp[$E$ زیرمجموعهٔ ناتهی یک مجموعهٔ مرتب $S$ باشد]{#H1}؛ فرض کنید :hyp[$\alpha$ کران پایین $E$]{#H2} و :hyp[$\beta$ کران بالای $E$]{#H3} است. ثابت کنید :goal[$\alpha \le \beta$]{#G}.
:::

:::hint[راهنمایی ۱: صورت‌بندی و چیدمان]{#tier-1 tier=1 foldable}
توجه کنید چقدر ساختار اندکی مفروض است: $S$ صرفاً یک مجموعهٔ مرتب است ([[ordered-set-and-least-upper-bound-property|مجموعهٔ مرتب و خاصیت کوچک‌ترین کران بالا]])، بدون هیچ عمل حسابی و بدون خاصیت کوچک‌ترین کران بالا. نمی‌توانید به $\sup E$ یا $\inf E$ استناد کنید.
:::

:::hint[راهنمایی ۲: ایدهٔ کلیدی و ابزارها]{#tier-2 tier=2 foldable}
از فرض ناتهی بودن $E$ استفاده کنید تا یک عضو شاهد $x \in E$ برگزینید. سپس هر دو مقدار $\alpha$ و $\beta$ را با $x$ مقایسه کنید.
:::

:::hint[راهنمایی ۳: اسکلت برهان]{#tier-3 tier=3 foldable}
1. عضوی مانند $x \in E$ برگزینید (زیرا $E \neq \emptyset$ است).
2. تعریف ۱.۷ کران پایین را به کار ببرید تا $\alpha \le x$ به دست آید و تعریف ۱.۷ کران بالا را به کار ببرید تا $x \le \beta$ حاصل شود.
3. نامساوی‌های $\alpha \le x$ و $x \le \beta$ را با خاصیت تعدی رابطهٔ ترتیب اکید $<$ (تعریف ۱.۵(ii)) در هر چهار حالتِ تساوی و نامساوی اکید ترکیب کنید تا $\alpha \le \beta$ نتیجه شود.
:::

:::::solution[راه‌حل کامل و استوار]{#solution foldable}

:::tip[جرقهٔ کلیدی]
بدون نیاز به عمل‌های حسابی یا سوپریمم، ناتهی بودن $E$ یک عضو پل مانند $x \in E$ می‌دهد که هر کران پایین $\alpha$ را با زنجیرهٔ $\alpha \le x \le \beta$ به هر کران بالای $\beta$ پیوند می‌زند.
:::

::::proof[برهان مستقیم با عضو شاهد و خاصیت تعدی ترتیب]

:::step[گام ۱: انتخاب یک عضو شاهد در E]{uses="H1"}
چون $E$ ناتهی است ($H1$)، دست‌کم یک عضو $x \in E$ وجود دارد.
:::

:::step[گام ۲: به کار بردن تعریف‌های کران پایین و کران بالا]{uses="H2,H3" cites="ordered-set-and-least-upper-bound-property"}
بنا بر تعریف ۱.۷ رودین ([[ordered-set-and-least-upper-bound-property|مجموعهٔ مرتب]]):
1. از آنجا که $\alpha$ کران پایین $E$ است ($H2$) و $x \in E$، داریم $\alpha \le x$ (یعنی $\alpha < x$ یا $\alpha = x$).
2. از آنجا که $\beta$ کران بالای $E$ است ($H3$) و $x \in E$، داریم $x \le \beta$ (یعنی $x < \beta$ یا $x = \beta$).
:::

:::step[گام ۳: استنتاج نامساوی با حالت‌بندی و تعدی]{proves="G" cites="ordered-set-and-least-upper-bound-property"}
هر چهار حالت ناشی از $\alpha \le x$ و $x \le \beta$ را با تعریف ۱.۵(ii) (تعدی $<$) بررسی می‌کنیم:
1. اگر $\alpha = x$ و $x = \beta$ باشد، آنگاه $\alpha = \beta$.
2. اگر $\alpha = x$ و $x < \beta$ باشد، آنگاه با جایگذاری $\alpha = x$ داریم $\alpha < \beta$.
3. اگر $\alpha < x$ و $x = \beta$ باشد، آنگاه با جایگذاری $x = \beta$ داریم $\alpha < \beta$.
4. اگر $\alpha < x$ و $x < \beta$ باشد، آنگاه تعدی $<$ نتیجه می‌دهد $\alpha < \beta$.

در هر حالت، یا $\alpha < \beta$ و یا $\alpha = \beta$ برقرار است، که به معنای $\alpha \le \beta$ است ($G$). $\blacksquare$
:::

::::

:::::

:::pitfall[خطاهای رایج و حالت‌های مرزی]
1. **چرا $E \neq \emptyset$ ضروری است:** اگر $E = \emptyset$ در $\mathbb{R}$ باشد، هر عدد حقیقی $u \in \mathbb{R}$ به‌طور تهی در گزاره‌های $(\forall x \in \emptyset)(u \le x)$ و $(\forall x \in \emptyset)(x \le u)$ صدق می‌کند. پس $\alpha = 10$ کران پایین $\emptyset$ و $\beta = -3$ کران بالای $\emptyset$ است، در حالی که $\alpha > \beta$.
2. **فرض وجود $\inf E$ یا $\sup E$:** یک مجموعهٔ مرتب دلخواه $S$ (مانند $\mathbb{Q}$) لزوماً دارای خاصیت کوچک‌ترین کران بالا نیست، بنابراین $\inf E$ و $\sup E$ ممکن است در $S$ وجود نداشته باشند. حتی هنگامی که وجود دارند، این تمرین تنها به یک نقطهٔ $x \in E$ نیاز دارد.
3. **نوشتن نامساوی اکید $\alpha < \beta$:** حالت تساوی $\alpha = \beta$ می‌تواند رخ دهد؛ برای مثال هنگامی که $E = \{c\}$ تک‌عضوی باشد و $\alpha = \beta = c$.
:::

:::remark[نگرش کلان و پیوندها]
این لم بنیادی توضیح می‌دهد چرا هرگاه هر دو مقدار $\inf E$ و $\sup E$ برای زیرمجموعهٔ ناتهی $E$ از یک مجموعهٔ مرتب وجود داشته باشند، داریم $\inf E \le \sup E$، و چرا برای بازه‌های کران‌دار ناتهی $[a, b]$ همواره $a \le b$ برقرار است. به‌طور بنیادی‌تر، نقش دقیق فرض ناتهی بودن در نظریهٔ ترتیب را نشان می‌دهد: شرط $E \neq \emptyset$ تقاطع میان مخروط روبه‌پایین $(-\infty, \beta]$ و مخروط روبه‌بالا $[\alpha, \infty)$ را تضمین می‌کند و به $\alpha \le \beta$ می‌انجامد.
:::
