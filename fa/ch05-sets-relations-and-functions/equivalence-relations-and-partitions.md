---
uid: MK-BE29DQ
kind: assertion
subtype: theorem
slug: equivalence-relations-and-partitions
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:acf2af45a82f"
translators:
- "process:ai-translator/2.0"
title_fa: روابط هم‌ارزی و افرازها
title_en: Equivalence Relations and Partitions
aliases: []
slogan_fa: تناظر یک‌به‌یک میان روابط هم‌ارزی و افرازهای یک مجموعه
slogan_en: One-to-one correspondence between equivalence relations and partitions
msc_primary: '03E02'
tracks:
- pure_university
- cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: analyze
bloom_knowledge: conceptual
dok: 3
verification_tier: L0_schema
sources:
- halmos-nst#Sec7
authors:
- human:arsalan-dalvand
created: '2026-12-03T21:28:44Z'
updated: '2026-12-03T21:28:44Z'
rel_depends_sig:
- relations-domain-and-range
rel_requires:
- relations-domain-and-range
tags:
- set-theory
- equivalence-relations
- partitions
- quotient-set
- theorem
- رابطه_هم‌ارزی
- افراز
---

:::abstract[پیام محوری و شهود]
یک **رابطهٔ هم‌ارزی** (equivalence relation) در مجموعهٔ $X$ اعضایی را که تحت یک قاعدهٔ بازتابی، متقارن و متعدی رفتار یکسانی دارند در یک دسته گرد می‌آورد (بنگرید به [[relations-domain-and-range|روابط، دامنه و برد]]). هالموس (بخش ۷) اثبات می‌کند که روابط هم‌ارزی در $X$ و **افرازها** (partitions)ی $X$ دو روی یک ساختار واحدند: تشکیل رده‌های هم‌ارزی و تشکیل رابطهٔ القاشده از یک افراز دقیقاً وارون یکدیگرند.
:::

---

## ۱. رده‌های هم‌ارزی، مجموعهٔ خارج‌قسمتی و افرازها

فرض کنید $R$ یک رابطهٔ هم‌ارزی در مجموعهٔ $X$ باشد (هالموس، بخش ۷). برای هر $x \in X$، **ردهٔ هم‌ارزی** (equivalence class) $x$ نسبت به $R$ که با $x/R$ نشان داده می‌شود، مجموعهٔ همهٔ $y \in X$ است که در $xRy$ صدق می‌کنند. مجموعهٔ همهٔ رده‌های هم‌ارزی را با $X/R$ نشان می‌دهیم (و آن را «$X$ به پیمانهٔ $R$» یا مجموعهٔ خارج‌قسمتی می‌خوانیم).

یک **افراز** از $X$ گردایهٔ مجزایی مانند $\mathcal{C}$ از زیرمجموعه‌های ناتهی $X$ است که اجتماع آن‌ها برابر با $X$ باشد. با داشتن افراز $\mathcal{C}$ از $X$، هالموس *رابطهٔ القاشده* (induced relation) $X/\mathcal{C}$ در $X$ را چنین تعریف می‌کند: $x\,(X/\mathcal{C})\,y$ برقرار است دقیقاً زمانی که $x$ و $y$ به یک مجموعهٔ مشترک در $\mathcal{C}$ تعلق داشته باشند.

---

## ۲. بیان صوری

