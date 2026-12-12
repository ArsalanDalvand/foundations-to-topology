---
uid: MK-6KD1MA
kind: problem
subtype: university_proof
slug: rudin-ch2-ex-07
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:67794ea65a97"
translators:
  - "process:ai-translator/2.0"
title_fa: 'تمرین ۲.۷ رودین — بستار اجتماع متناهی و اجتماع شمارای مجموعه‌ها'
title_en: 'Rudin Exercise 2.7 — Closures of Finite and Countable Unions'
aliases:
  - تمرین ۷ فصل ۲ رودین
slogan_fa: 'بستار با اجتماع متناهی جابه‌جا می‌شود، اما برای اجتماع شمارا تنها شمول ⊇ برقرار است و می‌تواند اکید باشد'
slogan_en: 'Closure commutes with finite unions, whereas for infinite unions only closure(U A_i) ⊇ U closure(A_i) holds and inclusion can be proper.'
msc_primary: '54E35'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: analyze
bloom_knowledge: procedural
dok: 3
answer_type: proof
sources:
  - 'rudin-pma-3e#Ch2.Ex7:p43'
authors:
  - 'human:arsalan-dalvand'
created: '2026-12-04T15:15:00Z'
updated: '2026-12-04T15:15:00Z'
rel_requires:
  - closure-of-a-set-and-supremum-membership
  - open-closed-duality-and-arbitrary-unions
  - archimedean-property-and-density-of-q
  - countable-union-and-countability-of-q
rel_applies_theorem:
  - closure-of-a-set-and-supremum-membership
  - open-closed-duality-and-arbitrary-unions
rel_uses_technique:
  - strategy-proving-universal-goals
tags:
  - بستار
  - اجتماع_متناهی
  - اجتماع_نامتناهی
  - مثال_نقض
  - رودین
---

