---
uid: MK-C9G197
kind: problem
subtype: university_proof
slug: rudin-ch2-ex-20
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:c3bac2e8924a"
translators:
  - "process:ai-translator/2.0"
title_fa: تمرین ۲.۲۰ رودین — همبندی بستار و ناهمبندیِ ممکنِ درون مجموعه‌های همبند
title_en: Rudin Ex. 2.20 — Closures and Interiors of Connected Sets
aliases: []
slogan_fa: اثبات همبند بودن همیشگی بستارِ هر مجموعهٔ همبند در فضای متری دلخواه و ارائهٔ مثال نقض دو قرص بستهٔ مماس در R^2 برای ناهمبند بودن درون
slogan_en: Proving the closure of any connected set is connected, and giving two tangent closed unit disks in R^2 whose interior is disconnected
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
  - rudin-pma-3e#Ex2.20:p44
authors:
  - human:arsalan-dalvand
created: '2026-12-04T15:30:00Z'
updated: '2026-12-04T15:30:00Z'
rel_requires:
  - separated-sets-and-connectedness
  - closure-of-a-set-and-supremum-membership
  - theorem-connected-subsets-of-r
  - neighborhoods-limit-points-and-open-closed-sets
rel_applies_theorem:
  - separated-sets-and-connectedness
  - closure-of-a-set-and-supremum-membership
  - theorem-connected-subsets-of-r
  - rudin-ch2-ex-19
rel_uses_technique:
  - strategy-reexpressing-negations-and-contradiction
  - strategy-proving-existential-goals
tags:
  - همبندی
  - بستار
  - درون
  - مثال_نقض
  - صفحه_اقلیدسی
  - رودین_فصل_۲
---

