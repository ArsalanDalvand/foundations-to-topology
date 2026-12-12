---
uid: MK-06TDZ6
kind: collection
subtype: problem_set
slug: ch07-mock-midterm-exam
status: canonical
schema_version: 2.0.0
lang: fa
translation_role: translation
translation_status: synced
source_lang: en
source_hash: "sha256:24c0b3c1f497"
translators:
  - process:ai-translator/2.0
title_fa: آزمون شبیه‌ساز میان‌ترم فصل ۱ رودین — ۶ پرسش تعاملی + ۶ درست/نادرست + ۲ برهان
title_en: Rudin Chapter 1 Mock Midterm Exam (6 CBM Quizzes + 6 T/F + 2 Proofs)
aliases:
  - آزمون شبیه‌ساز فصل ۱ رودین
  - امتحان میان‌ترم اعداد حقیقی و فضای اقلیدسی
slogan_fa: شبیه‌ساز کامل امتحان میان‌ترم فصل ۱ رودین با خودآزمایی مبتنی بر اطمینان (CBM)، گزاره‌های درست/نادرست و دو برهان ساختاریافته
slogan_en: Realistic 75-minute university midterm simulation for Rudin Chapter 1 featuring 6 CBM interactive MCQs, 6 True/False items, and 2 guided proofs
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
authors:
  - human:arsalan-dalvand
created: '2026-12-06T01:20:00Z'
updated: '2026-12-06T01:20:00Z'
rel_requires:
  - ch07-exam-cheatsheet-and-counterexamples
  - real-field-existence-theorem
  - theorem-cauchy-schwarz-and-triangle-inequality
tags:
  - آزمون_شبیه‌ساز
  - خودآزمایی
  - رودین_فصل۱
  - اعداد_حقیقی
---

:::abstract[دستورالعمل برگزاری آزمون شبیه‌ساز (زمان پیشنهادی: ۷۵ دقیقه)]
پیشنهاد می‌شود پیش از باز کردن [[ch07-exam-cheatsheet-and-counterexamples]]، کل این آزمون را زیر شرایط امتحانی و با زمان‌بندی حل کنید. نخست به ۶ پرسش تعاملی مبتنی بر اطمینان (بخش اول) پاسخ دهید و سپس برای ۶ گزارهٔ درست/نادرست (بخش دوم) و ۲ برهان کامل امتحانی (بخش سوم) پیش از گشودن پاسخ‌نامه‌ها استدلال کامل بنویسید.
:::

---

## بخش اول. پرسش‌های تعاملی مبتنی بر اطمینان (۶ × ۵ نمره)

### پرسش ۱ — اصول میدان و ترتیب (`1.14–1.18`)

```quiz
id: rudin-ch1-mock-q1
cbm: true
prompt: 'فرض کنید $F$ یک میدان مرتب با همانی جمعی $0$ و همانی ضربی $1$ باشد. کدام حکم در هر میدان مرتب $F$ بدون فرض خاصیت کوچک‌ترین کران بالا برقرار است؟'
options:
  - text: '$-(-x) = x$، $0x = 0$ و $-1 < 0 < 1$.'
    correct: true
    feedback: 'درست است! هر دو تساوی حسابی از اصول میدان (گزاره‌های ۱.۱۴ و ۱.۱۶ رودین) و نیز 1 = 1^2 > 0 و بنابراین -1 < 0 از گزارهٔ ۱.۱۸ نتیجه می‌شوند.'
  - text: 'هر زیرمجموعهٔ ناتهی و کران‌دار از بالای $F$ در $F$ سوپرمم دارد.'
    correct: false
    feedback: 'نادرست! Q یک میدان مرتب است اما برای زیرمجموعهٔ {p in Q : p^2 < 2} فاقد خاصیت LUB است.'
  - text: 'برای هر $x > 0$ در $F$ عددی طبیعی $n \in \mathbb{N}$ هست که $n \cdot 1 > x$.'
    correct: false
    feedback: 'نادرست! میدان‌های مرتب ناارشمیدسی مانند میدان توابع گویای R(t) در همهٔ اصول میدان مرتب صدق می‌کنند ولی خاصیت ارشمیدسی ندارند.'
  - text: 'هر عضو مثبت $x \in F$ دارای ریشهٔ دوم $y \in F$ با $y^2 = x$ است.'
    correct: false
    feedback: 'نادرست! در میدان مرتب Q عدد 2 > 0 ریشهٔ دوم گویا ندارد.'
```

