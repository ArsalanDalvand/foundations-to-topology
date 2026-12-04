---
uid: MK-0637EH
kind: problem
subtype: university_proof
slug: rudin-ch1-ex-03
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:b10f2a3bf988"
translators:
  - "process:ai-translator/2.0"
title_fa: 'تمرین ۱.۳ رودین — اثبات گزارهٔ ۱.۱۵ (خواص ضربی میدان)'
title_en: 'Rudin Exercise 1.3 — Proof of Proposition 1.15 (Multiplicative Field Properties)'
aliases:
  - تمرین ۳ فصل ۱ رودین
  - برهان گزاره ۱.۱۵ رودین
slogan_fa: 'اثبات قانون حذف ضربی، یکتایی عضو همانی ۱، یکتایی وارون ضربی و خاصیت 1/(1/x) = x از اصول میدان'
slogan_en: 'Proving multiplicative cancellation, uniqueness of 1 and 1/x, and double reciprocals from axioms (M).'
msc_primary: '12J15'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: apply
bloom_knowledge: procedural
dok: 2
answer_type: proof
sources:
  - 'rudin-pma-3e#Ch1.Ex3:p22'
  - 'rudin-pma-3e#Sec1.15:p6'
authors:
  - 'human:arsalan-dalvand'
created: '2026-12-04T12:00:00Z'
updated: '2026-12-04T12:00:00Z'
rel_requires:
  - field-axioms-and-arithmetic-props
rel_applies_theorem:
  - field-axioms-and-arithmetic-props
tags:
  - اصول_موضوع_میدان
  - قانون_حذف
  - وارون_ضربی
  - جبر
  - رودین
---

