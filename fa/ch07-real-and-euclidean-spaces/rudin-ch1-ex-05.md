---
uid: MK-F0Z4BT
kind: problem
subtype: university_proof
slug: rudin-ch1-ex-05
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:ab8c810a1001"
translators:
  - "process:ai-translator/2.0"
title_fa: 'تمرین ۱.۵ رودین — رابطهٔ اینفیمم مجموعه و سوپریمم قرینهٔ آن'
title_en: 'Rudin Exercise 1.5 — Infimum via Negated Supremum'
aliases:
  - تمرین ۵ فصل ۱ رودین
slogan_fa: 'برای هر زیرمجموعهٔ ناتهی و از پایین کران‌دار A در R داریم inf A = -sup(-A)'
slogan_en: 'For any nonempty bounded-below subset A of R, inf A = -sup(-A).'
msc_primary: '26A03'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: apply
bloom_knowledge: procedural
dok: 3
answer_type: proof
sources:
  - 'rudin-pma-3e#Ch1.Ex5:p22'
authors:
  - 'human:arsalan-dalvand'
created: '2026-12-04T12:00:00Z'
updated: '2026-12-04T12:00:00Z'
rel_requires:
  - ordered-set-and-least-upper-bound-property
  - ordered-field-and-order-props
  - real-field-existence-theorem
  - theorem-lub-implies-glb
rel_applies_theorem:
  - real-field-existence-theorem
  - ordered-field-and-order-props
tags:
  - اینفیمم
  - سوپریمم
  - خاصیت_کوچک‌ترین_کران_بالا
  - اعداد_حقیقی
  - رودین
---

