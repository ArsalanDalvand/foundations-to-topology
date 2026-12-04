---
uid: MK-6KPW1Y
kind: concept
subtype: structure
slug: union-and-intersection-of-a-family
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:f884c830c40c"
translators:
  - "process:ai-translator/2.0"
title_fa: اجتماع و اشتراک یک خانواده از مجموعه‌ها
title_en: Union and Intersection of a Family of Sets
aliases: []
slogan_fa: 'تعمیم اشتراک و اجتماع دو مجموعه به یک خانوادهٔ دلخواه از مجموعه‌ها با سورهای عمومی و وجودی'
slogan_en: 'Generalizing binary intersection and union to arbitrary families of sets via universal and existential quantifiers'
msc_primary: '03E02'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: understand
bloom_knowledge: conceptual
dok: 2
sources:
  - velleman-3e#Sec2.3:p79-84
authors:
  - human:arsalan-dalvand
created: '2026-12-03T20:26:09Z'
updated: '2026-12-03T20:26:09Z'
rel_requires:
  - universal-quantifier
  - existential-quantifier
  - set-intersection-union-and-difference
tags:
  - منطق_سوری
  - نظریه_مجموعه‌ها
  - خانواده_مجموعه‌ها
  - quantificational-logic
  - set-theory
  - family-of-sets
---

:::abstract[انگیزه و شهود]
عملگرهای دوتایی در [[set-intersection-union-and-difference|اشتراک، اجتماع و تفاضل مجموعه‌ها]] هر بار تنها دو مجموعه را ترکیب می‌کنند. هنگامی که یک **خانواده از مجموعه‌ها** (family of sets) مانند $\mathcal{F}$ در اختیار داریم (یعنی مجموعه‌ای که همهٔ اعضای آن خود مجموعه هستند؛ وِلمن، §۲.۳، ص ۷۹)، [[universal-quantifier|سور عمومی]] و [[existential-quantifier|سور وجودی]] به ما امکان می‌دهند اشتراک یا اجتماع همهٔ مجموعه‌های عضو $\mathcal{F}$ را یک‌جا تعریف کنیم.
:::

---

## ۱. تعریف رسمی

