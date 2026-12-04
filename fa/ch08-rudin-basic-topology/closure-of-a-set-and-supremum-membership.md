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
source_hash: "sha256:8d94cab31054"
translators:
  - "process:ai-translator/2.0"
title_fa: ۲.۲۶–۲.۲۸ — بستار مجموعه و عضویت سوپریمم در بستار
title_en: 2.26–2.28 — Closure of a Set and Supremum Membership
aliases:
  - بستار مجموعه
  - عضویت سوپریمم در بستار
slogan_fa: بستار هر مجموعه کوچک‌ترین مجموعهٔ بستهٔ دربرگیرندهٔ آن است و سوپریمم مجموعهٔ کران‌دار از بالا در بستار آن قرار دارد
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
authors:
  - human:arsalan-dalvand
created: '2026-12-03T23:03:30Z'
updated: '2026-12-03T23:03:30Z'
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
افزودن همهٔ نقاط حدی $E'$ به زیرمجموعهٔ $E$، **بستار** (closure؛ در ترجمهٔ عالم‌زاده «بست») آن یعنی $\overline{E} = E \cup E'$ را می‌سازد. رودین ثابت می‌کند که همین یک گام کار را تمام می‌کند: $\overline{E}$ بسته و کوچک‌ترین مجموعهٔ بستهٔ دربرگیرندهٔ $E$ است. در $\mathbb{R}$، این امر تام بودن ترتیبی را مستقیماً به توپولوژی پیوند می‌دهد: سوپریمم هر مجموعهٔ ناتهیِ از بالا کران‌دار در بستار آن و در صورت بسته بودن، در خود مجموعه است.
:::

---

## ۱. تعریف بستار و قضیهٔ کمینه‌بودن (رودین ۲.۲۶–۲.۲۷)

:::definition[بستار یک مجموعه]{#definition}
(رودین ۲.۲۶، ص ۳۵.) اگر $X$ یک فضای متری، $E \subseteq X$ و $E'$ مجموعهٔ همهٔ نقاط حدی $E$ در $X$ باشد، آنگاه :cloze[بستار]{hint="اجتماع E و نقاط حدی آن"} مجموعهٔ $E$ چنین تعریف می‌شود:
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
**(الف)** اگر $p \in X$ و $p \notin \overline{E}$، آنگاه $p$ نه عضوی از $E$ است و نه نقطهٔ حدی $E$. پس $p$ همسایگی‌ای مانند $N$ دارد که $E$ را قطع نمی‌کند. چون $N$ باز است (قضیهٔ ۲.۱۹)، هر نقطهٔ $q \in N$ همسایگی‌ای مانند $M \subseteq N$ مجزا از $E$ دارد؛ پس $q \notin E'$ نیز هست و در نتیجه $N \cap \overline{E} = \emptyset$. بنابراین متمم $\overline{E}$ باز و در نتیجه $\overline{E}$ بسته است (قضیهٔ ۲.۲۳).

**(ب)** اگر $E = \overline{E}$، بنا بر (الف) مجموعهٔ $E$ بسته است. برعکس، اگر $E$ بسته باشد، بنا بر تعریف‌های ۲.۱۸(ت) و ۲.۲۶ داریم $E' \subseteq E$ و در نتیجه $\overline{E} = E$.

**(پ)** اگر $F$ بسته باشد و $F \supseteq E$، آنگاه هر نقطهٔ حدی $E$ نقطهٔ حدی $F$ نیز هست؛ پس $F \supseteq F' \supseteq E'$ و در نتیجه $F \supseteq E \cup E' = \overline{E}$.
:::

:::remark[توضیح برگمن دربارهٔ بند الف]{foldable}
*یادداشت تکمیلی (برگمن، اصلاحات ص ۳۵):* متن فشردهٔ رودین مستقیماً از «$p$ همسایگی‌ای مجزا از $E$ دارد» به «$(\overline{E})^c$ باز است» می‌پرد. چنان‌که در برهان بالا (یا با استدلال هم‌ارز نقطهٔ حدی برگمن) گسترده شد، قضیهٔ ۲.۱۹ تضمین می‌کند همسایگی بازِ مجزا از $E$ به‌طور خودکار از $E'$ نیز مجزا است.
:::

---

## ۲. عضویت سوپریمم در بستار (رودین ۲.۲۸)

:::theorem[قرار گرفتن سوپریمم در بستار]{#theorem-2-28}
(قضیهٔ ۲.۲۸ رودین، ص ۳۵.) فرض کنید :hyp[$E$ مجموعه‌ای ناتهی و از بالا کران‌دار از اعداد حقیقی باشد]{#H2} و $y = \sup E$. آنگاه :goal[$y \in \overline{E}$ و در نتیجه اگر $E$ بسته باشد، $y \in E$]{#G4}.
:::

:::proof[برهان قضیهٔ ۲.۲۸ رودین]{foldable}
اگر $y \in E$، بی‌درنگ داریم $y \in \overline{E}$.

فرض کنید $y \notin E$. برای هر $h > 0$ نقطه‌ای مانند $x \in E$ وجود دارد به طوری که $y - h < x < y$؛ وگرنه $y - h$ کران بالایی برای $E$ می‌شد که با $y = \sup E$ تناقض دارد. پس هر همسایگی $y$ شامل نقطه‌ای مانند $x \in E$ با $x \neq y$ است، یعنی $y$ نقطهٔ حدی $E$ است. بنابراین $y \in \overline{E}$.

اگر $E$ بسته باشد، بنا بر قضیهٔ ۲.۲۷(ب) داریم $\overline{E} = E$ و در نتیجه $y \in E$.
:::

این نتیجه را با [[pitfall-supremum-vs-maximum|دام سوپریمم در برابر ماکسیمم]] مقایسه کنید: قطعهٔ $(a, b)$ دارای سوپریمم $b \notin (a, b)$ است، اما $b \in \overline{(a, b)} = [a, b]$. هنگامی که $E \subseteq \mathbb{R}$ بسته، ناتهی و از بالا کران‌دار باشد، $\sup E$ تضمین‌شده بزرگ‌ترین عضو (ماکسیمم) واقعی $E$ است.

:::tip[تمرین‌های قابل حل تا اینجا]
با جمع‌بندی تعاریف باز و بسته، نقاط حدی، درون و بستار (`۲.۱۸ تا ۲.۲۸`)، اکنون همهٔ ابزارهای لازم برای حل تمرین‌های ۵ تا ۹ را در اختیار دارید: [[rudin-ch2-ex-05]]، [[rudin-ch2-ex-06]]، [[rudin-ch2-ex-07]]، [[rudin-ch2-ex-08]] و [[rudin-ch2-ex-09]].
:::
