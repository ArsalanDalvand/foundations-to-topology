---
uid: MK-8D0AQT
kind: problem
subtype: university_proof
slug: rudin-ch2-ex-28
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:2c7170d4fa47"
translators:
  - "process:ai-translator/2.0"
title_fa: تمرین ۲.۲۸ رودین — قضیهٔ کانتور–بندیکسون در فضاهای متری جدایی‌پذیر
title_en: Rudin Ex. 2.28 — Cantor–Bendixson Theorem in Separable Metric Spaces
aliases: []
slogan_fa: اثبات تجزیهٔ هر مجموعهٔ بسته در فضای متری جدایی‌پذیر به اجتماع یک مجموعهٔ کامل (شاید تهی) و یک مجموعهٔ حداکثر شمارا همراه با نتیجه برای مجموعه‌های بستهٔ شمارا در R^k
slogan_en: Every closed set in a separable metric space is the union of a (possibly empty) perfect set and an at most countable set, with Corollary for countable closed sets in R^k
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
  - rudin-pma-3e#Ex2.28:p45
authors:
  - human:arsalan-dalvand
created: '2026-12-04T15:20:00Z'
updated: '2026-12-04T15:20:00Z'
rel_requires:
  - neighborhoods-limit-points-and-open-closed-sets
  - open-closed-duality-and-arbitrary-unions
  - theorem-uncountability-of-perfect-sets
  - rudin-ch2-ex-23
  - rudin-ch2-ex-27
rel_applies_theorem:
  - theorem-uncountability-of-perfect-sets
  - open-closed-duality-and-arbitrary-unions
  - countable-union-and-countability-of-q
rel_uses_technique:
  - strategy-disjunction-and-proof-by-cases
  - strategy-reexpressing-negations-and-contradiction
tags:
  - قضیه_کانتور_بندیکسون
  - مجموعه_کامل
  - نقطه_چگالش
  - فضای_جدایی‌پذیر
  - نقطه_منفرد
  - رودین_فصل_۲
---

