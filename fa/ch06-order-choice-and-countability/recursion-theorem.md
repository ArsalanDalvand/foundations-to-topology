---
uid: MK-F6JKT7
kind: assertion
subtype: theorem
slug: recursion-theorem
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:5c61ec926428"
translators:
  - "process:ai-translator/2.0"
title_fa: "قضیهٔ بازگشت و تعریف استقرایی"
title_en: "The Recursion Theorem"
aliases: []
slogan_fa: "وجود و یکتایی تابع تعریف‌شده با مقدار اولیه و قاعدهٔ بازگشتی روی اعداد طبیعی"
slogan_en: "Existence and uniqueness of a function defined by a base value and recurrence rule on omega"
msc_primary: '03E30'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: understand
bloom_knowledge: conceptual
dok: 3
verification_tier: L0_schema
sources:
  - halmos-nst#Sec12
  - halmos-nst#Sec13
authors:
  - human:arsalan-dalvand
created: '2026-12-03T21:45:01Z'
updated: '2026-12-03T21:45:01Z'
rel_requires:
  - principle-of-mathematical-induction
  - recursive-definitions-and-summations
  - functions-domain-range-and-restriction
tags:
  - نظریه_مجموعه‌ها
  - قضیه_بازگشت
  - اصول_پئانو
  - استقرای_ریاضی
  - هالموس
---

:::abstract[پیام محوری و شهود]
استقرای ریاضی گزاره‌هایی دربارهٔ همهٔ اعداد طبیعی را ثابت می‌کند و به‌آسانی نشان می‌دهد که *حداکثر یک* دنباله در یک مقدار اولیه و قاعدهٔ بازگشتی معین صدق می‌کند. بااین‌حال، استقرا به‌تنهایی ثابت نمی‌کند که چنین تابعی *وجود دارد*. هالموس (بخش ۱۲) این خلأ را با **قضیهٔ بازگشت** (recursion theorem) پر می‌کند و دنباله را به‌طور صریح به‌صورت مجموعه‌ای از زوج‌های مرتب می‌سازد.
:::

---

## ۱. قرارداد اعداد طبیعی و خواص پئانو

:::note[قرارداد اعداد طبیعی]
در سراسر این دوره، $\mathbb{N} = \{1, 2, 3, \dots\}$ نشانگر اعداد صحیح مثبت است. هالموس (بخش ۱۲) با مجموعهٔ همهٔ اعداد طبیعی $\omega = \mathbb{N}_0 = \{0, 1, 2, \dots\}$ کار می‌کند که در آن $0 = \emptyset$ و تالی هر $n$ برابر با $n^+ = n \cup \{n\}$ است.
:::

مجموعهٔ $\omega$ به‌عنوان کوچک‌ترین مجموعهٔ تالی، پنج **اصل موضوع پئانو** (Peano axioms) را برآورده می‌کند (هالموس بخش ۱۲):

1. $0 \in \omega$.
2. اگر $n \in \omega$، آنگاه $n^+ \in \omega$.
3. **استقرای ریاضی:** اگر $S \subseteq \omega$، $0 \in S$، و هرگاه $n \in S$ باشد داشته باشیم $n^+ \in S$، آنگاه $S = \omega$ (بنگرید به [[principle-of-mathematical-induction|اصل استقرای ریاضی]]).
4. برای همهٔ $n \in \omega$ داریم $n^+ \neq 0$ (زیرا $n \in n^+$ در حالی که $0 = \emptyset$).
5. **یک‌به‌یک بودن نگاشت تالی:** اگر $n, m \in \omega$ و $n^+ = m^+$، آنگاه $n = m$.

هالموس خاصیت ۵ را از دو لم استقرایی ثابت می‌کند: هیچ عدد طبیعی زیرمجموعه‌ای از هیچ‌یک از اعضای خود نیست، و هر عدد طبیعی مجموعه‌ای *متعدی* است ($x \in y \land y \in n \implies x \in n$). خاصیت‌های ۴ و ۵ دقیقاً همان اجزای لازم برای توجیه تعریف‌های بازگشتی‌اند.

