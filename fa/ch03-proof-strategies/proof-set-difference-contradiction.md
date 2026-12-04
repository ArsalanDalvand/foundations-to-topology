---
uid: MK-QTS7EG
kind: proof
subtype: rigorous
slug: proof-set-difference-contradiction
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:23c4b43fa6d9"
translators:
  - "process:ai-translator/2.0"
title_fa: برهان قضیهٔ تفاضل مجموعه‌ها با برهان خلف
title_en: Proof of Set Difference Contradiction Theorem
aliases:
  - برهان قضیه تفاضل مجموعه‌ها با خلف
slogan_fa: اثبات با فرض خلف و رسیدن به تناقض در عضویت مجموعه‌ای
slogan_en: Rigorous contradiction proof for set difference membership
msc_primary: '03E02'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: apply
bloom_knowledge: procedural
dok: 2
verification_tier: L0_schema
proof_methods:
  - contradiction
is_constructive: false
sources:
  - velleman-3e#Sec3.2:p106-107
authors:
  - human:arsalan-dalvand
created: '2026-12-03T20:37:01Z'
updated: '2026-12-03T20:37:01Z'
rel_proves:
  - theorem-set-difference-contradiction
rel_depends_proof:
  - set-intersection-union-and-difference
  - subset-and-set-equality
rel_uses_technique:
  - strategy-reexpressing-negations-and-contradiction
tags:
  - استراتژی‌های_برهان
  - برهان_خلف
  - تفاضل_مجموعه‌ها
---

:::abstract[نقشهٔ برهان و ایدهٔ کلیدی]
* **استراتژی اصلی:** چیدمان شرطی همراه با **برهان خلف** (proof by contradiction)؛ نک. [[strategy-reexpressing-negations-and-contradiction|استراتژی بازبیان نقیض و برهان خلف]] (ولمن، بخش ۳.۲، مثال ۳.۲.۳، صص ۱۰۶–۱۰۷).
* **مسیر سه‌خطی:** فرض $x \in A \setminus C$ برای به دست آوردن $x \in A$ و $x \notin C$ $\to$ فرض خلف $x \notin B$ تا $x \in A \setminus B$ حاصل شود $\to$ استفاده از $A \setminus B \subseteq C$ برای استنتاج $x \in C$، که با $x \notin C$ در تناقض است.
* **چرا این ایده کار می‌کند؟** هدف اتمی $x \in B$ هیچ رابط منطقی بیرونی ندارد؛ بنابراین فرض $x \notin B$ جزء مفقود برای ساخت $x \in A \setminus B$ را فراهم می‌کند و مفروض زیرمجموعه را به کار می‌اندازد.
:::

---

## ۱. چرک‌نویس مفروض‌ها و هدف

گشودن هدف شرطی $x \in A \setminus C \to x \in B$ گزارهٔ $x \in A \setminus C$ را به مفروض‌ها می‌افزاید. فرض خلف $x \notin B$، بسط $x \in A \setminus C$ به کمک [[set-intersection-union-and-difference|تفاضل مجموعه‌ها]]، و هدف گرفتن مفروض منفی $x \notin C$ مسئله را چنین دگرگون می‌کند (ولمن، بخش ۳.۲، صص ۱۰۶–۱۰۷):

::::split
:::pane[مفروض‌ها]
* $A$، $B$ و $C$ مجموعه‌اند (`#H1`)
* $A \setminus B \subseteq C$ (`#H2`)
* $x \in A$ (از $x \in A \setminus C$)
* $x \notin C$ (از $x \in A \setminus C$)
* $x \notin B$ (فرض خلف)
:::

:::pane[هدف]
* **هدف اولیه:** $x \in A \setminus C \to x \in B$
* **پس از استراتژی شرطی:** $x \in B$
* **پس از استراتژی خلف:** تناقض
* **هدف نشانه گرفته شده (در برابر $x \notin C$):** $x \in C$
:::
::::

توجه کنید چرا $x \notin C$ را به جای $x \notin B$ هدف می‌گیریم: هدف گرفتن $x \notin B$ صرفاً هدف را به $x \in B$ بازمی‌گرداند و ما را به نقطهٔ آغاز می‌برد.

---

## ۲. برهان صوری تعاملی

:::::proof[برهان صوری کامل]

