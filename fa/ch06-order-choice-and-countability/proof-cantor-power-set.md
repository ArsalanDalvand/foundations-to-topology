---
uid: MK-1BQDVJ
kind: proof
subtype: rigorous
slug: proof-cantor-power-set
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:9f1c5daaca20"
translators:
  - "process:ai-translator/2.0"
title_fa: "برهان قضیهٔ کانتور و استدلال قطری"
title_en: "Proof of Cantor's Theorem and Diagonal Argument"
aliases: []
slogan_fa: "برهان خلف با ساخت زیرمجموعهٔ قطری که در برد هیچ نگاشتی نیست"
slogan_en: "Proof by contradiction constructing the diagonal subset outside the range of any map"
msc_primary: '03E10'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: analyze
bloom_knowledge: procedural
dok: 4
verification_tier: L0_schema
proof_methods:
  - direct
  - contradiction
sources:
  - halmos-nst#Sec23
  - rudin-pma-3e#Sec2.14
authors:
  - human:arsalan-dalvand
created: '2026-12-03T21:45:01Z'
updated: '2026-12-03T21:45:01Z'
rel_proves:
  - theorem-cantor-power-set
rel_requires:
  - theorem-cantor-power-set
tags:
  - قضیه_کانتور
  - استدلال_قطری
  - برهان_خلف
  - هالموس
  - رودین
---

:::abstract[نقشهٔ راه و انگیزهٔ برهان]
* **راهبرد اصلی:** ساخت یک تابع یک‌به‌یک مستقیم برای $X \precsim \mathcal{P}(X)$، و پس از آن [[strategy-reexpressing-negations-and-contradiction|بازنویسی نقیض و برهان خلف]] از طریق زیرمجموعهٔ قطری کانتور (هالموس بخش ۲۳).
* **نقشهٔ سه‌خطی:** $X$ را با $x \mapsto \{x\}$ به‌طور یک‌به‌یک به $\mathcal{P}(X)$ می‌نگاریم $\leftarrow$ فرض می‌کنیم نگاشت پوشای $f : X \to \mathcal{P}(X)$ وجود دارد و زیرمجموعهٔ قطری $A = \{x \in X \mid x \notin f(x)\}$ را می‌سازیم $\leftarrow$ عضویت $a \in A$ را در پیش‌تصویر $a$ با $f(a) = A$ می‌سنجیم تا به $a \in A \iff a \notin A$ برسیم.
* **انگیزه:** درست مانند پارادوکس راسل ([[axiom-of-specification-and-russells-paradox|اصل موضوع تصریح و پارادوکس راسل]])، خودارجاعی $x \notin f(x)$ عضوی از $\mathcal{P}(X)$ می‌سازد که تضمینی با هر مجموعهٔ $f(x)$ در برد $f$ متفاوت است.
:::

---

## ۱. برهان صوری تعاملی (هالموس بخش ۲۳)

:::::proof[برهان قطری کانتور]

::::step[گام اول نشان دادن غلبهٔ مجموعهٔ توانی بر مجموعهٔ اصلی]{uses="H1" cites="equipotence-and-dominance,power-set"}
فرض کنید $X$ مجموعه‌ای دلخواه باشد ($H1$). نگاشت طبیعی $\iota : X \to \mathcal{P}(X)$ را در نظر بگیرید که به هر عضو $x \in X$، تک‌عضوی $\{x\} \in \mathcal{P}(X)$ را نسبت می‌دهد. چون $\{x\} = \{y\}$ نتیجه می‌دهد $x = y$، نگاشت $\iota$ یک‌به‌یک است و در نتیجه $X \precsim \mathcal{P}(X)$ ثابت می‌شود.
::::

::::step[گام دوم فرض وجود تابع دوسویی و تعریف مجموعهٔ قطری]{uses="H1" cites="strategy-reexpressing-negations-and-contradiction,axiom-of-specification-and-russells-paradox"}
باقی می‌ماند ثابت کنیم $X$ با $\mathcal{P}(X)$ هم‌توان نیست. به برهان خلف فرض می‌کنیم $f : X \to \mathcal{P}(X)$ تابعی یک‌به‌یک از $X$ به روی $\mathcal{P}(X)$ باشد (در واقع، صرف پوشایی نیز به تناقض می‌انجامد). بنا بر اصل موضوع تصریح، زیرمجموعهٔ زیر را تعریف می‌کنیم:
$$
A = \{\, x \in X \mid x \notin f(x) \,\}.
$$
به‌بیان کلامی، $A$ شامل آن دسته از اعضای $X$ است که به مجموعهٔ تصویر خود یعنی $f(x)$ تعلق ندارند.

