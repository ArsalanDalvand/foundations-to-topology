---
uid: MK-4A7D0A
kind: concept
subtype: structure
slug: ordered-field-and-order-props
status: canonical
schema_version: 2.0.0
lang: en
title_fa: ۱.۱۷–۱.۱۸ — میدان مرتب و خواص سازگاری ترتیب با عملیات جبری
title_en: 1.17–1.18 — Ordered Fields and Order-Arithmetic Properties
aliases:
  - Ordered Field
  - Rudin Definition 1.17
  - Rudin Proposition 1.18
slogan_fa: میدانی با ترتیب سازگار با جمع و ضرب و پیامدهای آن برای علامت‌ها و نامساوی‌ها
slogan_en: A field equipped with an order compatible with addition and multiplication and its sign inequalities.
msc_primary: '12J15'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: understand
bloom_knowledge: conceptual
dok: 2
sources:
  - rudin-pma-3e#Sec1.17-1.18:p7-8
authors:
  - human:arsalan-dalvand
created: '2026-12-03T22:47:29Z'
updated: '2026-12-03T22:47:29Z'
rel_requires:
  - ordered-set-and-least-upper-bound-property
  - field-axioms-and-arithmetic-props
tags:
  - ordered-field
  - inequalities
  - order-compatibility
  - rudin
  - stage1-english
---

:::abstract[Motivation and Core Intuition]
Having defined ordered sets ([[ordered-set-and-least-upper-bound-property]]) and fields ([[field-axioms-and-arithmetic-props]]) separately, Rudin now couples them with two compatibility axioms. An **ordered field** is a field whose order respects translation by any element and multiplication by positive elements—immediately yielding every familiar rule for manipulating inequalities.
:::

---

## 1. Definition of an Ordered Field (Rudin Definition 1.17)

:::definition[Ordered Field (Rudin Definition 1.17)]{#definition}
An :cloze[ordered field]{hint="field with an order compatible with addition and positive multiplication"} is a field $F$ which is also an ordered set, such that:

1. **(i) Translation invariance:** $x + y < x + z$ if $x, y, z \in F$ and $y < z$.
2. **(ii) Closure of positives under multiplication:** $xy > 0$ if $x \in F$, $y \in F$, $x > 0$, and $y > 0$.

If $x > 0$, we call $x$ **positive**; if $x < 0$, we call $x$ **negative**.
:::

For example, $\mathbb{Q}$ with its usual arithmetic and order is an ordered field.

---

## 2. Order-Arithmetic Rules (Rudin Proposition 1.18)

:::theorem[Order Inequalities in Every Ordered Field (Rudin Proposition 1.18)]{#prop-1-18}
The following statements are true in every ordered field $F$:
* **(a)** If $x > 0$, then $-x < 0$, and vice versa.
* **(b)** If $x > 0$ and $y < z$, then $xy < xz$.
* **(c)** If $x < 0$ and $y < z$, then $xy > xz$.
* **(d)** If $x \neq 0$, then $x^2 > 0$. In particular, $1 > 0$.
* **(e)** If $0 < x < y$, then $0 < 1/y < 1/x$.
:::

:::proof[Proof of Rudin Proposition 1.18]{foldable}
**(a)** If $x > 0$, then by Definition 1.17(i) adding $-x$ gives $0 = -x + x > -x + 0 = -x$, so $-x < 0$. If $x < 0$, then $0 = -x + x < -x + 0 = -x$, so $-x > 0$.

**(b)** Since $z > y$, adding $-y$ gives $z - y > y - y = 0$. Since $x > 0$, Definition 1.17(ii) yields $x(z - y) > 0$. Adding $xy$ to both sides gives
$$
xz = x(z - y) + xy > 0 + xy = xy.
$$

**(c)** Since $x < 0$, part (a) gives $-x > 0$. Applying part (b) and Proposition 1.16(c) ([[field-axioms-and-arithmetic-props]]) yields
$$
-[x(z - y)] = (-x)(z - y) > 0,
$$
so part (a) gives $x(z - y) < 0$, and adding $xy$ yields $xz < xy$.

**(d)** If $x > 0$, Definition 1.17(ii) gives $x^2 > 0$. If $x < 0$, then $-x > 0$ by (a), hence $(-x)^2 > 0$. By Proposition 1.16(d), $x^2 = (-x)^2 > 0$. Since $1 \neq 0$ by (M4) and $1 = 1^2$, it follows that $1 > 0$.

**(e)** If $y > 0$ and $v \le 0$, then $yv \le 0$ (by part (c) if $v < 0$, and Proposition 1.16(a) if $v = 0$). Since $y \cdot (1/y) = 1 > 0$ by (d), we cannot have $1/y \le 0$; hence $1/y > 0$. Likewise, $1/x > 0$. By Definition 1.17(ii), the product $(1/x)(1/y) > 0$. Multiplying $x < y$ by $(1/x)(1/y)$ via part (b) yields $1/y < 1/x$. $\blacksquare$
:::

---

## 3. Quick Litmus Test and Obstructions to Ordering

1. **Positivity of squares test:** By Proposition 1.18(d), in *every* ordered field $1 > 0$ and no sum of nonzero squares can equal $0$.
2. **Sign-reversal check:** Multiplying an inequality by $x$ preserves $<$ when $x > 0$ and reverses $<$ when $x < 0$.
3. **Reciprocal check:** Proposition 1.18(e) requires $0 < x < y$ (both positive); if $x < 0 < y$, then $1/x < 0 < 1/y$ instead.

* **Canonical ordered fields:** $\mathbb{Q}$ and $\mathbb{R}$ ([[real-field-existence-theorem]]).
* **Fields that cannot be ordered:** The complex field $\mathbb{C}$ cannot be made into an ordered field because $i \neq 0$ satisfies $i^2 = -1$, whereas Proposition 1.18(d) requires $i^2 > 0$ and $1 > 0$ (which implies $-1 < 0$ by 1.18(a)). Likewise, no finite field (such as $\mathbb{Z}/p\mathbb{Z}$) can be ordered, because repeated addition of $1 > 0$ would eventually reach $0 > 0$.

:::question[Learner-Generated Example Challenge]
Explain why $-1 < 2$ does not imply $1/(-1) > 1/2$, identifying the exact hypothesis of Rudin Proposition 1.18(e) that fails.
:::

| Structure | Satisfies Field Axioms (1.12) | Admits Compatible Order (1.17) | Has LUB Property (1.10) |
| :--- | :--- | :--- | :--- |
| $\mathbb{Z}$ | No (fails M5) | Order compatible, not a field | Yes (discrete) |
| $\mathbb{Q}$ | Yes | Yes | No (gap at $\sqrt{2}$) |
| $\mathbb{R}$ | Yes | Yes | Yes |
| $\mathbb{C}$ | Yes | No ($i^2 = -1$) | Not applicable |
