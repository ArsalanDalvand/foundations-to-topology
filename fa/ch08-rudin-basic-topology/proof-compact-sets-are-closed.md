---
uid: MK-A8F639
kind: proof
subtype: rigorous
slug: proof-compact-sets-are-closed
status: canonical
schema_version: 2.0.0
lang: fa
translation_role: translation
translation_status: synced
source_lang: en
source_hash: "sha256:93043d16e83c"
translators:
  - process:ai-translator/2.0
title_fa: ۲.۳۴ — برهان بسته بودن مجموعه‌های فشرده
title_en: 2.34 — Proof That Compact Sets Are Closed
aliases:
  - برهان قضیهٔ ۲.۳۴ رودین
  - Proof of Rudin Theorem 2.34
slogan_fa: جداسازی هر نقطهٔ بیرونی از نقاط مجموعهٔ فشرده با همسایگی‌های مجزا و استخراج زیرپوشش متناهی
slogan_en: Separating an exterior point from every point of K via disjoint neighborhoods and taking a finite subcover.
msc_primary: '54D30'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: analyze
bloom_knowledge: procedural
dok: 3
verification_tier: L0_schema
proof_methods:
  - direct
  - topological
is_constructive: false
sources:
  - rudin-pma-3e#Sec2.34:p37
authors:
  - human:arsalan-dalvand
created: '2026-12-03T23:03:31Z'
updated: '2026-12-03T23:03:31Z'
rel_proves:
  - theorem-compact-sets-are-closed
rel_requires:
  - theorem-compact-sets-are-closed
  - neighborhoods-limit-points-and-open-closed-sets
  - neighborhoods-open-and-infinite-limit-points
  - open-closed-duality-and-arbitrary-unions
tags:
  - فشردگی
  - مجموعه_بسته
  - جداسازی_هاسدورف
  - رودین
---

:::abstract[نقشهٔ راه و انگیزهٔ برهان]
* **استراتژی اصلی:** برهان مستقیم با نشان دادن باز بودن متمم $K^c$ در $X$ و سپس به‌کارگیری دوگانگی باز و بسته ([[open-closed-duality-and-arbitrary-unions|دوگانگی باز و بسته و اجتماع‌های دلخواه]]).
* **نقشهٔ سه‌گامه:** نقطهٔ $p \in K^c$ را ثابت بگیرید و آن را از هر $q \in K$ با همسایگی‌های مجزای $V_q$ و $W_q$ به شعاع کمتر از $\frac{1}{2}d(p, q)$ جدا کنید $\leftarrow$ زیرپوشش متناهی $K \subseteq W_{q_1} \cup \dots \cup W_{q_n}$ را استخراج کنید $\leftarrow$ از $V_{q_i}$های متناهی اشتراک بگیرید تا همسایگی‌ای از $p$ درون $K^c$ به دست آید.
* **انگیزه:** متریک هر دو نقطه را به‌صورت موضعی از هم جدا می‌کند و فشردگی بی‌شمار جداسازی دوبه‌دو را به یک جداسازی سراسری میان $p$ و کل $K$ تبدیل می‌سازد.
:::

---

## ۱. برهان صوری تعاملی (قضیهٔ ۲.۳۴ رودین)

:::::proof[برهان کامل قضیهٔ ۲.۳۴ رودین]

::::step[گام ۱: جداسازی یک نقطهٔ بیرونی از هر نقطهٔ K]{uses="H1" cites="neighborhoods-limit-points-and-open-closed-sets"}
فرض کنید $K$ زیرمجموعه‌ای فشرده از فضای متری $X$ ($H1$) باشد. نشان می‌دهیم متمم $K^c$ زیرمجموعه‌ای باز از $X$ است.

فرض کنید $p \in X$ و $p \notin K$. برای هر $q \in K$ داریم $p \neq q$؛ پس $d(p, q) > 0$. فرض کنید $V_q$ و $W_q$ به‌ترتیب همسایگی‌هایی (neighborhoods) از $p$ و $q$ با شعاع کمتر از $\frac{1}{2} d(p, q)$ باشند (تعریف ۲.۱۸(الف)، [[neighborhoods-limit-points-and-open-closed-sets|همسایگی‌ها، نقاط حدی و مجموعه‌های باز و بسته]]).

