---
uid: MK-XB3FZJ
kind: problem
subtype: university_proof
slug: rudin-ch2-ex-05
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:037663004127"
translators:
  - "process:ai-translator/2.0"
title_fa: 'تمرین ۲.۵ رودین — ساخت مجموعهٔ کران‌دار با دقیقاً سه نقطهٔ حدی'
title_en: 'Rudin Exercise 2.5 — Bounded Set of Real Numbers with Exactly Three Limit Points'
aliases:
  - تمرین ۵ فصل ۲ رودین
slogan_fa: 'اجتماع سه دنبالهٔ منتقل‌شدهٔ 1 + 1/n، 2 + 1/n و 3 + 1/n مجموعه‌ای کران‌دار در [1, 4] با مجموعهٔ نقاط حدی {1, 2, 3} می‌سازد'
slogan_en: 'Shifting {1/n} to 1, 2, and 3 yields a bounded subset of [1, 4] whose set of limit points is {1, 2, 3}.'
msc_primary: '54E35'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: create
bloom_knowledge: procedural
dok: 3
answer_type: proof
sources:
  - 'rudin-pma-3e#Ch2.Ex5:p43'
authors:
  - 'human:arsalan-dalvand'
created: '2026-12-04T15:15:00Z'
updated: '2026-12-04T15:15:00Z'
rel_requires:
  - neighborhoods-limit-points-and-open-closed-sets
  - neighborhoods-open-and-infinite-limit-points
  - archimedean-property-and-density-of-q
rel_uses_technique:
  - strategy-proving-existential-goals
  - strategy-disjunction-and-proof-by-cases
tags:
  - نقطه_حدی
  - مجموعه_کراندار
  - همسایگی
  - توپولوژی_متری
  - رودین
---

