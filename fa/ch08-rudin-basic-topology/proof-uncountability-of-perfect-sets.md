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
source_hash: "sha256:b181ee3efd32"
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
  - silvia-companion-1999#Sec3.3.6:p114-115
  - bergman-m104-qa#bqa-44:p41
authors:
  - human:arsalan-dalvand
created: '2026-12-03T23:03:31Z'
updated: '2026-12-06T10:45:00Z'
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
* **نقشهٔ سه‌خطی:** فرض می‌کنیم $P = \{\mathbf{x}_1, \mathbf{x}_2, \ldots\}$ شمارا است $\leftarrow$ به‌طور استقرایی همسایگی‌های $V_n$ را چنان می‌سازیم که بستارهای فشردهٔ $\overline{V}_{n+1} \subseteq V_n$ نقطهٔ $\mathbf{x}_n$ را حذف کنند و همچنان با $P$ اشتراک داشته باشند $\leftarrow$ قرار می‌دهیم $K_n = \overline{V}_n \cap P$ و به تناقض با ناتهی بودن اشتراک مجموعه‌های فشردهٔ تودرتو می‌رسیم.
* **انگیزه:** نبود نقطه‌های تنها تضمین می‌کند درون هر همسایگیِ متقاطع با $P$ فضای کافی هست تا از $\mathbf{x}_n$ فاصله بگیریم و گوی بستهٔ جدید را اکیداً درون گوی باز پیشین بنشانیم.
:::

**به زبان ساده:** تصور کنید حریف ادعا می‌کند همهٔ اعضای $P$ را به‌صورت $\mathbf{x}_1, \mathbf{x}_2, \ldots$ فهرست کرده است. در گام $n$-ام، گوی بستهٔ کوچک‌تری درون $V_n$ می‌سازیم که با $P$ برخورد دارد اما $\mathbf{x}_n$ را بیرون می‌گذارد. اشتراک همهٔ این گوی‌های بسته در $P$ نمی‌تواند تهی باشد، ولی هیچ‌یک از $\mathbf{x}_n$ها را در بر ندارد.:sidenote[بسته بودن $P$ دوشادوش فشردگی $\overline{V}_n$ کار می‌کند: اگر $P$ بسته نبود، $K_n = \overline{V}_n \cap P$ فشرده نمی‌ماند و اشتراک می‌توانست تهی شود.]

---

:::remark[روی چرک‌نویس و پرسش برگمن: آیا حذف x_n با تلاقی V_{n+1} و P در تضاد است؟]{foldable}
**پرسش دانشجو (پرسش‌وپاسخ برکلی M104 برگمن، `bqa-44`):** *در قضیهٔ ۲.۴۳، آیا شرط $\mathbf{x}_n \notin \overline{V_{n+1}}$ برای همهٔ $n$ها با شرط $V_{n+1} \cap P \neq \emptyset$ هنگام فرض $P = \{\mathbf{x}_1, \mathbf{x}_2, \ldots\}$ تناقض ندارد؟*

**پشت صحنه:** اندیس $n$ به‌طور هم‌زمان به $\mathbf{x}_n$ و $V_{n+1}$ مقید است. شرط (۲) فقط $\mathbf{x}_1$ را از $\overline{V_2}$، $\mathbf{x}_2$ را از $\overline{V_3}$ و به همین ترتیب در هر مرحله تنها یک نقطه را بیرون می‌گذارد. این شرط هرگز مانع از قرار گرفتن $\mathbf{x}_5$ یا $\mathbf{x}_{100}$ درون $V_2$ نمی‌شود؛ بنابراین در هر گام متناهی $V_{n+1} \cap P$ ناتهی می‌ماند، در حالی که اشتراک نامتناهی $\bigcap_{n=1}^\infty K_n$ همهٔ $\mathbf{x}_n$ها را از دست می‌دهد!
:::

---

## ۱. برهان صوری تعاملی (قضیهٔ ۲.۴۳ رودین، ص ۴۱)

:::::proof[برهان همسایگی‌های تودرتو برای قضیهٔ ۲.۴۳]

::::step[[باز کردن تعریف] گام ۱: استنتاج نامتناهی بودن P و فرض شمارایی]{uses="H1,H2" cites="neighborhoods-open-and-infinite-limit-points,strategy-reexpressing-negations-and-contradiction"}
چون $P$ ناتهی است ($H1$) و هر نقطهٔ آن نقطهٔ حدی $P$ است ($H2$)، مجموعهٔ $P$ دارای نقطهٔ حدی است و بنابراین باید نامتناهی باشد ([[neighborhoods-open-and-infinite-limit-points|قضیهٔ ۲.۲۰ رودین]]). به برهان خلف فرض می‌کنیم $P$ شمارا باشد و نقطه‌های $P$ را به‌صورت $\mathbf{x}_1, \mathbf{x}_2, \mathbf{x}_3, \ldots$ شماره‌گذاری می‌کنیم.
::::

