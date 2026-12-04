---
uid: MK-HN0YBS
kind: assertion
subtype: theorem
slug: nested-intervals-and-k-cells
status: canonical
schema_version: 2.0.0
lang: fa
translation_role: translation
translation_status: synced
source_lang: en
source_hash: "sha256:9783b25198e7"
translators:
  - process:ai-translator/2.0
title_fa: ۲.۳۸–۲.۳۹ — بازه‌های تودرتو و حجره‌های k-بعدی
title_en: 2.38–2.39 — Nested Intervals and Nested k-Cells (Theorems 2.38-2.39)
aliases:
  - قضیهٔ ۲.۳۸ رودین
  - قضیهٔ ۲.۳۹ رودین
  - قضیهٔ بازه‌های تودرتو
  - Rudin Theorem 2.38
  - Rudin Theorem 2.39
  - Nested Intervals Theorem
slogan_fa: اشتراک هر دنبالهٔ نزولی از بازه‌های بستهٔ ناتهی یا حجره‌های k-بعدی بسته در فضای اقلیدسی ناتهی است
slogan_en: The intersection of any nested sequence of nonempty closed intervals or k-cells in R^k is nonempty
msc_primary: '54D30'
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
  - rudin-pma-3e#Sec2.38-2.39:p38-39
  - bergman-rudin-notes#p31
authors:
  - human:arsalan-dalvand
created: '2026-12-03T23:03:31Z'
updated: '2026-12-03T23:03:31Z'
rel_requires:
  - closure-of-a-set-and-supremum-membership
  - real-field-existence-theorem
  - metric-spaces-and-standard-examples
tags:
  - بازه‌های_تودرتو
  - حجره_k_بعدی
  - تام_بودن
  - فشردگی
  - رودین
---

:::abstract[پیام محوری و شهود]
پیش از آنکه ثابت کنیم بازه‌های بسته یا **حجره‌های $k$-بعدی** (که در برخی متون «$k$-سلول» یا k-cell نیز نامیده می‌شوند) فشرده‌اند، به تضمینی مستقیم از تام بودن اعداد حقیقی نیاز داریم که نشان دهد جعبه‌های بستهٔ کوچک‌شونده نمی‌توانند در اشتراک خود تهی شوند. قضایای ۲.۳۸ و ۲.۳۹ رودین این خاصیت اشتراک ناتهی را مستقیماً از خاصیت کوچک‌ترین کران بالا در $\mathbb{R}$ ([[real-field-existence-theorem|قضیهٔ وجود میدان حقیقی]]) استنتاج می‌کنند و موتور برهان دو نیم کردن در [[theorem-k-cells-are-compact|قضیهٔ فشرده بودن هر حجرهٔ k-بعدی]] را فراهم می‌سازند.
:::

---

## ۱. بازه‌های تودرتو در یک بعد (قضیهٔ ۲.۳۸ رودین)