:::question[تمرین ۱.۵ — رابطهٔ اینفیمم مجموعه و سوپریمم قرینهٔ آن]{#problem}
فرض کنید :hyp[$A$ زیرمجموعهٔ ناتهی‌ای از اعداد حقیقی]{#H1} باشد که :hyp[از پایین کران‌دار]{#H2} است. مجموعهٔ $-A$ را برابر با مجموعهٔ همهٔ اعداد $-x$ در نظر بگیرید که $x \in A$. ثابت کنید :goal[$\inf A = -\sup(-A)$]{#G}.
:::

:::hint[راهنمایی ۱: صورت‌بندی و چیدمان]{#tier-1 tier=1 foldable}
پیش از دست‌کاری $\sup(-A)$، وجود $\sup(-A)$ در $\mathbb{R}$ را توجیه کنید! باید نشان دهید $-A$ ناتهی و از بالا کران‌دار در $\mathbb{R}$ است و سپس به [[real-field-existence-theorem|قضیهٔ وجود میدان حقیقی]] استناد کنید.
:::

:::hint[راهنمایی ۲: ایدهٔ کلیدی و ابزارها]{#tier-2 tier=2 foldable}
قرینه‌سازی $t \mapsto -t$ در هر میدان مرتبی ترتیب را معکوس می‌کند (گزارهٔ ۱.۱۸(الف) و (پ) رودین در [[ordered-field-and-order-props|میدان مرتب]]): $u \le v$ اگر و تنها اگر $-v \le -u$. بنابراین کران‌های بالای $-A$ متناظر یک‌به‌یک با قرینهٔ کران‌های پایین $A$ هستند.
:::

:::hint[راهنمایی ۳: اسکلت برهان]{#tier-3 tier=3 foldable}
1. بررسی کنید $-A \neq \emptyset$ و $-A$ از بالا کران‌دار است (قرینهٔ یک کران پایین $m$ از $A$ را بگیرید)، پس $s = \sup(-A)$ در $\mathbb{R}$ وجود دارد.
2. نشان دهید $-s$ کران پایین $A$ است؛ برای این کار از $-x \le s \implies -s \le x$ برای هر $x \in A$ استفاده کنید.
3. نشان دهید هیچ $\beta > -s$ کران پایین $A$ نیست: از $-\beta < s$ عضوی $-x \in -A$ با $-\beta < -x$ بیابید و نتیجه بگیرید $x < \beta$.
:::

:::::solution[راه‌حل کامل و استوار]{#solution foldable}

:::tip[جرقهٔ کلیدی]
قرینه‌سازی $t \mapsto -t$ جهت ترتیب روی $\mathbb{R}$ را برمی‌گرداند؛ بنابراین کران‌های پایین $A$ به کران‌های بالای $-A$ تبدیل می‌شوند و $\sup(-A)$ مستقیماً به $\inf A = -\sup(-A)$ می‌انجامد.
:::

::::proof[تحقق هر دو شرط اینفیمم بر پایهٔ تعریف ۱.۸]

:::step[گام ۱: اثبات وجود sup(-A) در R]{uses="H1,H2" cites="real-field-existence-theorem,ordered-field-and-order-props"}
چون $A \subseteq \mathbb{R}$ ناتهی است ($H1$)، عضوی مانند $x_0 \in A$ برگزینید؛ آنگاه $-x_0 \in -A$ است، پس $-A$ ناتهی است. چون $A$ از پایین کران‌دار است ($H2$)، عددی حقیقی مانند $m \in \mathbb{R}$ وجود دارد که برای همهٔ $x \in A$ داریم $m \le x$.

بنا بر گزارهٔ ۱.۱۸(الف) و (پ) رودین ([[ordered-field-and-order-props|میدان مرتب]]) و گزارهٔ ۱.۱۴(ت) ([[field-axioms-and-arithmetic-props|اصول موضوع میدان]])، ضرب در $-1 < 0$ جهت نامساوی را برمی‌گرداند:
$$
-x \le -m \qquad \text{for every } x \in A.
$$

هر عضو $y \in -A$ به صورت $y = -x$ با $x \in A$ است، پس $y \le -m$ برای همهٔ $y \in -A$ برقرار است. بنابراین $-A$ ناتهی و از بالا کران‌دار در $\mathbb{R}$ است. بنا بر خاصیت کوچک‌ترین کران بالای $\mathbb{R}$ ([[real-field-existence-theorem|قضیهٔ وجود میدان حقیقی]])، مقدار $s = \sup(-A)$ در $\mathbb{R}$ وجود دارد.
:::

:::step[گام ۲: اثبات اینکه -s کران پایین A است]{uses="H1,H2" cites="ordered-set-and-least-upper-bound-property,ordered-field-and-order-props"}
فرض کنید $x \in A$ دلخواه باشد. آنگاه $-x \in -A$. چون $s = \sup(-A)$ کران بالای $-A$ است (تعریف ۱.۸(i)، [[ordered-set-and-least-upper-bound-property|مجموعهٔ مرتب]])، داریم:
$$
-x \le s.
$$
با ضرب کردن دو طرف در $-1 < 0$ و به کار بردن $-(-x) = x$ به دست می‌آوریم $-s \le x$. چون $x \in A$ دلخواه بود، $-s$ کران پایین $A$ است.
:::

:::step[گام ۳: اثبات اینکه هیچ عددی بزرگ‌تر از -s کران پایین A نیست]{uses="H1,H2" proves="G" cites="ordered-set-and-least-upper-bound-property"}
فرض کنید $\beta \in \mathbb{R}$ در نامساوی $\beta > -s$ صدق کند. ضرب در $-1 < 0$ نتیجه می‌دهد $-\beta < -(-s) = s$. چون $s = \sup(-A)$ است، تعریف ۱.۸(ii) حکم می‌کند که $-\beta$ کران بالای $-A$ نیست. در نتیجه عضوی مانند $y \in -A$ وجود دارد که:
$$
-\beta < y.
$$
بنا بر تعریف $-A$، می‌توانیم بنویسیم $y = -x$ برای برخی $x \in A$، پس $-\beta < -x$. ضرب در $-1 < 0$ نتیجه می‌دهد $x < \beta$. بنابراین $\beta$ کران پایین $A$ نیست.

با ترکیب گام‌های ۲ و ۳، $-s$ کران پایین $A$ است و هیچ $\beta > -s$ کران پایین $A$ نیست. بنا بر تعریف ۱.۸ (و یکتایی اینفیمم)، داریم:
$$
\inf A = -s = -\sup(-A),
$$
که ($G$) را ثابت می‌کند. $\blacksquare$
:::

::::

:::::

:::pitfall[خطاهای رایج و حالت‌های مرزی]
1. **فرض وجود $\sup(-A)$ بدون اثبات:** به کار بردن $s = \sup(-A)$ بدون نشان دادن اینکه $-A \neq \emptyset$ و $-A$ از بالا کران‌دار است، یکی از شرط‌های لازم خاصیت کوچک‌ترین کران بالا را نادیده می‌گیرد.
2. **اثبات تنها کران پایین بودن $-s$ برای $A$:** نشان دادن $-s \le x$ برای همهٔ $x \in A$ تنها نتیجه می‌دهد $-s \le \inf A$. برای رسیدن به تساوی $\inf A = -s$ باید بیشینه بودن آن (گام ۳) نیز ثابت شود.
3. **اشتباه گرفتن $-A$ با متمم $\mathbb{R} \setminus A$:** در اینجا $-A$ مجموعهٔ قرینه‌ها یعنی $\{-x \mid x \in A\}$ است، نه متمم مجموعه‌ای.
4. **پنداشتن درستی گزاره در هر مجموعهٔ مرتب دلخواه:** [[theorem-lub-implies-glb|قضیهٔ هم‌ارزی کران بالا و پایین]] در هر مجموعهٔ مرتب دارای خاصیت کوچک‌ترین کران بالا برقرار است. در مقابل، تساوی $\inf A = -\sup(-A)$ از وارون جمعی $-x$ و سازگاری ترتیب در میدان مرتب استفاده می‌کند.
:::

:::remark[نگرش کلان و پیوندها]
این تمرین مسیری جایگزین و مبتنی بر میدان برای به دست آوردن خاصیت بزرگ‌ترین کران پایین $\mathbb{R}$ ([[theorem-lub-implies-glb|قضیهٔ هم‌ارزی خاصیت کوچک‌ترین کران بالا و بزرگ‌ترین کران پایین]]) فراهم می‌کند. به‌محض آنکه $\mathbb{R}$ خاصیت کوچک‌ترین کران بالا را داشته باشد، هر زیرمجموعهٔ ناتهی و از پایین کران‌دار $A \subseteq \mathbb{R}$ دارای اینفیممی برابر با $-\sup(-A)$ است.

مقایسه با [[theorem-lub-implies-glb|قضیهٔ ۱.۱۱ رودین]] جالب است. آن قضیه بدون نیاز به قرینه‌سازی و تنها با مجموعهٔ کران‌های پایین در یک مجموعهٔ مرتب دلخواه کار می‌کند، در حالی که تمرین ۱.۵ از پادخودریختی انعکاسی $x \mapsto -x$ در $\mathbb{R}$ بهره می‌برد.
:::
