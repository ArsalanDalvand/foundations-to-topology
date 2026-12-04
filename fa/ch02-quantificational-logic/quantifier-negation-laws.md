---
uid: MK-Y6P2HV
kind: assertion
subtype: identity
slug: quantifier-negation-laws
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:921241110630"
translators:
  - "process:ai-translator/2.0"
title_fa: قوانین نقیض سورها
title_en: Quantifier Negation Laws
aliases: []
slogan_fa: 'تبدیل نقیض یک سور به سور دوگان آن همراه با نقیض گزاره‌نمای درونی'
slogan_en: 'Pushing negation across a quantifier flips it to its dual quantifier'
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
  - velleman-3e#Sec2.2:p68-70
  - velleman-3e#Sec2.2:p73-74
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
  - logical-equivalence
  - de-morgans-and-algebraic-logic-laws
  - conditional-laws
tags:
  - منطق_سوری
  - نقیض_سور
  - هم‌ارزی_منطقی
  - quantificational-logic
  - quantifier-negation
  - logical-equivalence
---

:::abstract[پیام اصلی و شهود]
در برهان‌های ریاضی، کار با گزاره‌های منفی پس از بازنویسی آن‌ها به صورت ایجابی بسیار آسان‌تر می‌شود. **قوانین نقیض سورها** (quantifier negation laws) برای $\forall$ و $\exists$ همان نقشی را ایفا می‌کنند که قوانین دمورگان برای $\land$ و $\lor$ دارند: عبور دادن $\neg$ از یک سور، $\forall$ را به $\exists$ و $\exists$ را به $\forall$ تبدیل می‌کند و دامنه‌های مقید را دست‌نخورده نگه می‌دارد (وِلمن، §۲.۲، ص ۶۸–۷۰، ۷۳).
:::

---

## ۱. بیان رسمی

:::theorem[قوانین نقیض سورها]{#statement}
برای هر :hyp[گزاره‌نمای $P(x)$ روی دامنهٔ سخن $U$]{#H1} و هر :hyp[زیرمجموعهٔ $A \subseteq U$]{#H2}، :goal[هم‌ارزی‌های منطقی]{#G} زیر برقرارند (وِلمن، §۲.۲، ص ۶۸، ۷۳):

$$
\begin{aligned}
\neg \exists x\, P(x) &\equiv \forall x\, \neg P(x), &
\neg \forall x\, P(x) &\equiv \exists x\, \neg P(x), \\
\neg \forall x \in A\, P(x) &\equiv \exists x \in A\, \neg P(x), &
\neg \exists x \in A\, P(x) &\equiv \forall x \in A\, \neg P(x).
\end{aligned}
$$
:::

---

## ۲. توجیه معنایی و استنتاج صورت مقید (وِلمن، ص ۶۸، ۷۳)

:::proof[توجیه معنایی و نفی سور عمومی مقید]{foldable}
در حالت نامقید، گزارهٔ $\neg \exists x\, P(x)$ بیان می‌کند که هیچ $x \in U$ گزاره‌نمای $P(x)$ را درست نمی‌کند؛ این دقیقاً به معنای آن است که هر $x \in U$ گزاره‌نمای $P(x)$ را نادرست می‌کند، یعنی $\forall x\, \neg P(x)$. به‌طور مشابه، $\neg \forall x\, P(x)$ بیان می‌کند که $P(x)$ برای همهٔ $x \in U$ برقرار نیست؛ پس دست‌کم یک $x \in U$ وجود دارد که برای آن $P(x)$ نادرست است، یعنی $\exists x\, \neg P(x)$ (وِلمن، ص ۶۸).

برای اثبات قانون نقیض سور عمومی مقید، به‌ترتیب نماد اختصاری سور مقید را باز می‌کنیم، قانون نقیض سور را به‌کار می‌بریم، سپس با اعمال [[conditional-laws|قوانین گزارهٔ شرطی]] و [[de-morgans-and-algebraic-logic-laws|قانون دمورگان]] دوباره به نماد اختصاری بازمی‌گردیم (وِلمن، ص ۷۳):

$$
\begin{aligned}
\neg \forall x \in A\, P(x)
&\equiv \neg \forall x\,(x \in A \to P(x)) \\
&\equiv \exists x\,\neg(x \in A \to P(x)) \\
&\equiv \exists x\,\neg(x \notin A \lor P(x)) \\
&\equiv \exists x\,(x \in A \land \neg P(x)) \\
&\equiv \exists x \in A\,\neg P(x).
\end{aligned}
$$
:::

---

## ۳. نمونه‌های حل‌شدهٔ نفی کردن (وِلمن، مثال ۲.۲.۱ و ص ۷۰، ص ۶۸–۷۰)

1. **نفی کردن $A \subseteq B$ (مثال ۲.۲.۱(۱)):** چون $A \subseteq B$ به معنای $\forall x\,(x \in A \to x \in B)$ است، داریم:
   $$
   \begin{aligned}
   \neg \forall x\,(x \in A \to x \in B)
   &\equiv \exists x\,\neg(x \in A \to x \in B) \\
   &\equiv \exists x\,\neg(x \notin A \lor x \in B)
   \equiv \exists x\,(x \in A \land x \notin B).
   \end{aligned}
   $$
   بنابراین $A \not\subseteq B$ به این معناست که عضوی در $A$ وجود دارد که در $B$ نیست.
2. **نفی کردن یک گزاره با سورهای تودرتو (مثال ۲.۲.۱(۲)):** جملهٔ «هرکس خویشاوندی دارد که او را دوست ندارد» به صورت $\forall x \exists y\,(R(x, y) \land \neg L(x, y))$ نوشته می‌شود. نفی گام‌به‌گام آن $\exists x \forall y\,(R(x, y) \to L(x, y))$ را می‌دهد: «کسی وجود دارد که همهٔ خویشاوندان خود را دوست دارد.»
3. **بازنویسی یک شرطی به صورت نقیض سور وجودی (ص ۷۰):** هم‌ارزی $\forall x\,(L(p, x) \to \neg L(s, x)) \equiv \neg \exists x\,(L(p, x) \land L(s, x))$ نشان می‌دهد که «هرکس را پاتریشیا دوست دارد، سو دوست ندارد» هم‌ارز است با «هیچ‌کس هم‌زمان مورد علاقهٔ پاتریشیا و سو نیست».
4. **آزمون درستیِ تهی (ص ۷۳):** هم‌ارزی $\forall x \in A\, P(x) \equiv \neg\neg \forall x \in A\, P(x) \equiv \neg \exists x \in A\,\neg P(x)$ نشان می‌دهد که هرگاه $A = \emptyset$ باشد، این گزاره به‌طور خودکار درست است.
