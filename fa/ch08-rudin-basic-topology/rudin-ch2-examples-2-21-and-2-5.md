---
uid: MK-SAMXAY
kind: example
subtype: canonical
slug: rudin-ch2-examples-2-21-and-2-5
status: canonical
schema_version: 2.0.0
lang: fa
translation_role: translation
translation_status: synced
source_lang: en
source_hash: "sha256:ae75f50efb11"
translators:
  - process:ai-translator/2.0
title_fa: ۲.۵ و ۲.۲۱ — مثال‌های کلاسیک شمارایی و رده‌بندی توپولوژیکی در کتاب رودین
title_en: 2.5 & 2.21 — Rudin's Canonical Examples of Countable Sets and Topological Classification
aliases:
  - مثال ۲.۲۱ رودین
  - مثال ۲.۵ رودین
slogan_fa: فهرست دقیق هشت نمونهٔ کلیدی ۲.۲۱(a)–(h) و تناظر ۲.۵ برای تثبیت تفاوت نقاط حدی، درونی، باز، بسته و کامل
slogan_en: Explicit verification of Rudin's canonical enumeration Example 2.5 and the 8 topological benchmarks 2.21(a)-(h)
msc_primary: '54E35'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: analyze
bloom_knowledge: conceptual
dok: 2
sources:
  - rudin-pma-3e#Sec2.5:p25
  - rudin-pma-3e#Sec2.21:p33
authors:
  - human:arsalan-dalvand
created: '2026-12-04T16:30:00Z'
updated: '2026-12-04T16:30:00Z'
rel_requires:
  - rudin-countability-bridge
  - neighborhoods-limit-points-and-open-closed-sets
tags:
  - رودین_فصل۲
  - مثال‌های_معیار
  - مجموعه_باز
  - نقطه_حدی
---

:::abstract[اهمیت مثال‌های ۲.۵ و ۲.۲۱ در درک فصل دوم]
بسیاری از دانشجویان تعاریف باز، بسته، نقطهٔ حدی و مجموعهٔ کامل را بدون بررسی محک‌های استاندارد ۲.۲۱ رودین حفظ می‌کنند و در سؤالات درست/نادرست امتحان دچار اشتباه می‌شوند. دو مثال ۲.۵ (شمارایی $\mathbb{Z}$) و ۲.۲۱(a)–(h) سنگ‌محک‌های کلاسیک رودین برای سنجش دقیق هر ویژگی توپولوژیکی هستند.
:::

---

## ۱. مثال ۲.۵ رودین — شمارش صریح اعداد صحیح

در بند ۲.۵ کتاب (صفحهٔ ۲۵)، رودین برای اثبات شمارا بودن $\mathbb{Z} = \{0, \pm 1, \pm 2, \dots\}$ یک تناظر دوسویی صریح $f : \mathbb{N} \to \mathbb{Z}$ (با $\mathbb{N} = \{1, 2, 3, \dots\}$) تعریف می‌کند:

$$
f(n) =
\begin{cases}
\frac{n-1}{2} & \text{if } n \text{ is odd,} \\
-\frac{n}{2} & \text{if } n \text{ is even.}
\end{cases}
$$

* **ردیابی دنباله:** $f(1)=0, f(2)=-1, f(3)=1, f(4)=-2, f(5)=2, \dots$ به تناوب اعداد نامنفی و منفی را پوشش می‌دهد و هیچ عضوی تکرار یا جا انداخته نمی‌شود.
* **کاربرد امتحانی:** در کنار [[rudin-countability-bridge]]، این ترفند نمایه‌گذاری برای ترکیب اندیس‌های مثبت و منفی در [[rudin-ch2-ex-01]] و [[rudin-ch2-ex-02]] به کار می‌رود.

---

## ۲. مثال ۲.۲۱(a)–(h) رودین — جدول جامع رده‌بندی توپولوژیکی

تمامی نمادها مطابق [[neighborhoods-limit-points-and-open-closed-sets]] است ($E'$ مجموعهٔ نقاط حدی، $E^\circ$ درون و $\overline{E} = E \cup E'$ بستار است).

