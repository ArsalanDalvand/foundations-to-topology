---
uid: MK-A005DZ
kind: problem
subtype: university_proof
slug: rudin-ch1-ex-10
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:e3af571ac0f4"
translators:
  - "process:ai-translator/2.0"
title_fa: «تمرین ۱.۱۰ رودین — ریشه‌های دوم صریح اعداد مختلط و شمارش آن‌ها»
title_en: "Rudin Ex. 1.10 — Explicit Complex Square Roots and Count of Roots"
slogan_fa: فرمول جبری ریشه‌های دوم عدد مختلط w = u + iv برحسب |w| و u و اثبات اینکه هر عدد غیرصفر دقیقاً دو ریشهٔ متمایز دارد
slogan_en: Algebraic formula for complex square roots of w = u + iv via |w| and u, showing every nonzero w has exactly two roots.
msc_primary: '26A03'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: analyze
bloom_knowledge: procedural
dok: 3
sources:
  - rudin-pma-3e#Ch1.Ex10:p22-23
authors:
  - human:arsalan-dalvand
created: '2026-12-04T12:00:00Z'
updated: '2026-12-04T12:00:00Z'
rel_requires:
  - complex-field-and-modulus
  - theorem-existence-of-nth-roots
rel_applies_theorem:
  - theorem-existence-of-nth-roots
  - complex-field-and-modulus
rel_uses_technique:
  - strategy-disjunction-and-proof-by-cases
  - strategy-existence-and-uniqueness
tags:
  - اعداد_مختلط
  - ریشه_دوم
  - محاسبه_جبری
  - رودین
---