:::question[تمرین ۲.۲۰ — بستار و درون مجموعه‌های همبند]{#problem}
آیا بستار و درونِ مجموعه‌های همبند همیشه همبندند؟ (به زیرمجموعه‌های $\mathbb{R}^2$ بنگرید.)
:::

:::hint[راهنمایی ۱: صورت‌بندی و چیدمان]{#tier-1 tier=1 foldable}
پرسش را به دو ادعای مستقل بشکنید. نخست آزمون کنید که آیا بستار $\overline{E}$ برای هر زیرمجموعهٔ همبند $E$ در یک فضای متری دلخواه $X$ باید همبند باشد. دوم بررسی کنید که آیا درون $E^\circ$ برای یک زیرمجموعهٔ همبند $E \subseteq \mathbb{R}^2$ لزوماً همبند است.
:::

:::hint[راهنمایی ۲: ایدهٔ کلیدی و ابزارها]{#tier-2 tier=2 foldable}
برای بستار: اگر $\overline{E} = A \cup B$ با $A$ و $B$ جداشده باشد، با $E$ اشتراک بگیرید تا قطعه‌های جداشدهٔ $E \cap A$ و $E \cap B$ به دست آیند. آنگاه همبندی $E$ ایجاب می‌کند $E \subseteq A$ (یا $E \subseteq B$) و با [[closure-of-a-set-and-supremum-membership|قضیهٔ ۲.۲۷(پ)]] به $\overline{E} \subseteq \overline{A}$ و تناقض با $B \neq \emptyset$ می‌رسید. برای درون: دو گوی باز واحد در $\mathbb{R}^2$ را با اجتماع دو قرص بستهٔ مماس در $(0, 0)$ به هم بچسبانید.
:::

:::hint[راهنمایی ۳: اسکلت برهان]{#tier-3 tier=3 foldable}
1. **بستارها (بله، همیشه):** فرض کنید $\overline{E} = A \cup B$ با $A$ و $B$ ناتهی و جداشده باشد. نشان دهید $E \cap A$ و $E \cap B$ جداشده‌اند، نتیجه بگیرید یکی تهی است (مثلاً $E \cap B = \emptyset$)، سپس $E \subseteq A \implies \overline{E} \subseteq \overline{A}$ و در نتیجه $B \subseteq \overline{A} \cap B = \emptyset$ را استنتاج کنید.
2. **درون‌ها (خیر، در حالت کلی):** در $\mathbb{R}^2$ قرار دهید $E = D_1 \cup D_2$ که در آن $D_1 = \overline{B_1(-1, 0)}$ و $D_2 = \overline{B_1(1, 0)}$ است.
3. همبند بودن $E$ را با پاره‌خط‌های واصل از $(0, 0) \in D_1 \cap D_2$ و [[theorem-connected-subsets-of-r|قضیهٔ ۲.۴۷]] روی $[0, 1]$ ثابت کنید.
4. ثابت کنید $E^\circ = N_1(-1, 0) \cup N_1(1, 0)$ است و نشان دهید این دو گوی بازِ ناتهی و مجزا بنا بر [[rudin-ch2-ex-19|تمرین ۲.۱۹(ب)]] مجموعهٔ $E^\circ$ را ناهمبند می‌کنند.
:::

::::::solution[راه‌حل کامل و استوار]{#solution foldable}

**خلاصهٔ پاسخ‌ها:**

1. **بستارها:** **بله.** بستارِ $\overline{E}$ برای هر زیرمجموعهٔ همبند $E$ در هر فضای متری $X$ همیشه همبند است.
2. **درون‌ها:** **خیر.** درونِ $E^\circ$ برای یک زیرمجموعهٔ همبند $E \subseteq \mathbb{R}^2$ لزوماً همبند نیست.

:::tip[جرقهٔ کلیدی]
افزودن نقاط حدی به یک مجموعهٔ همبند هرگز جداسازی پدید نمی‌آورد، زیرا هر جداسازیِ $\overline{E}$ به جداسازیِ $E$ تحدید می‌شود مگر آنکه یک تکه به‌کلی با $E$ بی‌اشتراک باشد. در مقابل، درون‌گیری نقاط مرزی را حذف می‌کند؛ به همین دلیل دو قرص در $\mathbb{R}^2$ که تنها در $(0, 0)$ پیوند خورده‌اند، در $E^\circ$ پل ارتباطی خود را از دست می‌دهند.
:::

:::::proof[بخش ۱: بستارِ هر مجموعهٔ همبند همبند است]{#proof-closure}

::::step[گام ۱: اشتراک یک جداسازی فرضیِ بستار E با خود E]{#step-cl-1 cites="separated-sets-and-connectedness,closure-of-a-set-and-supremum-membership"}
فرض کنید $E$ زیرمجموعه‌ای همبند از یک فضای متری $X$ باشد، و به برهان خلف فرض کنید $\overline{E}$ همبند نباشد. در این صورت زیرمجموعه‌های جداشده و ناتهی‌ای چون $A, B \subseteq X$ وجود دارند به‌طوری که

$$
\overline{E} = A \cup B, \qquad A \cap \overline{B} = \emptyset, \qquad \overline{A} \cap B = \emptyset.
$$

تعریف کنید $A_1 = E \cap A$ و $B_1 = E \cap B$. از آنجا که $E \subseteq \overline{E} = A \cup B$ است، داریم $E = A_1 \cup B_1$. افزون بر این، $A_1 \subseteq A$ و $B_1 \subseteq B$ ایجاب می‌کنند $\overline{A_1} \subseteq \overline{A}$ و $\overline{B_1} \subseteq \overline{B}$ (بنا بر [[closure-of-a-set-and-supremum-membership|قضیهٔ ۲.۲۷(پ)]]، زیرا $\overline{A}$ و $\overline{B}$ بسته‌اند). در نتیجه:

$$
A_1 \cap \overline{B_1} \subseteq A \cap \overline{B} = \emptyset,
\qquad
\overline{A_1} \cap B_1 \subseteq \overline{A} \cap B = \emptyset,
$$

پس $A_1$ و $B_1$ جداشده‌اند.
::::

::::step[گام ۲: بهره‌گیری از همبندی E و یکنوایی بستار برای رسیدن به تناقض]{#step-cl-2 uses="step-cl-1" cites="closure-of-a-set-and-supremum-membership,separated-sets-and-connectedness"}
چون $E = A_1 \cup B_1$ همبند است و $A_1, B_1$ جداشده‌اند، دست‌کم یکی از $A_1$ یا $B_1$ باید تهی باشد. بدون از دست دادن کلیت (در صورت نیاز با جابه‌جایی $A$ و $B$)، فرض کنید $B_1 = E \cap B = \emptyset$.

آنگاه $E = A_1 \subseteq A \subseteq \overline{A}$. چون $\overline{A}$ بنا بر [[closure-of-a-set-and-supremum-membership|قضیهٔ ۲.۲۷(الف)]] بسته است، [[closure-of-a-set-and-supremum-membership|قضیهٔ ۲.۲۷(پ)]] می‌دهد $\overline{E} \subseteq \overline{A}$. از آنجا که $B \subseteq \overline{E}$ است، نتیجه می‌شود $B \subseteq \overline{A}$ و بنابراین

$$
B = \overline{A} \cap B = \emptyset,
$$

که با $B \neq \emptyset$ تناقض دارد. پس $\overline{E}$ همبند است.
::::

:::::

:::::proof[بخش ۲: مثال نقضی که نشان می‌دهد درون لزوماً همبند نیست]{#proof-interior}

::::step[گام ۱: تعریف دو قرص بستهٔ واحدِ مماس در R^2]{#step-int-1}
در $\mathbb{R}^2$ (با متریک اقلیدسی)، دو قرص بستهٔ واحد را چنین تعریف کنید:

$$
\begin{aligned}
D_1 &= \{(x, y) \in \mathbb{R}^2 : (x + 1)^2 + y^2 \le 1\}, \\
D_2 &= \{(x, y) \in \mathbb{R}^2 : (x - 1)^2 + y^2 \le 1\},
\end{aligned}
$$

که مرکزشان به ترتیب $\mathbf{c}_1 = (-1, 0)$ و $\mathbf{c}_2 = (1, 0)$ است، و قرار دهید $E = D_1 \cup D_2$. توجه کنید که $\mathbf{0} = (0, 0) \in D_1 \cap D_2$.
::::

::::step[گام ۲: اثبات همبند بودن E]{#step-int-2 uses="step-int-1" cites="theorem-connected-subsets-of-r,separated-sets-and-connectedness"}
به برهان خلف فرض کنید $E = A \cup B$ باشد که در آن $A$ و $B$ زیرمجموعه‌های جداشدهٔ ناتهی از $\mathbb{R}^2$ هستند. بدون از دست دادن کلیت، فرض کنید $\mathbf{0} \in A$. چون $B \neq \emptyset$ است، نقطه‌ای چون $\mathbf{b} \in B$ برگزینید. از آنجا که $A \cap B = \emptyset$ است، داریم $\mathbf{b} \neq \mathbf{0}$.

یا $\mathbf{b} \in D_1$ یا $\mathbf{b} \in D_2$ برقرار است؛ فرض کنید $\mathbf{b} \in D_j$ ($j \in \{1, 2\}$) با مرکز $\mathbf{c}_j$. به ازای هر $t \in [0, 1]$، قرار دهید $\mathbf{p}(t) = t\mathbf{b} = (1 - t)\mathbf{0} + t\mathbf{b}$. بنا بر نامساوی مثلثی در $\mathbb{R}^2$،

$$
|\mathbf{p}(t) - \mathbf{c}_j|
= \bigl|(1 - t)(\mathbf{0} - \mathbf{c}_j) + t(\mathbf{b} - \mathbf{c}_j)\bigr|
\le (1 - t)|\mathbf{0} - \mathbf{c}_j| + t|\mathbf{b} - \mathbf{c}_j|
\le (1 - t)\cdot 1 + t \cdot 1 = 1,
$$

پس $\mathbf{p}(t) \in D_j \subseteq E$ برای همهٔ $t \in [0, 1]$.

تعریف کنید $A_0 = \{t \in [0, 1] : \mathbf{p}(t) \in A\}$ و $B_0 = \{t \in [0, 1] : \mathbf{p}(t) \in B\}$. آنگاه $[0, 1] = A_0 \cup B_0$ با $0 \in A_0$ و $1 \in B_0$. نشان می‌دهیم $A_0$ و $B_0$ در $\mathbb{R}^1$ جداشده‌اند:

* اگر $t \in \overline{A_0} \cap B_0$ باشد، آنگاه $\mathbf{p}(t) \in B$. چون $\overline{A} \cap B = \emptyset$ است، $\mathbf{p}(t) \notin \overline{A}$، پس $\varepsilon > 0$ وجود دارد به‌طوری که $N_\varepsilon(\mathbf{p}(t)) \cap A = \emptyset$. با گرفتن $r = \varepsilon / |\mathbf{b}| > 0$، برای هر $s \in \mathbb{R}$ با $|s - t| < r$ داریم $|\mathbf{p}(s) - \mathbf{p}(t)| = |s - t|\cdot|\mathbf{b}| < \varepsilon$، پس $\mathbf{p}(s) \notin A$ و $s \notin A_0$. لذا $N_r(t) \cap A_0 = \emptyset$ که با $t \in \overline{A_0}$ تناقض دارد.
* با همین استدلال داریم $A_0 \cap \overline{B_0} = \emptyset$.

بنابراین $A_0$ و $B_0$ دو مجموعهٔ جداشدهٔ ناتهی‌اند که اجتماعشان $[0, 1]$ است؛ این با [[theorem-connected-subsets-of-r|قضیهٔ ۲.۴۷]] (همبند بودن $[0, 1]$ در $\mathbb{R}^1$) تناقض دارد. پس $E$ همبند است.
::::

::::step[گام ۳: محاسبهٔ صریح درون E^o]{#step-int-3 uses="step-int-1" cites="neighborhoods-limit-points-and-open-closed-sets"}
قرار دهید $U_1 = N_1(\mathbf{c}_1) = \{(x, y) : (x + 1)^2 + y^2 < 1\}$ و $U_2 = N_1(\mathbf{c}_2) = \{(x, y) : (x - 1)^2 + y^2 < 1\}$. ثابت می‌کنیم $E^\circ = U_1 \cup U_2$.

1. **$U_1 \cup U_2 \subseteq E^\circ$:** هر گوی باز $U_1$ و $U_2$ در $\mathbb{R}^2$ باز (قضیهٔ ۲.۱۹) و مشمول در $D_1 \cup D_2 = E$ است، پس $U_1 \cup U_2$ زیرمجموعه‌ای باز از $E$ است. بنابراین هر نقطهٔ $U_1 \cup U_2$ نقطهٔ درونی $E$ است.
2. **$E^\circ \subseteq U_1 \cup U_2$:** هر نقطهٔ $(x, y) \in E \setminus (U_1 \cup U_2)$ و هر $r > 0$ را در نظر بگیرید. نقطه‌ای در $N_r(x, y) \setminus E$ می‌یابیم:
   * **حالت (الف) ($(x, y) = (0, 0)$):** قرار دهید $\delta = \min(r/2, 1/2) > 0$. آنگاه $(0, \delta) \in N_r(0, 0)$، در حالی که $(0 \pm 1)^2 + \delta^2 = 1 + \delta^2 > 1$، پس $(0, \delta) \notin D_1 \cup D_2 = E$.
   * **حالت (ب) ($(x, y) \in (D_1 \setminus U_1) \setminus \{(0, 0)\}$):** در این صورت $(x + 1)^2 + y^2 = 1$ و $(x, y) \neq (0, 0)$، که نتیجه می‌دهد $x < 0$ (زیرا $x \ge 0$ موجب $(x + 1)^2 \ge 1$ و در نتیجه $x = y = 0$ می‌شد). قرار دهید $t = \min(r/2, -x/2) > 0$ و $\mathbf{z} = (x_1, y_1) = \mathbf{c}_1 + (1 + t)(x + 1, y)$. آنگاه $|\mathbf{z} - (x, y)| = t|(x+1, y)| = t < r$، پس $\mathbf{z} \in N_r(x, y)$؛ همچنین $|\mathbf{z} - \mathbf{c}_1| = 1 + t > 1$، پس $\mathbf{z} \notin D_1$؛ و چون $x + 1 \le 1$ است، داریم $x_1 = x + t(x + 1) \le x + t \le x/2 < 0$، پس $(x_1 - 1)^2 + y_1^2 > 1$ و $\mathbf{z} \notin D_2$.
   * **حالت (پ) ($(x, y) \in (D_2 \setminus U_2) \setminus \{(0, 0)\}$):** به‌طور متقارن، $x > 0$؛ با قرار دادن $t = \min(r/2, x/2) > 0$ و $\mathbf{z} = \mathbf{c}_2 + (1 + t)(x - 1, y)$ به دست می‌آوریم $\mathbf{z} \in N_r(x, y) \setminus (D_1 \cup D_2)$.

پس هیچ نقطهٔ $E \setminus (U_1 \cup U_2)$ نقطهٔ درونی $E$ نیست و لذا $E^\circ = U_1 \cup U_2$.
::::

::::step[گام ۴: نشان دادن ناهمبند بودن E^o]{#step-int-4 uses="step-int-3" cites="rudin-ch2-ex-19,separated-sets-and-connectedness"}
هر دو مجموعهٔ $U_1$ و $U_2$ ناتهی‌اند ($\mathbf{c}_1 \in U_1$ و $\mathbf{c}_2 \in U_2$) و در $\mathbb{R}^2$ بازند. افزون بر این، اگر $(x, y) \in U_1$ باشد، آنگاه $(x + 1)^2 < 1 \implies x < 0$؛ و اگر $(x, y) \in U_2$ باشد، آنگاه $(x - 1)^2 < 1 \implies x > 0$. پس $U_1 \cap U_2 = \emptyset$.

چون $U_1$ و $U_2$ مجموعه‌های بازِ مجزای ناتهی در $\mathbb{R}^2$ هستند، بنا بر [[rudin-ch2-ex-19|تمرین ۲.۱۹(ب)]] (یا مستقیماً زیرا $\overline{U_1} \subseteq \{x \le 0\}$ و $\overline{U_2} \subseteq \{x \ge 0\}$) جداشده‌اند. از آنجا که $E^\circ = U_1 \cup U_2$ است، درونِ $E^\circ$ همبند نیست.
::::

:::::

::::::

:::pitfall[خطاهای رایج و حالت‌های مرزی]
1. **تعمیم نادرست همبند بودن درون در $\mathbb{R}^1$ به $\mathbb{R}^2$:** در $\mathbb{R}^1$ هر مجموعهٔ همبند یک بازه است ([[theorem-connected-subsets-of-r|قضیهٔ ۲.۴۷]]) که درون آن یا تهی است یا یک قطعهٔ باز و لذا در $\mathbb{R}^1$ همیشه همبند است. رودین دقیقاً به همین دلیل راهنمایی *«به زیرمجموعه‌های $\mathbb{R}^2$ بنگرید»* را داده است، زیرا دست‌کم به دو بُعد نیاز دارید تا دو ناحیهٔ باز در یک نقطهٔ مرزی $(0, 0)$ به هم برسند که با گرفتن درون حذف می‌شود!
2. **فرض کردنِ $\overline{A \cap E} = \overline{A} \cap \overline{E}$ در بخش ۱:** این تساوی در حالت کلی برقرار نیست؛ بخش ۱ فقط از شمولِ معتبرِ یکنوایی $A_1 \subseteq A \implies \overline{A_1} \subseteq \overline{A}$ استفاده می‌کند.
3. **اثبات نکردن همبند بودن $E$ یا $(0, 0) \notin E^\circ$:** در بخش ۲، ادعای بدون اثباتِ اینکه «دو قرصِ مماس در $(0,0)$ همبند است و درونش اجتماع دو قرص باز است» شکاف منطقی در نقطهٔ $(0, 0)$ بر جا می‌گذارد.
:::

:::remark[نگرش کلان و پیوندها]
بخش ۱ در واقع با همین استدلال حکمی اندکی قوی‌تر را ثابت می‌کند. اگر $E$ همبند باشد و $E \subseteq S \subseteq \overline{E}$، آنگاه $S$ نیز همبند است (برای نمونه، افزودن نقاط مرزی به یک مجموعهٔ بازِ همبند، همبندی را حفظ می‌کند).

از سوی دیگر، بخش ۲ نشان می‌دهد چرا عملگرِ درون $E \mapsto E^\circ$ در $\mathbb{R}^k$ برای $k \ge 2$ همبندی را حفظ نمی‌کند. یک نقطهٔ تماسِ تک‌نقطه‌ای چون $(0, 0)$ می‌تواند دو مؤلفه را در $E$ به هم پیوند دهد بی‌آنکه همسایگی دوبعدی‌ای درون $E$ داشته باشد، پس گرفتنِ $E^\circ$ پل ارتباطی را برمی‌دارد.
:::
