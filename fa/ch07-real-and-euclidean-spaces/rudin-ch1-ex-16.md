---
uid: MK-BWXFT2
kind: problem
subtype: university_proof
slug: rudin-ch1-ex-16
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:bb29ce23199e"
translators:
  - "process:ai-translator/2.0"
title_fa: تمرین ۱.۱۶ رودین — نقاط هم‌فاصله از دو نقطه در فضای اقلیدسی R^k
title_en: Rudin Ex. 1.16 — Equidistant Points from Two Points in Euclidean Space R^k
aliases: []
slogan_fa: بررسی شمار نقاط z با شرط فاصلهٔ برابر r از x و y در ابعاد k >= 3، k = 2 و k = 1 بر حسب مقایسهٔ 2r و d
slogan_en: Classifying solutions to |z - x| = |z - y| = r across dimensions k >= 3, k = 2, and k = 1 via 2r vs. d
msc_primary: '51K05'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: analyze
bloom_knowledge: conceptual
dok: 3
sources:
  - rudin-pma-3e#Ex1.16:p23
authors:
  - human:arsalan-dalvand
created: '2026-12-04T15:10:00Z'
updated: '2026-12-04T15:10:00Z'
rel_requires:
  - euclidean-space-inner-product-and-norm
  - theorem-cauchy-schwarz-and-triangle-inequality
  - theorem-existence-of-nth-roots
rel_applies_theorem:
  - theorem-cauchy-schwarz-and-triangle-inequality
  - theorem-existence-of-nth-roots
rel_uses_technique:
  - strategy-disjunction-and-proof-by-cases
  - strategy-existence-and-uniqueness
tags:
  - فضای_اقلیدسی
  - کره
  - تعامد
  - بعد
  - رودین_فصل_۱
---

