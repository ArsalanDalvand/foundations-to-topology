---
uid: MK-XGXBFB
kind: assertion
subtype: theorem
slug: closure-of-a-set-and-supremum-membership
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:526efb5026fc"
translators:
  - "process:ai-translator/2.0"
title_fa: ۲.۲۶–۲.۲۸ — بستار مجموعه و عضویت سوپریمم در بستار
title_en: 2.26–2.28 — Closure of a Set and Supremum Membership
aliases:
  - بستار مجموعه
  - عضویت سوپریمم در بستار
slogan_fa: بستار هر مجموعه کوچک‌ترین مجموعهٔ بستهٔ دربرگیرندهٔ آن است و سوپریمم مجموعهٔ کراندار از بالا در بستار آن قرار دارد
slogan_en: The closure is the smallest closed superset and the supremum of a bounded-above set in R lies in its closure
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
  - rudin-pma-3e#Sec2.26-2.28:p35
  - tao-analysis1-2023#Sec9.1:p185-187
  - su-real-analysis-lectures#Lec10
  - silvia-companion-1999#Def3.3.15:p90-93
  - steen-seebach-topology#PartI:p6-7
  - bergman-m104-qa#bqa-37,38:p35
authors:
  - human:arsalan-dalvand
created: '2026-12-03T23:03:30Z'
updated: '2026-12-06T12:00:00Z'
rel_requires:
  - open-closed-duality-and-arbitrary-unions
  - ordered-set-and-least-upper-bound-property
tags:
  - بستار
  - نقطه_حدی
  - سوپریمم
  - مجموعه_بسته
  - رودین
---

:::abstract[پیام محوری و شهود]
افزودن همهٔ نقاط حدی $E'$ به زیرمجموعهٔ $E$، **بستار** (در عالم‌زاده «بست») آن یعنی $\overline{E} = E \cup E'$ را می‌سازد. همین یک گام کار را تمام می‌کند: $\overline{E}$ بسته و کوچک‌ترین مجموعهٔ بستهٔ دربرگیرندهٔ $E$ است. در $\mathbb{R}$، این امر تمامیت ترتیبی را به توپولوژی پیوند می‌دهد: سوپریمم هر مجموعهٔ ناتهیِ از بالا کران‌دار در بستار آن و در صورت بسته بودن، در خود مجموعه است.
:::

---

## ۱. انگیزه، معناشناسی بازی و تعریف بستار (رودین ۲.۲۶–۲.۲۷)

فرض کنید $E$ بسته نباشد چون چند نقطهٔ حدی را بر لبهٔ خود جا گذاشته است. اگر $E'$ را به $E$ بچسبانیم و $\overline{E}$ را بسازیم، آیا ممکن است $\overline{E}$ نقطه‌های حدی *تازه‌ای* بیرون از خود پدید آورد؟ قضیهٔ ۲.۲۷ تضمین می‌کند همان یک گام $E$ را برای همیشه می‌بندد.

**به زبان ساده:** بستار $\overline{E}$ هر نشتی در مرز $E$ را با افزودن همهٔ نقاط قابل دسترسیِ دلخواه از $E$ می‌بندد. افزودن این نقاط لبه، نقطهٔ گریزان تازه‌ای نمی‌سازد و در $\mathbb{R}$ سوپریمم $\sup E$ همیشه یکی از همین نقاط قابل دسترسی است.:sidenote[پرسش و پاسخ برگمن (bqa-37): نیازی نیست E درون E' باشد زیرا نقطه‌های تنها در E منهای E' جای دارند و نقطه‌های حدی ممکن است بیرون E باشند؛ بستار هر دو را گرد می‌آورد.]

* **معناشناسی بازی (نقطهٔ بستاری $p \in \overline{E}$):** **حریف** ($\forall$) هر شعاع $r > 0$ را برمی‌گزیند. **اثبات‌گر** ($\exists$) تنها کافی است *یک* $q \in E$ با $d(p, q) < r$ بیابد — برخلاف نقطهٔ حدی، اگر $p \in E$ باشد انتخاب $q = p$ نیز مجاز است!