:::question[تمرین ۱.۱۰ — ریشه‌های دوم اعداد مختلط]{#problem}
فرض کنید :hyp[$z = a + bi$ و $w = u + iv$ با $a, b, u, v \in \mathbb{R}$]{#H1} و
$$
a = \left(\frac{|w| + u}{2}\right)^{1/2}, \qquad b = \left(\frac{|w| - u}{2}\right)^{1/2}.
$$
ثابت کنید اگر $v \ge 0$ باشد آنگاه $z^2 = w$ و اگر $v \le 0$ باشد آنگاه $(\overline{z})^2 = w$. نتیجه بگیرید که هر عدد مختلط (با یک استثنا!) دارای دو ریشهٔ دوم مختلط است.
:::

:::hint[راهنمایی ۱: صورت‌بندی و چیدمان]{#tier-1 tier=1 foldable}
نخست با استفاده از $|\operatorname{Re}(w)| \le |w|$ (قضیهٔ ۱.۳۳(ت) در [[complex-field-and-modulus|میدان مختلط و قدر مطلق]]) بررسی کنید که عبارت‌های زیر هر دو رادیکال نامنفی‌اند. سپس $a^2 - b^2$ و $(2ab)^2$ را محاسبه کنید.
:::

:::hint[راهنمایی ۲: ایدهٔ کلیدی و ابزارها]{#tier-2 tier=2 foldable}
از آنجا که $a \ge 0$ و $b \ge 0$، داریم $2ab \ge 0$؛ بنابراین $(2ab)^2 = v^2$ نتیجه می‌دهد $2ab = |v|$ و نه لزوماً $v$. هنگام محاسبهٔ $z^2 = (a^2 - b^2) + (2ab)i$ و $(\overline{z})^2 = (a^2 - b^2) - (2ab)i$ به دو حالت $v \ge 0$ و $v \le 0$ تفکیک کنید.
:::

:::hint[راهنمایی ۳: اسکلت برهان]{#tier-3 tier=3 foldable}
1. نامنفی بودن $|w| \pm u \ge 0$ را بررسی کنید تا $a, b \ge 0$ بنا بر [[theorem-existence-of-nth-roots|قضیهٔ وجود ریشهٔ nام]] به‌خوبی تعریف شوند.
2. نشان دهید $a^2 - b^2 = u$ و $4a^2b^2 = |w|^2 - u^2 = v^2$ است و از اینجا $2ab = |v|$.
3. نتیجه بگیرید $z^2 = w$ برای $v \ge 0$ و $(\overline{z})^2 = w$ برای $v \le 0$.
4. قرار دهید $\zeta = z$ اگر $v \ge 0$ و $\zeta = \overline{z}$ اگر $v < 0$. نشان دهید برای $w \neq 0$ دو ریشهٔ $\pm \zeta$ متمایزند، با تجزیهٔ $\xi^2 - \zeta^2 = (\xi - \zeta)(\xi + \zeta) = 0$ ریشهٔ سوم را رد کنید و $w = 0$ را به‌عنوان تنها استثنا با یک ریشه ($\xi = 0$) بیابید.
:::

::::::solution[راه‌حل کامل و استوار]{#solution foldable}

:::tip[جرقهٔ کلیدی]
نامنفی بودن $a, b \ge 0$ باعث می‌شود $2ab = |v|$ باشد، پس انتخاب $z$ برای $v \ge 0$ و $\overline{z}$ برای $v \le 0$ علامت بخش موهومی را تنظیم می‌کند. تجزیهٔ $\xi^2 - \zeta^2 = (\xi - \zeta)(\xi + \zeta) = 0$ نیز ریشهٔ سوم را منتفی می‌سازد.
:::

:::::proof[تأیید فرمول ریشهٔ دوم و دسته‌بندی همهٔ ریشه‌ها]

::::step[گام ۱: بررسی خوش‌تعریفی a و b]{uses="H1" cites="complex-field-and-modulus,theorem-existence-of-nth-roots"}
بنا بر قضیهٔ ۱.۳۳(ت) در [[complex-field-and-modulus|میدان مختلط و قدر مطلق]]، داریم $|u| = |\operatorname{Re}(w)| \le |w|$، یعنی $-|w| \le u \le |w|$. بنابراین
$$
\frac{|w| + u}{2} \ge 0, \qquad \frac{|w| - u}{2} \ge 0.
$$
بنا بر [[theorem-existence-of-nth-roots|قضیهٔ وجود ریشهٔ nام]] (همراه با قرارداد $0^{1/2} = 0$)، دو ریشهٔ دوم حقیقیِ نامنفی
$$
a = \left(\frac{|w| + u}{2}\right)^{1/2} \ge 0, \qquad b = \left(\frac{|w| - u}{2}\right)^{1/2} \ge 0
$$
اعداد حقیقیِ به‌طور یکتا تعریف‌شده‌ای هستند.
::::

::::step[گام ۲: محاسبهٔ a^2 - b^2 و 2ab]{uses="H1" cites="complex-field-and-modulus"}
با به توان دو رساندن $a$ و $b$ داریم $a^2 = \frac{|w| + u}{2}$ و $b^2 = \frac{|w| - u}{2}$؛ پس
$$
a^2 - b^2 = \frac{(|w| + u) - (|w| - u)}{2} = u.
$$
افزون بر این، بنا بر تعریف ۱.۳۲ در [[complex-field-and-modulus|میدان مختلط و قدر مطلق]] داریم $|w|^2 = u^2 + v^2$. به همین دلیل:
$$
(2ab)^2 = 4 a^2 b^2 = (|w| + u)(|w| - u) = |w|^2 - u^2 = v^2.
$$
از آنجا که $a \ge 0$ و $b \ge 0$، داریم $2ab \ge 0$. گرفتن ریشهٔ دوم نامنفی از $v^2$ نتیجه می‌دهد:
$$
2ab = \sqrt{v^2} = |v|.
$$
::::

::::step[گام ۳: بررسی z^2 و توان دوم مزدوج مختلط بر حسب علامت v]{uses="H1" cites="strategy-disjunction-and-proof-by-cases,complex-field-and-modulus"}
با استفاده از تعریف ضرب در $\mathbb{C}$ و گام ۲ محاسبه می‌کنیم:
$$
\begin{aligned}
z^2 &= (a + bi)^2 = (a^2 - b^2) + (2ab)i = u + |v|i, \\
(\overline{z})^2 &= (a - bi)^2 = (a^2 - b^2) - (2ab)i = u - |v|i.
\end{aligned}
$$
* اگر $v \ge 0$ باشد، آنگاه $|v| = v$ و بنابراین $z^2 = u + vi = w$.
* اگر $v \le 0$ باشد، آنگاه $-|v| = v$ و بنابراین $(\overline{z})^2 = u + vi = w$.

(وقتی $v = 0$ باشد، هر دو فرمول مقدار $w$ را می‌دهند. اگر $u \ge 0$ باشد، $b = 0$ و $z = \overline{z} = \sqrt{u}$ است؛ و اگر $u < 0$ باشد، $a = 0$ و $b = \sqrt{-u}$ می‌شود، که هر دو عدد $\pm i\sqrt{-u}$ مربعشان برابر $u$ است.)
::::

::::step[گام ۴: شمارش همهٔ ریشه‌های دوم مختلط w]{uses="H1" cites="field-axioms-and-arithmetic-props,strategy-existence-and-uniqueness"}
قرار دهید $\zeta = z$ اگر $v \ge 0$ و $\zeta = \overline{z}$ اگر $v < 0$. بنا بر گام ۳، داریم $\zeta^2 = w$، و بنابراین $(-\zeta)^2 = (-1)^2 \zeta^2 = \zeta^2 = w$ نیز برقرار است.

فرض کنید $\xi \in \mathbb{C}$ *هر* عدد مختلطی باشد که در $\xi^2 = w$ صدق کند. آنگاه $\xi^2 = \zeta^2$ است، پس
$$
(\xi - \zeta)(\xi + \zeta) = \xi^2 - \zeta^2 = 0.
$$
چون $\mathbb{C}$ یک میدان است، گزارهٔ ۱.۱۶(ب) در [[field-axioms-and-arithmetic-props|اصول موضوع میدان]] نتیجه می‌دهد که یا $\xi - \zeta = 0$ یا $\xi + \zeta = 0$، یعنی $\xi \in \{\zeta, -\zeta\}$. بنابراین $w$ *حداکثر دو* ریشهٔ دوم دارد که همان $\zeta$ و $-\zeta$ هستند.

در پایان، تساوی $\zeta = -\zeta$ برقرار است اگر و تنها اگر $2\zeta = 0$ باشد. چون $2 \neq 0$ در $\mathbb{C}$ است، این معادل $\zeta = 0$ و در نتیجه $w = \zeta^2 = 0$ است:
* **اگر $w \neq 0$ باشد:** آنگاه $\zeta \neq 0$ است، پس $\zeta \neq -\zeta$ و $w$ دارای **دقیقاً دو ریشهٔ دوم متمایز** مختلط یعنی $\zeta$ و $-\zeta$ است.
* **اگر $w = 0$ باشد (تنها استثنا):** آنگاه $\zeta = 0 = -\zeta$، پس $0$ **تنها** ریشهٔ دوم مختلط $0$ است. $\blacksquare$
::::

:::::

::::::

:::pitfall[خطاهای رایج و حالت‌های مرزی]
1. **نوشتن $\sqrt{v^2} = v$ بدون بررسی علامت:** از $a \ge 0$ و $b \ge 0$ فقط می‌دانیم $2ab \ge 0$، پس $2ab = \sqrt{v^2} = |v|$. دقیقاً به همین دلیل است که برای $v \ge 0$ داریم $z^2 = w$، حال آنکه برای $v \le 0$ داریم $(\overline{z})^2 = w$.
2. **نشان دادن دو ریشه بدون اثبات نبودن ریشهٔ سوم:** یافتن $\zeta$ و $-\zeta$ وقتی $w \neq 0$ فقط وجود *حداقل* دو ریشه را نشان می‌دهد. برای اثبات وجود *حداکثر* دو ریشه همچنان باید $\xi^2 - \zeta^2 = (\xi - \zeta)(\xi + \zeta) = 0$ را در میدان $\mathbb{C}$ (گزارهٔ ۱.۱۶(ب)) تجزیه کرد.
3. **فراموش کردن حالت مرزی $v = 0, u < 0$:** هنگامی که $w = u < 0$ روی محور حقیقی منفی قرار دارد، $a = 0$ و $b = \sqrt{-u} > 0$ دو ریشهٔ موهومی محض $\pm i\sqrt{-u}$ را می‌دهند که چون $w \neq 0$ همچنان متمایزند.
:::

:::remark[نگرش کلان و پیوندها]
این تمرین معادلهٔ درجهٔ دوم $\xi^2 = w$ را در $\mathbb{C}$ به شکل کاملاً جبری و تنها با کمک ریشهٔ دوم حقیقی ([[theorem-existence-of-nth-roots|قضیهٔ وجود ریشهٔ nام]])، بدون توابع مثلثاتی یا زاویهٔ قطبی حل می‌کند (مقایسه کنید با [[rudin-ch1-ex-11|تمرین ۱.۱۱]]). همراه با فرمول کلی درجهٔ دوم، این نتیجه نشان می‌دهد که هر چندجمله‌ای درجهٔ دوم روی $\mathbb{C}$ به عامل‌های خطی تجزیه می‌شود که ساده‌ترین حالت قضیهٔ اساسی جبر است.
:::
