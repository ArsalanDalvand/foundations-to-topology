---
uid: MK-EMETK7
kind: pitfall
subtype: misconception
slug: pitfall-direct-vs-inverse-image-identities
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:6d2881d04398"
translators:
  - "process:ai-translator/2.0"
title_fa: دام اتحادهای تصویر مستقیم در برابر تصویر وارون
title_en: Pitfall Direct vs Inverse Image Identities
aliases: []
slogan_fa: چرا تصویر مستقیم اشتراک و متمم را حفظ نمی‌کند ولی تصویر وارون همه را حفظ می‌کند
slogan_en: Why direct images fail to preserve intersections and complements while inverse images preserve all
msc_primary: '03E20'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: evaluate
bloom_knowledge: conceptual
dok: 3
sources:
  - halmos-nst#Sec8
  - halmos-nst#Sec10
authors:
  - human:arsalan-dalvand
created: '2026-12-03T21:28:44Z'
updated: '2026-12-03T21:28:44Z'
rel_requires:
  - direct-and-inverse-images
tags:
  - set-theory
  - pitfall
  - direct-image
  - inverse-image
---

:::pitfall[بدفهمی رایج دربارهٔ حفظ اشتراک، متمم و رفت‌وبرگشت در تصویر مستقیم]{#pitfall}
* **خطای رایج:** نوشتن تساوی‌های $f(A \cap B) = f(A) \cap f(B)$، $f(X \setminus A) = Y \setminus f(A)$، $f^{-1}(f(A)) = A$ یا $f(f^{-1}(B)) = B$ برای یک تابع دلخواه $f: X \to Y$.
* **ریشهٔ خطا:** خلط کردن نگاشت مجموعه‌ایِ مستقیم $A \mapsto f(A)$ (**تصویر مستقیم**، direct image) با نگاشت وارون $B \mapsto f^{-1}(B)$ (**تصویر وارون**، inverse image) از [[direct-and-inverse-images|تصویر مستقیم و تصویر وارون]]. چنان‌که هالموس (بخش ۱۰) هشدار می‌دهد، $f^{-1}$ اجتماع، اشتراک و متمم را بدون هیچ قیدی حفظ می‌کند؛ اما رفتار جبری $f$ «جای گلایه باقی می‌گذارد»، مگر آنکه $f$ یک‌به‌یک یا پوشا باشد.
:::

---

## ۱. مثال نقض فوری

فرض کنید $X = Y = \{0, 1\}$ (مجموعهٔ $2$ در بخش ۸ هالموس) و $f: X \to Y$ تابع ثابت $f(0) = 0$ و $f(1) = 0$ باشد که نه یک‌به‌یک است و نه پوشا. قرار می‌دهیم $A = \{0\}$ و $B = \{1\}$؛ پس $A \cap B = \emptyset$ و $X \setminus A = \{1\}$:

* **شکست در اشتراک:** داریم $f(A \cap B) = f(\emptyset) = \emptyset$، در حالی که $f(A) \cap f(B) = \{0\} \cap \{0\} = \{0\}$. پس $f(A \cap B) \subsetneq f(A) \cap f(B)$.
* **شکست در متمم (در هر دو جهت):** داریم $f(X \setminus A) = f(\{1\}) = \{0\}$، در حالی که $Y \setminus f(A) = \{0, 1\} \setminus \{0\} = \{1\}$. هیچ‌یک زیرمجموعهٔ دیگری نیست.
* **شکست در رفت‌وبرگشت:** داریم $f^{-1}(f(A)) = f^{-1}(\{0\}) = \{0, 1\} \supsetneq A$ و برای $C = \{0, 1\}$، $f(f^{-1}(C)) = f(\{0, 1\}) = \{0\} \subsetneq C$.

در همین حال، $f^{-1}$ برای دقیقاً همین تابع از همهٔ قوانین بولی پیروی می‌کند: برای $C_1 = \{0\}$ و $C_2 = \{1\}$ داریم $f^{-1}(C_1 \cap C_2) = \emptyset = \{0, 1\} \cap \emptyset = f^{-1}(C_1) \cap f^{-1}(C_2)$ و $f^{-1}(Y \setminus C_1) = \emptyset = X \setminus f^{-1}(C_1)$.

---

## ۲. مقایسهٔ دقیق و شرط‌های هالموس

هالموس (بخش ۱۰) شمول‌های دقیق رفت‌وبرگشت را ثابت می‌کند و در تمرین بخش ۱۰ بیان می‌دارد که یک‌به‌یک بودن و پوشا بودن دقیقاً تعیین می‌کنند تصویر مستقیم چه زمانی اشتراک و متمم را حفظ می‌کند (بنگرید به [[injections-surjections-and-bijections|توابع یک‌به‌یک، پوشا و دوسویی]]):

| عمل | تصویر وارون $f^{-1}$ (هالموس، بخش ۱۰) | تصویر مستقیم $f$ (هالموس، بخش‌های ۸ و ۱۰) | شرط برقراری تساوی یا شمول در تصویر مستقیم |
| :--- | :--- | :--- | :--- |
| اجتماع | $f^{-1}(\bigcup_i B_i) = \bigcup_i f^{-1}(B_i)$ | $f(\bigcup_i A_i) = \bigcup_i f(A_i)$ | همواره برقرار است |
| اشتراک | $f^{-1}(\bigcap_i B_i) = \bigcap_i f^{-1}(B_i)$ | در حالت کلی برقرار نیست | $f(A \cap B) = f(A) \cap f(B)$ برای همهٔ $A, B$ اگر و تنها اگر $f$ یک‌به‌یک باشد |
| متمم | $f^{-1}(Y \setminus B) = X \setminus f^{-1}(B)$ | در حالت کلی برقرار نیست | $f(X \setminus A) \subseteq Y \setminus f(A)$ اگر و تنها اگر یک‌به‌یک؛ جهت $\supseteq$ اگر و تنها اگر پوشا |
| رفت‌وبرگشت | همواره $f(f^{-1}(B)) \subseteq B$ | همواره $A \subseteq f^{-1}(f(A))$ | تساوی اول در حالت پوشا؛ تساوی دوم در حالت یک‌به‌یک |

* **فهرست بازبینی پیشگیری از خطا:**
  1. پیش از پخش کردن $f$ روی $\cap$ یا $\setminus$، بررسی کنید آیا یک‌به‌یک بودن $f$ (و برای $Y \setminus f(A) \subseteq f(X \setminus A)$، پوشا بودن آن) معلوم است یا نه.
  2. هرگاه ساختار برهان اجازه می‌دهد به‌جای تصویر مستقیم $f$ با پیش‌تصویر $f^{-1}$ کار کنید، به $f^{-1}$ روی آورید تا اجتماع، اشتراک و متمم به‌طور خودکار با آن جابه‌جا شوند.

:::quick-check[درست یا نادرست: برای هر تابع $f: X \to Y$ و هر دو زیرمجموعهٔ $A, B \subseteq X$، همواره تساوی $f(A \cap B) = f(A) \cap f(B)$ برقرار است.]{answer="false"}
نادرست است. در حالت کلی فقط شمول $f(A \cap B) \subseteq f(A) \cap f(B)$ برقرار است؛ برای نمونه با $f(x) = x^2$ روی $\mathbb{R}$ و $A = (-1, 0)$ و $B = (0, 1)$، داریم $f(A \cap B) = \emptyset$ در حالی که $f(A) \cap f(B) = (0, 1)$ است. تساوی همگانی اگر و تنها اگر $f$ یک‌به‌یک باشد برقرار است.
:::