:::question[تمرین ۱.۱۶ — نقاط هم‌فاصله به شعاع r در R^k]{#problem}
فرض کنید $k \ge 3$، $\mathbf{x}, \mathbf{y} \in \mathbb{R}^k$، $|\mathbf{x} - \mathbf{y}| = d > 0$ و $r > 0$. ثابت کنید:

**(الف)** اگر $2r > d$، بی‌شمار $\mathbf{z} \in \mathbb{R}^k$ وجود دارد به‌طوری که $|\mathbf{z} - \mathbf{x}| = |\mathbf{z} - \mathbf{y}| = r$.

**(ب)** اگر $2r = d$، دقیقاً یک چنین $\mathbf{z}$ایی وجود دارد.

**(پ)** اگر $2r < d$، هیچ چنین $\mathbf{z}$ایی وجود ندارد.

اگر $k$ برابر $2$ یا $1$ باشد، این گزاره‌ها چگونه باید اصلاح شوند؟
:::

:::hint[راهنمایی ۱: صورت‌بندی و چیدمان]{#tier-1 tier=1 foldable}
مختصات را به نقطهٔ میانی $\mathbf{m} = \frac{1}{2}(\mathbf{x} + \mathbf{y})$ منتقل کنید؛ یعنی بنویسید $\mathbf{z} = \mathbf{m} + \mathbf{w}$ و $\mathbf{u} = \frac{1}{2}(\mathbf{y} - \mathbf{x})$ تا $|\mathbf{u}| = d/2 > 0$ شود.
:::

:::hint[راهنمایی ۲: ایدهٔ کلیدی و ابزارها]{#tier-2 tier=2 foldable}
تساوی‌های $|\mathbf{w} + \mathbf{u}|^2 = r^2$ و $|\mathbf{w} - \mathbf{u}|^2 = r^2$ را بسط دهید. کم کردن و جمع کردن آن‌ها دستگاه $|\mathbf{z} - \mathbf{x}| = |\mathbf{z} - \mathbf{y}| = r$ را به دو شرط شفاف $\mathbf{w} \cdot \mathbf{u} = 0$ و $|\mathbf{w}|^2 = r^2 - d^2/4$ فرو می‌کاهد.
:::

:::hint[راهنمایی ۳: اسکلت برهان]{#tier-3 tier=3 foldable}
1. هم‌ارزی $|\mathbf{z}-\mathbf{x}| = |\mathbf{z}-\mathbf{y}| = r \iff \mathbf{w}\cdot\mathbf{u} = 0$ و $|\mathbf{w}|^2 = r^2 - d^2/4$ را برای هر $k \ge 1$ برقرار کنید.
2. قسمت‌های (پ) ($r^2 - d^2/4 < 0$) و (ب) ($r^2 - d^2/4 = 0 \implies \mathbf{w} = \mathbf{0}$) را به‌طور یکسان برای همهٔ $k \ge 1$ حل کنید.
3. برای (الف) ($2r > d$) در $k \ge 3$، با دو بردار مستقل خطی متعامد بر $\mathbf{u}$ یک خانوادهٔ تک‌پارامتری از جواب‌های متمایز بسازید. سپس $\mathbf{w}\cdot\mathbf{u} = 0$ را در $k = 2$ (دو نقطه) و $k = 1$ (صفر نقطه) حل کنید.
:::

::::::solution[راه‌حل کامل و استوار]{#solution foldable}

:::tip[جرقهٔ کلیدی]
مختصات را به نقطهٔ میانی $\mathbf{m} = \frac{1}{2}(\mathbf{x} + \mathbf{y})$ ببرید؛ آنگاه جمع و تفریق $|\mathbf{w} \pm \mathbf{u}|^2 = r^2$ دو معادلهٔ کره را به $\mathbf{w} \cdot \mathbf{u} = 0$ و $|\mathbf{w}|^2 = r^2 - d^2/4$ تبدیل می‌کند.
:::

:::::proof[تحلیل کامل در ابعاد k >= 3، k = 2 و k = 1]{#proof-equidistant}

::::step[گام ۱: انتقال به نقطهٔ میانی برای هر k >= 1]{#step-1 cites="euclidean-space-inner-product-and-norm"}
قرار دهید $\mathbf{m} = \frac{1}{2}(\mathbf{x} + \mathbf{y})$ و $\mathbf{u} = \frac{1}{2}(\mathbf{y} - \mathbf{x})$. آنگاه $\mathbf{x} = \mathbf{m} - \mathbf{u}$، $\mathbf{y} = \mathbf{m} + \mathbf{u}$ و $|\mathbf{u}| = \frac{1}{2}|\mathbf{y} - \mathbf{x}| = d/2 > 0$. با نوشتن هر $\mathbf{z} \in \mathbb{R}^k$ به صورت $\mathbf{z} = \mathbf{m} + \mathbf{w}$ (که در آن $\mathbf{w} = \mathbf{z} - \mathbf{m}$)، داریم $\mathbf{z} - \mathbf{x} = \mathbf{w} + \mathbf{u}$ و $\mathbf{z} - \mathbf{y} = \mathbf{w} - \mathbf{u}$.

از آنجا که نُرم‌ها نامنفی‌اند، تساوی $|\mathbf{z} - \mathbf{x}| = |\mathbf{z} - \mathbf{y}| = r$ برقرار است اگر و تنها اگر $|\mathbf{w} + \mathbf{u}|^2 = r^2$ و $|\mathbf{w} - \mathbf{u}|^2 = r^2$ باشد، یعنی:

$$
|\mathbf{w}|^2 + 2(\mathbf{w} \cdot \mathbf{u}) + \frac{d^2}{4} = r^2,
\qquad
|\mathbf{w}|^2 - 2(\mathbf{w} \cdot \mathbf{u}) + \frac{d^2}{4} = r^2.
$$

تفریق معادلهٔ دوم از اول می‌دهد $4(\mathbf{w} \cdot \mathbf{u}) = 0$ و جمع آن‌ها می‌دهد $2|\mathbf{w}|^2 + d^2/2 = 2r^2$. برعکس، این دو شرط هر دو معادلهٔ مجذور نُرم را بازتولید می‌کنند. پس برای هر $k \ge 1$:

$$
|\mathbf{z} - \mathbf{x}| = |\mathbf{z} - \mathbf{y}| = r
\iff
\mathbf{w} \cdot \mathbf{u} = 0
\quad \text{and} \quad
|\mathbf{w}|^2 = r^2 - \frac{d^2}{4}.
$$
::::

::::step[گام ۲: قسمت‌های (پ) و (ب) برای همهٔ k >= 1 بدون تغییر باقی می‌مانند]{#step-2 uses="step-1" cites="theorem-cauchy-schwarz-and-triangle-inequality"}
* **اثبات (پ) ($2r < d$):** در این حالت $r < d/2$ است، پس $r^2 - d^2/4 < 0$. بنا بر [[theorem-cauchy-schwarz-and-triangle-inequality|قضیهٔ ۱.۳۷(الف)]]، برای هر $\mathbf{w} \in \mathbb{R}^k$ داریم $|\mathbf{w}|^2 \ge 0$. بنابراین هیچ $\mathbf{z} \in \mathbb{R}^k$ در $|\mathbf{w}|^2 = r^2 - d^2/4$ صدق نمی‌کند. (به‌طور هم‌ارز، بنا بر نامساوی مثلثی ۱.۳۷(ج) می‌داشتیم $d = |\mathbf{x} - \mathbf{y}| \le |\mathbf{x} - \mathbf{z}| + |\mathbf{z} - \mathbf{y}| = 2r < d$ که تناقض است.)
* **اثبات (ب) ($2r = d$):** در این حالت $r = d/2$ است، پس $r^2 - d^2/4 = 0$. بنا بر قضیهٔ ۱.۳۷(ب)، تساوی $|\mathbf{w}|^2 = 0$ برقرار است اگر و تنها اگر $\mathbf{w} = \mathbf{0}$. افزون بر این، $\mathbf{w} = \mathbf{0}$ در $\mathbf{0} \cdot \mathbf{u} = 0$ نیز صدق می‌کند. پس نقطهٔ میانی $\mathbf{z} = \mathbf{m} = \frac{1}{2}(\mathbf{x} + \mathbf{y})$ جواب **یکتا** در $\mathbb{R}^k$ برای هر $k \ge 1$ است.
::::

::::step[گام ۳: قسمت (الف) برای k >= 3 — وجود بی‌شمار جواب]{#step-3 uses="step-1" cites="theorem-existence-of-nth-roots"}
فرض کنید $k \ge 3$ و $2r > d$. آنگاه $r^2 - d^2/4 > 0$ است، پس بنا بر [[theorem-existence-of-nth-roots|قضیهٔ ۱.۲۱]] عدد یکتای $\rho = \sqrt{r^2 - d^2/4} > 0$ وجود دارد.

چون $|\mathbf{u}| = d/2 > 0$، داریم $\mathbf{u} = (u_1, \dots, u_k) \ne \mathbf{0}$، پس برای اندیسی چون $m \in \{1, \dots, k\}$ داریم $u_m \ne 0$. زیرا $k \ge 3$ است، می‌توانیم دو اندیس متمایز $p, q \in \{1, \dots, k\} \setminus \{m\}$ برگزینیم. دو بردار $\mathbf{v}^{(1)}, \mathbf{v}^{(2)} \in \mathbb{R}^k$ را به صورت زیر تعریف می‌کنیم:

$$
v^{(1)}_i =
\begin{cases}
-u_p & \text{if } i = m, \\
u_m & \text{if } i = p, \\
0 & \text{otherwise},
\end{cases}
\qquad
v^{(2)}_i =
\begin{cases}
-u_q & \text{if } i = m, \\
u_m & \text{if } i = q, \\
0 & \text{otherwise}.
\end{cases}
$$

در این صورت $\mathbf{v}^{(1)} \cdot \mathbf{u} = (-u_p)u_m + u_m u_p = 0$ و $\mathbf{v}^{(2)} \cdot \mathbf{u} = (-u_q)u_m + u_m u_q = 0$.

برای هر $t \in \mathbb{R}$، قرار دهید $\mathbf{v}_t = \mathbf{v}^{(1)} + t \mathbf{v}^{(2)}$. مؤلفهٔ $p$-ام آن برابر $u_m \ne 0$ است، پس $\mathbf{v}_t \ne \mathbf{0}$ و $|\mathbf{v}_t| > 0$؛ همچنین $\mathbf{v}_t \cdot \mathbf{u} = 0$. حال تعریف کنید:

$$
\mathbf{w}_t = \frac{\rho}{|\mathbf{v}_t|} \mathbf{v}_t,
\qquad
\mathbf{z}_t = \mathbf{m} + \mathbf{w}_t.
$$

آنگاه $\mathbf{w}_t \cdot \mathbf{u} = 0$ و $|\mathbf{w}_t| = \rho$ است، پس بنا بر گام ۱ داریم $|\mathbf{z}_t - \mathbf{x}| = |\mathbf{z}_t - \mathbf{y}| = r$.

سرانجام، مؤلفه‌های $p$-ام و $q$-ام $\mathbf{w}_t$ برابر $w_{t,p} = \rho u_m / |\mathbf{v}_t| \ne 0$ و $w_{t,q} = \rho t u_m / |\mathbf{v}_t|$ هستند، پس $w_{t,q} / w_{t,p} = t$. بنابراین $\mathbf{z}_t = \mathbf{z}_s \implies \mathbf{w}_t = \mathbf{w}_s \implies t = s$. از آنجا که $\mathbb{R}$ نامتناهی است، بی‌شمار جواب متمایز $\mathbf{z}_t \in \mathbb{R}^k$ وجود دارد.
::::

::::step[گام ۴: اصلاح گزاره‌ها برای k = 2 و k = 1]{#step-4 uses="step-1,step-2" cites="field-axioms-and-arithmetic-props,theorem-existence-of-nth-roots"}
قسمت‌های (ب) و (پ) برای $k = 2$ و $k = 1$ نیاز به **هیچ تغییری** ندارند (طبق گام ۲). تنها قسمت (الف) ($2r > d$ که در آن $\rho = \sqrt{r^2 - d^2/4} > 0$ است) تغییر می‌کند:

* **حالت $k = 2$ (دقیقاً دو جواب):** بنویسید $\mathbf{u} = (u_1, u_2) \ne (0,0)$ و $\mathbf{w} = (w_1, w_2)$. هر جواب معادلهٔ $u_1 w_1 + u_2 w_2 = 0$ به شکل $\mathbf{w} = s(-u_2, u_1)$ برای عدد یکتایی چون $s \in \mathbb{R}$ است (به‌صراحت، اگر $u_1 \ne 0$ باشد $s = w_2/u_1$ و اگر $u_1 = 0$ و $u_2 \ne 0$ باشد $s = -w_1/u_2$).
  چون $|(-u_2, u_1)| = |\mathbf{u}| = d/2$ است، شرط $|\mathbf{w}|^2 = \rho^2$ به $s^2 (d^2/4) = \rho^2$ تبدیل می‌شود و $s = \pm \frac{2\rho}{d} = \pm \frac{\sqrt{4r^2 - d^2}}{d}$ را نتیجه می‌دهد. از آنجا که $\rho > 0$ است، این دو مقدار $s$ متمایزند و **دقیقاً دو** نقطهٔ $\mathbf{z}_\pm = \mathbf{m} \pm \frac{\sqrt{4r^2 - d^2}}{d}(-u_2, u_1)$ به دست می‌آیند.
* **حالت $k = 1$ (بدون جواب):** در اینجا $\mathbf{u} = u_1 \in \mathbb{R}$ با $u_1 \ne 0$ و $\mathbf{w} = w_1 \in \mathbb{R}$ است. شرط $w_1 u_1 = 0$ نتیجه می‌دهد $w_1 = 0$ (بنا بر گزارهٔ ۱.۱۶(ب)) که منجر به $|w_1|^2 = 0 \ne \rho^2 > 0$ می‌شود. پس وقتی $2r > d$ باشد **هیچ** چنین $z \in \mathbb{R}^1$ وجود ندارد.
::::

:::::

::::::

:::pitfall[خطاهای رایج و حالت‌های مرزی]
1. **فرض کردن $u_1 \ne 0$ در گام ۳ بدون بررسی:** نوشتن $\mathbf{v}^{(1)} = (-u_2, u_1, 0, \dots, 0)$ هنگامی که $u_1 = u_2 = 0$ باشد (مثلاً برای $\mathbf{u} = (0, 0, 1)$ در $\mathbb{R}^3$) به بردار صفر منجر می‌شود. انتخاب اندیس $m$ با $u_m \ne 0$ از ابتدا، چنین خطایی را از میان برمی‌دارد.
2. **نادیده گرفتن حالت $2r > d$ در $k = 1$:** در $\mathbb{R}^1$، دو دایرهٔ به شعاع $r$ به مرکزهای $x$ و $y$ به دو مجموعهٔ دونقطه‌ای $\{x - r, x + r\}$ و $\{y - r, y + r\}$ فروکاسته می‌شوند. این دو مجموعه تنها زمانی اشتراک دارند که $x + r = y - r$ یا $y + r = x - r$ باشد و این امر $2r = |x - y| = d$ را نتیجه می‌دهد؛ پس وقتی $2r > d$ باشد از هم جدا هستند.
:::

:::remark[نگرش کلان و پیوندها]
از دیدگاه هندسی، مکان هندسی $\{ \mathbf{z} \in \mathbb{R}^k : |\mathbf{z} - \mathbf{x}| = |\mathbf{z} - \mathbf{y}| = r \}$ اشتراک کرهٔ $(k-1)$-بعدی به شعاع $\rho = \sqrt{r^2 - d^2/4}$ و مرکز $\mathbf{m}$ با ابرصفحهٔ عمودمنصف $\mathbf{w} \cdot \mathbf{u} = 0$ است. این اشتراک یک کرهٔ $(k-2)$-بعدی $S^{k-2}$ به شعاع $\rho$ تشکیل می‌دهد.

هنگامی که $k \ge 3$ باشد، $k - 2 \ge 1$ است و $S^{k-2}$ دایره یا کرهٔ نامتناهی است. برای $k = 2$، $S^0$ دو نقطه است؛ و برای $k = 1$، ابرصفحهٔ عمودمنصف صرفاً تک‌نقطهٔ $\{\mathbf{m}\}$ است که در صورت $2r > d$ فاصله‌اش از $\mathbf{x}$ و $\mathbf{y}$ برابر $d/2 \ne r$ می‌شود.
:::
