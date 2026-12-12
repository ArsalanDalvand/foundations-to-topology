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
source_hash: "sha256:c5a7e5c0b62c"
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
  - silvia-companion-1999#Sec3.3.5:p111-113
authors:
  - human:arsalan-dalvand
created: '2026-12-03T23:03:31Z'
updated: '2026-12-06T10:45:00Z'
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
* **نقشهٔ سه‌خطی:** اگر $z \in (x, y)$ در $E$ غایب باشد، $E$ را در $z$ به دو تکهٔ جداشدهٔ $A_z$ و $B_z$ می‌بریم $\leftarrow$ برعکس، اگر $E = A \cup B$ جداسازی‌ای با $x \in A$، $y \in B$ و $x < y$ باشد، $z = \sup(A \cap [x, y])$ را اختیار می‌کنیم $\leftarrow$ با قضیهٔ ۲.۲۸ نقطهٔ غایبی می‌یابیم (خود $z$ هرگاه $z \notin A$، یا نقطهٔ نزدیک $z_1 > z$ هرگاه $z \in A$).
* **انگیزه:** سوپریمم $z = \sup(A \cap [x, y])$ دقیقاً مرزی را نشان می‌دهد که $A$ درون $[x, y]$ پایان می‌یابد؛ جداشدگی موجب ایجاد شکاف درست در $z$ یا بلافاصله در سمت راست آن می‌شود.
:::

**به زبان ساده:** هر نقطهٔ غایب $z \in (x, y)$ مجموعهٔ $E$ را تمیز به دو بخش چپ و راست می‌برد؛ برعکس، هر جداسازی میان $x \in A$ و $y \in B$ یک نقطهٔ مرزی $z = \sup(A \cap [x, y])$ می‌سازد که یا خودش و یا نقطه‌ای درست پس از آن بیرون از $E$ می‌افتد.:sidenote[ببینید چرا هر دو سوی برهان به عکس نقیض نوشته می‌شوند: تبدیل یک نقطهٔ غایب به جداسازی — و یک جداسازی به نقطهٔ غایب — بسیار سرراست‌تر از بررسی مستقیم همهٔ جداسازی‌هاست.]

---

:::remark[روی چرک‌نویس: چرا برش در z کار می‌کند و چرا A را با [x, y] قطع می‌دهیم؟]{foldable}
**ترفند ۱ (برش $A_z = (-\infty, z) \cap E$):** فرض کنید $x, y \in E$ و $z \in (x, y) \setminus E$ باشد. برش با نیم‌خط‌های باز $(-\infty, z)$ و $(z, \infty)$ به دلیل $z \notin E$ همچنان $A_z \cup B_z = E$ را می‌دهد. بستار گرفتن حداکثر خود $z$ را می‌افزاید؛ پس $\overline{A}_z \subseteq (-\infty, z]$ با $(z, \infty) \supseteq B_z$ و $\overline{B}_z \subseteq [z, \infty)$ با $(-\infty, z) \supseteq A_z$ مجزا می‌مانند.

**ترفند ۲ (چرا $\sup(A \cap [x, y])$ به‌جای $\sup A$؟):** حتی اگر $A$ از بالا بی‌کران باشد (برای نمونه $A = (-\infty, 0) \cup (2, \infty)$ و $B = [0, 2]$)، اشتراک گرفتن با $[x, y]$ زیرمجموعه‌ای ناتهی می‌سازد که $y$ کران بالای آن است و وجود $z = \sup(A \cap [x, y])$ را در $[x, y]$ تضمین می‌کند.
:::

---

## ۱. برهان صوری تعاملی (قضیهٔ ۲.۴۷ رودین، صص ۴۲–۴۳)

:::::proof[برهان دوطرفهٔ مشخصه‌سازی در قضیهٔ ۲.۴۷]

::::step[[برش به عکس نقیض] گام ۱: جهت مستقیم با برش در نقطهٔ غایب]{uses="H1" cites="separated-sets-and-connectedness,strategy-proof-by-contrapositive"}
فرض کنید $E \subseteq \mathbb{R}^1$ ($H1$) در خاصیت میانی صدق نکند؛ یعنی $x \in E$، $y \in E$ و نقطه‌ای $z \in (x, y)$ وجود داشته باشد که $z \notin E$. قرار می‌دهیم:

$$
A_z = E \cap (-\infty, z), \qquad B_z = E \cap (z, \infty).
$$

چون $z \notin E$، داریم $E = A_z \cup B_z$. از آنجا که $x \in A_z$ و $y \in B_z$، هر دو مجموعهٔ $A_z$ و $B_z$ ناتهی‌اند. چون $A_z \subseteq (-\infty, z)$ و $B_z \subseteq (z, \infty)$، داریم $\overline{A}_z \subseteq (-\infty, z]$ (مجزا از $B_z$) و $\overline{B}_z \subseteq [z, \infty)$ (مجزا از $A_z$). پس $A_z$ و $B_z$ جداشده‌اند و $E$ همبند نیست.
::::

