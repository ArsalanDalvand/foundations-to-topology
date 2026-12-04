---
uid: MK-ZQY5N5
kind: proof
subtype: rigorous
slug: proof-connected-subsets-of-r
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:e0c81d3b23b5"
translators:
  - "process:ai-translator/2.0"
title_fa: "۲.۴۷ — برهان مشخصه‌سازی زیرمجموعه‌های همبند خط حقیقی"
title_en: "2.47 — Proof of Characterization of Connected Subsets of R"
aliases:
  - "برهان قضیهٔ ۲.۴۷ رودین"
slogan_fa: "اثبات دوطرفه با برش در نقطهٔ غایب برای یک سو و استفاده از سوپریمم در سوی دیگر"
slogan_en: "Two-way proof using a cut at a missing point and supremum membership in closure"
msc_primary: '54D05'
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
  - rudin-pma-3e#Sec2.47:p43
authors:
  - human:arsalan-dalvand
created: '2026-12-03T23:03:31Z'
updated: '2026-12-03T23:03:31Z'
rel_proves:
  - theorem-connected-subsets-of-r
rel_requires:
  - theorem-connected-subsets-of-r
  - closure-of-a-set-and-supremum-membership
tags:
  - همبندی
  - بازه‌ها
  - سوپریمم
  - عکس_نقیض
  - رودین
---

:::abstract[نقشهٔ راه و انگیزهٔ برهان]
* **راهبرد اصلی:** برهان دوطرفه به عکس نقیض ([[strategy-proof-by-contrapositive|استراتژی برهان به عکس نقیض]]) که در جهت مستقیم از برش صریح با نیم‌خط‌های باز و در جهت عکس از [[closure-of-a-set-and-supremum-membership|قضیهٔ ۲.۲۸ رودین]] بهره می‌برد (قضیهٔ ۲.۴۷ رودین، صص ۴۲–۴۳).
* **نقشهٔ سه‌خطی:** اگر نقطه‌ای $z \in (x, y)$ در $E$ غایب باشد، $E$ را در $z$ به دو تکهٔ جداشدهٔ $A_z$ و $B_z$ می‌بریم $\leftarrow$ برعکس، اگر $E = A \cup B$ جداسازی‌ای با $x \in A$، $y \in B$ و $x < y$ باشد، $z = \sup(A \cap [x, y])$ را اختیار می‌کنیم $\leftarrow$ با قضیهٔ ۲.۲۸ نقطهٔ غایبی می‌یابیم (خود $z$ هرگاه $z \notin A$، یا نقطهٔ نزدیک $z_1 > z$ هرگاه $z \in A$).
* **انگیزه:** سوپریمم $z = \sup(A \cap [x, y])$ دقیقاً مرزی را نشان می‌دهد که $A$ درون $[x, y]$ پایان می‌یابد؛ جداشدگی موجب ایجاد شکاف درست در $z$ یا بلافاصله در سمت راست آن می‌شود.
:::

---

## ۱. برهان صوری تعاملی (قضیهٔ ۲.۴۷ رودین، صص ۴۲–۴۳)

:::::proof[برهان دوطرفهٔ مشخصه‌سازی در قضیهٔ ۲.۴۷]

::::step[گام ۱: جهت مستقیم با برش به عکس نقیض]{uses="H1" cites="separated-sets-and-connectedness,strategy-proof-by-contrapositive"}
فرض کنید $E \subseteq \mathbb{R}^1$ ($H1$) در خاصیت میانی صدق نکند؛ یعنی $x \in E$، $y \in E$ و نقطه‌ای $z \in (x, y)$ وجود داشته باشد که $z \notin E$. قرار می‌دهیم:

$$
A_z = E \cap (-\infty, z), \qquad B_z = E \cap (z, \infty).
$$

چون $z \notin E$، داریم $E = A_z \cup B_z$. از آنجا که $x \in A_z$ و $y \in B_z$، هر دو مجموعهٔ $A_z$ و $B_z$ ناتهی‌اند. چون $A_z \subseteq (-\infty, z)$ و $B_z \subseteq (z, \infty)$، داریم $\overline{A}_z \subseteq (-\infty, z]$ (مجزا از $B_z$) و $\overline{B}_z \subseteq [z, \infty)$ (مجزا از $A_z$). پس $A_z$ و $B_z$ جداشده‌اند و $E$ همبند نیست.
::::

