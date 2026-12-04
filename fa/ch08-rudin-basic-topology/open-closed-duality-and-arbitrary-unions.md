---
uid: MK-MH6994
kind: assertion
subtype: theorem
slug: open-closed-duality-and-arbitrary-unions
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:95c7b175a3e7"
translators:
  - "process:ai-translator/2.0"
title_fa: ۲.۲۲–۲.۲۵ — دوگانی باز و بسته و پایداری تحت اجتماع و اشتراک
title_en: 2.22–2.25 — Open-Closed Duality and Arbitrary Unions / Finite Intersections
aliases:
  - دوگانی مجموعه‌های باز و بسته
  - اجتماع و اشتراک مجموعه‌های باز و بسته
slogan_fa: مجموعه باز است اگر و تنها اگر متمم آن بسته باشد؛ اجتماع دلخواه بازها و اشتراک متناهی بازها باز است
slogan_en: A set is open iff its complement is closed; arbitrary unions and finite intersections of open sets are open
msc_primary: '54E35'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: analyze
bloom_knowledge: conceptual
dok: 3
verification_tier: L0_schema
sources:
  - rudin-pma-3e#Sec2.22-2.25:p33-35
authors:
  - human:arsalan-dalvand
created: '2026-12-03T23:03:30Z'
updated: '2026-12-03T23:03:30Z'
rel_requires:
  - neighborhoods-open-and-infinite-limit-points
tags:
  - قوانین_دمورگان
  - مجموعه_باز
  - مجموعه_بسته
  - اصول_توپولوژی
  - رودین
---

:::abstract[پیام محوری و شهود]
مجموعه‌های باز و مجموعه‌های بسته تحت عمل متمم‌گیری دقیقاً تصویر آینه‌ای یکدیگرند. این دوگانی در کنار قانون دمورگان برای خانواده‌های اندیس‌دار دلخواه، قواعد بنیادی پایداری در توپولوژی را به دست می‌دهد: مجموعه‌های باز تحت اجتماع دلخواه و اشتراک متناهی باز می‌مانند، و مجموعه‌های بسته تحت اشتراک دلخواه و اجتماع متناهی بسته می‌مانند.
:::

---

## ۱. قانون دمورگان و دوگانی باز و بسته (رودین ۲.۲۲–۲.۲۳)

