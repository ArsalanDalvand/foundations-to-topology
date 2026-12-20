---
uid: MK-RXAQJV
kind: collection
subtype: index_hub
slug: ch07-exam-cheatsheet-and-counterexamples
status: canonical
schema_version: 2.0.0
lang: fa
translation_role: translation
translation_status: synced
source_lang: en
source_hash: "sha256:c9490cd99390"
translators:
  - process:ai-translator/2.0
title_fa: چکیده‌نامهٔ امتحانی فصل ۱ رودین و بانک ۱۰ مثال نقض طلایی
title_en: Rudin Chapter 1 Exam Cheatsheet & 10 Golden Counterexamples
aliases:
  - چکیده‌نامه فصل ۱ رودین
  - بانک مثال نقض فصل ۱
slogan_fa: نقشهٔ یک‌صفحه‌ای استلزام‌های فصل ۱ رودین (اعداد حقیقی، مختلط و اقلیدسی) همراه با ۱۰ مثال نقض طلایی و آزمون تعاریف سوری
slogan_en: One-page implication graph of Rudin Chapter 1 theorems paired with 10 golden counterexamples and symbolic definition drills
msc_primary: '26-01'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: evaluate
bloom_knowledge: metacognitive
dok: 3
sources:
  - rudin-pma-3e#Chap1:p1-23
  - silvia-companion-1999#Ch1:p1-48
authors:
  - human:arsalan-dalvand
created: '2026-12-06T01:20:00Z'
updated: '2026-12-06T01:20:00Z'
rel_requires:
  - ch07-real-and-euclidean-spaces-handout
  - ordered-set-and-least-upper-bound-property
  - real-field-existence-theorem
  - archimedean-property-and-density-of-q
  - theorem-cauchy-schwarz-and-triangle-inequality
tags:
  - آمادگی_امتحان
  - چکیده‌نامه
  - مثال_نقض
  - رودین_فصل۱
---

:::abstract[نحوهٔ استفاده برای مرور سریع شب امتحان]
امتحانات دانشگاهی فصل اول رودین دو مهارت کلیدی را می‌سنجند: تشخیص اینکه کدام احکام تنها از **اصول موضوع میدان مرتب** به دست می‌آیند و کدام احکام به **خاصیت کوچک‌ترین کران بالا** (تمامیت) نیازمندند، و رد فوری ادعاهای نادرست با یک مثال نقض روشن. پیش از حل [[ch07-mock-midterm-exam]]، این نقشهٔ استلزام، جدول فرمول‌ها و ۱۰ مثال نقض طلایی را مرور کنید.
:::

---

## ۱. نقشهٔ یک‌صفحه‌ای استلزام‌های فصل ۱ (`1.1–1.38`)

```mermaid
flowchart TD
    Q["شکاف‌های Q (۱.۱): p^2 = 2"] --> OS["مجموعهٔ مرتب (۱.۵ تا ۱.۹)"]
    OS --> LUB["خاصیت کوچک‌ترین کران بالا (۱.۱۰)"]
    LUB --> GLB["LUB ⟹ GLB (۱.۱۱)"]
    FO["اصول میدان + ترتیب (۱.۱۲ تا ۱.۱۸)"] --> R["میدان حقیقی R (۱.۱۹)"]
    LUB --> R
    DC["بریدگی ددکیند (پیوست گام ۱ تا ۹)"] --> R
    R --> Arch["خاصیت ارشمیدسی و چگالی Q (۱.۲۰)"]
    Arch --> Roots["وجود ریشهٔ nام (۱.۲۱)"]
    R --> Dec["بسط اعشاری و R گسترش‌یافته (۱.۲۲ تا ۱.۲۳)"]
    R --> C["میدان مختلط C (۱.۲۴ تا ۱.۳۳)"]
    C --> CSch["شوارتز مختلط (۱.۳۵)"]
    R --> Rk["فضای اقلیدسی R^k (۱.۳۶ تا ۱.۳۷)"]
    Rk --> CS["کوشی–شوارتز و نامساوی مثلثی (۱.۳۷)"]
```