:::question[تمرین ۲.۲۸ — قضیهٔ کانتور–بندیکسون]{#problem}
ثابت کنید هر مجموعهٔ بسته در یک فضای متری جدایی‌پذیر، اجتماع یک مجموعهٔ کامل (شاید تهی) و یک مجموعهٔ حداکثر شمارا است.

(*نتیجه:* هر مجموعهٔ بستهٔ شمارا در $\mathbb{R}^k$ دارای نقاط تنها (منفرد) است.)

*راهنمایی:* از تمرین ۲۷ ([[rudin-ch2-ex-27]]) استفاده کنید.
:::

:::hint[راهنمایی ۱: صورت‌بندی و چیدمان]{#tier-1 tier=1 foldable}
فرض کنید $X$ یک فضای متری جدایی‌پذیر و $F \subseteq X$ بسته باشد. اگر $F$ حداکثر شمارا باشد، قرار دهید $P = \emptyset$ و $C = F$. اگر $F$ ناشمارا باشد، روش [[rudin-ch2-ex-27]] را با کمک پایهٔ شمارای $\{V_n\}_{n=1}^\infty$ برای $X$ (تضمین‌شده از [[rudin-ch2-ex-23]]) روی مجموعهٔ $P$ متشکل از نقاط چگالش $F$ در $X$ به کار ببندید.
:::

:::hint[راهنمایی ۲: ایدهٔ کلیدی و ابزارها]{#tier-2 tier=2 foldable}
هنگام انتقال [[rudin-ch2-ex-27]] از $\mathbb{R}^k$ به $X$ دو نکتهٔ کلیدی را بررسی کنید: نخست آنکه استدلال تمرین ۲.۲۷ تنها از وجود پایهٔ شمارا بهره برده بود، نه از ساختار اقلیدسی $\mathbb{R}^k$؛ دوم آنکه چون $F$ در $X$ بسته است، هر نقطهٔ چگالش $F$ به $\overline{F} = F$ تعلق دارد و پس $P \subseteq F$. برای نتیجه، کامل بودن را با قضیهٔ ۲.۴۳ ([[theorem-uncountability-of-perfect-sets]]) ترکیب کنید.
:::

:::hint[راهنمایی ۳: اسکلت برهان]{#tier-3 tier=3 foldable}
1. حالت حداکثر شمارا بودن $F$ را با $F = \emptyset \cup F$ پوشش دهید.
2. برای $F$ ناشمارا، یک پایهٔ شمارا چون $\{V_n\}_{n=1}^\infty$ از [[rudin-ch2-ex-23]] بگیرید، اجتماع $W = \bigcup_{n \in I} V_n$ را بر روی همهٔ اندیس‌های $n \in I$ که $F \cap V_n$ حداکثر شمارا است تعریف کنید، و ثابت کنید مجموعهٔ $P$ نقاط چگالش $F$ برابر با $W^c$ (بسته) و کامل است و $P^c \cap F$ حداکثر شمارا است.
3. از بسته بودن $F$ نتیجه بگیرید $P \subseteq F$ است، که تجزیهٔ $F = P \cup (F \setminus P)$ را می‌دهد.
4. برای نتیجه: اگر یک مجموعهٔ بستهٔ شمارا و ناتهی $F \subseteq \mathbb{R}^k$ هیچ نقطهٔ تنهایی (منفردی) نداشت، هر نقطه از $F$ نقطهٔ حدی $F$ می‌بود و $F$ یک مجموعهٔ کامل ناتهی در $\mathbb{R}^k$ می‌شد، که با [[theorem-uncountability-of-perfect-sets|قضیهٔ ۲.۴۳]] در تناقض است.
:::

::::::solution[راه‌حل کامل و استوار]{#solution foldable}

فرض کنید $X$ یک فضای متری جدایی‌پذیر و $F \subseteq X$ یک زیرمجموعهٔ بسته از $X$ باشد.

:::::proof[تجزیهٔ کانتور–بندیکسون در فضاهای متری جدایی‌پذیر]{#proof-cantor-bendixson}

::::step[گام ۱: حالتی که F حداکثر شمارا است]{#step-1 cites="neighborhoods-limit-points-and-open-closed-sets,strategy-disjunction-and-proof-by-cases"}
اگر $F$ حداکثر شمارا (متناهی یا شمارای نامتناهی) باشد، قرار دهید $P = \emptyset$ و $C = F$. آنگاه $F = P \cup C$ که در آن $C$ حداکثر شمارا است و $P = \emptyset$ بسته است و به‌طور تهی هیچ نقطهٔ تنهایی ندارد (هر عضو $\emptyset$ به‌طور تهی نقطهٔ حدی $\emptyset$ است)، بنابراین $P$ یک مجموعهٔ کامل (تهی) است.
::::

::::step[گام ۲: نقاط چگالش یک مجموعهٔ بستهٔ ناشمارا]{#step-2 cites="rudin-ch2-ex-23,rudin-ch2-ex-27,open-closed-duality-and-arbitrary-unions,countable-union-and-countability-of-q"}
اکنون فرض کنید $F$ ناشمارا باشد. از آنجا که $X$ جدایی‌پذیر است، [[rudin-ch2-ex-23]] تضمین می‌کند که $X$ دارای یک پایهٔ شمارا چون $\{V_n\}_{n=1}^\infty$ از زیرمجموعه‌های بازِ $X$ است. مجموعهٔ همهٔ نقاط چگالش $F$ در $X$ را $P$ بنامید (نقاط $p \in X$ به‌طوری که $F \cap N_r(p)$ برای هر $r > 0$ ناشمارا است).

همچون [[rudin-ch2-ex-27]]، تعریف کنید:
$$
I = \{n \in \mathbb{N} : F \cap V_n \text{ is at most countable}\}, \qquad W = \bigcup_{n \in I} V_n.
$$
چون هر $V_n$ باز است، $W$ در $X$ باز است. تساوی $P = W^c$ (هم‌ارزِ $P^c = W$) را بررسی می‌کنیم:

* اگر $p \in W$ باشد، آنگاه $p \in V_n$ برای برخی $n \in I$؛ باز بودن $V_n$ عددی چون $r > 0$ با $N_r(p) \subseteq V_n$ می‌دهد، پس $F \cap N_r(p) \subseteq F \cap V_n$ حداکثر شمارا است و $p \notin P$.
* برعکس، اگر $p \notin P$ باشد، عددی چون $r > 0$ وجود دارد به‌طوری که $F \cap N_r(p)$ حداکثر شمارا است؛ چون $N_r(p)$ باز و $\{V_n\}_{n=1}^\infty$ پایه‌ای برای $X$ است، اندیسی چون $n \in \mathbb{N}$ با $p \in V_n \subseteq N_r(p)$ وجود دارد که باعث می‌شود $F \cap V_n$ حداکثر شمارا باشد، پس $n \in I$ و $p \in W$.

بنابراین $P = W^c$ در $X$ **بسته** است. افزون بر این،
$$
F \cap P^c = F \cap W = \bigcup_{n \in I} (F \cap V_n)
$$
اجتماع حداکثر شمارایی از مجموعه‌های حداکثر شمارا و در نتیجه حداکثر شمارا است ([[countable-union-and-countability-of-q|قضیهٔ ۲.۱۲]]). از آنجا که $F$ ناشمارا است و $F = (F \cap P) \cup (F \cap P^c)$، مجموعهٔ $F \cap P$ ناشمارا است و پس $P \ne \emptyset$.

برای هر $p \in P$ و هر $r > 0$، داریم $F \cap N_r(p) = (F \cap P \cap N_r(p)) \cup (F \cap P^c \cap N_r(p))$. چون $F \cap N_r(p)$ ناشمارا و $F \cap P^c \cap N_r(p)$ حداکثر شمارا است، $F \cap P \cap N_r(p)$ ناشمارا است؛ پس $P \cap N_r(p)$ شامل بی‌نهایت نقطهٔ متمایز از $p$ است. بنابراین هر $p \in P$ نقطهٔ حدیِ $P$ است، و در نتیجه $P$ **کامل** است.
::::

::::step[گام ۳: شمول P ⊆ F از بسته بودن F]{#step-3 uses="step-2" cites="neighborhoods-limit-points-and-open-closed-sets"}
اکنون نشان می‌دهیم $P \subseteq F$. فرض کنید $p \in P$ باشد. برای هر $r > 0$، همسایگی $N_r(p)$ شامل ناشمارا نقطه از $F$ است؛ به‌ویژه، $N_r(p) \cap F \ne \emptyset$. اگر $p$ به $F$ تعلق نمی‌داشت، آنگاه چون $F$ بسته است، $F^c$ یک مجموعهٔ باز شامل $p$ می‌بود، پس عددی چون $r > 0$ وجود داشت به‌طوری که $N_r(p) \subseteq F^c$ یعنی $N_r(p) \cap F = \emptyset$، که تناقض است. پس $P \subseteq F$.

با قرار دادن $C = F \setminus P = F \cap P^c$، به افراز زیر می‌رسیم:
$$
F = P \cup C,
$$
که در آن $P$ کامل و $C$ حداکثر شمارا است.
::::

:::::

:::::proof[نتیجه: مجموعه‌های بستهٔ شمارا در R^k دارای نقاط تنها هستند]{#proof-corollary-isolated}

::::step[گام ۴: اثبات نتیجه]{#step-4 cites="theorem-uncountability-of-perfect-sets,neighborhoods-limit-points-and-open-closed-sets,strategy-reexpressing-negations-and-contradiction"}
فرض کنید $F \subseteq \mathbb{R}^k$ یک مجموعهٔ بستهٔ شمارا باشد (در تعریف ۲.۴ رودین، *شمارا* به معنای شمارای نامتناهی است؛ اگر $F$ ناتهی و متناهی باشد، هر نقطهٔ $F$ به‌طور مستقیم نقطهٔ تنها است زیرا بنا بر قضیهٔ ۲.۲۰ مجموعه‌های متناهی هیچ نقطهٔ حدی ندارند). بنابراین $F \ne \emptyset$ و $F$ حداکثر شمارا است.

به برهان خلف فرض می‌کنیم $F$ هیچ نقطهٔ تنهایی (منفردی) ندارد. آنگاه هر نقطهٔ $p \in F$ نقطهٔ حدیِ $F$ است. از آنجا که $F$ در $\mathbb{R}^k$ بسته است، هر نقطهٔ حدیِ $F$ نیز در $F$ قرار دارد. پس $F$ یک زیرمجموعهٔ کامل و ناتهی از $\mathbb{R}^k$ است. بنا بر قضیهٔ ۲.۴۳ ([[theorem-uncountability-of-perfect-sets]])، هر مجموعهٔ کامل ناتهی در $\mathbb{R}^k$ ناشمارا است که با شمارا بودن $F$ در تناقض است. بنابراین $F$ دست‌کم دارای یک نقطهٔ تنها (منفرد) است.
::::

:::::

::::::

:::pitfall[خطاهای رایج و حالت‌های مرزی]
1. **فراموش کردن اثبات $P \subseteq F$:** در [[rudin-ch2-ex-27]]، یک مجموعهٔ ناشمارای دلخواه $E$ می‌تواند نقاط چگالش بیرون از $E$ داشته باشد (مثلاً $E = (0, 1)$ دارای $P = [0, 1]$ است). در اینجا $F$ *بسته* است، و دقیقاً همین شرط است که $P \subseteq \overline{F} = F$ را اجباری و تجزیهٔ $F = P \cup (F \setminus P)$ را برقرار می‌کند!
2. **تعمیم نتیجه به فضاهای متری جدایی‌پذیر دلخواه:** نتیجه در $\mathbb{R}^k$ برقرار است زیرا قضیهٔ ۲.۴۳ ([[theorem-uncountability-of-perfect-sets]]) در $\mathbb{R}^k$ برقرار است. در یک فضای متری جدایی‌پذیر دلخواه، یک مجموعهٔ بستهٔ شمارا و ناتهی لزوماً نقطهٔ تنها ندارد! برای نمونه، در $X = \mathbb{Q}$ با متریک $d(p, q) = |p - q|$، فضای $X$ جدایی‌پذیر است و $F = \mathbb{Q}$ بسته، شمارای نامتناهی و ناتهی است، اما هر نقطهٔ $\mathbb{Q}$ نقطهٔ حدی $\mathbb{Q}$ است و بنابراین $\mathbb{Q}$ *هیچ* نقطهٔ تنهایی ندارد.
3. **حالت مرزی مجموعهٔ تهی:** مجموعهٔ تهی $\emptyset$ در $\mathbb{R}^k$ شمارا و بسته است و به‌طور تهی نقطهٔ تنهایی ندارد؛ قرارداد رودین در تعریف ۲.۴ واژهٔ *شمارا* را به معنای *شمارای نامتناهی* به کار می‌برد (که خودبه‌خود $F$ را ناتهی می‌کند).
:::

:::remark[نگرش کلان و پیوندها]
این تمرین همان **قضیهٔ کانتور–بندیکسون** (۱۸۸۳/۱۸۸۴) برای فضاهای متری جدایی‌پذیر است که از پژوهش‌های گئورگ کانتور دربارهٔ مجموعه‌های یکتایی سری‌های مثلثاتی انگیزه گرفت.

در فضاهای متری تام و جدایی‌پذیر (فضاهای لهستانی، از جمله $\mathbb{R}^k$)، هر مجموعهٔ کامل ناتهی ناشمارا و هم‌توان با پیوستار $\mathfrak{c}$ است، بنابراین هر مجموعهٔ بستهٔ $F \subseteq \mathbb{R}^k$ یا حداکثر شمارا است یا دارای کاردینال $\mathfrak{c}$ است؛ این امر پاسخی مثبت به فرضیهٔ پیوستار برای همهٔ زیرمجموعه‌های بستهٔ $\mathbb{R}^k$ می‌دهد. افزون بر این، در تجزیهٔ یکتای $F = P \cup C$ (با شرط اینکه $P$ بزرگ‌ترین زیرمجموعهٔ کامل $F$ باشد)، $P$ را *هستهٔ کامل* و $C$ را *بخش پراکنده* (scattered) می‌نامند.
:::
