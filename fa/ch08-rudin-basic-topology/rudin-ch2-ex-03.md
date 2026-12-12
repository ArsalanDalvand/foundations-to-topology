---
uid: MK-60CDRF
kind: problem
subtype: university_proof
slug: rudin-ch2-ex-03
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:60050f1a2681"
translators:
  - "process:ai-translator/2.0"
title_fa: 'تمرین ۲.۳ رودین — وجود اعداد متعالی حقیقی'
title_en: 'Rudin Exercise 2.3 — Existence of Real Transcendental Numbers'
aliases:
  - تمرین ۳ فصل ۲ رودین
slogan_fa: 'چون اعداد جبری شمارا و اعداد حقیقی ناشمارا هستند، ناگزیر اعداد متعالی حقیقی وجود دارند'
slogan_en: 'Because algebraic numbers are countable and R is uncountable, real transcendental numbers must exist.'
msc_primary: '03E10'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: apply
bloom_knowledge: procedural
dok: 2
answer_type: proof
sources:
  - 'rudin-pma-3e#Ch2.Ex3:p43'
authors:
  - 'human:arsalan-dalvand'
created: '2026-12-04T15:15:00Z'
updated: '2026-12-04T15:15:00Z'
rel_requires:
  - rudin-ch2-ex-02
  - theorem-uncountability-of-perfect-sets
  - countable-sets-and-infinite-subsets
rel_applies_theorem:
  - theorem-uncountability-of-perfect-sets
rel_uses_technique:
  - strategy-reexpressing-negations-and-contradiction
tags:
  - عدد_متعالی
  - عدد_جبری
  - ناشمارایی
  - کاردینالیتی
  - رودین
---

