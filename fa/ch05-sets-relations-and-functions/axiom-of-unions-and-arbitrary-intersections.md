---
uid: MK-YQ0WX3
kind: axiom
subtype: foundational
slug: axiom-of-unions-and-arbitrary-intersections
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:cfbc323408ef"
translators:
- "process:ai-translator/2.0"
title_fa: اصل موضوع اجتماع و اشتراک دلخواه
title_en: Axiom of Unions and Arbitrary Intersections
aliases: []
slogan_fa: اجتماع و اشتراک خانواده‌های دلخواه مجموعه‌ها با اصل موضوع اجتماع
slogan_en: Unions and intersections of arbitrary collections of sets via the Axiom of Unions
msc_primary: '03E30'
tracks:
- pure_university
- cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: apply
bloom_knowledge: conceptual
dok: 2
sources:
- halmos-nst#Sec4
authors:
- human:arsalan-dalvand
created: '2026-12-03T21:28:44Z'
updated: '2026-12-03T21:28:44Z'
rel_requires:
- axiom-of-pairing
- union-and-intersection-of-a-family
tags:
- set-theory
- axiom-of-unions
- arbitrary-intersections
- halmos
- نظریه_مجموعه‌ها
- اصل_موضوع_اجتماع
- اشتراک_دلخواه
---

:::abstract[نقش بنیادی اصل موضوع اجتماع]
[[axiom-of-pairing|اصل موضوع جفت‌سازی]] گردایه‌های دوعضوی $\{A, B\}$ می‌سازد، اما نمی‌تواند اعضای آن‌ها را در یک مجموعهٔ واحد گرد هم آورد. **اصل موضوع اجتماع** (Axiom of Unions) وجود مجموعه‌ای شامل همهٔ اعضای مجموعه‌های هر گردایهٔ $\mathcal{C}$ را تضمین می‌کند و راه را برای تعریف اجتماع‌های دلخواه، مجموعه‌های متناهی، و—در ترکیب با اصل موضوع تصریح—اشتراک‌های دلخواه گردایه‌های ناتهی هموار می‌سازد (هالموس، بخش ۴).
:::

---

## ۱. بیان صوری اصل موضوع اجتماع