:::warrant[چرا همسایگی‌های پیرامون p و q مجزا هستند؟]
فرض کنید $x \in V_q \cap W_q$. آنگاه $d(p, x) < \frac{1}{2}d(p, q)$ و $d(x, q) < \frac{1}{2}d(p, q)$. بنا بر نامساوی مثلثی ([[metric-spaces-and-standard-examples|فضاهای متری و مثال‌های استاندارد]]):
$$
d(p, q) \le d(p, x) + d(x, q) < \frac{1}{2}d(p, q) + \frac{1}{2}d(p, q) = d(p, q),
$$
که تناقض است. بنابراین برای هر $q \in K$ داریم $V_q \cap W_q = \emptyset$.
:::
::::

::::step[گام ۲: استخراج زیرپوشش متناهی برای K]{uses="H1,H2" cites="neighborhoods-open-and-infinite-limit-points"}
بنا بر قضیهٔ ۲.۱۹ ([[neighborhoods-open-and-infinite-limit-points|باز بودن همسایگی‌ها و نقاط حدی نامتناهی]])، هر همسایگی $W_q$ زیرمجموعه‌ای باز از $X$ است و چون برای هر $q \in K$ داریم $q \in W_q$، خانوادهٔ $\{W_q \mid q \in K\}$ یک **پوشش باز** (open cover) برای $K$ است.

از آنجا که $K$ فشرده است ($H2$)، تعداد متناهی نقطهٔ $q_1, \dots, q_n$ در $K$ وجود دارند به‌طوری که
$$
K \subseteq W_{q_1} \cup \dots \cup W_{q_n} = W.
$$
::::

::::step[گام ۳: اشتراک گرفتن از همسایگی‌های متناظر p]{uses="H1,H2" cites="open-closed-duality-and-arbitrary-unions"}
قرار دهید
$$
V = V_{q_1} \cap \dots \cap V_{q_n}.
$$
چون $V$ اشتراک متناهی همسایگی‌هایی از $p$ است (که هر یک بنا بر قضیهٔ ۲.۱۹ بازند)، خود $V$ همسایگی‌ای از $p$ (با شعاع برابر کمینهٔ شعاع‌های متناهی $V_{q_1}, \dots, V_{q_n}$) خواهد بود. افزون بر این، $V$ با $W$ اشتراکی ندارد.

:::warrant[چرا V با W اشتراک ندارد و اگر K تهی باشد چه می‌شود؟]
اگر $x \in V \cap W$، آنگاه برای اندیسی $i \in \{1, \dots, n\}$ داریم $x \in W_{q_i}$ و هم‌زمان $x \in V \subseteq V_{q_i}$، که با $V_{q_i} \cap W_{q_i} = \emptyset$ در تناقض است. در حالت خاص $K = \emptyset$، متمم $K^c = X$ از پیش باز است و نیازی به انتخاب هیچ $q_i$ نیست.
:::
::::

::::step[گام ۴: نتیجه‌گیری باز بودن متمم و بسته بودن K]{uses="H1,H2" cites="open-closed-duality-and-arbitrary-unions" proves="G"}
چون $K \subseteq W$ و $V \cap W = \emptyset$، نتیجه می‌شود $V \subseteq K^c$. پس $p$ نقطهٔ درونی $K^c$ است.

از آنجا که $p \in K^c$ دلخواه بود، $K^c$ در $X$ باز است. بنا بر قضیهٔ ۲.۲۳ ([[open-closed-duality-and-arbitrary-unions|دوگانگی باز و بسته و اجتماع‌های دلخواه]])، $K$ در $X$ بسته است و ($G$) ثابت می‌شود. $\blacksquare$
::::

::::step[گزینهٔ گمراه‌کننده: اشتراک گرفتن از همهٔ همسایگی‌ها بدون استفاده از فشردگی]{distractor reason="اشتراک نامتناهی همسایگی‌های باز یک نقطه لزوماً شامل هیچ همسایگی بازی از آن نقطه نیست؛ برای نمونه اشتراک بازه‌های باز (-1/n, 1/n) برابر تک‌عضوی صفر است که باز نیست."}
از گام زیرپوشش متناهی صرف‌نظر کنیم و مستقیماً $V = \bigcap_{q \in K} V_q$ را تعریف کنیم و ادعا کنیم $V$ همسایگی‌ای از $p$ و مجزا از $K$ است.
::::

:::::

---

* **ماهیت برهان:** در حالت کلی غیرسازنده (وجود زیرپوشش متناهی $W_{q_1}, \dots, W_{q_n}$ توسط فشردگی تضمین می‌شود و به‌طور صریح محاسبه نمی‌گردد).