:::theorem[قضیهٔ بازه‌های تودرتو در فضای حقیقی]{#statement}
اگر :hyp[$\{I_n\}$ دنباله‌ای از بازه‌های بستهٔ $I_n = [a_n, b_n]$ در $\mathbb{R}^1$ باشد]{#H1} به‌طوری که :hyp[برای $n = 1, 2, 3, \dots$ داشته باشیم $I_n \supseteq I_{n+1}$]{#H2}، آنگاه :goal[$\bigcap_{n=1}^{\infty} I_n$ تهی نیست]{#G} (قضیهٔ ۲.۳۸ رودین، ص. ۳۸).
:::

:::remark[توضیح برگمن دربارهٔ بازه‌های تک‌نقطه‌ای]{foldable}
برگمن در یادداشت‌های *اصلاحات و اضافات* خود (ص. ۳۱) یادآور می‌شود که تعریف بازهٔ بستهٔ $[a, b]$ در تعریف ۲.۱۷ رودین باید شرط $a \le b$ را در بر گیرد (تا بازه‌های تک‌نقطه‌ای $[a, a]$ نیز مجاز باشند)، در حالی که قطعهٔ (segment) $(a, b)$ مستلزم $a < b$ است. مجاز دانستن $a \le b$ دقیقاً با نامساوی $a_n \le a_{m+n} \le b_{m+n} \le b_m$ در برهان زیر هم‌خوان است.
:::

:::::proof[برهان کامل قضیهٔ ۲.۳۸ رودین]{foldable}

::::step[گام ۱: گردآوری کران‌های چپ و نشان دادن کران‌داری آن‌ها از بالا]{uses="H1,H2"}
بنویسید $I_n = [a_n, b_n]$ ($H1$) و فرض کنید $E$ مجموعهٔ همهٔ نقاط انتهایی چپ $a_n$ ($n = 1, 2, 3, \dots$) باشد. چون $I_1 \supseteq I_2 \supseteq \cdots$ ($H2$)، هر $a_n$ به $I_1 = [a_1, b_1]$ تعلق دارد؛ پس $E$ ناتهی و از بالا به $b_1$ کران‌دار است.
::::

::::step[گام ۲: گرفتن کوچک‌ترین کران بالا و مقایسهٔ نقاط انتهایی]{uses="H1,H2" cites="real-field-existence-theorem"}
بنا بر خاصیت کوچک‌ترین کران بالا در $\mathbb{R}$ ([[real-field-existence-theorem|قضیهٔ وجود میدان حقیقی]])، قرار دهید $x = \sup E$. اگر $m$ و $n$ دو عدد صحیح مثبت دلخواه باشند، شرط تودرتو بودن ($H2$) نتیجه می‌دهد که $I_{m+n} \subseteq I_n$ و $I_{m+n} \subseteq I_m$؛ پس

$$
a_n \le a_{m+n} \le b_{m+n} \le b_m.
$$
::::

::::step[گام ۳: بررسی عضویت در هر بازه]{uses="H1,H2" proves="G"}
با ثابت گرفتن $m$، نامساوی $a_n \le b_m$ برای همهٔ $n$ها برقرار است؛ پس $b_m$ کران بالایی برای $E$ است. در نتیجه برای هر $m$ داریم $x = \sup E \le b_m$. چون آشکارا $a_m \le x$ (زیرا $a_m \in E$)، نتیجه می‌گیریم که برای $m = 1, 2, 3, \dots$ داریم $x \in I_m$ و ($G$) ثابت می‌شود. $\blacksquare$
::::

:::::

---

## ۲. حجره‌های $k$-بعدی تودرتو در فضای اقلیدسی (قضیهٔ ۲.۳۹ رودین)

از [[metric-spaces-and-standard-examples|فضاهای متری و مثال‌های استاندارد]] (تعریف ۲.۱۷ رودین) به یاد داریم که یک **حجرهٔ $k$-بعدی** در $\mathbb{R}^k$ حاصل‌ضرب دکارتی $k$ بازهٔ بستهٔ $[a_j, b_j]$ است.

:::theorem[قضیهٔ حجره‌های k-بعدی تودرتو در فضای اقلیدسی]{#thm-nested-k-cells}
فرض کنید $k$ عددی صحیح و مثبت باشد. اگر $\{I_n\}$ دنباله‌ای از حجره‌های $k$-بعدی باشد به‌طوری که $I_n \supseteq I_{n+1}$ ($n = 1, 2, 3, \dots$)، آنگاه $\bigcap_{n=1}^{\infty} I_n$ تهی نیست (قضیهٔ ۲.۳۹ رودین، ص. ۳۹).
:::

:::proof[برهان کامل قضیهٔ ۲.۳۹ رودین]{foldable}
فرض کنید $I_n$ شامل همهٔ نقاط $\mathbf{x} = (x_1, \dots, x_k)$ باشد به‌طوری که

$$
a_{n,j} \le x_j \le b_{n,j} \qquad (1 \le j \le k;\ n = 1, 2, 3, \dots),
$$

و قرار دهید $I_{n,j} = [a_{n,j}, b_{n,j}]$. برای هر $j$، دنبالهٔ $\{I_{n,j}\}$ در فرض‌های قضیهٔ ۲.۳۸ صدق می‌کند. پس اعداد حقیقی $x_j^*$ ($1 \le j \le k$) وجود دارند به‌طوری که

$$
a_{n,j} \le x_j^* \le b_{n,j} \qquad (1 \le j \le k;\ n = 1, 2, 3, \dots).
$$

با قرار دادن $\mathbf{x}^* = (x_1^*, \dots, x_k^*)$ می‌بینیم که برای $n = 1, 2, 3, \dots$ داریم $\mathbf{x}^* \in I_n$. حکم قضیه ثابت می‌شود. $\blacksquare$
:::

---

## ۳. چرا بسته بودن و کران‌داری ضروری‌اند

* **شکست در نبود بسته بودن:** قطعات باز $J_n = (0, 1/n)$ در $J_n \supseteq J_{n+1}$ و $J_n \neq \emptyset$ صدق می‌کنند، با این حال $\bigcap_{n=1}^{\infty} (0, 1/n) = \emptyset$.
* **شکست در نبود کران‌داری:** نیم‌خط‌های بستهٔ $F_n = [n, \infty)$ در $F_n \supseteq F_{n+1}$ صدق می‌کنند و بسته و ناتهی هستند، با این حال $\bigcap_{n=1}^{\infty} [n, \infty) = \emptyset$.
* **پیوند با فشردگی عمومی:** پس از آنکه [[theorem-k-cells-are-compact|قضیهٔ فشرده بودن هر حجرهٔ k-بعدی]] نشان داد هر حجرهٔ $k$-بعدی فشرده است، قضیهٔ ۲.۳۹ حالت خاصی از [[cantor-intersection-theorem-compact|قضیهٔ اشتراک کانتور برای مجموعه‌های فشرده]] (نتیجهٔ قضیهٔ ۲.۳۶ رودین) خواهد بود. اما در اینجا برای پرهیز از دور منطقی، قضایای ۲.۳۸ و ۲.۳۹ را *نخست* ثابت می‌کنیم.