::::step[[چیدمان] گام ۲: چیدمان جهت عکس از یک جداسازی]{uses="H1" cites="separated-sets-and-connectedness,real-field-existence-theorem"}
برعکس، فرض کنید $E \subseteq \mathbb{R}^1$ ($H1$) همبند نباشد. آنگاه دو مجموعهٔ ناتهی و جداشدهٔ $A$ و $B$ وجود دارند که $E = A \cup B$. نقطه‌های $x \in A$ و $y \in B$ را انتخاب می‌کنیم؛ چون $A \cap B = \emptyset$، داریم $x \neq y$ و با جابه‌جایی نام $A$ و $B$ در صورت لزوم می‌توانیم فرض کنیم $x < y$. تعریف می‌کنیم:

$$
z = \sup\bigl(A \cap [x, y]\bigr).
$$

چون $x \in A \cap [x, y]$ و $y$ کران بالای $A \cap [x, y]$ است، سوپریمم $z$ بنا بر [[real-field-existence-theorem|قضیهٔ وجود میدان مرتب اعداد حقیقی]] در $\mathbb{R}$ موجود است و در $x \le z \le y$ صدق می‌کند.:sidenote[تام بودن R دقیقاً اینجا وارد می‌شود: بدون خاصیت کوچک‌ترین کران بالا، ممکن است سوپریمم اشتراک A با بازه در فضای فراگیر موجود نباشد، چنان‌که در Q رخ می‌دهد.]
::::

::::step[[کران سوپریمم] گام ۳: جایابی سوپریمم با استفاده از قضیهٔ ۲.۲۸]{uses="H1" cites="closure-of-a-set-and-supremum-membership"}
بنا بر قضیهٔ ۲.۲۸ رودین ([[closure-of-a-set-and-supremum-membership|بستار مجموعه و عضویت سوپریمم در بستار]])، داریم $z \in \overline{A \cap [x, y]} \subseteq \overline{A}$. چون $A$ و $B$ جداشده‌اند، $\overline{A} \cap B = \emptyset$؛ پس $z \notin B$. از آنجا که $y \in B$، نتیجه می‌شود $z \neq y$ و بنابراین:

$$
x \le z < y.
$$

:::warrant[چرا z در بستار A قرار می‌گیرد؟]
چون $A \cap [x, y]$ زیرمجموعه‌ای ناتهی و از بالا کران‌دار از $\mathbb{R}^1$ است، قضیهٔ ۲.۲۸ تضمین می‌کند که سوپریمم آن یعنی $z$ به $\overline{A \cap [x, y]}$ تعلق دارد. از آنجا که $A \cap [x, y] \subseteq A$، هر نقطهٔ حدیِ $A \cap [x, y]$ نقطهٔ حدی $A$ نیز هست؛ پس $\overline{A \cap [x, y]} \subseteq \overline{A}$.
:::
::::

::::step[[حالت‌بندی] گام ۴: حالت‌بندی بر عضویت z در A و نتیجه‌گیری]{uses="H1" cites="strategy-disjunction-and-proof-by-cases" proves="G"}
اکنون دو حالت فراگیر زیر را برای $z$ بررسی می‌کنیم:

* **حالت ۱ ($z \notin A$):** چون $x \in A$، داریم $z \neq x$ و بنابراین $x < z < y$. از آنجا که $z \notin A$ و $z \notin B$، نتیجه می‌شود $z \notin A \cup B = E$ که خاصیت میانی را نقض می‌کند.
* **حالت ۲ ($z \in A$):** چون $A$ و $B$ جداشده‌اند، $A \cap \overline{B} = \emptyset$ و بنابراین $z \notin \overline{B}$. پس $z$ همسایگی‌ای مجزا از $B$ دارد و نقطه‌ای $z_1$ با $z < z_1 < y$ و $z_1 \notin B$ موجود است. افزون بر این، $z_1 \notin A$ زیرا $z_1 \in (z, y) \subseteq [x, y]$ اکیداً از $z = \sup(A \cap [x, y])$ بزرگ‌تر است. پس $x < z_1 < y$ و $z_1 \notin A \cup B = E$ که باز خاصیت میانی را نقض می‌کند.

در هر دو حالت عکس نقیض برقرار است و هم‌ارزی ($G$) کامل می‌شود. $\blacksquare$
::::

::::step[[دام] ادعای اینکه z همیشه مستقیماً بیرون از E قرار می‌گیرد]{distractor reason="هنگامی که A در بازهٔ [x, y] بسته باشد (برای نمونه A = [0, 1] و B = (2, 3])، سوپریمم z = 1 عضو A و در نتیجه عضو E است؛ پس باید با بهره از عضو نبودن z در بستار B به نقطهٔ نزدیک z_1 > z گذر کرد."}
چون $z = \sup(A \cap [x, y])$ بر مرز میان $A$ و $B$ قرار دارد، نمی‌تواند عضو هیچ‌یک از $A$ یا $B$ باشد؛ پس بی‌نیاز از بررسی عضویت $z \in A$ بی‌درنگ داریم $z \notin E$.
::::

