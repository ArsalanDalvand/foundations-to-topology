---
uid: MK-YRMKK4
kind: problem
subtype: university_proof
slug: rudin-ch2-ex-08
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:565967b90701"
translators:
  - "process:ai-translator/2.0"
title_fa: تمرین ۲.۸ رودین — نقاط حدی مجموعه‌های باز و بسته در R^2
title_en: "Rudin Ex. 2.8 — Limit Points of Open and Closed Sets in R^2"
slogan_fa: هر نقطهٔ هر مجموعهٔ باز در R^2 نقطهٔ حدی آن است، اما مجموعه‌های بسته در R^2 می‌توانند نقاط تنها داشته باشند
slogan_en: Every point of an open set in R^2 is a limit point of the set, whereas closed sets in R^2 can possess isolated points.
msc_primary: '54E35'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: evaluate
bloom_knowledge: conceptual
dok: 3
sources:
  - rudin-pma-3e#Ch2.Ex8:p43
authors:
  - human:arsalan-dalvand
created: '2026-12-04T15:15:00Z'
updated: '2026-12-04T15:15:00Z'
rel_requires:
  - neighborhoods-limit-points-and-open-closed-sets
  - euclidean-space-inner-product-and-norm
rel_uses_technique:
  - strategy-proving-universal-goals
  - strategy-proving-existential-goals
tags:
  - مجموعه_باز
  - مجموعه_بسته
  - نقطه_حدی
  - نقطه_تنها
  - صفحه_اقلیدسی
  - رودین
---

