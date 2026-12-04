---
uid: MK-VSRA4C
kind: proof
subtype: rigorous
slug: proof-uncountability-of-perfect-sets
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:6a0e90083682"
translators:
  - "process:ai-translator/2.0"
title_fa: "۲.۴۳ — برهان ناشمارا بودن مجموعه‌های کامل ناتهی"
title_en: "2.43 — Proof That Nonempty Perfect Sets in R^k Are Uncountable"
aliases:
  - "برهان قضیهٔ ۲.۴۳ رودین"
slogan_fa: "ساخت دنبالهٔ نزولی از همسایگی‌های فشرده که تک‌تک اعضای شمارش فرضی را حذف می‌کنند و تناقض با اشتراک کانتور"
slogan_en: "Constructing nested compact closures excluding each enumerated point to contradict Cantor intersection"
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
  - contradiction
  - topological
is_constructive: false
sources:
  - rudin-pma-3e#Sec2.43:p41
authors:
  - human:arsalan-dalvand
created: '2026-12-03T23:03:31Z'
updated: '2026-12-03T23:03:31Z'
rel_proves:
  - theorem-uncountability-of-perfect-sets
rel_requires:
  - theorem-uncountability-of-perfect-sets
  - cantor-intersection-theorem-compact
tags:
  - مجموعه_کامل
  - ناشمارایی
  - برهان_خلف
  - اشتراک_کانتور
  - رودین
---

:::abstract[نقشهٔ راه و انگیزهٔ برهان]
* **راهبرد اصلی:** برهان خلف با ترکیب ساخت بازگشتی همسایگی‌های تودرتو و [[cantor-intersection-theorem-compact|قضیهٔ اشتراک کانتور برای مجموعه‌های فشرده]] (قضیهٔ ۲.۴۳ رودین، ص ۴۱).
* **نقشهٔ سه‌خطی:** فرض می‌کنیم $P = \{\mathbf{x}_1, \mathbf{x}_2, \ldots\}$ شمارا است $\leftarrow$ به‌طور استقرایی همسایگی‌های $V_n$ را چنان برمی‌گزینیم که بستارهای فشردهٔ $\overline{V}_{n+1} \subseteq V_n$ نقطهٔ $\mathbf{x}_n$ را حذف کنند و همچنان با $P$ اشتراک داشته باشند $\leftarrow$ قرار می‌دهیم $K_n = \overline{V}_n \cap P$ و به تناقض با ناتهی بودن اشتراک مجموعه‌های فشردهٔ تودرتو می‌رسیم.
* **انگیزه:** نبود نقطه‌های تنها تضمین می‌کند درون هر همسایگیِ متقاطع با $P$ فضای کافی هست تا از $\mathbf{x}_n$ فاصله بگیریم و شعاع را چنان کوچک کنیم که گوی بستهٔ جدید اکیداً درون گوی باز پیشین بنشیند.
:::

---

## ۱. برهان صوری تعاملی (قضیهٔ ۲.۴۳ رودین، ص ۴۱)

:::::proof[برهان همسایگی‌های تودرتو برای قضیهٔ ۲.۴۳]

::::step[گام ۱: استنتاج نامتناهی بودن P و فرض شمارایی]{uses="H1,H2" cites="neighborhoods-open-and-infinite-limit-points,strategy-reexpressing-negations-and-contradiction"}
چون $P$ ناتهی است ($H1$) و هر نقطهٔ آن نقطهٔ حدی $P$ است ($H2$)، مجموعهٔ $P$ دارای نقطهٔ حدی است و بنابراین باید نامتناهی باشد ([[neighborhoods-open-and-infinite-limit-points|قضیهٔ ۲.۲۰ رودین]]). به برهان خلف فرض می‌کنیم $P$ شمارا باشد و نقطه‌های $P$ را به‌صورت $\mathbf{x}_1, \mathbf{x}_2, \mathbf{x}_3, \ldots$ شماره‌گذاری می‌کنیم.
::::

::::step[گام ۲: انتخاب همسایگی آغازین]{uses="H1,H2" cites="closure-of-a-set-and-supremum-membership"}
فرض کنید $V_1$ همسایگی دلخواهی از $\mathbf{x}_1$ در $\mathbb{R}^k$ باشد. اگر $V_1$ شامل همهٔ $\mathbf{y} \in \mathbb{R}^k$ با شرط $|\mathbf{y} - \mathbf{x}_1| < r$ باشد، آنگاه بستار $\overline{V}_1$ مجموعهٔ همهٔ $\mathbf{y} \in \mathbb{R}^k$ است که در $|\mathbf{y} - \mathbf{x}_1| \le r$ صدق می‌کنند. توجه کنید که چون $\mathbf{x}_1 \in V_1 \cap P$، مجموعهٔ $V_1 \cap P$ ناتهی است.
::::

::::step[گام ۳: ساخت بازگشتی دنبالهٔ همسایگی‌ها]{uses="H2" cites="neighborhoods-open-and-infinite-limit-points"}
فرض کنید $V_n$ چنان ساخته شده باشد که $V_n \cap P$ ناتهی است. چون هر نقطهٔ $P$ نقطهٔ حدی $P$ است ($H2$)، همسایگی‌ای مانند $V_{n+1}$ وجود دارد که در سه شرط زیر صدق کند:

