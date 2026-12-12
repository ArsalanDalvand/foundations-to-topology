---
uid: MK-PRNCVC
kind: problem
subtype: university_proof
slug: rudin-ch2-ex-27
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:4734bdae90d7"
translators:
  - "process:ai-translator/2.0"
title_fa: تمرین ۲.۲۷ رودین — نقاط چگالش زیرمجموعهٔ ناشمارای R^k و کامل بودن مجموعهٔ آن‌ها
title_en: Rudin Ex. 2.27 — Condensation Points of an Uncountable Subset of R^k
aliases: []
slogan_fa: اثبات کامل بودن مجموعهٔ نقاط چگالش P برای هر زیرمجموعهٔ ناشمارای E در R^k و حداکثر شمارا بودن P^c ∩ E از راه پایهٔ شمارا
slogan_en: For any uncountable E in R^k, the set P of condensation points is perfect and P^c ∩ E is at most countable, proved via a countable base
msc_primary: '54E35'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: analyze
bloom_knowledge: conceptual
dok: 4
sources:
  - rudin-pma-3e#Ex2.27:p45
authors:
  - human:arsalan-dalvand
created: '2026-12-04T15:20:00Z'
updated: '2026-12-04T15:20:00Z'
rel_requires:
  - neighborhoods-limit-points-and-open-closed-sets
  - open-closed-duality-and-arbitrary-unions
  - rudin-countability-bridge
  - countable-union-and-countability-of-q
  - rudin-ch2-ex-22
  - rudin-ch2-ex-23
rel_applies_theorem:
  - open-closed-duality-and-arbitrary-unions
  - countable-union-and-countability-of-q
rel_uses_technique:
  - strategy-reexpressing-negations-and-contradiction
  - strategy-proving-universal-goals
tags:
  - نقطه_چگالش
  - مجموعه_کامل
  - پایه_شمارا
  - فضای_جدایی‌پذیر
  - فضای_اقلیدسی
  - رودین_فصل_۲
---