### پرسش ۲ — سوپرمم، اینفیمم و عضویت در مجموعه (`1.7–1.11`)

```quiz
id: rudin-ch1-mock-q2
cbm: true
prompt: 'فرض کنید $S$ مجموعهٔ مرتبی با خاصیت کوچک‌ترین کران بالا و $E \subseteq S$ زیرمجموعه‌ای ناتهی و کران‌دار از پایین باشد. کدام حکم همواره درست است؟'
options:
  - text: '$\inf E$ در $S$ موجود است و $\inf E \in E$.'
    correct: false
    feedback: 'نادرست! طبق قضیهٔ ۱.۱۱ رودین inf E موجود است، اما لزوماً عضو E نیست (مثلاً برای E = (0, 1) داریم inf E = 0 که عضو E نیست).'
  - text: '$\inf E$ در $S$ موجود است، با $\sup L$ برابر است که $L = \{x \in S : x \le y\ \forall y \in E\}$، و هرگاه $E$ از بالا نیز کران‌دار باشد $\inf E \le \sup E$.'
    correct: true
    feedback: 'درست است! قضیهٔ ۱.۱۱ رودین inf E = sup L را در S می‌سازد و چون E ناتهی است برای هر x در E داریم inf E <= x <= sup E.'
  - text: '$E$ حتماً از بالا نیز در $S$ کران‌دار است.'
    correct: false
    feedback: 'نادرست! مجموعهٔ E = [0, +infty) در R از پایین به 0 کران‌دار است اما از بالا کران‌دار نیست.'
  - text: 'اگر $\alpha \in S$ برای هر $x \in E$ در $\alpha \le x$ صدق کند، آنگاه $\alpha = \inf E$.'
    correct: false
    feedback: 'نادرست! این شرط تنها نشان می‌دهد alpha یک کران پایین است، نه الزاماً بزرگ‌ترین کران پایین.'
```

### پرسش ۳ — خاصیت ارشمیدسی و چگالی $\mathbb{Q}$ (`1.20`)

```quiz
id: rudin-ch1-mock-q3
cbm: true
prompt: 'در قضیهٔ ۱.۲۰(ب) رودین، برای یافتن یک عدد گویای $p = m/n$ اکیداً میان دو عدد حقیقی $x < y$، نخست $n \in \mathbb{N}$ چنان گزیده می‌شود که $n(y - x) > 1$ و سپس اعداد صحیح $m_1, m_2$ با $-m_2 < nx < m_1$ انتخاب می‌شوند. کدام گام وجود $n$ و $m$ را تضمین می‌کند؟'
options:
  - text: 'تنها اصل خوش‌ترتیبی $\mathbb{Z}$ بدون نیاز به تمامیت $\mathbb{R}$.'
    correct: false
    feedback: 'نادرست! انتخاب n با شرط n(y - x) > 1 متکی بر خاصیت ارشمیدسی (1.20a) است که خود از خاصیت LUB در R ثابت می‌شود.'
  - text: 'خاصیت ارشمیدسی $n$ را با $n(y - x) > 1$ و حدود صحیح $-m_2 < nx < m_1$ را می‌سازد؛ کوچک‌ترین عدد صحیح $m$ با $m > nx$ در $m - 1 \le nx < m < ny$ صدق می‌کند.'
    correct: true
    feedback: 'درست است! از nx < m <= nx + 1 < nx + n(y - x) = ny و تقسیم بر n نتیجه می‌شود x < m/n < y.'
  - text: 'قرار دادن $n = 1$ و انتخاب $m$ برابر جزء صحیح $(x + y)/2$.'
    correct: false
    feedback: 'نادرست! اگر y - x <= 1 باشد (مثلاً x = 0.1 و y = 0.2)، هیچ عدد صحیحی میان x و y نیست.'
  - text: 'به کار بردن قضیهٔ ۱.۲۱ برای گرفتن ریشهٔ $n$-ام از $y - x$.'
    correct: false
    feedback: 'هیچ ریشه‌ای لازم نیست؛ قضیهٔ ۱.۲۰ در رودین پیش از قضیهٔ ۱.۲۱ می‌آید.'
```