:::definition[اشتراک و اجتماع یک خانواده از مجموعه‌ها]{#definition}
فرض کنید $\mathcal{F}$ خانواده‌ای از مجموعه‌ها باشد (وِلمن، §۲.۳ تعریف ۲.۳.۵، ص ۸۲). :cloze[اشتراک]{hint="اعضای مشترک در تمام مجموعه‌های F"} $\bigcap \mathcal{F}$ و :cloze[اجتماع]{hint="اعضایی که دست‌کم به یکی از مجموعه‌های F تعلق دارند"} $\bigcup \mathcal{F}$ به‌صورت زیر تعریف می‌شوند:
$$
\begin{aligned}
\bigcap \mathcal{F} &= \{x \mid \forall A \in \mathcal{F} (x \in A)\}
= \{x \mid \forall A (A \in \mathcal{F} \to x \in A)\}, \\
\bigcup \mathcal{F} &= \{x \mid \exists A \in \mathcal{F} (x \in A)\}
= \{x \mid \exists A (A \in \mathcal{F} \land x \in A)\}.
\end{aligned}
$$
:::

**محدودیت قراردادی (وِلمن، ص ۸۲):** بسیاری از ریاضی‌دانان $\bigcap \emptyset$ را تعریف‌نشده می‌دانند، زیرا $\forall A \in \emptyset (x \in A)$ برای هر $x$ به‌طور تهی درست است و این امر $\bigcap \emptyset$ را به دامنهٔ سخن وابسته می‌کند. به پیروی از وِلمن، نماد $\bigcap \mathcal{F}$ را تنها هنگامی به‌کار می‌بریم که $\mathcal{F} \neq \emptyset$ باشد.

هرگاه $\mathcal{F} = \{A, B\}$ باشد، این تعریف‌ها مستقیماً به $\bigcap \mathcal{F} = A \cap B$ و $\bigcup \mathcal{F} = A \cup B$ فروکاسته می‌شوند (وِلمن، ص ۸۲).

---

## ۲. آزمون سریع تشخیص

1. **اشتراک ($\bigcap \mathcal{F}$):** گزارهٔ $x \in \bigcap \mathcal{F}$ به معنای $\forall A \in \mathcal{F} (x \in A)$ است؛ یعنی $x$ باید در **همهٔ** مجموعه‌های عضو $\mathcal{F}$ قرار داشته باشد (با شرط $\mathcal{F} \neq \emptyset$).
2. **اجتماع ($\bigcup \mathcal{F}$):** گزارهٔ $x \in \bigcup \mathcal{F}$ به معنای $\exists A \in \mathcal{F} (x \in A)$ است؛ یعنی کافی است $x$ در **دست‌کم یکی** از مجموعه‌های عضو $\mathcal{F}$ باشد.
3. **نقیض عضویت:** $x \notin \bigcup \mathcal{F}$ به معنای $\forall A \in \mathcal{F} (x \notin A)$ و $x \notin \bigcap \mathcal{F}$ به معنای $\exists A \in \mathcal{F} (x \notin A)$ است.

---

## ۳. مثال‌های حل‌شده از کتاب درسی

* **خانوادهٔ متناهی (وِلمن، §۲.۳ مثال ۲.۳.۴، ص ۸۱–۸۲):** برای $\mathcal{F} = \{\{1, 2, 3, 4\}, \{2, 3, 4, 5\}, \{3, 4, 5, 6\}\}$ داریم:
  $$
  \bigcap \mathcal{F} = \{3, 4\}, \qquad \bigcup \mathcal{F} = \{1, 2, 3, 4, 5, 6\}.
  $$
* **صورت منطقی و بررسی سریع (وِلمن، §۲.۳ مثال ۲.۳.۶(۲)–(۳)، ص ۸۲–۸۴):**
  * گزارهٔ $\bigcap \mathcal{F} \not\subseteq \bigcup \mathcal{G}$ به صورت $\exists x [\forall A \in \mathcal{F} (x \in A) \land \forall A \in \mathcal{G} (x \notin A)]$ باز می‌شود.
  * گزارهٔ $x \in \mathcal{P}(\bigcup \mathcal{F})$ به صورت $\forall y (y \in x \to \exists A \in \mathcal{F} (y \in A))$ باز می‌شود. برای $\mathcal{F} = \{\{1, 2, 3\}, \{2, 3, 4\}, \{3, 4, 5\}\}$ و $x = \{4, 5, 6\}$، بی‌آنکه نیاز به فهرست کردن ۳۲ عضو $\mathcal{P}(\bigcup \mathcal{F})$ باشد، می‌بینیم این گزاره نادرست است؛ زیرا $6 \in x$ در هیچ‌یک از مجموعه‌های $\mathcal{F}$ نیست.

:::question[مثال ساخت یادگیرنده]
خانوادهٔ ناتهی $\mathcal{F}$ متشکل از سه مجموعهٔ ناتهی بسازید به‌طوری که $\bigcap \mathcal{F} = \emptyset$ و $\bigcup \mathcal{F} = \{1, 2, 3\}$ باشد.
:::

| عمل | آزمون عضویت | نقیض عضویت |
| :--- | :--- | :--- |
| $x \in \bigcap \mathcal{F}$ ($\mathcal{F} \neq \emptyset$) | $\forall A \in \mathcal{F} (x \in A)$ | $\exists A \in \mathcal{F} (x \notin A)$ |
| $x \in \bigcup \mathcal{F}$ | $\exists A \in \mathcal{F} (x \in A)$ | $\forall A \in \mathcal{F} (x \notin A)$ |
