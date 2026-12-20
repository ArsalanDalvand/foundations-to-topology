---
uid: MK-F0J9V6
kind: assertion
subtype: theorem
slug: cantor-intersection-theorem-compact
status: canonical
schema_version: 2.0.0
lang: fa
translation_role: translation
translation_status: synced
source_lang: en
source_hash: "sha256:c22ca1faf4ca"
translators:
  - process:ai-translator/2.0
title_fa: ۲.۳۶ — قضیهٔ اشتراک کانتور برای مجموعه‌های فشرده
title_en: 2.36 — Cantor Intersection Theorem for Compact Sets (Theorem 2.36)
aliases:
  - قضیهٔ ۲.۳۶ رودین
  - خاصیت اشتراک متناهی برای مجموعه‌های فشرده
  - نتیجهٔ مجموعه‌های فشردهٔ تودرتو
  - Rudin Theorem 2.36
  - Finite Intersection Property for Compact Sets
  - Nested Compact Sets Corollary
slogan_fa: اگر هر اشتراک متناهی از خانواده‌ای از مجموعه‌های فشرده ناتهی باشد، اشتراک کل خانواده ناتهی است
slogan_en: A collection of compact sets with the finite intersection property has nonempty total intersection.
msc_primary: '54D30'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: analyze
bloom_knowledge: conceptual
dok: 3
verification_tier: L0_schema
sources:
  - rudin-pma-3e#Sec2.36:p38
  - silvia-companion-1999#Sec3.3:p82-117
  - mattuck-analysis#Sec6.1:p78-80
  - su-real-analysis-lectures#Lec12
  - bergman-m104-qa#bqa-42:p38
authors:
  - human:arsalan-dalvand
created: '2026-12-03T23:03:31Z'
updated: '2026-12-06T11:00:00Z'
rel_requires:
  - theorem-compact-sets-are-closed
  - closed-subsets-of-compact-sets
  - open-closed-duality-and-arbitrary-unions
tags:
  - فشردگی
  - خاصیت_اشتراک_متناهی
  - اشتراک_کانتور
  - مجموعه‌های_تودرتو
  - رودین
---

:::abstract[پیام محوری و شهود]
متمم‌گیری، پوشش‌های باز را به مجموعه‌های بسته برمی‌گرداند و شرط «زیرپوشش متناهی» را به **خاصیت اشتراک متناهی** (FIP) تبدیل می‌کند. اگر اشتراک هر زیرخانوادهٔ متناهی از مجموعه‌های فشرده ناتهی باشد، اشتراک بی‌نهایت عضو کل خانواده نیز دست‌کم یک نقطه دارد.
:::

**به زبان ساده:** پشته‌ای از کاسه‌های تودرتو $[a_n, b_n]$ روی خط حقیقی را تصور کنید (متوک، بخش ۶.۱): اگر هر دستهٔ متناهی هم‌پوشانی داشته باشد، نقطه‌ای درون همهٔ آن‌ها می‌نشیند. قضیهٔ ۲.۳۶ رودین هم شکل یک‌بعدی و هم تودرتو بودن را برمی‌دارد و تنها با فشردگی وجود نقطهٔ مشترک را تضمین می‌کند.:sidenote[برخلاف قضیهٔ ۶.۱ متوک برای بازه‌های تودرتو، اینجا نیازی به میل کردن قطرها به صفر نیست؛ پس اشتراک می‌تواند یک نقطه یا یک مجموعهٔ فشردهٔ بزرگ باشد.]

---

## ۱. خاصیت اشتراک متناهی و بیان صوری (تعریف ۳.۳.۴۲ سیلویا و رودین ۲.۳۶)