### پرسش ۴ — وجود ریشهٔ $n$-ام (`1.21`)

```quiz
id: rudin-ch1-mock-q4
cbm: true
prompt: 'در قضیهٔ ۱.۲۱ رودین، فرض کنید $x > 0$، $n \in \mathbb{N}$، $E = \{t > 0 : t^n < x\}$ و $y = \sup E$. رودین چگونه فرض $y^n < x$ را رد می‌کند؟'
options:
  - text: 'با به‌کارگیری قضیهٔ مقدار میانی برای $f(t) = t^n - x$.'
    correct: false
    feedback: 'رودین قضیهٔ ۱.۲۱ را در فصل ۱ پیش از تعریف پیوستگی و قضیهٔ مقدار میانی در فصل ۴ ثابت می‌کند.'
  - text: 'با انتخاب $0 < h < 1$ به گونه‌ای که $h < (x - y^n) / (n(y + 1)^{n-1})$، تا $(y + h)^n - y^n < hn(y + 1)^{n-1} < x - y^n$ و در نتیجه $y + h \in E$ شود.'
    correct: true
    feedback: 'درست است! با نامساوی b^n - a^n < (b - a) n b^{n-1} برای a = y و b = y + h < y + 1 به عضویت y + h در E می‌رسیم که با y = sup E تناقض دارد.'
  - text: 'با قرار دادن $h = (x - y^n) / n$ بدون وابستگی به $y + 1$.'
    correct: false
    feedback: 'نادرست! بدون تقسیم بر n(y + 1)^{n-1} هنگام y > 1 ممکن است (y + h)^n از x بیشتر شود.'
  - text: 'با ساخت یک بریدگی ددکیند اختصاصی برای $x^{1/n}$ درون $E$.'
    correct: false
    feedback: 'برهان رودین صرفاً از خاصیت LUB در R و نامساوی دوجمله‌ای استفاده می‌کند.'
```

### پرسش ۵ — میدان مختلط، اندازه و ترتیب (`1.24–1.33`)

```quiz
id: rudin-ch1-mock-q5
cbm: true
prompt: 'فرض کنید $z, w \in \mathbb{C}$ دو عدد مختلط باشند. کدام تساوی یا نامساوی به‌طور کلی برقرار است؟'
options:
  - text: 'برای هر $z \in \mathbb{C}$ داریم $z^2 \ge 0$ و بنابراین $\mathbb{C}$ یک میدان مرتب است.'
    correct: false
    feedback: 'نادرست! چون i^2 = -1 < 0 است، C نمی‌تواند میدان مرتب باشد.'
  - text: '$\lvert z + w \rvert^2 + \lvert z - w \rvert^2 = \lvert z \rvert^2 + \lvert w \rvert^2$.'
    correct: false
    feedback: 'نادرست! ضریب ۲ در سمت راست جا افتاده است؛ بسط (z+w)(bar z + bar w) + (z-w)(bar z - bar w) برابر 2|z|^2 + 2|w|^2 است.'
  - text: '$\bigl\lvert \lvert z \rvert - \lvert w \rvert \bigr\rvert \le \lvert z - w \rvert$ و $\lvert z w \rvert = \lvert z \rvert \lvert w \rvert$.'
    correct: true
    feedback: 'درست است! هم نامساوی مثلثی معکوس (تمرین ۱.۱۳ رودین) و هم خاصیت ضربی اندازه (۱.۳۳پ) برای همهٔ اعداد مختلط برقرارند.'
  - text: 'نامساوی $\operatorname{Re}(z) \le \lvert z \rvert$ هنگام $\operatorname{Re}(z) < 0$ نقض می‌شود.'
    correct: false
    feedback: 'نادرست! نامساوی Re(z) <= |Re(z)| <= |z| برای تمام اعداد مختلط از جمله بخش حقیقی منفی برقرار است.'
```