:::warrant[چرا مجموعهٔ قطری عضوی معتبر از مجموعهٔ توانی است]
چون $X$ مجموعه‌ای داده‌شده است ($H1$) و $x \notin f(x)$ شرطی خوش‌تعریف روی اعضای $X$ است، اصل موضوع تصریح ([[axiom-of-specification-and-russells-paradox|اصل موضوع تصریح و پارادوکس راسل]]) تضمین می‌کند که $A \subseteq X$ یک مجموعه است؛ پس $A \in \mathcal{P}(X)$.
:::
::::

::::step[گام سوم استنتاج تناقض قطری]{uses="H1" proves="G"}
چون $A \in \mathcal{P}(X)$ و $f$ مجموعهٔ $X$ را به روی $\mathcal{P}(X)$ می‌نگارد، عضوی مانند $a \in X$ وجود دارد به‌طوری‌که $f(a) = A$. اکنون یا $a \in A$ یا $a \notin A$:

* اگر $a \in A$ باشد، بنا بر تعریف $A$ باید داشته باشیم $a \notin f(a)$؛ از آنجا که $f(a) = A$، نتیجه می‌شود $a \notin A$ که تناقض است.
* اگر $a \notin A$ باشد، چون $f(a) = A$ داریم $a \notin f(a)$، پس بنا بر تعریف $A$ باید داشته باشیم $a \in A$ که باز هم تناقض است.

در هر دو حالت به تناقض می‌رسیم؛ بنابراین هیچ تابع پوشا (و در نتیجه هیچ تابع دوسویی) از $X$ به روی $\mathcal{P}(X)$ وجود ندارد. ترکیب این نتیجه با $X \precsim \mathcal{P}(X)$ حکم $X \prec \mathcal{P}(X)$ ($G$) را ثابت می‌کند. $\blacksquare$
::::

::::step[گزینهٔ انحرافی بررسی اینکه آیا مجموعهٔ تهی در برد تابع است]{distractor reason="یک تابع از X به مجموعهٔ توانی آن می‌تواند به‌آسانی مجموعهٔ تهی، خود X و هر تک‌عضوی را بپوشاند و همچنان پوشا نباشد؛ تنها مجموعهٔ قطری A تضمینی بیرون از برد هر تابعی قرار می‌گیرد."}
مجموعهٔ $A = \emptyset$ را تعریف می‌کنیم و استدلال می‌کنیم هیچ $a \in X$ نمی‌تواند در $f(a) = \emptyset$ صدق کند که با پوشایی $f$ در تناقض است.
::::

:::::

---

## ۲. برهان قطری رودین برای دنباله‌های دودویی (قضیهٔ ۲.۱۴ رودین، ص ۳۰)

رودین ناشمارایی مجموعهٔ $A = \{0, 1\}^{\mathbb{N}}$ را مستقیماً با همان سازوکار قطری ثابت می‌کند:

1. فرض کنید $E \subseteq A$ زیرمجموعه‌ای شمارا از $A$ باشد، و اعضای $E$ را به صورت $s_1, s_2, s_3, \dots$ بشماریم که در آن هر $s_n = (s_{n,1}, s_{n,2}, s_{n,3}, \dots)$ دنباله‌ای از صفرها و یک‌هاست.
2. دنبالهٔ تازه‌ای مانند $s = (d_1, d_2, d_3, \dots) \in A$ را با وارونه کردن $n$-امین رقم قطری می‌سازیم:
$$
d_n = \begin{cases}
0 & (s_{n,n} = 1), \\
1 & (s_{n,n} = 0).
\end{cases}
$$
3. برای هر $n \in \mathbb{N}$، دنبالهٔ $s$ در مؤلفهٔ $n$-ام با $s_n$ تفاوت دارد، پس $s \notin E$. چون $s \in A$، مجموعهٔ $E$ زیرمجموعهٔ اکیدی از $A$ است.
4. بنابراین هر زیرمجموعهٔ شمارای $A$ زیرمجموعهٔ اکیدی از $A$ است. در نتیجه $A$ نمی‌تواند شمارا باشد (وگرنه زیرمجموعهٔ اکیدی از خودش بود که محال است) و چون $A$ آشکارا نامتناهی است، $A$ ناشماراست. $\blacksquare$

---

* **ماهیت برهان:** شاهد قطری سازنده (به ازای هر تابع پوشای فرضی $f$ یا شمارش $\{s_n\}$، برهان به‌طور صریح زیرمجموعهٔ جاماندهٔ $A$ یا دنبالهٔ جاماندهٔ $s$ را می‌سازد).