:::theorem[قانون دمورگان برای خانواده‌های اندیس‌دار]{#de-morgan}
(قضیهٔ ۲.۲۲ رودین، صص ۳۳–۳۴.) فرض کنید :hyp[$\{E_\alpha\}$ گردایه‌ای (متناهی یا نامتناهی) از مجموعه‌های $E_\alpha$ در فضای $X$ باشد]{#H1}. آنگاه :goal[متمم اجتماع برابر با اشتراک متمم‌ها است]{#G1}:
$$
\left(\bigcup_\alpha E_\alpha\right)^c = \bigcap_\alpha (E_\alpha^c).
$$
:::

:::proof[برهان قضیهٔ ۲.۲۲ رودین]{foldable}
فرض کنید $A$ و $B$ به‌ترتیب طرف چپ و طرف راست تساوی باشند. اگر $x \in A$، آنگاه $x \notin \bigcup_\alpha E_\alpha$، پس برای هیچ $\alpha$ نداریم $x \in E_\alpha$، در نتیجه برای هر $\alpha$ داریم $x \in E_\alpha^c$ و بنابراین $x \in \bigcap_\alpha E_\alpha^c$. پس $A \subseteq B$.

برعکس، اگر $x \in B$، آنگاه برای هر $\alpha$ داریم $x \in E_\alpha^c$، پس برای هیچ $\alpha$ نداریم $x \in E_\alpha$، در نتیجه $x \notin \bigcup_\alpha E_\alpha$ و بنابراین $x \in \left(\bigcup_\alpha E_\alpha\right)^c$. پس $B \subseteq A$. در نتیجه $A = B$.
:::

:::theorem[دوگانی متمم باز و بسته]{#statement}
(قضیهٔ ۲.۲۳ رودین و نتیجهٔ آن، ص ۳۴.) در هر فضای متری $X$، :goal[مجموعهٔ $E$ باز است اگر و تنها اگر متمم آن $E^c$ بسته باشد]{#G2}. به بیان هم‌ارز، مجموعهٔ $F$ بسته است اگر و تنها اگر متمم آن $F^c$ باز باشد.
:::

:::proof[برهان قضیهٔ ۲.۲۳ رودین]{foldable}
نخست فرض کنید $E^c$ بسته باشد. نقطهٔ $x \in E$ را دلخواه برگزینید. آنگاه $x \notin E^c$ و $x$ نقطهٔ حدی $E^c$ نیست. پس همسایگی‌ای مانند $N$ از $x$ وجود دارد به طوری که $E^c \cap N$ تهی است؛ یعنی $N \subseteq E$. بنابراین $x$ نقطهٔ درونی $E$ است و $E$ باز است.

اکنون فرض کنید $E$ باز باشد و $x$ نقطهٔ حدی $E^c$ باشد. آنگاه هر همسایگی $x$ نقطه‌ای از $E^c$ را در بر می‌گیرد، پس $x$ نقطهٔ درونی $E$ نیست. چون $E$ باز است، نتیجه می‌شود $x \in E^c$. بنابراین $E^c$ بسته است.

نتیجه نیز بی‌درنگ از تساوی $(F^c)^c = F$ به دست می‌آید.
:::

---

## ۲. پایداری تحت اجتماع و اشتراک (رودین ۲.۲۴–۲.۲۵)

:::theorem[اجتماع و اشتراک مجموعه‌های باز و بسته]{#theorem-2-24}
(قضیهٔ ۲.۲۴ رودین، ص ۳۴.) در هر فضای متری $X$:

* **(الف)** برای هر گردایهٔ $\{G_\alpha\}$ از مجموعه‌های باز، $\bigcup_\alpha G_\alpha$ باز است.
* **(ب)** برای هر گردایهٔ $\{F_\alpha\}$ از مجموعه‌های بسته، $\bigcap_\alpha F_\alpha$ بسته است.
* **(پ)** برای هر گردایهٔ متناهی $G_1, \dots, G_n$ از مجموعه‌های باز، $\bigcap_{i=1}^n G_i$ باز است.
* **(ت)** برای هر گردایهٔ متناهی $F_1, \dots, F_n$ از مجموعه‌های بسته، $\bigcup_{i=1}^n F_i$ بسته است.
:::

:::proof[برهان قضیهٔ ۲.۲۴ رودین]{foldable}
قرار دهید $G = \bigcup_\alpha G_\alpha$. اگر $x \in G$، آنگاه برای اندیسی مانند $\alpha$ داریم $x \in G_\alpha$. چون $x$ نقطهٔ درونی $G_\alpha$ است، نقطهٔ درونی $G$ نیز هست؛ پس $G$ باز است و (الف) ثابت می‌شود.

بنا بر قضیهٔ ۲.۲۲،
$$
\left(\bigcap_\alpha F_\alpha\right)^c = \bigcup_\alpha (F_\alpha^c),
$$
و هر $F_\alpha^c$ بنا بر قضیهٔ ۲.۲۳ باز است. پس بنا بر (الف) مجموعهٔ $\left(\bigcap_\alpha F_\alpha\right)^c$ باز و در نتیجه $\bigcap_\alpha F_\alpha$ بسته است. این (ب) را ثابت می‌کند.

اکنون قرار دهید $H = \bigcap_{i=1}^n G_i$. برای هر $x \in H$، همسایگی‌هایی مانند $N_i$ از $x$ به شعاع‌های $r_i$ وجود دارند به طوری که $N_i \subseteq G_i$ ($i = 1, \dots, n$). قرار دهید
$$
r = \min(r_1, \dots, r_n),
$$
و $N$ را همسایگی $x$ به شعاع $r$ بگیرید. آنگاه برای هر $i = 1, \dots, n$ داریم $N \subseteq G_i$، پس $N \subseteq H$ و $H$ باز است. این (پ) را ثابت می‌کند.

با متمم‌گیری، بند (ت) از (پ) به دست می‌آید:
$$
\left(\bigcup_{i=1}^n F_i\right)^c = \bigcap_{i=1}^n (F_i^c).
$$
:::

### چرا متناهی بودن ضروری است (رودین ۲.۲۵)

در بندهای (پ) و (ت)، شرط متناهی بودن را نمی‌توان حذف کرد. در $\mathbb{R}^1$ قرار دهید $G_n = \left(-\frac{1}{n}, \frac{1}{n}\right)$ ($n = 1, 2, 3, \dots$). هر $G_n$ باز است، اما
$$
G = \bigcap_{n=1}^\infty G_n = \{0\},
$$
که تک‌نقطه‌ای است و بنابراین در $\mathbb{R}^1$ باز نیست. با متمم‌گیری می‌بینیم اجتماع شمارای $\bigcup_{n=1}^\infty G_n^c = \mathbb{R} \setminus \{0\}$ از مجموعه‌های بسته، بسته نیست.

:::remark[پلی به توپولوژی عمومی]{foldable}
*یادداشت تکمیلی (برگمن، یادداشت‌های ص ۳۶):* بندهای (الف) و (پ) از قضیهٔ ۲.۲۴، در کنار باز بودن $\emptyset$ و $X$، دقیقاً همان اصول موضوعی هستند که **فضای توپولوژیک** (topological space) مجرد $(X, \mathcal{T})$ را بی‌نیاز از متریک تعریف می‌کنند.
:::
