---
uid: MK-7DP0DF
kind: problem
subtype: university_proof
slug: rudin-ch2-ex-10
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:a28158fb382e"
translators:
  - "process:ai-translator/2.0"
title_fa: تمرین ۲.۱۰ رودین — متریک گسسته، مجموعه‌های باز، بسته و فشرده
title_en: "Rudin Ex. 2.10 — Discrete Metric: Open, Closed, and Compact Subsets"
slogan_fa: در فضای متری گسسته، هر زیرمجموعه هم باز و هم بسته است، اما زیرمجموعه‌ها فقط در صورت متناهی بودن فشرده‌اند
slogan_en: In a discrete metric space, every subset is both open and closed, while a subset is compact if and only if it is finite.
msc_primary: '54E35'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: analyze
bloom_knowledge: conceptual
dok: 3
sources:
  - rudin-pma-3e#Ch2.Ex10:p44
authors:
  - human:arsalan-dalvand
created: '2026-12-04T15:15:00Z'
updated: '2026-12-04T15:15:00Z'
rel_requires:
  - metric-spaces-and-standard-examples
  - neighborhoods-limit-points-and-open-closed-sets
  - open-closed-duality-and-arbitrary-unions
  - open-covers-and-compact-sets
rel_applies_theorem:
  - open-closed-duality-and-arbitrary-unions
rel_uses_technique:
  - strategy-disjunction-and-proof-by-cases
  - strategy-conjunction-and-biconditional-proofs
tags:
  - متریک_گسسته
  - فضای_متری
  - هم_باز_و_هم_بسته
  - فشردگی
  - رودین
---

