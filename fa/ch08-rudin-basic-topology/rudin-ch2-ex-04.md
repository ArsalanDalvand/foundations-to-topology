---
uid: MK-NX9406
kind: problem
subtype: university_proof
slug: rudin-ch2-ex-04
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:e82267e858c8"
translators:
  - "process:ai-translator/2.0"
title_fa: 'تمرین ۲.۴ رودین — ناشمارا بودن مجموعهٔ اعداد گنگ'
title_en: 'Rudin Exercise 2.4 — Uncountability of the Set of Irrational Real Numbers'
aliases:
  - تمرین ۴ فصل ۲ رودین
slogan_fa: 'مجموعهٔ اعداد گنگ حقیقی ناشمارا است، زیرا در غیر این صورت اجتماع آن با اعداد گویا مجموعهٔ اعداد حقیقی را شمارا می‌کرد'
slogan_en: 'The set of irrational real numbers is uncountable; otherwise R = Q U (R \ Q) would be countable.'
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
  - 'rudin-pma-3e#Ch2.Ex4:p43'
authors:
  - 'human:arsalan-dalvand'
created: '2026-12-04T15:15:00Z'
updated: '2026-12-04T15:15:00Z'
rel_requires:
  - countable-union-and-countability-of-q
  - theorem-uncountability-of-perfect-sets
  - rudin-countability-bridge
rel_applies_theorem:
  - theorem-uncountability-of-perfect-sets
rel_uses_technique:
  - strategy-reexpressing-negations-and-contradiction
tags:
  - عدد_گنگ
  - ناشمارایی
  - اجتماع_شمارا
  - کاردینالیتی
  - رودین
---

