---
uid: MK-FPEG9W
kind: problem
subtype: university_proof
slug: rudin-ch2-ex-30
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:4d18204da3aa"
translators:
  - "process:ai-translator/2.0"
title_fa: تمرین ۲.۳۰ رودین — قضیهٔ رستهٔ بئر در R^k
title_en: Rudin Ex. 30 — Baire Category Theorem in R^k
aliases: []
slogan_fa: اثبات قضیهٔ رستهٔ بئر در R^k برای هر دو صورت‌بندی هم‌ارز (اجتماع شمارای مجموعه‌های بسته با درون تهی و اشتراک شمارای مجموعه‌های باز و چگال) با تقلید از برهان قضیهٔ ۲.۴۳
slogan_en: Baire Category Theorem in R^k proved via nested closed balls and compactness, together with the full equivalence of closed-union and dense-open statements
msc_primary: '54E35'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: evaluate
bloom_knowledge: conceptual
dok: 4
sources:
  - rudin-pma-3e#Ex2.30:p45-46
authors:
  - human:arsalan-dalvand
created: '2026-12-04T15:20:00Z'
updated: '2026-12-04T15:20:00Z'
rel_requires:
  - proof-uncountability-of-perfect-sets
  - theorem-heine-borel
  - cantor-intersection-theorem-compact
  - open-closed-duality-and-arbitrary-unions
  - neighborhoods-limit-points-and-open-closed-sets
rel_applies_theorem:
  - theorem-heine-borel
  - cantor-intersection-theorem-compact
  - open-closed-duality-and-arbitrary-unions
rel_uses_technique:
  - strategy-reexpressing-negations-and-contradiction
  - recursion-theorem
tags:
  - قضیه_رسته_بئر
  - مجموعه‌های_باز_و_چگال
  - درون_مجموعه
  - مجموعه_فشرده
  - قضیه_هاینه_بورل
  - رودین_فصل_۲
---

