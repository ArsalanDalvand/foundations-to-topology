---
uid: MK-0P0377
kind: problem
subtype: university_proof
slug: rudin-ch2-ex-19
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:c4ffbb11e068"
translators:
  - "process:ai-translator/2.0"
title_fa: تمرین ۲.۱۹ رودین — جداشدگی و ناشمارایی فضاهای متری همبند
title_en: Rudin Ex. 2.19 — Separation Criteria and Uncountability of Connected Metric Spaces
aliases: []
slogan_fa: اثبات جداشدگی مجموعه‌های بستهٔ مجزا، مجموعه‌های باز مجزا و گوی‌های هم‌مرکز، و نتیجه گرفتن ناشمارا بودن هر فضای متری همبند با دست‌کم دو نقطه
slogan_en: Proving disjoint closed sets, disjoint open sets, and inner/outer radial regions are separated, and deducing uncountability of connected metric spaces
msc_primary: '54D05'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: analyze
bloom_knowledge: conceptual
dok: 3
sources:
  - rudin-pma-3e#Ex2.19:p44
authors:
  - human:arsalan-dalvand
created: '2026-12-04T15:30:00Z'
updated: '2026-12-04T15:30:00Z'
rel_requires:
  - separated-sets-and-connectedness
  - closure-of-a-set-and-supremum-membership
  - neighborhoods-limit-points-and-open-closed-sets
  - metric-spaces-and-standard-examples
rel_applies_theorem:
  - separated-sets-and-connectedness
  - closure-of-a-set-and-supremum-membership
  - theorem-uncountability-of-perfect-sets
  - countable-sets-and-infinite-subsets
rel_uses_technique:
  - strategy-proving-universal-goals
  - strategy-reexpressing-negations-and-contradiction
tags:
  - مجموعه‌های_جداشده
  - همبندی
  - فضاهای_متری
  - ناشمارایی
  - رودین_فصل_۲
---

