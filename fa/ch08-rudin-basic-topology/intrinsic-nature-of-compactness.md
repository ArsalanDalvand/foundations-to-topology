---
uid: MK-QJ9DRE
kind: assertion
subtype: theorem
slug: intrinsic-nature-of-compactness
status: canonical
schema_version: 2.0.0
lang: fa
translation_role: translation
translation_status: synced
source_lang: en
source_hash: "sha256:363a23d1ee51"
translators:
  - process:ai-translator/2.0
title_fa: ۲.۳۳ — ذاتی بودن خاصیت فشردگی نسبت به فضای دربرگیرنده
title_en: 2.33 — Intrinsic Nature of Compactness (Theorem 2.33)
aliases:
  - قضیهٔ ۲.۳۳ رودین
  - ذاتی بودن فشردگی
  - Rudin Theorem 2.33
  - Compactness Is Intrinsic
slogan_fa: فشردگی یک زیرمجموعه به فضای دربرگیرنده وابسته نیست و در زیرفضا و فضای کل هم‌ارز است
slogan_en: Compactness of a subset does not depend on the ambient metric space in which it is embedded.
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
  - rudin-pma-3e#Sec2.33:p37
authors:
  - human:arsalan-dalvand
created: '2026-12-03T23:03:30Z'
updated: '2026-12-03T23:03:30Z'
rel_requires:
  - open-covers-and-compact-sets
  - relative-openness-in-subspaces
tags:
  - فشردگی
  - خاصیت_ذاتی
  - توپولوژی_زیرفضا
  - فضای_متری
  - رودین
---

:::abstract[پیام محوری و شهود]
برخلاف باز بودن و بسته بودن که به فضای متری دربرگیرنده وابسته‌اند، **فشردگی** (compactness) یک خاصیت ذاتی (intrinsic) است. قضیهٔ ۲.۳۳ رودین ثابت می‌کند که فشرده بودن مجموعهٔ $K$ با گذر میان فضای دربرگیرندهٔ $X$ و هر زیرفضای میانی $Y$ شامل $K$ هیچ تغییری نمی‌کند.
:::

---

## ۱. بیان صوری (قضیهٔ ۲.۳۳ رودین)

برای بیان دقیق قضیه، رودین اصطلاحی موقت معرفی می‌کند (ص. ۳۶): برای زیرمجموعهٔ $K$ از فضای متری $X$، می‌گوییم $K$ **نسبت به $X$ فشرده** است هرگاه هر پوشش $K$ توسط زیرمجموعه‌های باز $X$ دارای یک زیرپوشش متناهی باشد (تعریف ۲.۳۲، [[open-covers-and-compact-sets|پوشش‌های باز و مجموعه‌های فشرده]]).

