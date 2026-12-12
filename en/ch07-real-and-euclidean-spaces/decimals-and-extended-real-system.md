---
uid: MK-ZESJM9
kind: concept
subtype: structure
slug: decimals-and-extended-real-system
status: canonical
schema_version: 2.0.0
lang: en
title_fa: ۱.۲۲–۱.۲۳ — بسط‌های اعشاری و دستگاه گسترش‌یافتهٔ اعداد حقیقی
title_en: 1.22–1.23 — Decimal Expansions and the Extended Real Number System
aliases:
  - Decimal Expansions
  - Extended Real Number System
  - Rudin 1.22 and 1.23
slogan_fa: نمایش اعشاری اعداد حقیقی مثبت با سوپریمم مجموعه‌های کران‌دار و دستگاه گسترش‌یافتهٔ اعداد حقیقی با دو نماد بی‌نهایت
slogan_en: Representing positive real numbers via suprema of decimal approximations and adjoining positive and negative infinity to form the extended real system
msc_primary: '26A03'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: understand
bloom_knowledge: conceptual
dok: 2
verification_tier: L0_schema
sources:
  - rudin-pma-3e#Sec1.22-1.23:p11-12
  - bergman-m104-qa#bqa-17,18:p11-12
  - tao-analysis1-2023#Sec6.2:p115-118
  - tao-analysis1-2023#Sec5.2:p87-88
  - tao-analysis1-2023#AppB:p287-293
  - silvia-companion-1999#Sec1.3.3:p33-34
  - alcock-think-analysis#Sec10.2:p203-207
authors:
  - human:arsalan-dalvand
created: '2026-12-04T15:10:00Z'
updated: '2026-12-04T15:10:00Z'
rel_requires:
  - real-field-existence-theorem
  - archimedean-property-and-density-of-q
  - ordered-set-and-least-upper-bound-property
tags:
  - decimal-expansion
  - extended-reals
  - supremum
  - real-numbers
  - rudin
  - stage1-english
---

:::abstract[Motivation and Core Intuition]
Real analysis builds $\mathbb{R}$ from the least-upper-bound property rather than infinite digits, yet Rudin 1.22 proves that every positive real number equals the supremum of its finite decimal approximations. Rudin 1.23 then adjoins $+\infty$ and $-\infty$ to $\mathbb{R}$ so that *every* subset has a supremum and infimum, while warning that infinity is not a field number.
:::

---

## 1. Decimal Expansions via Suprema (Rudin 1.22 & Tao App. B)

Wait until *after* proving the Archimedean property to define decimals, and the circularity vanishes: finite decimal sums live in $\mathbb{Q}$, and completeness gives their supremum in $\mathbb{R}$.:sidenote[Bergman Q&A notes that $n_0 \le x < n_0 + 1$ in Rudin 1.22 relies on the Archimedean property (Thm 1.20(a)) to bound $x$ below some integer $n > x$.]

