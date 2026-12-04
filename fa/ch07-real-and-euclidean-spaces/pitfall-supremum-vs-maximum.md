---
uid: MK-CT4A20
kind: pitfall
subtype: misconception
slug: pitfall-supremum-vs-maximum
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:9f0afebfdd18"
translators:
  - "process:ai-translator/2.0"
title_fa: ۱.۷–۱.۱۱ — دام‌های رایج در تمایز سوپریمم و ماکزیمم
title_en: 1.7–1.11 — Common Pitfalls Distinguishing Supremum from Maximum
aliases:
  - دام‌های سوپریمم در برابر ماکزیمم
  - دام سوپریمم مجموعه تهی
slogan_fa: پرهیز از فرض عضویت سوپریمم در مجموعه، خلط کران بالا با سوپریمم و نادیده گرفتن شرط ناتهی بودن
slogan_en: Avoiding confusion between supremum and maximum, arbitrary upper bounds, and nonemptiness hypotheses.
msc_primary: '26A03'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: evaluate
bloom_knowledge: metacognitive
dok: 3
sources:
  - rudin-pma-3e#Sec1.7-1.11:p4-5
  - bergman-rudin-notes#p4
authors:
  - human:arsalan-dalvand
created: '2026-12-03T22:47:29Z'
updated: '2026-12-03T22:47:29Z'
rel_requires:
  - ordered-set-and-least-upper-bound-property
  - theorem-lub-implies-glb
tags:
  - سوپریمم
  - ماکزیمم
  - دام‌های_رایج
  - مجموعه_تهی
  - رودین
---

