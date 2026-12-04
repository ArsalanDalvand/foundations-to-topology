---
uid: MK-83N402
kind: assertion
subtype: theorem
slug: well-ordering-principle
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:5f76d84bf372"
translators:
  - "process:ai-translator/2.0"
title_fa: "اصل خوش‌ترتیبی"
title_en: "Well-Ordering Principle"
aliases: []
slogan_fa: "هر زیرمجموعهٔ ناتهی از اعداد طبیعی دارای کوچک‌ترین عضو است"
slogan_en: "Every nonempty subset of the natural numbers has a smallest element"
msc_primary: '03B10'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: understand
bloom_knowledge: conceptual
dok: 3
verification_tier: L0_schema
sources:
  - velleman-3e#Sec6.4:p309-311
authors:
  - human:arsalan-dalvand
created: '2026-12-03T20:50:22Z'
updated: '2026-12-03T20:50:22Z'
rel_requires:
  - strategy-strong-induction
  - strategy-reexpressing-negations-and-contradiction
tags:
  - اصل_خوش‌ترتیبی
  - استقرای_قوی
  - قضیه
---

:::abstract[پیام محوری و شهود]
**اصل خوش‌ترتیبی** (well-ordering principle) ویژگی ترتیبیِ بنیادینی از اعداد صحیح نامنفی $\mathbb{N}_0$ (و اعداد صحیح مثبت $\mathbb{N}$) را بیان می‌کند: هیچ زیرمجموعهٔ ناتهی نمی‌تواند تا بی‌نهایت نزول کند. وِلمن این اصل را مستقیماً از [[strategy-strong-induction|راهبرد استقرای قوی]] با **برهان به عکس نقیض** (proof by contrapositive) اثبات می‌کند و سپس در برهان‌های خلف برای گزینش یک **مثال نقض** (counterexample) مینیمال به کار می‌برد (وِلمن §۶.۴، قضیهٔ ۶.۴.۴، ص ۳۰۹).
:::

---

## ۱. بیان کانونی

با پایبندی به قرارداد قفل‌شدهٔ دوره (قرارداد اعداد طبیعی مثبت در [[theory-foundations-to-topology|نظریهٔ مبانی تا توپولوژی]])، نماد $\mathbb{N}_0 = \{0, 1, 2, \dots\}$ را برای اعداد طبیعی به روایت وِلمن و $\mathbb{N} = \{1, 2, 3, \dots\}$ را برای اعداد صحیح مثبت به کار می‌بریم.

:::theorem[اصل خوش‌ترتیبی (قضیهٔ ۶.۴.۴ وِلمن)]{#statement}
فرض کنید :hyp[$S \subseteq \mathbb{N}_0$]{#H1} و :hyp[$S \neq \emptyset$]{#H2}. آنگاه :goal[$S$ دارای کوچک‌ترین عضو است]{#G}:

$$
\exists m \in S\,\forall x \in S\,(m \le x).
$$
:::

از آنجا که $\mathbb{N} = \{1, 2, 3, \dots\} \subseteq \mathbb{N}_0$، دقیقاً همین نتیجه برای هر زیرمجموعهٔ ناتهی $S \subseteq \mathbb{N}$ نیز برقرار است (وِلمن در قضیهٔ ۶.۴.۵، ص ۳۱۰، مستقیماً آن را بر $S \subseteq \mathbb{Z}^+ = \mathbb{N}$ اعمال می‌کند).

---

## ۲. تحلیل مرزی و ضرورت فرض‌ها

* **وضعیت عکس قضیه:** اگر مجموعهٔ $S \subseteq \mathbb{N}_0$ دارای **کوچک‌ترین عضو** (smallest element) $m \in S$ باشد، آنگاه دست‌کم عضو $m$ را در بر دارد و بنابراین $S \neq \emptyset$. ازاین‌جهت، برای زیرمجموعه‌های $\mathbb{N}_0$ (یا $\mathbb{N}$)، داشتن کوچک‌ترین عضو با ناتهی بودن هم‌ارز است.
* **ضرورت `#H2` ($S \neq \emptyset$):** مجموعهٔ تهی $\emptyset \subseteq \mathbb{N}_0$ هیچ عضوی ندارد و در نتیجه کوچک‌ترین عضوی نیز ندارد.
* **ضرورت `#H1` ($S \subseteq \mathbb{N}_0$):** این اصل در $\mathbb{Z}$ (خود $\mathbb{Z}$ کوچک‌ترین عضو ندارد) و در اعداد گویای مثبت $\mathbb{Q}^+ = \{q \in \mathbb{Q} \mid q > 0\}$ (برای هر $q \in \mathbb{Q}^+$، عدد $q/2 \in \mathbb{Q}^+$ اکیداً کوچک‌تر است) برقرار نیست.

---

## ۳. پیوند با استقرای قوی و برهان صوری

در بخش ۶.۴ وِلمن (ص ۳۰۹)، اصل خوش‌ترتیبی از [[strategy-strong-induction|راهبرد استقرای قوی]] به کمک **برهان به عکس نقیض** ([[strategy-proof-by-contrapositive|راهبرد برهان به عکس نقیض]]) اثبات می‌شود: فرض می‌کنیم $S \subseteq \mathbb{N}_0$ کوچک‌ترین عضو ندارد و با نشان دادن $\forall n \in \mathbb{N}_0\,(n \notin S)$ به روش استقرای قوی، اثبات می‌کنیم $S = \emptyset$.

:::proof[برهان اصل خوش‌ترتیبی (قضیهٔ ۶.۴.۴ وِلمن)]{foldable}
فرض کنید $S \subseteq \mathbb{N}_0$ و $S$ کوچک‌ترین عضو نداشته باشد. نشان می‌دهیم $\forall n \in \mathbb{N}_0\,(n \notin S)$ تا $S = \emptyset$ نتیجه شود؛ آنگاه به عکس نقیض، اگر $S \neq \emptyset$، آنگاه $S$ باید کوچک‌ترین عضو داشته باشد.

برای اثبات $\forall n \in \mathbb{N}_0\,(n \notin S)$ از استقرای قوی استفاده می‌کنیم. فرض کنید $n \in \mathbb{N}_0$ دلخواه باشد و $\forall k < n\,(k \notin S)$ برقرار باشد. اگر $n \in S$ بود، آنگاه $n$ کوچک‌ترین عضو $S$ می‌شد که با فرض نداشتن کوچک‌ترین عضو در $S$ در تناقض است. بنابراین $n \notin S$. $\blacksquare$
:::

در عمل، بسیاری از برهان‌هایی که می‌توان با استقرای قوی نوشت، در قالب **برهان خلف** ([[strategy-reexpressing-negations-and-contradiction|راهبرد بازبیان نقیض‌ها و برهان خلف]]) با اصل خوش‌ترتیبی فشرده‌تر بیان می‌شوند: مجموعهٔ $S \subseteq \mathbb{N}$ مثال‌های نقض را می‌سازیم، کوچک‌ترین عضو آن را برمی‌گزینیم و عضوی اکیداً کوچک‌تر در $S$ می‌سازیم (بنگرید به قضیهٔ ۶.۴.۵ در [[strong-induction-worked-examples|مثال‌های حل‌شدهٔ استقرای قوی و خوش‌ترتیبی]]).
