---
uid: MK-SFA40G
kind: problem
subtype: university_proof
slug: rudin-ch2-ex-26
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:568b83e0c649"
translators:
  - "process:ai-translator/2.0"
title_fa: تمرین ۲.۲۶ رودین — هم‌ارزی فشردگی نقطه‌حدی و فشردگی در فضاهای متری
title_en: Rudin Ex. 2.26 — Limit-Point Compactness Implies Compactness in Metric Spaces
aliases: []
slogan_fa: اثبات فشردگی هر فضای متری با خاصیت وجود نقطهٔ حدی برای هر زیرمجموعهٔ نامتناهی از راه پایهٔ شمارا، خاصیت لیندلف و برهان خلف
slogan_en: Every metric space in which every infinite subset has a limit point is compact, proved via a countable base, countable subcovers, and contradiction
msc_primary: '54E35'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: evaluate
bloom_knowledge: conceptual
dok: 4
sources:
  - rudin-pma-3e#Ex2.26:p45
authors:
  - human:arsalan-dalvand
created: '2026-12-04T15:20:00Z'
updated: '2026-12-04T15:20:00Z'
rel_requires:
  - open-covers-and-compact-sets
  - infinite-subsets-of-compact-sets
  - neighborhoods-open-and-infinite-limit-points
  - rudin-ch2-ex-23
  - rudin-ch2-ex-24
rel_applies_theorem:
  - open-covers-and-compact-sets
  - neighborhoods-open-and-infinite-limit-points
rel_uses_technique:
  - strategy-reexpressing-negations-and-contradiction
  - strategy-disjunction-and-proof-by-cases
tags:
  - مجموعه_فشرده
  - نقطه_حدی
  - پایه_شمارا
  - فضای_متری
  - رودین_فصل_۲
---

