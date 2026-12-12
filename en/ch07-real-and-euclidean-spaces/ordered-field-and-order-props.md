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
  - silvia-companion-1999#Sec1.2:p11-15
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
Having defined ordered sets ([[ordered-set-and-least-upper-bound-property]]) and fields ([[field-axioms-and-arithmetic-props]]) separately, Rudin links them with two compatibility axioms. An **ordered field** is a field whose order respects translation and positive multiplication—immediately forcing every familiar inequality rule.
:::

**In plain terms:** An ordered field lets you shift inequalities by adding any number and scale them by positive numbers without breaking the order.

---

## 1. Definition of an Ordered Field (Rudin Definition 1.17)

:::definition[Ordered Field (Rudin Definition 1.17)]{#definition}
An :cloze[ordered field]{hint="field with an order compatible with addition and positive multiplication"} is a field $F$ which is also an ordered set, such that:

1. **(i) Translation invariance:** $x + y < x + z$ if $x, y, z \in F$ and $y < z$.
2. **(ii) Closure of positives under multiplication:** $xy > 0$ if $x \in F$, $y \in F$, $x > 0$, and $y > 0$.:sidenote[Bergman Q&A (p. 7): rules for negative factors like $x < 0$ and $y < 0 \implies xy > 0$ are omitted here because axioms aim to be minimal; they follow from Proposition 1.18(c) with $z = 0$.]

If $x > 0$, we call $x$ **positive**; if $x < 0$, we call $x$ **negative**.
:::

For example, $\mathbb{Q}$ with its usual arithmetic and order is an ordered field.

:::remark[Intuition: Exclusive Trichotomy, Choosing an Order, and Equivalent Axioms (Silvia Remarks 1.2.2, 1.2.4, 1.2.8)]{#remark-silvia-order}
* **Why trichotomy needs exclusivity (Remark 1.2.2):** Writing $\forall x, y \in S\, [(x = y) \lor (x < y) \lor (y < x)]$ is not enough on its own, because logical $\lor$ is inclusive. Full trichotomy also requires mutual exclusion:
  $$
  \begin{aligned}
  (x = y) &\implies \neg(x < y) \land \neg(y < x), \\
  (x < y) &\implies \neg(x = y) \land \neg(y < x), \\
  (y < x) &\implies \neg(x = y) \land \neg(x < y).
  \end{aligned}
  $$
* **An order is a relation choice (Example 1.2.3 & Remark 1.2.4):** On $S = \{a, b, c\}$, $< \,= \{(a, b), (b, c), (a, c)\}$ defines a strict order. Choosing $(a, b)$ and $(b, c)$ forces $(a, c)$ by transitivity. On finite sets an order is a subset of $S \times S$; on infinite sets like $\mathbb{Q}$, a formula such as $s - r > 0$ selects that subset.
* **Positive products vs. positive monotonicity (Remark 1.2.8):** Definition 1.17(ii) assumes $x > 0 \land y > 0 \implies xy > 0$. Other texts assume positive monotonicity (**OF2**: $y < z \land x > 0 \implies xy < xz$). Given translation invariance (1.17(i)), the two are equivalent: 1.17(ii) comes from **OF2** at $y = 0$, while **OF2** follows from $z - y > 0 \implies x(z - y) > 0$.
:::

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

:::question[Guided Proof Completion: Negative Inversion ($x < y \Rightarrow -y < -x$)]{foldable}
Fill in the four blanks to complete Silvia Excursion 1.2.10 proving that $x < y$ implies $-y < -x$ in any ordered field $F$:

Suppose $x, y \in F$ satisfy $x < y$. By (A5), $-x, -y \in F$ satisfy $-x + x = x + (-x) = 0$ and :cloze[$-y + y = y + (-y) = 0$]{hint="additive inverse property for y"}. By :cloze[Definition 1.17(i)]{hint="translation invariance: add -x to both sides of x < y"}, adding $-x$ gives $0 = x + (-x) < y + (-x)$, that is, :cloze[$0 < y + (-x)$]{hint="simplify x + (-x) to 0"}. Adding $-y$ to both sides yields $0 + (-y) < ($ :cloze[$y + (-x)$]{hint="right-hand side from the previous step"} $) + (-y)$. By (A2) and (A3), the right-hand side simplifies to $(y + (-y)) + (-x) = -x$, so $-y < -x$.
:::

---

## 3. Quick Litmus Test and Obstructions to Ordering

1. **Positivity of squares test:** By Proposition 1.18(d), $1 > 0$ holds in *every* ordered field, and no sum of nonzero squares can equal $0$.:sidenote[Cummings (§1.5) emphasizes that Proposition 1.18(d) is the instant detector for ruling out orders on $\mathbb{C}$ and finite fields.]
2. **Sign-reversal check:** Multiplying an inequality by $x$ preserves $<$ when $x > 0$ and reverses $<$ when $x < 0$.
3. **Reciprocal check (Hypothesis Stress-Test):** Proposition 1.18(e) requires $0 < x < y$ (both positive). If $x < 0 < y$, then $1/x < 0 < 1/y$ instead—the order does not flip!
4. **Converse check on squares:** $x > 0 \implies x^2 > 0$, yet $x^2 > 0$ does **not** imply $x > 0$ (take $x = -2$).

* **Canonical ordered fields:** $\mathbb{Q}$ and $\mathbb{R}$ ([[real-field-existence-theorem]]).
* **Fields that cannot be ordered:** $\mathbb{C}$ cannot be ordered because $i \neq 0$ satisfies $i^2 = -1$, contradicting $i^2 > 0$ and $-1 < 0$.:sidenote[Alcock (§10.6): $\mathbb{C}$ gains algebraic completeness—every polynomial has a root—at the exact price of losing order compatibility.] Likewise, no finite field (such as $\mathbb{Z}/p\mathbb{Z}$) can be ordered, since adding $1 > 0$ repeatedly eventually yields $0 > 0$.

:::question[Learner-Generated Example Challenge]
Explain why $-1 < 2$ does not imply $1/(-1) > 1/2$, identifying the exact hypothesis of Rudin Proposition 1.18(e) that fails.
:::

**30-Second Takeaway:** Two compatibility axioms—translation invariance and positive closure under multiplication—make signs behave predictably and immediately ban $\mathbb{C}$ and finite fields from ever being ordered.

| Structure | Satisfies Field Axioms (1.12) | Admits Compatible Order (1.17) | Has LUB Property (1.10) |
| :--- | :--- | :--- | :--- |
| $\mathbb{Z}$ | No (fails M5) | Order compatible, not a field | Yes (discrete) |
| $\mathbb{Q}$ | Yes | Yes | No (gap at $\sqrt{2}$) |
| $\mathbb{R}$ | Yes | Yes | Yes |
| $\mathbb{C}$ | Yes | No ($i^2 = -1$) | Not applicable |
