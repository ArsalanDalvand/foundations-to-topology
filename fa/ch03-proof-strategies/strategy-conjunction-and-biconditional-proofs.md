---
uid: MK-K7GCBY
kind: technique
subtype: proof_strategy
slug: strategy-conjunction-and-biconditional-proofs
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:4dbb9b920b57"
translators:
  - "process:ai-translator/2.0"
title_fa: استراتژی برهان عطف و دوشرطی
title_en: Conjunction and Biconditional Proof Strategies
aliases:
  - اثبات عطف و دوشرطی
  - اثبات برابری مجموعه‌ها
slogan_fa: تفکیک هدف عطفی و اثبات دوشرطی در دو جهت
slogan_en: Splitting conjunctions and proving biconditionals in both directions
msc_primary: '03B05'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: apply
bloom_knowledge: procedural
dok: 2
sources:
  - velleman-3e#Sec3.4:p130-139
authors:
  - human:arsalan-dalvand
created: '2026-12-03T20:37:01Z'
updated: '2026-12-03T20:37:01Z'
rel_requires:
  - biconditional-connective
  - subset-and-set-equality
  - strategy-proving-universal-goals
tags:
  - استراتژی‌های_برهان
  - عطف
  - دوشرطی
  - برابری_مجموعه‌ها
---

:::abstract[ایدهٔ محوری و زمان کاربرد]
**عطف (ترکیب عطفی)** (conjunction) و **دوشرطی** (biconditional) به‌سادگی به زیرمسئله‌های مستقل تجزیه می‌شوند (ولمن، بخش ۳.۴، صص ۱۳۰–۱۳۹). هدف یا مفروض به صورت $P \land Q$ به دو بخش جداگانهٔ $P$ و $Q$ شکسته می‌شود، در حالی که دوشرطی $P \leftrightarrow Q$ به دو جهت شرطی $P \to Q$ و $Q \to P$ تفکیک می‌گردد — یا هنگامی که هر گام برگشت‌پذیر باشد، در یک زنجیرهٔ هم‌ارزی یکپارچه خلاصه می‌شود.
:::

---

## ۱. دستورالعمل‌های عطف، دوشرطی و برابری مجموعه‌ها

### عطف‌ها ($P \land Q$، ولمن، بخش ۳.۴، صص ۱۳۰–۱۳۱)

* **برای اثبات هدف $P \land Q$:** گزاره‌های $P$ و $Q$ را به‌صورت جداگانه و به عنوان دو هدف اثبات کنید.
* **برای استفاده از مفروض $P \land Q$:** آن را به صورت دو مفروض جداگانهٔ $P$ و $Q$ در نظر بگیرید.

### دوشرطی‌ها ($P \leftrightarrow Q$، ولمن، بخش ۳.۴، صص ۱۳۲ و ۱۳۶)

چون $P \leftrightarrow Q \equiv (P \to Q) \land (Q \to P)$ است ([[biconditional-connective|رابط دوشرطی]]):

* **برای اثبات هدف $P \leftrightarrow Q$:** جهت‌های $(\to)$ یعنی $P \to Q$ و $(\leftarrow)$ یعنی $Q \to P$ را جداگانه ثابت کنید. اگر گام‌های $Q \to P$ دقیقاً معکوس گام‌های $P \to Q$ باشد، می‌توانید به جای آن یک زنجیرهٔ توجیه‌شده از هم‌ارزی‌ها به صورت $P \iff R \iff Q$ بنویسید.
* **برای استفاده از مفروض $P \leftrightarrow Q$:** آن را به صورت دو مفروض جداگانهٔ $P \to Q$ و $Q \to P$ به کار ببرید.

### دو استراتژی استاندارد برای برابری مجموعه‌ها ($A = B$، ولمن، بخش ۳.۴، صص ۱۳۶–۱۳۷)

بنا بر [[subset-and-set-equality|زیرمجموعه و برابری مجموعه‌ها]]، تساوی $A = B$ را می‌توان به یکی از دو روش کانونی زیر اثبات کرد:

1. **دوشرطی عضویت:** فرض کنید $x$ دلخواه باشد و $x \in A \leftrightarrow x \in B$ را (اغلب با زنجیره‌ای برگشت‌پذیر از گام‌های «اگر و تنها اگر») ثابت کنید.
2. **شمول دوطرفه:** عطف $(A \subseteq B) \land (B \subseteq A)$ را با اثبات جداگانهٔ $A \subseteq B$ و $B \subseteq A$ ثابت کنید.

---

## ۲. مثال‌های حل‌شده از ولمن

### مثال ۳.۴.۱ — تفکیک هدف عطفی (ولمن، بخش ۳.۴، صص ۱۳۱–۱۳۲)

**قضیه.** فرض کنید $A \subseteq B$ و مجموعه‌های $A$ و $C$ مجزا باشند. آنگاه $A \subseteq B \setminus C$.

**چرک‌نویس استراتژی.** فرض کنید $x \in A$ دلخواه باشد؛ هدف $x \in B \setminus C$ به معنای $x \in B \land x \notin C$ است که به دو هدف جداگانه تفکیک می‌شود. بازبیان $A \cap C = \emptyset$ به کمک [[quantifier-negation-laws|قوانین نقیض سور]]، [[de-morgans-and-algebraic-logic-laws|قوانین دمورگان و جبر منطق]] و [[conditional-laws|قوانین شرطی]] گزارهٔ $\forall y\,(y \in A \to y \notin C)$ را می‌دهد:

::::split
:::pane[مفروض‌ها]
* $A \subseteq B$
* $A \cap C = \emptyset$
* $x \in A$
:::