::::step[گام ۱ — فرض مقدم و گشودن تفاضل مجموعه‌ها]{uses="H1" cites="set-intersection-union-and-difference"}
فرض کنید $x \in A \setminus C$. بنا بر تعریف [[set-intersection-union-and-difference|تفاضل مجموعه‌ها]]، این بدان معناست که:

$$
x \in A \land x \notin C.
$$

:::warrant[چرا می‌توانیم مقدم را فرض کنیم و آن را بشکنیم؟]
برای اثبات هدف شرطی $P \to Q$، گزارهٔ $P$ را فرض می‌کنیم و $Q$ را نتیجه می‌گیریم ([[givens-goal-proof-framework|چارچوب مفروض‌ها و هدف]]). از آنجا که $A$ و $C$ مجموعه‌اند (`#H1`)، عضویت در $A \setminus C$ به صورت $x \in A \land x \notin C$ تعریف می‌شود.
:::
::::

::::step[گام ۲ — فرض نقیض تالی و تشکیل عضویت در تفاضل]{uses="H1" cites="set-intersection-union-and-difference"}
به برهان خلف فرض می‌کنیم $x \notin B$. از آنجا که از گام ۱ می‌دانیم $x \in A$ و اکنون $x \notin B$ نیز داریم، بنا بر تعریف تفاضل مجموعه‌ها نتیجه می‌شود:

$$
x \in A \setminus B.
$$

:::warrant[چرا ترکیب دو مفروض عضویت در تفاضل را می‌دهد؟]
بنا بر [[set-intersection-union-and-difference|تعریف تفاضل مجموعه‌ها]]، شیء $x$ دقیقاً هنگامی به $A \setminus B$ تعلق دارد که $x \in A$ و $x \notin B$ باشد. اکنون هر دو شرط در فهرست مفروض‌های ما وجود دارند.
:::
::::

::::step[گام ۳ — اعمال شمول زیرمجموعه برای استنتاج عضویت در C]{uses="H2" cites="subset-and-set-equality"}
از آنجا که $x \in A \setminus B$ و $A \setminus B \subseteq C$ (`#H2`) است، بنا بر تعریف [[subset-and-set-equality|زیرمجموعه]] نتیجه می‌شود:

$$
x \in C.
$$

:::warrant[فرض زیرمجموعه چگونه بر x اعمال می‌شود؟]
بنا بر [[subset-and-set-equality|تعریف زیرمجموعه]]، رابطهٔ $A \setminus B \subseteq C$ به معنای $\forall y\,(y \in A \setminus B \to y \in C)$ است. مصداق‌گیری با $y = x$ و اعمال قیاس استثنایی بر $x \in A \setminus B$ نتیجهٔ $x \in C$ را می‌دهد.
:::
::::

::::step[گام ۴ — رسیدن به تناقض و نتیجه‌گیری گزارهٔ شرطی]{uses="H1,H2" proves="G"}
نتیجهٔ $x \in C$ با گزارهٔ $x \notin C$ از گام ۱ در تناقض است. بنابراین فرض خلف $x \notin B$ باید نادرست باشد و در نتیجه $x \in B$. پس اگر $x \in A \setminus C$، آنگاه $x \in B$. $\blacksquare$

:::warrant[چرا تناقض فرض درونی را رد می‌کند نه مفروض‌های پیشین را؟]
فرض $x \notin B$ درون دامنهٔ `#H1`، `#H2` و $x \in A \setminus C$ قرار گرفته است. تحت آن مفروض‌های پایدار، استنتاج تناقض ثابت می‌کند که $x \notin B$ نمی‌تواند برقرار باشد و همین $x \in B$ را اثبات می‌کند (ولمن، بخش ۳.۲، صص ۱۰۴ و ۱۰۷).
:::
::::

::::step[گام انحرافی — نتیجه‌گیری مستقیم عضویت در B بدون استفاده از شمول زیرمجموعه]{distractor reason="بدون فرض H2، دانستن عضویت x در A و عدم عضویت آن در C هیچ الزامی برای عضویت x در B ایجاد نمی‌کند؛ مثلاً وقتی A تک‌عضوی 1 و B و C تهی باشند و x = 1."}
چون $x \in A$ و $x \notin C$، بی‌درنگ نتیجه می‌شود که $x \in B$.
::::

:::::

---

* **ماهیت برهان:** غیرسازنده (`is_constructive: false`)؛ عضویت $x \in B$ به‌صورت غیرمستقیم و با استنتاج تناقض از $x \notin B$ اثبات می‌شود.