:sidenote[قطب‌نمای امتحانی: تمام احکام تا گزارهٔ ۱.۱۸ در هر میدان مرتبی از جمله Q برقرارند، اما قضایای ۱.۲۰ (ارشمیدسی و چگالی Q) و ۱.۲۱ (ریشهٔ nام) مستقیماً بر خاصیت LUB در R تکیه دارند.]

---

## ۲. جدول فرمول‌ها و هم‌ارزی‌های کلیدی

| مفهوم | فرمول یا معیار دقیق | شرط فضای فراگیر | مرجع |
| --- | --- | --- | --- |
| کوچک‌ترین کران بالا ($\alpha = \sup E$) | $x \le \alpha$ ($\forall x \in E$) و $\gamma < \alpha \implies \exists x \in E,\ x > \gamma$ | مجموعهٔ مرتب $S$ با $E \neq \emptyset$ | [[ordered-set-and-least-upper-bound-property]] |
| دوگانگی LUB $\implies$ GLB | $\inf B = \sup L$، که $L = \{x \in S : x \le b\ \forall b \in B\}$ | مجموعهٔ مرتب با خاصیت LUB | [[theorem-lub-implies-glb]] |
| معیار $\varepsilon$-ای سوپرمم | $\beta = \sup E \iff \beta$ کران بالا و $\forall \varepsilon > 0,\ \exists x \in E,\ x > \beta - \varepsilon$ | $\mathbb{R}$ ($E \neq \emptyset$) | [[pitfall-supremum-vs-maximum]] |
| ارشمیدسی و چگالی $\mathbb{Q}$ | $x > 0 \implies \exists n \in \mathbb{N},\ nx > y$؛ و $x < y \implies \exists p \in \mathbb{Q},\ x < p < y$ | $\mathbb{R}$ (مبتنی بر LUB) | [[archimedean-property-and-density-of-q]] |
| ریشهٔ $n$-ام مثبت | $y = \sup\{t > 0 : t^n < x\}$ در $y^n = x$ صدق می‌کند و $y > 0$ یکتاست | $x > 0$ در $\mathbb{R}$ و $n \in \mathbb{N}$ | [[theorem-existence-of-nth-roots]] |
| اندازه و نامساوی مثلثی مختلط | $\lvert z \rvert = \sqrt{z\overline{z}}$، $\lvert z + w \rvert \le \lvert z \rvert + \lvert w \rvert$، $\bigl\lvert \lvert z \rvert - \lvert w \rvert \bigr\rvert \le \lvert z - w \rvert$ | $\mathbb{C}$ | [[complex-field-and-modulus]] |
| نامساوی شوارتز مختلط | $\bigl\lvert \sum_{j=1}^n a_j \overline{b_j} \bigr\rvert^2 \le \bigl(\sum_{j=1}^n \lvert a_j \rvert^2\bigr)\bigl(\sum_{j=1}^n \lvert b_j \rvert^2\bigr)$ | $\mathbb{C}^n$ | [[theorem-complex-schwarz-inequality]] |
| کوشی–شوارتز و نُرم اقلیدسی | $\lvert \mathbf{x} \cdot \mathbf{y} \rvert \le \lVert \mathbf{x} \rVert \lVert \mathbf{y} \rVert$ و $\lVert \mathbf{x} + \mathbf{y} \rVert \le \lVert \mathbf{x} \rVert + \lVert \mathbf{y} \rVert$ | $\mathbb{R}^k$ | [[theorem-cauchy-schwarz-and-triangle-inequality]] |
| اصول بریدگی ددکیند | $\alpha \neq \emptyset,\ \alpha \neq \mathbb{Q}$؛ بسته به پایین؛ فاقد $\max \alpha$ | زیرمجموعه‌های $\mathbb{Q}$ | [[dedekind-cuts-construction-of-r]] |

---

## ۳. بانک ۱۰ مثال نقض طلایی (پادزهر دام‌های امتحان)

هر بند زیر یک ادعای غلط رایج در میان‌ترم فصل اول را نقض می‌کند؛ هم **مثال نقض** و هم **اصل شکستهٔ دقیق** را به خاطر بسپارید.

