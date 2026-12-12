---
uid: MK-5M6258
kind: problem
subtype: university_proof
slug: rudin-ch1-ex-01
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:771865df0dfc"
translators:
  - "process:ai-translator/2.0"
title_fa: 'تمرین ۱.۱ رودین — گنگ بودن حاصل‌جمع و حاصل‌ضرب عدد گویا و گنگ'
title_en: 'Rudin Exercise 1.1 — Sums and Products of Rationals and Irrationals'
aliases:
  - تمرین ۱ فصل ۱ رودین
slogan_fa: 'حاصل‌جمع و حاصل‌ضرب یک عدد گویای ناصفر و یک عدد گنگ همیشه گنگ است'
slogan_en: 'For nonzero rational r and irrational x, both r + x and rx are irrational.'
msc_primary: '26A03'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: apply
bloom_knowledge: procedural
dok: 2
answer_type: proof
sources:
  - 'rudin-pma-3e#Ch1.Ex1:p21'
authors:
  - 'human:arsalan-dalvand'
created: '2026-12-04T12:00:00Z'
updated: '2026-12-04T12:00:00Z'
rel_requires:
  - field-axioms-and-arithmetic-props
  - real-field-existence-theorem
rel_uses_technique:
  - strategy-reexpressing-negations-and-contradiction
tags:
  - عدد_گنگ
  - عدد_گویا
  - اصول_موضوع_میدان
  - برهان_خلف
  - رودین
---