:::theorem[ذاتی بودن خاصیت فشردگی]{#statement}
فرض کنید :hyp[$X$ یک فضای متری باشد]{#H1} و :hyp[$K \subseteq Y \subseteq X$]{#H2}. آنگاه :goal[$K$ نسبت به $X$ فشرده است اگر و تنها اگر $K$ نسبت به $Y$ فشرده باشد]{#G} (قضیهٔ ۲.۳۳ رودین، ص. ۳۷).
:::

---

## ۲. چرا سخن گفتن از «فضاهای متری فشرده» معنادار است

همان‌گونه که رودین بلافاصله پس از قضیهٔ ۲.۳۳ (ص. ۳۷) یادآور می‌شود، این نتیجه به ما اجازه می‌دهد مجموعه‌های فشرده را مستقلاً به‌عنوان فضاهای متری در نظر بگیریم، بی‌آنکه به هیچ فضای دربرگیرنده‌ای توجه کنیم.

در مقابل، باز بودن و بسته بودن خاصیت‌هایی نسبی هستند ([[relative-openness-in-subspaces|باز بودن نسبی در زیرفضاها]]). هر فضای متری $X$ هم زیرمجموعهٔ باز خود و هم زیرمجموعهٔ بستهٔ خود است؛ بنابراین سخن گفتن از «فضاهای باز» یا «فضاهای بسته» معنای چندانی ندارد. اما چون فشردگی خاصیتی ذاتی است، مفهوم **فضای متری فشرده** (compact metric space) کاملاً معنادار است.

---

## ۳. برهان صوری (قضیهٔ ۲.۳۳ رودین)

:::::proof[برهان کامل قضیهٔ ۲.۳۳ رودین]{foldable}

::::step[گام ۱: ارتقای پوشش باز نسبی در Y به پوشش باز در X]{uses="H1,H2" cites="relative-openness-in-subspaces"}
فرض کنید $K$ نسبت به $X$ فشرده باشد و $\{V_\alpha\}$ خانواده‌ای از مجموعه‌های نسبتاً باز در $Y$ باشد به‌طوری که $K \subseteq \bigcup_\alpha V_\alpha$.

بنا بر قضیهٔ ۲.۳۰ ([[relative-openness-in-subspaces|باز بودن نسبی در زیرفضاها]])، مجموعه‌هایی مانند $G_\alpha$ وجود دارند که نسبت به $X$ بازند و برای هر $\alpha$ داریم $V_\alpha = Y \cap G_\alpha$.
::::

::::step[گام ۲: استخراج زیرپوشش متناهی در X و تحدید آن به Y]{uses="H1,H2" cites="open-covers-and-compact-sets"}
چون برای هر $\alpha$ داریم $V_\alpha \subseteq G_\alpha$، خانوادهٔ $\{G_\alpha\}$ یک پوشش باز برای $K$ در $X$ است. از آنجا که $K$ نسبت به $X$ فشرده است، تعداد متناهی اندیس $\alpha_1, \dots, \alpha_n$ وجود دارند که
$$
K \subseteq G_{\alpha_1} \cup \dots \cup G_{\alpha_n}.
$$
چون $K \subseteq Y$ ($H2$)، با اشتراک گرفتن از طرفین با $Y$ نتیجه می‌گیریم:
$$
K \subseteq V_{\alpha_1} \cup \dots \cup V_{\alpha_n}.
$$
این نشان می‌دهد که $K$ نسبت به $Y$ فشرده است.

:::warrant[چرا شمول در اجتماع Gها، شمول در اجتماع Vها را نتیجه می‌دهد؟]
برای هر $x \in K$، هم $x \in Y$ (به‌دلیل $K \subseteq Y$) و هم برای اندیسی $i \in \{1, \dots, n\}$ داریم $x \in G_{\alpha_i}$. پس $x \in Y \cap G_{\alpha_i} = V_{\alpha_i}$.
:::
::::

::::step[گام ۳: اثبات جهت عکس با تحدید پوشش‌ها به Y]{uses="H1,H2" cites="relative-openness-in-subspaces" proves="G"}
بالعکس، فرض کنید $K$ نسبت به $Y$ فشرده باشد، $\{G_\alpha\}$ خانواده‌ای از زیرمجموعه‌های باز $X$ باشد که $K$ را می‌پوشاند، و برای هر $\alpha$ قرار دهیم $V_\alpha = Y \cap G_\alpha$.

بنا بر قضیهٔ ۲.۳۰، هر $V_\alpha$ نسبت به $Y$ باز است و چون $K \subseteq Y$، خانوادهٔ $\{V_\alpha\}$ مجموعهٔ $K$ را می‌پوشاند. از فشردگی $K$ نسبت به $Y$ نتیجه می‌شود اندیس‌های متناهی $\alpha_1, \dots, \alpha_n$ وجود دارند به‌طوری که
$$
K \subseteq V_{\alpha_1} \cup \dots \cup V_{\alpha_n}.
$$
چون برای همهٔ $\alpha$ها داریم $V_\alpha \subseteq G_\alpha$، نتیجه می‌شود $K \subseteq G_{\alpha_1} \cup \dots \cup G_{\alpha_n}$. پس $K$ نسبت به $X$ فشرده است و ($G$) ثابت می‌شود. $\blacksquare$
::::

:::::
