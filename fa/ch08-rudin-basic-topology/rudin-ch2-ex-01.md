---
uid: MK-VC0KHQ
kind: problem
subtype: university_proof
slug: rudin-ch2-ex-01
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:8e3e4c0808a6"
translators:
  - "process:ai-translator/2.0"
title_fa: 'تمرین ۲.۱ رودین — زیرمجموعه بودن مجموعهٔ تهی برای هر مجموعه'
title_en: 'Rudin Exercise 2.1 — The Empty Set Is a Subset of Every Set'
aliases:
  - تمرین ۱ فصل ۲ رودین
slogan_fa: 'مجموعهٔ تهی به صورت تهی (بی‌موضوع) زیرمجموعهٔ هر مجموعهٔ دلخواه است'
slogan_en: 'The empty set is vacuously a subset of every set.'
msc_primary: '03E20'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: understand
bloom_knowledge: procedural
dok: 2
answer_type: proof
sources:
  - 'rudin-pma-3e#Ch2.Ex1:p43'
authors:
  - 'human:arsalan-dalvand'
created: '2026-12-04T15:15:00Z'
updated: '2026-12-04T15:15:00Z'
rel_requires:
  - subset-and-set-equality
  - pitfall-vacuous-truth
rel_uses_technique:
  - strategy-proving-universal-goals
  - strategy-reexpressing-negations-and-contradiction
tags:
  - مجموعه_تهی
  - زیرمجموعه
  - درستی_تهی
  - نظریه_مجموعه_ها
  - رودین
---