:::question[تمرین ۲.۵ — ساخت مجموعهٔ کران‌دار با دقیقاً سه نقطهٔ حدی]{#problem}
:goal[مجموعه‌ای کران‌دار از اعداد حقیقی بسازید که دقیقاً سه نقطهٔ حدی داشته باشد]{#G}.
:::

:::hint[راهنمایی ۱: صورت‌بندی و چیدمان]{#tier-1 tier=1 foldable}
مجموعهٔ نمونهٔ $\{1/n : n \in \mathbb{Z}^+\}$ را در $\mathbb{R}$ به یاد آورید که در $(0, 1]$ کران‌دار است و $0$ یگانه نقطهٔ حدی آن است ([[neighborhoods-limit-points-and-open-closed-sets|همسایگی، نقطهٔ حدی و مجموعه‌های باز و بسته]]). چگونه می‌توانید این بلوک تک‌نقطه‌ای را در سه موقعیت متمایز تکرار کنید؟
:::

:::hint[راهنمایی ۲: ایدهٔ کلیدی و ابزارها]{#tier-2 tier=2 foldable}
برای $k \in \{1, 2, 3\}$ قرار دهید $E_k = \{k + 1/n : n \in \mathbb{Z}^+\}$ و $E = E_1 \cup E_2 \cup E_3$ را بسازید. دو نکته را مستقیماً از تعریف همسایگی و خاصیت ارشمیدسی ([[archimedean-property-and-density-of-q|خاصیت ارشمیدسی و چگالی گویاها]]) ثابت کنید: نخست آنکه $E_k' = \{k\}$، و دوم آنکه $(E_1 \cup E_2 \cup E_3)' = E_1' \cup E_2' \cup E_3'$.
:::

:::hint[راهنمایی ۳: اسکلت برهان]{#tier-3 tier=3 foldable}
1. مجموعهٔ $E = \{1 + 1/n : n \in \mathbb{Z}^+\} \cup \{2 + 1/n : n \in \mathbb{Z}^+\} \cup \{3 + 1/n : n \in \mathbb{Z}^+\}$ را معرفی کنید.
2. بررسی کنید که $E \subseteq (1, 4]$ و در نتیجه $|x| < 5$ برای هر $x \in E$ است، پس $E$ کران‌دار است.
3. برای هر $k \in \{1, 2, 3\}$ با خاصیت ارشمیدسی نشان دهید $k \in E_k'$، و حالت‌های $p \neq k$ ($p < k$، $p > k + 1$، و $k < p \le k + 1$) را بررسی کنید تا همسایگی $N_r(p)$ مجزا از $E_k \setminus \{p\}$ بسازید.
4. نشان دهید $(E_1 \cup E_2 \cup E_3)' = E_1' \cup E_2' \cup E_3' = \{1, 2, 3\}$.
:::

:::::solution[راه‌حل کامل و استوار]{#solution foldable}

:::tip[جرقهٔ کلیدی]
دنبالهٔ پایهٔ $\{1/n : n \in \mathbb{Z}^+\}$ را به سه مرکز $1$، $2$ و $3$ منتقل کنید تا هر بخش دقیقاً یک نقطهٔ حدی بسازد. اجتماع متناهی این سه بخش کران‌دار می‌ماند و نقاط حدی آن‌ها با هم جمع می‌شوند.
:::

**ساختار:** فرض کنید $\mathbb{Z}^+ = \{1, 2, 3, \dots\}$ باشد. برای هر $k \in \{1, 2, 3\}$ تعریف می‌کنیم:
$$
E_k = \left\{k + \frac{1}{n} : n \in \mathbb{Z}^+\right\},
$$
و قرار می‌دهیم:
$$
\begin{aligned}
E &= E_1 \cup E_2 \cup E_3 \\
  &= \left\{1 + \frac{1}{n} : n \in \mathbb{Z}^+\right\} \cup \left\{2 + \frac{1}{n} : n \in \mathbb{Z}^+\right\} \cup \left\{3 + \frac{1}{n} : n \in \mathbb{Z}^+\right\} \subseteq \mathbb{R}.
\end{aligned}
$$

::::proof[اثبات کران‌دار بودن E و تساوی E' = {1, 2, 3}]

:::step[گام ۱: بررسی کران‌دار بودن E]{cites="neighborhoods-limit-points-and-open-closed-sets"}
برای هر $n \in \mathbb{Z}^+$ داریم $0 < 1/n \le 1$؛ بنابراین برای $k \in \{1, 2, 3\}$ نامساوی‌های $k < k + 1/n \le k + 1$ برقرار است. در نتیجه هر $x \in E$ در $1 < x \le 4$ صدق می‌کند و داریم:
$$
d(x, 0) = |x - 0| = x < 5 \qquad (\forall x \in E).
$$
بنا بر تعریف ۲.۱۸(خ) رودین ([[neighborhoods-limit-points-and-open-closed-sets|همسایگی، نقطهٔ حدی و مجموعه‌های باز و بسته]])، $E$ در $\mathbb{R}$ کران‌دار است.
:::

:::step[گام ۲: اثبات نقطهٔ حدی بودن k برای E_k به ازای k در {1, 2, 3}]{cites="archimedean-property-and-density-of-q,neighborhoods-limit-points-and-open-closed-sets"}
عدد $k \in \{1, 2, 3\}$ را ثابت بگیرید و فرض کنید $r > 0$ دلخواه باشد. بنا بر خاصیت ارشمیدسی $\mathbb{R}$ ([[archimedean-property-and-density-of-q|خاصیت ارشمیدسی و چگالی گویاها]])، عددی مانند $n \in \mathbb{Z}^+$ وجود دارد به طوری که $n > 1/r$، و در نتیجه $0 < 1/n < r$. قرار می‌دهیم $q = k + 1/n \in E_k$. چون $1/n > 0$ است، داریم $q \neq k$ و
$$
|q - k| = \frac{1}{n} < r,
$$
پس $q \in N_r(k) \cap (E_k \setminus \{k\})$. از آنجا که $r > 0$ دلخواه بود، نتیجه می‌شود $k \in E_k'$.
:::

:::step[گام ۳: اثبات اینکه هیچ عدد حقیقی دیگری در E_k' نیست]{cites="archimedean-property-and-density-of-q,strategy-disjunction-and-proof-by-cases"}
عدد $k \in \{1, 2, 3\}$ را ثابت بگیرید و فرض کنید $p \in \mathbb{R} \setminus \{k\}$ باشد. شعاع $r > 0$ را چنان می‌سازیم که $N_r(p) \cap (E_k \setminus \{p\}) = \emptyset$:

1. **حالت ۱ ($p < k$):** قرار دهید $r = k - p > 0$. هر $x \in E_k$ در $x > k$ صدق می‌کند، پس $|x - p| = x - p > k - p = r$. بنابراین $N_r(p) \cap E_k = \emptyset$.
2. **حالت ۲ ($p > k + 1$):** قرار دهید $r = p - (k + 1) > 0$. هر $x \in E_k$ در $x \le k + 1$ صدق می‌کند، پس $|x - p| = p - x \ge p - (k + 1) = r$. بنابراین $N_r(p) \cap E_k = \emptyset$.
3. **حالت ۳ ($k < p \le k + 1$):** بگذارید $\delta = p - k > 0$. بنا بر خاصیت ارشمیدسی، $N \in \mathbb{Z}^+$ را چنان برمی‌گزینیم که $N > 1/\delta$؛ یعنی $1/N < \delta$ و $k + 1/N < p$. برای هر $n \ge N$ داریم $k + 1/n \le k + 1/N < p$، پس $|p - (k + 1/n)| \ge p - (k + 1/N) > 0$. تعریف می‌کنیم:
   $$
   \begin{aligned}
   r = \min\Biggl(&\left\{p - k - \frac{1}{N}\right\} \\
                &\cup \left\{\left|p - \left(k + \frac{1}{n}\right)\right| : 1 \le n \le N - 1,\; k + \frac{1}{n} \neq p\right\}\Biggr).
   \end{aligned}
   $$
   از آنجا که این مقدار مینیممِ یک مجموعهٔ متناهیِ ناتهی از اعداد حقیقی اکیداً مثبت است، داریم $r > 0$. بنا بر ساخت، هر $x \in E_k \setminus \{p\}$ در $|p - x| \ge r$ صدق می‌کند؛ پس $N_r(p) \cap (E_k \setminus \{p\}) = \emptyset$.

در هر سه حالت داریم $p \notin E_k'$. از ترکیب گام‌های ۲ و ۳ نتیجه می‌شود $E_k' = \{k\}$ برای هر $k \in \{1, 2, 3\}$.
:::

:::step[گام ۴: محاسبهٔ E' با جمع‌پذیری متناهی نقاط حدی]{proves="G"}
نشان می‌دهیم $E' = E_1' \cup E_2' \cup E_3'$:
1. اگر $p \in E_k'$ برای یک $k \in \{1, 2, 3\}$ باشد، آنگاه هر همسایگی $N_r(p)$ نقطه‌ای مانند $q \in E_k \setminus \{p\} \subseteq E \setminus \{p\}$ را در بر می‌گیرد، پس $p \in E'$. در نتیجه $E_1' \cup E_2' \cup E_3' \subseteq E'$.
2. برعکس، فرض کنید $p \notin E_1' \cup E_2' \cup E_3'$. آنگاه برای هر $k \in \{1, 2, 3\}$ شعاعی چون $r_k > 0$ وجود دارد به طوری که $N_{r_k}(p) \cap (E_k \setminus \{p\}) = \emptyset$. با قرار دادن $r = \min(r_1, r_2, r_3) > 0$ داریم $N_r(p) \subseteq N_{r_k}(p)$ برای هر $k$، و لذا
   $$
   N_r(p) \cap (E \setminus \{p\}) = \bigcup_{k=1}^{3} \Big(N_r(p) \cap (E_k \setminus \{p\})\Big) = \emptyset.
   $$
   بنابراین $p \notin E'$.

در نتیجه $E' = E_1' \cup E_2' \cup E_3' = \{1, 2, 3\}$ است؛ پس $E$ زیرمجموعه‌ای کران‌دار از $\mathbb{R}$ است که دقیقاً سه نقطهٔ حدی دارد و ($G$) برقرار است. $\blacksquare$
:::

::::

:::::

:::pitfall[خطاهای رایج و حالت‌های مرزی]
1. **اشتباه گرفتن نقاط حدی با عضوهای $E$:** هر عضو $k + 1/n \in E$ یک *نقطهٔ تنها (منفرد)* از $E$ است و نقطهٔ حدی نیست، حال آنکه سه نقطهٔ حدی $1, 2, 3$ اصلاً به $E$ تعلق ندارند. نقاط حدی یک مجموعه لزوماً عضو خود مجموعه نیستند ([[neighborhoods-limit-points-and-open-closed-sets|همسایگی، نقطهٔ حدی و مجموعه‌های باز و بسته]]).
2. **انتخاب بازهٔ باز، یا بررسی نکردن حالت ۳ ($k < p \le k + 1$):** هر بازهٔ باز $(a, b)$ با $a < b$ دارای *ناشمارا* نقطهٔ حدی ($[a, b]$) است، نه تعداد متناهی. از سوی دیگر، هنگام بررسی $E_k$ نباید از نقاط $p \in E_k$ (مانند $p = k + 1/2$) غافل شد. بدون گرفتن مینیمم فاصله تا جمله‌های متناهی $1 \le n < N$، استدلال همسایگی ناتمام می‌ماند.
3. **کران‌دار نبودن مجموعهٔ ساخته‌شده:** برای نمونه، مجموعهٔ $\{1/n : n \in \mathbb{Z}^+\} \cup \mathbb{Z}$ کران‌دار نیست، هرچند مجموعهٔ نقاط حدی آن ($\{0\}$) متناهی است. افزودن یک مجموعهٔ متناهی مانند $\{1, 2, 3\}$ نیز هیچ نقطهٔ حدی‌ای نمی‌سازد (قضیهٔ ۲.۲۰، [[neighborhoods-open-and-infinite-limit-points|همسایگی‌های باز و نامتناهی بودن نقاط حدی]]).
:::

:::remark[نگرش کلان و پیوندها]
این ساخت بی‌درنگ به **هر** مجموعهٔ متناهی $F = \{c_1, \dots, c_m\} \subseteq \mathbb{R}$ تعمیم می‌یابد: با انتخاب $\varepsilon > 0$ کوچک‌تر از $\min_{i \neq j} |c_i - c_j|$ (یا انتقال سادهٔ $1/n$) و تعریف $E = \bigcup_{i=1}^m \{c_i + 1/n : n \in \mathbb{Z}^+\}$، مجموعهٔ $E$ کران‌دار و $E' = F$ می‌شود. شگفت‌تر آنکه در تمرین ۲.۱۳ رودین همین ایده پیش برده می‌شود تا مجموعهٔ فشرده‌ای با مجموعه‌ای *شمارای نامتناهی* از نقاط حدی ساخته شود. همچنین توجه کنید که گام ۴ اتحادپذیری کلیِ $(A \cup B)' = A' \cup B'$ را در هر فضای متری ثابت می‌کند.
:::