### پرسش ۶ — حالت تساوی کوشی–شوارتز و فضای $\mathbb{R}^k$ (`1.35–1.37`)

```quiz
id: rudin-ch1-mock-q6
cbm: true
prompt: 'برای دو بردار ناصفر $\mathbf{x}, \mathbf{y} \in \mathbb{R}^k$، تساوی $\lvert \mathbf{x} \cdot \mathbf{y} \rvert = \lvert \mathbf{x} \rvert \lvert \mathbf{y} \rvert$ چه زمانی برقرار است؟'
options:
  - text: 'اگر و تنها اگر $\mathbf{x}$ و $\mathbf{y}$ متعامد باشند ($\mathbf{x} \cdot \mathbf{y} = 0$).'
    correct: false
    feedback: 'نادرست! دو بردار متعامد ناصفر مقدار 0 = |x . y| < |x| |y| می‌دهند.'
  - text: 'اگر و تنها اگر عدد حقیقی $c \in \mathbb{R}$ موجود باشد که $\mathbf{x} = c\mathbf{y}$ (به‌طور هم‌ارز، $\mathbf{x}$ و $\mathbf{y}$ وابستهٔ خطی باشند).'
    correct: true
    feedback: 'درست است! در برهان ۱.۳۵ و ۱.۳۷ رودین، صفر شدن |x - t y|^2 در t = (x . y)/|y|^2 مستلزم x = t y است.'
  - text: 'فقط وقتی $\mathbf{x} = c\mathbf{y}$ با $c > 0$.'
    correct: false
    feedback: 'دقت کنید! شرط c > 0 برای تساوی |x + y| = |x| + |y| لازم است، ولی در |x . y| = |x||y| ضریب منفی c < 0 هم تساوی می‌دهد.'
  - text: 'اگر و تنها اگر $\lvert \mathbf{x} \rvert = \lvert \mathbf{y} \rvert$.'
    correct: false
    feedback: 'نادرست! دو بردار متعامد هم‌اندازهٔ (1, 0) و (0, 1) در |x . y| = 0 < 1 صدق می‌کنند.'
```

:sidenote[نکتهٔ CBM: در مسائل رودین، میان هم‌خطی آزاد (c ناصفر با هر علامت) برای تساوی کوشی-شوارتز و هم‌خطی هم‌جهت (c >= 0) برای تساوی نامساوی مثلثی تمایز بگذارید.]

---

## بخش دوم. درست یا نادرست — برهان یا مثال نقض (۶ × ۷ نمره)

ابتدا برای هر ۶ گزاره پاسخ کامل بنویسید و سپس پاسخ‌نامهٔ کشویی را بگشایید:

1. **گزارهٔ T1:** هر زیرمجموعهٔ ناتهی و کران‌دار از پایین در یک مجموعهٔ مرتبِ دارای خاصیت کوچک‌ترین کران بالا، در همان مجموعه دارای اینفیمم است.
2. **گزارهٔ T2:** اگر $E \subset \mathbb{R}$ ناتهی و از بالا کران‌دار باشد و $\alpha = \sup E$، آنگاه $\alpha \in E$.
3. **گزارهٔ T3:** میان هر دو عدد حقیقی متمایز $x < y$، دست‌کم یک عدد گنگ و دست‌کم یک عدد گویا وجود دارد.
4. **گزارهٔ T4:** مجموعهٔ $\mathbb{C}$ می‌تواند به یک رابطهٔ ترتیب اکید $<$ مجهز شود که اصول مجموعهٔ مرتب را برآورده کند، هرچند هیچ ترتیبی $\mathbb{C}$ را میدان مرتب نمی‌سازد.
5. **گزارهٔ T5:** برای هر دو زیرمجموعهٔ ناتهی و کران‌دار $A, B \subset \mathbb{R}$ داریم $\sup(AB) = (\sup A)(\sup B)$، که $AB = \{ab : a \in A,\ b \in B\}$.
6. **گزارهٔ T6:** در $\mathbb{R}^k$، تساوی $\lvert \mathbf{x} + \mathbf{y} \rvert = \lvert \mathbf{x} \rvert + \lvert \mathbf{y} \rvert$ برقرار است اگر و تنها اگر $\mathbf{x}$ و $\mathbf{y}$ وابستهٔ خطی باشند.