:::axiom[اصل موضوع اجتماع]{#axiom}
برای هر گردایه از مجموعه‌ها، مجموعه‌ای وجود دارد که همهٔ اعضایی را در بر می‌گیرد که دست‌کم به یکی از مجموعه‌های گردایهٔ مفروض تعلق دارند (هالموس، بخش ۴):

$$
\forall \mathcal{C}\,\exists U\,\forall x\,\big(\exists X \in \mathcal{C}\,(x \in X) \implies x \in U\big).
$$
:::

از آنجا که $U$ ممکن است اعضای اضافی داشته باشد، با به‌کارگیری [[axiom-of-specification-and-russells-paradox|اصل موضوع تصریح]]، **اجتماع** (union) دقیق $\mathcal{C}$ را می‌سازیم (که بنا بر [[axiom-of-extension|اصل موضوع گسترش]] یکتاست؛ بنگرید به [[union-and-intersection-of-a-family|اجتماع و اشتراک یک خانواده]]):

$$
\begin{aligned}
\bigcup \mathcal{C} &= \bigcup \{X : X \in \mathcal{C}\} = \bigcup_{X \in \mathcal{C}} X \\
&= \{x : \exists X \in \mathcal{C}\,(x \in X)\}.
\end{aligned}
$$

---

## ۲. حالت‌های پایه، اجتماع دوتایی و سه‌تایی‌های نامرتب

دو پیامد فوری این تعریف عبارت‌اند از $\bigcup \emptyset = \emptyset$ و $\bigcup \{A\} = A$ (هالموس، بخش ۴). برای یک جفت $\{A, B\}$، **اجتماع دوتایی** (binary union) را چنین می‌نویسیم:

$$
A \cup B = \bigcup \{A, B\} = \{x : x \in A \lor x \in B\}.
$$

هالموس پنج اتحاد بنیادی برای اجتماع دوتایی ثبت می‌کند (در اینجا به‌جای $\subset$ در کتاب هالموس از $\subseteq$ استفاده کرده‌ایم):

$$
\begin{aligned}
A \cup \emptyset &= A, & A \cup B &= B \cup A, & A \cup (B \cup C) &= (A \cup B) \cup C, \\
A \cup A &= A, & A \subseteq B &\iff A \cup B = B.
\end{aligned}
$$

چون $\{a\} \cup \{b\} = \{a, b\}$، اجتماع جفت‌ها را به **سه‌تایی نامرتب** (unordered triple) $\{a, b, c\} = \{a\} \cup \{b\} \cup \{c\}$ (با حذف پرانتزها به حکم شرکت‌پذیری)، چهارتایی‌ها و مجموعه‌های متناهی با هر تعداد عضو تعمیم می‌دهد (هالموس، بخش ۴).

---

## ۳. اشتراک دوتایی، مجزا بودن و قوانین پخش‌پذیری

برخلاف اجتماع، **اشتراک** (intersection) دوتایی به هیچ اصل موضوعی فراتر از اصل موضوع تصریح نیاز ندارد (هالموس، بخش ۴):

$$
A \cap B = \{x \in A : x \in B\} = \{x : x \in A \land x \in B\}.
$$

اشتراک‌ها در قوانین پایهٔ مشابهی صدق می‌کنند: $A \cap \emptyset = \emptyset$، جابه‌جایی، شرکت‌پذیری، خودتوانی ($A \cap A = A$) و $A \subseteq B \iff A \cap B = A$. دو مجموعه **مجزا** (disjoint) نامیده می‌شوند هرگاه $A \cap B = \emptyset$ باشد؛ یک گردایه **دوبه‌دو مجزا** (pairwise disjoint) است هرگاه هر دو مجموعهٔ متمایز آن مجزا باشند.

اجتماع و اشتراک از راه **قوانین پخش‌پذیری** (distributive laws) با یکدیگر برهم‌کنش دارند (هالموس، بخش ۴):

$$
A \cap (B \cup C) = (A \cap B) \cup (A \cap C), \qquad A \cup (B \cap C) = (A \cup B) \cap (A \cup C).
$$

:::::proof[نمونهٔ برهان هالموس بر قانون دوم پخش‌پذیری]{foldable}

::::step[اثبات شمول چپ به راست]
فرض کنید $x \in A \cup (B \cap C)$. آنگاه یا $x \in A$ یا $x \in B \cap C$. اگر $x \in A$ باشد، آنگاه $x \in A \cup B$ و $x \in A \cup C$. اگر $x \in B \cap C$ باشد، آنگاه $x \in B$ و $x \in C$، پس باز هم $x \in A \cup B$ و $x \in A \cup C$. بنابراین $A \cup (B \cap C) \subseteq (A \cup B) \cap (A \cup C)$.
::::

::::step[اثبات شمول راست به چپ]
فرض کنید $x \in (A \cup B) \cap (A \cup C)$. اگر $x \in A$ باشد، آنگاه $x \in A \cup (B \cap C)$.

اگر $x \notin A$ باشد، آنگاه $x \in A \cup B$ ایجاب می‌کند $x \in B$ و $x \in A \cup C$ ایجاب می‌کند $x \in C$؛ پس $x \in B \cap C \subseteq A \cup (B \cap C)$. بنابراین $(A \cup B) \cap (A \cup C) \subseteq A \cup (B \cap C)$ و برابری بنا بر [[axiom-of-extension|اصل موضوع گسترش]] برقرار است (هالموس، بخش ۴). $\blacksquare$
::::

:::::

---

## ۴. اشتراک دلخواه گردایه‌های ناتهی

برای هر گردایهٔ **ناتهی** $\mathcal{C} \neq \emptyset$، مجموعهٔ مشخصی مانند $A \in \mathcal{C}$ برمی‌گزینیم و با به‌کارگیری اصل موضوع تصریح تعریف می‌کنیم (هالموس، بخش ۴):

$$
\begin{aligned}
\bigcap \mathcal{C} &= \bigcap \{X : X \in \mathcal{C}\} = \bigcap_{X \in \mathcal{C}} X \\
&= \{x \in A : \forall X \in \mathcal{C}\,(x \in X)\}.
\end{aligned}
$$

وابستگی این تعریف به $A$ ظاهری است: $x \in \bigcap \mathcal{C}$ اگر و تنها اگر برای هر $X \in \mathcal{C}$ داشته باشیم $x \in X$، و [[axiom-of-extension|اصل موضوع گسترش]] یکتایی آن را تضمین می‌کند.

:::warning[لزوم ناتهی بودن گردایه]
فرض $\mathcal{C} \neq \emptyset$ ضروری است: در نبود یک مجموعهٔ دربردارندهٔ $E$، شرط $\forall X \in \emptyset\,(x \in X)$ برای هر $x$ برقرار است و در نتیجه مجموعه‌ای تعریف نمی‌کند (بنگرید به [[pitfall-unrestricted-comprehension-and-empty-intersection|دام ادراک نامحدود و اشتراک تهی]]).
:::