1. **ادعای غلط:** *هر میدان مرتب دارای خاصیت کوچک‌ترین کران بالا است.*
   * **مثال نقض:** در $S = \mathbb{Q}$، مجموعهٔ $A = \{p \in \mathbb{Q} : p > 0,\ p^2 < 2\}$ ناتهی و از بالا کران‌دار (مثلاً به کران $2$) است اما در $\mathbb{Q}$ سوپرمم ندارد ([[theorem-irrationality-of-sqrt2]] و [[ordered-set-and-least-upper-bound-property]]).

2. **ادعای غلط:** *میدان مختلط $\mathbb{C}$ را می‌توان مرتب کرد (یا ترتیب واژه‌نامه‌ای به $\mathbb{C}$ خاصیت LUB می‌دهد).*
   * **مثال نقض:** در هر میدان مرتب، $z \neq 0 \implies z^2 > 0$ و $1 > 0 \implies -1 < 0$، که با $i^2 = -1$ تناقض دارد ([[rudin-ch1-ex-08]]). ترتیب واژه‌نامه‌ای $\mathbb{C}$ را یک مجموعهٔ مرتب می‌سازد، اما $E = \{0 + bi : b \in \mathbb{R}\}$ با کران بالای $1 + 0i$ فاقد $\sup E$ است ([[rudin-ch1-ex-09]]).

3. **ادعای غلط:** *هر زیرمجموعهٔ کران‌دار از بالای $\mathbb{R}$ در $\mathbb{R}$ دارای سوپرمم است.*
   * **مثال نقض:** $E = \emptyset \subset \mathbb{R}$. هر عدد حقیقی $x \in \mathbb{R}$ به‌طور تهی کران بالای $\emptyset$ است؛ پس $\emptyset$ کران‌دار از بالاست ولی *کوچک‌ترین* کران بالا ندارد ([[pitfall-supremum-vs-maximum]]).

4. **ادعای غلط:** *اگر $\alpha = \sup E$ در $\mathbb{R}$ موجود باشد، آنگاه $\alpha \in E$ (یا $\sup E = \max E$).*
   * **مثال نقض:** مجموعهٔ $E = (0, 1) \subset \mathbb{R}$ یا $E = \{1 - 1/n : n \in \mathbb{N}\}$ دارای $\sup E = 1 \notin E$ است و $\max E$ وجود ندارد ([[pitfall-supremum-vs-maximum]]).

5. **ادعای غلط:** *سوپرمم روی تفریق و ضرب توزیع می‌شود: $\sup(A - B) = \sup A - \sup B$ و $\sup(AB) = (\sup A)(\sup B)$.*
   * **مثال نقض:** برای $A = [0, 1]$ و $B = [0, 2]$ داریم $\sup(A - B) = 1 = \sup A - \inf B \neq \sup A - \sup B = -1$ (مقایسه با [[rudin-ch1-ex-05]]). برای اعداد منفی $A = B = [-2, -1]$، مقدار $\sup(AB) = 4 \neq (-1)(-1) = 1$ است.

6. **ادعای غلط:** *در $\mathbb{R}^k$ تساوی $\lvert \mathbf{x} + \mathbf{y} \rvert = \lvert \mathbf{x} \rvert + \lvert \mathbf{y} \rvert$ هر زمان $\mathbf{x}$ و $\mathbf{y}$ وابستهٔ خطی باشند برقرار است.*
   * **مثال نقض:** برای $\mathbf{x} = (1, 0)$ و $\mathbf{y} = (-1, 0)$ در $\mathbb{R}^2$، دو بردار وابستهٔ خطی‌اند و تساوی کوشی–شوارتز ($\lvert \mathbf{x}\cdot\mathbf{y} \rvert = 1 = \lvert \mathbf{x} \rvert \lvert \mathbf{y} \rvert$) برقرار است، اما $\lvert \mathbf{x} + \mathbf{y} \rvert = 0 \neq 2 = \lvert \mathbf{x} \rvert + \lvert \mathbf{y} \rvert$ زیرا $\mathbf{x}\cdot\mathbf{y} = -1 < 0$ ([[theorem-cauchy-schwarz-and-triangle-inequality]] و [[rudin-ch1-ex-15]]).

7. **ادعای غلط:** *دستگاه گسترش‌یافتهٔ اعداد حقیقی $[-\infty, +\infty]$ یک میدان است (یا قانون حذف $a + c = b + c \implies a = b$ دارد).*
   * **مثال نقض:** $1 + (+\infty) = 2 + (+\infty) = +\infty$ باوجود $1 \neq 2$، و عبارت‌های $+\infty - (+\infty)$ و $0 \cdot (+\infty)$ تعریف‌نشده‌اند ([[decimals-and-extended-real-system]] و [[field-axioms-and-arithmetic-props]]).