:::pane[هدف‌ها]
* $x \in B$
* $x \notin C$
:::
::::

**برهان.** فرض کنید $x \in A$. چون $A \subseteq B$، نتیجه می‌شود $x \in B$؛ و چون $A$ و $C$ مجزا هستند، ناگزیر $x \notin C$. بنابراین $x \in B \setminus C$. از آنجا که $x$ عضو دلخواهی از $A$ بود، نتیجه می‌گیریم $A \subseteq B \setminus C$. $\blacksquare$

### تعریف ۳.۴.۲ و مثال ۳.۴.۳ — دوشرطی دوجهته (ولمن، بخش ۳.۴، صص ۱۳۲–۱۳۴)

عدد صحیح $x$ **زوج** است هرگاه $\exists k \in \mathbb{Z}\,(x = 2k)$ و **فرد** است هرگاه $\exists k \in \mathbb{Z}\,(x = 2k + 1)$. هر عدد صحیح یا زوج است یا فرد، اما نه هر دو.

**قضیه.** فرض کنید $x$ عددی صحیح باشد. آنگاه $x$ زوج است اگر و تنها اگر $x^2$ زوج باشد.

**برهان.** $(\to)$ فرض کنید $x$ زوج باشد. پس برای عدد صحیحی مانند $k$ داریم $x = 2k$. بنابراین $x^2 = 4k^2 = 2(2k^2)$، و چون $2k^2$ عددی صحیح است، $x^2$ زوج است. پس اگر $x$ زوج باشد، آنگاه $x^2$ زوج است.

$(\leftarrow)$ عکس نقیض را ثابت می‌کنیم ([[strategy-proof-by-contrapositive|استراتژی برهان به عکس نقیض]]). فرض کنید $x$ فرد باشد. آنگاه $x = 2k + 1$ برای عدد صحیحی مانند $k$. بنابراین $x^2 = (2k + 1)^2 = 4k^2 + 4k + 1 = 2(2k^2 + 2k) + 1$، و چون $2k^2 + 2k$ عددی صحیح است، $x^2$ فرد است. پس اگر $x^2$ زوج باشد، آنگاه $x$ زوج است. $\blacksquare$

### مثال ۳.۴.۵ — برابری مجموعه‌ها با زنجیرهٔ هم‌ارزی (ولمن، بخش ۳.۴، صص ۱۳۶–۱۳۷)

**قضیه.** فرض کنید $A$، $B$ و $C$ مجموعه‌اند. آنگاه $A \cap (B \setminus C) = (A \cap B) \setminus C$.

**برهان.** فرض کنید $x$ دلخواه باشد. آنگاه:

$$
\begin{aligned}
x \in A \cap (B \setminus C) &\iff x \in A \land x \in B \setminus C \\
                             &\iff x \in A \land x \in B \land x \notin C \\
                             &\iff x \in (A \cap B) \land x \notin C \\
                             &\iff x \in (A \cap B) \setminus C.
\end{aligned}
$$

بنابراین $\forall x\,(x \in A \cap (B \setminus C) \leftrightarrow x \in (A \cap B) \setminus C)$، پس $A \cap (B \setminus C) = (A \cap B) \setminus C$. $\blacksquare$

### قضیهٔ ۳.۴.۷ — ترکیب دوشرطی و عطف (ولمن، بخش ۳.۴، ص ۱۳۹)

**قضیهٔ ۳.۴.۷.** برای هر عدد صحیح $n$، داریم $6 \mid n$ اگر و تنها اگر $2 \mid n$ و $3 \mid n$.

**برهان.** فرض کنید $n$ عددی صحیح و دلخواه باشد. $(\to)$ فرض کنید $6 \mid n$. پس می‌توانیم عدد صحیحی مانند $k$ انتخاب کنیم که $6k = n$. بنابراین $n = 6k = 2(3k)$ پس $2 \mid n$، و به همین ترتیب $n = 6k = 3(2k)$ پس $3 \mid n$.

$(\leftarrow)$ فرض کنید $2 \mid n$ و $3 \mid n$. پس می‌توانیم اعداد صحیحی مانند $j$ و $k$ انتخاب کنیم به طوری که $n = 2j$ و $n = 3k$. بنابراین $6(j - k) = 6j - 6k = 3(2j) - 2(3k) = 3n - 2n = n$، پس $6 \mid n$. $\blacksquare$

---

## ۳. مرزهای کاربرد و دام‌های رایج

:::warning[هرگز دوشرطی یا تساوی مورد اثبات را از پیش فرض نکنید]
* **ترتیب توجیه اهمیت دارد (ولمن، بخش ۳.۴، ص ۱۳۸):** برای اثبات $P \leftrightarrow Q$ (یا یک اتحاد جبری مانند $(a+b)^2 - 4(a-b)^2 = (3b-a)(3a-b)$ در مثال ۳.۴.۶)، هرگز با ادعای $P \leftrightarrow Q$ و ساده‌سازی دو طرف تا همسان شدن آن‌ها آغاز نکنید. به جای آن، از $P$ شروع کنید و هم‌ارزی‌های توجیه‌شده را به جلو تا $Q$ زنجیر کنید.
* **برگشت‌پذیری را بررسی کنید:** تنها هنگامی از یک زنجیرهٔ واحد «اگر و تنها اگر» استفاده کنید که هر گام در هر دو جهت برقرار باشد. هرگاه دو جهت نیازمند فنون متفاوتی باشند (مانند مثال ۳.۴.۳)، جهت‌های $(\to)$ و $(\leftarrow)$ را جداگانه اثبات کنید.
:::