::::step[[چیدمان] گام ۲: انتخاب همسایگی آغازین]{uses="H1,H2" cites="closure-of-a-set-and-supremum-membership"}
فرض کنید $V_1 = N_{r_1}(\mathbf{c}_1)$ همسایگی دلخواهی به مرکز $\mathbf{c}_1 = \mathbf{x}_1$ و شعاع $r_1 = r > 0$ در $\mathbb{R}^k$ باشد. چون $V_1$ شامل همهٔ $\mathbf{y} \in \mathbb{R}^k$ با شرط $|\mathbf{y} - \mathbf{c}_1| < r_1$ است، بستار $\overline{V}_1$ مجموعهٔ همهٔ $\mathbf{y} \in \mathbb{R}^k$ با $|\mathbf{y} - \mathbf{c}_1| \le r_1$ خواهد بود. چون $\mathbf{x}_1 \in V_1 \cap P$ است، $V_1 \cap P$ ناتهی است.
::::

::::step[[ساخت کلیدی] گام ۳: ساخت بازگشتی دنبالهٔ همسایگی‌ها]{uses="H2" cites="neighborhoods-open-and-infinite-limit-points"}
فرض کنید $V_n$ چنان ساخته شده باشد که $V_n \cap P$ ناتهی است. چون هر نقطهٔ $P$ نقطهٔ حدی $P$ است ($H2$)، همسایگی‌ای مانند $V_{n+1}$ وجود دارد که در سه شرط زیر صدق کند:

1. $\overline{V}_{n+1} \subseteq V_n$،
2. $\mathbf{x}_n \notin \overline{V}_{n+1}$، و
3. $V_{n+1} \cap P$ ناتهی باشد.

بنا بر شرط (۳)، همسایگی $V_{n+1}$ فرض استقرا را برآورده می‌کند؛ پس ساخت بازگشتی برای همهٔ $n \in \mathbb{N}$ ادامه می‌یابد.:sidenote[پرسش‌وپاسخ برگمن (bqa-44): شرط (۲) اندیس یکسان $n$ را به $\mathbf{x}_n$ و $\overline{V_{n+1}}$ می‌بندد؛ بنابراین حذف $\mathbf{x}_n$ در گام $n$ همچنان بی‌نهایت نقطهٔ بعدی $\mathbf{x}_m$ با $m > n$ را درون $V_{n+1} \cap P$ باقی می‌گذارد.]

:::warrant[چگونه مرکز و شعاع همسایگی بعدی را به‌طور صریح برمی‌گزینیم؟]
مطابق توضیح برگمن بر صفحهٔ ۴۱ رودین، نخست نقطه‌ای مانند $\mathbf{y} \in V_n \cap P$ با $\mathbf{y} \neq \mathbf{x}_n$ انتخاب می‌کنیم. اگر شاهد نخستین $\mathbf{z} \in V_n \cap P$ برابر $\mathbf{x}_n$ باشد، باز بودن $V_n$ همسایگی‌ای مانند $U \subseteq V_n$ از $\mathbf{z}$ می‌دهد و چون $P$ کامل است، $U$ شامل نقطه‌ای مانند $\mathbf{y} \in P$ با $\mathbf{y} \neq \mathbf{x}_n$ خواهد بود.

چون $V_n$ باز است، برای شعاعی $r > 0$ داریم $N_r(\mathbf{y}) \subseteq V_n$. با اختیار $V_{n+1} = N_\rho(\mathbf{y})$ که در آن $0 < \rho < \min(r, |\mathbf{x}_n - \mathbf{y}|)$، هر سه شرط $\overline{V}_{n+1} = \{\mathbf{w} \mid |\mathbf{w} - \mathbf{y}| \le \rho\} \subseteq N_r(\mathbf{y}) \subseteq V_n$، $\mathbf{x}_n \notin \overline{V}_{n+1}$ و $\mathbf{y} \in V_{n+1} \cap P$ برقرار می‌شوند.
:::

