---
uid: MK-Y4TS42
kind: collection
subtype: index_hub
slug: ch08-exam-cheatsheet-and-counterexamples
status: canonical
schema_version: 2.0.0
lang: fa
translation_role: translation
translation_status: synced
source_lang: en
source_hash: "sha256:4610cfe5ecae"
translators:
  - process:ai-translator/2.0
title_fa: چکیده‌نامهٔ امتحانی فصل ۲ رودین و بانک ۱۲ مثال نقض طلایی
title_en: Rudin Chapter 2 Exam Cheatsheet & 12 Golden Counterexamples
aliases:
  - چکیده‌نامه فصل ۲ رودین
  - بانک مثال نقض توپولوژی متری
slogan_fa: نقشهٔ یک‌صفحه‌ای کل روابط توپولوژیکی فصل ۲ رودین همراه با ۱۲ مثال نقض استاندارد برای سؤالات درست/نادرست امتحان
slogan_en: One-page implication graph of Rudin Chapter 2 theorems paired with 12 golden counterexamples for True/False and proof-vs-refute exams
msc_primary: '54-02'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: evaluate
bloom_knowledge: metacognitive
dok: 3
sources:
  - rudin-pma-3e#Chap2:p24-46
authors:
  - human:arsalan-dalvand
created: '2026-12-04T16:30:00Z'
updated: '2026-12-04T16:30:00Z'
rel_requires:
  - ch08-rudin-basic-topology-handout
  - theorem-heine-borel
  - theorem-connected-subsets-of-r
tags:
  - آمادگی_امتحان
  - چکیده‌نامه
  - مثال_نقض
  - رودین_فصل۲
---

:::abstract[نحوهٔ استفاده برای مرور سریع شب امتحان]
امتحانات دانشگاهی فصل دوم رودین بیش از هر چیز روی دو مهارت دست می‌گذارند: تشخیص دقیق استلزام قضایا در فضای متری عمومی نسبت به $\mathbb{R}^k$، و رد سریع گزاره‌های نادرست با یک مثال نقض کوتاه و تمیز. پیش از حل [[ch08-mock-midterm-exam]]، این نمودار و ۱۲ مثال نقض را مرور کنید.
:::

---

## ۱. نقشهٔ یک‌صفحه‌ای استلزام‌های فصل ۲ (`2.15–2.47`)

```mermaid
flowchart TD
    M["فضای متری (X, d)"] --> Open["باز و بسته (۲.۱۸ تا ۲.۲۴)"]
    Open --> Closure["بستار = E ∪ E' (۲.۲۶ تا ۲.۲۸)"]
    Open --> Rel["باز بودن نسبی (۲.۳۰)"]
    M --> Comp["فشرده (پوشش باز ۲.۳۲)"]
    Comp --> Closed["فشرده ⟹ بسته و کران‌دار (۲.۳۴ و تم. ۲.۱۶)"]
    Comp --> Int["اشتراک آشیانه‌ای فشرده ناتهی است (۲.۳۶)"]
    Comp --> LimPt["زیرمجموعهٔ نامتناهی نقطهٔ حدی دارد (۲.۳۷)"]
    Rk["فضای اقلیدسی R^k"] --> KCell["حجره‌های k-بعدی فشرده‌اند (۲.۴۰)"]
    KCell --> HB["هاینه–بورل (۲.۴۱): بسته و کران‌دار ⟺ فشرده"]
    HB --> BW["وایرشتراس–بولزانو (۲.۴۲): نامتناهی کران‌دار ⟹ نقطهٔ حدی"]
    Comp --> Perf["فشردهٔ کامل ناتهی ⟹ ناشمارا (۲.۴۳)"]
    Perf --> Cantor["مجموعهٔ کانتور P (۲.۴۴): فشرده، کامل، ناشمارا، بی‌بازه"]
    M --> Conn["همبندی (۲.۴۵): ناپذیر برای افراز جداشده"]
    Conn --> RConn["در خط حقیقی R (۲.۴۷): همبند ⟺ بازه / محدب"]
```

---

## ۲. جدول فرمول‌ها و هم‌ارزی‌های کلیدی

| مفهوم | معیار دقیق | شرط فضای فراگیر | مرجع |
| --- | --- | --- | --- |
| فشردگی | هر پوشش باز $\{G_\alpha\}$ دارای زیرپوشش متناهی است | هر فضای متری | [[open-covers-and-compact-sets]] |
| زیرمجموعهٔ بستهٔ مجموعهٔ فشرده | $F$ بسته و $F \subseteq K$ ($K$ فشرده) $\implies F$ فشرده | هر فضای متری | [[closed-subsets-of-compact-sets]] |
| قضیهٔ هاینه–بورل | بسته و کراندار $\iff$ فشرده $\iff$ هر زیرمجموعهٔ نامتناهی نقطهٔ حدی در $K$ دارد | فقط $\mathbb{R}^k$! | [[theorem-heine-borel]] |
| باز بودن نسبی | $E \subseteq Y \subseteq X$ در $Y$ باز است $\iff E = Y \cap G$ ($G$ در $X$ باز) | هر فضای متری | [[relative-openness-in-subspaces]] |
| همبندی در $\mathbb{R}^1$ | $E$ همبند است $\iff$ اگر $x, y \in E$ و $x < z < y$ آنگاه $z \in E$ | فقط $\mathbb{R}^1$! | [[theorem-connected-subsets-of-r]] |
| مجموعهٔ کانتور $P$ | $P = \bigcap_{n=1}^\infty E_n$، $\lvert P \rvert = \mathfrak{c}$، $P'=P$، $P^\circ=\emptyset$، طول کل $0$ | $\mathbb{R}^1$ | [[cantor-set-construction-and-properties]] |