:::question[تمرین ۲.۱۰ — فضای متری گسسته]{#problem}
فرض کنید :hyp[$X$ یک مجموعهٔ نامتناهی باشد]{#H1}. برای $p \in X$ و $q \in X$، تعریف کنید:
:hyp[$d(p, q) = \begin{cases} 1 & (\text{if } p \neq q), \\ 0 & (\text{if } p = q). \end{cases}$]{#H2}
ثابت کنید این یک متریک است. کدام زیرمجموعه‌های فضای متری حاصل باز هستند؟ کدام‌ها بسته هستند؟ کدام‌ها فشرده هستند؟
:::

:::hint[راهنمایی ۱: صورت‌بندی و چیدمان]{#tier-1 tier=1 foldable}
سه اصل موضوع متریک را در تعریف ۲.۱۵ رودین ([[metric-spaces-and-standard-examples|فضای متری و مثال‌های استاندارد]]) بررسی کنید. برای نامساوی مثلثی $d(p, q) \le d(p, r) + d(r, q)$، برهان را به دو حالت $p = q$ و $p \neq q$ تقسیم کنید.
:::

:::hint[راهنمایی ۲: ایدهٔ کلیدی و ابزارها]{#tier-2 tier=2 foldable}
گوی باز $N_{1/2}(p)$ را برای $p \in X$ دلخواه محاسبه کنید. چه نقاطی $q \in X$ در شرط $d(p, q) < 1/2$ صدق می‌کنند؟ پس از شناختن $N_{1/2}(p)$، تعریف ۲.۱۸(ج)، قضیهٔ ۲.۲۳ ([[open-closed-duality-and-arbitrary-unions|دوگانی باز و بسته و پایداری تحت اجتماع و اشتراک]]) و تعریف ۲.۳۲ ([[open-covers-and-compact-sets|پوشش باز و مجموعه‌های فشرده]]) را بیازمایید.
:::

:::hint[راهنمایی ۳: اسکلت برهان]{#tier-3 tier=3 foldable}
1. **اصول متریک:** نامنفی بودن و تقارن مستقیم از تعریف برمی‌آید؛ برای $p \neq q$، دست‌کم یکی از $p \neq r$ یا $r \neq q$ برقرار است که می‌دهد $d(p, r) + d(r, q) \ge 1 = d(p, q)$.
2. **باز و بسته:** چون $N_{1/2}(p) = \{p\}$ است، هر زیرمجموعهٔ $E \subseteq X$ باز است و بنابراین هر زیرمجموعهٔ $E = (E^c)^c$ بسته نیز هست.
3. **فشرده:** هر مجموعهٔ متناهی در هر فضای متری فشرده است؛ برعکس، هر زیرمجموعهٔ فشردهٔ $K$ را با پوشش باز تک‌عضوی‌های $\bigl\{N_{1/2}(p) \mid p \in K\bigr\} = \bigl\{\{p\} \mid p \in K\bigr\}$ بپوشانید تا متناهی بودن $K$ نتیجه شود.
:::

::::::solution[راه‌حل کامل و استوار]{#solution foldable}

:::tip[جرقهٔ کلیدی]
چون متریک $d$ تنها مقدارهای $0$ و $1$ می‌گیرد، گوی باز $N_{1/2}(p)$ به تک‌عضوی $\{p\}$ فروکاسته می‌شود. در نتیجه، تک‌عضوی‌ها بازند، هر زیرمجموعه هم باز و هم بسته است، و فشردگی به متناهی بودن برمی‌گردد.
:::

:::::proof[بررسی اصول متریک و رده‌بندی زیرمجموعه‌ها]

::::step[گام ۱: اثبات متریک بودن d روی X]{uses="H1,H2" cites="metric-spaces-and-standard-examples,strategy-disjunction-and-proof-by-cases"}
سه اصل موضوع تعریف ۲.۱۵ رودین ([[metric-spaces-and-standard-examples|فضای متری و مثال‌های استاندارد]]) را برای $p, q, r \in X$ دلخواه بررسی می‌کنیم:

1. **نامنفی بودن (مثبت بودن):** بنا بر تعریف، هر گاه $p \neq q$ باشد $d(p, q) = 1 > 0$ و هر گاه $p = q$ باشد $d(p, q) = 0$ است.
2. **تقارن:** اگر $p = q$ باشد، آنگاه $q = p$ است و $d(p, q) = 0 = d(q, p)$. اگر $p \neq q$ باشد، آنگاه $q \neq p$ است و $d(p, q) = 1 = d(q, p)$.
3. **نامساوی مثلثی:**
   * اگر $p = q$ باشد، آنگاه $d(p, q) = 0 \le d(p, r) + d(r, q)$، زیرا $d(p, r) \ge 0$ و $d(r, q) \ge 0$.
   * اگر $p \neq q$ باشد، آنگاه $d(p, q) = 1$. ناممکن است که هم‌زمان $p = r$ و $r = q$ برقرار باشند (در غیر این صورت $p = q$ می‌شود)، پس دست‌کم یکی از $p \neq r$ یا $r \neq q$ درست است. در نتیجه، دست‌کم یکی از دو مقدار $d(p, r)$ یا $d(r, q)$ برابر $1$ و دیگری نامنفی است، پس
     $$
     d(p, q) = 1 \le d(p, r) + d(r, q).
     $$

بنابراین $(X, d)$ یک فضای متری است (که *فضای متری گسسته* روی $X$ نامیده می‌شود).
::::

::::step[گام ۲: رده‌بندی همهٔ زیرمجموعه‌های باز]{uses="H2" cites="neighborhoods-limit-points-and-open-closed-sets"}
**ادعا:** **هر** زیرمجموعهٔ $E \subseteq X$ در $(X, d)$ باز است.

نخست، برای هر $p \in X$ همسایگی $N_{1/2}(p)$ به شعاع $1/2$ را در نظر بگیرید:
$$
N_{1/2}(p) = \{\, q \in X \mid d(p, q) < \tfrac{1}{2} \,\}.
$$
از آنجا که $d(p, q) \in \{0, 1\}$ است، $d(p, q) < 1/2$ برقرار است اگر و تنها اگر $d(p, q) = 0$، که بنا بر تعریف یعنی $q = p$. پس $N_{1/2}(p) = \{p\}$.

اکنون زیرمجموعهٔ دلخواه $E \subseteq X$ را در نظر بگیرید. اگر $E = \varnothing$ باشد، به صورت تهی باز است. در غیر این صورت، برای هر $p \in E$ داریم
$$
N_{1/2}(p) = \{p\} \subseteq E,
$$
بنابراین $p$ نقطهٔ درونی $E$ است (تعریف ۲.۱۸(ث) در [[neighborhoods-limit-points-and-open-closed-sets|همسایگی، نقطهٔ حدی و مجموعه‌های باز و بسته]]). پس $E$ باز است.
::::

::::step[گام ۳: رده‌بندی همهٔ زیرمجموعه‌های بسته]{uses="H2" cites="open-closed-duality-and-arbitrary-unions,neighborhoods-limit-points-and-open-closed-sets"}
**ادعا:** **هر** زیرمجموعهٔ $E \subseteq X$ در $(X, d)$ بسته است.

زیرمجموعهٔ دلخواه $E \subseteq X$ را در نظر بگیرید. بنا بر گام ۲، متمم آن یعنی $E^c = X \setminus E$ زیرمجموعه‌ای از $X$ و بنابراین باز است. بنا بر قضیهٔ ۲.۲۳ ([[open-closed-duality-and-arbitrary-unions|دوگانی باز و بسته و پایداری تحت اجتماع و اشتراک]])، $E = (E^c)^c$ بسته است.

*(بررسی مستقیم با نقاط حدی: برای هر $p \in X$، همسایگی $N_{1/2}(p) = \{p\}$ هیچ نقطه‌ای $q \neq p$ ندارد، پس $E' = \varnothing \subseteq E$.)*
::::

::::step[گام ۴: رده‌بندی همهٔ زیرمجموعه‌های فشرده]{uses="H1,H2" cites="open-covers-and-compact-sets,strategy-conjunction-and-biconditional-proofs"}
**ادعا:** زیرمجموعهٔ $K \subseteq X$ فشرده است اگر و تنها اگر $K$ **متناهی** باشد.

1. **($\Longleftarrow$) زیرمجموعه‌های متناهی فشرده‌اند:** اگر $K = \varnothing$ باشد، زیرخانوادهٔ تهی از هر پوشش باز، $K$ را می‌پوشاند. فرض کنید $K = \{p_1, \dots, p_n\}$ ناتهی و $\{G_\alpha\}$ یک پوشش باز دلخواه از $K$ باشد. برای هر $i \in \{1, \dots, n\}$ اندیس $\alpha_i$ را چنان برگزینید که $p_i \in G_{\alpha_i}$؛ آنگاه $\{G_{\alpha_1}, \dots, G_{\alpha_n}\}$ یک زیرپوشش متناهی است ([[open-covers-and-compact-sets|پوشش باز و مجموعه‌های فشرده]]).
2. **($\implies$) زیرمجموعه‌های فشرده متناهی‌اند:** فرض کنید $K \subseteq X$ فشرده باشد. برای هر $p \in K$، مجموعهٔ تک‌عضوی $\{p\} = N_{1/2}(p)$ بنا بر گام ۲ در $X$ باز است و $K = \bigcup_{p \in K} \{p\}$. بنابراین
   $$
   \mathcal{U} = \bigl\{\, \{p\} \;\big|\; p \in K \,\bigr\}
   $$
   یک پوشش باز از $K$ است. بنا بر تعریف ۲.۳۲، $\mathcal{U}$ دارای زیرپوشش متناهی است، یعنی عضوهایی چون $p_1, \dots, p_n \in K$ (و صفر عضو وقتی $K = \varnothing$) وجود دارند که
   $$
   K \subseteq \{p_1\} \cup \dots \cup \{p_n\}.
   $$
   چون هر $p_i \in K$ است، داریم $K = \{p_1, \dots, p_n\}$ و لذا $K$ متناهی است.

به‌طور خاص، از آنجا که $X$ نامتناهی است، خود $X$ بسته و کران‌دار است (زیرا $d(p, q) < 2$ برای همهٔ $p, q \in X$) ولی فشرده **نیست**. $\blacksquare$
::::

:::::

::::::

:::pitfall[خطاهای رایج و حالت‌های مرزی]
1. **نتیجه گرفتن فشردگی $X$ از بسته و کران‌دار بودن آن:** هر زیرمجموعهٔ $(X, d)$ بسته و کران‌دار است (درون $N_2(p_0)$ برای هر $p_0 \in X$ ثابت جای دارد). با این حال، هر زیرمجموعهٔ نامتناهی فشرده نیست. هم‌ارزی هاینه–بورل یعنی «بسته و کران‌دار $\iff$ فشرده» ویژهٔ $\mathbb{R}^k$ است، **نه** فضاهای متری عمومی (ببینید [[pitfall-closed-bounded-not-compact|دام: بسته و کران‌دار همیشه فشرده نیست]]).
2. **ضد و نقیض پنداشتن «باز» و «بسته»:** در اینجا، هر زیرمجموعه — از جمله $\varnothing$، تک‌عضوی‌ها و خود $X$ — هم باز و هم بسته است.
3. **چرا رودین $X$ را نامتناهی فرض می‌کند:** اصول متریک و هم‌باز و هم‌بسته بودن همهٔ زیرمجموعه‌ها برای $X$ متناهی نیز برقرار است. اما وقتی $X$ متناهی باشد *همهٔ* زیرمجموعه‌ها فشرده‌اند؛ نامتناهی گرفتن $X$ وجود زیرمجموعه‌های بسته و کران‌دارِ نافشرده را تضمین می‌کند.
:::

:::remark[نگرش کلان و پیوندها]
متریک گسسته ظریف‌ترین توپولوژی ممکن را روی یک مجموعهٔ $X$ پدید می‌آورد: تک‌عضوی‌ها بازند و هر زیرمجموعه هم باز و هم بسته است. هیچ دنباله‌ای همگرا نیست مگر آن‌که سرانجام ثابت شود، و فشردگی به متناهی بودن فروکاسته می‌شود. این فضا مثال نقض استاندارد همگانی برای تفکیک مفاهیم توپولوژیکی هم‌ارز در $\mathbb{R}^k$ (مانند بسته و کران‌دار بودن در برابر فشردگی، یا همبندی در برابر داشتن زیرمجموعه‌های سرهِ هم باز و هم بسته) به شمار می‌رود.
:::