:::question[تمرین ۲.۱۹ — مجموعه‌های جداشده و فضاهای متری همبند]{#problem}
1. **(الف)** اگر $A$ و $B$ مجموعه‌های بستهٔ مجزا در یک فضای متری $X$ باشند، ثابت کنید آن‌ها جداشده‌اند.
2. **(ب)** همین حکم را برای مجموعه‌های بازِ مجزا ثابت کنید.
3. **(پ)** نقطهٔ $p \in X$ و $\delta > 0$ را ثابت بگیرید؛ $A$ را مجموعهٔ تمام $q \in X$هایی تعریف کنید که $d(p, q) < \delta$، و $B$ را به‌طور مشابه با $>$ به‌جای $<$ تعریف کنید. ثابت کنید $A$ و $B$ جداشده‌اند.
4. **(ت)** ثابت کنید هر فضای متری همبند که دست‌کم دو نقطه داشته باشد، ناشمارا است. *راهنمایی:* از (پ) استفاده کنید.
:::

:::hint[راهنمایی ۱: صورت‌بندی و چیدمان]{#tier-1 tier=1 foldable}
تعریف ۲.۴۵ رودین ([[separated-sets-and-connectedness]]) را به یاد آورید: $A$ و $B$ جداشده‌اند اگر و تنها اگر $A \cap \overline{B} = \emptyset$ و $\overline{A} \cap B = \emptyset$. در (الف) از توصیف مجموعه‌های بسته با بستار ([[closure-of-a-set-and-supremum-membership|قضیهٔ ۲.۲۷(ب)]]) و در (ب) از همسایگی‌ها یا متمم‌های بسته بهره بگیرید.
:::

:::hint[راهنمایی ۲: ایدهٔ کلیدی و ابزارها]{#tier-2 tier=2 foldable}
در (پ)، با نامساوی مثلثی نشان دهید هر دو مجموعهٔ $A = \{q \in X : d(p, q) < \delta\}$ و $B = \{q \in X : d(p, q) > \delta\}$ باز هستند و سپس (ب) را به کار برید. در (ت)، دو نقطهٔ متمایز $p, q \in X$ را با $D = d(p, q) > 0$ برگزینید؛ همبندی ایجاب می‌کند به ازای هر $\delta \in (0, D)$ کرهٔ $\{x \in X : d(p, x) = \delta\}$ ناتهی باشد!
:::

:::hint[راهنمایی ۳: اسکلت برهان]{#tier-3 tier=3 foldable}
1. **(الف)** چون $A$ و $B$ بسته‌اند، $\overline{A} = A$ و $\overline{B} = B$ است، پس $A \cap \overline{B} = \overline{A} \cap B = A \cap B = \emptyset$.
2. **(ب)** برای $x \in A$، باز بودن می‌دهد $N_r(x) \subseteq A$، پس $N_r(x) \cap B = \emptyset$ و لذا $x \notin \overline{B}$؛ از تقارن نیز $\overline{A} \cap B = \emptyset$ به دست می‌آید.
3. **(پ)** با تثلیث نشان دهید $A \cap B = \emptyset$ و با نامساوی مثلثی باز بودن $A$ و $B$ را بررسی کنید؛ آنگاه (ب) را اعمال کنید.
4. **(ت)** قرار دهید $g(x) = d(p, x)$. بنا بر (پ)، به ازای هر $\delta \in (0, d(p, q))$ باید $x \in X$ وجود داشته باشد که $d(p, x) = \delta$ (وگرنه $A_\delta$ و $B_\delta$ فضای $X$ را ناهمبند می‌کردند). پس $(0, d(p, q)) \subseteq g(X)$ که ناشمارا بودن $X$ را نتیجه می‌دهد.
:::

::::::solution[راه‌حل کامل و استوار]{#solution foldable}

:::tip[جرقهٔ کلیدی]
دو مجموعهٔ بازِ مجزا جداشده‌اند، زیرا هیچ نقطه‌ای از یکی نمی‌تواند نقطهٔ حدی دیگری باشد؛ این واقعیت گوی باز $d(p, q) < \delta$ و ناحیهٔ بیرونی $d(p, q) > \delta$ را جدا می‌کند. در یک فضای همبند با $p \neq q$، هر شعاع میانی $\delta \in (0, d(p, q))$ باید روی $X$ رخ دهد و همین امر $X$ را ناشمارا می‌کند.
:::

:::::proof[بخش (الف): مجموعه‌های بستهٔ مجزا جداشده‌اند]{#proof-part-a}

::::step[گام ۱: کاربرد مشخص‌سازی بستار برای مجموعه‌های بسته]{#step-a-1 cites="closure-of-a-set-and-supremum-membership,separated-sets-and-connectedness"}
فرض کنید $A$ و $B$ زیرمجموعه‌های بستهٔ $X$ با $A \cap B = \emptyset$ باشند. بنا بر [[closure-of-a-set-and-supremum-membership|قضیهٔ ۲.۲۷(ب)]]، یک مجموعه بسته است اگر و تنها اگر با بستار خود برابر باشد؛ پس $\overline{A} = A$ و $\overline{B} = B$. بنابراین:

$$
A \cap \overline{B} = A \cap B = \emptyset
\qquad \text{and} \qquad
\overline{A} \cap B = A \cap B = \emptyset.
$$

بنا بر تعریف ۲.۴۵ ([[separated-sets-and-connectedness]])، $A$ و $B$ جداشده‌اند.
::::

:::::

:::::proof[بخش (ب): مجموعه‌های باز مجزا جداشده‌اند]{#proof-part-b}

::::step[گام ۱: نشان دادن اینکه هیچ‌یک از دو مجموعهٔ باز بستار دیگری را قطع نمی‌کند]{#step-b-1 cites="neighborhoods-limit-points-and-open-closed-sets,closure-of-a-set-and-supremum-membership,separated-sets-and-connectedness"}
فرض کنید $A$ و $B$ زیرمجموعه‌های بازِ $X$ با $A \cap B = \emptyset$ باشند. نقطهٔ دلخواهی چون $x \in A$ را بگیرید. چون $A$ باز است، شعاعی چون $r > 0$ وجود دارد که $N_r(x) \subseteq A$. از آنجا که $A \cap B = \emptyset$ است، نتیجه می‌شود $N_r(x) \cap B = \emptyset$.

به‌ویژه $x \notin B$ است و $x$ نقطهٔ حدی $B$ نیست (زیرا همسایگی $N_r(x)$ هیچ نقطه‌ای از $B$ ندارد). پس $x \notin B \cup B' = \overline{B}$. چون $x \in A$ دلخواه بود، داریم $A \cap \overline{B} = \emptyset$.

با جابه‌جا کردن نقش $A$ و $B$، به ازای هر $y \in B$ شعاعی چون $r' > 0$ وجود دارد که $N_{r'}(y) \subseteq B$، که $N_{r'}(y) \cap A = \emptyset$ و لذا $y \notin \overline{A}$ را می‌دهد. پس $\overline{A} \cap B = \emptyset$ است و $A$ و $B$ جداشده‌اند.
::::

:::::

:::::proof[بخش (پ): زیرمجموعه‌های شعاعی d(p, q) < delta و d(p, q) > delta جداشده‌اند]{#proof-part-c}

::::step[گام ۱: بررسی مجزا بودن و باز بودن A و B]{#step-c-1 uses="step-b-1" cites="metric-spaces-and-standard-examples,neighborhoods-limit-points-and-open-closed-sets"}
نقطهٔ $p \in X$ و $\delta > 0$ را ثابت بگیرید و تعریف کنید:

$$
A = \{q \in X : d(p, q) < \delta\} = N_\delta(p), \qquad B = \{q \in X : d(p, q) > \delta\}.
$$

بنا بر خاصیت تثلیث ترتیب در $\mathbb{R}$، هیچ $q \in X$ نمی‌تواند هم‌زمان $d(p, q) < \delta$ و $d(p, q) > \delta$ باشد؛ پس $A \cap B = \emptyset$.

اکنون باز بودن هر دو مجموعهٔ $A$ و $B$ را در $X$ بررسی می‌کنیم:

1. **باز بودن $A$:** بنا بر قضیهٔ ۲.۱۹ ([[neighborhoods-limit-points-and-open-closed-sets]])، هر همسایگی $N_\delta(p)$ باز است. به‌طور صریح، اگر $q \in A$ باشد، قرار دهید $r = \delta - d(p, q) > 0$؛ برای هر $x \in N_r(q)$، نامساوی مثلثی می‌دهد $d(p, x) \le d(p, q) + d(q, x) < d(p, q) + r = \delta$، پس $N_r(q) \subseteq A$.
2. **باز بودن $B$:** فرض کنید $q \in B$، پس $d(p, q) > \delta$. قرار دهید $r = d(p, q) - \delta > 0$. برای هر $x \in N_r(q)$، نامساوی مثلثی می‌دهد $d(p, q) \le d(p, x) + d(x, q) < d(p, x) + r$، و در نتیجه

$$
d(p, x) > d(p, q) - r = \delta,
$$

پس $x \in B$. بنابراین $N_r(q) \subseteq B$ است و $B$ باز است.

چون $A$ و $B$ دو زیرمجموعهٔ باز و مجزا در $X$ هستند، بخش (ب) نتیجه می‌دهد $A$ و $B$ جداشده‌اند.
::::

:::::

:::::proof[بخش (ت): هر فضای متری همبند با دست‌کم دو نقطه ناشمارا است]{#proof-part-d}

::::step[گام ۱: نشان دادن ناتهی بودن کرهٔ به شعاع delta برای هر delta در (0, d(p, q))]{#step-d-1 uses="step-c-1" cites="separated-sets-and-connectedness,strategy-reexpressing-negations-and-contradiction"}
فرض کنید $X$ یک فضای متری همبند باشد که دست‌کم دو نقطهٔ متمایز $p, q \in X$ ($p \neq q$) دارد. بنا بر مثبت بودن متریک، $D = d(p, q) > 0$.

هر عدد حقیقی $\delta \in (0, D)$ را ثابت بگیرید و تعریف کنید:

$$
A_\delta = \{x \in X : d(p, x) < \delta\}, \qquad B_\delta = \{x \in X : d(p, x) > \delta\}.
$$

بنا بر بخش (پ)، دو مجموعهٔ $A_\delta$ و $B_\delta$ جداشده‌اند. افزون بر این، $p \in A_\delta$ است زیرا $d(p, p) = 0 < \delta$، و $q \in B_\delta$ است زیرا $d(p, q) = D > \delta$؛ پس هر دو مجموعهٔ $A_\delta$ و $B_\delta$ ناتهی‌اند.

به برهان خلف فرض کنید هیچ نقطه‌ای چون $x \in X$ در $d(p, x) = \delta$ صدق نکند. آنگاه به ازای هر $x \in X$، یا $d(p, x) < \delta$ یا $d(p, x) > \delta$ برقرار است و لذا $X = A_\delta \cup B_\delta$. این رابطه $X$ را به شکل اجتماع دو مجموعهٔ جداشدهٔ ناتهی می‌نویسد که با همبندی $X$ تناقض دارد. بنابراین به ازای هر $\delta \in (0, D)$ دست‌کم یک نقطهٔ $x \in X$ وجود دارد به‌طوری که $d(p, x) = \delta$.
::::

::::step[گام ۲: نتیجه گرفتن ناشمارا بودن X از تصویر تابع فاصله]{#step-d-2 uses="step-d-1" cites="theorem-uncountability-of-perfect-sets,countable-sets-and-infinite-subsets"}
نگاشت $g : X \to \mathbb{R}$ را با ضابطهٔ $g(x) = d(p, x)$ تعریف کنید. گام ۱ نشان می‌دهد $(0, D) \subseteq g(X)$.

اکنون بازهٔ $[D/4, 3D/4] \subseteq (0, D)$ یک زیرمجموعهٔ کامل و ناتهی از $\mathbb{R}^1$ است (بسته، کران‌دار و هر نقطهٔ آن نقطهٔ حدی است). پس بنا بر [[theorem-uncountability-of-perfect-sets|قضیهٔ ۲.۴۳]] ناشمارا است و در نتیجه $(0, D)$ بنا بر قضیهٔ ۲.۸ ([[countable-sets-and-infinite-subsets]]) نیز ناشمارا است.

اگر $X$ متناهی یا شمارا می‌بود، آنگاه تصویر $g(X) = \{g(x) : x \in X\}$ حداکثر شمارا بود (یا متناهی و یا به صورت فهرست $\{g(x_1), g(x_2), \dots\}$ اندیس‌گذاری‌شده با $\mathbb{N}$). اما شمول $(0, D) \subseteq g(X)$ بنا بر قضیهٔ ۲.۸ ایجاب می‌کرد $(0, D)$ حداکثر شمارا باشد که تناقض است. بنابراین $X$ ناشمارا است.
::::

:::::

::::::

:::pitfall[خطاهای رایج و حالت‌های مرزی]
1. **به کار بردن یک $\delta$ ثابت به‌جای تغییر دادن $\delta \in (0, D)$:** بخش (پ) جداشدگی $A_\delta$ و $B_\delta$ را برای یک $\delta$ ثابت نشان می‌دهد. بخش (ت) مستلزم اعمال بخش (پ) برای **هر** $\delta \in (0, D)$ است تا تمام قطعهٔ ناشمارای $(0, D)$ در بردِ $x \mapsto d(p, x)$ پوشش داده شود.
2. **نادیده گرفتن شرط «دست‌کم دو نقطه» در (ت):** یک فضای متری تک‌نقطه‌ای $X = \{p\}$ (و نیز مجموعهٔ تهی $\emptyset$) به‌طور تهی همبند است، در حالی که متناهی است! شرط $p \neq q$ برای تضمین $D = d(p, q) > 0$ و ناتهی بودن $(0, D)$ ضروری است.
3. **فراموش کردن بررسی $A_\delta \neq \emptyset$ و $B_\delta \neq \emptyset$:** ناهمبندی مستلزم نوشتن $X = A_\delta \cup B_\delta$ با مجموعه‌های جداشدهٔ **ناتهی** است. تحقیق $p \in A_\delta$ و $q \in B_\delta$ الزامی است.
:::

:::remark[نگرش کلان و پیوندها]
بخش (ت) تضاد ساختاری چشمگیری میان فضاهای متری شمارا و فضاهای متری همبند آشکار می‌کند: **هیچ فضای متری شمارایی با بیش از یک نقطه نمی‌تواند همبند باشد**. به‌ویژه، $\mathbb{Q}$، $\mathbb{Z}$ و هر زیرمجموعهٔ شمارای $\mathbb{R}^k$ با دست‌کم دو نقطه ناهمبند (و در واقع کاملاً ناهمبند) است.

همچنین توجه کنید که برهان (ت) در باطن تابع پیوستهٔ حقیقی‌مقدار $g(x) = d(p, x)$ را می‌سازد و خاصیت مقدار میانی را برای آن با توپولوژی فصل ۲ ثابت می‌کند، که پیش‌درآمدی بر قضیهٔ ۴.۲۲ است.
:::