:::question[تمرین ۲.۸ — نقاط حدی مجموعه‌های باز و بسته در R^2]{#problem}
آیا هر نقطه از هر :hyp[مجموعهٔ باز $E \subseteq \mathbb{R}^2$]{#H1} یک نقطهٔ حدی $E$ است؟ همین پرسش را برای :hyp[مجموعه‌های بسته در $\mathbb{R}^2$]{#H2} پاسخ دهید.
:::

:::hint[راهنمایی ۱: صورت‌بندی و چیدمان]{#tier-1 tier=1 foldable}
تعاریف ۲.۱۸(ب)، ۲.۱۸(ث) و ۲.۱۸(ج) را در [[neighborhoods-limit-points-and-open-closed-sets|همسایگی، نقطهٔ حدی و مجموعه‌های باز و بسته]] باز کنید. برای یک مجموعهٔ باز $E \subseteq \mathbb{R}^2$ و $\mathbf{x} \in E$، یک شعاع $r > 0$ با شرط $N_r(\mathbf{x}) \subseteq E$ به شما *داده شده* است و باید نشان دهید *هر* شعاع $\delta > 0$ نقطه‌ای $\mathbf{y} \in N_\delta(\mathbf{x}) \cap E$ با $\mathbf{y} \neq \mathbf{x}$ به‌دست می‌دهد.
:::

:::hint[راهنمایی ۲: ایدهٔ کلیدی و ابزارها]{#tier-2 tier=2 foldable}
برای پرسش مربوط به مجموعهٔ باز، $s = \frac{1}{2}\min(r, \delta)$ را برگزینید و $\mathbf{x}$ را به صورت افقی به $\mathbf{y} = \mathbf{x} + (s, 0)$ جابه‌جا کنید. برای پرسش مربوط به مجموعهٔ بسته، تعریف ۲.۱۸(پ) و (ح) را به یاد آورید: یک مجموعهٔ بسته دقیقاً هنگامی از داشتن هر عضو به‌عنوان نقطهٔ حدی بازمی‌ماند که دارای نقطهٔ تنها (منفرد) باشد (یعنی کامل نباشد).
:::

:::hint[راهنمایی ۳: اسکلت برهان]{#tier-3 tier=3 foldable}
1. **مجموعه‌های باز (بله):** نقطهٔ دلخواه $\mathbf{x} \in E$ را ثابت بگیرید. شعاع $r > 0$ را چنان بیابید که $N_r(\mathbf{x}) \subseteq E$. برای هر $\delta > 0$ دلخواه، قرار دهید $s = \frac{1}{2}\min(r, \delta) > 0$ و $\mathbf{y} = \mathbf{x} + (s, 0)$؛ نشان دهید $|\mathbf{y} - \mathbf{x}| = s$، پس $\mathbf{y} \neq \mathbf{x}$، $\mathbf{y} \in N_r(\mathbf{x}) \subseteq E$ و $\mathbf{y} \in N_\delta(\mathbf{x})$.
2. **مجموعه‌های بسته (خیر):** یک مجموعهٔ بستهٔ $E \subseteq \mathbb{R}^2$ دارای نقطهٔ تنها بسازید — مانند $E = \{(0, 0)\}$ یا $E = \overline{B_1(\mathbf{0})} \cup \{(5, 0)\}$. مستقیماً از تعریف ۲.۱۸(ب) و (ت) ثابت کنید که $E$ بسته است ولی نقطه‌ای دارد که نقطهٔ حدی $E$ نیست.
:::

::::::solution[راه‌حل کامل و استوار]{#solution foldable}

:::tip[جرقهٔ کلیدی]
هر نقطهٔ $\mathbf{x}$ از یک مجموعهٔ باز در $\mathbb{R}^2$ درون یک قرص باز $N_r(\mathbf{x})$ جای دارد، پس نقاط دلخواه نزدیک به آن مانند $\mathbf{x} + (s, 0)$ درون مجموعه قرار می‌گیرند. در مقابل، مجموعهٔ بسته‌ای مانند $\{(0, 0)\}$ می‌تواند نقطهٔ تنها داشته باشد.
:::

:::::proof[تحلیل مجموعه‌های باز و مجموعه‌های بسته در R^2]

::::step[گام ۱: هر نقطهٔ یک مجموعهٔ باز در R^2 نقطهٔ حدی آن است]{uses="H1" cites="neighborhoods-limit-points-and-open-closed-sets,euclidean-space-inner-product-and-norm,strategy-proving-universal-goals"}
**پاسخ برای مجموعه‌های باز:** **بله**، هر نقطه از هر مجموعهٔ باز $E \subseteq \mathbb{R}^2$ یک نقطهٔ حدی $E$ است.

اگر $E = \varnothing$ باشد، گزارهٔ سوری «هر نقطهٔ $E$ یک نقطهٔ حدی $E$ است» به صورت تهی درست است زیرا $E$ هیچ نقطه‌ای ندارد. پس فرض کنید $E \neq \varnothing$ و $\mathbf{x} = (x_1, x_2) \in E$ دلخواه باشد.

چون $E$ در $\mathbb{R}^2$ باز است (تعریف ۲.۱۸(ج) در [[neighborhoods-limit-points-and-open-closed-sets|همسایگی، نقطهٔ حدی و مجموعه‌های باز و بسته]])، $\mathbf{x}$ نقطهٔ درونی $E$ است؛ بنابراین شعاع $r > 0$ وجود دارد به‌طوری که
$$
N_r(\mathbf{x}) = \{\, \mathbf{z} \in \mathbb{R}^2 \mid |\mathbf{z} - \mathbf{x}| < r \,\} \subseteq E.
$$

برای اثبات این‌که $\mathbf{x}$ نقطهٔ حدی $E$ است، شعاع دلخواه $\delta > 0$ را در نظر بگیرید و همسایگی $N_\delta(\mathbf{x})$ را بررسی کنید. قرار دهید:
$$
s = \frac{1}{2}\min(r, \delta) > 0, \qquad \mathbf{y} = \mathbf{x} + (s, 0) = (x_1 + s, x_2) \in \mathbb{R}^2.
$$
بنا بر تعریف نُرم اقلیدسی در $\mathbb{R}^2$ ([[euclidean-space-inner-product-and-norm|فضای اقلیدسی، ضرب داخلی و نُرم]]):
$$
|\mathbf{y} - \mathbf{x}| = |(s, 0)| = \sqrt{s^2 + 0^2} = s.
$$
از آنجا که $0 < s < \min(r, \delta)$ است، سه نتیجه به‌دست می‌آید:
1. $|\mathbf{y} - \mathbf{x}| = s > 0$، پس $\mathbf{y} \neq \mathbf{x}$.
2. $|\mathbf{y} - \mathbf{x}| = s < r$، پس $\mathbf{y} \in N_r(\mathbf{x}) \subseteq E$.
3. $|\mathbf{y} - \mathbf{x}| = s < \delta$، پس $\mathbf{y} \in N_\delta(\mathbf{x})$.

بنابراین هر همسایگی $N_\delta(\mathbf{x})$ شامل نقطه‌ای $\mathbf{y} \in E$ با شرط $\mathbf{y} \neq \mathbf{x}$ است. پس $\mathbf{x}$ نقطهٔ حدی $E$ است.
::::

::::step[گام ۲: مجموعه‌های بسته در R^2 لزوماً فاقد نقطهٔ تنها نیستند]{uses="H2" cites="neighborhoods-limit-points-and-open-closed-sets,open-closed-duality-and-arbitrary-unions,strategy-proving-existential-goals"}
**پاسخ برای مجموعه‌های بسته:** **خیر**، لازم نیست هر نقطهٔ یک مجموعهٔ بستهٔ $E \subseteq \mathbb{R}^2$ نقطهٔ حدی آن باشد.

مجموعهٔ تک‌عضوی زیر را در نظر بگیرید:
$$
E = \{(0, 0)\} \subseteq \mathbb{R}^2.
$$
1. **$E$ بسته است:** فرض کنید $\mathbf{p} \in \mathbb{R}^2$ دلخواه باشد.
   * اگر $\mathbf{p} = (0, 0)$ باشد، آنگاه $N_1(\mathbf{p}) \cap E = \{(0, 0)\}$ هیچ نقطه‌ای $\mathbf{q} \neq \mathbf{p}$ ندارد؛ پس $\mathbf{p}$ نقطهٔ حدی $E$ نیست.
   * اگر $\mathbf{p} \neq (0, 0)$ باشد، آنگاه $r = |\mathbf{p}| > 0$ است و برای هر $\mathbf{q} \in N_r(\mathbf{p})$ داریم $|\mathbf{q} - \mathbf{p}| < r = |\mathbf{p}|$، پس $\mathbf{q} \neq (0, 0)$. در نتیجه $N_r(\mathbf{p}) \cap E = \varnothing$ و باز هم $\mathbf{p}$ نقطهٔ حدی $E$ نیست.

   بنابراین مجموعهٔ نقاط حدی $E$ برابر $E' = \varnothing \subseteq E$ است که بنا بر تعریف ۲.۱۸(ت) یعنی $E$ بسته است.
2. **هر نقطهٔ $E$ نقطهٔ حدی آن نیست:** همان‌گونه که نشان داده شد، نقطهٔ $(0, 0) \in E$ یک نقطهٔ تنها (منفرد) از $E$ است و نقطهٔ حدی $E$ نیست. $\blacksquare$

:::warrant[مثال نقض نامتناهی با درونِ ناتهی]
می‌توان $E = \overline{B_1(\mathbf{0})} \cup \{(5, 0)\}$ را نیز برگزید که در آن $\overline{B_1(\mathbf{0})} = \{\mathbf{x} \in \mathbb{R}^2 \mid |\mathbf{x}| \le 1\}$. هر دو مجموعهٔ $\overline{B_1(\mathbf{0})}$ و $\{(5, 0)\}$ در $\mathbb{R}^2$ بسته‌اند، پس اجتماع متناهی آن‌ها $E$ بنا بر قضیهٔ ۲.۲۴(ت) ([[open-closed-duality-and-arbitrary-unions|دوگانی باز و بسته و پایداری تحت اجتماع و اشتراک]]) بسته است. با این حال، برای هر $\mathbf{x} \in \overline{B_1(\mathbf{0})}$ نامساوی مثلثی معکوس می‌دهد $|\mathbf{x} - (5, 0)| \ge 5 - |\mathbf{x}| \ge 4 > 1$، بنابراین $N_1((5, 0)) \cap E = \{(5, 0)\}$ و $(5, 0)$ نقطهٔ حدی $E$ نیست.
:::
::::

:::::

::::::

:::pitfall[خطاهای رایج و حالت‌های مرزی]
1. **وابستگی به فضای متری:** پاسخ مثبت برای مجموعه‌های باز به هندسهٔ خاص $\mathbb{R}^2$ (و در کل $\mathbb{R}^k$ برای هر $k \ge 1$) متکی است و در یک فضای متری دلخواه برقرار نیست. در یک فضای متری نامتناهی با متریک گسسته، $\{p\}$ باز است اما $p$ نقطهٔ حدی $\{p\}$ نیست.
2. **کامل پنداشتن همهٔ مجموعه‌های بسته:** مجموعهٔ بسته همهٔ نقاط حدی *موجودِ* خود را در بر می‌گیرد ($E' \subseteq E$)، اما این شرط لازم نمی‌آورد که هر عضو $E$ نقطهٔ حدی باشد ($E \subseteq E'$). مجموعه‌هایی که هر دو شرط بسته بودن و $E \subseteq E'$ را دارند، دقیقاً مجموعه‌های *کامل* (تعریف ۲.۱۸(ح)) هستند.
3. **فراموش کردن مجموعهٔ تهی:** $\varnothing \subseteq \mathbb{R}^2$ باز است و هر عضو $\varnothing$ به صورت تهی نقطهٔ حدی $\varnothing$ است.
:::

:::remark[نگرش کلان و پیوندها]
در $\mathbb{R}^k$ ($k \ge 1$)، هر گوی باز ناتهی $N_r(\mathbf{x})$ ناشماراست (و هیچ نقطهٔ تنهایی ندارد)، زیرا می‌توان روی پارهٔ $\{\mathbf{x} + (s, 0, \dots, 0) \mid 0 < s < r\}$ به $\mathbf{x}$ نزدیک شد. در نتیجه، زیرمجموعه‌های باز $\mathbb{R}^k$ هرگز نقطهٔ تنها ندارند، در حالی که زیرمجموعه‌های بسته طیف گسترده‌ای از مجموعه‌های متناهی تا مجموعه‌های کامل مانند گوی‌های بسته و مجموعهٔ کانتور را در بر می‌گیرند. برای ظرافت‌های هندسی مرتبط با گوی‌ها، یادداشت [[pitfall-open-closed-and-ball-closure|دام: مجموعه‌های هم‌باز و هم‌بسته و بستار گوی]] را ببینید.
:::
