---
uid: MK-9P13VQ
kind: assertion
subtype: theorem
slug: closed-subsets-of-compact-sets
status: canonical
schema_version: 2.0.0
lang: fa
translation_role: translation
translation_status: synced
source_lang: en
source_hash: "sha256:f512a0426056"
translators:
  - process:ai-translator/2.0
title_fa: ۲.۳۵ — فشرده بودن زیرمجموعه‌های بسته از مجموعهٔ فشرده
title_en: 2.35 — Closed Subsets of Compact Sets Are Compact (Theorem 2.35)
aliases:
  - قضیهٔ ۲.۳۵ رودین
  - نتیجهٔ قضیهٔ ۲.۳۵ رودین
  - Rudin Theorem 2.35
  - Corollary to Rudin Theorem 2.35
slogan_fa: هر زیرمجموعهٔ بسته از یک مجموعهٔ فشرده خود فشرده است و اشتراک بسته و فشرده نیز فشرده است
slogan_en: Every closed subset of a compact set is compact, and the intersection of a closed set with a compact set is compact.
msc_primary: '54D30'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: analyze
bloom_knowledge: conceptual
dok: 3
verification_tier: L0_schema
sources:
  - rudin-pma-3e#Sec2.35:p37-38
authors:
  - human:arsalan-dalvand
created: '2026-12-03T23:03:31Z'
updated: '2026-12-03T23:03:31Z'
rel_requires:
  - theorem-compact-sets-are-closed
  - open-closed-duality-and-arbitrary-unions
tags:
  - فشردگی
  - مجموعه_بسته
  - خاصیت_ارثی
  - رودین
---

:::abstract[پیام محوری و شهود]
**فشردگی** (compactness) به هر زیرمجموعهٔ بسته به ارث می‌رسد: هر **پوشش باز** (open cover) از زیرمجموعهٔ بستهٔ $F \subseteq K$ را می‌توان صرفاً با افزودن تک‌مجموعهٔ باز $F^c$ به یک پوشش باز برای کل مجموعهٔ فشردهٔ $K$ گسترش داد. ترکیب این قضیه با قضیهٔ ۲.۳۴ بلافاصله نشان می‌دهد که اشتراک هر مجموعهٔ بسته با یک مجموعهٔ فشرده همواره فشرده است.
:::

---

## ۱. بیان صوری (قضیهٔ ۲.۳۵ رودین)

:::theorem[زیرمجموعه‌های بسته از مجموعه‌های فشرده، فشرده‌اند]{#statement}
فرض کنید :hyp[$X$ یک فضای متری و $F \subseteq K \subseteq X$ باشد]{#H1}، :hyp[$F$ نسبت به $X$ بسته باشد]{#H2} و :hyp[$K$ فشرده باشد]{#H3}. آنگاه :goal[$F$ فشرده است]{#G} (قضیهٔ ۲.۳۵ رودین، ص. ۳۷).
:::

---

## ۲. برهان صوری قضیهٔ ۲.۳۵

:::::proof[برهان کامل قضیهٔ ۲.۳۵ رودین]{foldable}

::::step[گام ۱: گسترش پوشش باز F به پوشش باز K]{uses="H1,H2" cites="open-closed-duality-and-arbitrary-unions"}
فرض کنید $\{V_\alpha\}$ یک پوشش باز برای $F$ در $X$ باشد. چون $F$ نسبت به $X$ بسته است ($H2$)، متمم آن $F^c$ بنا بر قضیهٔ ۲.۲۳ ([[open-closed-duality-and-arbitrary-unions|دوگانگی باز و بسته و اجتماع‌های دلخواه]]) در $X$ باز است.

با افزودن $F^c$ به $\{V_\alpha\}$، خانوادهٔ $\Omega = \{V_\alpha\} \cup \{F^c\}$ از زیرمجموعه‌های باز $X$ پدید می‌آید. از آنجا که $F \cup F^c = X \supseteq K$، خانوادهٔ $\Omega$ یک پوشش باز برای $K$ است.
::::

::::step[گام ۲: استخراج زیرپوشش متناهی برای K]{uses="H1,H3" cites="open-covers-and-compact-sets"}
چون $K$ فشرده است ($H3$)، زیرخانوادهٔ متناهی $\Phi$ از $\Omega$ وجود دارد که $K$ را می‌پوشاند. از آنجا که $F \subseteq K$ ($H1$)، خانوادهٔ $\Phi$ مجموعهٔ $F$ را نیز می‌پوشاند.
::::

::::step[گام ۳: حذف متمم در صورت حضور در زیرپوشش]{uses="H1,H2,H3" proves="G"}
اگر $F^c$ عضوی از $\Phi$ باشد، می‌توانیم $F^c$ را از $\Phi$ حذف کنیم و همچنان یک پوشش باز برای $F$ داشته باشیم؛ زیرا $F \cap F^c = \emptyset$ (هیچ نقطه‌ای از $F$ توسط $F^c$ پوشانده نشده است).

بنابراین یک زیرخانوادهٔ متناهی از $\{V_\alpha\}$ مجموعهٔ $F$ را می‌پوشاند. پس $F$ فشرده است و ($G$) ثابت می‌شود. $\blacksquare$
::::

:::::

---

## ۳. نتیجه: اشتراک مجموعهٔ بسته و مجموعهٔ فشرده (رودین، ص. ۳۸)

:::corollary[اشتراک یک مجموعهٔ بسته و یک مجموعهٔ فشرده]{#cor-closed-cap-compact}
اگر در فضای متری $X$، مجموعهٔ $F$ بسته و مجموعهٔ $K$ فشرده باشد، آنگاه $F \cap K$ فشرده است (نتیجهٔ قضیهٔ ۲.۳۵ رودین، ص. ۳۸).
:::

:::::proof[برهان کامل نتیجه]{foldable}

::::step[گام ۱: نشان دادن اینکه اشتراک زیرمجموعه‌ای بسته از K است]{cites="theorem-compact-sets-are-closed,open-closed-duality-and-arbitrary-unions"}
بنا بر قضیهٔ ۲.۳۴ ([[theorem-compact-sets-are-closed|قضیهٔ بسته بودن مجموعه‌های فشرده]])، $K$ بسته است. بنا بر قضیهٔ ۲.۲۴(ب) ([[open-closed-duality-and-arbitrary-unions|دوگانگی باز و بسته و اجتماع‌های دلخواه]])، اشتراک $F \cap K$ دو مجموعهٔ بسته نیز بسته است.

چون $F \cap K \subseteq K$ و $K$ فشرده است، قضیهٔ ۲.۳۵ نشان می‌دهد که $F \cap K$ فشرده است. $\blacksquare$
::::

:::::
