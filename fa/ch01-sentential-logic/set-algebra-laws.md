---
uid: MK-4KC9FE
kind: assertion
subtype: identity
slug: set-algebra-laws
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:ed00ce03f482"
translators:
  - "process:ai-translator/2.0"
title_fa: "قوانین جبر مجموعه‌ها"
title_en: "Laws of Set Algebra"
aliases: []
slogan_fa: "استخراج اتحادهای مجموعه‌ای از هم‌ارزی‌های منطق گزاره‌ای با تحلیل عضویت"
slogan_en: "Deriving set identities directly from logical equivalences via elementhood analysis"
msc_primary: '03E02'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: understand
bloom_knowledge: conceptual
dok: 2
verification_tier: L0_schema
sources:
  - velleman-3e#Sec1.4:p38-41
authors:
  - human:arsalan-dalvand
created: '2026-12-03T20:06:37Z'
updated: '2026-12-03T20:06:37Z'
rel_depends_sig:
  - set-intersection-union-and-difference
rel_requires:
  - set-intersection-union-and-difference
  - de-morgans-and-algebraic-logic-laws
tags:
  - جبر_مجموعه‌ها
  - اتحادهای_مجموعه‌ای
---

:::abstract[پیام محوری و شهود]
از آنجا که دو مجموعه دقیقاً هنگامی برابرند که عضوهای یکسانی داشته باشند، هر هم‌ارزی جبری در منطق گزاره‌ای (بنگرید به [[de-morgans-and-algebraic-logic-laws|قوانین دمورگان و جبر منطق]]) اتحادی متناظر برای مجموعه‌ها القا می‌کند. برگرداندن گزاره‌های عضویت به صورت منطقی، اثبات اتحادهای مجموعه‌ای را به زنجیره‌ای سرراست از هم‌ارزی‌های منطقی تبدیل می‌کند.
:::

---

## ۱. بیان صوری

:::theorem[اتحادهای پخش‌پذیری و تفاضل–اشتراک مجموعه‌ها]{#statement}
فرض کنید :hyp[$A$، $B$ و $C$ مجموعه‌هایی دلخواه باشند]{#H1}. آنگاه :goal[اتحادهای جبر مجموعه‌های زیر برقرارند]{#G} (وِلمن، بخش ۱.۴، صص ۳۹–۴۱) که به‌ترتیب قانون پخش‌پذیری اول، قانون پخش‌پذیری دوم و قانون دمورگان تفاضل نامیده می‌شوند:

$$
\begin{aligned}
A \cap (B \cup C) &= (A \cap B) \cup (A \cap C), \\
A \cup (B \cap C) &= (A \cup B) \cap (A \cup C), \\
A \setminus (B \cap C) &= (A \setminus B) \cup (A \setminus C).
\end{aligned}
$$
:::

---

## ۲. دامنهٔ اعتبار و روش‌های راستی‌آزمایی

* **اعتبار همگانی:** این اتحادها برای **همهٔ** مجموعه‌های $A$، $B$ و $C$ بدون هیچ فرض اضافی دربارهٔ مجزا بودن یا زیرمجموعه بودن برقرارند.
* **دو روش مکمل بررسی:** نمودارهای ون (بنگرید به [[venn-diagram-set-operations-lab|آزمایشگاه نمودار ون عملیات مجموعه‌ای]]) تا سه مجموعه را به‌صورت دیداری تأیید می‌کنند، اما برهان‌های عضویت با صورت منطقی، درستی اتحادها را به‌طور استوار برای همهٔ مجموعه‌ها اثبات می‌کنند.

---

## ۳. برهان صوری

:::proof[برهان با هم‌ارزی منطقی (وِلمن، بخش ۱.۴، صص ۳۹–۴۱)]{foldable}
برای قانون پخش‌پذیری اول، صورت منطقی عضویت را برای شیء دلخواه $x$ با به‌کارگیری تعریف اشتراک، تعریف اجتماع و قانون پخش‌پذیری عطف بر فصل بسط می‌دهیم (مثال ۱.۴.۴):

$$
\begin{aligned}
x \in A \cap (B \cup C)
  &\iff x \in A \land x \in (B \cup C) \\
  &\iff x \in A \land (x \in B \lor x \in C) \\
  &\iff (x \in A \land x \in B) \lor (x \in A \land x \in C) \\
  &\iff x \in (A \cap B) \lor x \in (A \cap C) \\
  &\iff x \in (A \cap B) \cup (A \cap C).
\end{aligned}
$$

چون دو مجموعه دقیقاً عضوهای یکسانی دارند، نتیجه می‌شود $A \cap (B \cup C) = (A \cap B) \cup (A \cap C)$. قانون پخش‌پذیری دوم نیز به‌طور کاملاً مشابه از پخش‌پذیری دوگانِ $\lor$ بر $\land$ به‌دست می‌آید.

برای اتحاد تفاضل، به‌ترتیب تعریف تفاضل و اشتراک، قانون دمورگان، قانون پخش‌پذیری و دوباره تعریف تفاضل و اجتماع را به‌کار می‌بریم:

$$
\begin{aligned}
x \in A \setminus (B \cap C)
  &\iff x \in A \land \neg(x \in B \land x \in C) \\
  &\iff x \in A \land (x \notin B \lor x \notin C) \\
  &\iff (x \in A \land x \notin B) \lor (x \in A \land x \notin C) \\
  &\iff (x \in A \setminus B) \lor (x \in A \setminus C) \\
  &\iff x \in (A \setminus B) \cup (A \setminus C).
\end{aligned}
$$

بنابراین $A \setminus (B \cap C) = (A \setminus B) \cup (A \setminus C)$. $\blacksquare$
:::