:::question[تمرین ۲.۳ — وجود اعداد متعالی حقیقی]{#problem}
ثابت کنید :goal[اعداد حقیقی‌ای وجود دارند که جبری نیستند]{#G}.
:::

:::hint[راهنمایی ۱: صورت‌بندی و چیدمان]{#tier-1 tier=1 foldable}
فرض کنید $\mathcal{A} \subseteq \mathbb{C}$ مجموعهٔ همهٔ اعداد مختلط جبری باشد، و زیرمجموعهٔ $\mathcal{A}_{\mathbb{R}} = \mathcal{A} \cap \mathbb{R}$ شامل همهٔ اعداد جبری حقیقی را در نظر بگیرید. عدد اصلی (کاردینال) مجموعهٔ $\mathcal{A}_{\mathbb{R}}$ چیست؟
:::

:::hint[راهنمایی ۲: ایدهٔ کلیدی و ابزارها]{#tier-2 tier=2 foldable}
شمارا بودن $\mathcal{A}$ از [[rudin-ch2-ex-02|تمرین ۲.۲ رودین]] (به همراه قضیهٔ ۲.۸ رودین دربارهٔ زیرمجموعه‌های مجموعه‌های شمارا، [[countable-sets-and-infinite-subsets|مجموعه‌های شمارا و زیرمجموعه‌های نامتناهی]]) را در نظر بگیرید. آن را با ناشمارا بودن $\mathbb{R}$ از نتیجهٔ قضیهٔ ۲.۴۳ رودین ([[theorem-uncountability-of-perfect-sets|قضیهٔ ناشمارا بودن مجموعه‌های کامل ناتهی]]) ترکیب کنید.
:::

:::hint[راهنمایی ۳: اسکلت برهان]{#tier-3 tier=3 foldable}
1. توجه کنید که $\mathcal{A}_{\mathbb{R}} \subseteq \mathcal{A}$ بنا بر تمرین ۲.۲ و قضیهٔ ۲.۸ رودین شمارا (و به ویژه حداکثر شمارا) است.
2. یادآوری کنید که $\mathbb{R}$ بنا بر نتیجهٔ قضیهٔ ۲.۴۳ رودین ناشمارا است.
3. با برهان خلف استدلال کنید: اگر $\mathbb{R} \setminus \mathcal{A}_{\mathbb{R}} = \emptyset$ بود، آنگاه $\mathbb{R} = \mathcal{A}_{\mathbb{R}}$ و در نتیجه $\mathbb{R}$ شمارا می‌شد که تناقض است.
:::

:::::solution[راه‌حل کامل و استوار]{#solution foldable}

:::tip[جرقهٔ کلیدی]
اعداد جبری حقیقی زیرمجموعه‌ای شمارا از $\mathbb{R}$ می‌سازند، حال آنکه خود $\mathbb{R}$ ناشمارا است. چون یک مجموعهٔ شمارا نمی‌تواند مجموعهٔ ناشمارا را بپوشاند، ناگزیر اعداد حقیقی غیراجبری وجود دارند.
:::

::::proof[مقایسهٔ شمارایی میان اعداد جبری حقیقی و R]

:::step[گام ۱: شمارا بودن اعداد جبری حقیقی]{cites="rudin-ch2-ex-02,countable-sets-and-infinite-subsets"}
فرض کنید $\mathcal{A} \subseteq \mathbb{C}$ مجموعهٔ همهٔ اعداد مختلط جبری و $\mathcal{A}_{\mathbb{R}} = \mathcal{A} \cap \mathbb{R}$ مجموعهٔ همهٔ اعداد جبری حقیقی باشد. بنا بر تمرین ۲.۲ ([[rudin-ch2-ex-02|تمرین ۲.۲ رودین]])، $\mathcal{A}$ شمارا است. چون $\mathcal{A}_{\mathbb{R}} \subseteq \mathcal{A}$ و هر زیرمجموعه از یک مجموعهٔ شمارا، حداکثر شمارا است (قضیهٔ ۲.۸ رودین، [[countable-sets-and-infinite-subsets|مجموعه‌های شمارا و زیرمجموعه‌های نامتناهی]])، $\mathcal{A}_{\mathbb{R}}$ حداکثر شمارا است (در واقع شمارا است، زیرا $\mathbb{Z} \subseteq \mathcal{A}_{\mathbb{R}}$).
:::

:::step[گام ۲: ناشمارا بودن R]{cites="theorem-uncountability-of-perfect-sets"}
بنا بر نتیجهٔ قضیهٔ ۲.۴۳ رودین ([[theorem-uncountability-of-perfect-sets|قضیهٔ ناشمارا بودن مجموعه‌های کامل ناتهی]])، هر بازهٔ بستهٔ ناتباهیدهٔ $[a, b] \subseteq \mathbb{R}$ ($a < b$) ناشمارا است، و بنابراین خودِ $\mathbb{R}$ نیز ناشمارا است.
:::

:::step[گام ۳: برهان خلف و نتیجهٔ وجود عدد متعالی حقیقی]{proves="G" cites="strategy-reexpressing-negations-and-contradiction"}
به برهان خلف فرض می‌کنیم هر عدد حقیقی جبری باشد؛ یعنی $\mathbb{R} \setminus \mathcal{A}_{\mathbb{R}} = \emptyset$. از آنجا که بنا بر تعریف $\mathcal{A}_{\mathbb{R}} \subseteq \mathbb{R}$ است، این فرض نتیجه می‌دهد:
$$
\mathbb{R} = \mathcal{A}_{\mathbb{R}}.
$$
بنا بر گام ۱، آنگاه $\mathbb{R}$ شمارا خواهد بود که با گام ۲ در تناقض است. بنابراین $\mathbb{R} \setminus \mathcal{A}_{\mathbb{R}} \neq \emptyset$ است: دست‌کم یک عدد حقیقی $x \in \mathbb{R}$ وجود دارد که جبری نیست و ($G$) ثابت می‌شود. $\blacksquare$
:::

::::

:::::

:::pitfall[خطاهای رایج و حالت‌های مرزی]
1. **نتیجه گرفتنِ وجود اعداد غیراجبری *مختلط* به جای حقیقی:** صورت تمرین صریحاً وجود اعداد *حقیقی* غیراجبری را می‌پرسد. در نظر گرفتن اشتراک $\mathcal{A}_{\mathbb{R}} = \mathcal{A} \cap \mathbb{R}$ و مقایسهٔ آن با $\mathbb{R}$ تضمین می‌کند که شاهدِ غیراجبری در $\mathbb{R}$ قرار دارد و نه صرفاً در $\mathbb{C} \setminus \mathbb{R}$.
2. **پنداشتن اینکه این برهان عدد متعالی مشخصی را معرفی می‌کند:** این استدلال کاردینالی وجود را به شیوه‌ای غیرساختاری ثابت می‌کند. هیچ عدد متعالی معینی (مانند $e$ یا $\pi$ که اثبات متعالی بودنشان نیازمند برهان‌های ژرف تحلیلیِ هرمیت و لیندمان است) معرفی نمی‌شود.
3. **خلط «ناشمارا» با «ناتهی بودن متمم» به طور کلی:** اگر $A \subseteq B$ باشد و $A$ شمارا ولی $B$ ناشمارا باشد، نه‌تنها $B \setminus A$ ناتهی است، بلکه $B \setminus A$ خود ناشمارا است (وگرنه $B = A \cup (B \setminus A)$ حداکثر شمارا می‌شد).
:::

:::remark[نگرش کلان و پیوندها]
اعداد حقیقی (و مختلط) غیراجبری را **عدد متعالی** می‌نامند. ژوزف لیوویل در سال ۱۸۴۴ نخستین ساختار صریح اعداد متعالی (مانند $\sum_{k=1}^\infty 10^{-k!}$) را با کران‌های تقریب دیوفانتی ارائه کرد. سی سال بعد، گئورگ کانتور متوجه همین برهان کاردینالیِ کوتاه شد: نه‌تنها اعداد متعالی حقیقی وجود دارند، بلکه تقریباً همهٔ اعداد حقیقی (مجموعه‌ای ناشمارا که متمم آن تنها شمارا است) متعالی هستند. برای استدلال مشابه دربارهٔ $\mathbb{R} \setminus \mathbb{Q}$ نگاه کنید به [[rudin-ch2-ex-04|تمرین ۲.۴ رودین]].
:::
