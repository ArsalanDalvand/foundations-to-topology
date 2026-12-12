---
uid: MK-Z9CK4S
kind: problem
subtype: university_proof
slug: rudin-ch2-ex-06
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:96efbcfa72a3"
translators:
  - "process:ai-translator/2.0"
title_fa: "تمرین ۲.۶ رودین — بسته بودن E'، برابری نقاط حدی E و بستار آن، و مثال نقض برای E' و E''"
title_en: "Rudin Exercise 2.6 — Closedness of Derived Sets and Limit Points of Closures"
aliases:
  - تمرین ۶ فصل ۲ رودین
slogan_fa: "مجموعهٔ نقاط حدی E' همواره بسته است و E و بستار آن نقاط حدی یکسانی دارند، ولی E و E' لزوماً نقاط حدی یکسانی ندارند"
slogan_en: "E' is always closed and (closure(E))' = E', yet E and E' need not share the same limit points."
msc_primary: '54E35'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: analyze
bloom_knowledge: procedural
dok: 3
answer_type: proof
sources:
  - 'rudin-pma-3e#Ch2.Ex6:p43'
authors:
  - 'human:arsalan-dalvand'
created: '2026-12-04T15:15:00Z'
updated: '2026-12-04T15:15:00Z'
rel_requires:
  - neighborhoods-limit-points-and-open-closed-sets
  - neighborhoods-open-and-infinite-limit-points
  - open-closed-duality-and-arbitrary-unions
  - closure-of-a-set-and-supremum-membership
rel_applies_theorem:
  - open-closed-duality-and-arbitrary-unions
  - closure-of-a-set-and-supremum-membership
rel_uses_technique:
  - strategy-proving-universal-goals
tags:
  - مجموعه_مشتق
  - نقطه_حدی
  - بستار
  - مجموعه_بسته
  - مثال_نقض
  - رودین
---