:::definition[Decimal Expansion of a Positive Real Number (Rudin 1.22)]{#def-decimals}
Let $x > 0$ be a real number. Let $n_0$ be the largest integer with $n_0 \le x$. Having chosen $n_0, n_1, \dots, n_{k-1}$, let $n_k$ be the largest integer such that
$$
n_0 + \frac{n_1}{10} + \dots + \frac{n_k}{10^k} \le x.
$$
Let $E$ be the set of these partial rational sums $s_k = n_0 + \frac{n_1}{10} + \dots + \frac{n_k}{10^k}$ ($k \ge 0$). Then $x = \sup E$, and the **decimal expansion** of $x$ is $n_0.n_1 n_2 n_3 \dots$. Conversely, for any infinite decimal $n_0.n_1 n_2 \dots$ ($n_0 \in \mathbb{Z}_{\ge 0}$, $0 \le n_k \le 9$ for $k \ge 1$), the set $E$ is bounded above and represents $\sup E$.
:::

**In plain terms:** Each decimal digit $n_k$ squeezes the rational approximation $s_k$ as close to $x$ from below as $10^{-k}$ allows, leaving no room between $\sup E$ and $x$.

* **Game Semantics ($x = \sup E$):** An **Adversary** picks any $r < x$. Because $10^k(x - r) > 1$ for large $k$ (by [[archimedean-property-and-density-of-q]]), the **Prover** chooses that $k$; maximality of $n_k$ forces $s_k + 10^{-k} > x$, hence $s_k > x - 10^{-k} > r$.

Two structural facts verify the construction:

1. **(a) Digit bounds ($0 \le n_k \le 9$ for $k \ge 1$):** By maximality of $n_{k-1}$, $s_{k-1} + 10^{-(k-1)} > x$. If $n_k \ge 10$, then $s_k \ge s_{k-1} + 10 \cdot 10^{-k} > x$, contradicting $s_k \le x$. Since $s_{k-1} \le x$, $n_k \ge 0$ as well.
2. **(b) Proof that $x = \sup E$:** Every $s_k \le x$, so $\sup E \le x$. If $\sup E < x$, choose $k \ge 1$ with $10^{-k} < x - \sup E$; then $s_k + 10^{-k} < \sup E + (x - \sup E) = x$, contradicting the maximality of $n_k$.

:::remark[Why 0.999... = 1 (Bergman Q&A bqa-17, Tao Sec. 5.2 & App. B)]{foldable}
Students often wonder how $0.999\dots = 1$ reconciles with decimal rules. Both Rudin's supremum framework and Terence Tao's Cauchy-sequence construction (Sec. 5.2, Prop. 5.2.8; App. B, Prop. B.2.3) give the exact same answer from two angles:

* **Greedy rule vs. supremum evaluation (Bergman bqa-17):** Rudin's greedy algorithm picks $1.000\dots$ for $x = 1$, so $0.999\dots$ is never its output. Yet evaluating $0.999\dots$ via the converse rule gives $\sup_{k \ge 1} \sum_{i=1}^k 9 \cdot 10^{-i} = \sup_{k \ge 1} (1 - 10^{-k}) = 1$, since any $r < 1$ is beaten by $1 - 10^{-k}$ once $10^{-k} < 1 - r$.
* **Cauchy-sequence equivalence (Tao Prop. 5.2.8 & Ex. B.2.2–B.2.3):** In Tao's Appendix B (§B.2, pp. 290–293), $0.999\dots$ is the formal limit of $0.9, 0.99, 0.999, \dots$ while $1.000\dots$ is $1, 1, 1, \dots$. Since $\lvert (1 + 10^{-n}) - (1 - 10^{-n}) \rvert = 2 \cdot 10^{-n} \to 0$, the sequences are equivalent and define the exact same real number $1$. In general, terminating decimals have *two* decimal representations, while non-terminating decimals have *one*.
:::

---

## 2. The Extended Real Number System (Rudin 1.23, Tao §6.2, Silvia §1.3.3)

Sometimes a sequence or set grows without any finite bound, and we want a clean notation for $\sup \mathbb{N} = +\infty$.

:::definition[The Extended Real Number System (Rudin 1.23)]{#definition}
The :cloze[extended real number system]{hint="real field R together with the two symbols +infinity and -infinity"} consists of the real field $\mathbb{R}$ ([[real-field-existence-theorem]]) together with two symbols, $+\infty$ and $-\infty$. We preserve the order in $\mathbb{R}$ and define $-\infty < x < +\infty$ for every $x \in \mathbb{R}$. Members of $\mathbb{R}$ are called **finite** when distinguishing them from $+\infty$ and $-\infty$.
:::

With $+\infty$ above every element and $-\infty$ below every element, **every** subset $E \subseteq \mathbb{R}^*$ has a supremum and infimum in $\mathbb{R}^* = \mathbb{R} \cup \{-\infty, +\infty\}$::sidenote[Tao (2023, §6.2, Example 6.2.10, p. 117) pictures a piston sliding left from +infinity until stopped by E (giving sup E) and another sliding right from -infinity (giving inf E). When E is empty, the pistons pass right through each other, yielding sup = -infinity and inf = +infinity.]

* If $E \subseteq \mathbb{R}$ is nonempty and unbounded above in $\mathbb{R}$, then $\sup E = +\infty$; if unbounded below, $\inf E = -\infty$.
* For $E = \emptyset$, every extended real is both an upper bound and a lower bound, so $\sup \emptyset = -\infty$ and $\inf \emptyset = +\infty$.

As Silvia (§1.3.3, pp. 33–34) emphasizes, *"the $+\infty$ and $-\infty$ are useful symbols; they are not numbers."* Consequently, $\mathbb{R}^*$ **does not form a field**. Rudin permits only safe finite-with-infinity operations for $x \in \mathbb{R}$:

1. **(a) Addition and division by $\pm\infty$:** $x + (+\infty) = +\infty$, $x - \infty = -\infty$, and $\frac{x}{+\infty} = \frac{x}{-\infty} = 0$.
2. **(b) Positive scaling ($x > 0$):** $x \cdot (+\infty) = +\infty$ and $x \cdot (-\infty) = -\infty$.
3. **(c) Negative scaling ($x < 0$):** $x \cdot (+\infty) = -\infty$ and $x \cdot (-\infty) = +\infty$.

:::pitfall[Indeterminate Forms and Why Field Axioms Fail (Bergman bqa-18, Tao §6.2)]
Silvia (§1.3.3, p. 34) warns that $+\infty$ is not an additive inverse for $-\infty$: expressions like $+\infty - \infty$, $\frac{\pm\infty}{\pm\infty}$, and $0 \cdot (\pm\infty)$ have no meaning and should never appear in proofs. As Bergman (bqa-18) points out, even more fundamentally than inverses (A5) and (M5), the **closure axioms (A1) and (M1)** fail because $(+\infty) + (-\infty)$ and $0 \cdot (+\infty)$ are undefined. Tao (§6.2, p. 116) goes further and omits $+\infty + x$ entirely because $+\infty + 5 = +\infty + 3$ would break cancellation ($5 \neq 3$).
:::

---

## 3. Triad of Examples, Stress-Test, and Comparison

| Role | Example | Value / Behavior | Lesson |
| :--- | :--- | :--- | :--- |
| **Standard** | $x = 1$ vs $x = 1/3$ | $1 = 1.000\dots = 0.999\dots$; $1/3 = 0.333\dots$ | Terminating decimals have 2 forms; others have 1 |
| **Boundary** | $E = \emptyset$ in $\mathbb{R}^*$ | $\sup \emptyset = -\infty < +\infty = \inf \emptyset$ | Tao's pistons cross when $E$ is empty |
| **Near-Miss** | $+\infty + (-\infty)$ or $1 + (+\infty - \infty)$ | Cancelling $\infty - \infty = 0$ yields $1 = 0$ | $\mathbb{R}^*$ is an ordered set, never a field |

| Expression / Property | Value in $[-\infty, +\infty]$ | Justification / Status |
| :--- | :--- | :--- |
| $x + \infty$ ($x \in \mathbb{R}$) | $+\infty$ | Convention 1.23(a) |
| $x / (-\infty)$ ($x \in \mathbb{R}$) | $0$ | Convention 1.23(a) |
| $(-3) \cdot (-\infty)$ | $+\infty$ | Convention 1.23(c), since $-3 < 0$ |
| $\sup \mathbb{N}$ in $\mathbb{R}$ vs. $[-\infty, +\infty]$ | Fails in $\mathbb{R}$; $+\infty$ in $[-\infty, +\infty]$ | Unbounded above in $\mathbb{R}$ |
| $+\infty + (-\infty)$, $0 \cdot (+\infty)$ | Undefined | Axioms (A1) and (M1) fail (Rudin 1.23; Silvia §1.3.3) |

* **Is the converse true?** Every real number has at least one decimal representation (Tao Thm B.2.2), and every valid decimal sequence determines a unique real number $\sup E$. However, the map from decimal strings to reals is *not* one-to-one: terminating decimals always admit a second representation ending in $\dots 999\dots$.:sidenote[Alcock (2014, §10.2, pp. 203–207) connects repeating decimals to Q and emphasizes that 0.999... is an infinite sequence limit equal to 1, not a number slightly below 1.]

:::question[Learner-Generated Example Challenge]
Give an example of two nonempty subsets $A, B \subseteq \mathbb{R}$ such that $\sup A = +\infty$ and $\inf B = -\infty$, yet the sum set $A + B = \{a + b : a \in A, b \in B\}$ is bounded, and explain how this reflects the undefined nature of $+\infty + (-\infty)$.
:::

:::tip[30-Second Takeaway]
Rudin 1.22 defines decimal expansions of positive reals as $\sup E$ of finite rational partial sums, which shows $0.999\dots = 1$ (matching Tao's Cauchy equivalence). Rudin 1.23 adjoins $+\infty$ and $-\infty$ so every subset—even $\mathbb{N}$ or $\emptyset$—has a supremum and infimum, while leaving $(+\infty) + (-\infty)$ and $0 \cdot (\pm\infty)$ undefined because $\mathbb{R}^*$ is not a field.
:::
