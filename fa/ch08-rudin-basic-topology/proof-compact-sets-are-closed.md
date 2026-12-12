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
source_hash: "sha256:3d0e6e93e64e"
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
  - su-real-analysis-lectures#Lec12
  - bergman-m104-qa#bqa-41:p37
  - cummings-real-analysis#Sec5.4:p147-148
authors:
  - human:arsalan-dalvand
created: '2026-12-03T23:03:31Z'
updated: '2026-12-06T11:00:00Z'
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
* **استراتژی اصلی:** اثبات مستقیم باز بودن متمم $K^c$ در $X$ و سپس به‌کارگیری دوگانگی باز و بسته ([[open-closed-duality-and-arbitrary-unions|دوگانگی باز و بسته و اجتماع‌های دلخواه]]).
* **نقشهٔ سه‌گامه:** نقطهٔ $p \in K^c$ را ثابت بگیرید و آن را از هر $q \in K$ با گوی‌های مجزای $V_q$ و $W_q$ به شعاع کمتر از $\frac{1}{2}d(p, q)$ جدا کنید $\leftarrow$ زیرپوشش متناهی $K \subseteq W_{q_1} \cup \dots \cup W_{q_n}$ را استخراج کنید $\leftarrow$ از $V_{q_i}$های متناهی اشتراک بگیرید تا همسایگی بازی از $p$ درون $K^c$ به دست آید.
:::

**به زبان ساده:** برای اثبات بسته بودن $K$، روی نقطهٔ بیرونی دلخواه $p \notin K$ بایستید و حبابی باز دور $p$ بکشید که با کل $K$ تلاقی نکند. جدا کردن $p$ از *یک* نقطهٔ $q \in K$ آسان است؛ فشردگی این امکان را می‌دهد که بی‌نهایت حباب دوبه‌دو را در یک سپر محافظ پیرامون $p$ ادغام کنید.:sidenote[فرانسیس سو (درس‌گفتار ۱۲) به هر $q \in K$ همسایگیِ باز $W_q$ و به $p$ همسایگیِ هم‌جفت $V_q$ می‌دهد تا فشردگی شعاع‌ها را به کمینه‌ای متناهی برساند.]

---

:::remark[روی چرک‌نویس: چرا شعاع d(p,q)/2؟ آیا d(p,q)/3 جواب می‌دهد و d(p,q) شکست می‌خورد؟]{foldable}
فرض کنید $p \notin K$ و $q \in K$ با فاصلهٔ $r = d(p, q) > 0$. چرا رودین شعاع کمتر از $\frac{1}{2}d(p, q)$ را برمی‌گزیند (و فرانسیس سو مستقیماً $r/2$ را می‌گیرد)؟

* **چرا $r = d(p, q)/2$ کار می‌کند (و $< \frac{1}{2}d(p, q)$ حاشیهٔ ایمنی می‌دهد):** چون گوی‌های باز با نامساوی اکید $<$ تعریف می‌شوند، قرار دادن $V_q = N_{d(p,q)/2}(p)$ و $W_q = N_{d(p,q)/2}(q)$ از پیش آن‌ها را مجزا می‌کند: هر $x \in V_q \cap W_q$ به تناقض $d(p, q) \le d(p, x) + d(x, q) < \frac{1}{2}d(p,q) + \frac{1}{2}d(p,q) = d(p, q)$ می‌انجامد. رودین صرفاً برای اطمینان بیشتر شعاع اکیداً کمتر از نصف برمی‌گزیند.
* **آیا $r = d(p, q)/3$ جواب می‌دهد؟** **بلی!** هر ضریب $\alpha \le \frac{1}{2}$ کار می‌کند، زیرا $d(p, x) + d(x, q) < \alpha d(p,q) + \alpha d(p,q) \le d(p,q)$ همچنان نامساوی مثلثی را نقض می‌کند.
* **آیا $r = d(p, q)$ شکست می‌خورد؟** **بلی!** در $\mathbb{R}$، برای $p = 0$ و $q = 2$ ($d(0, 2) = 2$)، گوی‌های به شعاع $d(p, q) = 2$ یعنی $N_2(0) = (-2, 2)$ و $N_2(2) = (0, 4)$ روی $(0, 2)$ هم‌پوشانی دارند و مجزا نیستند! حتی شعاع $\frac{2}{3}d(p, q)$ نیز شکست می‌خورد.:sidenote[پرسش‌وپاسخ برگمن (bqa-41) توضیح می‌دهد چرا به‌جای اشتراک همهٔ $V_q$ها، فقط از شمار متناهی $V_{q_i}$ اشتراک می‌گیریم: اشتراک نامتناهی مجموعه‌های باز می‌تواند به یک تک‌عضوی ناباز فروکاهد.]
:::