:::question[تمرین ۲.۶ — بسته بودن مجموعهٔ نقاط حدی و نقاط حدی بستار]{#problem}
فرض کنید :hyp[$E'$ مجموعهٔ همهٔ نقاط حدی یک مجموعهٔ $E$ در فضای متری $X$ باشد]{#H1}.
1. ثابت کنید :goal[$E'$ بسته است]{#G1}.
2. ثابت کنید :goal[$E$ و $\overline{E}$ نقاط حدی یکسانی دارند، یعنی $(\overline{E})' = E'$]{#G2}. *(یادآوری: $\overline{E} = E \cup E'$.)*
3. :goal[آیا $E$ و $E'$ همواره نقاط حدی یکسانی دارند؟]{#G3}
:::

:::hint[راهنمایی ۱: صورت‌بندی و چیدمان]{#tier-1 tier=1 foldable}
برای بخش ۱، بنا بر قضیهٔ ۲.۲۳ رودین ([[open-closed-duality-and-arbitrary-unions|دوگانی باز و بسته و اجتماع‌های دلخواه]]) نشان دهید $(E')^c$ باز است. اگر $p \notin E'$ باشد، شعاعی چون $r > 0$ هست که $N_r(p) \cap (E \setminus \{p\}) = \emptyset$. مراقب باشید: ممکن است خودِ $p$ عضو $E$ باشد!
:::

:::hint[راهنمایی ۲: ایدهٔ کلیدی و ابزارها]{#tier-2 tier=2 foldable}
وقتی $q \in N_r(p)$ و $q \neq p$ باشد، شعاع پیرامون $q$ را به $\delta = \min(r - d(p, q),\, d(p, q)) > 0$ کوچک کنید. این کار تضمین می‌کند که $N_\delta(q) \subseteq N_r(p) \setminus \{p\}$ است و بنابراین $N_\delta(q)$ هیچ نقطه‌ای از $E$ ندارد. دقیقاً همین ترفند کوچک کردن شعاع در بخش ۲ نیز $(\overline{E})' \subseteq E'$ را ثابت می‌کند. برای بخش ۳، مجموعهٔ $E = \{1/n : n \in \mathbb{Z}^+\}$ را در $\mathbb{R}$ بیازمایید.
:::

:::hint[راهنمایی ۳: اسکلت برهان]{#tier-3 tier=3 foldable}
1. باز بودن $(E')^c$ را نشان دهید: اگر $p \notin E'$، همسایگی $N_r(p)$ تهی از $E \setminus \{p\}$ برگزینید؛ برای هر $q \in N_r(p)$ با $q \neq p$، از $\delta = \min(r - d(p, q),\, d(p, q))$ استفاده کنید تا ثابت شود $q \notin E'$.
2. شمول $E' \subseteq (\overline{E})'$ را مستقیماً از $E \subseteq \overline{E}$ نتیجه بگیرید، و شمول $(\overline{E})' \subseteq E'$ را با جایگزین کردن نقطهٔ نزدیکِ $q \in E' \cap N_r(p)$ با یک نقطهٔ $y \in E \cap N_\delta(q) \subseteq N_r(p) \setminus \{p\}$ ثابت کنید.
3. به بخش ۳ پاسخ **خیر** بدهید و مثال نقض $E = \{1/n : n \in \mathbb{Z}^+\} \subseteq \mathbb{R}$ را بیاورید که در آن $E' = \{0\}$ و $(E')' = \varnothing$ است.
:::

:::::solution[راه‌حل کامل و استوار]{#solution foldable}

:::tip[جرقهٔ کلیدی]
برای اثبات باز بودن $(E')^c$ و شمول $(\overline{E})' \subseteq E'$، شعاع همسایگی پیرامون $q \neq p$ را به $\delta = \min(r - d(p,q),\, d(p,q))$ کاهش دهید تا نقطهٔ $p$ کنار گذاشته شود. با این حال، گذر به $E'$ با حذف نقاط تنهای $E$ ممکن است نقاط حدی را از بین ببرد.
:::

::::proof[بسته بودن E'، برابری نقاط حدی بستار با E'، و مثال نقض برای E'']

:::step[گام ۱: اثبات بسته بودن E']{uses="H1" proves="G1" cites="open-closed-duality-and-arbitrary-unions,neighborhoods-limit-points-and-open-closed-sets"}
بنا بر قضیهٔ ۲.۲۳ رودین ([[open-closed-duality-and-arbitrary-unions|دوگانی باز و بسته و اجتماع‌های دلخواه]])، $E'$ در $X$ بسته است اگر و تنها اگر متمم آن $(E')^c = X \setminus E'$ باز باشد.

فرض کنید $p \in (E')^c$ باشد، پس $p$ نقطهٔ حدی $E$ نیست. بنا بر تعریف ([[neighborhoods-limit-points-and-open-closed-sets|همسایگی، نقطهٔ حدی و مجموعه‌های باز و بسته]])، شعاعی چون $r > 0$ وجود دارد به طوری که همسایگی $N_r(p)$ هیچ نقطه‌ای از $E$ جز احیاناً خودِ $p$ ندارد؛ یعنی
$$
N_r(p) \cap (E \setminus \{p\}) = \emptyset.
$$
ادعا می‌کنیم $N_r(p) \subseteq (E')^c$. هر $q \in N_r(p)$ دلخواه را در نظر بگیرید:
1. اگر $q = p$ باشد، بنا بر فرض $q \notin E'$ است.
2. اگر $q \neq p$ باشد، آنگاه $0 < d(p, q) < r$. قرار دهید:
   $$
   \delta = \min\big(r - d(p, q),\, d(p, q)\big) > 0.
   $$
   برای هر $x \in N_\delta(q)$، بنا بر نامساوی مثلثی داریم:
   $$
   d(p, x) \le d(p, q) + d(q, x) < d(p, q) + \big(r - d(p, q)\big) = r,
   $$
   پس $x \in N_r(p)$. افزون بر این، $x \neq p$ است، زیرا اگر $x = p$ بود آنگاه $d(q, x) = d(p, q) \ge \delta$ می‌شد که با $x \in N_\delta(q)$ در تناقض است. بنابراین $N_\delta(q) \subseteq N_r(p) \setminus \{p\}$، که نتیجه می‌دهد:
   $$
   N_\delta(q) \cap E \subseteq \big(N_r(p) \setminus \{p\}\big) \cap E = \emptyset.
   $$
   در نتیجه $N_\delta(q)$ هیچ نقطه‌ای از $E$ ندارد و بنابراین $q \notin E'$.

پس $N_r(p) \subseteq (E')^c$ است و $p$ نقطهٔ درونی $(E')^c$ به شمار می‌رود. چون $p \in (E')^c$ دلخواه بود، $(E')^c$ باز است و در نتیجه $E'$ بسته است؛ که ($G1$) را ثابت می‌کند.
:::

:::step[گام ۲: اثبات همسانی نقاط حدی E و بستار آن]{uses="H1" proves="G2" cites="closure-of-a-set-and-supremum-membership"}
بنا بر تعریف ۲.۲۶ رودین ([[closure-of-a-set-and-supremum-membership|بستار مجموعه و عضویت سوپریمم در بستار]])، داریم $\overline{E} = E \cup E'$. تساوی $(\overline{E})' = E'$ را با شمول دوطرفه ثابت می‌کنیم:

1. **$E' \subseteq (\overline{E})'$:** فرض کنید $p \in E'$ باشد. برای هر $r > 0$، نقطه‌ای چون $q \in E$ وجود دارد به طوری که $q \neq p$ و $d(p, q) < r$. از آنجا که $E \subseteq \overline{E}$ است، داریم $q \in \overline{E}$ با $q \neq p$ و $q \in N_r(p)$. پس $p \in (\overline{E})'$.
2. **$(\overline{E})' \subseteq E'$:** فرض کنید $p \in (\overline{E})'$ و $r > 0$ دلخواه باشد. چون $p$ نقطهٔ حدی $\overline{E}$ است، نقطه‌ای چون $q \in \overline{E}$ با $q \neq p$ و $d(p, q) < r$ وجود دارد. از آنجا که $\overline{E} = E \cup E'$ است، دو حالت پیش می‌آید:
   * اگر $q \in E$ باشد، بی‌درنگ داریم $q \in N_r(p) \cap (E \setminus \{p\})$.
   * اگر $q \in E'$ باشد، قرار دهید $\delta = \min\big(r - d(p, q),\, d(p, q)\big) > 0$. چون $q$ نقطهٔ حدی $E$ است، نقطه‌ای چون $y \in E$ وجود دارد که $y \neq q$ و $d(q, y) < \delta$. بنا بر نامساوی مثلثی داریم:
     $$
     d(p, y) \le d(p, q) + d(q, y) < d(p, q) + \big(r - d(p, q)\big) = r,
     $$
     و همچنین $y \neq p$ زیرا $d(p, y) \ge d(p, q) - d(q, y) > d(p, q) - d(p, q) = 0$. پس $y \in N_r(p) \cap (E \setminus \{p\})$.

در هر دو حالت، $N_r(p)$ نقطه‌ای از $E \setminus \{p\}$ را در بر دارد. چون $r > 0$ دلخواه بود، $p \in E'$ است. بنابراین $(\overline{E})' = E'$ و ($G2$) ثابت می‌شود.
:::

:::step[گام ۳: رد تساوی E' = E'' با مثال نقض صریح]{proves="G3" cites="neighborhoods-open-and-infinite-limit-points,archimedean-property-and-density-of-q"}
**پاسخ بخش ۳:** **خیر**، $E$ و $E'$ همواره نقاط حدی یکسانی ندارند.

فضای $X = \mathbb{R}$ با متریک اقلیدسی $d(x, y) = |x - y|$ و مجموعهٔ زیر را در نظر بگیرید:
$$
E = \left\{\frac{1}{n} : n \in \mathbb{Z}^+\right\}.
$$
نخست نشان می‌دهیم $E' = \{0\}$:
* برای هر $r > 0$، خاصیت ارشمیدسی ([[archimedean-property-and-density-of-q|خاصیت ارشمیدسی و چگالی گویاها]]) عددی مانند $n \in \mathbb{Z}^+$ با $n > 1/r$ می‌دهد؛ پس $1/n \in E$، $1/n \neq 0$ و $|1/n - 0| = 1/n < r$؛ بنابراین $0 \in E'$.
* برای هر $p \in \mathbb{R} \setminus \{0\}$، اگر $p < 0$ باشد داریم $N_{-p}(p) \cap E = \emptyset$؛ اگر $p > 1$ باشد داریم $N_{p-1}(p) \cap E = \emptyset$؛ و اگر $0 < p \le 1$ باشد، با انتخاب $N \in \mathbb{Z}^+$ چنان‌که $1/N < p$ و تعریف
  $$
  \begin{aligned}
  r = \min\Biggl(&\left\{p - \frac{1}{N}\right\} \\
               &\cup \left\{\left|p - \frac{1}{n}\right| : 1 \le n \le N - 1,\; \frac{1}{n} \neq p\right\}\Biggr) > 0
  \end{aligned}
  $$
  داریم $N_r(p) \cap (E \setminus \{p\}) = \emptyset$. بنابراین $E' = \{0\}$.

با این حال، $E' = \{0\}$ مجموعه‌ای متناهی (تک‌عضوی) است و بنا بر قضیهٔ ۲.۲۰ رودین ([[neighborhoods-open-and-infinite-limit-points|همسایگی‌های باز و نامتناهی بودن نقاط حدی]])، یک مجموعهٔ متناهی هیچ نقطهٔ حدی ندارد. پس
$$
E'' = (E')' = \{0\}' = \varnothing.
$$
چون $E' = \{0\} \neq \varnothing = (E')'$ است، $E$ و $E'$ نقاط حدی یکسانی ندارند و ($G3$) پاسخ داده می‌شود. $\blacksquare$
:::

::::

:::::

:::pitfall[خطاهای رایج و حالت‌های مرزی]
1. **فرض کردن $N_r(p) \cap E = \emptyset$ هنگام $p \notin E'$:** اگر $p \in E$ یک *نقطهٔ منفرد (ایزوله)* از $E$ باشد، آنگاه $p \notin E'$ است، هرچند برای هر $r > 0$ داریم $p \in N_r(p) \cap E$! ما تنها $N_r(p) \cap (E \setminus \{p\}) = \emptyset$ را داریم. دقیقاً به همین دلیل در گام ۱ با انتخاب $\delta = \min(r - d(p, q),\, d(p, q))$ نقطهٔ $p$ را از $N_\delta(q)$ بیرون می‌گذاریم.
2. **پنداشتن برقراری کلی $E'' = E'$ به سبب $(\overline{E})' = E'$:** افزودن $E'$ به $E$ نقطهٔ حدی تازه‌ای نمی‌آفریند ($(\overline{E})' = E'$) و $\overline{E}$ را بسته می‌کند. در مقابل، *کنار گذاشتن* $E \setminus E'$ و گذر به $E'$ می‌تواند نقاط حدی را از میان ببرد. برای $E = \{1/n : n \in \mathbb{Z}^+\}$، نقطهٔ $0$ تنها به واسطهٔ نقاط $1/n \in E$ نقطهٔ حدی $E$ بود، اما پس از حذف آن‌ها در $E'$ تنها می‌شود.
3. **نکته دربارهٔ فضاهای توپولوژیک عام در برابر فضاهای متری:** گام ۱ از خاصیت جداسازی متری ($d(p, q) > 0$ برای $q \neq p$) بهره می‌برد تا $N_\delta(q)$ از $p$ بگذرد. در فضاهای توپولوژیک غیر-$T_1$، مجموعهٔ مشتق $E'$ لزوماً بسته نیست، حال آنکه در هر فضای متری $E'$ همواره بسته است.
:::

:::remark[نگرش کلان و پیوندها]
ترکیب بخش ۱ با قضیهٔ ۲.۲۷ رودین ([[closure-of-a-set-and-supremum-membership|بستار مجموعه و عضویت سوپریمم در بستار]]) روشن می‌سازد که چرا بستار توپولوژیک **خودتوان** است ($\overline{\overline{E}} = \overline{E}$). چون $E'$ بسته است، همواره $(E')' \subseteq E'$ برقرار است (گرچه شمول می‌تواند اکید باشد، چنان‌که در بخش ۳ دیدیم). بنابراین $\overline{\overline{E}} = \overline{E} \cup (\overline{E})' = (E \cup E') \cup E' = E \cup E' = \overline{E}$.
:::