:::::

---

* **ماهیت برهان:** برهان به عکس نقیض با تکیه بر خاصیت کوچک‌ترین کران بالای $\mathbb{R}$ (ناسازنده در استخراج $z = \sup(A \cap [x, y])$).

---

## ۲. مثال‌های مجموعه‌های جداشده در برابر مجزا و تمرین تکمیل برهان (بخش ۳.۳.۵ سیلویا)

:::example[مجموعه‌های جداشده و غیرجداشده (مثال‌های ۳.۳.۵۷–۳.۳.۵۸ سیلویا)]
1. **مجموعهٔ ناهمبند در $\mathbb{R}$:** مجموعهٔ $E = (0, 2) \cup (2, 3]$ به دو قطعهٔ $B_1 = (0, 2)$ و $B_2 = (2, 3]$ افراز می‌شود. چون $\overline{B_1} = [0, 2]$ با $B_2$ مجزا است و $\overline{B_2} = [2, 3]$ با $B_1$ مجزا است، $B_1$ و $B_2$ جداشده‌اند و $E$ ناهمبند است.
2. **دو قرص واحد بستهٔ مجزا در $\mathbb{R}^2$:** دو قرص واحد بستهٔ مجزای $\overline{B_1}(-2, 0)$ و $\overline{B_1}(2, 0)$ در $\mathbb{R}^2$ جداشده‌اند (هر یک برابر بستار خود است)؛ پس اجتماع آن‌ها ناهمبند است. در مقابل، در مثال ۳.۳.۵۸ سیلویا، قرص بستهٔ $D_1 = \{\mathbf{x} \in \mathbb{R}^2 : d((1, 0), \mathbf{x}) \le 1\}$ و قرص باز $D_2 = \{\mathbf{x} \in \mathbb{R}^2 : d((-1, 0), \mathbf{x}) < 1\}$ از هم مجزا هستند اما **جداشده نیستند**، زیرا $(0, 0) \in D_1 \cap \overline{D_2}$؛ از این جهت $D_1 \cup D_2$ همبند است.
3. **مجموعه‌های مجزا اما غیرجداشده در $\mathbb{R}$:** دو مجموعهٔ $A = (0, 1)$ و $B = [1, 2)$ در $A \cap B = \emptyset$ صدق می‌کنند، ولی **جداشده نیستند** زیرا $\overline{A} = [0, 1]$ نتیجه می‌دهد $1 \in \overline{A} \cap B \neq \emptyset$.
:::

:::question[تمرین تکمیل برهان: همبندی زیرمجموعه‌های بازه‌ای در R]{foldable}
پنج جای خالی زیر را برای تکمیل برهان خلفِ مبتنی بر $z = \sup(A \cap [x, y])$ کامل کنید:

فرض کنید $E \subseteq \mathbb{R}$ ناهمبند باشد؛ پس $E = A \cup B$ که در آن $A$ و $B$ دو مجموعهٔ ناتهی و جداشده با $x \in A$، $y \in B$ و $x < y$ هستند. قرار دهید $z = \sup(A \cap [x, y])$. بنا بر قضیهٔ ۲.۲۸ رودین، نقطهٔ $z$ در :cloze[$\overline{A}$]{hint="بستار مجموعهٔ A"} قرار دارد. چون $A$ و $B$ جداشده‌اند ($\overline{A} \cap B = \emptyset$)، نتیجه می‌شود :cloze[$z \notin B$]{hint="z نمی‌تواند عضو B باشد"} و بنابراین $x \le z < y$.

* اگر $z \notin A$ باشد، آنگاه $x < z < y$ و :cloze[$z \notin E$]{hint="نقض مستقیم خاصیت میانی در نقطهٔ z"}.
* اگر $z \in A$ باشد، آنگاه $A \cap \overline{B} = \emptyset$ نتیجه می‌دهد :cloze[$z \notin \overline{B}$]{hint="z همسایگی‌ای مجزا از B دارد"}؛ پس نقطه‌ای مانند $z_1 \in (z, y)$ بیرون از $B$ وجود دارد. از آنجا که $z_1 > \sup(A \cap [x, y])$ و $z_1 \in (x, y)$ است، همچنین داریم $z_1 \notin A$ و نقطهٔ شکافی مانند :cloze[$z_1 \notin E$]{hint="نقض خاصیت میانی در نقطهٔ z_1"} به دست می‌آید.
:::

:::tip[جمع‌بندی ۳۰ ثانیه‌ای]
برای اثبات دوطرفهٔ قضیهٔ ۲.۴۷ به عکس نقیض: یک نقطهٔ غایب $z \in (x, y) \setminus E$ مجموعهٔ $E$ را با $(-\infty, z)$ و $(z, \infty)$ جدا می‌کند؛ برعکس، هر جداسازی $E = A \cup B$ با $x < y$ در نقطهٔ $z = \sup(A \cap [x, y])$ (هرگاه $z \notin A$) یا بلافاصله در سمت راست آن (هرگاه $z \in A$) شکافی درون $E$ می‌سازد.
:::