:::question[تمرین ۲.۴ — ناشمارا بودن مجموعهٔ اعداد گنگ]{#problem}
:goal[آیا مجموعهٔ همهٔ اعداد حقیقیِ گنگ شمارا است؟]{#G}
:::

:::hint[راهنمایی ۱: صورت‌بندی و چیدمان]{#tier-1 tier=1 foldable}
هر عدد حقیقی یا گویا است یا گنگ؛ پس $\mathbb{R} = \mathbb{Q} \cup (\mathbb{R} \setminus \mathbb{Q})$. شمارایی $\mathbb{Q}$ و ناشمارایی $\mathbb{R}$ را از پیش می‌دانید.
:::

:::hint[راهنمایی ۲: ایدهٔ کلیدی و ابزارها]{#tier-2 tier=2 foldable}
از [[strategy-reexpressing-negations-and-contradiction|برهان خلف]] استفاده کنید: اگر $\mathbb{R} \setminus \mathbb{Q}$ شمارا (یا حتی متناهی) می‌بود، قضیهٔ ۲.۱۲ رودین ([[countable-union-and-countability-of-q|اجتماع شمارا و شمارا بودن گویاها]]) دربارهٔ $\mathbb{R} = \mathbb{Q} \cup (\mathbb{R} \setminus \mathbb{Q})$ چه نتیجه‌ای می‌داد؟ این نتیجه را با نتیجهٔ قضیهٔ ۲.۴۳ رودین ([[theorem-uncountability-of-perfect-sets|قضیهٔ ناشمارا بودن مجموعه‌های کامل ناتهی]]) مقایسه کنید.
:::

:::hint[راهنمایی ۳: اسکلت برهان]{#tier-3 tier=3 foldable}
1. پاسخ را صریح بیان کنید: **خیر**، مجموعهٔ $I = \mathbb{R} \setminus \mathbb{Q}$ شامل همهٔ اعداد حقیقی گنگ **ناشمارا** است.
2. به برهان خلف فرض کنید $I$ شمارا (یا متناهی، یعنی حداکثر شمارا) باشد.
3. از آنجا که $\mathbb{Q}$ شمارا است (نتیجهٔ قضیهٔ ۲.۱۳ رودین)، مجموعهٔ $\mathbb{R} = \mathbb{Q} \cup I$ اجتماع دو مجموعهٔ حداکثر شمارا است و بنا بر نتیجهٔ قضیهٔ ۲.۱۲ رودین حداکثر شمارا می‌شود.
4. این نتیجه با ناشمارا بودن $\mathbb{R}$ (نتیجهٔ قضیهٔ ۲.۴۳ رودین) در تناقض است.
:::

:::::solution[راه‌حل کامل و استوار]{#solution foldable}

**پاسخ:** **خیر.** مجموعهٔ $I = \mathbb{R} \setminus \mathbb{Q}$ شامل همهٔ اعداد حقیقی گنگ **ناشمارا** است.

:::tip[جرقهٔ کلیدی]
چون $\mathbb{R} = \mathbb{Q} \cup (\mathbb{R} \setminus \mathbb{Q})$ و $\mathbb{Q}$ شمارا است، شمارا بودن گنگ‌ها باعث می‌شد $\mathbb{R}$ حداکثر شمارا باشد. این نتیجه با ناشمارا بودن $\mathbb{R}$ در تناقض است.
:::

::::proof[برهان خلف از راه اجتماع شمارا]

:::step[گام ۱: افراز R به گویاها و گنگ‌ها]{}
فرض کنید $I = \mathbb{R} \setminus \mathbb{Q}$ مجموعهٔ همهٔ اعداد حقیقی گنگ باشد. بنا بر تعریف تفاضل مجموعه‌ها، هر عدد حقیقی یا در $\mathbb{Q}$ است یا در $I$، بنابراین
$$
\mathbb{R} = \mathbb{Q} \cup I.
$$
:::

:::step[گام ۲: فرض حداکثر شمارا بودن I و کاربرد قضیهٔ ۲.۱۲]{cites="countable-union-and-countability-of-q,rudin-countability-bridge,strategy-reexpressing-negations-and-contradiction"}
به برهان خلف فرض می‌کنیم $I$ شمارا (یا به طور کلی‌تر، حداکثر شمارا) باشد. بنا بر نتیجهٔ قضیهٔ ۲.۱۳ رودین ([[countable-union-and-countability-of-q|اجتماع شمارا و شمارا بودن گویاها]])، مجموعهٔ $\mathbb{Q}$ اعداد گویا شمارا است.

اجتماع $\mathbb{Q} \cup I$ را به صورت اجتماع شمارای $\bigcup_{n=1}^{\infty} E_n$ با $E_1 = \mathbb{Q}$ و $E_n = I$ برای هر $n \ge 2$ در نظر بگیرید. چون هر $E_n$ حداکثر شمارا است، نتیجهٔ قضیهٔ ۲.۱۲ رودین ([[countable-union-and-countability-of-q|اجتماع شمارا و شمارا بودن گویاها]]، [[rudin-countability-bridge|پل شمارایی رودین]]) نتیجه می‌دهد که $\mathbb{R} = \mathbb{Q} \cup I$ حداکثر شمارا باشد.
:::

:::step[گام ۳: تناقض با ناشمارا بودن R]{proves="G" cites="theorem-uncountability-of-perfect-sets"}
بنا بر نتیجهٔ قضیهٔ ۲.۴۳ رودین ([[theorem-uncountability-of-perfect-sets|قضیهٔ ناشمارا بودن مجموعه‌های کامل ناتهی]])، $\mathbb{R}$ ناشمارا است؛ یعنی $\mathbb{R}$ نه متناهی است و نه شمارا. این با گام ۲ در تناقض است. پس فرض شمارا (یا متناهی) بودن $I$ نادرست است و $I = \mathbb{R} \setminus \mathbb{Q}$ ناشمارا است؛ که پاسخ ($G$) را ثابت می‌کند. $\blacksquare$
:::

::::

:::::

:::pitfall[خطاهای رایج و حالت‌های مرزی]
1. **فراموش کردن منتفی کردن متناهی بودن $I$:** در قرارداد رودین (تعریف ۲.۴، [[rudin-countability-bridge|پل شمارایی رودین]])، «ناشمارا نبودن» یا «شمارا نبودن» به معنای دقیقِ کلمه اجازه می‌دهد مجموعه یا *متناهی* باشد یا *ناشمارا*. در نظر گرفتن فرض «حداکثر شمارا» (یا اشاره به اینکه $I$ شامل $\{\sqrt{2} + n : n \in \mathbb{Z}\}$ و لذا نامتناهی است) حالت متناهی بودن را به‌طور کامل کنار می‌گذارد.
2. **پنداشتن هم‌اندازه بودن $\mathbb{Q}$ و $\mathbb{R} \setminus \mathbb{Q}$ به سبب چگال بودن هر دو در $\mathbb{R}$:** هر دو مجموعهٔ $\mathbb{Q}$ و $\mathbb{R} \setminus \mathbb{Q}$ در $\mathbb{R}$ چگال هستند، اما $\mathbb{Q}$ شمارا و $\mathbb{R} \setminus \mathbb{Q}$ ناشمارا است. چگالی توپولوژیک، عدد اصلی (کاردینال) مجموعه را تعیین نمی‌کند.
3. **خلط «ناشمارا» با «شامل همهٔ اعداد حقیقی بودن»:** حذف یک زیرمجموعهٔ شمارا ($\mathbb{Q}$) از یک مجموعهٔ ناشمارا ($\mathbb{R}$) همواره باقی‌مانده‌ای ناشمارا بر جا می‌گذارد، حتی اگر بی‌شمار نقطه حذف شده باشد.
:::

:::remark[نگرش کلان و پیوندها]
این استدلال یک اصل کلی کاردینالیتی را نشان می‌دهد: اگر $X$ ناشمارا و $A \subseteq X$ حداکثر شمارا باشد، آنگاه $X \setminus A$ ناگزیر ناشمارا است. هر دو تمرین [[rudin-ch2-ex-03|تمرین ۲.۳ رودین]] ($X = \mathbb{R}$، $A = \mathcal{A}_{\mathbb{R}}$) و تمرین حاضر ($X = \mathbb{R}$، $A = \mathbb{Q}$) مصداق همین سازوکار هستند. در نظریهٔ اندازه، این مشاهده ژرف‌تر می‌شود: مجموعهٔ $\mathbb{Q}$ دارای اندازهٔ لبگ صفر است و اعداد گنگ تمام طول هر بازه را حمل می‌کنند.
:::