::::step[گام ۲: چیدمان جهت عکس از یک جداسازی]{uses="H1" cites="separated-sets-and-connectedness,real-field-existence-theorem"}
برعکس، فرض کنید $E \subseteq \mathbb{R}^1$ ($H1$) همبند نباشد. آنگاه دو مجموعهٔ ناتهی و جداشدهٔ $A$ و $B$ وجود دارند که $E = A \cup B$. نقطه‌های $x \in A$ و $y \in B$ را انتخاب می‌کنیم؛ چون $A \cap B = \emptyset$، داریم $x \neq y$ و بدون از دست دادن کلیت (در صورت لزوم با جابه‌جایی نام $A$ و $B$) می‌توانیم فرض کنیم $x < y$. تعریف می‌کنیم:

$$
z = \sup\bigl(A \cap [x, y]\bigr).
$$

چون $x \in A \cap [x, y]$ و $y$ کران بالای $A \cap [x, y]$ است، سوپریمم $z$ بنا بر [[real-field-existence-theorem|قضیهٔ وجود میدان مرتب اعداد حقیقی]] در $\mathbb{R}$ موجود است و در $x \le z \le y$ صدق می‌کند.
::::

::::step[گام ۳: جایابی سوپریمم با استفاده از قضیهٔ ۲.۲۸]{uses="H1" cites="closure-of-a-set-and-supremum-membership"}
بنا بر قضیهٔ ۲.۲۸ رودین ([[closure-of-a-set-and-supremum-membership|بستار مجموعه و عضویت سوپریمم در بستار]])، داریم $z \in \overline{A \cap [x, y]} \subseteq \overline{A}$. چون $A$ و $B$ جداشده‌اند، $\overline{A} \cap B = \emptyset$؛ پس $z \notin B$. از آنجا که $y \in B$، نتیجه می‌شود $z \neq y$ و بنابراین:

$$
x \le z < y.
$$

:::warrant[چرا z در بستار A قرار می‌گیرد؟]
چون $A \cap [x, y]$ زیرمجموعه‌ای ناتهی و از بالا کران‌دار از $\mathbb{R}^1$ است، قضیهٔ ۲.۲۸ تضمین می‌کند که سوپریمم آن یعنی $z$ به $\overline{A \cap [x, y]}$ تعلق دارد. از آنجا که $A \cap [x, y] \subseteq A$، هر نقطهٔ حدیِ $A \cap [x, y]$ نقطهٔ حدی $A$ نیز هست؛ پس $\overline{A \cap [x, y]} \subseteq \overline{A}$.
:::
::::

::::step[گام ۴: حالت‌بندی بر عضویت z در A و نتیجه‌گیری]{uses="H1" cites="strategy-disjunction-and-proof-by-cases" proves="G"}
اکنون دو حالت فراگیر زیر را برای $z$ بررسی می‌کنیم:

* **حالت ۱ ($z \notin A$):** چون $x \in A$، داریم $z \neq x$ و بنابراین $x < z < y$. از آنجا که $z \notin A$ و $z \notin B$، نتیجه می‌شود $z \notin A \cup B = E$ که خاصیت میانی را نقض می‌کند.
* **حالت ۲ ($z \in A$):** چون $A$ و $B$ جداشده‌اند، $A \cap \overline{B} = \emptyset$ و بنابراین $z \notin \overline{B}$. پس $z$ همسایگی‌ای مجزا از $B$ دارد و نقطه‌ای $z_1$ با $z < z_1 < y$ و $z_1 \notin B$ موجود است. افزون بر این، $z_1 \notin A$ زیرا $z_1 \in (z, y) \subseteq [x, y]$ اکیداً از $z = \sup(A \cap [x, y])$ بزرگ‌تر است. پس $x < z_1 < y$ و $z_1 \notin A \cup B = E$ که باز خاصیت میانی را نقض می‌کند.

در هر دو حالت عکس نقیض برقرار است و هم‌ارزی ($G$) کامل می‌شود. $\blacksquare$
::::

::::step[گزینهٔ گمراه‌کننده: ادعای اینکه z همیشه مستقیماً بیرون از E قرار می‌گیرد]{distractor reason="هنگامی که A در بازهٔ [x, y] بسته باشد (برای نمونه A = [0, 1] و B = (2, 3])، سوپریمم z = 1 عضو A و در نتیجه عضو E است؛ پس باید با بهره از عضو نبودن z در بستار B به نقطهٔ نزدیک z_1 > z گذر کرد."}
چون $z = \sup(A \cap [x, y])$ بر مرز میان $A$ و $B$ قرار دارد، نمی‌تواند عضو هیچ‌یک از $A$ یا $B$ باشد؛ پس بی‌نیاز از بررسی عضویت $z \in A$ بی‌درنگ داریم $z \notin E$.
::::

:::::

---

* **ماهیت برهان:** برهان به عکس نقیض با تکیه بر خاصیت کوچک‌ترین کران بالای $\mathbb{R}$ (ناسازنده در استخراج $z = \sup(A \cap [x, y])$).
