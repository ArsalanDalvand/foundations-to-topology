---
uid: MK-TXPHEQ
kind: problem
subtype: university_proof
slug: rudin-ch2-ex-09
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:0ab2819c4b59"
translators:
  - "process:ai-translator/2.0"
title_fa: تمرین ۲.۹ رودین — درونِ مجموعه، ویژگی‌های آن و دوگانی با بستار
title_en: "Rudin Ex. 2.9 — Interior of a Set, Its Properties, and Duality with Closure"
slogan_fa: درونِ E بزرگ‌ترین مجموعهٔ بازِ درون E است و متمم آن با بستار متمم E برابر است، اما درون و بستار با یکدیگر جابه‌جا نمی‌شوند
slogan_en: The interior E° is the largest open subset of E and satisfies (E°)^c = cl(E^c), yet interior and closure do not commute.
msc_primary: '54E35'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: analyze
bloom_knowledge: conceptual
dok: 3
sources:
  - rudin-pma-3e#Ch2.Ex9:p43
authors:
  - human:arsalan-dalvand
created: '2026-12-04T15:15:00Z'
updated: '2026-12-04T15:15:00Z'
rel_requires:
  - neighborhoods-limit-points-and-open-closed-sets
  - open-closed-duality-and-arbitrary-unions
  - closure-of-a-set-and-supremum-membership
rel_applies_theorem:
  - open-closed-duality-and-arbitrary-unions
  - closure-of-a-set-and-supremum-membership
rel_uses_technique:
  - strategy-conjunction-and-biconditional-proofs
  - strategy-proving-universal-goals
tags:
  - درون_مجموعه
  - بستار
  - مجموعه_باز
  - دوگانی
  - مثال_نقض
  - رودین
---

