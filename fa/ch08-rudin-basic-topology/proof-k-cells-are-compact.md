---
uid: MK-DW8ACK
kind: proof
subtype: rigorous
slug: proof-k-cells-are-compact
status: canonical
schema_version: 2.0.0
lang: fa
translation_role: translation
translation_status: synced
source_lang: en
source_hash: "sha256:7ed03d16c50e"
translators:
  - process:ai-translator/2.0
title_fa: ۲.۴۰ — برهان فشرده بودن هر حجرهٔ k-بعدی با دو نیم کردن پی‌درپی
title_en: 2.40 — Proof That Every k-Cell Is Compact
aliases:
  - برهان قضیهٔ ۲.۴۰ رودین
  - Proof of Rudin Theorem 2.40
slogan_fa: برهان خلف با افراز پی‌درپی حجرهٔ k-بعدی به زیرحجره‌های تودرتو و تناقض با پوشش یک نقطهٔ مشترک
slogan_en: Proof by contradiction via repeated bisection into nested k-cells contradicting a single covering open set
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
  - contradiction
  - topological
is_constructive: false
sources:
  - rudin-pma-3e#Sec2.40:p39-40
authors:
  - human:arsalan-dalvand
created: '2026-12-03T23:03:31Z'
updated: '2026-12-03T23:03:31Z'
rel_proves:
  - theorem-k-cells-are-compact
rel_requires:
  - theorem-k-cells-are-compact
  - nested-intervals-and-k-cells
  - archimedean-property-and-density-of-q
tags:
  - حجره_k_بعدی
  - فشردگی
  - دو_نیم_کردن
  - برهان_خلف
  - رودین
---

:::abstract[نقشهٔ راه و انگیزهٔ برهان]
* **استراتژی اصلی:** برهان خلف همراه با دو نیم کردن پی‌درپی دوتایی به $2^k$ زیرحجرهٔ هم‌نهشت (قضیهٔ ۲.۴۰ رودین، صص. ۳۹–۴۰).
* **نقشهٔ سه‌گامه:** فرض کنید پوشش باز $\{G_\alpha\}$ از $I$ زیرپوشش متناهی ندارد $\leftarrow$ با دو نیم کردن پی‌درپی، دنبالهٔ تودرتویی از زیرحجره‌های $I \supseteq I_1 \supseteq I_2 \supseteq \cdots$ بسازید که هیچ‌یک زیرپوشش متناهی ندارند و قطرشان حداکثر $2^{-n}\delta$ است $\leftarrow$ نقطهٔ مشترک $\mathbf{x}^* \in \bigcap I_n$ را در یک مجموعهٔ باز $G_\alpha$ به دام بیندازید تا برای $n$ بزرگ داشته باشیم $I_n \subseteq G_\alpha$.
* **انگیزه:** اگر جعبه‌ای را نتوان با تعداد متناهی مجموعه پوشاند، دست‌کم یکی از $2^k$ نیمهٔ آن نیز چنین است؛ تکرار این کار جعبهٔ ناپوشیدنی را تا یک نقطه کوچک می‌کند که همسایگی باز آن کل $I_n$ را در بر می‌گیرد.
:::

---

## ۱. برهان صوری تعاملی (قضیهٔ ۲.۴۰ رودین، صص. ۳۹–۴۰)

:::::proof[برهان دو نیم کردن برای فشرده بودن هر حجرهٔ k-بعدی]

::::step[گام ۱: کران‌دار کردن فاصله‌ها درون حجرهٔ k-بعدی]{uses="H1" cites="euclidean-space-inner-product-and-norm"}
فرض کنید $I$ همان **حجرهٔ $k$-بعدی** ($H1$) شامل همهٔ نقاط $\mathbf{x} = (x_1, \dots, x_k)$ با شرط $a_j \le x_j \le b_j$ ($1 \le j \le k$) باشد. قرار دهید

$$
\delta = \left\{ \sum_{j=1}^{k} (b_j - a_j)^2 \right\}^{1/2}.
$$

آنگاه بنا بر نُرم اقلیدسی ([[euclidean-space-inner-product-and-norm|ضرب داخلی و نُرم اقلیدسی]])، هرگاه $\mathbf{x} \in I$ و $\mathbf{y} \in I$ باشد، داریم $|\mathbf{x} - \mathbf{y}| \le \delta$.
::::

::::step[گام ۲: فرض خلف نبود زیرپوشش متناهی و نخستین دو نیم کردن]{uses="H1" cites="open-covers-and-compact-sets"}
به برهان خلف فرض می‌کنیم یک **پوشش باز** (open cover) مانند $\{G_\alpha\}$ برای $I$ ([[open-covers-and-compact-sets|پوشش‌های باز و مجموعه‌های فشرده]]) وجود دارد که هیچ زیرپوشش متناهی برای $I$ در بر ندارد.

