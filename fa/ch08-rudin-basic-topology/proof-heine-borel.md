---
uid: MK-KCR5YZ
kind: proof
subtype: rigorous
slug: proof-heine-borel
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:e6e272743ec9"
translators:
  - "process:ai-translator/2.0"
title_fa: "۲.۴۱ — برهان قضیهٔ هاینه–بورل"
title_en: "2.41 — Proof of the Heine-Borel Theorem"
aliases:
  - "برهان قضیهٔ ۲.۴۱ رودین"
  - "Proof of Rudin Theorem 2.41"
slogan_fa: "اثبات چرخهٔ هم‌ارزی سه شرط در فضای اقلیدسی با تکیه بر فشردگی حجره‌های k-بعدی و زیرمجموعه‌های بسته"
slogan_en: "Proving the equivalence cycle (a) => (b) => (c) => (a) using k-cell compactness and closed subsets"
msc_primary: '54D30'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: analyze
bloom_knowledge: procedural
dok: 3
verification_tier: L0_schema
proof_methods:
  - direct
  - contradiction
  - topological
is_constructive: false
sources:
  - rudin-pma-3e#Sec2.41:p40
authors:
  - human:arsalan-dalvand
created: '2026-12-03T23:03:31Z'
updated: '2026-12-03T23:03:31Z'
rel_proves:
  - theorem-heine-borel
rel_requires:
  - theorem-heine-borel
  - theorem-k-cells-are-compact
  - closed-subsets-of-compact-sets
  - infinite-subsets-of-compact-sets
  - neighborhoods-open-and-infinite-limit-points
tags:
  - هاینه_بورل
  - فشردگی
  - چرخه_هم‌ارزی
  - رودین
---

:::abstract[نقشهٔ راه و انگیزهٔ برهان]
* **راهبرد اصلی:** چرخهٔ استنتاج سه‌گانهٔ $(a) \implies (b) \implies (c) \implies (a)$ (قضیهٔ ۲.۴۱ رودین، ص ۴۰).
* **نقشهٔ سه‌خطی:** مجموعهٔ بسته و کران‌دار $E \subseteq \mathbb{R}^k$ را در یک حجرهٔ $k$-بعدی فشرده محصور می‌کنیم تا $(a) \implies (b)$ به‌دست آید $\leftarrow$ با استناد به قضیهٔ ۲.۳۷ رودین $(b) \implies (c)$ را نتیجه می‌گیریم $\leftarrow$ پیامد $(c) \implies (a)$ را به عکس نقیض ثابت می‌کنیم و در صورت نبود کران‌داری یا بسته بودن، زیرمجموعه‌ای نامتناهی $S \subseteq E$ بدون نقطهٔ حدی در $E$ می‌سازیم.
* **انگیزه:** کران‌دار نبودن به نقطه‌ها اجازه می‌دهد به بی‌نهایت بگریزند ($|\mathbf{x}_n| > n$) و بسته نبودن اجازه می‌دهد نقطه‌ها به سوی نقطهٔ حدیِ غایبی $\mathbf{x}_0 \notin E$ همگرا شوند؛ هر دو حالت شرط $(c)$ را نقض می‌کنند.
:::

---

## ۱. برهان صوری تعاملی (قضیهٔ ۲.۴۱ رودین، ص ۴۰)

:::::proof[برهان چرخهٔ هم‌ارزی برای قضیهٔ هاینه–بورل]

::::step[گام ۱: اثبات اینکه بسته و کران‌دار بودن، فشردگی را نتیجه می‌دهد]{uses="H1" cites="theorem-k-cells-are-compact,closed-subsets-of-compact-sets"}
فرض کنید $E \subseteq \mathbb{R}^k$ ($H1$) در شرط $(a)$ صدق کند؛ یعنی $E$ بسته و کران‌دار باشد. چون $E$ کران‌دار است، عددی مانند $M > 0$ وجود دارد که برای هر $\mathbf{x} \in E$ داریم $|\mathbf{x}| \le M$؛ بنابراین $E \subseteq I$ که در آن $I = [-M, M]^k$ یک حجرهٔ $k$-بعدی است.

بنا بر [[theorem-k-cells-are-compact|قضیهٔ فشرده بودن هر حجرهٔ k-بعدی]] (قضیهٔ ۲.۴۰ رودین)، $I$ فشرده است. چون $E$ زیرمجموعه‌ای بسته از مجموعهٔ فشردهٔ $I$ است، [[closed-subsets-of-compact-sets|فشرده بودن زیرمجموعه‌های بسته از مجموعهٔ فشرده]] (قضیهٔ ۲.۳۵ رودین) نشان می‌دهد که $E$ فشرده است. پس $(a) \implies (b)$.
::::

::::step[گام ۲: اثبات اینکه فشردگی، وجود نقطهٔ حدی را نتیجه می‌دهد]{uses="H1" cites="infinite-subsets-of-compact-sets"}
فرض کنید $E \subseteq \mathbb{R}^k$ ($H1$) در شرط $(b)$ صدق کند؛ یعنی $E$ فشرده باشد. بنا بر [[infinite-subsets-of-compact-sets|وجود نقطهٔ حدی برای زیرمجموعه‌های نامتناهی در مجموعهٔ فشرده]] (قضیهٔ ۲.۳۷ رودین)، هر زیرمجموعهٔ نامتناهی از $E$ در $E$ دارای نقطهٔ حدی است. پس $(b) \implies (c)$.
::::