:::definition[خاصیت اشتراک متناهی (تعریف ۳.۳.۴۲ سیلویا)]{#def-fip}
گردایهٔ $\{F_\alpha\}$ از زیرمجموعه‌های مجموعهٔ $X$ دارای **خاصیت اشتراک متناهی** (finite intersection property / FIP) است هرگاه برای هر زیرخانوادهٔ متناهی ناتهی $\{F_{\alpha_1}, \dots, F_{\alpha_n}\}$، اشتراک $\bigcap_{i=1}^n F_{\alpha_i}$ ناتهی باشد.
:::

:::theorem[خاصیت اشتراک متناهی برای مجموعه‌های فشرده]{#statement}
فرض کنید :hyp[$\{K_\alpha\}$ خانواده‌ای از زیرمجموعه‌های فشردهٔ فضای متری $X$ باشد]{#H1} به‌طوری که :hyp[اشتراک هر زیرخانوادهٔ متناهی از $\{K_\alpha\}$ ناتهی باشد]{#H2}. آنگاه :goal[$\bigcap_\alpha K_\alpha$ ناتهی است]{#G} (قضیهٔ ۲.۳۶ رودین، ص. ۳۸).
:::

---

## ۲. جدول محک فرض‌ها، بررسی عکس و پرسش‌وپاسخ برگمن

| فرض آزموده‌شده | اگر حذف شود چه رخ می‌دهد؟ | مثال نقض / شاهد |
| :--- | :--- | :--- |
| فشردگی (جایگزینی با بسته بودن) | مجموعه‌های بسته با FIP به $\infty$ می‌گریزند | $F_n = [n, \infty)$ در $\mathbb{R}$ ($n \in \mathbb{N}$): بسته با FIP، اما $\bigcap_{n=1}^\infty [n, \infty) = \emptyset$ |
| بسته بودن (مجموعه‌های باز کران‌دار) | مجموعه‌های کران‌دار با FIP از حفرهٔ مرزی می‌گریزند | $G_n = (0, 1/n)$ در $\mathbb{R}$ ($n \in \mathbb{N}$): کران‌دار با FIP، اما $\bigcap_{n=1}^\infty (0, 1/n) = \emptyset$ |
| FIP کامل (در برابر اشتراک دوبه‌دو) | اشتراک دوبه‌دو مانع تهی شدن اشتراک سه‌تایی نمی‌شود | $K_1 = [0, 1]$، $K_2 = [1, 2]$، $K_3 = \{0, 2\}$: هر جفت مشترک است اما $K_1 \cap K_2 \cap K_3 = \emptyset$ |

**بررسی عکس:** ناتهی بودن $\bigcap_\alpha K_\alpha$ فشرده بودن $K_\alpha$ها را نتیجه **نمی‌دهد** — برای نمونه $\bigcap_{n=1}^\infty [0, \infty) = [0, \infty) \neq \emptyset$ با مجموعه‌های نافشرده و $\bigcap_{n=1}^\infty (-1/n, 1/n) = \{0\} \neq \emptyset$ با مجموعه‌های باز رخ می‌دهد. با این حال، FIP روی *همهٔ* خانواده‌های بسته با فشردگی هم‌ارز است: فضای متری $K$ فشرده است اگر و تنها اگر هر خانواده از زیرمجموعه‌های بستهٔ $K$ با FIP اشتراک ناتهی داشته باشد.:sidenote[این صورت دوگان فشردگی در آنالیز تابعی و توپولوژی ابزاری سریع برای اثبات وجود نقاط مشترک است.]

:::remark[پرسش‌وپاسخ برگمن: چرا همهٔ $K_\alpha$ها باید فشرده باشند؟]{#bergman-qa-cantor-fip foldable}
**پرسش دانشجو (پرسش‌وپاسخ برکلی M104 برگمن، `bqa-42`):** *در قضیهٔ ۲.۳۶، چرا رودین فرض می‌کند همهٔ $K_\alpha$ها فشرده باشند؟*

**پاسخ:** در واقع **تنها یک عضو $K_1$ باید فشرده باشد** و بقیهٔ $K_\alpha$ها فقط کافی است در $X$ **بسته** باشند! در برهان زیر، بسته بودن همهٔ $K_\alpha$ها باز بودن متمم‌های $G_\alpha = K_\alpha^c$ را تضمین می‌کند و فشردگی $K_1$ زیرپوشش متناهی برای $K_1$ از $\{G_\alpha\}$ می‌گیرد. رودین فقط برای تقارن بیان همه را فشرده فرض کرده است.:sidenote[در عمل، اگر $K_1$ فشرده و هر $K_\alpha$ بسته باشد، اشتراک $K_1 \cap K_\alpha$ بنا بر [[closed-subsets-of-compact-sets|فشرده بودن زیرمجموعه‌های بسته]] از پیش فشرده است.]
:::

---

## ۳. برهان صوری قضیهٔ ۲.۳۶

:::::proof[برهان کامل قضیهٔ ۲.۳۶ رودین]{foldable}

::::step[[متمم‌گیری] گام ۱: ثابت گرفتن یک مجموعهٔ فشرده و متمم‌گیری]{uses="H1" cites="theorem-compact-sets-are-closed,open-closed-duality-and-arbitrary-unions"}
عضوی مانند $K_1$ از $\{K_\alpha\}$ را ثابت بگیرید و برای هر اندیس $\alpha$ قرار دهید $G_\alpha = K_\alpha^c$.

بنا بر قضیهٔ ۲.۳۴ ([[theorem-compact-sets-are-closed|قضیهٔ بسته بودن مجموعه‌های فشرده]])، هر $K_\alpha$ در $X$ بسته است. پس بنا بر قضیهٔ ۲.۲۳ ([[open-closed-duality-and-arbitrary-unions|دوگانگی باز و بسته و اجتماع‌های دلخواه]])، هر $G_\alpha = K_\alpha^c$ در $X$ باز است.
::::

::::step[[فرض تهی بودن] گام ۲: فرض خلف تهی بودن اشتراک کل برای ساخت پوشش باز]{uses="H1"}
به برهان خلف فرض می‌کنیم $\bigcap_\alpha K_\alpha = \emptyset$؛ پس هیچ نقطه‌ای از $K_1$ به همهٔ $K_\alpha$ها تعلق ندارد.

بنابراین برای هر $x \in K_1$ اندیسی مانند $\alpha$ هست که $x \notin K_\alpha$، یعنی $x \in G_\alpha$. پس $\{G_\alpha\}$ یک پوشش باز برای $K_1$ می‌سازد.
::::

::::step[[استخراج و تناقض] گام ۳: استخراج زیرپوشش متناهی و رسیدن به تناقض]{uses="H1,H2" cites="open-closed-duality-and-arbitrary-unions" proves="G"}
چون $K_1$ فشرده است ($H1$)، اندیس‌های متناهی $\alpha_1, \dots, \alpha_n$ وجود دارند به‌طوری که
$$
K_1 \subseteq G_{\alpha_1} \cup \dots \cup G_{\alpha_n}.
$$
بنا بر قانون دمورگان (قضیهٔ ۲.۲۲، [[open-closed-duality-and-arbitrary-unions|دوگانگی باز و بسته و اجتماع‌های دلخواه]])، داریم $G_{\alpha_1} \cup \dots \cup G_{\alpha_n} = (K_{\alpha_1} \cap \dots \cap K_{\alpha_n})^c$. بنابراین
$$
K_1 \cap K_{\alpha_1} \cap \dots \cap K_{\alpha_n} = \emptyset,
$$
که با فرض ($H2$) در تناقض است. پس $\bigcap_\alpha K_\alpha \neq \emptyset$ و ($G$) ثابت می‌شود. $\blacksquare$
::::

:::::

---

## ۴. نتیجه: مجموعه‌های فشردهٔ ناتهی و تودرتو (رودین، ص. ۳۸)

:::corollary[دنبالهٔ تودرتو از مجموعه‌های فشردهٔ ناتهی]{#cor-nested-compact}
اگر $\{K_n\}$ دنباله‌ای از مجموعه‌های فشردهٔ ناتهی باشد به‌طوری که $K_n \supseteq K_{n+1}$ ($n = 1, 2, 3, \dots$)، آنگاه $\bigcap_{n=1}^\infty K_n$ تهی نیست (نتیجهٔ قضیهٔ ۲.۳۶ رودین، ص. ۳۸).
:::

:::::proof[برهان نتیجهٔ مجموعه‌های فشردهٔ تودرتو]{foldable}

::::step[[بررسی FIP] گام ۱: بررسی خاصیت اشتراک متناهی]{uses="H1"}
فرض کنید $K_{n_1}, \dots, K_{n_m}$ زیرخانوادهٔ متناهی دلخواهی از $\{K_n\}$ باشد و قرار دهید $N = \max\{n_1, \dots, n_m\}$. از آنجا که برای همهٔ $n$ها داریم $K_n \supseteq K_{n+1}$، به دست می‌آید:
$$
K_{n_1} \cap \dots \cap K_{n_m} = K_N,
$$
که بنا بر فرض ناتهی است. اعمال قضیهٔ ۲.۳۶ بی‌درنگ $\bigcap_{n=1}^\infty K_n \neq \emptyset$ را می‌دهد. $\blacksquare$
::::

:::::

:::tip[جمع‌بندی ۳۰ ثانیه‌ای]
قضیهٔ ۲.۳۶ با قانون دمورگان فشردگی را دوگان‌سازی می‌کند: اگر خانواده‌ای از مجموعه‌های فشرده (یا حتی یک مجموعهٔ فشردهٔ $K_1$ و بقیه بسته) دارای **خاصیت اشتراک متناهی** باشد، $\bigcap_\alpha K_\alpha \neq \emptyset$ است. حذف فشردگی ($[n, \infty)$) یا بسته بودن ($(0, 1/n)$) بی‌درنگ حکم را می‌شکند.
:::