:::success[پاسخ‌نامهٔ تشریحی بخش دوم (T1–T6)]{foldable}
1. **T1 — درست.** در [[theorem-lub-implies-glb]] (قضیهٔ ۱.۱۱ رودین) ثابت شده است: مجموعهٔ کران‌های پایین $L$ برای $B$ ناتهی است (چون $B$ از پایین کران‌دار است) و از بالا به هر $b \in B$ کران‌دار است (چون $B \neq \emptyset$)؛ پس $\alpha = \sup L$ در $S$ موجود است و $\alpha = \inf B$.
2. **T2 — نادرست.** $E = (0, 1) \subset \mathbb{R}$ ناتهی و از بالا کران‌دار است با $\sup E = 1$، اما $1 \notin E$ ([[pitfall-supremum-vs-maximum]]).
3. **T3 — درست.** چگالی $\mathbb{Q}$ ([[archimedean-property-and-density-of-q]]) عدد گویای $p$ با $x < p < y$ را می‌دهد. با اعمال همان قضیه بر $x - \sqrt{2} < y - \sqrt{2}$، عدد گویای $q \in \mathbb{Q}$ با $x - \sqrt{2} < q < y - \sqrt{2}$ یافت می‌شود؛ پس $q + \sqrt{2} \in (x, y)$ است و بنا بر [[theorem-irrationality-of-sqrt2]] و [[rudin-ch1-ex-01]] عددی گنگ است.
4. **T4 — درست.** ترتیب واژه‌نامه‌ای $(a, b) < (c, d) \iff a < c$ یا ($a = c$ و $b < d$) در بازتاب‌ناپذیری، سه‌حالتی و تعدی صدق می‌کند (پس $\mathbb{C}$ مجموعهٔ مرتب است)، درحالی‌که [[rudin-ch1-ex-08]] ثابت می‌کند هیچ ترتیبی $\mathbb{C}$ را میدان مرتب نمی‌سازد و [[rudin-ch1-ex-09]] نشان می‌دهد ترتیب واژه‌نامه‌ای فاقد خاصیت LUB است.
5. **T5 — نادرست.** برای $A = B = [-2, -1]$ داریم $\sup A = \sup B = -1$ و $(\sup A)(\sup B) = 1$، درحالی‌که $AB = [1, 4]$ دارای $\sup(AB) = 4$ است.
6. **T6 — نادرست.** بردارهای $\mathbf{x} = (1, 0)$ و $\mathbf{y} = (-1, 0)$ در $\mathbb{R}^2$ وابستهٔ خطی هستند ($\mathbf{y} = -\mathbf{x}$)، اما $\lvert \mathbf{x} + \mathbf{y} \rvert = 0 \neq 2 = \lvert \mathbf{x} \rvert + \lvert \mathbf{y} \rvert$. تساوی در نامساوی مثلثی برقرار است اگر و تنها اگر $\mathbf{x}\cdot\mathbf{y} = \lvert \mathbf{x} \rvert \lvert \mathbf{y} \rvert$ باشد، یعنی یکی مضرب اسکالر **نامنفی** دیگری باشد ([[theorem-cauchy-schwarz-and-triangle-inequality]] و [[rudin-ch1-ex-15]]).
:::

---

## بخش سوم. دو برهان تشریحی راهنمایی‌شده (۲ × ۱۴ نمره)

### مسئلهٔ P1 — جمع‌پذیری سوپرمم: $\sup(A + B) = \sup A + \sup B$

فرض کنید $A, B \subset \mathbb{R}$ زیرمجموعه‌هایی ناتهی و از بالا کران‌دار در $\mathbb{R}$ باشند و $A + B = \{a + b : a \in A,\ b \in B\}$. با استفاده از تمامیت $\mathbb{R}$ و مشخصهٔ $\varepsilon$-ای سوپرمم ثابت کنید $\sup(A + B)$ موجود است و با $\sup A + \sup B$ برابر است.

