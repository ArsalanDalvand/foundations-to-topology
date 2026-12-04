---
uid: MK-JWN2AN
kind: concept
subtype: role_concept
slug: direct-and-inverse-images
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:143e33789ba4"
translators:
- "process:ai-translator/2.0"
title_fa: تصویر مستقیم و تصویر وارون
title_en: Direct and Inverse Images
aliases: []
slogan_fa: نگاشت زیرمجموعه‌ها توسط تابع و رفتار آن با اعمال مجموعه‌ای
slogan_en: Action of a function on subsets via direct and inverse images
msc_primary: '03E20'
tracks:
- pure_university
- cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: apply
bloom_knowledge: conceptual
dok: 2
sources:
- halmos-nst#Sec8
- halmos-nst#Sec10
authors:
- human:arsalan-dalvand
created: '2026-12-03T21:28:44Z'
updated: '2026-12-03T21:28:44Z'
rel_requires:
- functions-domain-range-and-restriction
tags:
- set-theory
- functions
- direct-image
- inverse-image
- تصویر_مستقیم
- تصویر_وارون
---

:::abstract[انگیزه و شهود]
هر تابع $f: X \to Y$ (بنگرید به [[functions-domain-range-and-restriction|توابع، دامنه، هم‌دامنه و تحدید]]) نه‌تنها بر اعضا، بلکه از راه [[power-set|مجموعهٔ توانی]] بر زیرمجموعه‌ها نیز اثر می‌گذارد: به پیش با گرفتن تصویرها در $\mathcal{P}(Y)$ و به پس با بازگرداندن زیرمجموعه‌های $Y$ به $\mathcal{P}(X)$. هالموس (بخش ۱۰) تأکید می‌کند که نگاشت وارون $f^{-1}$ همهٔ عمل‌های بولی مجموعه‌ها را بی‌هیچ استثنایی حفظ می‌کند.
:::

---

## ۱. تعریف‌های صوری