:::theorem[روابط هم‌ارزی و افرازها (هالموس، بخش ۷)]{#statement}
فرض کنید :hyp[$X$ مجموعه‌ای باشد]{#H1}.

1. اگر :hyp[$R$ یک رابطهٔ هم‌ارزی در $X$ باشد]{#H2}، آنگاه :goal[مجموعهٔ رده‌های هم‌ارزی $X/R$ افرازی از $X$ است که رابطهٔ القاشده از آن همان $R$ است]{#G1}:

$$
X/(X/R) = R.
$$

2. اگر :hyp[$\mathcal{C}$ افرازی از $X$ باشد]{#H3}، آنگاه :goal[رابطهٔ القاشدهٔ $X/\mathcal{C}$ یک رابطهٔ هم‌ارزی در $X$ است که مجموعهٔ رده‌های هم‌ارزی آن همان $\mathcal{C}$ است]{#G2}:

$$
X/(X/\mathcal{C}) = \mathcal{C}.
$$
:::

---

## ۳. نمونه‌های حدی و نکته‌های مرزی

* **برابری در $X$:** هر ردهٔ هم‌ارزی یک تک‌عضوی $\{x\}$ است؛ پس $X/R = \{\{x\} : x \in X\}$ ظریف‌ترین افراز $X$ است (هالموس، بخش ۷).
* **رابطهٔ جهانی $X \times X$:** برای مجموعهٔ ناتهی $X$، کل مجموعهٔ $X$ یگانه ردهٔ هم‌ارزی است و درشت‌ترین افراز یعنی $\{X\}$ را به‌دست می‌دهد.
* **چرا بلوک‌های افراز باید ناتهی باشند:** به حکم بازتابی بودن، هر ردهٔ هم‌ارزی $x/R$ شامل $x$ و در نتیجه ناتهی است؛ حذف شرط ناتهی بودن از تعریف افراز اجازهٔ $\emptyset \in \mathcal{C}$ را می‌دهد و تناظر یک‌به‌یک دقیق $X/(X/\mathcal{C}) = \mathcal{C}$ را بر هم می‌زند.

---

## ۴. برهان صوری

:::proof[طرح برهان و بررسی جزئیات (هالموس، بخش ۷)]{foldable}
**بخش ۱ (از $R$ به $X/R$):** فرض کنید $R$ یک رابطهٔ هم‌ارزی در $X$ باشد. بنا بر بازتابی بودن، هر $x \in X$ عضو $x/R$ است؛ پس هر ردهٔ هم‌ارزی ناتهی است و اجتماع همهٔ رده‌های هم‌ارزی برابر با $X$ است.

فرض کنید $z \in (x/R) \cap (y/R)$. آنگاه $xRz$ و $yRz$؛ بنا بر تقارن داریم $zRy$ و بنا بر تعدی $xRy$. در نتیجه هر $w \in x/R$ در $yRx$ و $xRw$ صدق می‌کند که $yRw$ را نتیجه می‌دهد (پس $x/R \subseteq y/R$) و به‌طور متقارن $y/R \subseteq x/R$.

بدین ترتیب هر دو ردهٔ هم‌ارزی که عضو مشترک داشته باشند یکسان‌اند، پس رده‌های متمایز مجزا هستند و بنابراین $X/R$ افرازی از $X$ است. بنا بر تعریف، $x$ و $y$ در یک ردهٔ مشترک از $X/R$ قرار می‌گیرند اگر و تنها اگر $xRy$؛ پس $X/R$ همان رابطهٔ $R$ را القا می‌کند.

**بخش ۲ (از $\mathcal{C}$ به $X/\mathcal{C}$):** فرض کنید $\mathcal{C}$ افرازی از $X$ باشد و رابطهٔ $X/\mathcal{C}$ را در نظر بگیرید. چون $\bigcup \mathcal{C} = X$، هر $x \in X$ به یکی از مجموعه‌های $\mathcal{C}$ تعلق دارد؛ پس $x$ و $x$ در یک مجموعهٔ مشترک قرار دارند (بازتابی بودن). تقارن نیز بی‌درنگ برقرار است.

اگر $x$ و $y$ در یک مجموعه از $\mathcal{C}$ مشترک باشند و $y$ و $z$ نیز در یک مجموعه از $\mathcal{C}$ مشترک باشند، مجزا بودن $\mathcal{C}$ ایجاب می‌کند آن دو مجموعه یکسان باشند، پس $x$ و $z$ نیز در یک مجموعه قرار دارند (متعدی بودن). سرانجام، ردهٔ هم‌ارزی هر $x \in X$ تحت $X/\mathcal{C}$ دقیقاً همان مجموعه‌ای از $\mathcal{C}$ است که $x$ به آن تعلق دارد، پس $X/(X/\mathcal{C}) = \mathcal{C}$. $\blacksquare$
:::