:::pitfall[چهار دام تکرارشونده در کار با سوپریمم و اینفیمم]{#pitfall}
* **کژفهمی ۱ (فرض $\sup E \in E$):** یکی پنداشتن $\sup E$ با *ماکزیمم* (بزرگ‌ترین عضو) مجموعهٔ $E$. در واقع، $\sup E$ لزوماً عضو $E$ نیست؛ $\max E$ وجود دارد اگر و تنها اگر $\sup E$ وجود داشته باشد *و* $\sup E \in E$.
* **کژفهمی ۲ (فراموش کردن $E \neq \emptyset$):** به کار بردن خاصیت کوچک‌ترین کران بالا برای مجموعهٔ $E$ بدون بررسی ناتهی بودن آن. در $\mathbb{R}$، هر عدد حقیقی به‌طور تهی کران بالای $\emptyset$ است؛ پس $\emptyset$ در $\mathbb{R}$ *کوچک‌ترین* کران بالا ندارد ($\sup \emptyset$ در $\mathbb{R}$ تعریف‌نشده است).
* **کژفهمی ۳ (نادیده گرفتن مجموعهٔ مرتب محیط $S$):** پنداشتن اینکه «از بالا کران‌دار بودن» به‌تنهایی وجود سوپریمم را تضمین می‌کند. وجود $\sup E$ به $S$ وابسته است: $A = \{p \in \mathbb{Q} \mid p > 0,\ p^2 < 2\}$ در $\mathbb{Q}$ ناتهی و از بالا کران‌دار است، اما در $\mathbb{Q}$ سوپریمم ندارد (فقط در $\mathbb{R}$ دارد).
* **کژفهمی ۴ (بررسی صرفِ کران بالا بودن):** اثبات $x \le \alpha$ برای همهٔ $x \in E$ تنها شرط ۱.۸(i) را ثابت می‌کند. بدون بررسی ۱.۸(ii) (اینکه هیچ $\gamma < \alpha$ کران بالا نیست)، $\alpha$ می‌تواند صرفاً یک کران بالای دلخواه باشد نه $\sup E$.
:::

---

## ۱. مثال‌های نقض فوری (مثال‌های ۱.۹ رودین)

| دام | مثال نقض ملموس | رخداد واقعی |
| :--- | :--- | :--- |
| $\sup E \in E$ | $E_1 = \{r \in \mathbb{Q} \mid r < 0\}$ (رودین ۱.۹(ب)) | $\sup E_1 = 0$ است، ولی $0 \notin E_1$؛ $E_1$ ماکزیمم ندارد |
| $\inf E \in E$ | $E = \{1/n \mid n \in \mathbb{N}\}$ (رودین ۱.۹(پ)) | $\sup E = 1 \in E$ است، ولی $\inf E = 0 \notin E$ |
| حذف $E \neq \emptyset$ | $E = \emptyset \subseteq \mathbb{R}$ | هر $\beta \in \mathbb{R}$ کران بالا است؛ کوچک‌ترین عضو در $\mathbb{R}$ وجود ندارد |
| از بالا کران‌دار $\implies$ وجود $\sup$ | $A = \{p \in \mathbb{Q} \mid p > 0,\ p^2 < 2\} \subseteq \mathbb{Q}$ | ناتهی و از بالا کران‌دار به $2$ است، اما $\sup A$ در $\mathbb{Q}$ وجود ندارد |

همچنین به نقش فرض ناتهی بودن در [[theorem-lub-implies-glb|قضیهٔ هم‌ارزی خاصیت کوچک‌ترین کران بالا و بزرگ‌ترین کران پایین]] توجه کنید: اگر $B = \emptyset$ باشد، مجموعهٔ $L$ شامل همهٔ کران‌های پایین $B$ برابر کل مجموعهٔ مرتب $S$ خواهد بود، که وقتی $S = \mathbb{R}$ باشد از بالا کران‌دار نیست.

---

## ۲. فهرست بازبینی پیشگیری در امتحان و برهان

1. **پیش از استناد به خاصیت کوچک‌ترین کران بالا (تعریف ۱.۱۰):** *سه* واقعیت را صراحتاً بررسی کنید: (۱) $E \subseteq S$ **ناتهی** است (یک عضو $x_0 \in E$ معرفی کنید)، (۲) $E$ **از بالا کران‌دار** است (یک کران بالای $\beta \in S$ ارائه دهید)، و (۳) مجموعهٔ محیط $S$ دارای **خاصیت کوچک‌ترین کران بالا** است (مثلاً $S = \mathbb{R}$ نه $\mathbb{Q}$).
2. **هنگام اثبات $\alpha = \sup E$ (تعریف ۱.۸):** همواره دو بند جداگانه بنویسید — یکی برای **کران بالا بودن** ($x \le \alpha$ برای همهٔ $x \in E$) و دیگری برای **کوچک‌ترین بودن** (اگر $\gamma < \alpha$، عضوی مانند $x \in E$ با $\gamma < x$ بیابید؛ یا به‌طور هم‌ارز نشان دهید هر کران بالای $\gamma$ در $\gamma \ge \alpha$ صدق می‌کند، همان‌گونه که برگمن در ص ۴ تأکید کرده است).
3. **هرگز ننویسید «فرض کنید $x = \sup E \in E$»:** اگر به عضوی *درون* $E$ نزدیک به $\sup E$ نیاز دارید، از شرط ۱.۸(ii) استفاده کنید: برای هر $\gamma < \sup E$ (به‌ویژه $\sup E - \varepsilon$ در یک میدان مرتب)، عضوی مانند $x \in E$ وجود دارد که $\gamma < x \le \sup E$.

---

## ۳. سنجش‌های سریع تأیید

:::quick-check[اگر E زیرمجموعه‌ای ناتهی و از بالا کران‌دار از R با سوپریمم ۵ باشد، آیا ۵ لزوماً عضو E است؟]{answer="false"}
نادرست. برای $E = \{x \in \mathbb{R} \mid x < 5\}$ یا $E = \{5 - 1/n \mid n \in \mathbb{N}\}$، داریم $\sup E = 5$ در حالی که $5 \notin E$.
:::

:::quick-check[آیا مجموعه تهی در مجموعه مرتب اعداد حقیقی R دارای سوپریمم است؟]{answer="false"}
نادرست. هر عدد حقیقی $\beta \in \mathbb{R}$ به‌طور تهی در $x \le \beta$ برای همهٔ $x \in \emptyset$ صدق می‌کند؛ پس مجموعهٔ کران‌های بالا برابر کل $\mathbb{R}$ است که کوچک‌ترین عضو ندارد. (به همین دلیل تعریف ۱.۱۰ رودین صراحتاً ناتهی بودن $E$ را شرط می‌کند.)
:::