:::definition[بستار یک مجموعه]{#definition}
(رودین ۲.۲۶، ص ۳۵.) اگر $X$ یک فضای متری، $E \subseteq X$ و $E'$ مجموعهٔ همهٔ نقاط حدی $E$ در $X$ باشد، آنگاه :cloze[بستار]{hint="اجتماع E و نقاط حدی آن"} مجموعهٔ $E$ برابر است با:
$$
\overline{E} = E \cup E'.
$$
:::

:::theorem[مشخصه‌سازی بستار]{#statement}
(قضیهٔ ۲.۲۷ رودین، ص ۳۵.) اگر :hyp[$X$ یک فضای متری و $E \subseteq X$ باشد]{#H1}، آنگاه:

* **(الف)** :goal[$\overline{E}$ بسته است]{#G1}؛
* **(ب)** :goal[$E = \overline{E}$ اگر و تنها اگر $E$ بسته باشد]{#G2}؛
* **(پ)** :goal[برای هر مجموعهٔ بستهٔ $F \subseteq X$ که $E \subseteq F$، داریم $\overline{E} \subseteq F$]{#G3}.

بنا بر (الف) و (پ)، $\overline{E}$ **کوچک‌ترین زیرمجموعهٔ بستهٔ $X$ است که $E$ را در بر می‌گیرد**.
:::

:::proof[برهان قضیهٔ ۲.۲۷ رودین]{foldable}
**(الف)** فرض کنید $p \in X$ و $p \notin \overline{E}$. آنگاه $p \notin E$ و $p \notin E'$؛ پس $p$ همسایگی‌ای مانند $N$ مجزا از $E$ دارد. چون $N$ باز است (قضیهٔ ۲.۱۹)، هر $q \in N$ همسایگی‌ای مانند $M \subseteq N$ مجزا از $E$ دارد؛ پس $q \notin E'$ نیز هست. بنابراین $N \cap \overline{E} = \emptyset$، پس متمم $\overline{E}$ باز و $\overline{E}$ بسته است (قضیهٔ ۲.۲۳).

**(ب)** اگر $E = \overline{E}$، بند (الف) مجموعهٔ $E$ را بسته می‌سازد. برعکس، اگر $E$ بسته باشد، بنا بر تعریف‌های ۲.۱۸(ت) و ۲.۲۶ داریم $E' \subseteq E$، پس $\overline{E} = E$.

**(پ)** اگر $F$ بسته و $E \subseteq F$ باشد، هر نقطهٔ حدی $E$ نقطهٔ حدی $F$ نیز هست؛ پس $E' \subseteq F' \subseteq F$ و در نتیجه $\overline{E} = E \cup E' \subseteq F$.
:::

:::remark[اصلاحات برگمن بر بند الف (bqa-38)]{foldable}
*یادداشت اصلاحی (پرسش و پاسخ برگمن bqa-38، اصلاحات ص ۳۵):* متن فشردهٔ کتاب رودین مستقیماً از «$p$ همسایگی $N$ مجزا از $E$ دارد» به «$(\overline{E})^c$ باز است» می‌پرد. چنان‌که در برهان بالا با قضیهٔ ۲.۱۹ (یا نصف کردن شعاع به $N_{r/2}(p)$) ترمیم شد، باید صریحاً نشان داد $N \cap E' = \emptyset$ تا $N \subseteq (\overline{E})^c$ نتیجه شود.:sidenote[پرسش و پاسخ برگمن (bqa-38): رودین این گام یک‌خطی را جا انداخته بود که همسایگی بازِ مجزا از E نمی‌تواند هیچ نقطهٔ حدی از E را در بر بگیرد.]
:::

---

## ۲. درون، بیرون و مرز $\partial A$ (تعریف ۳.۳.۱۵ سیلویا و بخش I استین–سیباخ)

برای هر زیرمجموعهٔ $A \subseteq X$، سیلویا (تعریف ۳.۳.۱۵، ص ۹۰ تا ۹۳) و استین–سیباخ (بخش I، ص ۶ و ۷) کل فضای $X$ را به سه ناحیهٔ مجزا افراز می‌کنند:

$$
X = A^\circ \sqcup \partial A \sqcup \mathrm{Ext}(A).
$$

| ناحیه | نماد و فرمول | معنای شهودی | ویژگی کلیدی (قضیهٔ ۳.۳.۱۸ سیلویا و استین–سیباخ) |
| :--- | :--- | :--- | :--- |
| **درون** | $A^\circ = \mathrm{Int}(A)$ | نقاط دارای گویِ کاملاً درون $A$ | بزرگ‌ترین زیرمجموعهٔ باز درون $A$ |
| **بیرون** | $\mathrm{Ext}(A) = (A^c)^\circ = (\overline{A})^c$ | نقاط دارای گویِ کاملاً بیرون $A$ | متمم باز بستار $\overline{A}$ |
| **مرز** | $\partial A = \overline{A} \setminus A^\circ = \overline{A} \cap \overline{X \setminus A}$ | نقاطی که هر گویشان هم به $A$ می‌رسد هم به $A^c$ | همواره بسته است؛ $A$ بسته است $\iff \partial A \subseteq A$، و باز است $\iff A \cap \partial A = \emptyset$ |

تشخیص دقیق استین–سیباخ (بخش I، ص ۶ و ۷) را ببینید: مجموعهٔ $A$ **هم باز و هم بسته** است اگر و تنها اگر $\partial A = \emptyset$؛ و گرچه $\partial(\partial A) \subseteq \partial A$ همیشه برقرار است، تساوی می‌تواند بشکند (مثلاً $\partial \mathbb{Q} = \mathbb{R}$ است در حالی که $\partial(\partial \mathbb{Q}) = \partial \mathbb{R} = \emptyset$!).:sidenote[سیلویا (تعریف ۳.۳.۱۵، تذکر ۳.۳.۱۶) و استین–سیباخ (بخش I، ص ۶ و ۷) مرز را یکسان به صورت A-bar منهای Int(A) یا اشتراک A-bar با بستار متمم بیان می‌کنند.]

---

## ۳. عضویت سوپریمم در بستار (رودین ۲.۲۸)

:::theorem[قرار گرفتن سوپریمم در بستار]{#theorem-2-28}
(قضیهٔ ۲.۲۸ رودین، ص ۳۵.) فرض کنید :hyp[$E$ مجموعه‌ای ناتهی و از بالا کران‌دار از اعداد حقیقی باشد]{#H2} و $y = \sup E$. آنگاه :goal[$y \in \overline{E}$ و در نتیجه اگر $E$ بسته باشد، $y \in E$]{#G4}.
:::

:::proof[برهان قضیهٔ ۲.۲۸ رودین]{foldable}
اگر $y \in E$، بی‌درنگ $y \in \overline{E}$ است. فرض کنید $y \notin E$. برای هر $h > 0$، نقطه‌ای مانند $x \in E$ با $y - h < x < y$ وجود دارد، وگرنه $y - h$ کران بالایی برای $E$ بود که با $y = \sup E$ تناقض دارد. پس هر همسایگی $y$ شامل $x \in E$ با $x \neq y$ است، یعنی $y \in E' \subseteq \overline{E}$. اگر $E$ بسته باشد، بنا بر قضیهٔ ۲.۲۷(ب) داریم $\overline{E} = E$؛ پس $y \in E$.
:::

این را با [[pitfall-supremum-vs-maximum|دام سوپریمم در برابر ماکسیمم]] بسنجید: $(a, b)$ دارای سوپریمم $b \notin (a, b)$ است، اما $b \in \overline{(a, b)} = [a, b]$. هرگاه $E \subseteq \mathbb{R}$ بسته، ناتهی و از بالا کران‌دار باشد، $\sup E$ قطعاً بزرگ‌ترین عضو واقعی $E$ است.:sidenote[تائو (۲۰۲۳، بخش ۹.۱، ص ۱۸۵ تا ۱۸۷) بستار را مستقیماً به نقاط چسبیده گره می‌زند و نشان می‌دهد برای هر زیرمجموعهٔ بسته و از بالا کران‌دار در R، سوپریمم همان ماکسیمم است.]

---

## ۴. سه‌گانهٔ مثال‌ها، آزمون تنش و بررسی عکس

| نقش | مجموعهٔ $E \subseteq \mathbb{R}$ | $\overline{E}$، $E^\circ$، $\partial E$ | درس کلیدی |
| :--- | :--- | :--- | :--- |
| **مثال استاندارد** | $E = (0, 1)$ | $\overline{E} = [0, 1]$، $E^\circ = (0, 1)$، $\partial E = \{0, 1\}$ | $\sup E = 1 \in \overline{E} \setminus E$ |
| **مثال مرزی** | $E = \{1, 2, 3\}$ | $\overline{E} = E$، $E^\circ = \emptyset$، $\partial E = E$ | نقطه‌های تنها با وجود $E' = \emptyset$ در بستارند |
| **شبهه‌مثال (نزدیک‌خطا)** | $E = \mathbb{Q} \cap (0, 1)$ | $\overline{E} = [0, 1]$، $E^\circ = \emptyset$، $\partial E = [0, 1]$ | $\sup E = 1$ با آنکه درون $E$ تهی است |

| تغییر در فرض | آیا حکم باقی می‌ماند؟ | دلیل |
| :--- | :--- | :--- |
| جایگزینی $\sup E$ در $\mathbb{R}$ با $\mathbb{Q}$ | نقض می‌شود | $E = \{q \in \mathbb{Q} : q^2 < 2\}$ در $\mathbb{Q}$ سوپریمم ندارد |
| حذف $E \neq \emptyset$ در قضیهٔ ۲.۲۸ | نقض می‌شود | مجموعهٔ $\emptyset$ در $\mathbb{R}$ سوپریمم ندارد |
| گرفتن $E$ بسته و کران‌دار در $X = \mathbb{R}$ | باقی می‌ماند | هر دو مقدار $\sup E$ و $\inf E$ در $E$ قرار می‌گیرند |

* **آیا عکس حکم درست است؟** قضیهٔ ۲.۲۷(ب) از پیش یک دوشرطی دقیق است ($E = \overline{E} \iff E$ بسته است). دربارهٔ قضیهٔ ۲.۲۸، اگر $y \in \overline{E}$ باشد آیا حتماً $y = \sup E$ است؟ **خیر** (مانند $y = 1/2 \in \overline{(0, 1)}$). اما اگر $y \in \overline{E}$ باشد و *کران بالای* $E$ نیز باشد، آنگاه قطعاً $y = \sup E$ است!

:::tip[تمرین‌های قابل حل تا اینجا]
با جمع‌بندی تعاریف باز و بسته، نقاط حدی، درون و بستار (`۲.۱۸ تا ۲.۲۸`)، اکنون همهٔ ابزارهای لازم برای حل تمرین‌های ۵ تا ۹ را در اختیار دارید: [[rudin-ch2-ex-05]]، [[rudin-ch2-ex-06]]، [[rudin-ch2-ex-07]]، [[rudin-ch2-ex-08]] و [[rudin-ch2-ex-09]].
:::

:::tip[جمع‌بندی ۳۰ ثانیه‌ای]
بستار $\overline{E} = E \cup E'$ کوچک‌ترین مجموعهٔ بستهٔ دربرگیرندهٔ $E$ است و همراه با درون $A^\circ$ و مرز $\partial A = \overline{A} \setminus A^\circ$ فضا را افراز می‌کند. در $\mathbb{R}$، سوپریمم $\sup E$ همواره در $\overline{E}$ قرار دارد و هرگاه $E$ بسته باشد، در خود $E$ جای می‌گیرد.
:::
