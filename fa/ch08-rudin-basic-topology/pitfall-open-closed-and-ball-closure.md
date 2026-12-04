---
uid: MK-R9Y32V
kind: pitfall
subtype: misconception
slug: pitfall-open-closed-and-ball-closure
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:f17e824642c2"
translators:
  - "process:ai-translator/2.0"
title_fa: ۲.۲۱–۲.۳۰ — دام باز و بسته نبودن دوگانه و بستار گوی باز
title_en: 2.21–2.30 — Pitfall Open-Closed Dichotomy and Closure of Open Balls
aliases:
  - دام باز و بسته
  - بستار گوی باز در برابر گوی بسته
slogan_fa: مجموعه‌ها مانند در نیستند که یا باز باشند یا بسته؛ و بستار گوی باز لزوماً با گوی بسته برابر نیست
slogan_en: Sets can be both or neither open and closed, and the closure of an open ball need not equal the closed ball
msc_primary: '54E35'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: evaluate
bloom_knowledge: metacognitive
dok: 3
sources:
  - rudin-pma-3e#Sec2.21-2.30:p33-36
authors:
  - human:arsalan-dalvand
created: '2026-12-03T23:03:30Z'
updated: '2026-12-03T23:03:30Z'
rel_requires:
  - closure-of-a-set-and-supremum-membership
  - relative-openness-in-subspaces
tags:
  - دام
  - مجموعه_باز
  - مجموعه_بسته
  - متریک_گسسته
  - بستار_گوی
---

:::pitfall[سه دام کلاسیک در توپولوژی متری]{#pitfall}
* **شهود نادرست ۱ (مجموعه‌ها مانند در هستند):** این پندار که هر زیرمجموعهٔ $E \subseteq X$ یا باز است یا بسته، و هرگز نه هر دو و نه هیچ‌کدام نیست.
* **شهود نادرست ۲ (بستار گوی باز):** این پندار که بستار $\overline{N_r(p)}$ یک گوی باز $\{q \in X : d(p, q) < r\}$ همواره با گوی بستهٔ $\{q \in X : d(p, q) \le r\}$ برابر است.
* **شهود نادرست ۳ (باز بودن مطلق):** اعلام «باز نبودن» یک مجموعه بی‌آنکه بررسی کنیم فضای کل $Y$ کدام است.
* **ریشهٔ خطا:** عادت‌های اقلیدسی در $\mathbb{R}^k$ پنهان می‌کنند که تعریف‌های متری در فضاهای متری عمومی و زیرفضاها تا چه اندازه متفاوت رفتار می‌کنند.
:::

---

## ۱. مثال‌های نقض فوری (رودین ۲.۲۱ و مثال‌های تکمیلی اولمستد و پیو)

### دام ۱: مجموعه‌های هم باز و هم بسته و مجموعه‌هایی که هیچ‌کدام نیستند

* **هم باز و هم بسته (clopen):** در *هر* فضای متری $X$، هر دو مجموعهٔ $\emptyset$ و $X$ هم باز و هم بسته‌اند (بنگرید به رودین ۲.۲۱(ج) برای $\mathbb{R}^2$). در فضای متری گسسته، *هر* زیرمجموعه‌ای هم باز و هم بسته است!
* **نه باز و نه بسته:** در $\mathbb{R}$، بازهٔ نیم‌باز $[0, 1)$، اعداد گویا $\mathbb{Q}$ و مجموعهٔ $\{1/n : n \in \mathbb{N}\}$ (رودین ۲.۲۱(ث)) نه بازند و نه بسته.

### دام ۲: بستار گوی باز در برابر گوی بسته

*مثال نقض تکمیلی (فصل ۲ پیو / اولمستد):* همواره $\overline{N_r(p)} \subseteq \{q \in X : d(p, q) \le r\}$ برقرار است زیرا گوی بسته، بسته است. با این حال، تساوی می‌تواند به‌کلی شکست بخورد.

فرض کنید $X$ مجموعه‌ای با دست‌کم دو نقطه و مجهز به **متریک گسسته** (discrete metric) باشد ($d(p, q) = 1$ برای $p \neq q$ و $0$ برای $p = q$). نقطهٔ $p \in X$ و شعاع $r = 1$ را ثابت بگیرید:
$$
N_1(p) = \{q \in X : d(p, q) < 1\} = \{p\}.
$$
از آنجا که هر مجموعهٔ متناهی بسته است ([[neighborhoods-open-and-infinite-limit-points|باز بودن همسایگی و بی‌نهایت نقطه در اطراف نقطهٔ حدی]])، داریم $\overline{N_1(p)} = \{p\}$. اما گوی بسته به شعاع $1$ برابر است با:
$$
\{q \in X : d(p, q) \le 1\} = X \neq \{p\}.
$$

### دام ۳: باز بودن نسبی در زیرفضاها

در $X = \mathbb{R}$، بازهٔ نیم‌باز $[0, 1)$ باز نیست زیرا $0$ نقطهٔ درونی آن در $\mathbb{R}$ نیست. اما درون زیرفضای $Y = [0, 2]$ داریم:
$$
[0, 1) = [0, 2] \cap (-1, 1),
$$
پس بنا بر [[relative-openness-in-subspaces|باز بودن نسبی در زیرفضای متری]] (رودین ۲.۳۰)، مجموعهٔ $[0, 1)$ نسبتاً باز در $[0, 2]$ **هست**.

---

## ۲. فهرست وارسی پیشگیری از خطا

1. هرگز از «$E$ باز نیست» نتیجه نگیرید «$E$ بسته است»؛ شرط $E' \subseteq E$ یا باز بودن $E^c$ را مستقیماً بررسی کنید ([[open-closed-duality-and-arbitrary-unions|دوگانی باز و بسته و پایداری تحت اجتماع و اشتراک]]).
2. هرگز $\overline{N_r(p)}$ را با $\{q : d(p, q) \le r\}$ جایگزین نکنید، مگر در فضایی (مانند $\mathbb{R}^k$ با متریک اقلیدسی) که شمول عکس ثابت شده باشد.
3. پیش از آنکه زیرمجموعه‌ای را باز، بسته یا دارای نقطهٔ تنها بنامید، همواره فضای کل $Y$ را مشخص کنید.

:::quick-check[آیا بستار گوی باز واحد همواره با گوی بستهٔ واحد برابر است؟]{answer="false"}
نادرست: در هر فضای متری گسسته با دست‌کم دو نقطه، $\overline{N_1(p)} = \{p\}$ است در حالی که $\{q \in X : d(p, q) \le 1\} = X$.
:::