:::warrant[پاسخ به چالش سیلویا: فرمول صریح شعاع وقتی V_n = N_{r_n}(c_n)]
در پاسخ به چالش سیلویا (*«نشان دهید که می‌توانید چنین بسازید»*، قضیهٔ ۳.۳.۶۳، ص ۱۱۴): به استقرا فرض کنید $V_n = N_{r_n}(\mathbf{c}_n)$ و $V_n \cap P \neq \emptyset$ باشد. چون $P$ کامل است، هر عضو $V_n \cap P$ نقطهٔ حدی $P$ است؛ پس $V_n \cap P$ نامتناهی است (قضیهٔ ۲.۲۰) و می‌توانیم نقطه‌ای مانند $\mathbf{y} \in V_n \cap P$ با $\mathbf{y} \neq \mathbf{x}_n$ انتخاب کنیم. از آنجا که $\mathbf{y} \in N_{r_n}(\mathbf{c}_n)$ و $\mathbf{y} \neq \mathbf{x}_n$ است، هر دو مقدار $r_n - d(\mathbf{y}, \mathbf{c}_n) > 0$ و $d(\mathbf{y}, \mathbf{x}_n) > 0$ مثبت‌اند. قرار می‌دهیم:
$$
r_{n+1} = \frac{1}{2}\min\bigl(r_n - d(\mathbf{y}, \mathbf{c}_n),\ d(\mathbf{y}, \mathbf{x}_n)\bigr) > 0,
\qquad V_{n+1} = N_{r_{n+1}}(\mathbf{y}).
$$
در این صورت برای هر $\mathbf{w} \in \overline{V_{n+1}}$ داریم $d(\mathbf{w}, \mathbf{y}) \le r_{n+1} \le \frac{1}{2}\bigl(r_n - d(\mathbf{y}, \mathbf{c}_n)\bigr) < r_n - d(\mathbf{y}, \mathbf{c}_n)$؛ پس بنا بر نامساوی مثلثی:
$$
\begin{aligned}
d(\mathbf{w}, \mathbf{c}_n)
&\le d(\mathbf{w}, \mathbf{y}) + d(\mathbf{y}, \mathbf{c}_n) \\
&< \bigl(r_n - d(\mathbf{y}, \mathbf{c}_n)\bigr) + d(\mathbf{y}, \mathbf{c}_n) = r_n,
\end{aligned}
$$
که شمول اکید $\overline{V_{n+1}} \subseteq V_n$ را ثابت می‌کند. افزون بر این، $d(\mathbf{x}_n, \mathbf{y}) \ge 2r_{n+1} > r_{n+1}$ است؛ پس $\mathbf{x}_n \notin \overline{V_{n+1}}$.
:::
::::

::::step[[پل فشردگی] گام ۴: تشکیل دنبالهٔ تودرتوی مجموعه‌های فشرده]{uses="H2" cites="theorem-heine-borel,closed-subsets-of-compact-sets"}
برای هر $n \in \mathbb{N}$ قرار می‌دهیم $K_n = \overline{V}_n \cap P$. چون $\overline{V}_n$ در $\mathbb{R}^k$ بسته و کران‌دار است، بنا بر [[theorem-heine-borel|قضیهٔ هاینه–بورل]] فشرده است. از آنجا که $P$ بسته است ($H2$)، بنا بر نتیجهٔ قضیهٔ ۲.۳۵ ([[closed-subsets-of-compact-sets|فشرده بودن زیرمجموعه‌های بسته از مجموعهٔ فشرده]]) هر $K_n = \overline{V}_n \cap P$ فشرده است. افزون بر این، بنا بر شرط (۳) هر $K_n$ ناتهی است و بنا بر شرط (۱) داریم $K_n \supseteq K_{n+1}$.
::::

::::step[[بستن تناقض] گام ۵: دستیابی به تناقض با قضیهٔ اشتراک کانتور]{uses="H1,H2" cites="cantor-intersection-theorem-compact" proves="G"}
برای هر $n \in \mathbb{N}$، شرط (۲) ایجاب می‌کند $\mathbf{x}_n \notin K_{n+1}$. چون $P = \{\mathbf{x}_1, \mathbf{x}_2, \ldots\}$ است، هیچ نقطه‌ای از $P$ به $\bigcap_{n=1}^\infty K_n$ تعلق ندارد. از آنجا که برای همهٔ $n$ها داریم $K_n \subseteq P$، ناگزیر می‌شود:

$$
\bigcap_{n=1}^\infty K_n = \emptyset.
$$

این نتیجه با نتیجهٔ قضیهٔ ۲.۳۶ ([[cantor-intersection-theorem-compact|قضیهٔ اشتراک کانتور برای مجموعه‌های فشرده]]) در تناقض است؛ زیرا $\{K_n\}$ دنباله‌ای تودرتو از مجموعه‌های فشردهٔ ناتهی است. پس $P$ نمی‌تواند شمارا باشد و بنابراین $P$ ناشمارا است ($G$). $\blacksquare$
::::