:::question[تمرین ۲.۳۰ — قضیهٔ رستهٔ بئر در $\mathbb{R}^k$]{#problem}
برهان قضیهٔ ۲.۴۳ ([[proof-uncountability-of-perfect-sets]]) را الگوبرداری کنید تا نتیجهٔ زیر به دست آید:

اگر $\mathbb{R}^k = \bigcup_{n=1}^\infty F_n$ باشد، که در آن هر $F_n$ زیرمجموعهٔ بسته‌ای از $\mathbb{R}^k$ است، آنگاه دست‌کم یکی از $F_n$ها دارای درونِ ناتهی است.

*بیان هم‌ارز:* اگر $G_n$ زیرمجموعه‌ای باز و چگال از $\mathbb{R}^k$ برای $n = 1, 2, 3, \dots$ باشد، آنگاه $\bigcap_{n=1}^\infty G_n$ ناتهی است (در حقیقت، در $\mathbb{R}^k$ چگال است).

*(این حالتی خاص از قضیهٔ بئر است؛ برای حالت کلی به تمرین ۲۲ فصل ۳ بنگرید.)*
:::

:::hint[راهنمایی ۱: صورت‌بندی و چیدمان]{#tier-1 tier=1 foldable}
ابتدا هم‌ارزی بیان «اجتماع بسته‌ها» و بیان «بازهای چگال» را از راه متمم‌های $G_n = F_n^c$ برقرار کنید: مجموعهٔ بستهٔ $F$ درون تهی دارد اگر و تنها اگر $G = F^c$ باز و چگال باشد. سپس برای بیان باز و چگال، درون یک گوی بازِ ناتهیِ *دلخواه* $V_0 \subseteq \mathbb{R}^k$ نقطه‌ای از $\bigcap_{n=1}^\infty G_n$ بیابید.
:::

:::hint[راهنمایی ۲: ایدهٔ کلیدی و ابزارها]{#tier-2 tier=2 foldable}
برهان [[proof-uncountability-of-perfect-sets|قضیهٔ ۲.۴۳]] را الگوبرداری کنید: از آنجا که هر $G_n$ باز و چگال است، اگر $B_{n-1}$ یک گوی بازِ ناتهی باشد (با $B_0 = V_0$)، اشتراک $B_{n-1} \cap G_n$ ناتهی و باز است. نقطهٔ $x_n \in B_{n-1} \cap G_n$ و شعاع $r_n > 0$ را چنان برگزینید که گوی بستهٔ $\{y \in \mathbb{R}^k : |y - x_n| \le r_n\}$ درون $B_{n-1} \cap G_n$ جای گیرد. سپس قضیهٔ هاینه–بورل ([[theorem-heine-borel]]) و اشتراک آشیانه‌ای مجموعه‌های فشرده ([[cantor-intersection-theorem-compact]]) را به کار ببرید.
:::

:::hint[راهنمایی ۳: اسکلت برهان]{#tier-3 tier=3 foldable}
1. هم‌ارزی صورت‌بندیِ اجتماعِ بسته‌ها و صورت‌بندیِ بازهای چگال را ثابت کنید (با $G_n = F_n^c$ و پوشاندن $\mathbb{R}^k$ به وسیلهٔ انتقال‌های گویای $\mathbf{q} + V_0$).

2. یک گوی بازِ ناتهی و دلخواه $V_0 \subseteq \mathbb{R}^k$ را ثابت بگیرید و قرار دهید $B_0 = V_0$.

3. به‌صورت بازگشتی گوی‌های باز $B_n = N_{r_n}(x_n)$ ($n \ge 1$) با $r_n > 0$ بسازید به‌طوری که $K_n = \{y \in \mathbb{R}^k : |y - x_n| \le r_n\} \subseteq B_{n-1} \cap G_n$.

4. هر $K_n$ بسته، کران‌دار و ناتهی است، پس بنا بر [[theorem-heine-borel]] فشرده و آشیانه‌ای است ($K_1 \supseteq K_2 \supseteq \dots$). بنا بر [[cantor-intersection-theorem-compact]]، انتخاب $x \in \bigcap_{n=1}^\infty K_n$ می‌دهد $x \in V_0 \cap \bigcap_{n=1}^\infty G_n$؛ پس اشتراک ناتهی و چگال است.
:::

::::::solution[راه‌حل کامل و استوار]{#solution foldable}

:::tip[جرقهٔ کلیدی]
چون هر $G_n$ باز و چگال است، در هر گام یک گوی بستهٔ کوچک‌تر $K_n$ را درون گوی باز قبلی $B_{n-1}$ و درون $G_n$ جای می‌دهیم. فشردگی گوی‌های بسته و کران‌دار در $\mathbb{R}^k$ اشتراک $\bigcap_{n=1}^\infty K_n$ را درون هر گوی آغازین $V_0$ ناتهی نگه می‌دارد.
:::

ابتدا بیان مجموعه‌های باز و چگال را مستقیم ثابت می‌کنیم تا هم ناتهی بودن و هم چگال بودن $\bigcap_{n=1}^\infty G_n$ به دست آید. سپس هم‌ارزی کامل آن را با بیان اجتماع مجموعه‌های بسته نشان می‌دهیم.

:::::proof[برهان مستقیم بیان باز و چگال با گوی‌های بستهٔ تو در تو]{#proof-baire-dense-open}

::::step[گام ۱: تقلیل به اشتراک با یک گوی باز ناتهی و دلخواه]{#step-1 cites="neighborhoods-limit-points-and-open-closed-sets"}
فرض کنید $\{G_n\}_{n=1}^\infty$ دنباله‌ای از زیرمجموعه‌های باز و چگال در $\mathbb{R}^k$ باشد. برای آنکه هم‌زمان ثابت کنیم $\bigcap_{n=1}^\infty G_n \ne \emptyset$ است و در $\mathbb{R}^k$ چگال است، یک همسایگی بازِ ناتهی و دلخواه $V_0 = N_{r_0}(x_0)$ در $\mathbb{R}^k$ (حول نقطهٔ دلخواه $x_0 \in \mathbb{R}^k$ با شعاع $r_0 > 0$) در نظر می‌گیریم. کافی است نشان دهیم $V_0 \cap \bigcap_{n=1}^\infty G_n \ne \emptyset$.
::::

::::step[گام ۲: ساخت بازگشتی گوی‌های بستهٔ آشیانه‌ای]{#step-2 uses="step-1" cites="proof-uncountability-of-perfect-sets,recursion-theorem"}
قرار دهید $B_0 = V_0$. به‌صورت بازگشتی دنباله‌ای از گوی‌های باز $B_n = N_{r_n}(x_n)$ ($n \ge 1$) و گوی‌های بستهٔ
$$
K_n = \{y \in \mathbb{R}^k : |y - x_n| \le r_n\} \qquad (n \ge 1)
$$
را می‌سازیم به‌طوری که برای هر $n \ge 1$ داشته باشیم $K_n \subseteq B_{n-1} \cap G_n$:

* **پایهٔ ساخت ($n = 1$):** از آنجا که $G_1$ در $\mathbb{R}^k$ چگال است و $B_0$ گوی بازِ ناتهی است، داریم $B_0 \cap G_1 \ne \emptyset$. افزون بر این، $B_0 \cap G_1$ به‌عنوان اشتراک دو مجموعهٔ باز، باز است. نقطه‌ای چون $x_1 \in B_0 \cap G_1$ برگزینید. بنا بر باز بودن $B_0 \cap G_1$، عددی چون $\delta_1 > 0$ وجود دارد به‌طوری که $N_{\delta_1}(x_1) \subseteq B_0 \cap G_1$. قرار دهید $r_1 = \delta_1 / 2 > 0$ و $B_1 = N_{r_1}(x_1)$. آنگاه:
  $$
  \begin{aligned}
  B_1 \subseteq K_1 &= \{y \in \mathbb{R}^k : |y - x_1| \le r_1\} \\
                     &\subseteq N_{\delta_1}(x_1) \subseteq B_0 \cap G_1.
  \end{aligned}
  $$

* **گام بازگشتی:** فرض کنید $B_n = N_{r_n}(x_n)$ ($r_n > 0$) ساخته شده باشد. چون $B_n$ ناتهی و باز و $G_{n+1}$ چگال و باز است، مجموعهٔ $B_n \cap G_{n+1}$ ناتهی و باز است. نقطه‌ای چون $x_{n+1} \in B_n \cap G_{n+1}$ و عددی چون $\delta_{n+1} > 0$ را چنان برگزینید که $N_{\delta_{n+1}}(x_{n+1}) \subseteq B_n \cap G_{n+1}$. قرار دهید $r_{n+1} = \delta_{n+1} / 2 > 0$ و $B_{n+1} = N_{r_{n+1}}(x_{n+1})$. آنگاه:
  $$
  \begin{aligned}
  B_{n+1} \subseteq K_{n+1} &= \{y \in \mathbb{R}^k : |y - x_{n+1}| \le r_{n+1}\} \\
                            &\subseteq N_{\delta_{n+1}}(x_{n+1}) \subseteq B_n \cap G_{n+1}.
  \end{aligned}
  $$

:::warrant[بسته بودن، کران‌دار بودن و آشیانه‌ای بودن $K_n$]{#warrant-kn-compact}
برای هر $n \ge 1$، متمم $K_n^c = \{y \in \mathbb{R}^k : |y - x_n| > r_n\}$ باز است (بنا بر نامساوی مثلثی، اگر $|y - x_n| > r_n$ باشد و $\eta = |y - x_n| - r_n > 0$ را در نظر بگیریم، آنگاه $N_\eta(y) \subseteq K_n^c$). پس $K_n$ بسته است. همچنین $x_n \in K_n \ne \emptyset$ و $K_n$ کران‌دار است (زیرا در $N_{2r_n}(x_n)$ جای می‌گیرد). افزون بر این، $K_{n+1} \subseteq B_n \subseteq K_n$، پس $K_1 \supseteq K_2 \supseteq K_3 \supseteq \dots$ برقرار است.
:::
::::

::::step[گام ۳: به کار بردن قضیهٔ هاینه–بورل و قضیهٔ اشتراک کانتور]{#step-3 uses="step-2" cites="theorem-heine-borel,cantor-intersection-theorem-compact"}
از آنجا که هر $K_n$ در $\mathbb{R}^k$ بسته و کران‌دار است، بنا بر قضیهٔ هاینه–بورل ([[theorem-heine-borel|قضیهٔ ۲.۴۱]]) هر $K_n$ فشرده است. بنا بر نتیجهٔ قضیهٔ اشتراک کانتور ([[cantor-intersection-theorem-compact|قضیهٔ ۲.۳۶]])، اشتراک دنبالهٔ آشیانه‌ای مجموعه‌های فشردهٔ ناتهی $\{K_n\}_{n=1}^\infty$ ناتهی است:
$$
\bigcap_{n=1}^\infty K_n \ne \emptyset.
$$

نقطه‌ای چون $x \in \bigcap_{n=1}^\infty K_n$ برگزینید. برای هر $n \ge 1$، داریم $x \in K_n \subseteq B_{n-1} \cap G_n \subseteq G_n$، و به‌ویژه برای $n = 1$، داریم $x \in K_1 \subseteq B_0 = V_0$. بنابراین:
$$
x \in V_0 \cap \bigcap_{n=1}^\infty G_n.
$$
از آنجا که $V_0 = N_{r_0}(x_0)$ همسایگی دلخواهی از نقطهٔ دلخواه $x_0 \in \mathbb{R}^k$ بود، هر نقطهٔ $\mathbb{R}^k$ یا در $\bigcap_{n=1}^\infty G_n$ است یا نقطهٔ حدیِ آن است. پس $\bigcap_{n=1}^\infty G_n$ ناتهی و در $\mathbb{R}^k$ چگال است.

:::example[وارسی ملموس روی $K = [0, 1]$ در برابر $(0, 1/n)$]
درون مجموعهٔ فشردهٔ $K = [0, 1] \subseteq \mathbb{R}^1$، زیرمجموعه‌های بستهٔ تو در تو و ناتهیِ $F_n = [0, 1/n]$ فشرده‌اند و در $\bigcap_{n=1}^\infty [0, 1/n] = \{0\} \ne \emptyset$ صدق می‌کنند (به همین ترتیب، $K_n = [1/2 - 1/2^{n+1},\, 1/2 + 1/2^{n+1}]$ در $\{1/2\}$ اشتراک دارند). در مقابل، حذف بسته بودن (و فشردگی) مجموعه‌های بازِ تو در تو و ناتهیِ $U_n = (0, 1/n) \subseteq [0, 1]$ را می‌دهد که به دلیل $0 \notin U_n$ اشتراکشان $\bigcap_{n=1}^\infty (0, 1/n) = \emptyset$ تهی است. پس گام ۳ به‌راستی به بسته و کران‌دار بودن هر $K_n$ نیاز دارد.
:::
::::

:::::

:::::proof[هم‌ارزی میان بیان اجتماع بسته‌ها و بیان بازهای چگال]{#proof-baire-equivalence}

::::step[گام ۴: تحقیق هر دو جهت هم‌ارزی]{#step-4 cites="open-closed-duality-and-arbitrary-unions,strategy-reexpressing-negations-and-contradiction,rudin-ch2-ex-22"}
ابتدا دوگانگی زیر را برای هر زیرمجموعهٔ $F \subseteq \mathbb{R}^k$ و متمم آن $G = F^c$ یادآوری می‌کنیم:
$$
\begin{aligned}
F^\circ = \emptyset
&\iff \text{no } N_r(x) \text{ lies in } F \\
&\iff \forall x \in \mathbb{R}^k,\, \forall r > 0,\, N_r(x) \cap G \ne \emptyset \\
&\iff G \text{ is dense in } \mathbb{R}^k.
\end{aligned}
$$
افزون بر این، $F$ بسته است اگر و تنها اگر $G = F^c$ باز باشد ([[open-closed-duality-and-arbitrary-unions|قضیهٔ ۲.۲۳]]).

* **بیان باز و چگال $\implies$ بیان اجتماع بسته‌ها:**
  فرض کنید $\mathbb{R}^k = \bigcup_{n=1}^\infty F_n$ که در آن هر $F_n$ بسته است. به برهان خلف فرض می‌کنیم $F_n^\circ = \emptyset$ برای همهٔ $n \ge 1$ باشد. آنگاه برای هر $n \ge 1$، مجموعهٔ $G_n = F_n^c$ در $\mathbb{R}^k$ باز و چگال است. بنا بر بیان باز و چگال، $\bigcap_{n=1}^\infty G_n \ne \emptyset$. اما بنا بر قانون دمورگان داریم:
  $$
  \begin{aligned}
  \bigcap_{n=1}^\infty G_n &= \bigcap_{n=1}^\infty F_n^c \\
                          &= \mathbb{R}^k \setminus \bigcup_{n=1}^\infty F_n = \emptyset,
  \end{aligned}
  $$
  که تناقض است. پس دست‌کم یکی از $F_n$ها دارای درونِ ناتهی است.

* **بیان اجتماع بسته‌ها $\implies$ بیان باز و چگال (ناتهی بودن و چگالی):**
  فرض کنید $\{G_n\}_{n=1}^\infty$ زیرمجموعه‌های باز و چگال در $\mathbb{R}^k$ باشند و قرار دهید $F_n = G_n^c$. هر $F_n$ بسته است و $F_n^\circ = \emptyset$. بنا بر بیان اجتماع بسته‌ها، $\bigcup_{n=1}^\infty F_n \ne \mathbb{R}^k$ است، پس با متمم‌گیری نتیجه می‌شود $\bigcap_{n=1}^\infty G_n = \mathbb{R}^k \setminus \bigcup_{n=1}^\infty F_n \ne \emptyset$.

  برای استنتاج *چگالی* نیز از بیان اجتماع بسته‌ها، به برهان خلف فرض می‌کنیم $\bigcap_{n=1}^\infty G_n$ در $\mathbb{R}^k$ چگال نباشد. آنگاه گوی بازی چون $B = N_r(x_0)$ ($r > 0$) وجود دارد که از $\bigcap_{n=1}^\infty G_n$ مجزا است:
  $$
  B \subseteq \mathbb{R}^k \setminus \bigcap_{n=1}^\infty G_n = \bigcup_{n=1}^\infty F_n.
  $$
  چون $\mathbb{Q}^k$ در $\mathbb{R}^k$ شمارا و چگال است ([[rudin-ch2-ex-22]])، برای هر $y \in \mathbb{R}^k$ نقطه‌ای چون $\mathbf{v} \in \mathbb{Q}^k$ با $|(y - x_0) - \mathbf{v}| < r$ هست؛ یعنی $y \in B + \mathbf{v}$.

  پس $\mathbb{R}^k = \bigcup_{\mathbf{v} \in \mathbb{Q}^k} (B + \mathbf{v})$ و در نتیجه:
  $$
  \mathbb{R}^k = \bigcup_{\mathbf{v} \in \mathbb{Q}^k} \bigcup_{n=1}^\infty (F_n + \mathbf{v}).
  $$
  چون انتقال $y \mapsto y + \mathbf{v}$ ایزومتری است، هر $F_n + \mathbf{v}$ بسته و دارای درونِ تهی است و خانوادهٔ $\{F_n + \mathbf{v} : n \in \mathbb{N}, \mathbf{v} \in \mathbb{Q}^k\}$ شمارا است. این با بیان اجتماع بسته‌ها تناقض دارد، پس $\bigcap_{n=1}^\infty G_n$ در $\mathbb{R}^k$ چگال است.
::::

:::::

::::::

:::pitfall[خطاهای رایج و حالت‌های مرزی]
1. **حذف شرط «باز بودن» از «زیرمجموعه‌های باز و چگال»:** اگر مجموعه‌های $G_n$ چگال باشند ولی *باز* نباشند، اشتراک شمارای آن‌ها می‌تواند تهی باشد! برای نمونه در $\mathbb{R}^1$، مجموعه‌های $G_1 = \mathbb{Q}$ و $G_2 = \mathbb{R}^1 \setminus \mathbb{Q}$ هر دو چگال‌اند اما $G_1 \cap G_2 = \emptyset$.

2. **حذف شرط «بسته بودن» از «مجموعه‌های بسته با درونِ تهی»:** تساوی $\mathbb{R}^1 = \mathbb{Q} \cup (\mathbb{R}^1 \setminus \mathbb{Q})$ فضای $\mathbb{R}^1$ را به‌صورت اجتماع شمارایی از مجموعه‌های با درون تهی می‌نویسد ($\mathbb{Q}$ اجتماع تک‌عضوی‌های بستهٔ $\{q\}$ است). این مثال قضیهٔ بئر را نقض نمی‌کند زیرا $\mathbb{R}^1 \setminus \mathbb{Q}$ *بسته نیست*.

3. **یکی دانستن $K_n = \{y : |y - x_n| \le r_n\}$ و $\overline{N_{r_n}(x_n)}$ در فضاهای عام:** در $\mathbb{R}^k$، بستار $\overline{N_{r_n}(x_n)}$ با $K_n$ برابر است، اما در فضای متری دلخواه $\overline{N_r(x)}$ می‌تواند اکیداً کوچک‌تر از $\{y : d(x, y) \le r\}$ باشد (نک. [[pitfall-open-closed-and-ball-closure]]). انتخاب $r_n = \delta_n / 2$ شمول $\{y : d(x_n, y) \le r_n\} \subseteq N_{\delta_n}(x_n)$ را مستقیم تضمین می‌کند.
:::

:::remark[نگرش کلان و پیوندها]
تمرین ۲.۳۰ حالت اقلیدسی **قضیهٔ رستهٔ بئر** است. قضیهٔ ۲.۴۳ ([[theorem-uncountability-of-perfect-sets]]) — ناشمارا بودن $\mathbb{R}^k$ و هر مجموعهٔ کامل ناتهی — بی‌درنگ از آن نتیجه می‌شود: اگر $\mathbb{R}^k = \{x_1, x_2, \dots\}$ شمارا بود، هر $\{x_n\}$ بسته و دارای درون تهی می‌شد که تناقض است.

در فصل ۳ رودین (تمرین ۳.۲۲)، همین راهبرد گوی‌های آشیانه‌ای — با $r_n \to 0$ و جایگزینی تام بودن کوشی به‌جای هاینه–بورل — قضیهٔ رستهٔ بئر را برای **هر فضای متری تام** ثابت می‌کند و سنگ‌بنای آنالیز تابعی را می‌سازد.
:::