:::question[تمرین ۲.۲۷ — نقاط چگالش مجموعه‌های ناشمارا در $\mathbb{R}^k$]{#problem}
نقطهٔ $p$ در یک فضای متری $X$ را یک *نقطهٔ چگالش* مجموعهٔ $E \subset X$ می‌نامیم اگر هر همسایگیِ $p$ شامل ناشمارا نقطه از $E$ باشد.

فرض کنید $E \subset \mathbb{R}^k$، $E$ ناشمارا باشد، و $P$ مجموعهٔ همهٔ نقاط چگالش $E$ باشد. ثابت کنید $P$ کامل است و حداکثر شمارا نقطه از $E$ در $P$ نیستند. به بیان دیگر، نشان دهید $P^c \cap E$ حداکثر شمارا است.

*راهنمایی:* $\{V_n\}$ را یک پایهٔ شمارا برای $\mathbb{R}^k$ بگیرید، $W$ را اجتماع آن $V_n$هایی قرار دهید که $E \cap V_n$ حداکثر شمارا است، و نشان دهید $P = W^c$.
:::

:::hint[راهنمایی ۱: صورت‌بندی و چیدمان]{#tier-1 tier=1 foldable}
بنا بر [[rudin-ch2-ex-22]] و [[rudin-ch2-ex-23]]، فضای $\mathbb{R}^k$ دارای یک پایهٔ شمارا چون $\{V_n\}_{n=1}^\infty$ است. به پیروی از راهنمایی رودین، $I$ را مجموعهٔ همهٔ $n \ge 1$هایی بگیرید که $E \cap V_n$ حداکثر شمارا است و قرار دهید $W = \bigcup_{n \in I} V_n$. توجه کنید که $W$ باز است، بنابراین $W^c$ بسته است.
:::

:::hint[راهنمایی ۲: ایدهٔ کلیدی و ابزارها]{#tier-2 tier=2 foldable}
تساوی مجموعه‌ای $P = W^c$ (هم‌ارزِ $P^c = W$) را با دو شمول متقابل از روی خاصیت تعریفی پایه ثابت کنید. آنگاه $P^c \cap E = W \cap E = \bigcup_{n \in I} (E \cap V_n)$ اجتماعی شمارا از مجموعه‌های حداکثر شمارا خواهد بود! سرانجام، برای آنکه نشان دهید هر $p \in P$ نقطهٔ حدی $P$ است، یک همسایگی دلخواه $V$ از $p$ بگیرید و توجه کنید که $E \cap V$ ناشمارا و $E \cap P^c \cap V$ حداکثر شمارا است.
:::

:::hint[راهنمایی ۳: اسکلت برهان]{#tier-3 tier=3 foldable}
1. نشان دهید $P^c = W$: اگر $p \in W$ باشد، یک $V_n \ni p$ هست که $E \cap V_n$ حداکثر شمارا است و همسایگی‌ای درون $V_n$ با حداکثر شمارا نقطه از $E$ می‌دهد. برعکس، اگر $p \notin P$ باشد، یک $N_r(p)$ هست که $E \cap N_r(p)$ حداکثر شمارا است، پس یک عضو پایهٔ $V_n \subseteq N_r(p)$ می‌دهد $p \in W$.

2. نتیجه بگیرید $P = W^c$ بسته است و $P^c \cap E = \bigcup_{n \in I} (E \cap V_n)$ بنا بر [[countable-union-and-countability-of-q|قضیهٔ ۲.۱۲]] حداکثر شمارا است.

3. استنتاج کنید $E \cap P$ ناشمارا است (پس $P \ne \emptyset$). برای هر $p \in P$ و همسایگی $N_r(p)$، با افراز $E \cap N_r(p) = (E \cap P \cap N_r(p)) \cup (E \cap P^c \cap N_r(p))$ نشان دهید $P \cap N_r(p)$ ناشمارا است تا کامل بودن $P$ ثابت شود.
:::

::::::solution[راه‌حل کامل و استوار]{#solution foldable}

:::tip[جرقهٔ کلیدی]
کنار گذاشتن همهٔ اعضای پایهٔ $V_n$ که اشتراکشان با $E$ حداکثر شمارا است تنها بخش شمارایی از $E$ را حذف می‌کند و مجموعهٔ بستهٔ $P = W^c$ را بر جا می‌گذارد. هر همسایگی یک نقطه در $P$ اشتراک ناشمارایی با $E \cap P$ دارد، پس $P$ نقطهٔ تنها ندارد.
:::

:::::proof[بسته بودن $P$، شمارا بودن $P^c \cap E$ و کامل بودن $P$]{#proof-condensation-pts}

::::step[گام ۱: پایهٔ شمارا و تعریف $W$]{#step-1 cites="rudin-ch2-ex-22,rudin-ch2-ex-23"}
بنا بر [[rudin-ch2-ex-22]]، فضای $\mathbb{R}^k$ جدایی‌پذیر است (برای نمونه، $\mathbb{Q}^k$ یک زیرمجموعهٔ چگالِ شمارا است). بنا بر [[rudin-ch2-ex-23]]، فضای $\mathbb{R}^k$ دارای یک پایهٔ شمارا چون $\{V_n\}_{n=1}^\infty$ از مجموعه‌های باز است. مجموعهٔ اندیس‌های زیر را تعریف کنید:
$$
I = \{n \in \mathbb{N} : E \cap V_n \text{ is at most countable}\},
$$
و قرار دهید:
$$
W = \bigcup_{n \in I} V_n.
$$
(اگر $I = \emptyset$ باشد، آنگاه $W = \emptyset$ است.) از آنجا که هر $V_n$ باز است، بنا بر قضیهٔ ۲.۲۴(الف) ([[open-closed-duality-and-arbitrary-unions]]) مجموعهٔ $W$ در $\mathbb{R}^k$ باز است.
::::

::::step[گام ۲: اثبات $P = W^c$ (و در نتیجه بسته بودن $P$)]{#step-2 uses="step-1" cites="open-closed-duality-and-arbitrary-unions"}
تساوی $P^c = W$ را که هم‌ارز با $P = W^c$ است، تحقیق می‌کنیم:

* **$W \subseteq P^c$:** فرض کنید $p \in W$ باشد. آنگاه اندیسی چون $n \in I$ وجود دارد به‌طوری که $p \in V_n$. چون $V_n$ باز است، عددی چون $r > 0$ وجود دارد به‌طوری که همسایگی $N_r(p) \subseteq V_n$. در نتیجه:
  $$
  E \cap N_r(p) \subseteq E \cap V_n.
  $$
  چون $n \in I$ است، $E \cap V_n$ حداکثر شمارا است و بنابراین زیرمجموعه‌اش $E \cap N_r(p)$ نیز حداکثر شمارا است. پس $p$ دارای همسایگی‌ای است که شامل ناشمارا نقطه از $E$ نیست، یعنی $p \notin P$ یا به عبارتی $p \in P^c$.

* **$P^c \subseteq W$:** فرض کنید $p \in P^c$ باشد. بنا بر نقیض تعریف نقطهٔ چگالش، عددی چون $r > 0$ وجود دارد به‌طوری که $E \cap N_r(p)$ حداکثر شمارا است. از آنجا که $N_r(p)$ باز است (قضیهٔ ۲.۱۹) و $\{V_n\}_{n=1}^\infty$ پایه‌ای برای $\mathbb{R}^k$ است، اندیسی چون $n \in \mathbb{N}$ وجود دارد به‌طوری که:
  $$
  p \in V_n \subseteq N_r(p).
  $$
  آنگاه $E \cap V_n \subseteq E \cap N_r(p)$ حداکثر شمارا است، پس $n \in I$ و در نتیجه $p \in V_n \subseteq W$.

بنابراین $P^c = W$، یعنی $P = W^c$. چون $W$ باز است، بنا بر قضیهٔ ۲.۲۳ ([[open-closed-duality-and-arbitrary-unions]]) مجموعهٔ $P$ **بسته** است.
::::

::::step[گام ۳: نشان دادن حداکثر شمارا بودن $P^c \cap E$]{#step-3 uses="step-2" cites="countable-union-and-countability-of-q,rudin-countability-bridge"}
با استفاده از $P^c = W = \bigcup_{n \in I} V_n$ می‌نویسیم:
$$
P^c \cap E = W \cap E = \left(\bigcup_{n \in I} V_n\right) \cap E = \bigcup_{n \in I} (E \cap V_n).
$$
مجموعهٔ اندیس‌های $I \subseteq \mathbb{N}$ حداکثر شمارا است و برای هر $n \in I$، مجموعهٔ $E \cap V_n$ بنا بر تعریف $I$ حداکثر شمارا است. بنا بر قضیهٔ ۲.۱۲ ([[rudin-countability-bridge]]، [[countable-union-and-countability-of-q]])، اجتماع حداکثر شمارای مجموعه‌های حداکثر شمارا، حداکثر شمارا است. پس $P^c \cap E$ حداکثر شمارا است.

:::warrant[ناتهی بودن $P$]{#warrant-p-nonempty}
توجه کنید که $E = (P \cap E) \cup (P^c \cap E)$. از آنجا که $E$ ناشمارا و $P^c \cap E$ حداکثر شمارا است، $P \cap E$ ناگزیر ناشمارا است (اگر $P \cap E$ حداکثر شمارا بود، $E$ اجتماع دو مجموعهٔ حداکثر شمارا و در نتیجه حداکثر شمارا می‌شد). به‌ویژه، $P \ne \emptyset$.
:::
::::

::::step[گام ۴: هر نقطهٔ $P$ نقطهٔ حدی $P$ است]{#step-4 uses="step-3" cites="neighborhoods-limit-points-and-open-closed-sets,strategy-reexpressing-negations-and-contradiction"}
فرض کنید $p \in P$ دلخواه باشد و $N_r(p)$ ($r > 0$) هر همسایگی از $p$ باشد. چون $p$ نقطهٔ چگالش $E$ است، مجموعهٔ $E \cap N_r(p)$ ناشمارا است. این اشتراک را بر پایهٔ عضویت در $P$ افراز می‌کنیم:
$$
E \cap N_r(p) = \bigl(E \cap P \cap N_r(p)\bigr) \cup \bigl(E \cap P^c \cap N_r(p)\bigr).
$$
بنا بر گام ۳، $E \cap P^c$ حداکثر شمارا است، پس زیرمجموعه‌اش $E \cap P^c \cap N_r(p)$ نیز حداکثر شمارا است. اگر $E \cap P \cap N_r(p)$ هم حداکثر شمارا بود، $E \cap N_r(p)$ حداکثر شمارا می‌شد که با $p \in P$ تناقض دارد.

بنابراین $E \cap P \cap N_r(p)$ و به‌ویژه $P \cap N_r(p)$ ناشمارا است. چون حذف تک‌نقطهٔ $p$ از یک مجموعهٔ ناشمارا مجموعه‌ای ناشمارا (و پس ناتهی) بر جا می‌گذارد، نقطه‌ای چون $q \in P \cap N_r(p)$ با $q \ne p$ وجود دارد. پس هر $p \in P$ نقطهٔ حدیِ $P$ است و همراه با گام ۲ نتیجه می‌شود $P$ **کامل** است.
::::

:::::

::::::

:::pitfall[خطاهای رایج و حالت‌های مرزی]
1. **پنداشتن اینکه $P$ حتماً زیرمجموعه‌ای از $E$ است:** به‌طور کلی، نقطهٔ چگالش $E$ لازم نیست در خود $E$ باشد. برای نمونه، اگر $E = (0, 1) \subseteq \mathbb{R}^1$ باشد، آنگاه $P = [0, 1]$ است و $0, 1 \in P \setminus E$. (وقتی $E$ بسته باشد، $P \subseteq E$ است؛ چنان‌که در [[rudin-ch2-ex-28]] به کار می‌رود.)

2. **اثبات اینکه $p \in P$ نقطهٔ حدیِ $E$ است به‌جای $P$:** هر نقطهٔ چگالش $E$ بی‌درنگ نقطهٔ حدی $E$ است، اما برای اثبات *کامل* بودن $P$ باید نشان دهید هر $p \in P$ نقطهٔ حدیِ **خودِ $P$** است. این کار مستلزم ترکیب ناشمارا بودن $E \cap N_r(p)$ با شمارا بودن $E \cap P^c$ است.

3. **فراموش کردن حالتِ شمارا بودن $E$:** اگر $E$ شمارا بود، آنگاه $P = \emptyset$ (به‌طور تهی کامل) و $P^c \cap E = E$ همچنان حداکثر شمارا می‌ماند. ناشمارا بودن $E$ دقیقاً همان چیزی است که $P \ne \emptyset$ و ناشمارایی $E \cap P$ را تضمین می‌کند.
:::

:::remark[نگرش کلان و پیوندها]
این نتیجه «هستهٔ ناشمارای» هر زیرمجموعهٔ ناشمارای $E \subseteq \mathbb{R}^k$ را جدا می‌کند. پس از کنار گذاشتن حداکثر شمارا نقطه ($P^c \cap E$)، هر نقطهٔ باقی‌مانده از $E$ درون یک مجموعهٔ کاملِ ناتهی چون $P$ جای می‌گیرد.

از آنجا که هر مجموعهٔ کاملِ ناتهی در $\mathbb{R}^k$ هم‌توان با پیوستار است ([[theorem-uncountability-of-perfect-sets|قضیهٔ ۲.۴۳]])، این نتیجه به تجزیهٔ کانتور–بندیکسون در [[rudin-ch2-ex-28]] می‌انجامد و نشان می‌دهد هیچ زیرمجموعهٔ ناشمارایی در $\mathbb{R}^k$ به‌طور موضعی «همه‌جا تنک» نیست.
:::