برای $1 \le j \le k$ قرار دهید $c_j = (a_j + b_j)/2$. بازه‌های $[a_j, c_j]$ و $[c_j, b_j]$ تعداد $2^k$ حجرهٔ $k$-بعدی $Q_i$ تعیین می‌کنند که اجتماع آن‌ها برابر $I$ است. دست‌کم یکی از این مجموعه‌های $Q_i$ را، که آن را $I_1$ می‌نامیم، نمی‌توان با هیچ زیرخانوادهٔ متناهی از $\{G_\alpha\}$ پوشاند (وگرنه اجتماع آن $2^k$ زیرخانوادهٔ متناهی، کل $I$ را می‌پوشاند).
::::

::::step[گام ۳: ساخت دنبالهٔ تودرتویی از زیرحجره‌های ناپوشیدنی]{uses="H1"}
حجرهٔ $I_1$ را به همین شیوه افراز کنید و این فرایند را به استقرا ادامه دهید. دنباله‌ای مانند $\{I_n\}$ از حجره‌های $k$-بعدی با ویژگی‌های زیر به دست می‌آید:

1. $I \supseteq I_1 \supseteq I_2 \supseteq I_3 \supseteq \cdots$؛
2. مجموعهٔ $I_n$ با هیچ زیرخانوادهٔ متناهی از $\{G_\alpha\}$ پوشانده نمی‌شود؛
3. اگر $\mathbf{x} \in I_n$ و $\mathbf{y} \in I_n$، آنگاه $|\mathbf{x} - \mathbf{y}| \le 2^{-n}\delta$.

:::warrant[چرا هر افراز کران قطر را نصف می‌کند؟]
در هر مرحله، هر بازهٔ مختصاتی $[a_j, b_j]$ با زیربازه‌ای به طول $(b_j - a_j)/2$ جایگزین می‌شود. پس از $n$ مرحله طول هر یال برابر $2^{-n}(b_j - a_j)$ است؛ پس طول قطر برابر $\bigl\{\sum_{j=1}^{k} (2^{-n}(b_j - a_j))^2\bigr\}^{1/2} = 2^{-n}\delta$ خواهد بود.
:::
::::

::::step[گام ۴: یافتن یک نقطهٔ مشترک و یک همسایگی باز]{uses="H1" cites="nested-intervals-and-k-cells"}
بنا بر ویژگی (۱) و [[nested-intervals-and-k-cells|بازه‌های تودرتو و حجره‌های k-بعدی]] (قضیهٔ ۲.۳۹ رودین)، نقطه‌ای مانند $\mathbf{x}^*$ وجود دارد که در همهٔ $I_n$ها قرار دارد.

چون $\{G_\alpha\}$ مجموعهٔ $I$ را می‌پوشاند، اندیسی مانند $\alpha$ وجود دارد که $\mathbf{x}^* \in G_\alpha$. از آنجا که $G_\alpha$ باز است، عددی مانند $r > 0$ وجود دارد به‌طوری که $|\mathbf{y} - \mathbf{x}^*| < r$ نتیجه دهد $\mathbf{y} \in G_\alpha$.
::::

::::step[گام ۵: به دام انداختن یک زیرحجرهٔ کوچک درون یک مجموعهٔ باز و رسیدن به تناقض]{uses="H1" cites="archimedean-property-and-density-of-q" proves="G"}
عدد $n$ را چنان بزرگ انتخاب کنید که $2^{-n}\delta < r$. چنین $n$ای وجود دارد؛ زیرا در غیر این صورت برای همهٔ اعداد صحیح مثبت $n$ داشتیم $2^n \le \delta/r$، که از آنجا که $\mathbb{R}$ ارشمیدسی است ([[archimedean-property-and-density-of-q|خاصیت ارشمیدسی و چگالی اعداد گویا]]، با استفاده از $n < 2^n$) محال است.

برای این $n$، ویژگی (۳) نتیجه می‌دهد که هر $\mathbf{y} \in I_n$ در $|\mathbf{y} - \mathbf{x}^*| \le 2^{-n}\delta < r$ صدق می‌کند؛ پس $\mathbf{y} \in G_\alpha$. بنابراین $I_n \subseteq G_\alpha$، که با ویژگی (۲) در تناقض است؛ زیرا $\{G_\alpha\}$ مجموعهٔ $I_n$ را با یک تک‌مجموعه می‌پوشاند. این برهان ($G$) را کامل می‌کند. $\blacksquare$
::::

::::step[گزینهٔ گمراه‌کننده: ادعای اینکه همهٔ زیرحجره‌ها فاقد زیرپوشش متناهی‌اند]{distractor reason="تنها لازم است دست‌کم یکی از زیرحجره‌ها فاقد زیرپوشش متناهی باشد؛ زیرحجره‌های دیگر ممکن است از پیش با تعداد متناهی مجموعه پوشانده شده باشند."}
چون $I$ زیرپوشش متناهی ندارد، تک‌تک $2^k$ زیرحجرهٔ $Q_i$ آن نیز باید فاقد زیرپوشش متناهی باشند؛ بنابراین می‌توانیم به‌دلخواه $I_1 = Q_1$ را برگزینیم.
::::

:::::

---

* **ماهیت برهان:** برهان خلف غیرسازنده (از قضیهٔ حجره‌های $k$-بعدی تودرتو و انتخاب یک زیرحجرهٔ ناپوشیدنی در هر گام استفاده می‌کند، بی‌آنکه زیرپوشش متناهی صریحی ارائه دهد).