---

## ۱. برهان صوری تعاملی (قضیهٔ ۲.۳۴ رودین)

:::::proof[برهان کامل قضیهٔ ۲.۳۴ رودین]

::::step[[جداسازی دوبه‌دو] گام ۱: جداسازی یک نقطهٔ بیرونی از هر نقطهٔ K]{uses="H1" cites="neighborhoods-limit-points-and-open-closed-sets"}
فرض کنید $K$ زیرمجموعه‌ای فشرده از فضای متری $X$ ($H1$) باشد. نشان می‌دهیم متمم $K^c$ در $X$ باز است.

فرض کنید $p \in X$ و $p \notin K$. برای هر $q \in K$ داریم $p \neq q$؛ پس $d(p, q) > 0$. فرض کنید $V_q$ و $W_q$ به‌ترتیب همسایگی‌هایی از $p$ و $q$ با شعاع کمتر از $\frac{1}{2} d(p, q)$ باشند (تعریف ۲.۱۸(الف)، [[neighborhoods-limit-points-and-open-closed-sets|همسایگی‌ها، نقاط حدی و مجموعه‌های باز و بسته]]).

:::warrant[چرا همسایگی‌های پیرامون p و q مجزا هستند؟]
فرض کنید $x \in V_q \cap W_q$. آنگاه $d(p, x) < \frac{1}{2}d(p, q)$ و $d(x, q) < \frac{1}{2}d(p, q)$. بنا بر نامساوی مثلثی ([[metric-spaces-and-standard-examples|فضاهای متری و مثال‌های استاندارد]]):
$$
d(p, q) \le d(p, x) + d(x, q) < \frac{1}{2}d(p, q) + \frac{1}{2}d(p, q) = d(p, q),
$$
که تناقض است. بنابراین برای هر $q \in K$ داریم $V_q \cap W_q = \emptyset$.
:::
::::

::::step[[استخراج زیرپوشش] گام ۲: استخراج زیرپوشش متناهی برای K]{uses="H1,H2" cites="neighborhoods-open-and-infinite-limit-points"}
بنا بر قضیهٔ ۲.۱۹ ([[neighborhoods-open-and-infinite-limit-points|باز بودن همسایگی‌ها و نقاط حدی نامتناهی]])، هر همسایگی $W_q$ در $X$ باز است. چون برای هر $q \in K$ داریم $q \in W_q$، خانوادهٔ $\{W_q \mid q \in K\}$ یک **پوشش باز** برای $K$ است.

از آنجا که $K$ فشرده است ($H2$)، نقاط متناهی $q_1, \dots, q_n \in K$ وجود دارند به‌طوری که
$$
K \subseteq W_{q_1} \cup \dots \cup W_{q_n} = W.
$$
::::

::::step[[اشتراک متناهی] گام ۳: اشتراک گرفتن از همسایگی‌های متناظر p]{uses="H1,H2" cites="open-closed-duality-and-arbitrary-unions"}
قرار دهید
$$
V = V_{q_1} \cap \dots \cap V_{q_n}.
$$
چون $V$ اشتراک متناهی همسایگی‌هایی از $p$ است (که هر یک بنا بر قضیهٔ ۲.۱۹ بازند)، خود $V$ همسایگی بازی از $p$ با شعاع برابر کمینهٔ شعاع‌های متناهی $V_{q_1}, \dots, V_{q_n}$ است. افزون بر این، $V$ با $W$ اشتراکی ندارد.

:::warrant[چرا V با W اشتراک ندارد و اگر K تهی باشد چه می‌شود؟]
اگر $x \in V \cap W$، آنگاه برای اندیسی $i \in \{1, \dots, n\}$ داریم $x \in W_{q_i}$ و هم‌زمان $x \in V \subseteq V_{q_i}$، که با $V_{q_i} \cap W_{q_i} = \emptyset$ در تناقض است. در حالت خاص $K = \emptyset$، متمم $K^c = X$ از پیش باز است و نیازی به انتخاب هیچ $q_i$ نیست.
:::
::::