1. $\overline{V}_{n+1} \subseteq V_n$،
2. $\mathbf{x}_n \notin \overline{V}_{n+1}$، و
3. $V_{n+1} \cap P$ ناتهی باشد.

بنا بر شرط (۳)، همسایگی $V_{n+1}$ فرض استقرا را برآورده می‌کند؛ پس ساخت بازگشتی برای همهٔ $n \in \mathbb{N}$ ادامه می‌یابد.

:::warrant[چگونه مرکز و شعاع همسایگی بعدی را به‌طور صریح برمی‌گزینیم؟]
مطابق توضیح برگمن بر صفحهٔ ۴۱ رودین، نخست نقطه‌ای مانند $\mathbf{y} \in V_n \cap P$ با $\mathbf{y} \neq \mathbf{x}_n$ انتخاب می‌کنیم: اگر شاهد $\mathbf{z} \in V_n \cap P$ برابر $\mathbf{x}_n$ باشد، باز بودن $V_n$ همسایگی‌ای مانند $U \subseteq V_n$ از $\mathbf{z}$ می‌دهد و چون $P$ کامل است، $U$ شامل نقطه‌ای مانند $\mathbf{y} \in P$ با $\mathbf{y} \neq \mathbf{x}_n$ خواهد بود.

چون $V_n$ باز است، برای شعاعی $r > 0$ داریم $N_r(\mathbf{y}) \subseteq V_n$. با اختیار $V_{n+1} = N_\rho(\mathbf{y})$ که در آن $0 < \rho < \min(r, |\mathbf{x}_n - \mathbf{y}|)$، هر سه شرط $\overline{V}_{n+1} = \{\mathbf{w} \mid |\mathbf{w} - \mathbf{y}| \le \rho\} \subseteq N_r(\mathbf{y}) \subseteq V_n$، $\mathbf{x}_n \notin \overline{V}_{n+1}$ و $\mathbf{y} \in V_{n+1} \cap P$ برقرار می‌شوند.
:::
::::

::::step[گام ۴: تشکیل دنبالهٔ تودرتوی مجموعه‌های فشرده]{uses="H2" cites="theorem-heine-borel,closed-subsets-of-compact-sets"}
برای هر $n \in \mathbb{N}$ قرار می‌دهیم $K_n = \overline{V}_n \cap P$. چون $\overline{V}_n$ در $\mathbb{R}^k$ بسته و کران‌دار است، بنا بر [[theorem-heine-borel|قضیهٔ هاینه–بورل]] فشرده است. از آنجا که $P$ بسته است ($H2$)، بنا بر نتیجهٔ قضیهٔ ۲.۳۵ ([[closed-subsets-of-compact-sets|فشرده بودن زیرمجموعه‌های بسته از مجموعهٔ فشرده]]) هر $K_n = \overline{V}_n \cap P$ فشرده است. افزون بر این، بنا بر شرط (۳) هر $K_n$ ناتهی است و بنا بر شرط (۱) داریم $K_n \supseteq K_{n+1}$.
::::

::::step[گام ۵: دستیابی به تناقض با قضیهٔ اشتراک کانتور]{uses="H1,H2" cites="cantor-intersection-theorem-compact" proves="G"}
برای هر $n \in \mathbb{N}$، شرط (۲) ایجاب می‌کند $\mathbf{x}_n \notin K_{n+1}$. چون $P = \{\mathbf{x}_1, \mathbf{x}_2, \ldots\}$ است، هیچ نقطه‌ای از $P$ به $\bigcap_{n=1}^\infty K_n$ تعلق ندارد. از آنجا که برای همهٔ $n$ها داریم $K_n \subseteq P$، ناگزیر می‌شود:

$$
\bigcap_{n=1}^\infty K_n = \emptyset.
$$

این نتیجه با نتیجهٔ قضیهٔ ۲.۳۶ ([[cantor-intersection-theorem-compact|قضیهٔ اشتراک کانتور برای مجموعه‌های فشرده]]) در تناقض است؛ زیرا $\{K_n\}$ دنباله‌ای تودرتو از مجموعه‌های فشردهٔ ناتهی است. پس $P$ نمی‌تواند شمارا باشد و بنابراین $P$ ناشمارا است ($G$). $\blacksquare$
::::

::::step[گزینهٔ گمراه‌کننده: حذف بستارگیری و اشتراک گرفتن مستقیم از همسایگی‌های باز]{distractor reason="گوی‌های باز V_n بسته و در نتیجه فشرده نیستند؛ اشتراک دنباله‌ای تودرتو از مجموعه‌های باز ناتهی می‌تواند تهی باشد، مانند بازه‌های (0, 1/n)."}
از بستارگیری صرف‌نظر می‌کنیم و قرار می‌دهیم $K_n = V_n \cap P$. چون هر $V_n$ کران‌دار و ناتهی است، اشتراک تودرتوی $\bigcap_{n=1}^\infty (V_n \cap P)$ باید ناتهی باشد و تناقض بی‌درنگ به‌دست می‌آید.
::::

:::::

---

* **ماهیت برهان:** برهان خلف ناسازنده (نشان می‌دهد هیچ شمارشی نمی‌تواند $P$ را بپوشاند، بی‌آنکه دوسویی صریحی با $\mathbb{R}$ بسازد).
