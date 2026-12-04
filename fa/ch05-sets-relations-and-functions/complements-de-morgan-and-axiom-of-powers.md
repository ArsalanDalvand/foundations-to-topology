---
uid: MK-4Q60C5
kind: axiom
subtype: foundational
slug: complements-de-morgan-and-axiom-of-powers
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:e6faf7877a73"
translators:
- "process:ai-translator/2.0"
title_fa: متمم، قوانین دمورگان و اصل موضوع توان
title_en: Complements, De Morgan Laws, and Axiom of Powers
aliases: []
slogan_fa: متمم‌گیری نسبی، قوانین دمورگان و وجود مجموعهٔ توانی هر مجموعه
slogan_en: Relative complements, De Morgan's laws, and existence of the power set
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
- halmos-nst#Sec5
authors:
- human:arsalan-dalvand
created: '2026-12-03T21:28:44Z'
updated: '2026-12-03T21:28:44Z'
rel_requires:
- axiom-of-unions-and-arbitrary-intersections
- power-set
- set-algebra-laws
tags:
- set-theory
- axiom-of-powers
- complements
- de-morgan-laws
- halmos
- نظریه_مجموعه‌ها
- اصل_موضوع_توان
- متمم
- قوانین_دمورگان
---

:::abstract[نقش بنیادی متمم‌گیری و اصل موضوع توان]
متمم‌گیری نسبی و قوانین دمورگان، زیرمجموعه‌ها را درون یک مجموعهٔ دربردارندهٔ ثابت $E$ سامان می‌دهند، در حالی که **اصل موضوع توان** (Axiom of Powers) تضمین می‌کند که همهٔ زیرمجموعه‌های هر مجموعهٔ $E$ خود تشکیل یک مجموعه یعنی $\mathcal{P}(E)$ می‌دهند. این دو در کنار هم امکان ساخت گردایه‌های متمم‌گرفته و اثبات قوانین کلی دمورگان برای خانواده‌های دلخواه زیرمجموعه‌ها را فراهم می‌کنند (هالموس، بخش ۵).
:::

---

## ۱. متمم نسبی، متمم مطلق و دوگانگی

برای هر دو مجموعهٔ $A$ و $B$، **متمم نسبی** (relative complement) $B$ در $A$ (یا **تفاضل مجموعه‌ها**؛ بنگرید به [[set-intersection-union-and-difference|اشتراک، اجتماع و تفاضل مجموعه‌ها]]) از راه اصل موضوع تصریح و بدون نیاز به فرض $B \subseteq A$ چنین تعریف می‌شود (هالموس، بخش ۵):

$$
A \setminus B = \{x \in A : x \notin B\}.
$$

:::note[قرارداد نمادگذاری هالموس]
هالموس برای متمم نسبی از $A - B$، برای متمم نسبت به مجموعهٔ دربردارندهٔ ثابت $E$ از $A'$، برای تفاضل متقارن از $A + B$ و برای شمول از $A \subset B$ استفاده می‌کند (هالموس، بخش ۵). ما در این دوره از نمادهای استاندارد $A \setminus B$، $A^c$، $A \triangle B$ و $A \subseteq B$ استفاده می‌کنیم.
:::

هنگامی که همهٔ مجموعه‌های مورد بحث زیرمجموعهٔ یک مجموعهٔ دربردارندهٔ ثابت $E$ باشند، می‌نویسیم $A^c = E \setminus A$. قوانین پایهٔ متمم‌گیری عبارت‌اند از (هالموس، بخش ۵؛ بنگرید به [[set-algebra-laws|قوانین جبر مجموعه‌ها]]):

$$
\begin{aligned}
(A^c)^c &= A, & \emptyset^c &= E, & E^c &= \emptyset, \\
A \cap A^c &= \emptyset, & A \cup A^c &= E, & A \subseteq B &\iff B^c \subseteq A^c.
\end{aligned}
$$

**قوانین دمورگان** (De Morgan laws) دوتایی بیان می‌کنند که:

$$
(A \cup B)^c = A^c \cap B^c, \qquad (A \cap B)^c = A^c \cup B^c.
$$

در نتیجه، قضایای مربوط به زیرمجموعه‌های $E$ به‌صورت جفت‌های دوگان ظاهر می‌شوند (**اصل دوگانگی** یا principle of duality): جایگزین کردن هر مجموعه با متمم آن، جابه‌جا کردن $\cup$ و $\cap$ و وارون کردن جهت همهٔ شمول‌ها، قضیهٔ معتبر دیگری تولید می‌کند (هالموس، بخش ۵).

