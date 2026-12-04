---
uid: MK-BG8PPB
kind: problem
subtype: university_proof
slug: rudin-ch2-ex-23
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:cf0d5a5ff721"
translators:
  - "process:ai-translator/2.0"
title_fa: تمرین ۲.۲۳ رودین — پایهٔ شمارای هر فضای متری جدایی‌پذیر
title_en: Rudin Ex. 2.23 — Countable Base of a Separable Metric Space
aliases: []
slogan_fa: ساخت پایهٔ شمارا برای هر فضای متری جدایی‌پذیر با گوی‌های باز به شعاع گویا و مرکز در زیرمجموعهٔ شمارای چگال
slogan_en: Every separable metric space has a countable base consisting of rational-radius balls centered in a countable dense subset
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
  - rudin-pma-3e#Ex2.23:p45
authors:
  - human:arsalan-dalvand
created: '2026-12-04T15:20:00Z'
updated: '2026-12-04T15:20:00Z'
rel_requires:
  - metric-spaces-and-standard-examples
  - neighborhoods-limit-points-and-open-closed-sets
  - neighborhoods-open-and-infinite-limit-points
  - countable-union-and-countability-of-q
  - archimedean-property-and-density-of-q
rel_applies_theorem:
  - neighborhoods-open-and-infinite-limit-points
  - countable-union-and-countability-of-q
  - archimedean-property-and-density-of-q
rel_uses_technique:
  - strategy-proving-universal-goals
  - strategy-proving-existential-goals
tags:
  - فضای_جدایی‌پذیر
  - پایه_شمارا
  - فضای_متری
  - گوی_باز
  - رودین_فصل_۲
---

