---
uid: MK-E88G6E
kind: assertion
subtype: identity
slug: quantifier-distribution-laws
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:7aaf2d63e49b"
translators:
  - "process:ai-translator/2.0"
title_fa: قوانین پخش‌پذیری سورها
title_en: Quantifier Distribution Laws
aliases: []
slogan_fa: 'پخش‌پذیری سور عمومی روی عطف و شکست پخش‌پذیری سور وجودی روی عطف'
slogan_en: 'Universal quantification distributes over conjunction, while existential quantification does not'
msc_primary: '03B10'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: apply
bloom_knowledge: procedural
dok: 2
verification_tier: L0_schema
sources:
  - velleman-3e#Sec2.2:p74-75
authors:
  - human:arsalan-dalvand
created: '2026-12-03T20:26:09Z'
updated: '2026-12-03T20:26:09Z'
rel_depends_sig:
  - universal-quantifier
  - existential-quantifier
  - logical-equivalence
rel_requires:
  - universal-quantifier
  - existential-quantifier
  - quantifier-negation-laws
tags:
  - منطق_سوری
  - پخش‌پذیری_سور
  - هم‌ارزی_منطقی
  - quantificational-logic
  - quantifier-distribution
  - logical-equivalence
---

:::abstract[پیام اصلی و شهود]
برخلاف رابط‌های منطقی گزاره‌ای، هم‌ارزی‌های سوری را نمی‌توان با جدول ارزش آزمود؛ بنابراین هنگام بررسی **پخش‌پذیری سور** (quantifier distribution) روی یک رابط منطقی باید دقت کرد. سور عمومی به‌نحو تمیزی روی عطف پخش می‌شود—که مستقیماً روش اثبات برابری مجموعه‌ها با شمول دوطرفه را توجیه می‌کند—اما پخش سور وجودی روی عطف شکست می‌خورد، زیرا دو شاهدِ جداگانه الزاماً بر هم منطبق نیستند (وِلمن، §۲.۲، ص ۷۴–۷۵).
:::

---

## ۱. بیان رسمی

:::theorem[پخش‌پذیری سور عمومی روی عطف]{#statement}
برای هر دو :hyp[گزاره‌نمای $P(x)$ و $Q(x)$ روی دامنهٔ سخن $U$]{#H1}، سور عمومی :goal[روی عطف پخش می‌شود]{#G} (وِلمن، §۲.۲، ص ۷۴):

$$
\forall x\,(P(x) \land Q(x)) \equiv \forall x\, P(x) \land \forall x\, Q(x).
$$
:::

---

## ۲. مرز اعتبار: چرا $\exists$ روی $\land$ پخش نمی‌شود (وِلمن، ص ۷۴–۷۵)

هم‌ارزی مشابه برای سور وجودی **برقرار نیست**:

$$
\exists x\,(P(x) \land Q(x)) \not\equiv \exists x\, P(x) \land \exists x\, Q(x).
$$

* **مثال نقض شهودی (وِلمن، ص ۷۴):** فرض کنید $E(x)$ به معنای «$x$ چشمانی درخشان دارد» و $T(x)$ به معنای «$x$ دمی پرپشت دارد» باشد. آنگاه $\exists x\,(E(x) \land T(x))$ ادعا می‌کند که یک فرد *هر دو* ویژگی را با هم دارد، اما $\exists x\, E(x) \land \exists x\, T(x)$ اجازه می‌دهد فرد چشم‌درخشان و فرد دم‌پرپشت دو موجودِ متفاوت باشند.
* **تفکیک با مجموعهٔ درستی (وِلمن، ص ۷۴–۷۵):** قرار دهید $A = \{x \in U \mid E(x)\}$ و $B = \{x \in U \mid T(x)\}$. آنگاه $\exists x\, E(x) \land \exists x\, T(x)$ بیانگر $A \neq \emptyset \land B \neq \emptyset$ است، در حالی که $\exists x\,(E(x) \land T(x))$ بیانگر $A \cap B \neq \emptyset$ است (یعنی $A$ و $B$ مجزا نیستند). بنگرید به [[pitfall-quantifier-traps|دام‌های رایج در سورها]].

---

## ۳. توجیه و کاربرد در برابری مجموعه‌ها (وِلمن، ص ۷۴–۷۵)

:::proof[توجیه شهودی و کاربرد در برابری مجموعه‌ها]{foldable}
گفتن «همه چشم‌درخشان و دم‌پرپشت‌اند» ($\forall x\,(E(x) \land T(x))$) دقیقاً هم‌معنای این است که «همه چشم‌درخشان‌اند و نیز همه دم‌پرپشت‌اند» ($\forall x\, E(x) \land \forall x\, T(x)$)، زیرا هر دو حکم می‌کنند که هر عضو $x \in U$ در هر دو مجموعهٔ درستی قرار داشته باشد (وِلمن، ص ۷۴).

به عنوان کاربرد مستقیم، برای هر دو مجموعهٔ $A$ و $B$، برابری $A = B$ به معنای $\forall x\,(x \in A \leftrightarrow x \in B)$ است. با باز کردن [[biconditional-connective|رابط دوشرطی]] و اعمال پخش‌پذیری سور عمومی روی عطف به‌دست می‌آوریم (وِلمن، ص ۷۵):

$$
\begin{aligned}
A = B
&\iff \forall x\,(x \in A \leftrightarrow x \in B) \\
&\iff \forall x\,\bigl((x \in A \to x \in B) \land (x \in B \to x \in A)\bigr) \\
&\iff \forall x\,(x \in A \to x \in B) \land \forall x\,(x \in B \to x \in A) \\
&\iff A \subseteq B \land B \subseteq A.
\end{aligned}
$$
:::