::::step[[دام] حذف بستارگیری و اشتراک گرفتن مستقیم از همسایگی‌های باز]{distractor reason="گوی‌های باز V_n بسته و در نتیجه فشرده نیستند؛ اشتراک دنباله‌ای تودرتو از مجموعه‌های باز ناتهی می‌تواند تهی باشد، مانند بازه‌های (0, 1/n)."}
از بستارگیری صرف‌نظر می‌کنیم و قرار می‌دهیم $K_n = V_n \cap P$. چون هر $V_n$ کران‌دار و ناتهی است، اشتراک تودرتوی $\bigcap_{n=1}^\infty (V_n \cap P)$ باید ناتهی باشد و تناقض بی‌درنگ به‌دست می‌آید.
::::

:::::

---

## ۲. شهود عددی انتخاب همسایگی روی $P = [0, 1]$

فرض کنید حریف می‌کوشد $P = [0, 1]$ را با $x_1 = 0$ و $x_2 = 1/2$ و ادامهٔ فهرست بشمارد. ببینید فرمول شعاع سیلویا چگونه $V_{n+1}$ را درون $V_n$ می‌نشاند و هم‌زمان $x_n$ را دور می‌زند:

1. **گوی آغازین ($n = 1$):** قرار دهید $V_1 = (-1, 1)$ با $c_1 = 0$ و $r_1 = 1$. آنگاه $x_1 = 0 \in V_1 \cap P$ است.
2. **دور زدن $x_1 = 0$:** نقطهٔ $y_1 = 1/2 \in V_1 \cap P$ با $y_1 \neq x_1$ را برمی‌گزینیم. فاصله تا مرز $V_1$ برابر $r_1 - |y_1 - c_1| = 1 - 1/2 = 1/2$ و فاصله تا $x_1$ برابر $|y_1 - x_1| = 1/2$ است؛ پس
   $$
   \begin{aligned}
   r_2 &= \frac{1}{2}\min\left(\frac{1}{2}, \frac{1}{2}\right) = \frac{1}{4}, \\
   V_2 &= \left(\frac{1}{4}, \frac{3}{4}\right).
   \end{aligned}
   $$
   می‌بینید $\overline{V}_2 = [1/4, 3/4] \subseteq (-1, 1) = V_1$ و $x_1 = 0 \notin \overline{V}_2$ است، و $x_2 = 1/2 \in V_2 \cap P$.
3. **دور زدن $x_2 = 1/2$:** نقطهٔ $y_2 = 5/8 \in V_2 \cap P$ با $y_2 \neq 1/2$ را برمی‌گزینیم. حاشیه تا مرز $1/4 - |5/8 - 1/2| = 1/8$ و $|y_2 - x_2| = 1/8$ است که $r_3 = 1/16$ و $V_3 = (9/16, 11/16)$ را می‌دهد. باز هم $\overline{V}_3 \subseteq V_2$ اکید برقرار است و $x_2 = 1/2 \notin \overline{V}_3$.:sidenote[گرفتن نصف کمینهٔ فاصله تا مرز و فاصله تا $x_n$ از هر دو سو حاشیهٔ مثبت می‌سازد: $\overline{V}_{n+1}$ نه به مرز $V_n$ می‌رسد و نه به $x_n$.]

* **ماهیت برهان:** برهان خلف ناسازنده (نشان می‌دهد هیچ شمارشی نمی‌تواند $P$ را بپوشاند، بی‌آنکه دوسویی صریحی با $\mathbb{R}$ بسازد).

:::tip[جمع‌بندی ۳۰ ثانیه‌ای]
برای اثبات ناشمارا بودن مجموعهٔ کامل ناتهی $P \subseteq \mathbb{R}^k$، فرض کنید $P = \{\mathbf{x}_n\}$ و دنبالهٔ تودرتوی گوی‌های $\overline{V}_{n+1} \subseteq V_n$ را با $\mathbf{x}_n \notin \overline{V}_{n+1}$ و $V_{n+1} \cap P \neq \emptyset$ بسازید. آنگاه $K_n = \overline{V}_n \cap P$ دنباله‌ای از مجموعه‌های فشردهٔ ناتهی است که اشتراکش بنا بر قضیهٔ اشتراک کانتور ناتهی، ولی به سبب حذف همهٔ $\mathbf{x}_n$ها تهی است.
:::