:::question[تمرین ۲.۹ — ویژگی‌های درونِ مجموعه و دوگانی با بستار]{#problem}
فرض کنید :hyp[$E^\circ$ مجموعهٔ همهٔ نقاط درونی یک مجموعهٔ $E$ در فضای متری $X$ باشد]{#H1}. *(تعریف ۲.۱۸(ث) را ببینید؛ $E^\circ$ را **درونِ** $E$ می‌نامند.)*

1. **(الف)** ثابت کنید $E^\circ$ همیشه باز است.
2. **(ب)** ثابت کنید $E$ باز است اگر و تنها اگر $E^\circ = E$.
3. **(پ)** اگر $G \subseteq E$ و $G$ باز باشد، ثابت کنید $G \subseteq E^\circ$.
4. **(ت)** ثابت کنید متمم $E^\circ$ برابر بستارِ متمم $E$ است: $(E^\circ)^c = \overline{E^c}$.
5. **(ث)** آیا $E$ و $\overline{E}$ همیشه درونِ یکسانی دارند؟
6. **(ج)** آیا $E$ و $E^\circ$ همیشه بستارِ یکسانی دارند؟
:::

:::hint[راهنمایی ۱: صورت‌بندی و چیدمان]{#tier-1 tier=1 foldable}
بخش‌های (الف) تا (پ) قرینهٔ دقیق قضیهٔ ۲.۲۷ رودین ([[closure-of-a-set-and-supremum-membership|بستار مجموعه و عضویت سوپریمم در بستار]]) هستند که در آن‌ها «باز» و «درون» جایگزین «بسته» و «بستار» شده‌اند. برای (الف)، از قضیهٔ ۲.۱۹ رودین ([[neighborhoods-open-and-infinite-limit-points|همسایگی‌های باز و نقاط حدی نامتناهی]]) استفاده کنید که نشان می‌دهد هر همسایگی $N_r(p)$ خود باز است.
:::

:::hint[راهنمایی ۲: ایدهٔ کلیدی و ابزارها]{#tier-2 tier=2 foldable}
برای (ت)، نقیض منطقی گزارهٔ $p \in E^\circ$، یعنی نقیض «$\exists\, r > 0$ به‌طوری که $N_r(p) \subseteq E$» را بنویسید و آن را با $p \in \overline{E^c} = E^c \cup (E^c)'$ مقایسه کنید. برای (ث) و (ج)، مجموعه‌ای در $\mathbb{R}^1$ را بیازمایید که چگال باشد اما درونِ تهی داشته باشد.
:::

:::hint[راهنمایی ۳: اسکلت برهان]{#tier-3 tier=3 foldable}
1. **(الف):** برای $p \in E^\circ$، شعاع $r > 0$ را چنان برگزینید که $N_r(p) \subseteq E$. چون $N_r(p)$ باز است، هر $q \in N_r(p)$ دارای همسایگی $N_s(q) \subseteq N_r(p) \subseteq E$ است، پس $N_r(p) \subseteq E^\circ$.
2. **(ب):** از برقراری همیشگی $E^\circ \subseteq E$، تعریف ۲.۱۸(ج) و بخش (الف) استفاده کنید.
3. **(پ):** هر $p \in G$ همسایگی $N_r(p) \subseteq G \subseteq E$ دارد که نتیجه می‌دهد $p \in E^\circ$.
4. **(ت):** نشان دهید $p \in (E^\circ)^c \iff \forall\, r > 0,\ N_r(p) \cap E^c \neq \varnothing \iff p \in E^c \cup (E^c)' = \overline{E^c}$.
5. **(ث) و (ج):** قرار دهید $E = \mathbb{Q} \subseteq \mathbb{R}^1$: نشان دهید $\mathbb{Q}^\circ = \varnothing$ و $\overline{\mathbb{Q}} = \mathbb{R}^1$ است که هم‌زمان هر دو مثال نقض را به‌دست می‌دهد.
:::

::::::solution[راه‌حل کامل و استوار]{#solution foldable}

:::tip[جرقهٔ کلیدی]
درون و بستار از راه رابطهٔ $(E^\circ)^c = \overline{E^c}$ دوگان دمورگان یکدیگرند، زیرا نداشتن گوی درونی در $E$ یعنی برخورد هر گوی با $E^c$. با این حال، عملگرهای درون و بستار جابه‌جا نمی‌شوند، چنان‌که مثال $\mathbb{Q} \subseteq \mathbb{R}^1$ نشان می‌دهد.
:::

:::::proof[مشخصه‌سازی درون، دوگانی با بستار و مثال‌های نقض]

::::step[بخش (الف): E^\circ همیشه باز است]{uses="H1" cites="neighborhoods-limit-points-and-open-closed-sets,neighborhoods-open-and-infinite-limit-points"}
اگر $E^\circ = \varnothing$ باشد، به صورت تهی باز است. فرض کنید $E^\circ \neq \varnothing$ و $p \in E^\circ$ دلخواه باشد. بنا بر تعریف ۲.۱۸(ث) ([[neighborhoods-limit-points-and-open-closed-sets|همسایگی، نقطهٔ حدی و مجموعه‌های باز و بسته]])، شعاع $r > 0$ وجود دارد به‌طوری که $N_r(p) \subseteq E$.

نشان می‌دهیم $N_r(p) \subseteq E^\circ$. فرض کنید $q \in N_r(p)$ باشد. بنا بر قضیهٔ ۲.۱۹ ([[neighborhoods-open-and-infinite-limit-points|همسایگی‌های باز و نقاط حدی نامتناهی]])، $N_r(p)$ در $X$ باز است؛ پس $q$ نقطهٔ درونی $N_r(p)$ است، یعنی $s > 0$ وجود دارد که $N_s(q) \subseteq N_r(p)$. از آنجا که $N_r(p) \subseteq E$ است، داریم $N_s(q) \subseteq E$؛ این یعنی $q$ نقطهٔ درونی $E$ است و بنابراین $q \in E^\circ$. پس $N_r(p) \subseteq E^\circ$، یعنی $p$ نقطهٔ درونی $E^\circ$ است. چون $p \in E^\circ$ دلخواه بود، $E^\circ$ باز است.
::::

::::step[بخش (ب): E باز است اگر و تنها اگر E^\circ = E]{uses="H1" cites="neighborhoods-limit-points-and-open-closed-sets,strategy-conjunction-and-biconditional-proofs"}
نخست توجه کنید که برای هر زیرمجموعهٔ $E \subseteq X$ همواره $E^\circ \subseteq E$ برقرار است: اگر $p \in E^\circ$ باشد، شعاع $r > 0$ با شرط $N_r(p) \subseteq E$ وجود دارد و چون $d(p, p) = 0 < r$ می‌دهد $p \in N_r(p)$، نتیجه می‌شود $p \in E$.

1. **($\implies$):** فرض کنید $E$ باز باشد. بنا بر تعریف ۲.۱۸(ج)، هر نقطهٔ $p \in E$ یک نقطهٔ درونی $E$ است، پس $E \subseteq E^\circ$. همراه با $E^\circ \subseteq E$، این به معنای $E^\circ = E$ است.
2. **($\Longleftarrow$):** فرض کنید $E^\circ = E$ باشد. بنا بر بخش (الف)، $E^\circ$ باز است و بنابراین $E$ نیز باز است.
::::

::::step[بخش (پ): E^\circ شامل هر زیرمجموعهٔ بازِ E است]{uses="H1" cites="neighborhoods-limit-points-and-open-closed-sets,strategy-proving-universal-goals"}
فرض کنید $G \subseteq E$ و $G$ باز باشد. اگر $G = \varnothing$ باشد، $\varnothing \subseteq E^\circ$ برقرار است. در غیر این صورت، نقطهٔ دلخواه $p \in G$ را در نظر بگیرید. چون $G$ باز است، $r > 0$ وجود دارد به‌طوری که $N_r(p) \subseteq G$. با ترکیب این شمول با $G \subseteq E$ داریم $N_r(p) \subseteq E$، پس $p$ نقطهٔ درونی $E$ است، یعنی $p \in E^\circ$. بنابراین $G \subseteq E^\circ$.

*(به‌همراه بخش‌های (الف) و (ب)، نتیجه می‌شود $E^\circ$ بزرگ‌ترین زیرمجموعهٔ بازِ $X$ است که در $E$ جای دارد.)*
::::

::::step[بخش (ت): دوگانی متمم و بستار (E^\circ)^c = \overline{E^c}]{uses="H1" cites="neighborhoods-limit-points-and-open-closed-sets,closure-of-a-set-and-supremum-membership"}
فرض کنید $p \in X$ دلخواه باشد. بنا بر تعریف ۲.۱۸(ث)،
$$
\begin{aligned}
p \in E^\circ &\iff \exists\, r > 0 \text{ s.t. } N_r(p) \subseteq E \\
              &\iff \exists\, r > 0 \text{ s.t. } N_r(p) \cap E^c = \varnothing.
\end{aligned}
$$
با نقیض گرفتن از طرفین داریم:
$$
p \in (E^\circ)^c \iff \forall\, r > 0,\ N_r(p) \cap E^c \neq \varnothing.
$$
اکنون بررسی می‌کنیم که شرط سمت راست هم‌ارز با $p \in \overline{E^c} = E^c \cup (E^c)'$ است:
1. اگر $p \in E^c$ باشد، آنگاه برای هر $r > 0$ داریم $p \in N_r(p) \cap E^c$، پس هر دو شرط $\forall\, r > 0,\ N_r(p) \cap E^c \neq \varnothing$ و $p \in \overline{E^c}$ برقرارند.
2. اگر $p \notin E^c$ باشد، آنگاه برای هر $r > 0$، هر عضو $q \in N_r(p) \cap E^c$ در $E^c$ است در حالی که $p \notin E^c$؛ پس الزاماً $q \neq p$. بنابراین در این حالت، $\forall\, r > 0,\ N_r(p) \cap E^c \neq \varnothing$ برقرار است اگر و تنها اگر هر همسایگی $N_r(p)$ شامل نقطه‌ای $q \in E^c$ با شرط $q \neq p$ باشد، که بنا بر تعریف ۲.۱۸(ب) یعنی $p \in (E^c)'$.

در نتیجه، برای هر $p \in X$ داریم $p \in (E^\circ)^c \iff p \in E^c \cup (E^c)' = \overline{E^c}$. پس $(E^\circ)^c = \overline{E^c}$.

:::warrant[برهان دیگر با دوگانی بخش‌های (الف)–(پ) و قضیهٔ ۲.۲۷]
بنا بر بخش (الف) و قضیهٔ ۲.۲۳ ([[open-closed-duality-and-arbitrary-unions|دوگانی باز و بسته و پایداری تحت اجتماع و اشتراک]])، $(E^\circ)^c$ بسته است. چون $E^\circ \subseteq E$، داریم $E^c \subseteq (E^\circ)^c$ و بنا بر قضیهٔ ۲.۲۷(پ) ([[closure-of-a-set-and-supremum-membership|بستار مجموعه و عضویت سوپریمم در بستار]]) نتیجه می‌شود $\overline{E^c} \subseteq (E^\circ)^c$. برعکس، $\overline{E^c}$ بسته و شامل $E^c$ است، پس $(\overline{E^c})^c$ باز و زیرمجموعهٔ $E$ است؛ بنا بر بخش (پ)، $(\overline{E^c})^c \subseteq E^\circ$ که می‌دهد $(E^\circ)^c \subseteq \overline{E^c}$.
:::
::::

::::step[بخش‌های (ث) و (ج): درون و بستار یکدیگر را حفظ نمی‌کنند]{uses="H1" cites="archimedean-property-and-density-of-q,proof-irrationality-of-sqrt2,closure-of-a-set-and-supremum-membership"}
**پاسخ (ث):** **خیر.** لازم نیست $E$ و $\overline{E}$ درونِ یکسانی داشته باشند.

**پاسخ (ج):** **خیر.** لازم نیست $E$ و $E^\circ$ بستارِ یکسانی داشته باشند.

یک مجموعهٔ واحد $E = \mathbb{Q} \subseteq \mathbb{R}^1$ هر دو ادعا را هم‌زمان نقض می‌کند:
1. **محاسبهٔ $\mathbb{Q}^\circ = \varnothing$:** فرض کنید $x \in \mathbb{R}^1$ و $r > 0$ دلخواه باشند. بنا بر خاصیت ارشمیدسی ([[archimedean-property-and-density-of-q|خاصیت ارشمیدسی و چگالی Q]])، عدد صحیح مثبت $n \in \mathbb{Z}^+$ را چنان برگزینید که $n > 2/r$.
   * اگر $x \notin \mathbb{Q}$ باشد، آنگاه $x \in N_r(x) \setminus \mathbb{Q}$، پس $N_r(x) \not\subseteq \mathbb{Q}$.
   * اگر $x \in \mathbb{Q}$ باشد، عدد $y = x + \frac{\sqrt{2}}{n}$ را در نظر بگیرید. چون $0 < \frac{\sqrt{2}}{n} < \frac{2}{n} < r$ است، داریم $y \in N_r(x)$. افزون بر این، $y \notin \mathbb{Q}$ زیرا $\sqrt{2}$ گنگ است ([[proof-irrationality-of-sqrt2|برهان گنگ بودن رادیکال ۲]]) و فرض $y \in \mathbb{Q}$ به $\sqrt{2} = n(y - x) \in \mathbb{Q}$ می‌انجامد. باز هم $N_r(x) \not\subseteq \mathbb{Q}$.

   بنابراین هیچ نقطه‌ای $x \in \mathbb{R}^1$ نقطهٔ درونی $\mathbb{Q}$ نیست و $\mathbb{Q}^\circ = \varnothing$.
2. **محاسبهٔ $\overline{\mathbb{Q}} = \mathbb{R}^1$:** بنا بر قضیهٔ ۱.۲۰(ب) ([[archimedean-property-and-density-of-q|خاصیت ارشمیدسی و چگالی Q]])، بین هر دو عدد حقیقی متمایز یک عدد گویا وجود دارد. پس برای هر $x \in \mathbb{R}^1$ و هر $r > 0$ داریم $(x, x + r) \cap \mathbb{Q} \neq \varnothing$؛ در نتیجه هر $x \in \mathbb{R}^1$ در $\mathbb{Q} \cup \mathbb{Q}' = \overline{\mathbb{Q}}$ قرار دارد. بنابراین $\overline{\mathbb{Q}} = \mathbb{R}^1$.
3. **مقایسهٔ درون‌ها در (ث):** چون $\mathbb{R}^1$ در $\mathbb{R}^1$ باز است، بخش (ب) می‌دهد $(\overline{\mathbb{Q}})^\circ = (\mathbb{R}^1)^\circ = \mathbb{R}^1$. پس
   $$
   \mathbb{Q}^\circ = \varnothing \neq \mathbb{R}^1 = (\overline{\mathbb{Q}})^\circ.
   $$
4. **مقایسهٔ بستارها در (ج):** چون $\varnothing$ در $\mathbb{R}^1$ بسته است، قضیهٔ ۲.۲۷(ب) می‌دهد $\overline{\mathbb{Q}^\circ} = \overline{\varnothing} = \varnothing$. پس
   $$
   \overline{\mathbb{Q}} = \mathbb{R}^1 \neq \varnothing = \overline{\mathbb{Q}^\circ}. \qquad \blacksquare
   $$
::::

:::::

::::::

:::pitfall[خطاهای رایج و حالت‌های مرزی]
1. **اشتباه گرفتن جهت شمول برای $E^\circ$ و $\overline{E}$:** همواره $E^\circ \subseteq E \subseteq \overline{E}$ برقرار است. از بخش (پ) همیشه $E^\circ \subseteq (\overline{E})^\circ$ و $\overline{E^\circ} \subseteq \overline{E}$ به‌دست می‌آید، اما چنان‌که $E = \mathbb{Q}$ نشان می‌دهد، هر دو شمول می‌توانند به بیشینهٔ ممکن اکید باشند ($\varnothing \subsetneq \mathbb{R}^1$).
2. **مثال ساده‌تر تنها برای (ج):** برای بخش (ج) به‌تنهایی، مجموعهٔ تک‌عضوی $E = \{0\} \subseteq \mathbb{R}^1$ نیز کافی است ($E^\circ = \varnothing$، پس $\overline{E^\circ} = \varnothing \neq \{0\} = \overline{E}$)، هرچند $E = \{0\}$ درون‌ها را در (ث) جدا نمی‌کند زیرا $(\overline{\{0\}})^\circ = \{0\}^\circ = \varnothing$.
3. **پنداشتن این‌که $E^\circ = (\overline{E})^\circ$ فقط در مثال‌های «عجیب» نقض می‌شود:** حتی برای مجموعهٔ $(0, 1) \cup (1, 2) \subseteq \mathbb{R}^1$ نیز داریم $E^\circ = E$ در حالی که $\overline{E} = [0, 2]$ دارای درونِ $(\overline{E})^\circ = (0, 2) \neq E^\circ$ است.
:::

:::remark[نگرش کلان و پیوندها]
بخش‌های (الف) تا (ت) دوگانی دقیق میان درون و بستار را کامل می‌کنند. $E^\circ$ اجتماع همهٔ زیرمجموعه‌های بازِ $E$ است، درست همان‌گونه که $\overline{E}$ اشتراک همهٔ بالامجموعه‌های بستهٔ $E$ است، و متمم‌گیری از طریق $(E^\circ)^c = \overline{E^c}$ و $(\overline{E})^c = (E^c)^\circ$ این دو را به هم تبدیل می‌کند.

مجموعه‌هایی که در $E = (\overline{E})^\circ$ صدق می‌کنند *بازِ منظم* و مجموعه‌هایی که در $E = \overline{E^\circ}$ صدق می‌کنند *بستهٔ منظم* نامیده می‌شوند. قضیهٔ معروف ۱۴-مجموعه‌ای کوراتوفسکی بررسی می‌کند که با اعمال پیاپی بستار و متمم‌گیری (یا هم‌ارز با آن، بستار و درون) چند مجموعهٔ متمایز از یک $E$ پدید می‌آید.
:::