:::question[تمرین ۱.۳ — اثبات گزارهٔ ۱.۱۵]{#problem}
گزارهٔ ۱.۱۵ رودین ([[field-axioms-and-arithmetic-props|اصول موضوع میدان و خواص جبری جمع و ضرب]]) را ثابت کنید: اصول موضوع ضرب در یک میدان $F$ گزاره‌های زیر را برای همهٔ $x, y, z \in F$ نتیجه می‌دهند:

* **(a)** اگر :hyp[$x \neq 0$ و $xy = xz$]{#H1} باشد، آنگاه :goal[$y = z$]{#G1}.
* **(b)** اگر :hyp[$x \neq 0$ و $xy = x$]{#H2} باشد، آنگاه :goal[$y = 1$]{#G2}.
* **(c)** اگر :hyp[$x \neq 0$ و $xy = 1$]{#H3} باشد، آنگاه :goal[$y = 1/x$]{#G3}.
* **(d)** اگر :hyp[$x \neq 0$]{#H4} باشد، آنگاه :goal[$1/(1/x) = x$]{#G4}.
:::

:::hint[راهنمایی ۱: صورت‌بندی و چیدمان]{#tier-1 tier=1 foldable}
گزارهٔ ۱.۱۵ را با همتای جمعی آن یعنی گزارهٔ ۱.۱۴ ([[field-axioms-and-arithmetic-props|اصول موضوع میدان]]) مقایسه کنید. جمع $+$ را با ضرب $\cdot$، عدد $0$ را با $1$، و $-x$ را با $1/x$ جایگزین کنید و هر جا از اصل (M5) بهره می‌برید، شرط $x \neq 0$ را یادآوری کنید.
:::

:::hint[راهنمایی ۲: ایدهٔ کلیدی و ابزارها]{#tier-2 tier=2 foldable}
نخست قسمت **(a)** را با اصول (M2) تا (M5) ثابت کنید و سپس **(b)** و **(c)** را به ترتیب با گرفتن $z = 1$ و $z = 1/x$ به‌عنوان حالت‌های خاص **(a)** نتیجه بگیرید. برای **(d)**، ابتدا ناصفر بودن $1/x$ را بررسی کنید و سپس **(c)** را با $1/x$ به جای $x$ به کار ببرید.
:::

:::hint[راهنمایی ۳: اسکلت برهان]{#tier-3 tier=3 foldable}
1. برای (a)، از $y = 1 \cdot y$ آغاز کنید، $1 = (1/x) \cdot x$ را با (M5) و (M2) جایگزین کنید، با (M3) شرکت‌پذیری را اعمال کنید، $xy = xz$ را بنشانید و گام‌ها را به عقب بازگردید تا به $z$ برسید.
2. برای (b)، با استفاده از (M4) و (M2) بنویسید $xy = x = x \cdot 1$ و سپس (a) را به کار ببرید.
3. برای (c)، با استفاده از (M5) بنویسید $xy = 1 = x \cdot (1/x)$ و سپس (a) را به کار ببرید.
4. برای (d)، نشان دهید $1/x \neq 0$ (زیرا $x \cdot 0 = 0 \neq 1$)، با (M2) و (M5) بنویسید $(1/x) \cdot x = 1$ و سپس (c) را به کار ببرید.
:::

:::::solution[راه‌حل کامل و استوار]{#solution foldable}

::::proof[برهان گام‌به‌گام گزارهٔ ۱.۱۵ رودین از اصول موضوع]

:::step[گام ۱: اثبات قسمت (a) — قانون حذف ضربی]{uses="H1" proves="G1" cites="field-axioms-and-arithmetic-props"}
فرض کنید $x \neq 0$ و $xy = xz$ ($H1$). بنا بر اصل موضوع (M5)، عضوی مانند $1/x \in F$ وجود دارد که $x \cdot (1/x) = 1$، و بنا بر جابه‌جایی (M2)، داریم $(1/x) \cdot x = 1$. با به کار بردن (M4)، (M2)، (M3) و فرض $xy = xz$ محاسبه می‌کنیم:
$$
\begin{aligned}
y &= 1 \cdot y && \text{(M4)} \\
  &= \left(\frac{1}{x} \cdot x\right) y && \text{(M5), (M2)} \\
  &= \frac{1}{x}(xy) && \text{(M3)} \\
  &= \frac{1}{x}(xz) && (xy = xz) \\
  &= \left(\frac{1}{x} \cdot x\right) z && \text{(M3)} \\
  &= 1 \cdot z && \text{(M5), (M2)} \\
  &= z && \text{(M4)}.
\end{aligned}
$$
این ($G1$) را ثابت می‌کند.
:::

:::step[گام ۲: اثبات قسمت (b) — یکتایی همانی ضربی]{uses="H2" proves="G2"}
فرض کنید $x \neq 0$ و $xy = x$ ($H2$). بنا بر اصول موضوع (M4) و (M2) داریم:
$$
x = 1 \cdot x = x \cdot 1,
$$
پس $xy = x \cdot 1$. به کار بردن قسمت (a) با $z = 1$ نتیجه می‌دهد $y = 1$، که ($G2$) را ثابت می‌کند.
:::

:::step[گام ۳: اثبات قسمت (c) — یکتایی وارون ضربی]{uses="H3" proves="G3"}
فرض کنید $x \neq 0$ و $xy = 1$ ($H3$). بنا بر اصل موضوع (M5) داریم $x \cdot (1/x) = 1$، پس $xy = x \cdot (1/x)$. به کار بردن قسمت (a) با $z = 1/x$ نتیجه می‌دهد $y = 1/x$، که ($G3$) را ثابت می‌کند.
:::

:::step[گام ۴: اثبات قسمت (d) — وارون مضاعف]{uses="H4" proves="G4" cites="field-axioms-and-arithmetic-props"}
فرض کنید $x \neq 0$ ($H4$). بنا بر اصل موضوع (M5)، عضو $1/x \in F$ وجود دارد و در $x \cdot (1/x) = 1$ صدق می‌کند. نخست توجه کنید که $1/x \neq 0$ است: اگر $1/x = 0$ می‌بود، آنگاه $1 = x \cdot (1/x) = x \cdot 0 = 0$ (بنا بر گزارهٔ ۱.۱۶(a) در [[field-axioms-and-arithmetic-props|اصول موضوع میدان]])، که با $1 \neq 0$ در اصل (M4) تناقض دارد. بنابراین $1/(1/x)$ بنا بر (M5) تعریف‌پذیر است.

بنا بر جابه‌جایی (M2) و (M5) داریم:
$$
\left(\frac{1}{x}\right) \cdot x = x \cdot \left(\frac{1}{x}\right) = 1.
$$
به کار بردن قسمت (c) با $1/x$ به جای $x$ و $x$ به جای $y$ نتیجه می‌دهد $1/(1/x) = x$، که ($G4$) را ثابت می‌کند. $\blacksquare$
:::

::::

:::::

:::pitfall[خطاهای رایج و حالت‌های مرزی]
1. **حذف کردن صفر:** برخلاف گزارهٔ ۱.۱۴(a) (که در آن $x + y = x + z$ همیشه نتیجه می‌دهد $y = z$)، گزارهٔ ۱.۱۵(a) نیازمند شرط $x \neq 0$ است. برای نمونه، $0 \cdot 2 = 0 = 0 \cdot 3$ در هر میدانی برقرار است ولی $2 \neq 3$.
2. **به کار بردن (c) برای $1/x$ بدون بررسی $1/x \neq 0$:** پیش از نوشتن $1/(1/x)$ یا استفاده از قسمت (c) برای $1/x$ باید نشان داد $1/x \neq 0$، که از $x \cdot (1/x) = 1 \neq 0$ و $x \cdot 0 = 0$ به دست می‌آید.
3. **نادیده گرفتن اصل جابه‌جایی (M2):** اصل (M4) می‌گوید $1x = x$ و اصل (M5) می‌گوید $x \cdot (1/x) = 1$ که هر دو با یک ترتیب خاص بیان شده‌اند؛ تغییر ترتیب به $x \cdot 1 = x$ یا $(1/x) \cdot x = 1$ مستلزم استناد صریح به (M2) است.
:::

:::remark[نگرش کلان و پیوندها]
اصول موضوع (M1) تا (M5) دقیقاً بیان می‌کنند که $F \setminus \{0\}$ تحت ضرب یک گروه آبلی تشکیل می‌دهد، همان‌طور که اصول (A1) تا (A5) می‌گویند $F$ تحت جمع یک گروه آبلی است.

بنابراین گزاره‌های ۱.۱۴ و ۱.۱۵ همان حقایق مجرد نظریهٔ گروه‌ها — قانون حذف، یکتایی عضو همانی، یکتایی وارون و $(a^{-1})^{-1} = a$ — هستند که یک بار به صورت جمعی در $F$ و بار دیگر به صورت ضربی در $F \setminus \{0\}$ نوشته شده‌اند. نکتهٔ ظریف این است که اثبات $1/x \neq 0$ تنها جایی است که از (M1)–(M5) فراتر رفته و از گزارهٔ ۱.۱۶(a) (مبتنی بر (D) و (A)) برای پیوند دادن $0$ به ضرب کمک می‌گیرد.
:::