---

## ۲. بیان صوری

:::theorem[قضیهٔ بازگشت در هالموس بخش ۱۲]{#statement}
اگر :hyp[$a$ عضوی از مجموعهٔ $X$ باشد]{#H1} و :hyp[$f : X \to X$ تابعی از $X$ به $X$ باشد]{#H2}، آنگاه :goal[تابعی یکتا مانند $u : \omega \to X$ وجود دارد به‌طوری‌که $u(0) = a$ و برای هر $n \in \omega$ داشته باشیم $u(n^+) = f(u(n))$]{#G}:

$$
u(0) = a \quad \land \quad \forall n \in \omega,\; u(n^+) = f(u(n)).
$$
:::

هالموس (بخش ۱۲) در متن قضیه وجود را بیان می‌کند و بلافاصله پیش از آن یادآور می‌شود که [[principle-of-mathematical-induction|اصل استقرای ریاضی]] به‌آسانی یکتایی را نتیجه می‌دهد (حداکثر یک چنین تابعی وجود دارد).

---

## ۳. تعریف استقرایی

کاربرد قضیهٔ بازگشت را **تعریف استقرایی** (definition by induction) می‌نامند (هالموس بخش ۱۲؛ بنگرید به [[recursive-definitions-and-summations|تعریف‌های بازگشتی و نماد سیگما]]). در بخش ۱۳ هالموس، همین یک قضیه حساب روی $\omega$ را به‌طور دقیق پایه‌گذاری می‌کند:

* **جمع:** برای هر $m \in \omega$، قضیه را با $a = m$ و $f(x) = x^+$ به‌کار می‌بریم تا $s_m : \omega \to \omega$ با $s_m(0) = m$ و $s_m(n^+) = (s_m(n))^+$ به‌دست آید و قرار می‌دهیم $m + n = s_m(n)$.
* **ضرب:** قضیه را با $a = 0$ و $f(x) = x + m$ به‌کار می‌بریم تا $p_m(n) = m \cdot n$ تعریف شود.
* **توان:** قضیه را با $a = 1$ و $f(x) = x \cdot m$ به‌کار می‌بریم تا $e_m(n) = m^n$ به‌دست آید.

---

## ۴. برهان صوری

:::::proof[برهان قضیهٔ بازگشت در هالموس بخش ۱۲]{foldable}

::::step[ساخت کوچک‌ترین رابطهٔ بسته]{uses="H1,H2" cites="functions-domain-range-and-restriction"}
به‌یاد بیاورید که تابع از $\omega$ به $X$ زیرمجموعه‌ای از $\omega \times X$ است. فرض کنید $\mathcal{C}$ گردایهٔ همهٔ زیرمجموعه‌های $A \subseteq \omega \times X$ باشد که در آن‌ها $(0, a) \in A$ و هرگاه $(n, x) \in A$ باشد، داشته باشیم $(n^+, f(x)) \in A$.

چون $\omega \times X \in \mathcal{C}$، گردایهٔ $\mathcal{C}$ ناتهی است. قرار می‌دهیم $u = \bigcap \mathcal{C}$. هر مجموعه در $\mathcal{C}$ شامل $(0, a)$ است و تحت نگاشت $(n, x) \mapsto (n^+, f(x))$ بسته است؛ بنابراین $u \in \mathcal{C}$ و $u$ کوچک‌ترین مجموعه در $\mathcal{C}$ است.
::::

::::step[تنظیم استقرا برای تابع بودن رابطه]{uses="H1,H2" cites="principle-of-mathematical-induction"}
چون $u \in \mathcal{C}$، استقرا روی $\omega$ بی‌درنگ نشان می‌دهد که برای هر $n \in \omega$ *دست‌کم یک* $x \in X$ با $(n, x) \in u$ وجود دارد. باقی می‌ماند ثابت کنیم برای هر $n \in \omega$ *حداکثر یک* چنین $x$ وجود دارد.

فرض کنید $S \subseteq \omega$ مجموعهٔ همهٔ $n \in \omega$ باشد که برای آن‌ها حداکثر یک $x \in X$ با $(n, x) \in u$ موجود است. به استقرا ثابت می‌کنیم $S = \omega$.
::::

::::step[بررسی پایهٔ استقرا برای صفر]{uses="H1"}
فرض کنید $0 \notin S$. آنگاه $(0, b) \in u$ برای برخی $b \in X$ با $b \neq a$. مجموعهٔ اکیداً کوچک‌تر $u \setminus \{(0, b)\}$ را در نظر بگیرید.

این مجموعه همچنان شامل $(0, a)$ است زیرا $a \neq b$. افزون بر این، اگر $(n, x) \in u \setminus \{(0, b)\}$ باشد، آنگاه $(n^+, f(x)) \in u$ و از آنجا که $n^+ \neq 0$ داریم $(n^+, f(x)) \neq (0, b)$. پس $u \setminus \{(0, b)\} \in \mathcal{C}$ که با کمینه بودن $u$ در تناقض است. بنابراین $0 \in S$.

:::warrant[چرا حذف یک زوج مرتب بستار را حفظ می‌کند]
چون برای هر $n \in \omega$ داریم $n^+ \neq 0$ (خاصیت ۴ پئانو)، هیچ گامی به شکل $(n, x) \mapsto (n^+, f(x))$ هرگز زوجی با مؤلفهٔ اول $0$ تولید نمی‌کند. بنابراین زوج $(0, b)$ هرگز برای حفظ بستار لازم نیست.
:::
::::

::::step[بررسی گام استقرا]{uses="H2"}
فرض کنید $n \in S$. آنگاه عضوی یکتا $x \in X$ با $(n, x) \in u$ وجود دارد و چون $u \in \mathcal{C}$، داریم $(n^+, f(x)) \in u$. فرض کنید $n^+ \notin S$؛ پس $(n^+, y) \in u$ برای برخی $y \neq f(x)$.

مجموعهٔ $u \setminus \{(n^+, y)\}$ را در نظر بگیرید. چون $n^+ \neq 0$، زوج $(0, a)$ در آن هست. اگر $(m, t) \in u \setminus \{(n^+, y)\}$ باشد، آنگاه $(m^+, f(t)) \in u$. اگر $m = n$ باشد، یکتایی نتیجه می‌دهد $t = x$ و پس $f(t) = f(x) \neq y$. اگر $m \neq n$ باشد، بنا بر یک‌به‌یک بودن تالی داریم $m^+ \neq n^+$.

در هر دو حالت $(m^+, f(t)) \neq (n^+, y)$، پس $u \setminus \{(n^+, y)\} \in \mathcal{C}$ که با کمینه بودن $u$ در تناقض است. بنابراین $n^+ \in S$.

:::warrant[یک‌به‌یک بودن تالی کجا وارد می‌شود]
هنگامی که $m \neq n$ است، باید مطمئن شویم $(m^+, f(t))$ نمی‌تواند با زوج حذف‌شدهٔ $(n^+, y)$ برابر باشد. خاصیت ۵ پئانو ($m^+ = n^+ \implies m = n$) هرگونه برخورد در مؤلفهٔ اول را منتفی می‌کند.
:::
::::

::::step[نتیجه‌گیری وجود و یکتایی]{uses="H1,H2" proves="G"}
بنا بر استقرای ریاضی، $S = \omega$. پس $u : \omega \to X$ تابعی است که در $u(0) = a$ و $u(n^+) = f(u(n))$ برای همهٔ $n \in \omega$ صدق می‌کند.

برای یکتایی، اگر $v : \omega \to X$ نیز در $v(0) = a$ و $v(n^+) = f(v(n))$ صدق کند، قرار می‌دهیم $T = \{n \in \omega : u(n) = v(n)\}$. آنگاه $0 \in T$ و $n \in T \implies u(n^+) = f(u(n)) = f(v(n)) = v(n^+)$؛ پس $T = \omega$ و $u = v$. $\blacksquare$
::::

:::::
