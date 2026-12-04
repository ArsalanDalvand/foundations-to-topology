---
uid: MK-YGJM0P
kind: assertion
subtype: theorem
slug: theorem-cauchy-schwarz-and-triangle-inequality
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:fde52f53d048"
translators:
  - "process:ai-translator/2.0"
title_fa: ۱.۳۷ — نامساوی کوشی–شوارتز و نامساوی مثلثی در فضای اقلیدسی
title_en: 1.37 — Cauchy-Schwarz and Triangle Inequalities in R^k
aliases:
  - نامساوی کوشی-شوارتز
  - نامساوی مثلثی
  - قضیه ۱.۳۷ رودین
slogan_fa: کران‌داری ضرب داخلی با حاصل‌ضرب نُرم‌ها و خواص متری نُرم اقلیدسی در R^k
slogan_en: Inner product bound by product of norms and metric norm properties in Euclidean space R^k
msc_primary: '26D15'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: apply
bloom_knowledge: conceptual
dok: 3
verification_tier: L0_schema
sources:
  - rudin-pma-3e#Sec1.37:p16-17
authors:
  - human:arsalan-dalvand
created: '2026-12-03T22:47:29Z'
updated: '2026-12-03T22:47:29Z'
rel_requires:
  - euclidean-space-inner-product-and-norm
tags:
  - نامساوی_کوشی_شوارتز
  - نامساوی_مثلثی
  - نرم_اقلیدسی
  - فضای_متری
  - رودین
---

:::abstract[پیام محوری و شهود]
نُرم اقلیدسی روی $\mathbb{R}^k$ ([[euclidean-space-inner-product-and-norm|فضای اقلیدسی، ضرب داخلی و نُرم اقلیدسی]]) از نظر هندسی همانند طول در دو و سه بُعد رفتار می‌کند. قضیهٔ ۱.۳۷ رودین شش نامساوی بنیادی آن را برقرار می‌سازد که به **نامساوی شوارتز (کوشی–شوارتز)** (Schwarz inequality) و **نامساوی مثلثی** (triangle inequality) می‌انجامند. بخش‌های (الف)، (ب) و (ج) دقیقاً اصول لازم برای تلقی کردن $\mathbb{R}^k$ به‌عنوان یک فضای متری را فراهم می‌کنند.
:::

---

## ۱. بیان صوری (قضیهٔ ۱.۳۷ رودین)

:::theorem[خواص نرم اقلیدسی و نامساوی کوشی-شوارتز]{#statement}
فرض کنید :hyp[$\mathbf{x}, \mathbf{y}, \mathbf{z} \in \mathbb{R}^k$]{#H1} و :hyp[$\alpha \in \mathbb{R}$]{#H2}. آنگاه :goal[هر شش رابطهٔ زیر برقرارند]{#G}:

* **(الف)** $|\mathbf{x}| \ge 0$؛
* **(ب)** $|\mathbf{x}| = 0$ اگر و تنها اگر $\mathbf{x} = \mathbf{0}$؛
* **(پ)** $|\alpha\mathbf{x}| = |\alpha| |\mathbf{x}|$؛
* **(ت)** $|\mathbf{x} \cdot \mathbf{y}| \le |\mathbf{x}| |\mathbf{y}|$ *(نامساوی شوارتز / کوشی–شوارتز)*؛
* **(ث)** $|\mathbf{x} + \mathbf{y}| \le |\mathbf{x}| + |\mathbf{y}|$ *(نامساوی مثلثی)*؛
* **(ج)** $|\mathbf{x} - \mathbf{z}| \le |\mathbf{x} - \mathbf{y}| + |\mathbf{y} - \mathbf{z}|$ *(نامساوی مثلثی متری)*.

(قضیهٔ ۱.۳۷ رودین، ص ۱۶.)
:::

---

## ۲. نقش متری، حالت‌های تساوی و ملحقهٔ برگمن

* **ساختار متری (رودین ۱.۳۸، ص ۱۷):** با تعریف $d(\mathbf{x}, \mathbf{y}) = |\mathbf{x} - \mathbf{y}|$، بخش‌های (الف)، (ب) و (ج) همراه با تقارن $|\mathbf{x} - \mathbf{y}| = |\mathbf{y} - \mathbf{x}|$ (از بخش (پ) با $\alpha = -1$) نشان می‌دهند که $(\mathbb{R}^k, d)$ یک فضای متری است.
* **تساوی در نامساوی کوشی–شوارتز:** تساوی $|\mathbf{x} \cdot \mathbf{y}| = |\mathbf{x}| |\mathbf{y}|$ برقرار است اگر و تنها اگر $\mathbf{x}$ و $\mathbf{y}$ وابستهٔ خطی باشند (یکی مضرب اسکالر حقیقی دیگری باشد).

:::remark[ملحقه برگمن درباره بردارهای یکه جهت]{foldable}
جرج برگمن در غلط‌نامه و ملحقات خود (بر ص ۱۶)، گزارهٔ مکمل **(چ)** را به قضیهٔ ۱.۳۷ می‌افزاید: با فرض $k > 0$، برای هر $\mathbf{x} \in \mathbb{R}^k$ بردار یکه‌ای مانند $\mathbf{u} \in \mathbb{R}^k$ با $|\mathbf{u}| = 1$ وجود دارد به‌گونه‌ای که $\mathbf{u} \cdot \mathbf{x} = |\mathbf{x}|$. در واقع، اگر $\mathbf{x} \ne \mathbf{0}$ کافی است $\mathbf{u} = |\mathbf{x}|^{-1}\mathbf{x}$ را انتخاب کنیم؛ و اگر $\mathbf{x} = \mathbf{0}$ هر بردار یکه‌ای مانند $(1, 0, \dots, 0)$ پاسخ‌گو است.
:::

---

## ۳. برهان صوری

:::proof[برهان صوری کامل]{foldable}
![[proof-cauchy-schwarz-and-triangle-inequality]]
:::