::::step[گام ۳: اثبات اینکه شرط c کران‌دار بودن را نتیجه می‌دهد]{uses="H1"}
به عکس نقیض استدلال می‌کنیم: فرض کنید $E \subseteq \mathbb{R}^k$ ($H1$) کران‌دار نباشد. در این صورت برای هر عدد صحیح مثبت $n$، نقطه‌ای مانند $\mathbf{x}_n \in E$ وجود دارد که در نامساوی زیر صدق می‌کند:

$$
|\mathbf{x}_n| > n \qquad (n = 1, 2, 3, \dots).
$$

مجموعهٔ $S$ متشکل از این نقطه‌های $\mathbf{x}_n$ نامتناهی است و هیچ نقطهٔ حدی در $\mathbb{R}^k$ ندارد؛ زیرا هر گوی $N_1(\mathbf{y})$ تنها نقطه‌هایی با $|\mathbf{x}| < |\mathbf{y}| + 1$ و در نتیجه حداکثر متناهی عضو از $S$ را در بر می‌گیرد. پس $S$ در $E$ نیز نقطهٔ حدی ندارد و شرط $(c)$ کران‌دار بودن $E$ را نتیجه می‌دهد.
::::

::::step[گام ۴: اثبات اینکه شرط c بسته بودن را نتیجه می‌دهد و تکمیل چرخه]{uses="H1" cites="neighborhoods-open-and-infinite-limit-points" proves="G"}
فرض کنید $E \subseteq \mathbb{R}^k$ ($H1$) بسته نباشد. آنگاه نقطه‌ای مانند $\mathbf{x}_0 \in \mathbb{R}^k$ وجود دارد که نقطهٔ حدی $E$ است اما عضو $E$ نیست. برای هر $n = 1, 2, 3, \dots$، نقطه‌ای مانند $\mathbf{x}_n \in E$ هست که $|\mathbf{x}_n - \mathbf{x}_0| < 1/n$.

مجموعهٔ این نقطه‌های $\mathbf{x}_n$ را $S$ می‌نامیم. مجموعهٔ $S$ نامتناهی است (وگرنه $|\mathbf{x}_n - \mathbf{x}_0|$ برای بی‌نهایت $n$ مقداری ثابت و مثبت می‌داشت) و $\mathbf{x}_0$ نقطهٔ حدی $S$ است. افزون بر این، $S$ هیچ نقطهٔ حدی دیگری در $\mathbb{R}^k$ ندارد؛ زیرا برای هر $\mathbf{y} \in \mathbb{R}^k$ با $\mathbf{y} \neq \mathbf{x}_0$ داریم:

$$
\begin{aligned}
|\mathbf{x}_n - \mathbf{y}| &\ge |\mathbf{x}_0 - \mathbf{y}| - |\mathbf{x}_n - \mathbf{x}_0| \\
&\ge |\mathbf{x}_0 - \mathbf{y}| - \frac{1}{n} \ge \frac{1}{2}|\mathbf{x}_0 - \mathbf{y}|
\end{aligned}
$$

برای همهٔ $n$ها به‌جز حداکثر متناهی از آن‌ها. بنا بر [[neighborhoods-open-and-infinite-limit-points|قضیهٔ ۲.۲۰ رودین]]، $\mathbf{y}$ نقطهٔ حدی $S$ نیست. چون $\mathbf{x}_0 \notin E$، مجموعهٔ $S$ هیچ نقطهٔ حدی در $E$ ندارد. پس $(c)$ بسته بودن $E$ را ایجاب می‌کند، چرخهٔ $(c) \implies (a)$ کامل می‌شود و هدف ($G$) اثبات می‌گردد. $\blacksquare$

:::warrant[چرا مجموعهٔ S در گام ۴ لزوماً نامتناهی است؟]
چون $\mathbf{x}_0 \notin E$ است، هر $\mathbf{x}_n \in E$ در نامساوی $|\mathbf{x}_n - \mathbf{x}_0| > 0$ صدق می‌کند. اگر $S$ متناهی بود، مقدار $r = \min_{\mathbf{x} \in S} |\mathbf{x} - \mathbf{x}_0|$ اکیداً مثبت می‌شد و برای $1/n < r$ برقراری $|\mathbf{x}_n - \mathbf{x}_0| < 1/n$ ناممکن بود.
:::
::::

::::step[گزینهٔ گمراه‌کننده: ادعای فشردگی هر مجموعهٔ بسته و کران‌دار در هر فضای متری]{distractor reason="گام ۱ از این ویژگی بهره می‌برد که هر زیرمجموعهٔ کران‌دار از فضای اقلیدسی درون یک حجرهٔ k-بعدی فشرده قرار می‌گیرد؛ فضاهای متری عمومی فاقد حجرهٔ k-بعدی فشرده هستند."}
از آنجا که هر زیرمجموعهٔ بسته از یک فضای متری کران‌دار فشرده است، گام ۱ عیناً در هر فضای متری دلخواه $(X, d)$ بدون نیاز به $\mathbb{R}^k$ برقرار می‌ماند.
::::

:::::

---

* **ماهیت برهان:** چرخهٔ هم‌ارزی ناسازنده که انتقال مستقیم فشردگی ($(a) \implies (b) \implies (c)$) را با ساخت دنباله‌ای به عکس نقیض ($(c) \implies (a)$) ترکیب می‌کند.
