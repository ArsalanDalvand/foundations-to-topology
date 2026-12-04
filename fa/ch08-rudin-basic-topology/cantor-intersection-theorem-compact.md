---
uid: MK-F0J9V6
kind: assertion
subtype: theorem
slug: cantor-intersection-theorem-compact
status: canonical
schema_version: 2.0.0
lang: fa
translation_role: translation
translation_status: synced
source_lang: en
source_hash: "sha256:30126e463aa2"
translators:
  - process:ai-translator/2.0
title_fa: ۲.۳۶ — قضیهٔ اشتراک کانتور برای مجموعه‌های فشرده
title_en: 2.36 — Cantor Intersection Theorem for Compact Sets (Theorem 2.36)
aliases:
  - قضیهٔ ۲.۳۶ رودین
  - خاصیت اشتراک متناهی برای مجموعه‌های فشرده
  - نتیجهٔ مجموعه‌های فشردهٔ تودرتو
  - Rudin Theorem 2.36
  - Finite Intersection Property for Compact Sets
  - Nested Compact Sets Corollary
slogan_fa: اگر هر اشتراک متناهی از خانواده‌ای از مجموعه‌های فشرده ناتهی باشد، اشتراک کل خانواده ناتهی است
slogan_en: A collection of compact sets with the finite intersection property has nonempty total intersection.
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
  - rudin-pma-3e#Sec2.36:p38
authors:
  - human:arsalan-dalvand
created: '2026-12-03T23:03:31Z'
updated: '2026-12-03T23:03:31Z'
rel_requires:
  - theorem-compact-sets-are-closed
  - closed-subsets-of-compact-sets
  - open-closed-duality-and-arbitrary-unions
tags:
  - فشردگی
  - خاصیت_اشتراک_متناهی
  - اشتراک_کانتور
  - مجموعه‌های_تودرتو
  - رودین
---

:::abstract[پیام محوری و شهود]
دوگان‌سازی تعریف پوشش باز برای **فشردگی** (compactness) از راه متمم‌گیری، **خاصیت اشتراک متناهی** (finite intersection property) را به دست می‌دهد. اگر خانواده‌ای از مجموعه‌های فشرده چنین باشد که اشتراک هر زیرخانوادهٔ متناهی آن ناتهی باشد، آنگاه دست‌کم یک نقطه در همهٔ مجموعه‌های خانواده مشترک است؛ به‌ویژه، اشتراک هر دنبالهٔ نزولی تودرتو از مجموعه‌های فشردهٔ ناتهی، ناتهی است.
:::

---

## ۱. بیان صوری (قضیهٔ ۲.۳۶ رودین)