:::question[تمرین ۱.۱ — گنگ بودن حاصل‌جمع و حاصل‌ضرب عدد گویا و گنگ]{#problem}
اگر :hyp[$r$ عددی گویا ($r \neq 0$)]{#H1} و :hyp[$x$ عددی گنگ]{#H2} باشد، ثابت کنید :goal[$r + x$ و $rx$ گنگ هستند]{#G}.

*(قرارداد پایه: تمامی اعداد یادشده در این تمارین، در صورت نبودِ تصریح خلاف آن، حقیقی فرض می‌شوند.)*
:::

:::hint[راهنمایی ۱: صورت‌بندی و چیدمان]{#tier-1 tier=1 foldable}
یک عدد حقیقی **گنگ** است اگر و تنها اگر عضو $\mathbb{Q}$ نباشد. دست‌کاری مستقیم جبری روی $r + x$ یا $rx$ شاهد صریحی بدون مخرج برای گنگ بودن به دست نمی‌دهد؛ بنابراین از [[strategy-reexpressing-negations-and-contradiction|برهان خلف]] استفاده کنید.
:::

:::hint[راهنمایی ۲: ایدهٔ کلیدی و ابزارها]{#tier-2 tier=2 foldable}
چون $\mathbb{Q}$ زیرمیدانی از $\mathbb{R}$ است ([[real-field-existence-theorem|قضیهٔ وجود میدان حقیقی]])، نسبت به جمع، وارون جمعی، ضرب و وارون ضربیِ عضوهای ناصفر بسته است ([[field-axioms-and-arithmetic-props|اصول موضوع میدان]]). $x$ را بر حسب $r$ و ترکیب گویای مفروض بیان کنید.
:::

:::hint[راهنمایی ۳: اسکلت برهان]{#tier-3 tier=3 foldable}
1. فرض کنید $s = r + x \in \mathbb{Q}$. بنویسید $x = s - r = s + (-r)$ و از بستار $\mathbb{Q}$ نسبت به تفریق برای رسیدن به تناقض با $x \notin \mathbb{Q}$ استفاده کنید.
2. فرض کنید $p = rx \in \mathbb{Q}$. چون $r \neq 0$ است، وارون ضربی آن $1/r$ در $\mathbb{Q}$ قرار دارد؛ بنویسید $x = (1/r)p$ و از بستار $\mathbb{Q}$ نسبت به ضرب برای رسیدن به تناقض بهره ببرید.
:::

:::::solution[راه‌حل کامل و استوار]{#solution foldable}

:::tip[جرقهٔ کلیدی]
متغیر $x$ را بر حسب $r$ و ترکیب گویای مفروض ($r + x$ یا $rx$) حل کنید. بستار زیرمیدان $\mathbb{Q}$ تحت تفریق و تقسیم بر عضو ناصفر بی‌درنگ $x \in \mathbb{Q}$ را نتیجه می‌دهد و با گنگ بودن $x$ تناقض می‌سازد.
:::

::::proof[برهان خلف با بستار میدانی Q]

:::step[گام ۱: اثبات گنگ بودن r + x]{uses="H1,H2" cites="field-axioms-and-arithmetic-props,strategy-reexpressing-negations-and-contradiction"}
به برهان خلف فرض می‌کنیم $s = r + x$ گویا باشد. چون $r \in \mathbb{Q}$ ($H1$) و $s \in \mathbb{Q}$ است، می‌نویسیم
$$
r = \frac{a}{b}, \qquad s = \frac{c}{d}
$$
که در آن $a, b, c, d \in \mathbb{Z}$ با $b \neq 0$ و $d \neq 0$ هستند. با حل کردن $s = r + x$ بر حسب $x$ بنا بر اصول موضوع جمع ([[field-axioms-and-arithmetic-props|اصول موضوع میدان]]) به دست می‌آوریم:
$$
x = s - r = \frac{c}{d} - \frac{a}{b} = \frac{cb - ad}{db}.
$$
از آنجا که $cb - ad \in \mathbb{Z}$ و $db \in \mathbb{Z}$ با $db \neq 0$ (بنا بر گزارهٔ ۱.۱۶(ب))، نتیجه می‌شود $x \in \mathbb{Q}$. این با فرض ($H2$) مبنی بر گنگ بودن $x$ در تناقض است. بنابراین $r + x$ گنگ است.
:::

:::step[گام ۲: اثبات گنگ بودن rx]{uses="H1,H2" proves="G" cites="field-axioms-and-arithmetic-props"}
به برهان خلف فرض می‌کنیم $p = rx$ گویا باشد. می‌نویسیم
$$
r = \frac{a}{b}, \qquad p = \frac{u}{v}
$$
که در آن $a, b, u, v \in \mathbb{Z}$ و $b \neq 0$، $v \neq 0$ است. چون $r \neq 0$ ($H1$)، داریم $a \neq 0$ (در غیر این صورت $r = 0/b = 0$ می‌شد). با ضرب کردن دو طرف $p = rx$ در $1/r = b/a \in \mathbb{Q}$ نتیجه می‌شود:
$$
x = \left(\frac{1}{r}\right)(rx) = \left(\frac{b}{a}\right)\left(\frac{u}{v}\right) = \frac{bu}{av}.
$$
چون $bu \in \mathbb{Z}$ و $av \in \mathbb{Z}$ با $av \neq 0$ است، داریم $x \in \mathbb{Q}$ که با ($H2$) تناقض دارد. پس $rx$ گنگ است و ($G$) ثابت می‌شود. $\blacksquare$
:::

::::

:::::

:::pitfall[خطاهای رایج و حالت‌های مرزی]
1. **از قلم انداختن $r \neq 0$ در حاصل‌ضرب:** فرض $r \neq 0$ برای گنگ بودن $rx$ ضروری است. هنگامی که $r = 0$ باشد، $rx = 0 \cdot x = 0 \in \mathbb{Q}$ (گزارهٔ ۱.۱۶(الف) در [[field-axioms-and-arithmetic-props|اصول موضوع میدان]]) که گویا است؛ در آن حالت $a = 0$ است و $1/r$ وجود ندارد. در مقابل، $r + x$ حتی در حالت $r = 0$ نیز گنگ می‌ماند، زیرا $0 + x = x \notin \mathbb{Q}$.
2. **پنداشتن بستار $\mathbb{R} \setminus \mathbb{Q}$ تحت جمع یا ضرب:** برخلاف $\mathbb{Q}$، مجموعهٔ اعداد گنگ تحت عمل‌های حسابی بسته نیست. اگر $x = \sqrt{2}$ ([[theorem-irrationality-of-sqrt2|قضیهٔ گنگ بودن جذر دو]]) و $y = -\sqrt{2}$ را بگیریم، هر دو عدد گنگ هستند، اما $x + y = 0 \in \mathbb{Q}$ و $xy = -2 \in \mathbb{Q}$ گویا هستند.
:::

:::remark[نگرش کلان و پیوندها]
از آنجا که $\mathbb{Q}$ زیرمیدانی از $\mathbb{R}$ است ([[real-field-existence-theorem|قضیهٔ وجود میدان حقیقی]])، برای هر $r \in \mathbb{Q} \setminus \{0\}$ ثابت، انتقال $T_r(t) = r + t$ و تجانس $M_r(t) = rt$ تناظرهای دوسویی $\mathbb{R} \to \mathbb{R}$ هستند که $\mathbb{Q}$ را بر $\mathbb{Q}$ می‌نگارند. هر تناظر دوسویی که زیرمجموعه‌ای را بر خودش بنگارد، ناگزیر متمم آن یعنی $\mathbb{R} \setminus \mathbb{Q}$ را نیز بر $\mathbb{R} \setminus \mathbb{Q}$ می‌نگارد. این تمرین همچنین به‌محض یافتن یک عدد گنگ (مانند $\sqrt{2}$)، بی‌شمار عدد گنگ دیگر تولید می‌کند.
:::