:::question[تمرین ۲.۲۳ — پایهٔ شمارای فضای متری جدایی‌پذیر]{#problem}
خانواده‌ای چون $\{V_\alpha\}$ از زیرمجموعه‌های باز $X$ را یک *پایه* (base) برای $X$ می‌نامند هرگاه حکم زیر برقرار باشد: به ازای هر $x \in X$ و هر مجموعهٔ باز $G \subseteq X$ به‌طوری که $x \in G$، برای اندیسی چون $\alpha$ داشته باشیم $x \in V_\alpha \subseteq G$. به سخن دیگر، هر مجموعهٔ باز در $X$ اجتماع زیرخانواده‌ای از $\{V_\alpha\}$ است.

ثابت کنید هر فضای متری جدایی‌پذیر دارای یک پایهٔ شمارا است.

*راهنمایی:* همهٔ همسایگی‌های با شعاع گویا و مرکز در یک زیرمجموعهٔ شمارای چگال از $X$ را در نظر بگیرید.
:::

:::hint[راهنمایی ۱: صورت‌بندی و چیدمان]{#tier-1 tier=1 foldable}
فرض کنید $D$ یک زیرمجموعهٔ شمارای چگال از $(X, d)$ باشد و $\mathbb{Q}_+ = \{r \in \mathbb{Q} : r > 0\}$. خانوادهٔ $\mathcal{B} = \{N_r(p) : p \in D,\; r \in \mathbb{Q}_+\}$ را در نظر بگیرید. باید سه چیز را نشان دهید: هر عضو $\mathcal{B}$ باز است، $\mathcal{B}$ شمارا است، و $\mathcal{B}$ در شرط پایه برای هر $x \in G$ (با $G$ باز) صدق می‌کند.
:::

:::hint[راهنمایی ۲: ایدهٔ کلیدی و ابزارها]{#tier-2 tier=2 foldable}
اگر $x \in G$ و $G$ باز باشد، شعاعی چون $\varepsilon > 0$ وجود دارد به‌طوری که $N_\varepsilon(x) \subseteq G$. عدد گویای $r \in \mathbb{Q}_+$ را با شرط $r < \varepsilon / 2$ برگزینید و سپس با تکیه بر چگالی $D$ نقطه‌ای چون $p \in D \cap N_r(x)$ بیابید. بنا بر نامساوی مثلثی داریم $x \in N_r(p) \subseteq N_\varepsilon(x) \subseteq G$.
:::

:::hint[راهنمایی ۳: اسکلت برهان]{#tier-3 tier=3 foldable}
1. نشان دهید هر $N_r(p) \in \mathcal{B}$ بنا بر قضیهٔ ۲.۱۹ رودین ([[neighborhoods-open-and-infinite-limit-points|باز بودن همسایگی و بی‌نهایت نقطه در اطراف نقطهٔ حدی]]) باز است.
2. ثابت کنید $\mathcal{B} = \bigcup_{p \in D} \{N_r(p) : r \in \mathbb{Q}_+\}$ بنا بر نتیجهٔ قضیهٔ ۲.۱۲ رودین حداکثر شمارا (و هرگاه $X$ نامتناهی باشد، دقیقاً شمارای نامتناهی) است.
3. به ازای $x \in G$ ($G$ باز)، شعاع $\varepsilon > 0$ را با $N_\varepsilon(x) \subseteq G$ بیابید، $r \in \mathbb{Q} \cap (0, \varepsilon/2)$ برگزینید، $p \in D \cap N_r(x)$ را پیدا کنید و با نامساوی مثلثی نشان دهید $x \in N_r(p) \subseteq N_\varepsilon(x) \subseteq G$.
4. همچنین هم‌ارزی میان شرط نقطه‌ای پایه و عبارت «هر مجموعهٔ باز اجتماع زیرخانواده‌ای از $\{V_\alpha\}$ است» را تأیید کنید.
:::

::::::solution[راه‌حل کامل و استوار]{#solution foldable}

:::::proof[ساخت و بررسی پایهٔ شمارا برای فضای متری جدایی‌پذیر]{#proof-ex23}

::::step[گام ۱: تعریف خانوادهٔ نامزد $\mathcal{B}$ و بررسی باز بودن اعضای آن]{#step-1 cites="metric-spaces-and-standard-examples,neighborhoods-open-and-infinite-limit-points"}
فرض کنید $(X, d)$ یک فضای متری جدایی‌پذیر باشد. بنا بر تعریف، $X$ شامل یک زیرمجموعهٔ شمارای چگال $D \subseteq X$ است. (در اینجا نیز مانند تمرین‌های ۲.۲۲ تا ۲.۲۵، واژهٔ «شمارا» تحت قرارداد «حداکثر شمارا» فضاهای متناهی را هم در بر می‌گیرد: اگر $X = \emptyset$ باشد، $\mathcal{B} = \emptyset$ به‌طور تهی یک پایهٔ حداکثر شمارا است؛ اگر $X$ متناهی و ناتهی باشد، $D = X$ متناهی است و هر خانواده از زیرمجموعه‌های $X$ متناهی خواهد بود. در ادامه $X$ ناتهی کلی را یکپارچه بررسی می‌کنیم و نشان می‌دهیم هرگاه $X$ نامتناهی باشد، $\mathcal{B}$ شمارای نامتناهی است.)

قرار دهید $\mathbb{Q}_+ = \{ r \in \mathbb{Q} : r > 0 \}$ مجموعهٔ اعداد گویای مثبت، و تعریف کنید:

$$
\mathcal{B} = \{ N_r(p) : p \in D,\; r \in \mathbb{Q}_+ \},
$$

که در آن $N_r(p) = \{ y \in X : d(p, y) < r \}$. بنا بر [[neighborhoods-open-and-infinite-limit-points|قضیهٔ ۲.۱۹ رودین]]، هر همسایگی $N_r(p)$ در $X$ یک زیرمجموعهٔ باز از $X$ است.
::::

::::step[گام ۲: $\mathcal{B}$ شمارا است]{#step-2 uses="step-1" cites="countable-union-and-countability-of-q,countable-sets-and-infinite-subsets,rudin-countability-bridge"}
از آنجا که $\mathbb{Q}$ شمارا است ([[countable-union-and-countability-of-q|نتیجهٔ قضیهٔ ۲.۱۳ رودین]]) و $\mathbb{Q}_+ \subseteq \mathbb{Q}$ نامتناهی است، $\mathbb{Q}_+$ شمارا است ([[countable-sets-and-infinite-subsets|قضیهٔ ۲.۸ رودین]]). به ازای هر $p \in D$، نگاشت $r \mapsto N_r(p)$ مجموعهٔ $\mathbb{Q}_+$ را به‌طور پوشا به $\mathcal{B}_p = \{ N_r(p) : r \in \mathbb{Q}_+ \}$ می‌برد، پس $\mathcal{B}_p$ حداکثر شمارا است. چون $D$ حداکثر شمارا است و

$$
\mathcal{B} = \bigcup_{p \in D} \mathcal{B}_p,
$$

نتیجهٔ قضیهٔ ۲.۱۲ رودین ([[countable-union-and-countability-of-q|شمارایی اجتماع شمارا]]) حکم می‌کند که $\mathcal{B}$ حداکثر شمارا است. (به‌طور هم‌ارز، اگر $D = \{p_n\}$ و $\mathbb{Q}_+ = \{r_m\}$ باشد، $\mathcal{B}$ برد خانوادهٔ اندیس‌دار $\{N_{r_m}(p_n)\}_{m, n \in \mathbb{N}}$ است.)

افزون بر این، اگر $X$ نامتناهی باشد، $\mathcal{B}$ به‌طور واقعی شمارای نامتناهی به معنای تعریف ۲.۴ رودین است: به ازای هر عدد صحیح $N \ge 1$، $N$ نقطهٔ متمایز $x_1, \dots, x_N \in X$ را برگزینید و $\delta = \min_{1 \le i < j \le N} d(x_i, x_j) > 0$ قرار دهید. با انتخاب $r \in \mathbb{Q}_+$ چنان که $r < \delta / 4$ و یافتن $p_i \in D \cap N_r(x_i)$ برای هر $i$، بنا بر نامساوی مثلثی داریم $x_i \in N_r(p_i) \subseteq N_{\delta/2}(x_i)$، پس $N_r(p_1), \dots, N_r(p_N)$ شامل $N$ عضو ناتهی و دوبه‌دو مجزای $\mathcal{B}$ هستند. چون $N$ دلخواه است، $\mathcal{B}$ نامتناهی و در نتیجه شمارای نامتناهی است.
::::

::::step[گام ۳: بررسی شرط پایه]{#step-3 uses="step-1" cites="neighborhoods-limit-points-and-open-closed-sets,archimedean-property-and-density-of-q"}
فرض کنید $x \in X$ و $G \subseteq X$ یک مجموعهٔ باز باشد به‌طوری که $x \in G$. از آنجا که $G$ باز است، $x$ نقطهٔ درونی $G$ است ([[neighborhoods-limit-points-and-open-closed-sets|تعریف ۲.۱۸(e)–(f) رودین]])، پس شعاعی چون $\varepsilon > 0$ وجود دارد به‌طوری که

$$
N_\varepsilon(x) \subseteq G.
$$

چون $0 < \varepsilon / 2$ است، بنا بر چگالی $\mathbb{Q}$ در $\mathbb{R}$ ([[archimedean-property-and-density-of-q|قضیهٔ ۱.۲۰(b) رودین]]) عدد گویای $r \in \mathbb{Q}$ وجود دارد به‌طوری که

$$
0 < r < \frac{\varepsilon}{2}.
$$

به‌ویژه، $r \in \mathbb{Q}_+$. سپس، از آنجا که $D$ در $X$ چگال است، $x$ یا عضوی از $D$ است یا نقطهٔ حدی $D$. در هر دو حالت، همسایگی $N_r(x)$ شامل نقطه‌ای چون $p \in D$ است (اگر $x \in D$ باشد، $p = x$ بگیرید؛ اگر $x \in D'$ باشد، $N_r(x)$ شامل $p \in D$ با $p \neq x$ است).

چون $d(p, x) = d(x, p) < r$، داریم $x \in N_r(p)$. برای نشان دادن $N_r(p) \subseteq N_\varepsilon(x)$، نقطهٔ $y \in N_r(p)$ را دلخواه در نظر بگیرید. آنگاه $d(y, p) < r$ است، پس بنا بر نامساوی مثلثی،

$$
d(y, x) \le d(y, p) + d(p, x) < r + r = 2r < \varepsilon.
$$

بنابراین $y \in N_\varepsilon(x) \subseteq G$. از آنجا که $y \in N_r(p)$ دلخواه بود، نتیجه می‌گیریم

$$
x \in N_r(p) \subseteq N_\varepsilon(x) \subseteq G,
$$

که در آن $N_r(p) \in \mathcal{B}$ است. پس $\mathcal{B}$ یک پایهٔ شمارا برای $X$ است.
::::

::::step[گام ۴: هم‌ارزی با صورت‌بندی اجتماع]{#step-4 uses="step-3"}
برای تکمیل برهان، تذکر رودین را بررسی می‌کنیم («به سخن دیگر، هر مجموعهٔ باز در $X$ اجتماع زیرخانواده‌ای از $\{V_\alpha\}$ است»):
* اگر $\{V_\alpha\}$ در شرط پایه صدق کند و $G \subseteq X$ باز باشد، آنگاه به ازای هر $x \in G$ اندیسی چون $\alpha(x)$ وجود دارد به‌طوری که $x \in V_{\alpha(x)} \subseteq G$. با گرفتن اجتماع روی تمام $x \in G$ داریم $G \subseteq \bigcup_{x \in G} V_{\alpha(x)} \subseteq G$، پس $G = \bigcup_{x \in G} V_{\alpha(x)}$ (و اگر $G = \emptyset$ باشد، اجتماع تهی برابر $\emptyset$ است).
* برعکس، اگر هر مجموعهٔ باز $G \subseteq X$ اجتماع زیرخانواده‌ای از $\{V_\alpha\}$ باشد و $x \in G$، آنگاه $x$ دست‌کم در یکی از مجموعه‌های $V_\alpha$ آن زیرخانواده قرار دارد، پس $x \in V_\alpha \subseteq G$.
::::

:::::

::::::

:::pitfall[خطاهای رایج و حالت‌های مرزی]
1. **انتخاب $r < \varepsilon$ به جای $r < \varepsilon / 2$:** اگر تنها $r < \varepsilon$ بگیرید و $p \in D \cap N_r(x)$ را انتخاب کنید، نامساوی مثلثی فقط $d(y, x) < 2r$ می‌دهد که می‌تواند تا $2\varepsilon$ برسد و از $N_\varepsilon(x) \subseteq G$ بیرون بزند. نصف کردن شعاع ($0 < r < \varepsilon / 2$) برقراری $2r < \varepsilon$ را تضمین می‌کند.
2. **انتخاب گوی پایه به مرکز خود $x$ به‌طور مستقیم:** نقطهٔ $x \in X$ لزوماً در زیرمجموعهٔ شمارای چگال $D$ قرار ندارد، پس $N_r(x)$ عموماً در $\mathcal{B}$ *نیست*! باید مرکز را از $x$ به نقطهٔ نزدیک $p \in D \cap N_r(x)$ منتقل کرد و هم‌زمان $x \in N_r(p)$ را حفظ نمود.
3. **تمایز «شمارا» و «حداکثر شمارا» در فضاهای متناهی در رودین:** بنا بر تعریف ۲.۴ رودین، «شمارا» به معنای شمارای نامتناهی است ([[rudin-countability-bridge|پل شمارایی رودین]]). برای یک فضای متری متناهی $X$، مجموعهٔ توانی $\mathcal{P}(X)$ متناهی است و هیچ خانواده‌ای از زیرمجموعه‌های $X$ نمی‌تواند شمارای نامتناهی باشد؛ بنابراین در تمرین‌های ۲.۲۲ تا ۲.۲۵ «شمارا» به معنای «حداکثر شمارا» به‌کار رفته است، حال آنکه برای هر فضای متری جدایی‌پذیر نامتناهی، $\mathcal{B}$ به‌راستی شمارای نامتناهی است.
:::

:::remark[نگرش کلان و پیوندها]
در توپولوژی عمومی، داشتن پایهٔ شمارا (شمارش‌پذیری دوم) اکیداً قوی‌تر از داشتن زیرمجموعهٔ شمارای چگال (جدایی‌پذیری) است. تمرین ۲.۲۳ نشان می‌دهد که **در ردهٔ فضاهای متری، جدایی‌پذیری داشتن پایهٔ شمارا را نتیجه می‌دهد** (و عکس آن در هر فضای توپولوژیکی با انتخاب یک نقطه از هر مجموعهٔ پایهٔ ناتهی برقرار است؛ نک. [[rudin-ch2-ex-25|تمرین ۲.۲۵ رودین]]). این نتیجه دروازهٔ خاصیت لیندلوف (هر پوشش باز یک فضای متری جدایی‌پذیر دارای زیرپوشش شمارا است) است که بلافاصله در تمرین ۲.۲۶ به کار می‌آید.
:::
