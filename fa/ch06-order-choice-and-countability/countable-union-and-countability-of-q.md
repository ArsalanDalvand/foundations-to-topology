---
uid: MK-0XVM20
kind: assertion
subtype: theorem
slug: countable-union-and-countability-of-q
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:ba5bbec41ac2"
translators:
  - "process:ai-translator/2.0"
title_fa: "اجتماع شمارای مجموعه‌های شمارا و شمارایی اعداد گویا"
title_en: "Countable Unions and Countability of Q"
aliases: []
slogan_fa: "اجتماع شمارا از مجموعه‌های شمارا شماراست و مجموعهٔ اعداد گویا شماراست"
slogan_en: "A countable union of countable sets is countable, and the rationals are countable"
msc_primary: '03E10'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: apply
bloom_knowledge: procedural
dok: 3
verification_tier: L0_schema
sources:
  - halmos-nst#Sec23
  - rudin-pma-3e#Sec2.9-2.13
authors:
  - human:arsalan-dalvand
created: '2026-12-03T21:45:01Z'
updated: '2026-12-03T21:45:01Z'
rel_requires:
  - countable-sets-and-infinite-subsets
  - axiom-of-choice
tags:
  - اجتماع_شمارا
  - اعداد_گویا
  - حاصل‌ضرب_دکارتی
  - شمارش_قطری
  - هالموس
  - رودین
---

:::abstract[پیام محوری و شهود]
شمارایی تحت عملیات مجموعه‌ای پایداری چشمگیری دارد. ترکیب **شمارش قطری** (diagonal enumeration) با [[countable-sets-and-infinite-subsets|مجموعه‌های شمارا و زیرمجموعه‌های نامتناهی]] نشان می‌دهد که اجتماع‌های شمارا، حاصل‌ضرب‌های دکارتی متناهی $A^n$ و مجموعهٔ چگال اعداد گویا $\mathbb{Q}$ همگی شمارایند (هالموس بخش ۲۳؛ قضایای ۲.۱۲ تا ۲.۱۳ رودین).
:::

---

## ۱. اجتماع شمارای مجموعه‌های شمارا (قضیهٔ ۲.۱۲ رودین و هالموس بخش ۲۳)