::::::success[پاسخ نمونهٔ P1]{foldable}

:::::proof[برهان تساوی sup(A + B) = sup A + sup B]{#proof-p1}

::::step[گام ۱: بررسی وجود و برقراری نامساوی کران بالا]{#step-p1-1 cites="ordered-set-and-least-upper-bound-property,real-field-existence-theorem"}
چون $A$ و $B$ در $\mathbb{R}$ ناتهی و از بالا کران‌دارند، تمامیت $\mathbb{R}$ دو عدد حقیقی متناهی $\alpha = \sup A$ و $\beta = \sup B$ را به دست می‌دهد. هر عضو $c \in A + B$ به صورت $c = a + b$ با $a \in A$ و $b \in B$ نوشته می‌شود. ازآنجاکه $a \le \alpha$ و $b \le \beta$، جمع نامساوی‌ها در میدان مرتب $\mathbb{R}$ نتیجه می‌دهد $a + b \le \alpha + \beta$. همچنین $A + B \neq \emptyset$ زیرا $A$ و $B$ ناتهی هستند؛ پس $\sup(A + B)$ در $\mathbb{R}$ موجود است و در $\sup(A + B) \le \alpha + \beta$ صدق می‌کند.
::::

::::step[گام ۲: اثبات نامساوی معکوس با شاهدهای اپسیلون-دوم]{#step-p1-2 uses="step-p1-1" cites="pitfall-supremum-vs-maximum,ordered-field-and-order-props" proves="G1"}
فرض کنید $\varepsilon > 0$ دلخواه باشد. چون $\alpha - \varepsilon/2 < \alpha = \sup A$، عضوی $a \in A$ وجود دارد که $a > \alpha - \varepsilon/2$. به همین ترتیب، چون $\beta - \varepsilon/2 < \beta = \sup B$، عضوی $b \in B$ وجود دارد که $b > \beta - \varepsilon/2$. با جمع دو نامساوی اکید به عضوی $a + b \in A + B$ می‌رسیم که در نامساوی زیر صدق می‌کند:

$$
a + b > (\alpha + \beta) - \varepsilon.
$$

بنابراین هیچ عددی کوچک‌تر از $\alpha + \beta$ نمی‌تواند کران بالای $A + B$ باشد و ناگزیر $\sup(A + B) \ge \alpha + \beta$ است. ترکیب دو نامساوی نتیجه می‌دهد $\sup(A + B) = \sup A + \sup B$. $\blacksquare$

:::warrant[چرا اپسیلون را به دو بخش اپسیلون-دوم تقسیم می‌کنیم؟]
دو شاهد مستقل $a \in A$ و $b \in B$ هنگام تشکیل مجموع $a + b$ خطاهای جمعی ایجاد می‌کنند؛ تخصیص بودجهٔ $\varepsilon/2$ به هر شاهد تضمین می‌کند مجموع فاصله تا $\alpha + \beta$ اکیداً کمتر از $\varepsilon$ بماند.
:::
::::

:::::

::::::

:sidenote[نکتهٔ تصحیح امتحان: در گام ۱ مسئلهٔ P1 همیشه پیش از به کار بردن خاصیت کوچک‌ترین کران بالا در R، ناتهی بودن مجموعهٔ A + B را صریحاً بیان کنید.]

### مسئلهٔ P2 — شرط لازم و کافی تساوی در نامساوی کوشی–شوارتز (تمرین `1.15`)

فرض کنید $\mathbf{x}, \mathbf{y} \in \mathbb{R}^k$ و $\mathbf{y} \neq \mathbf{0}$. ثابت کنید $\lvert \mathbf{x} \cdot \mathbf{y} \rvert = \lvert \mathbf{x} \rvert \lvert \mathbf{y} \rvert$ برقرار است اگر و تنها اگر عددی حقیقی $\lambda \in \mathbb{R}$ موجود باشد که $\mathbf{x} = \lambda \mathbf{y}$ (مقایسه با [[rudin-ch1-ex-15]] و [[proof-cauchy-schwarz-and-triangle-inequality]]).

::::::success[پاسخ نمونهٔ P2]{foldable}

:::::proof[برهان شرط تساوی نامساوی کوشی-شوارتز حقیقی]{#proof-p2}

::::step[گام ۱: ضرورت — صفر کردن مربع نرم تفاضل]{#step-p2-1 cites="theorem-cauchy-schwarz-and-triangle-inequality,proof-cauchy-schwarz-and-triangle-inequality"}
فرض کنید $\lvert \mathbf{x} \cdot \mathbf{y} \rvert = \lvert \mathbf{x} \rvert \lvert \mathbf{y} \rvert$. چون $\mathbf{y} \neq \mathbf{0}$، داریم $\lvert \mathbf{y} \rvert^2 > 0$ و می‌توانیم $\lambda = (\mathbf{x} \cdot \mathbf{y}) / \lvert \mathbf{y} \rvert^2 \in \mathbb{R}$ را تعریف کنیم. بسط مربع نُرم اقلیدسی برای $\mathbf{x} - \lambda \mathbf{y}$ می‌دهد:

$$
\begin{aligned}
\lvert \mathbf{x} - \lambda \mathbf{y} \rvert^2 &= \lvert \mathbf{x} \rvert^2 - 2\lambda(\mathbf{x} \cdot \mathbf{y}) + \lambda^2 \lvert \mathbf{y} \rvert^2 \\
&= \lvert \mathbf{x} \rvert^2 - \frac{(\mathbf{x} \cdot \mathbf{y})^2}{\lvert \mathbf{y} \rvert^2}.
\end{aligned}
$$

با جایگذاری $(\mathbf{x} \cdot \mathbf{y})^2 = \lvert \mathbf{x} \rvert^2 \lvert \mathbf{y} \rvert^2$ در صورت کسر به $\lvert \mathbf{x} - \lambda \mathbf{y} \rvert^2 = 0$ می‌رسیم. بنا بر معین بودن نُرم اقلیدسی (بند (ب) قضیهٔ ۱.۳۷ رودین)، داریم $\mathbf{x} - \lambda \mathbf{y} = \mathbf{0}$ و لذا $\mathbf{x} = \lambda \mathbf{y}$.
::::

::::step[گام ۲: کفایت — تحقیق تساوی به ازای x = lambda y]{#step-p2-2 uses="step-p2-1" cites="euclidean-space-inner-product-and-norm,rudin-ch1-ex-15" proves="G2"}
برعکس، فرض کنید $\mathbf{x} = \lambda \mathbf{y}$ برای یک $\lambda \in \mathbb{R}$. با استفاده از دوخطی بودن ضرب داخلی و همگنی نُرم اقلیدسی (بند (پ) قضیهٔ ۱.۳۷) محاسبه می‌کنیم:

$$
\begin{aligned}
\lvert \mathbf{x} \cdot \mathbf{y} \rvert &= \lvert (\lambda \mathbf{y}) \cdot \mathbf{y} \rvert = \lvert \lambda \rvert \lvert \mathbf{y} \rvert^2 \\
&= (\lvert \lambda \rvert \lvert \mathbf{y} \rvert) \lvert \mathbf{y} \rvert = \lvert \lambda \mathbf{y} \rvert \lvert \mathbf{y} \rvert = \lvert \mathbf{x} \rvert \lvert \mathbf{y} \rvert.
\end{aligned}
$$

بنابراین تساوی برقرار است اگر و تنها اگر برای عددی $\lambda \in \mathbb{R}$ داشته باشیم $\mathbf{x} = \lambda \mathbf{y}$. $\blacksquare$

:::warrant[اگر y = 0 باشد چه رخ می‌دهد؟]
وقتی $\mathbf{y} = \mathbf{0}$ باشد، تساوی $0 = 0$ همواره برقرار است و رابطهٔ $\mathbf{y} = 0 \cdot \mathbf{x}$ همچنان وابستگی خطی را نشان می‌دهد؛ جدا کردن حالت $\mathbf{y} \neq \mathbf{0}$ صرفاً از تقسیم بر $\lvert \mathbf{y} \rvert^2 = 0$ هنگام تعریف $\lambda$ جلوگیری می‌کند.
:::
::::

:::::

::::::
