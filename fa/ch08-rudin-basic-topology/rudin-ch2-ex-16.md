---
uid: MK-SVSFPR
kind: problem
subtype: university_proof
slug: rudin-ch2-ex-16
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:7db8c6757453"
translators:
  - "process:ai-translator/2.0"
title_fa: تمرین ۲.۱۶ رودین — مجموعهٔ بسته، کران‌دار و نافشرده در فضای متری Q
title_en: Rudin Ex. 2.16 — Closed, Bounded, Non-Compact Set in Q
aliases: []
slogan_fa: 'اثبات بسته، باز و کران‌دار بودن مجموعهٔ {p in Q : 2 < p^2 < 3} در فضای متری Q و اثبات نافشرده بودن آن با پوشش باز صریح'
slogan_en: 'Proving E = {p in Q : 2 < p^2 < 3} is closed, bounded, and open in Q, yet not compact via an explicit open cover'
msc_primary: '54D30'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: analyze
bloom_knowledge: conceptual
dok: 3
sources:
  - rudin-pma-3e#Ex2.16:p44
authors:
  - human:arsalan-dalvand
created: '2026-12-04T15:30:00Z'
updated: '2026-12-04T15:30:00Z'
rel_requires:
  - open-covers-and-compact-sets
  - relative-openness-in-subspaces
  - archimedean-property-and-density-of-q
  - proof-irrationality-of-sqrt2
rel_applies_theorem:
  - theorem-heine-borel
  - theorem-compact-sets-are-closed
  - relative-openness-in-subspaces
rel_uses_technique:
  - strategy-proving-universal-goals
  - strategy-reexpressing-negations-and-contradiction
tags:
  - فشردگی
  - قضیه_هاینه_بورل
  - اعداد_گویا
  - هم_باز_و_هم_بسته
  - مثال_نقض
  - رودین_فصل_۲
---