:::question[تمرین ۲.۷ — بستار اجتماع متناهی و اجتماع شمارای مجموعه‌ها]{#problem}
فرض کنید :hyp[$A_1, A_2, A_3, \dots$ زیرمجموعه‌هایی از یک فضای متری $X$ باشند]{#H1}.
* **(الف)** اگر $B_n = \bigcup_{i=1}^n A_i$ باشد، ثابت کنید :goal[$\overline{B_n} = \bigcup_{i=1}^n \overline{A_i}$، برای $n = 1, 2, 3, \dots$]{#G1}.
* **(ب)** اگر $B = \bigcup_{i=1}^\infty A_i$ باشد، ثابت کنید :goal[$\overline{B} \supseteq \bigcup_{i=1}^\infty \overline{A_i}$]{#G2}. با یک مثال نشان دهید که :goal[این شمول می‌تواند اکید باشد]{#G3}.
:::

:::hint[راهنمایی ۱: صورت‌بندی و چیدمان]{#tier-1 tier=1 foldable}
قضیهٔ ۲.۲۷ رودین ([[closure-of-a-set-and-supremum-membership|بستار مجموعه و عضویت سوپریمم در بستار]]) را به کار ببرید: $\overline{E}$ بسته است و در *هر* مجموعهٔ بستهٔ دربرگیرندهٔ $E$ مشمول است. نخست نتیجه بگیرید بستار ترتیب‌نگهدار است: $A \subseteq C \implies \overline{A} \subseteq \overline{C}$.
:::

:::hint[راهنمایی ۲: ایدهٔ کلیدی و ابزارها]{#tier-2 tier=2 foldable}
چرا بخش (الف) برابری می‌دهد ولی بخش (ب) تنها شمول را؟ زیرا اجتماع *متناهی* مجموعه‌های بسته $\bigcup_{i=1}^n \overline{A_i}$ بنا بر قضیهٔ ۲.۲۴(ت) رودین ([[open-closed-duality-and-arbitrary-unions|دوگانی باز و بسته و اجتماع‌های دلخواه]]) بسته است، حال آنکه اجتماع *نامتناهی* مجموعه‌های بسته لزوماً بسته نیست! برای مثال نقضِ برابری در (ب)، شمارش $\mathbb{Q}$ به صورت تک‌عضوی‌های $A_i = \{q_i\}$ یا بازه‌های بستهٔ تودرتوی $A_n = [1/n, 1]$ را در نظر بگیرید.
:::

:::hint[راهنمایی ۳: اسکلت برهان]{#tier-3 tier=3 foldable}
1. لم یکنوایی را ثابت کنید: $A \subseteq C \implies \overline{A} \subseteq \overline{C}$.
2. برای (الف)، از $A_i \subseteq B_n$ نتیجه بگیرید $\bigcup_{i=1}^n \overline{A_i} \subseteq \overline{B_n}$؛ برای شمول معکوس، توجه کنید $F = \bigcup_{i=1}^n \overline{A_i}$ بسته است (قضیهٔ ۲.۲۴(ت)) و $B_n$ را در بر دارد، پس $\overline{B_n} \subseteq F$ (قضیهٔ ۲.۲۷(پ)).
3. برای (ب)، شمول $A_i \subseteq B$ برای هر $i \ge 1$ نتیجه می‌دهد $\overline{A_i} \subseteq \overline{B}$، پس $\bigcup_{i=1}^\infty \overline{A_i} \subseteq \overline{B}$.
4. مثال‌های صریح شمول اکید را ارائه دهید: $A_i = \{q_i\}$ (شمارش $\mathbb{Q}$ در $\mathbb{R}$) و $A_n = [1/n, 1]$ در $\mathbb{R}$.
:::

:::::solution[راه‌حل کامل و استوار]{#solution foldable}

:::tip[جرقهٔ کلیدی]
بستار با اجتماع متناهی جابه‌جا می‌شود، زیرا اجتماع متناهی مجموعه‌های بسته یعنی $\bigcup_{i=1}^n \overline{A_i}$ همچنان بسته می‌ماند. اما در اجتماع شمارا، $\bigcup_{i=1}^\infty \overline{A_i}$ ممکن است بسته نباشد و نقاط حدی تازه‌ای در $\overline{B}$ پدید آید.
:::

::::proof[قوانین بستار برای اجتماع متناهی در برابر اجتماع نامتناهی و مثال‌های شمول اکید]

:::step[گام ۱: یکنوایی بستار]{uses="H1" cites="closure-of-a-set-and-supremum-membership"}
نخست یک ویژگی پایه را ثبت می‌کنیم: اگر $A \subseteq C \subseteq X$ باشد، آنگاه $\overline{A} \subseteq \overline{C}$. به‌راستی، بنا بر قضیهٔ ۲.۲۷(الف) رودین ([[closure-of-a-set-and-supremum-membership|بستار مجموعه و عضویت سوپریمم در بستار]])، مجموعهٔ $\overline{C}$ بسته است و $A \subseteq C \subseteq \overline{C}$. بنا بر قضیهٔ ۲.۲۷(پ)، $\overline{A}$ در هر مجموعهٔ بستهٔ دربرگیرندهٔ $A$ مشمول است؛ بنابراین $\overline{A} \subseteq \overline{C}$.
:::

:::step[گام ۲: اثبات بخش (الف) برای اجتماع‌های متناهی]{uses="H1" proves="G1" cites="closure-of-a-set-and-supremum-membership,open-closed-duality-and-arbitrary-unions"}
عدد $n \in \mathbb{Z}^+$ را ثابت بگیرید و قرار دهید $B_n = \bigcup_{i=1}^n A_i$.

1. **شمول $\bigcup_{i=1}^n \overline{A_i} \subseteq \overline{B_n}$:** برای هر $i \in \{1, \dots, n\}$ داریم $A_i \subseteq B_n$. بنا بر گام ۱، $\overline{A_i} \subseteq \overline{B_n}$ برای هر $i \in \{1, \dots, n\}$ برقرار است، و بنابراین
   $$
   \bigcup_{i=1}^{n} \overline{A_i} \subseteq \overline{B_n}.
   $$
2. **شمول $\overline{B_n} \subseteq \bigcup_{i=1}^n \overline{A_i}$:** قرار دهید $F = \bigcup_{i=1}^n \overline{A_i}$. بنا بر قضیهٔ ۲.۲۷(الف) رودین، هر $\overline{A_i}$ بسته است. از آنجا که $F$ اجتماع *متناهی* مجموعه‌های بسته است، قضیهٔ ۲.۲۴(ت) رودین ([[open-closed-duality-and-arbitrary-unions|دوگانی باز و بسته و اجتماع‌های دلخواه]]) تضمین می‌کند که $F$ بسته است. افزون بر این، چون برای هر $i$ داریم $A_i \subseteq \overline{A_i}$،
   $$
   B_n = \bigcup_{i=1}^{n} A_i \subseteq \bigcup_{i=1}^{n} \overline{A_i} = F.
   $$
   بنا بر قضیهٔ ۲.۲۷(پ) رودین، داریم $\overline{B_n} \subseteq F = \bigcup_{i=1}^n \overline{A_i}$.

ترکیب دو شمول بالا برابری $\overline{B_n} = \bigcup_{i=1}^n \overline{A_i}$ را نتیجه می‌دهد و ($G1$) ثابت می‌شود.
:::

:::step[گام ۳: اثبات شمول بخش (ب) برای اجتماع‌های شمارا]{uses="H1" proves="G2" cites="closure-of-a-set-and-supremum-membership"}
فرض کنید $B = \bigcup_{i=1}^\infty A_i$ باشد. برای هر $i \in \mathbb{Z}^+$ داریم $A_i \subseteq B$. با به‌کارگیری گام ۱ نتیجه می‌شود $\overline{A_i} \subseteq \overline{B}$ برای هر $i \ge 1$. از آنجا که تک‌تک جمله‌های اجتماع در $\overline{B}$ قرار دارند، نتیجه می‌شود:
$$
\bigcup_{i=1}^{\infty} \overline{A_i} \subseteq \overline{B},
$$
که ($G2$) را ثابت می‌کند.
:::

:::step[گام ۴: مثال‌های صریح برای شمول اکید در بخش (ب)]{proves="G3" cites="countable-union-and-countability-of-q,archimedean-property-and-density-of-q,neighborhoods-open-and-infinite-limit-points"}
دو مثال مشخص در فضای $X = \mathbb{R}$ (با متریک اقلیدسی) می‌آوریم که در آن‌ها $\bigcup_{i=1}^\infty \overline{A_i} \subsetneq \overline{B}$ برقرار است:

1. **مثال ۱ (شمارش $\mathbb{Q}$):** از آنجا که $\mathbb{Q}$ شمارا است (نتیجهٔ ۲.۱۳ رودین، [[countable-union-and-countability-of-q|اجتماع شمارا و شمارا بودن گویاها]])، می‌نویسیم $\mathbb{Q} = \{q_1, q_2, q_3, \dots\}$ و برای $i \ge 1$ قرار می‌دهیم $A_i = \{q_i\}$. هر تک‌عضوی $\{q_i\}$ متناهی است و نقطهٔ حدی ندارد (قضیهٔ ۲.۲۰ رودین، [[neighborhoods-open-and-infinite-limit-points|همسایگی‌های باز و نامتناهی بودن نقاط حدی]])، پس $\overline{A_i} = \{q_i\}$ و
   $$
   \bigcup_{i=1}^{\infty} \overline{A_i} = \bigcup_{i=1}^{\infty} \{q_i\} = \mathbb{Q}.
   $$

   از سوی دیگر، $B = \bigcup_{i=1}^\infty A_i = \mathbb{Q}$ است. چون $\mathbb{Q}$ در $\mathbb{R}$ چگال است ([[archimedean-property-and-density-of-q|خاصیت ارشمیدسی و چگالی گویاها]])، داریم $\overline{B} = \overline{\mathbb{Q}} = \mathbb{R}$. بنابراین
   $$
   \bigcup_{i=1}^{\infty} \overline{A_i} = \mathbb{Q} \subsetneq \mathbb{R} = \overline{B}.
   $$

2. **مثال ۲ (بازه‌های بستهٔ تودرتو):** برای هر $n \in \mathbb{Z}^+$ تعریف می‌کنیم $A_n = [1/n, 1] \subseteq \mathbb{R}$. هر بازهٔ بستهٔ $[a, b]$ در $\mathbb{R}$ بسته است، پس $\overline{A_n} = [1/n, 1]$. برای هر $x \in (0, 1]$، خاصیت ارشمیدسی عددی چون $n \in \mathbb{Z}^+$ با $1/n < x$ به دست می‌دهد که برای آن $x \in [1/n, 1]$؛ حال آنکه $0 \notin [1/n, 1]$ برای هر $n \ge 1$. پس
   $$
   B = \bigcup_{n=1}^{\infty} A_n = \bigcup_{n=1}^{\infty} \overline{A_n} = (0, 1].
   $$
   چون $0$ نقطهٔ حدی $(0, 1]$ و $[0, 1]$ بسته است، داریم $\overline{B} = [0, 1]$. در نتیجه
   $$
   \bigcup_{n=1}^{\infty} \overline{A_n} = (0, 1] \subsetneq [0, 1] = \overline{B}.
   $$

هر یک از این دو مثال ($G3$) را ثابت می‌کند. $\blacksquare$
:::

::::

:::::

:::pitfall[خطاهای رایج و حالت‌های مرزی]
1. **به‌کارگیری قضیهٔ ۲.۲۴(ت) برای اجتماع‌های نامتناهی:** قضیهٔ ۲.۲۴(ت) رودین بسته بودن را تنها برای اجتماع‌های *متناهی* مجموعه‌های بسته تضمین می‌کند. در بخش (ب)، اجتماع $\bigcup_{i=1}^\infty \overline{A_i}$ لزوماً بسته نیست و دقیقاً همین مانع سبب می‌شود شمول $\overline{B} \subseteq \bigcup_{i=1}^\infty \overline{A_i}$ برقرار نباشد.
2. **اشتباه گرفتن نماد $\supset$ در رودین با شمول اکید $\supsetneq$:** در کتاب رودین، $P \supset Q$ به معنای شمول عام ($P \supseteq Q$، با امکان تساوی $P = Q$) است. به همین سبب در بخش (ب) هم اثبات $\overline{B} \supseteq \bigcup_{i=1}^\infty \overline{A_i}$ و هم ارائهٔ مثالی برای *اکید بودن* شمول ($\supsetneq$) خواسته شده است.
3. **انتخاب $A_i$هایی که در بخش (ب) برابری می‌دهند:** اگر $A_i = [0, 1 - 1/i]$ بگیرید، رابطهٔ $\bigcup_{i=1}^\infty \overline{A_i} = [0, 1) \subsetneq [0, 1] = \overline{B}$ مثال درستی است. اما اگر $A_i = [i, i + 1]$ بگیرید، داریم $\bigcup_{i=1}^\infty \overline{A_i} = [1, \infty) = \overline{B}$ که به سبب متناهی موضعی بودن خانواده، شمول اکید نمی‌دهد.
:::

:::remark[نگرش کلان و پیوندها]
این تمرین عدم تقارن توپولوژیک میان **درون** و **بستار** را از راه دوگانی دمورگان ([[open-closed-duality-and-arbitrary-unions|دوگانی باز و بسته و اجتماع‌های دلخواه]]) آشکار می‌کند. بستار با اجتماع متناهی جابه‌جا می‌شود ($\overline{\bigcup_{i=1}^n A_i} = \bigcup_{i=1}^n \overline{A_i}$) اما با اجتماع نامتناهی جابه‌جا نمی‌شود، حال آنکه درون با اشتراک متناهی جابه‌جا می‌شود ($(\bigcap_{i=1}^n A_i)^\circ = \bigcap_{i=1}^n A_i^\circ$) اما با اشتراک نامتناهی نه.

در توپولوژی عمومی، ویژگی $\overline{A \cup B} = \overline{A} \cup \overline{B}$ (همراه با $\overline{\emptyset} = \emptyset$، $A \subseteq \overline{A}$ و $\overline{\overline{A}} = \overline{A}$) **اصول موضوع بستار کوراتوفسکی** را می‌سازد که توپولوژی را بی‌نیاز از نام بردنِ مجموعه‌های باز مشخص می‌کند.
:::