:::question[تمرین ۲.۲۶ — فشردگی نقطه‌حدی فشردگی را نتیجه می‌دهد]{#problem}
فرض کنید $X$ یک فضای متری است که در آن هر زیرمجموعهٔ نامتناهی دارای یک نقطهٔ حدی است. ثابت کنید $X$ فشرده است.

*راهنمایی:* بنا بر تمرین‌های ۲۳ و ۲۴ ([[rudin-ch2-ex-23]] و [[rudin-ch2-ex-24]])، $X$ دارای یک پایهٔ شمارا است. نتیجه می‌شود که هر پوشش بازِ $X$ دارای یک زیرپوشش شمارا چون $\{G_n\}$ ($n = 1, 2, 3, \dots$) است. اگر هیچ زیرخانوادهٔ متناهی از $\{G_n\}$ فضای $X$ را نپوشاند، آنگاه متمم $F_n$ از $G_1 \cup \dots \cup G_n$ برای هر $n$ ناتهی است، اما $\bigcap F_n$ تهی است. اگر $E$ مجموعه‌ای شامل یک نقطه از هر $F_n$ باشد، یک نقطهٔ حدی از $E$ را در نظر بگیرید و به تناقض برسید.
:::

:::hint[راهنمایی ۱: صورت‌بندی و چیدمان]{#tier-1 tier=1 foldable}
ابتدا زنجیرهٔ [[rudin-ch2-ex-24]] و [[rudin-ch2-ex-23]] را به کار گیرید: فرضِ داشتن نقطهٔ حدی برای هر زیرمجموعهٔ نامتناهی ایجاب می‌کند $X$ جدایی‌پذیر باشد، و جدایی‌پذیری به $X$ یک پایهٔ شمارا چون $\{V_m\}_{m=1}^\infty$ می‌دهد. از این پایه برای کاهش دادن هر پوشش بازِ دلخواه $\{U_\alpha\}_{\alpha \in A}$ از $X$ به یک زیرپوشش حداکثر شمارا استفاده کنید.
:::

:::hint[راهنمایی ۲: ایدهٔ کلیدی و ابزارها]{#tier-2 tier=2 foldable}
با داشتن زیرپوشش شمارای $\{G_n\}_{n=1}^\infty$ بدون زیرپوشش متناهی، مجموعه‌های بستهٔ نزولی $F_n = X \setminus (G_1 \cup \dots \cup G_n)$ را تعریف کنید. برای هر $n \ge 1$ نقطه‌ای چون $x_n \in F_n$ برگزینید و قرار دهید $E = \{x_n : n \ge 1\}$. دقت کنید: پیش از به کار بردن فرضِ زیرمجموعهٔ نامتناهی روی $E$، باید حالت متناهی بودن $E$ را کنار بگذارید!
:::

:::hint[راهنمایی ۳: اسکلت برهان]{#tier-3 tier=3 foldable}
1. از [[rudin-ch2-ex-24]] و [[rudin-ch2-ex-23]] نتیجه بگیرید که $X$ یک پایهٔ شمارا چون $\{V_m\}_{m=1}^\infty$ دارد.
2. نشان دهید هر پوشش باز $\{U_\alpha\}_{\alpha \in A}$ از $X$ دارای یک زیرپوشش شمارا چون $\{G_n\}_{n=1}^\infty$ است (با انتخاب یک $U_\alpha$ برای هر $V_m$ که درون یکی از اعضای پوشش قرار می‌گیرد).
3. با فرض اینکه هیچ زیرخانوادهٔ متناهی‌ای $X$ را نمی‌پوشاند، قرار دهید $F_n = X \setminus (G_1 \cup \dots \cup G_n) \ne \emptyset$، توجه کنید $\bigcap_{n=1}^\infty F_n = \emptyset$ است، و برای هر $n$ نقطه‌ای چون $x_n \in F_n$ انتخاب کنید.
4. مجموعهٔ $E = \{x_n : n \ge 1\}$ را در دو حالت بررسی کنید: اگر $E$ متناهی باشد، یک نقطه بی‌نهایت بار تکرار می‌شود و در $\bigcap_{n=1}^\infty F_n$ می‌افتد؛ اگر $E$ نامتناهی باشد، $E$ دارای نقطهٔ حدی $p \in G_N$ است که بنا بر [[neighborhoods-open-and-infinite-limit-points|قضیهٔ ۲.۲۰]] ایجاب می‌کند $G_N$ شامل بی‌نهایت عضو از $E$ باشد، و این با $x_n \notin G_N$ برای همهٔ $n \ge N$ در تناقض است.
:::

::::::solution[راه‌حل کامل و استوار]{#solution foldable}

اگر $X = \emptyset$ باشد، آنگاه زیرخانوادهٔ تهی از هر پوشش باز، $X$ را می‌پوشاند و پس $X$ فشرده است. از این پس فرض می‌کنیم $X \ne \emptyset$ باشد.

:::::proof[پایهٔ شمارا، کاهش لیندلف و تناقض از طریق نقاط حدی]{#proof-limit-pt-compact}

::::step[گام ۱: وجود یک پایهٔ شمارا]{#step-1 cites="rudin-ch2-ex-24,rudin-ch2-ex-23"}
بنا بر فرض، هر زیرمجموعهٔ نامتناهی از $X$ دارای یک نقطهٔ حدی در $X$ است. بنا بر [[rudin-ch2-ex-24]]، فضای $X$ جدایی‌پذیر است. بنا بر [[rudin-ch2-ex-23]]، هر فضای متری جدایی‌پذیر دارای یک پایهٔ شمارا چون $\{V_m\}_{m=1}^\infty$ از زیرمجموعه‌های باز است: برای هر $x \in X$ و هر مجموعهٔ باز $U \subseteq X$ با $x \in U$، اندیسی چون $m$ وجود دارد به‌طوری که $x \in V_m \subseteq U$.
::::

::::step[گام ۲: استخراج یک زیرپوشش شمارا]{#step-2 uses="step-1" cites="open-covers-and-compact-sets"}
فرض کنید $\{U_\alpha\}_{\alpha \in A}$ یک پوشش باز دلخواه برای $X$ باشد، یعنی $X = \bigcup_{\alpha \in A} U_\alpha$. زیرخانوادهٔ زیر را از اعضای پایه تعریف می‌کنیم:
$$
\mathcal{B}' = \{V_m : m \ge 1 \text{ and } \exists \alpha \in A \text{ such that } V_m \subseteq U_\alpha\}.
$$
از آنجا که $\mathcal{B}' \subseteq \{V_m\}_{m=1}^\infty$، خانوادهٔ $\mathcal{B}'$ حداکثر شمارا است. افزون بر این، $\mathcal{B}'$ فضای $X$ را می‌پوشاند: برای هر $x \in X$، اندیسی چون $\alpha \in A$ وجود دارد به‌طوری که $x \in U_\alpha$؛ و چون $U_\alpha$ باز و $\{V_m\}$ یک پایه است، اندیسی چون $m \ge 1$ وجود دارد به‌طوری که $x \in V_m \subseteq U_\alpha$، که نشان می‌دهد $V_m \in \mathcal{B}'$.

چون $X \ne \emptyset$ است، $\mathcal{B}'$ ناتهی است. اگر $\mathcal{B}'$ متناهی باشد، مثلاً $\mathcal{B}' = \{W_1, \dots, W_k\}$، انتخاب $\alpha_j \in A$ با $W_j \subseteq U_{\alpha_j}$ مستقیماً زیرپوشش متناهی $\{U_{\alpha_1}, \dots, U_{\alpha_k}\}$ را به دست می‌دهد. در غیر این صورت $\mathcal{B}'$ شمارای نامتناهی است، مثلاً $\mathcal{B}' = \{W_1, W_2, \dots\}$؛ در حقیقت در هر دو حالت می‌توانیم $\mathcal{B}'$ را به‌صورت دنبالهٔ $\{W_n\}_{n=1}^\infty$ شمارش کنیم (در حالت متناهی با تکرار $W_k$). برای هر $n \ge 1$، اندیسی چون $\alpha_n \in A$ را به‌طوری برگزینید که $W_n \subseteq U_{\alpha_n}$، و قرار دهید $G_n = U_{\alpha_n}$. آنگاه $\{G_n\}_{n=1}^\infty$ یک زیرپوشش شمارا از $\{U_\alpha\}_{\alpha \in A}$ است زیرا:
$$
X = \bigcup_{n=1}^\infty W_n \subseteq \bigcup_{n=1}^\infty G_n \subseteq X.
$$
::::

::::step[گام ۳: ساخت متمم‌های نزولی F_n]{#step-3 uses="step-2" cites="strategy-reexpressing-negations-and-contradiction"}
به برهان خلف فرض می‌کنیم هیچ زیرخانوادهٔ متناهی از $\{G_n\}_{n=1}^\infty$ فضای $X$ را نمی‌پوشاند. برای هر $n \ge 1$ تعریف کنید:
$$
F_n = X \setminus (G_1 \cup G_2 \cup \dots \cup G_n).
$$
آنگاه برای هر $n \ge 1$ داریم $F_n \ne \emptyset$ (زیرا $G_1 \cup \dots \cup G_n \ne X$) و مجموعه‌های $F_n$ به‌صورت نزولی در هم قرار دارند:
$$
F_1 \supseteq F_2 \supseteq F_3 \supseteq \dots
$$
از آنجا که $\{G_n\}_{n=1}^\infty$ فضای $X$ را می‌پوشاند، بنا بر قانون دمورگان داریم:
$$
\begin{aligned}
\bigcap_{n=1}^\infty F_n &= \bigcap_{n=1}^\infty \left(X \setminus \bigcup_{k=1}^n G_k\right) \\
                        &= X \setminus \bigcup_{n=1}^\infty G_n = X \setminus X = \emptyset.
\end{aligned}
$$
برای هر $n \ge 1$، نقطه‌ای چون $x_n \in F_n$ را برگزینید و زیرمجموعهٔ زیر را تعریف کنید:
$$
E = \{x_n : n \ge 1\} \subseteq X.
$$
::::

::::step[گام ۴: حالت‌بندی روی E — متناهی در برابر نامتناهی]{#step-4 uses="step-3" cites="neighborhoods-open-and-infinite-limit-points,strategy-disjunction-and-proof-by-cases,finite-sets-and-pigeonhole"}
هر دو حالت ممکن برای شمارش‌پذیری و اندازه‌ٔ $E$ را بررسی می‌کنیم:

* **حالت ۱: $E$ متناهی است.**
  از آنجا که بی‌نهایت اندیس $n \ge 1$ داریم و $E$ تنها دارای اعضای متناهی است، اصل لانه‌کبوتری وجود دست‌کم یک نقطهٔ $x \in E$ را تضمین می‌کند به‌طوری که $x_n = x$ برای بی‌نهایت اندیس $n$ برقرار است. پس برای هر $m \ge 1$ دلخواه، می‌توان اندیسی چون $n \ge m$ با $x_n = x$ یافت. چون $n \ge m$ ایجاب می‌کند $F_n \subseteq F_m$، داریم:
  $$
  x = x_n \in F_n \subseteq F_m.
  $$
  از آنجا که $m \ge 1$ دلخواه بود، نتیجه می‌شود $x \in \bigcap_{m=1}^\infty F_m$ که با $\bigcap_{m=1}^\infty F_m = \emptyset$ در تناقض است.

* **حالت ۲: $E$ نامتناهی است.**
  بنا بر فرض مسئله، زیرمجموعهٔ نامتناهی $E \subseteq X$ دارای یک نقطهٔ حدی $p \in X$ است. از آنجا که $\{G_n\}_{n=1}^\infty$ فضای $X$ را می‌پوشاند، اندیسی چون $N \ge 1$ وجود دارد به‌طوری که $p \in G_N$. چون $G_N$ باز است، عددی چون $r > 0$ وجود دارد به‌طوری که همسایگی $N_r(p) \subseteq G_N$. بنا بر قضیهٔ ۲.۲۰ ([[neighborhoods-open-and-infinite-limit-points]])، هر همسایگی یک نقطهٔ حدی از $E$ شامل بی‌نهایت نقطه از $E$ است. در نتیجه، $N_r(p) \cap E$ — و بنابراین $G_N \cap E$ — نامتناهی است.

  از سوی دیگر، برای هر $n \ge N$، داریم $x_n \in F_n = X \setminus (G_1 \cup \dots \cup G_n)$ که ایجاب می‌کند $x_n \notin G_N$ (زیرا $N \le n$). بنابراین:
  $$
  G_N \cap E \subseteq \{x_1, x_2, \dots, x_{N-1}\},
  $$
  که مجموعه‌ای متناهی با حداکثر $N - 1$ عضو است. این با نامتناهی بودن $G_N \cap E$ در تناقض است.

:::warrant[تکمیل تناقض]{#warrant-both-cases}
هر دو حالت ۱ و ۲ به تناقض می‌انجامند. بنابراین یک زیرخانوادهٔ متناهی از $\{G_n\}_{n=1}^\infty$ — و در نتیجه از پوشش باز اصلی $\{U_\alpha\}_{\alpha \in A}$ — فضای $X$ را می‌پوشاند. پس $X$ فشرده است.
:::
::::

:::::

::::::

:::pitfall[خطاهای رایج و حالت‌های مرزی]
1. **فرض کردن نامتناهی بودن $E = \{x_n : n \ge 1\}$ بدون اثبات:** انتخاب یک نقطهٔ $x_n \in F_n$ برای هر $n$ تضمین نمی‌کند که نقاط $x_1, x_2, \dots$ دو‌به‌دو متمایز باشند! اگر $E$ متناهی باشد، فرض «هر زیرمجموعهٔ نامتناهی نقطهٔ حدی دارد» روی $E$ قابل اعمال نیست؛ بنابراین حالت ۱ باید صراحتاً با کمک یکنوایی $F_1 \supseteq F_2 \supseteq \dots$ رد شود.
2. **پنداشتن اینکه نقطهٔ حدی $p$ حتماً در $E$ است:** نقطهٔ حدی $p$ از $E$ عضوی از $X$ است و لازم نیست در خود $E$ قرار داشته باشد؛ تمام چیزی که نیاز داریم این است که $p \in X = \bigcup_{n=1}^\infty G_n$، پس $p \in G_N$ برای برخی $N$.
3. **خلط فضاهای متری با فضاهای توپولوژیک عام:** در فضاهای توپولوژیک غیرمتری‌شدنی، فشردگی نقطه‌حدی (داشتن نقطهٔ حدی برای هر زیرمجموعهٔ نامتناهی) لزوماً فشردگی را نتیجه نمی‌دهد؛ وجود پایهٔ شمارا از طریق [[rudin-ch2-ex-24]] و [[rudin-ch2-ex-23]] قویاً به ساختار متری متکی است.
:::

:::remark[نگرش کلان و پیوندها]
تمرین ۲.۲۶ در کنار قضیهٔ ۲.۳۷ ([[infinite-subsets-of-compact-sets]]) هم‌ارزی بنیادین زیر را در **همهٔ فضاهای متری** کامل می‌کند: یک فضای متری $X$ فشرده است اگر و تنها اگر هر زیرمجموعهٔ نامتناهی از $X$ دارای یک نقطهٔ حدی در $X$ باشد (و چنان‌که در فصل ۳ دیده می‌شود، اگر و تنها اگر هر دنباله در $X$ دارای یک زیردنبالهٔ همگرا باشد).

در [[theorem-heine-borel|قضیهٔ ۲.۴۱]]، رودین این هم‌ارزی را به‌طور خاص برای زیرمجموعه‌های $\mathbb{R}^k$ ثابت می‌کند؛ تمرین‌های ۲.۲۲ تا ۲.۲۶ هم‌ارزیِ فشردگی و فشردگی نقطه‌حدی را به *همهٔ* فضاهای متری تعمیم می‌دهند و نشان می‌دهند چگونه پایه‌های شمارا (شمارش‌پذیری دوم یا خاصیت لیندلف) کنترل موضعی نقاط حدی را به زیرپوشش‌های متناهی سرتاسری پیوند می‌دهند.
:::