:::question[تمرین ۲.۱۶ — مجموعهٔ بسته، کران‌دار و نافشرده در Q]{#problem}
مجموعهٔ تمام اعداد گویا یعنی $\mathbb{Q}$ را به عنوان یک فضای متری با متریک $d(p, q) = |p - q|$ در نظر بگیرید. فرض کنید $E$ مجموعهٔ تمام $p \in \mathbb{Q}$هایی باشد که در $2 < p^2 < 3$ صدق می‌کنند. نشان دهید $E$ در $\mathbb{Q}$ بسته و کران‌دار است، اما $E$ فشرده نیست. آیا $E$ در $\mathbb{Q}$ باز است؟
:::

:::hint[راهنمایی ۱: صورت‌بندی و چیدمان]{#tier-1 tier=1 foldable}
نخست تحقیق کنید که هیچ عدد گویایی چون $p$ در $p^2 = 2$ یا $p^2 = 3$ صدق نمی‌کند. در نتیجه، در $\mathbb{Q}$ نامساوی‌های اکید $2 < p^2 < 3$ و نامساوی‌های ضعیف $2 \le p^2 \le 3$ دقیقاً یک مجموعهٔ یکسان $E$ را تعریف می‌کنند که به شکل $\mathbb{Q} \cap \bigl((-\sqrt{3}, -\sqrt{2}) \cup (\sqrt{2}, \sqrt{3})\bigr)$ نیز قابل نوشتن است.
:::

:::hint[راهنمایی ۲: ایدهٔ کلیدی و ابزارها]{#tier-2 tier=2 foldable}
برای اثبات بسته بودن و باز بودن به‌طور مستقیم درون $\mathbb{Q}$، عبارت $|p^2 - q^2| = |p - q|\cdot|p + q|$ را روی همسایگی‌های کوچک $N_r^{\mathbb{Q}}(q)$ با $r \le 1$ و کران $|p + q| \le 2|q| + 1$ برآورد کنید (یا از [[relative-openness-in-subspaces|قضیهٔ ۲.۳۰]] بهره بگیرید). برای رد فشردگی، پوشش باز صعودی $G_n = \{p \in \mathbb{Q} : 2 + 1/n < p^2 < 3\}$ ($n \ge 2$) را بسازید و از چگالی $\mathbb{Q}$ در $\mathbb{R}$ ([[archimedean-property-and-density-of-q|قضیهٔ ۱.۲۰(ب)]]) استفاده کنید.
:::

:::hint[راهنمایی ۳: اسکلت برهان]{#tier-3 tier=3 foldable}
1. **کران‌دار بودن:** نشان دهید برای هر $p \in E$ داریم $|p| < 2$.
2. **بسته بودن در $\mathbb{Q}$:** نشان دهید $\mathbb{Q} \setminus E = \{q \in \mathbb{Q} : q^2 < 2\} \cup \{q \in \mathbb{Q} : q^2 > 3\}$ در $\mathbb{Q}$ با همسایگی‌های صریح در $\mathbb{Q}$ باز است.
3. **باز بودن در $\mathbb{Q}$ (پاسخ: بله):** برای هر $p \in E$ شعاع $r > 0$ را چنان بیابید که $N_r^{\mathbb{Q}}(p) \subseteq E$ (یا $E = \mathbb{Q} \cap U$ را با $U$ باز در $\mathbb{R}$ بنویسید).
4. **نافشرده بودن:** نشان دهید $\{G_n\}_{n=2}^\infty$ با $G_n = \{p \in \mathbb{Q} : 2 + 1/n < p^2 < 3\}$ پوشش بازی برای $E$ در $\mathbb{Q}$ است و با چگالی $\mathbb{Q}$ بین $\sqrt{2}$ و $\sqrt{2 + 1/N}$ وجود هر زیرپوشش متناهی را رد کنید.
:::

::::::solution[راه‌حل کامل و استوار]{#solution foldable}

**خلاصهٔ پاسخ‌ها:** مجموعهٔ $E$ در $\mathbb{Q}$ **بسته**، **کران‌دار** و **باز** (و در نتیجه هم باز و هم بسته) است، اما **فشرده نیست**. نخست توجه کنید که $E$ ناتهی است زیرا $\frac{3}{2} \in \mathbb{Q}$ در $\left(\frac{3}{2}\right)^2 = \frac{9}{4} \in (2, 3)$ صدق می‌کند.

:::tip[جرقهٔ کلیدی]
چون $\pm\sqrt{2}$ و $\pm\sqrt{3}$ در $\mathbb{Q}$ نیستند، دو شرط اکید $2 < p^2 < 3$ و ضعیف $2 \le p^2 \le 3$ دقیقاً یک زیرمجموعهٔ یکسان از $\mathbb{Q}$ را جدا می‌کنند و $E$ را در $\mathbb{Q}$ هم باز و هم بسته می‌سازند. با این حال $E$ فشرده نیست، زیرا نقاط گویای درون $E$ می‌توانند به نقطهٔ مرزی گنگ و غایب $\sqrt{2} \notin \mathbb{Q}$ نزدیک شوند.
:::

:::::proof[بررسی کامل هر چهار ویژگی]{#proof-ex-16}

::::step[گام ۱: گنگ بودن جذر ۲ و جذر ۳ و کران‌دار بودن E]{#step-1 cites="proof-irrationality-of-sqrt2"}
بنا بر [[proof-irrationality-of-sqrt2|قضیهٔ ۱.۱]]، هیچ $p \in \mathbb{Q}$ در $p^2 = 2$ صدق نمی‌کند. به همین ترتیب هیچ $p \in \mathbb{Q}$ در $p^2 = 3$ صدق نمی‌کند: اگر $p = m/n$ به‌صورت ساده‌شده با $\gcd(m, n) = 1$ و $m^2 = 3n^2$ باشد، آنگاه $3 \mid m^2$ نتیجه می‌دهد $3 \mid m$. با قرار دادن $m = 3k$ به $3k^2 = n^2$ می‌رسیم که $3 \mid n$ را می‌دهد و با $\gcd(m, n) = 1$ تناقض دارد.

برای کران‌دار بودن، هر $p \in E$ در $p^2 < 3 < 4$ صدق می‌کند که ایجاب می‌کند $|p| < 2$. پس برای همهٔ $p \in E$ داریم $d(p, 0) = |p| < 2$، یعنی $E \subseteq N_2^{\mathbb{Q}}(0)$ و در نتیجه $E$ در $\mathbb{Q}$ کران‌دار است.
::::

::::step[گام ۲: بسته بودن E در Q]{#step-2 uses="step-1" cites="open-closed-duality-and-arbitrary-unions,neighborhoods-limit-points-and-open-closed-sets"}
چون برای هر $p \in \mathbb{Q}$ داریم $p^2 \neq 2$ و $p^2 \neq 3$، متمم $E$ در $\mathbb{Q}$ برابر است با:

$$
E^c = \mathbb{Q} \setminus E = \{q \in \mathbb{Q} : q^2 < 2\} \cup \{q \in \mathbb{Q} : q^2 > 3\}.
$$

برای اثبات بسته بودن $E$ در $\mathbb{Q}$ نشان می‌دهیم $E^c$ در $\mathbb{Q}$ باز است (قضیهٔ ۲.۲۳). فرض کنید $q \in E^c$ دلخواه باشد. برای هر $p \in \mathbb{Q}$ با $|p - q| < r \le 1$، نامساوی مثلثی می‌دهد $|p + q| = |p - q + 2q| \le |p - q| + 2|q| < 1 + 2|q|$ و لذا

$$
|p^2 - q^2| = |p - q| \cdot |p + q| < r(2|q| + 1).
$$

دو حالت جامع زیر را برای $q \in E^c$ بررسی می‌کنیم:

* **حالت ۱ ($q^2 < 2$):** قرار دهید $\varepsilon = 2 - q^2 > 0$ و $r = \min\left(1, \frac{\varepsilon}{2|q| + 1}\right) > 0$. برای هر $p \in N_r^{\mathbb{Q}}(q)$ به دست می‌آوریم $p^2 - q^2 \le |p^2 - q^2| < r(2|q| + 1) \le \varepsilon = 2 - q^2$، پس $p^2 < 2$ و $p \in E^c$.
* **حالت ۲ ($q^2 > 3$):** قرار دهید $\varepsilon = q^2 - 3 > 0$ و $r = \min\left(1, \frac{\varepsilon}{2|q| + 1}\right) > 0$. برای هر $p \in N_r^{\mathbb{Q}}(q)$ داریم $q^2 - p^2 \le |p^2 - q^2| < r(2|q| + 1) \le \varepsilon = q^2 - 3$، پس $p^2 > 3$ و $p \in E^c$.

در هر دو حالت $N_r^{\mathbb{Q}}(q) \subseteq E^c$ است؛ بنابراین $E^c$ در $\mathbb{Q}$ باز و در نتیجه $E$ در $\mathbb{Q}$ بسته است.
::::

::::step[گام ۳: پاسخ به پرسش «آیا E در Q باز است؟» — بله]{#step-3 cites="neighborhoods-limit-points-and-open-closed-sets,relative-openness-in-subspaces"}
بله، $E$ در $\mathbb{Q}$ باز است. فرض کنید $p \in E$، پس $2 < p^2 < 3$. قرار دهید:

$$
\varepsilon = \min(p^2 - 2,\, 3 - p^2) > 0, \qquad r = \min\left(1,\, \frac{\varepsilon}{2|p| + 1}\right) > 0.
$$

برای هر $q \in N_r^{\mathbb{Q}}(p)$ داریم $|q - p| < r \le 1$، بنابراین $|q + p| \le |q - p| + 2|p| < 1 + 2|p|$ و

$$
|q^2 - p^2| = |q - p|\cdot|q + p| < r(2|p| + 1) \le \varepsilon.
$$

در نتیجه $2 \le p^2 - \varepsilon < q^2 < p^2 + \varepsilon \le 3$ که نشان می‌دهد $q \in E$. پس $N_r^{\mathbb{Q}}(p) \subseteq E$ و هر $p \in E$ یک نقطهٔ درونی $E$ در $\mathbb{Q}$ است. (به‌طور هم‌ارز، بنا بر [[relative-openness-in-subspaces|قضیهٔ ۲.۳۰]]، مجموعهٔ $E = \mathbb{Q} \cap \bigl((-\sqrt{3}, -\sqrt{2}) \cup (\sqrt{2}, \sqrt{3})\bigr)$ اشتراک $\mathbb{Q}$ با یک مجموعهٔ باز در $\mathbb{R}$ است.)
::::

::::step[گام ۴: نافشرده بودن E در Q]{#step-4 uses="step-1,step-3" cites="open-covers-and-compact-sets,archimedean-property-and-density-of-q,relative-openness-in-subspaces"}
برای هر عدد صحیح $n \ge 2$ تعریف کنید:

$$
G_n = \left\{p \in \mathbb{Q} : 2 + \frac{1}{n} < p^2 < 3\right\}.
$$

هر $G_n$ در $\mathbb{Q}$ باز است: در $\mathbb{R}$ مجموعهٔ $U_n = \left(-\sqrt{3}, -\sqrt{2 + 1/n}\right) \cup \left(\sqrt{2 + 1/n}, \sqrt{3}\right)$ باز است و $G_n = \mathbb{Q} \cap U_n$، پس $G_n$ نسبت به $\mathbb{Q}$ باز است ([[relative-openness-in-subspaces|قضیهٔ ۲.۳۰]] یا برآورد همسایگی گام ۳ با $\varepsilon = \min(p^2 - (2 + 1/n),\, 3 - p^2)$).

افزون بر این، $\{G_n\}_{n=2}^\infty$ مجموعهٔ $E$ را می‌پوشاند: اگر $p \in E$ باشد، آنگاه $p^2 - 2 > 0$، پس بنا بر خاصیت ارشمیدسی ([[archimedean-property-and-density-of-q|قضیهٔ ۱.۲۰(الف)]]) عدد صحیحی چون $n \ge 2$ وجود دارد که $\frac{1}{n} < p^2 - 2$؛ یعنی $2 + \frac{1}{n} < p^2 < 3$ و لذا $p \in G_n$.

به برهان خلف فرض کنید $\{G_n\}_{n=2}^\infty$ زیرپوشش متناهی چون $\{G_{n_1}, \dots, G_{n_k}\}$ داشته باشد و قرار دهید $N = \max\{n_1, \dots, n_k\} \ge 2$. چون $G_2 \subseteq G_3 \subseteq \cdots$ است، داریم:

$$
E \subseteq G_{n_1} \cup \dots \cup G_{n_k} = G_N.
$$

اما در $\mathbb{R}$ داریم $\sqrt{2} < \sqrt{2 + 1/N}$. بنا بر چگالی $\mathbb{Q}$ در $\mathbb{R}$ ([[archimedean-property-and-density-of-q|قضیهٔ ۱.۲۰(ب)]])، عدد گویایی چون $p \in \mathbb{Q}$ وجود دارد به‌طوری که

$$
\sqrt{2} < p < \sqrt{2 + \frac{1}{N}}.
$$

مجذور کردن اعداد مثبت نامساوی $2 < p^2 < 2 + \frac{1}{N} < 3$ را می‌دهد (زیرا $N \ge 2$). پس $p \in E$ در حالی که $p \notin G_N$، که با $E \subseteq G_N$ تناقض دارد. بنابراین $\{G_n\}_{n=2}^\infty$ هیچ زیرپوشش متناهی ندارد و $E$ فشرده نیست.
::::

:::::

:::example[ردیابی عددی ملموس: برش گویا نزدیک جذر ۲]
چون $\sqrt{2} \approx 1.41421\dots$ و $\sqrt{3} \approx 1.73205\dots$ گنگ‌اند، بخش مثبت $E^+ = E \cap (0, \infty)$ برابر است با
$$
E^+ = [\sqrt{2}, \sqrt{3}] \cap \mathbb{Q} = (\sqrt{2}, \sqrt{3}) \cap \mathbb{Q},
$$
و $E = E^+ \cup (-E^+)$ در $\mathbb{Q}$ هم باز و هم بسته و کران‌دار ($|p| < 2$) است. چند عدد گویای صریح نزدیک مرز گنگ $c = \sqrt{2} \approx 1.41421\dots$ را بررسی کنید:
* $p_2 = 1.5 = \frac{3}{2} \in \mathbb{Q}$ دارای $p_2^2 = 2.25 \in (2, 3)$ و $p_1 = 1.42 = \frac{71}{50} \in \mathbb{Q}$ دارای $p_1^2 = 2.0164 \in (2, 3)$ است.
* با بریدن بسط اعشاری $\sqrt{2}$ از بالا، دنبالهٔ گویای $p_2 = 1.5,\ p_1 = 1.42,\ 1.415,\ 1.4143, \dots$ در $E^+$ به $c = \sqrt{2} \notin \mathbb{Q}$ میل می‌کند.

اکنون $-E^+$ را با $G_- = (-\sqrt{3}, -\sqrt{2}) \cap \mathbb{Q}$ و $E^+$ را با مجموعه‌های بازِ در $\mathbb{Q}$ به صورت $U_n = (\sqrt{2} + 1/n, \sqrt{3}) \cap \mathbb{Q}$ ($n \ge 4$) بپوشانید. هر زیرپوشش متناهی چون $\{G_-, U_{n_1}, \dots, U_{n_k}\}$ با $N = \max\{n_1, \dots, n_k\}$ در سمت مثبت تنها $(\sqrt{2} + 1/N, \sqrt{3}) \cap \mathbb{Q}$ را می‌پوشاند. برای نمونه، با $N = 100$ داریم $\sqrt{2} + 0.01 \approx 1.42421\dots > 1.42$؛ پس $p_1 = 1.42 \in E^+$ پوشانده نمی‌شود.
:::

::::::

:::pitfall[خطاهای رایج و حالت‌های مرزی]
1. **کاربرد نادرست قضیهٔ هاینه–بورل در $\mathbb{Q}$:** قضیهٔ هاینه–بورل ([[theorem-heine-borel|قضیهٔ ۲.۴۱]]) فشردگی را **تنها** در $\mathbb{R}^k$ هم‌ارز با «بسته و کران‌دار» می‌داند، نه در $\mathbb{Q}$. در $\mathbb{Q}$، مجموعهٔ $E$ بسته و کران‌دار است اما فشرده نیست، زیرا نقاط حدی گنگ آن یعنی $\pm\sqrt{2}$ و $\pm\sqrt{3}$ بیرون از $\mathbb{Q}$ قرار دارند.
2. **مانع جمع پنداشتن «باز» و «بسته»:** یک مجموعه می‌تواند هم‌زمان هم باز و هم بسته باشد. از آنجا که دو شرط $2 < p^2 < 3$ و $2 \le p^2 \le 3$ روی $\mathbb{Q}$ یکسان‌اند، $E$ در $\mathbb{Q}$ هم باز و هم بسته است.
3. **خلط باز بودن در $\mathbb{Q}$ با باز بودن در $\mathbb{R}$:** مجموعهٔ $E$ در زیرفضای $(\mathbb{Q}, |\cdot|)$ باز است، گرچه در $\mathbb{R}^1$ نه باز است و نه بسته (هر همسایگی حقیقی شامل اعداد گنگ است و $\sqrt{2} \in \overline{E}^{\mathbb{R}} \setminus E$).
:::

:::remark[نگرش کلان و پیوندها]
چرا $E$ در $\mathbb{Q}$ فشرده نیست؟ بنا بر قضیه‌های ۲.۳۳ و ۲.۳۴ ([[theorem-compact-sets-are-closed]])، فشردگی یک ویژگی **ذاتی** است: $E$ در $\mathbb{Q}$ فشرده است اگر و تنها اگر در $\mathbb{R}$ فشرده باشد، که ایجاب می‌کرد $E$ در $\mathbb{R}$ بسته باشد. چون $\sqrt{2}$ نقطهٔ حدی $E$ در $\mathbb{R}$ است و به $E$ تعلق ندارد، $E$ در هیچ فضای متری شامل خود نمی‌تواند فشرده باشد (ببینید [[pitfall-closed-bounded-not-compact]]).

همین مجموعهٔ $E$ ناهمبند بودن کامل $\mathbb{Q}$ را نیز آشکار می‌سازد: $E$ زیرمجموعه‌ای نابدیهی و هم‌باز-هم‌بسته در $\mathbb{Q}$ است که $\mathbb{Q} = E \cup (\mathbb{Q} \setminus E)$ را به دو مجموعهٔ جداشدهٔ ناتهی افراز می‌کند.
:::