8. **ادعای غلط:** *حذف اصل «نداشتن بزرگ‌ترین عضو» (III) در بریدگی ددکیند پیش از ورود به جمع، خاصیت LUB را از بین می‌برد.*
   * **مثال نقض:** در [[rudin-ch1-ex-20]]، بریدگی‌های بدون خاصیت (III) همچنان دارای خاصیت LUB (با اجتماع مجموعه‌ای $\bigcup \alpha$) و اصول (A1) تا (A4) با عضو همانی $0^\# = \{r \in \mathbb{Q} : r \le 0\}$ هستند، اما اصل قرینهٔ جمعی (A5) برای $1^\# = \{r \in \mathbb{Q} : r \le 1\}$ نقض می‌شود.

9. **ادعای غلط:** *خاصیت ارشمیدسی تنها از اصول میدان مرتب بدون تمامیت نتیجه می‌شود.*
   * **مثال نقض:** میدان توابع گویای $\mathbb{R}(t)$ با ترتیب حاصل از علامت ضریب پیشرو در $t \to +\infty$ یک میدان مرتب است که در آن برای هر $n \in \mathbb{N}$ داریم $n \cdot 1 < t$ ([[archimedean-property-and-density-of-q]] و [[ordered-field-and-order-props]]).

10. **ادعای غلط:** *هر عدد حقیقی مثبت یا مختلط ناصفر برای $n \ge 2$ تنها یک ریشهٔ $n$-ام با شرط $y^n = x$ دارد.*
    * **مثال نقض:** در $\mathbb{R}$ هر دو عدد $y = 2$ و $y = -2$ در $y^2 = 4$ صدق می‌کنند؛ قضیهٔ ۱.۲۱ رودین یکتایی را تنها در میان اعداد حقیقی **مثبت** $y > 0$ تضمین می‌کند ([[theorem-existence-of-nth-roots]]).

:sidenote[هشدار دام امتحانی: همیشه قضایای صرفاً میدان مرتب را از قضایای وابسته به LUB جدا کنید؛ میدان‌های ناارشمیدسی هر استدلالی را که بخواهد nx > y را تنها از اصول A و M و D و ترتیب استخراج کند رد می‌کنند.]

---

## ۴. آزمون سواد تعاریف سوری و نقیض آن‌ها (تمرین جای‌خالی)

سیلویا یادآوری می‌کند که هنگام نفی کردن تعاریف سوپرمم، میدان مرتب و چگالی، ترتیب سورها واژگون می‌شود. فرض کنید $S$ یک مجموعهٔ مرتب، $E \subseteq S$ ناتهی، $F$ میدانی با ترتیب اکید $<$، و $D \subseteq \mathbb{R}$ باشد. شش تعریف سوری و نقیض دقیق آن‌ها را کامل کنید:

:::question[تمرین شش تعریف سوری و نقیض آن‌ها]{foldable}
1. **کران‌دار از بالا ($E \subseteq S$ در $S$ از بالا کران‌دار است):**
   * **تعریف:** :cloze[$\exists \beta \in S,\ \forall x \in E \ (x \le \beta)$]{hint="عضوی در S وجود دارد که از همهٔ اعضای E بزرگ‌تر یا مساوی است"}
   * **نقیض ($E$ از بالا کران‌دار نیست):** :cloze[$\forall \beta \in S,\ \exists x \in E \ (x > \beta)$]{hint="هر کران نامزد در S از سوی دست‌کم یک عضو E اکیداً پشت سر گذاشته می‌شود"}
2. **کوچک‌ترین کران بالا ($\alpha = \sup E$ در $S$):**
   * **تعریف:** :cloze[$(\forall x \in E,\ x \le \alpha) \land (\forall \gamma \in S,\ \gamma < \alpha \implies \exists x \in E \ (x > \gamma))$]{hint="آلفا کران بالاست و هیچ عضو اکیداً کوچک‌تری در S کران بالای E نیست"}
   * **نقیض ($\alpha \neq \sup E$):** :cloze[$(\exists x \in E,\ x > \alpha) \lor (\exists \gamma \in S,\ \gamma < \alpha \land \forall x \in E \ (x \le \gamma))$]{hint="یا آلفا کران بالا نیست یا عضوی اکیداً کوچک‌تر از آن کران بالاست"}