:::question[تمرین ۲.۱ — زیرمجموعه بودن مجموعهٔ تهی برای هر مجموعه]{#problem}
ثابت کنید :goal[مجموعهٔ تهی زیرمجموعهٔ هر مجموعه است]{#G}.
:::

:::hint[راهنمایی ۱: صورت‌بندی و چیدمان]{#tier-1 tier=1 foldable}
تعریف سوریِ شمول مجموعه‌ها را باز کنید ([[subset-and-set-equality|زیرمجموعه و برابری مجموعه‌ها]]). برای یک مجموعهٔ دلخواه $A$، گزارهٔ $\emptyset \subseteq A$ به استلزام دارای سور عمومی $\forall x\,(x \in \emptyset \to x \in A)$ ترجمه می‌شود.
:::

:::hint[راهنمایی ۲: ایدهٔ کلیدی و ابزارها]{#tier-2 tier=2 foldable}
هنگامی که مقدمِ $P$ در گزارهٔ شرطی $P \to Q$ همواره نادرست باشد، ارزش راستی شرطی چگونه است ([[conditional-connective|رابط شرطی]]، [[pitfall-vacuous-truth|دام درستی تهی]])؟ همچنین می‌توانید نقیض $\emptyset \subseteq A$ را بنویسید و در پی عضوی در $\emptyset$ بگردید ([[strategy-reexpressing-negations-and-contradiction|برهان خلف]]).
:::

:::hint[راهنمایی ۳: اسکلت برهان]{#tier-3 tier=3 foldable}
1. یک مجموعهٔ دلخواه $A$ را ثابت بگیرید ([[strategy-proving-universal-goals|اثبات هدف‌های سور عمومی]]).
2. به طور مستقیم $\forall x\,(x \in \emptyset \to x \in A)$ را با درستیِ تهی (بی‌موضوع) بررسی کنید، زیرا $x \in \emptyset$ برای هر $x$ نادرست است.
3. صورت هم‌ارز را با برهان خلف وارسی کنید: اگر $\emptyset \not\subseteq A$ بود، عضوی مانند $x \in \emptyset$ با $x \notin A$ وجود می‌داشت که با تعریف $\emptyset$ در تناقض است.
:::

:::::solution[راه‌حل کامل و استوار]{#solution foldable}

:::tip[جرقهٔ کلیدی]
شمول $\emptyset \subseteq A$ یعنی «هر عضو $\emptyset$ در $A$ جای دارد». از آنجا که $\emptyset$ هیچ عضوی ندارد، هیچ مثال نقضی برای این استلزام وجود ندارد و حکم به صورت تهی برقرار است.
:::

::::proof[برهان مستقیم با درستی تهی و بررسی از راه برهان خلف]

:::step[گام ۱: باز کردن هدف برای یک مجموعهٔ دلخواه]{cites="subset-and-set-equality,strategy-proving-universal-goals"}
فرض کنید $A$ یک مجموعهٔ دلخواه باشد. بنا بر تعریف زیرمجموعه ([[subset-and-set-equality|زیرمجموعه و برابری مجموعه‌ها]])، رابطهٔ $\emptyset \subseteq A$ برقرار است اگر و تنها اگر
$$
\forall x\, (x \in \emptyset \implies x \in A).
$$
یک شیء دلخواه $x$ را در دامنهٔ سخن در نظر می‌گیریم.
:::

:::step[گام ۲: اثبات درستی تهیِ استلزام]{cites="conditional-connective,pitfall-vacuous-truth"}
بنا بر ویژگی تعریف‌کنندهٔ مجموعهٔ تهی $\emptyset$، این مجموعه هیچ عضوی ندارد؛ پس گزارهٔ $x \in \emptyset$ برای هر $x$ ارزش راستی نادرست دارد. یک گزارهٔ شرطی $P \to Q$ که مقدمِ $P$ آن نادرست باشد، صرف‌نظر از ارزش راستیِ $Q$ درست است ([[conditional-connective|رابط شرطی]]). بنابراین $x \in \emptyset \implies x \in A$ برای هر $x$ به صورت تهی (بی‌موضوع) درست است و نتیجه می‌شود $\emptyset \subseteq A$.
:::

:::step[گام ۳: وارسی هم‌ارز با برهان خلف]{proves="G" cites="strategy-reexpressing-negations-and-contradiction"}
به طور هم‌ارز، به برهان خلف فرض می‌کنیم $\emptyset \not\subseteq A$ باشد. با نفی کردن گزارهٔ سوردار $\forall x\,(x \in \emptyset \to x \in A)$، عضوی مانند $x$ وجود دارد به طوری که $x \in \emptyset$ و $x \notin A$. به طور خاص، $x \in \emptyset$ است که با بی‌عضو بودن $\emptyset$ تناقض دارد. بنابراین برای هر مجموعهٔ $A$ داریم $\emptyset \subseteq A$ و ($G$) ثابت می‌شود. $\blacksquare$
:::

::::

:::::

:::pitfall[خطاهای رایج و حالت‌های مرزی]
1. **اشتباه گرفتن $\emptyset \subseteq A$ با $\emptyset \in A$:** رابطهٔ $\emptyset \subseteq A$ برای **هر** مجموعهٔ $A$ (از جمله $A = \emptyset$) برقرار است. اما عضویت $\emptyset \in A$ تنها وقتی درست است که $\emptyset$ صریحاً یکی از اعضای $A$ باشد. برای نمونه، $\emptyset \subseteq \{1, 2\}$ درست و $\emptyset \in \{1, 2\}$ نادرست است، ولی $\emptyset \in \{\emptyset\}$ و $\emptyset \subseteq \{\emptyset\}$ هر دو درستند.
2. **پنداشتن نادرستی $\emptyset \subseteq \emptyset$:** قرار دادن $A = \emptyset$ رابطهٔ $\emptyset \subseteq \emptyset$ را می‌دهد که هم به سبب زیرمجموعه بودن هر مجموعه برای خودش و هم بنا بر استلزام تهیِ بالا درست است.
3. **یکسان پنداشتن $\emptyset$ و $\{\emptyset\}$:** مجموعهٔ $\emptyset$ دارای $0$ عضو است، حال آنکه $\{\emptyset\}$ دارای $1$ عضو (یعنی خودِ $\emptyset$) است. بنابراین $\{\emptyset\} \subseteq \{1, 2\}$ نادرست است، زیرا $\emptyset \notin \{1, 2\}$.
:::

:::remark[نگرش کلان و پیوندها]
این نتیجه همچنین **یکتایی** مجموعهٔ تهی را تضمین می‌کند: اگر $\emptyset_1$ و $\emptyset_2$ هر دو مجموعه‌هایی بی‌عضو باشند، آنگاه $\emptyset_1 \subseteq \emptyset_2$ و $\emptyset_2 \subseteq \emptyset_1$ برقرار است و بنا بر اصل موضوع گسترش ([[axiom-of-extension|اصل موضوع گسترش]]) داریم $\emptyset_1 = \emptyset_2$. بنابراین در مشبکهٔ زیرمجموعه‌های $\mathcal{P}(A)$، مجموعهٔ $\emptyset$ یگانه عضو کوچک‌ترین تحت رابطهٔ $\subseteq$ است.
:::