:::definition[تصویر مستقیم و تصویر وارون]{#definition}
فرض کنید $f: X \to Y$ تابعی باشد (هالموس، بخش‌های ۸ و ۱۰).

1. **تصویر مستقیم (بخش ۸):** برای هر $A \subseteq X$، :cloze[تصویر]{hint="مجموعهٔ همهٔ مقدارهای تابع روی اعضای زیرمجموعهٔ مفروض"} (یا **تصویر مستقیم**، direct image؛ در برخی منابع فارسی: نگاره) $A$ تحت $f$ زیرمجموعه‌ای از $Y$ است که چنین تعریف می‌شود:

$$
f(A) = \{y \in Y : \exists x \in A\,(f(x) = y)\}.
$$

2. **تصویر وارون (بخش ۱۰):** نگاشت *وارون* $f^{-1}: \mathcal{P}(Y) \to \mathcal{P}(X)$ به هر $B \subseteq Y$ :cloze[تصویر وارون]{hint="مجموعهٔ همهٔ اعضای دامنه که مقدار تابع در آن‌ها در زیرمجموعهٔ هدف قرار می‌گیرد"} (یا **پیش‌تصویر**، inverse image / preimage؛ در برخی منابع: پیش‌نگاره) آن را نسبت می‌دهد:

$$
f^{-1}(B) = \{x \in X : f(x) \in B\}.
$$
:::

توجه کنید که $f(X) = \operatorname{ran} f$؛ پس $f$ مجموعهٔ $X$ را به‌طور پوشا به $Y$ می‌نگارد اگر و تنها اگر $f(X) = Y$. هالموس (بخش ۸) یادآور می‌شود که نوشتن $f(A)$ در حالتی که $A$ هم‌زمان عضو و زیرمجموعهٔ $X$ باشد ابهام خفیفی دارد که از بافت جمله به‌سادگی برطرف می‌شود.

---

## ۲. اتحادهای دقیق بولی (هالموس، بخش ۱۰)

برای هر خانوادهٔ $\{B_i\}$ از زیرمجموعه‌های $Y$ و هر زیرمجموعهٔ $B \subseteq Y$، رفتار جبری $f^{-1}$ کاملاً بی‌نقص است (هالموس، بخش ۱۰):

$$
f^{-1}\!\left(\bigcup_i B_i\right) = \bigcup_i f^{-1}(B_i), \qquad
f^{-1}\!\left(\bigcap_i B_i\right) = \bigcap_i f^{-1}(B_i), \qquad
f^{-1}(Y \setminus B) = X \setminus f^{-1}(B).
$$

هالموس دو اتحاد پایانی را مستقیم با گام‌های برگشت‌پذیر اثبات می‌کند: $x \in f^{-1}(\bigcap_i B_i)$ اگر و تنها اگر برای همهٔ $i$ داشته باشیم $f(x) \in B_i$، که هم‌ارز است با $x \in f^{-1}(B_i)$ برای همهٔ $i$، و این نیز هم‌ارز $x \in \bigcap_i f^{-1}(B_i)$ است. به همین سان، $x \in f^{-1}(Y \setminus B) \iff f(x) \in Y \setminus B \iff x \notin f^{-1}(B) \iff x \in X \setminus f^{-1}(B)$؛ پس تصویر وارون با متمم‌گیری جابه‌جا می‌شود.

برای تصویر مستقیم، تساوی $f(\bigcup_i A_i) = \bigcup_i f(A_i)$ برای هر خانوادهٔ $\{A_i\}$ از زیرمجموعه‌های $X$ برقرار است، اما اتحادهای متناظر برای اشتراک و متمم در حالت کلی نقض می‌شوند (بنگرید به [[pitfall-direct-vs-inverse-image-identities|دام اتحادهای تصویر مستقیم در برابر تصویر وارون]]).

---

## ۳. شمول‌های رفت‌وبرگشتی و ترکیب

هالموس (بخش ۱۰) چهار پیوند بنیادی میان تصویر مستقیم و تصویر وارون برای $A \subseteq X$ و $B \subseteq Y$ اثبات می‌کند:

1. **$f(f^{-1}(B)) \subseteq B$:** اگر $y \in f(f^{-1}(B))$ باشد، آنگاه برای برخی $x \in f^{-1}(B)$ داریم $y = f(x)$، پس $y = f(x) \in B$.
2. **$f(f^{-1}(B)) = B$ هرگاه $f$ پوشا باشد:** اگر $y \in B$ باشد، پوشایی وجود $x \in X$ با $f(x) = y$ را تضمین می‌کند؛ پس $x \in f^{-1}(B)$ و $y \in f(f^{-1}(B))$.
3. **$A \subseteq f^{-1}(f(A))$:** اگر $x \in A$ باشد، آنگاه $f(x) \in f(A)$، پس $x \in f^{-1}(f(A))$.
4. **$A = f^{-1}(f(A))$ هرگاه $f$ یک‌به‌یک باشد:** اگر $x \in f^{-1}(f(A))$ باشد، آنگاه برای برخی $u \in A$ داریم $f(x) = f(u)$؛ یک‌به‌یک بودن ایجاب می‌کند $x = u \in A$.

افزون بر این، هالموس (بخش ۱۰) نشان می‌دهد که برای توابع ترکیب‌پذیر $f: X \to Y$ و $g: Y \to Z$ (با ترکیب استاندارد از راست به چپ $(g \circ f)(x) = g(f(x))$؛ بنگرید به [[function-composition-and-associativity|ترکیب توابع و خاصیت شرکت‌پذیری]])، تصویر وارونِ ترکیب، ترتیب را معکوس می‌کند: برای هر $C \subseteq Z$ داریم $(g \circ f)^{-1}(C) = f^{-1}(g^{-1}(C))$. برای محک‌های تصویر وارون جهت یک‌به‌یک و پوشا بودن، بنگرید به [[injections-surjections-and-bijections|توابع یک‌به‌یک، پوشا و دوسویی]].

:::question[نمونهٔ تمرین یادگیرنده]
فرض کنید $f: \{0, 1, 2\} \to \{0, 1\}$ با ضابطهٔ $f(0) = 0$، $f(1) = 0$ و $f(2) = 1$ تعریف شده باشد. مجموعه‌های $f^{-1}(\{0\})$، $f^{-1}(\{1\})$ و $f^{-1}(f(\{0\}))$ را محاسبه کنید.
:::