هالموس همچنین **تفاضل متقارن** (symmetric difference یا *جمع بولی*؛ بنگرید به [[symmetric-difference|تفاضل متقارن]]) را به‌صورت $A \triangle B = (A \setminus B) \cup (B \setminus A)$ تعریف می‌کند و یادآور می‌شود که این عمل جابه‌جایی و شرکت‌پذیر است و در $A \triangle \emptyset = A$ و $A \triangle A = \emptyset$ صدق می‌کند.

---

## ۲. بیان صوری اصل موضوع توان

:::axiom[اصل موضوع توان]{#axiom}
برای هر مجموعه، گردایه‌ای از مجموعه‌ها وجود دارد که در میان اعضای خود همهٔ زیرمجموعه‌های مجموعهٔ مفروض را در بر می‌گیرد (هالموس، بخش ۵):

$$
\forall E\,\exists \mathcal{P}\,\forall X\,(X \subseteq E \implies X \in \mathcal{P}).
$$
:::

با به‌کارگیری [[axiom-of-specification-and-russells-paradox|اصل موضوع تصریح]] برای حذف اعضای اضافی، **مجموعهٔ توانی** (power set) $E$ به‌دست می‌آید (که بنا بر [[axiom-of-extension|اصل موضوع گسترش]] یکتاست؛ بنگرید به [[power-set|مجموعهٔ توانی]]):

$$
\mathcal{P}(E) = \{X \in \mathcal{P} : X \subseteq E\} = \{X : X \subseteq E\}.
$$

برای مجموعه‌های کوچک، هالموس نمونه‌های $\mathcal{P}(\emptyset) = \{\emptyset\}$، $\mathcal{P}(\{a\}) = \{\emptyset, \{a\}\}$ و $\mathcal{P}(\{a, b\}) = \{\emptyset, \{a\}, \{b\}, \{a, b\}\}$ را برمی‌شمارد. یک سه‌عضوی $8$ زیرمجموعه دارد و یک مجموعهٔ متناهی $n$-عضوی دارای $2^n$ زیرمجموعه است، که وجه تسمیهٔ *مجموعهٔ توانی* را توضیح می‌دهد (هالموس، بخش ۵).

---

## ۳. قوانین کلی دمورگان برای گردایه‌های زیرمجموعه‌ها

فرض کنید $\mathcal{C} \subseteq \mathcal{P}(E)$ گردایه‌ای از زیرمجموعه‌های $E$ باشد. هالموس با استفاده از اصل موضوع توان و اصل موضوع تصریح بر $\mathcal{P}(E)$، گردایهٔ متمم‌گرفتهٔ زیر را می‌سازد:

$$
\mathcal{D} = \{X \in \mathcal{P}(E) : X^c \in \mathcal{C}\}.
$$

اجتماع و اشتراک این گردایه را با $\bigcup_{X \in \mathcal{C}} X^c$ و $\bigcap_{X \in \mathcal{C}} X^c$ نشان می‌دهیم. با این نمادگذاری، **قوانین کلی دمورگان** به صورت زیر درمی‌آیند (هالموس، بخش ۵):

$$
\begin{aligned}
\left(\bigcup_{X \in \mathcal{C}} X\right)^c &= \bigcap_{X \in \mathcal{C}} X^c, \\
\left(\bigcap_{X \in \mathcal{C}} X\right)^c &= \bigcup_{X \in \mathcal{C}} X^c.
\end{aligned}
$$

---

## ۴. اشتراک نسبی درون یک مجموعهٔ دربردارندهٔ ثابت

هالموس خاطرنشان می‌کند که هرگاه بحث را به گردایه‌های $\mathcal{C} \subseteq \mathcal{P}(E)$ از زیرمجموعه‌های یک مجموعهٔ ثابت $E$ محدود کنیم، می‌توان اشتراک نسبی را به‌صورت $\{x \in E : \forall X \in \mathcal{C}\,(x \in X)\}$ تعریف کرد (هالموس، بخش ۵).

این تعریف هرگاه $\mathcal{C} \neq \emptyset$ باشد با اشتراک استاندارد در [[axiom-of-unions-and-arbitrary-intersections|اصل موضوع اجتماع و اشتراک دلخواه]] یکسان است و برای $\mathcal{C} = \emptyset$ حاصل $E$ را می‌دهد—که همان اشتراک استاندارد گردایهٔ ناتهی $\mathcal{C} \cup \{E\}$ است (بنگرید به [[pitfall-unrestricted-comprehension-and-empty-intersection|دام ادراک نامحدود و اشتراک تهی]]).
