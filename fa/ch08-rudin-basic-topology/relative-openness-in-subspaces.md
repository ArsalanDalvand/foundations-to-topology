---
uid: MK-8FN889
kind: assertion
subtype: theorem
slug: relative-openness-in-subspaces
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:a8bda6d7f3c0"
translators:
  - "process:ai-translator/2.0"
title_fa: ۲.۲۹–۲.۳۰ — باز بودن نسبی در زیرفضای متری
title_en: 2.29–2.30 — Relative Openness in Metric Subspaces
aliases:
  - نسبتاً باز در زیرفضا
  - توپولوژی زیرفضا
slogan_fa: زیرمجموعه در زیرفضا نسبتاً باز است اگر و تنها اگر اشتراک زیرفضا با یک مجموعهٔ باز در فضای کل باشد
slogan_en: A subset is open relative to a subspace Y iff it equals Y intersected with an open set of X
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
  - rudin-pma-3e#Sec2.29-2.30:p35-36
authors:
  - human:arsalan-dalvand
created: '2026-12-03T23:03:30Z'
updated: '2026-12-03T23:03:30Z'
rel_requires:
  - open-closed-duality-and-arbitrary-unions
tags:
  - توپولوژی_زیرفضا
  - نسبتاً_باز
  - مجموعه_باز
  - رودین
---

:::abstract[پیام محوری و شهود]
از آنجا که هر زیرمجموعهٔ $Y$ از فضای متری $X$ با فاصلهٔ تحدیدشده خود یک فضای متری است، مجموعهٔ $E \subseteq Y$ می‌تواند درون $Y$ باز باشد بی‌آنکه در $X$ باز باشد؛ برای نمونه قطعهٔ $(a, b)$ در $\mathbb{R}^1$ باز است اما در $\mathbb{R}^2$ نه. قضیهٔ ۲.۳۰ رودین دستوری هندسی و دقیق می‌دهد: زیرمجموعه‌های نسبتاً باز در $Y$ دقیقاً برش‌های $Y \cap G$ از مجموعه‌های باز $G$ در $X$ هستند.
:::

---

## ۱. باز بودن نسبی و مشخصه‌سازی زیرفضا (رودین ۲.۲۹–۲.۳۰)

:::definition[نسبتاً باز در یک زیرفضا]{#definition}
(تذکر ۲.۲۹ رودین، ص ۳۵.) فرض کنید $E \subseteq Y \subseteq X$ باشد که در آن $X$ یک فضای متری است. می‌گوییم $E$ :cloze[نسبتاً باز در Y]{hint="باز در درون زیرفضای Y"} (open relative to $Y$) است هرگاه به هر $p \in E$ عدد حقیقی $r > 0$ نسبت داده شود به گونه‌ای که هرگاه $d(p, q) < r$ و $q \in Y$ باشد، آنگاه $q \in E$؛ یعنی:
$$
\bigl(d(p, q) < r \land q \in Y\bigr) \implies q \in E.
$$
:::

:::theorem[مشخصه‌سازی باز بودن نسبی]{#statement}
(قضیهٔ ۲.۳۰ رودین، ص ۳۶.) فرض کنید :hyp[$Y \subseteq X$ زیرفضایی از فضای متری $X$ باشد]{#H1}. آنگاه :goal[زیرمجموعهٔ $E$ از $Y$ نسبتاً باز در $Y$ است اگر و تنها اگر $E = Y \cap G$ برای زیرمجموعهٔ بازی مانند $G$ از $X$]{#G1}.
:::

:::proof[برهان قضیهٔ ۲.۳۰ رودین]{foldable}
فرض کنید $E$ نسبتاً باز در $Y$ باشد. به هر $p \in E$ عدد مثبت $r_p$ نسبت داده می‌شود به طوری که شرط‌های $d(p, q) < r_p$ و $q \in Y$ نتیجه دهند $q \in E$. مجموعهٔ $V_p$ را برابر با همهٔ $q \in X$ با شرط $d(p, q) < r_p$ بگیرید و تعریف کنید:
$$
G = \bigcup_{p \in E} V_p.
$$
آنگاه بنا بر قضیه‌های ۲.۱۹ و ۲.۲۴(الف) ([[neighborhoods-open-and-infinite-limit-points|باز بودن همسایگی و بی‌نهایت نقطه در اطراف نقطهٔ حدی]] و [[open-closed-duality-and-arbitrary-unions|دوگانی باز و بسته و پایداری تحت اجتماع و اشتراک]])، $G$ زیرمجموعهٔ بازی از $X$ است.

چون برای هر $p \in E$ داریم $p \in V_p$، به‌روشنی $E \subseteq G \cap Y$. بنا بر انتخاب $V_p$، برای هر $p \in E$ داریم $V_p \cap Y \subseteq E$، پس $G \cap Y \subseteq E$. بنابراین $E = G \cap Y$ و جهت رفت ثابت می‌شود.

برعکس، فرض کنید $G$ در $X$ باز و $E = G \cap Y$ باشد. هر $p \in E$ عضو $G$ است، پس $p$ همسایگی‌ای مانند $V_p \subseteq G$ در $X$ دارد. آنگاه $V_p \cap Y \subseteq G \cap Y = E$، در نتیجه $E$ نسبتاً باز در $Y$ است.
:::

---

## ۲. مثال‌های عینی زیرفضا

* **قطعه در صفحه (رودین ۲.۲۱(چ) و ۲.۲۹):** فرض کنید $X = \mathbb{R}^2$، $Y = \mathbb{R}^1 \times \{0\}$ و $E = (a, b) \times \{0\}$. هیچ قرص دوبعدی درون $E$ جای نمی‌گیرد، پس $E$ در $\mathbb{R}^2$ باز نیست؛ اما $E = Y \cap \bigl((a, b) \times (-1, 1)\bigr)$، پس $E$ نسبتاً باز در $Y$ است.
* **بازهٔ نیم‌باز در بازهٔ بسته:** فرض کنید $X = \mathbb{R}$، $Y = [0, 2]$ و $E = [0, 1)$. گرچه $[0, 1)$ در $\mathbb{R}$ باز نیست، داریم
$$
[0, 1) = [0, 2] \cap (-1, 1),
$$
که در آن $(-1, 1)$ در $\mathbb{R}$ باز است. بنا بر قضیهٔ ۲.۳۰، $[0, 1)$ نسبتاً باز در $[0, 2]$ است (نیز بنگرید به [[pitfall-open-closed-and-ball-closure|دام باز و بسته نبودن دوگانه و بستار گوی باز]]).

توجه کنید که باز بودن و بسته بودن به فضای کل $Y$ وابسته‌اند؛ در مقابل، فشردگی خاصیتی ذاتی است (بنگرید به [[intrinsic-nature-of-compactness|ماهیت ذاتی فشردگی]]).