| حالت | فضای فراگیر $X$ | زیرمجموعهٔ $E$ | نقاط حدی $E'$ | درون $E^\circ$ | باز؟ | بسته؟ | کامل؟ | کراندار؟ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **(a)** | $\mathbb{R}^2$ (اقلیدسی) | قرص بسته $\{z : \lvert z \rvert \le 1\}$ | $E$ | قرص باز $\{z : \lvert z \rvert < 1\}$ | خیر | بله | بله | بله |
| **(b)** | $\mathbb{R}^2$ (اقلیدسی) | قرص باز $\{z : \lvert z \rvert < 1\}$ | قرص بسته $\{z : \lvert z \rvert \le 1\}$ | $E$ | بله | خیر | خیر | بله |
| **(c)** | $\mathbb{R}^2$ (اقلیدسی) | مجموعهٔ متناهی $\{z_1, \dots, z_m\}$ | $\emptyset$ | $\emptyset$ | خیر | بله | خیر | بله |
| **(d)** | $\mathbb{R}^1$ (اقلیدسی) | اعداد صحیح $\mathbb{Z}$ | $\emptyset$ | $\emptyset$ | خیر | بله | خیر | خیر |
| **(e)** | $\mathbb{R}^1$ (اقلیدسی) | $E = \{1/n : n \in \mathbb{N}\}$ | $\{0\}$ | $\emptyset$ | خیر | خیر | خیر | بله |
| **(f)** | $\mathbb{R}^1$ (اقلیدسی) | بازهٔ نیم‌باز $(a, b]$ (نمونهٔ ۶) | $[a, b]$ | $(a, b)$ | خیر | خیر | خیر | بله |
| **(g)** | فضای گسسته $X$ ($d(x,y)=1$ برای $x\ne y$) | هر $E \subseteq X$ | $\emptyset$ | $E$ | بله | بله | فقط $\emptyset$ | بله |
| **(h)** | $\mathbb{R}^1$ (اقلیدسی) | اعداد گویا $\mathbb{Q}$ | $\mathbb{R}^1$ | $\emptyset$ | خیر | خیر | خیر | خیر |

---

## ۳. تحلیل نکته‌های ظریف در جدول بالا

:::info[تفاوت بستار گوی باز در $\mathbb{R}^2$ با فضاهای متری عمومی]
در $\mathbb{R}^2$ بستار گوی باز $B_1(0) = \{z : |z| < 1\}$ دقیقاً قرص بسته $\{z : |z| \le 1\}$ است؛ اما همان‌طور که در [[pitfall-open-closed-and-ball-closure]] و [[relative-openness-in-subspaces]] آمده، در متریک گسسته بستار $B_1(x) = \{x\}$ با $\{y : d(x,y) \le 1\} = X$ برابر نیست.
:::

1. **چرا حالت (a) کامل است؟** برای هر $z$ بر دایرهٔ واحد نیز هر همسایگی شامل نقطه‌هایی از شعاع منتهی به مرکز است؛ پس $E' = E$ و $E$ بسته و کامل است.
2. **چرا حالت‌های (c) و (d) با داشتن $E' = \emptyset$ باز هم بسته‌اند؟** شرط بسته بودن یعنی $E' \subseteq E$؛ وقتی $E' = \emptyset$ باشد، شمول $\emptyset \subseteq E$ به صورت پوچ برای هر مجموعه‌ای برقرار است.
3. **چرا (e) نه باز است و نه بسته؟** نقطهٔ $0$ عضو $E'$ است ولی در $E$ نیست (پس بسته نیست)، و هیچ بازهٔ باز پیرامون $1/n$ درون $E$ جا نمی‌شود (پس باز هم نیست). همچنین نقطهٔ $1$ یک نقطهٔ منفرد است.
4. **چرا $\mathbb{Q}$ نه باز است و نه بسته؟** بنابر [[archimedean-property-and-density-of-q]] هر بازهٔ باز شامل هم عدد گویا و هم عدد گنگ است؛ بنابراین $\mathbb{Q}' = \mathbb{R}^1 \not\subseteq \mathbb{Q}$ و $\mathbb{Q}^\circ = \emptyset$.

> **گام بعدی:** این مثال‌ها را مستقیماً با [[open-closed-duality-and-arbitrary-unions]] بسنجید و با [[ch08-exam-cheatsheet-and-counterexamples]] آمادگی امتحانی خود را مرور کنید.