:::theorem[اجتماع شمارای مجموعه‌های شمارا]{#statement}
فرض کنید :hyp[$\{E_n\}_{n=1}^\infty$ دنباله‌ای از مجموعه‌های شمارا باشد]{#H1} و قرار دهید :hyp[$S = \bigcup_{n=1}^\infty E_n$]{#H2}. آنگاه :goal[$S$ شماراست]{#G} (قضیهٔ ۲.۱۲ رودین، ص ۲۹؛ هالموس بخش ۲۳).
:::

:::corollary[اجتماع‌های حداکثر شمارا]{#cor-at-most-countable}
فرض کنید $A$ حداکثر شمارا باشد و برای هر $\alpha \in A$، مجموعهٔ $B_\alpha$ حداکثر شمارا باشد. آنگاه $T = \bigcup_{\alpha \in A} B_\alpha$ حداکثر شماراست (نتیجهٔ قضیهٔ ۲.۱۲ رودین، ص ۲۹)؛ زیرا $T$ با زیرمجموعه‌ای از یک اجتماع شمارا به صورت $\bigcup_{n=1}^\infty E_n$ هم‌توان است.
:::

:::remark[کاربرد پنهان اصل انتخاب شمارا]{foldable}
چیدن *همهٔ* $E_n$ها به‌طور هم‌زمان در قالب دنباله‌های $\{x_{nk}\}_{k=1}^\infty$ مستلزم گزینش یک تابع دوسویی $f_n : \mathbb{N} \to E_n$ به ازای هر $n \in \mathbb{N}$ است؛ این کار به صورت شمارای [[axiom-of-choice|اصل موضوع انتخاب]] نیاز دارد مگر آنکه شمارش صریح هر مجموعه از پیش داده شده باشد (هالموس در بخش ۲۳ صریحاً به این ظرافت اشاره می‌کند).
:::

---

## ۲. برهان صوری قضیهٔ اجتماع شمارا

:::::proof[برهان شمارش قطری]{foldable}

::::step[گام اول چیدمان هر مجموعه در یک سطر از آرایهٔ نامتناهی]{uses="H1,H2" cites="axiom-of-choice"}
چون هر $E_n$ شماراست ($H1$)، اعضای $E_n$ را در قالب دنبالهٔ $\{x_{nk}\}_{k=1}^\infty$ می‌چینیم و آرایهٔ نامتناهی زیر را تشکیل می‌دهیم (رودین (۱۶)، ص ۲۹):
$$
\begin{array}{ccccc}
x_{11} & x_{12} & x_{13} & x_{14} & \cdots \\
x_{21} & x_{22} & x_{23} & x_{24} & \cdots \\
x_{31} & x_{32} & x_{33} & x_{34} & \cdots \\
x_{41} & x_{42} & x_{43} & x_{44} & \cdots \\
\vdots & \vdots & \vdots & \vdots & \ddots
\end{array}
$$
هر عضو از $S = \bigcup_{n=1}^\infty E_n$ ($H2$) دست‌کم در یک سطر از این آرایه ظاهر می‌شود.
::::

::::step[گام دوم پیمایش آرایه در امتداد قطرهای فرعی متناهی]{uses="H1,H2"}
همهٔ درایه‌های آرایه را در امتداد قطرهایی با مجموع اندیس ثابت $n + k = 2, 3, 4, 5, \dots$ فهرست می‌کنیم (رودین (۱۷)، ص ۲۹):
$$
x_{11};\; x_{21}, x_{12};\; x_{31}, x_{22}, x_{13};\; x_{41}, x_{32}, x_{23}, x_{14};\; \dots
$$
هر درایهٔ $x_{nk}$ در جایگاهی متناهی از این دنباله ظاهر می‌شود (به‌دقت در اندیس $\frac{(n+k-2)(n+k-1)}{2} + k$).
::::

::::step[گام سوم حذف تکرارها و نتیجه‌گیری شمارایی]{uses="H1,H2" cites="countable-sets-and-infinite-subsets" proves="G"}
اگر دو مجموعه از $E_n$ها عضو مشترک داشته باشند، آن اعضا بیش از یک‌بار در فهرست می‌آیند. با نگه داشتن تنها نخستین حضور هر عضو، زیرمجموعه‌ای مانند $T \subseteq \mathbb{N}$ به‌دست می‌آید که $S \sim T$؛ پس بنا بر [[countable-sets-and-infinite-subsets|مجموعه‌های شمارا و زیرمجموعه‌های نامتناهی]]، مجموعهٔ $S$ حداکثر شماراست. چون $E_1 \subseteq S$ و $E_1$ نامتناهی است ($H1$)، $S$ نامتناهی و در نتیجه شماراست ($G$). $\blacksquare$

:::warrant[برهان هالموس برای همین قضیه در بخش ۲۳]
هالموس $\omega = \mathbb{N}_0$ را به زیرمجموعه‌های نامتناهی دوبه‌دو مجزای $\{A_n\}_{n \in \omega}$ افراز می‌کند (مثلاً از طریق سطرهای قطری، یا با قرار دادن $A_0 = \{0\} \cup \{2m+1 \mid m \in \omega\}$، $A_1 = 2(A_0 \setminus \{0\})$ با دو برابر کردن هر عضو ناصفر $A_0$، و $A_{n+1} = 2A_n$ برای $n \ge 1$)، توابع پوشای $f_n : A_n \to X_n$ را برمی‌گزیند و آن‌ها را در یک تابع پوشای $f : \omega \to \bigcup_n X_n$ ترکیب می‌کند.
:::
::::

:::::

---

## ۳. چندتایی‌های متناهی و شمارایی اعداد گویا (رودین ۲.۱۳ و هالموس بخش ۲۳)

:::theorem[چندتایی‌های متناهی روی یک مجموعهٔ شمارا]{#thm-tuples}
فرض کنید $A$ مجموعه‌ای شمارا باشد و $B_n = A^n$ مجموعهٔ همهٔ $n$-تایی‌های مرتب $(a_1, \dots, a_n)$ با $a_k \in A$ ($k = 1, \dots, n$) باشد، که در آن‌ها لازم نیست مؤلفه‌ها متمایز باشند. آنگاه برای هر $n \in \mathbb{N}$، مجموعهٔ $B_n$ شماراست (قضیهٔ ۲.۱۳ رودین، ص ۲۹؛ هالموس بخش ۲۳ برای $X \times Y$).
:::

:::proof[برهان استقرایی قضیهٔ ۲.۱۳ رودین]{foldable}
برای $n = 1$، مجموعهٔ $B_1 = A$ شماراست. فرض کنید $B_{n-1}$ شمارا باشد ($n \ge 2$). هر عضو $B_n$ به شکل $(b, a)$ است که در آن $b \in B_{n-1}$ و $a \in A$؛ بنابراین
$$
B_n = \bigcup_{b \in B_{n-1}} (\{b\} \times A).
$$
به ازای هر $b \in B_{n-1}$ ثابت، مجموعهٔ $\{b\} \times A$ با نگاشت $a \mapsto (b, a)$ هم‌توان با $A$ و در نتیجه شماراست. پس $B_n$ اجتماع شمارای مجموعه‌های شماراست و بنا بر قضیهٔ ۲.۱۲ شماراست. به حکم [[principle-of-mathematical-induction|اصل استقرای ریاضی]]، $B_n$ برای هر $n \in \mathbb{N}$ شماراست. $\blacksquare$
:::

:::corollary[شمارایی مجموعهٔ اعداد گویا]{#cor-q-countable}
مجموعهٔ همهٔ اعداد گویا $\mathbb{Q}$ شماراست (نتیجهٔ قضیهٔ ۲.۱۳ رودین، ص ۳۰).
:::

:::proof[برهان شمارایی اعداد گویا]{foldable}
از آنجا که $\mathbb{Z}$ شماراست ([[countable-sets-and-infinite-subsets|مجموعه‌های شمارا و زیرمجموعه‌های نامتناهی]]) و $\mathbb{Z} \setminus \{0\}$ زیرمجموعه‌ای نامتناهی از $\mathbb{Z}$ است، هر دو شمارایند. بنا بر قضیهٔ ۲.۱۳ با $n = 2$، مجموعه‌های $\mathbb{Z} \times \mathbb{Z}$ و $\mathbb{Z} \times (\mathbb{Z} \setminus \{0\})$ شمارایند.

هر عدد گویا $r \in \mathbb{Q}$ به صورت $b / a$ با $(b, a) \in \mathbb{Z} \times (\mathbb{Z} \setminus \{0\})$ نوشته می‌شود؛ این نگاشت، تابعی پوشا به روی $\mathbb{Q}$ به‌دست می‌دهد، پس $\mathbb{Q}$ حداکثر شماراست. چون $\mathbb{N} \subseteq \mathbb{Q}$ نامتناهی است، $\mathbb{Q}$ شماراست. $\blacksquare$
:::

* **یادآوری تکمیلی (رودین ص ۳۰):** به‌طور خاص $\mathbb{N} \times \mathbb{N}$ شماراست ($A = \mathbb{N}$ و $n = 2$). رودین همچنین یادآور می‌شود که حتی مجموعهٔ همهٔ اعداد جبری نیز شماراست (به‌عنوان تمرین ۲ فصل ۲ رودین واگذار شده است).