::::step[[نتیجه‌گیری] گام ۴: نتیجه‌گیری باز بودن متمم و بسته بودن K]{uses="H1,H2" cites="open-closed-duality-and-arbitrary-unions" proves="G"}
چون $K \subseteq W$ و $V \cap W = \emptyset$، نتیجه می‌شود $V \subseteq K^c$. پس $p$ نقطهٔ درونی $K^c$ است.

از آنجا که $p \in K^c$ دلخواه بود، $K^c$ در $X$ باز است. بنا بر قضیهٔ ۲.۲۳ ([[open-closed-duality-and-arbitrary-unions|دوگانگی باز و بسته و اجتماع‌های دلخواه]])، $K$ در $X$ بسته است و ($G$) ثابت می‌شود. $\blacksquare$
::::

::::step[[دام] اشتراک گرفتن از همهٔ همسایگی‌ها بدون استفاده از فشردگی]{distractor reason="اشتراک نامتناهی همسایگی‌های باز یک نقطه لزوماً شامل هیچ همسایگی بازی از آن نقطه نیست؛ برای نمونه اشتراک بازه‌های باز (-1/n, 1/n) برابر تک‌عضوی صفر است که باز نیست."}
از گام ۲ صرف‌نظر کنیم و مستقیماً $V = \bigcap_{q \in K} V_q$ را تعریف کرده ادعا کنیم $V$ همسایگی بازی از $p$ و مجزا از $K$ است.
::::

:::::

---

## ۲. ردگیری عددی در $\mathbb{R}$: $K = [1, 3]$ و $p = 0$

گام‌های ۱ تا ۴ را با عددهای صریح روی $K = [1, 3] \subseteq \mathbb{R}$ و $p = 0 \notin K$ و شعاع نصف فاصله $r_q = \frac{1}{2}d(0, q) = q/2$ دنبال کنید:

1. **زوج‌های نمونهٔ $(V_q, W_q)$ (گام ۱):**
   * در $q_1 = 1$: دو بازهٔ $V_1 = (-1/2, 1/2)$ و $W_1 = (1/2, 3/2)$ مجزا هستند.
   * در $q_2 = 2$: دو بازهٔ $V_2 = (-1, 1)$ و $W_2 = (1, 3)$ مجزا هستند.
   * در $q_3 = 3$: دو بازهٔ $V_3 = (-3/2, 3/2)$ و $W_3 = (3/2, 9/2)$ مجزا هستند.
2. **زیرپوشش متناهی (گام ۲):** همین سه بازه کل $K$ را می‌پوشانند: $[1, 3] \subseteq W_1 \cup W_2 \cup W_3 = (1/2, 9/2) = W$.
3. **اشتراک متناهی (گام‌های ۳ و ۴):** اشتراک همسایگی‌های هم‌جفت می‌دهد $V = V_1 \cap V_2 \cap V_3 = (-1/2, 1/2)$؛ گویی پیرامون $0$ به شعاع مثبت $\min(1/2, 1, 3/2) = 1/2$ که کاملاً از $[1, 3]$ جدا است.:sidenote[در مقایسه، برای مجموعهٔ نافشردهٔ $E = (1, 3]$ و $p = 1$ با میل $q \to 1^+$ شعاع‌ها به صفر می‌روند و اشتراک نامتناهی همهٔ $V_q$ها به تک‌عضوی $\{1\}$ فروکاسته می‌شود.]

* **ماهیت برهان:** در حالت کلی غیرسازنده (فشردگی وجود زیرپوشش متناهی $W_{q_1}, \dots, W_{q_n}$ را بی‌نیاز از محاسبهٔ صریح تضمین می‌کند).

:::tip[جمع‌بندی ۳۰ ثانیه‌ای]
برای اثبات باز بودن $K^c$، نقطهٔ دلخواه $p \notin K$ را بگیرید، برای هر $q \in K$ گوی‌های مجزای $V_q$ و $W_q$ به شعاع کمتر از $\frac{1}{2}d(p,q)$ بسازید، با فشردگی $K$ پوشش $\{W_q\}$ را به شمار متناهی $W_{q_1}, \dots, W_{q_n}$ کاهش دهید و از $V_{q_i}$های متناظر اشتراک بگیرید. متناهی بودن تضمین می‌کند $\bigcap_{i=1}^n V_{q_i}$ شعاع کمینهٔ مثبت درون $K^c$ حفظ کند.
:::