3. **میدان مرتب ($F$ در اصول سازگاری ترتیب صدق می‌کند):**
   * **تعریف:** :cloze[$(\forall x, y, z \in F,\ y < z \implies x + y < x + z) \land (\forall x, y \in F,\ x > 0 \land y > 0 \implies xy > 0)$]{hint="جمع ترتیب را حفظ می‌کند و حاصل‌ضرب دو عضو مثبت مثبت است"}
   * **نقیض ($F$ میدان مرتب نیست):** :cloze[$(\exists x, y, z \in F,\ y < z \land x + y \ge x + z) \lor (\exists x, y \in F,\ x > 0 \land y > 0 \land xy \le 0)$]{hint="یا انتقال ترتیب را بر هم می‌زند یا حاصل‌ضرب دو عضو مثبت نامثبت است"}
4. **خاصیت ارشمیدسی (در $\mathbb{R}$):**
   * **تعریف:** :cloze[$\forall x, y \in \mathbb{R},\ x > 0 \implies \exists n \in \mathbb{N} \ (nx > y)$]{hint="مضرب‌های طبیعی هر x مثبت سرانجام از هر y فراتر می‌روند"}
   * **نقیض (میدان مرتب ناارشمیدسی $F$):** :cloze[$\exists x, y \in F,\ x > 0 \land \forall n \in \mathbb{N} \ (nx \le y)$]{hint="یک x مثبت وجود دارد که همهٔ مضرب‌های طبیعی آن از بالا به y کران‌دارند"}
5. **زیرمجموعهٔ چگال ($D$ در $\mathbb{R}$ به معنای ترتیبی چگال است):**
   * **تعریف:** :cloze[$\forall x, y \in \mathbb{R},\ x < y \implies \exists p \in D \ (x < p < y)$]{hint="هر قطعهٔ باز ناتهی (x, y) شامل عضوی از D است"}
   * **نقیض ($D$ در $\mathbb{R}$ چگال نیست):** :cloze[$\exists x, y \in \mathbb{R},\ x < y \land \forall p \in D \ (p \le x \lor p \ge y)$]{hint="یک قطعهٔ باز ناتهی (x, y) وجود دارد که با D بی‌اشتراک است"}
6. **نامساوی شوارتز مختلط (`1.35` در $\mathbb{C}^n$):**
   * **تعریف:** :cloze[$\forall a_1, \dots, a_n, b_1, \dots, b_n \in \mathbb{C},\ \lvert \sum_{j=1}^n a_j \overline{b_j} \rvert^2 \le \left(\sum_{j=1}^n \lvert a_j \rvert^2\right)\left(\sum_{j=1}^n \lvert b_j \rvert^2\right)$]{hint="مربع اندازهٔ ضرب داخلی مختلط حداکثر برابر حاصل‌ضرب مربع نُرم‌هاست"}
   * **نقیض (شرط مثال نقض فرضی):** :cloze[$\exists a_1, \dots, a_n, b_1, \dots, b_n \in \mathbb{C},\ \lvert \sum_{j=1}^n a_j \overline{b_j} \rvert^2 > \left(\sum_{j=1}^n \lvert a_j \rvert^2\right)\left(\sum_{j=1}^n \lvert b_j \rvert^2\right)$]{hint="جفت nتایی مختلطی که کران حاصل‌ضرب مربع نُرم‌ها را اکیداً نقض کند"}
:::

:sidenote[نکتهٔ سرعت در امتحان: هنگام نفی یک گزارهٔ شرطی به صورت A => B، همیشه A و نقیض B بنویسید نه A => نقیض B؛ همین عادت بیشتر خطاهای نفی سور در سوپرمم و چگالی را از بین می‌برد.]

> **آزمون شبیه‌ساز:** اکنون به [[ch07-mock-midterm-exam]] بروید و سرعت و کالیبراسیون خود را با آزمون مبتنی بر اطمینان بسنجید.