:::theorem[خاصیت اشتراک متناهی برای مجموعه‌های فشرده]{#statement}
فرض کنید :hyp[$\{K_\alpha\}$ خانواده‌ای از زیرمجموعه‌های فشردهٔ فضای متری $X$ باشد]{#H1} به‌طوری که :hyp[اشتراک هر زیرخانوادهٔ متناهی از $\{K_\alpha\}$ ناتهی باشد]{#H2}. آنگاه :goal[$\bigcap_\alpha K_\alpha$ ناتهی است]{#G} (قضیهٔ ۲.۳۶ رودین، ص. ۳۸).
:::

---

## ۲. چرا شرط فشردگی را نمی‌توان حذف کرد

جایگزینی فشردگی با بسته بودن یا کران‌داری به‌تنهایی حکم قضیه را بر هم می‌زند:

* **بسته اما بی‌کران:** بازه‌های $F_n = [n, \infty)$ ($n \in \mathbb{N}$) در $\mathbb{R}$ بسته‌اند و هر اشتراک متناهی آن‌ها ناتهی است، با این حال $\bigcap_{n=1}^\infty F_n = \emptyset$.
* **کران‌دار اما نابسته:** قطعات (segments) $G_n = (0, 1/n)$ ($n \in \mathbb{N}$) در $\mathbb{R}$ کران‌دارند و هر اشتراک متناهی آن‌ها ناتهی است، با این حال $\bigcap_{n=1}^\infty G_n = \emptyset$.

---

## ۳. برهان صوری قضیهٔ ۲.۳۶

:::::proof[برهان کامل قضیهٔ ۲.۳۶ رودین]{foldable}

::::step[گام ۱: ثابت گرفتن یک مجموعهٔ فشرده و متمم‌گیری]{uses="H1" cites="theorem-compact-sets-are-closed,open-closed-duality-and-arbitrary-unions"}
عضوی مانند $K_1$ از $\{K_\alpha\}$ را ثابت بگیرید و برای هر اندیس $\alpha$ قرار دهید $G_\alpha = K_\alpha^c$.

بنا بر قضیهٔ ۲.۳۴ ([[theorem-compact-sets-are-closed|قضیهٔ بسته بودن مجموعه‌های فشرده]])، هر $K_\alpha$ در $X$ بسته است. پس بنا بر قضیهٔ ۲.۲۳ ([[open-closed-duality-and-arbitrary-unions|دوگانگی باز و بسته و اجتماع‌های دلخواه]])، هر $G_\alpha = K_\alpha^c$ زیرمجموعه‌ای باز از $X$ است.
::::

::::step[گام ۲: فرض خلف تهی بودن اشتراک کل برای ساخت پوشش باز]{uses="H1"}
به برهان خلف فرض می‌کنیم $\bigcap_\alpha K_\alpha = \emptyset$؛ در نتیجه هیچ نقطه‌ای از $K_1$ به همهٔ $K_\alpha$ها تعلق ندارد.

بنابراین برای هر $x \in K_1$، اندیسی مانند $\alpha$ وجود دارد که $x \notin K_\alpha$، یعنی $x \in G_\alpha$. پس مجموعه‌های $\{G_\alpha\}$ یک **پوشش باز** (open cover) برای $K_1$ تشکیل می‌دهند.
::::

::::step[گام ۳: استخراج زیرپوشش متناهی و رسیدن به تناقض]{uses="H1,H2" cites="open-closed-duality-and-arbitrary-unions" proves="G"}
چون $K_1$ فشرده است ($H1$)، تعداد متناهی اندیس $\alpha_1, \dots, \alpha_n$ وجود دارند به‌طوری که
$$
K_1 \subseteq G_{\alpha_1} \cup \dots \cup G_{\alpha_n}.
$$
بنا بر قانون دمورگان (قضیهٔ ۲.۲۲، [[open-closed-duality-and-arbitrary-unions|دوگانگی باز و بسته و اجتماع‌های دلخواه]])، داریم $G_{\alpha_1} \cup \dots \cup G_{\alpha_n} = (K_{\alpha_1} \cap \dots \cap K_{\alpha_n})^c$. بنابراین
$$
K_1 \cap K_{\alpha_1} \cap \dots \cap K_{\alpha_n} = \emptyset,
$$
که با فرض ($H2$) در تناقض است. پس $\bigcap_\alpha K_\alpha$ ناتهی است و ($G$) ثابت می‌شود. $\blacksquare$
::::

:::::

---

## ۴. نتیجه: مجموعه‌های فشردهٔ ناتهی و تودرتو (رودین، ص. ۳۸)

:::corollary[دنبالهٔ تودرتو از مجموعه‌های فشردهٔ ناتهی]{#cor-nested-compact}
اگر $\{K_n\}$ دنباله‌ای از مجموعه‌های فشردهٔ ناتهی باشد به‌طوری که $K_n \supseteq K_{n+1}$ ($n = 1, 2, 3, \dots$)، آنگاه $\bigcap_{n=1}^\infty K_n$ تهی نیست (نتیجهٔ قضیهٔ ۲.۳۶ رودین، ص. ۳۸).
:::

:::::proof[برهان نتیجهٔ مجموعه‌های فشردهٔ تودرتو]{foldable}

::::step[گام ۱: بررسی خاصیت اشتراک متناهی]{uses="H1"}
فرض کنید $K_{n_1}, \dots, K_{n_m}$ زیرخانوادهٔ متناهی دلخواهی از $\{K_n\}$ باشد و قرار دهید $N = \max\{n_1, \dots, n_m\}$. از آنجا که برای همهٔ $n$ها داریم $K_n \supseteq K_{n+1}$، نتیجه می‌شود
$$
K_{n_1} \cap \dots \cap K_{n_m} = K_N,
$$
که بنا بر فرض ناتهی است. با اعمال قضیهٔ ۲.۳۶ بلافاصله نتیجه می‌شود $\bigcap_{n=1}^\infty K_n \neq \emptyset$. $\blacksquare$
::::

:::::