---

## ۳. بانک ۱۲ مثال نقض طلایی (پادزهر دام‌های امتحان)

1. **ادعای غلط:** *هر مجموعهٔ بسته و کراندار در هر فضای متری فشرده است.*
   * **مثال نقض:** فضای گسستهٔ نامتناهی با متریک $d(x,y)=1$ ($x\neq y$) یا $S = \{q \in \mathbb{Q} : 2 < q^2 < 3\}$ ([[pitfall-closed-bounded-not-compact]] و [[rudin-ch2-ex-16]]).
   * **علت شکست:** پوشش باز تک‌عضوی $\big\{\{x\}\big\}_{x \in X}$ زیرپوشش متناهی ندارد.

2. **ادعای غلط:** *مجموعه‌ای که باز نباشد، بسته است.*
   * **مثال نقض:** $[0, 1) \subseteq \mathbb{R}^1$ یا $\mathbb{Q} \subseteq \mathbb{R}^1$ ([[pitfall-open-closed-and-ball-closure]]).

3. **ادعای غلط:** *فقط $\emptyset$ و $X$ می‌توانند هم‌زمان باز و بسته باشند.*
   * **مثال نقض:** در $Y = \mathbb{Q}$ مجموعهٔ $(-\sqrt{2}, \sqrt{2}) \cap \mathbb{Q} = [-\sqrt{2}, \sqrt{2}] \cap \mathbb{Q}$ هم باز و هم بستهٔ ناصفر است ([[relative-openness-in-subspaces]]).

4. **ادعای غلط:** *بستار گوی باز $B_r(x)$ همیشه با $\{y : d(x,y) \le r\}$ برابر است.*
   * **مثال نقض:** در فضای گسسته با دست‌کم دو نقطه، $\overline{B_1(x)} = \{x\} \neq X = \{y : d(x,y) \le 1\}$ ([[pitfall-open-closed-and-ball-closure]]).

5. **ادعای غلط:** *اشتراک نامتناهی مجموعه‌های باز، باز است یا اجتماع نامتناهی مجموعه‌های بسته، بسته است.*
   * **مثال نقض:** $\bigcap_{n=1}^\infty (-1/n, 1/n) = \{0\}$ (باز نیست) و $\bigcup_{n=1}^\infty [1/n, 1] = (0, 1]$ (بسته نیست) ([[open-closed-duality-and-arbitrary-unions]]).

6. **ادعای غلط:** *اشتراک دنبالهٔ تودرتوی کاهشی از مجموعه‌های بسته (یا کراندار) ناتهی همیشه ناتهی است.*
   * **مثال نقض:** $F_n = [n, \infty)$ (بسته اما ناکراندار) یا $G_n = (0, 1/n)$ (کراندار اما غیربسته)، هر دو دارای اشتراک تهی ([[cantor-intersection-theorem-compact]]).

7. **ادعای غلط:** *در هر فضای متری، هر زیرمجموعهٔ کراندارِ نامتناهی نقطهٔ حدی دارد.*
   * **مثال نقض:** هر فضای متری گسستهٔ نامتناهی؛ قطر آن $1$ است اما $X' = \emptyset$ ([[infinite-subsets-of-compact-sets]]).

8. **ادعای غلط:** *هر مجموعهٔ بستهٔ ناشمارا کامل است (یا هر مجموعهٔ نامتناهی بی‌شمار نقطهٔ حدی دارد).*
   * **مثال نقض:** $[0, 1] \cup \{2\}$ بسته و ناشماراست ولی $2$ نقطهٔ منفرد است؛ و $\{1/n : n \in \mathbb{N}\}$ نامتناهی است با تنها یک نقطهٔ حدی $0$ ([[theorem-uncountability-of-perfect-sets]]).

9. **ادعای غلط:** *هر زیرمجموعهٔ ناشمارای $\mathbb{R}^1$ حتماً دست‌کم یک بازهٔ باز در خود دارد.*
   * **مثال نقض:** مجموعهٔ کانتور $P$ ([[cantor-set-construction-and-properties]]) ناشمارا، بسته و کامل است ولی درون تهی دارد.

10. **ادعای غلط:** *عملگر مشتق با اشتراک جابه‌جا می‌شود، یعنی $(A \cap B)' = A' \cap B'$.*
    * **مثال نقض:** $A = (0, 1)$ و $B = (1, 2)$، درحالی‌که $(A\cap B)' = \emptyset$ اما $A' \cap B' = \{1\}$ (مقایسه با اتحاد در [[rudin-ch2-ex-06]]).

11. **ادعای غلط:** *اشتراک دو مجموعهٔ همبند در $\mathbb{R}^2$ همواره همبند است.*
    * **مثال نقض:** دو کمان دایره که در دو نقطهٔ قطبی یکدیگر را قطع می‌کنند اشتراک دو‌نقطه‌ای (ناهمبند) دارند (مقایسه با [[rudin-ch2-ex-19]]).

12. **ادعای غلط:** *یک زیرمجموعهٔ ناشمارا از فضای جدایی‌پذیر می‌تواند هیچ نقطهٔ چگالشی نداشته باشد.*
    * **مثال نقض:** بر پایهٔ [[rudin-ch2-ex-27]] و [[rudin-ch2-ex-28]]، هر زیرمجموعهٔ ناشمارا در فضای متری جدایی‌پذیر ناشمارا تا نقطهٔ چگالش دارد.

> **آزمون شبیه‌ساز:** اکنون آماده‌اید در [[ch08-mock-midterm-exam]] سرعت و دقت خود را محک بزنید.
