---
uid: MK-928Q1W
kind: proof
subtype: rigorous
slug: proof-complex-schwarz-inequality
status: canonical
schema_version: 2.0.0
lang: en
title_fa: ۱.۳۵ — برهان نامساوی شوارتز برای اعداد مختلط
title_en: 1.35 — Proof of the Complex Schwarz Inequality
aliases:
  - Proof of Rudin Theorem 1.35
  - Proof of Complex Cauchy-Schwarz Inequality
slogan_fa: اثبات نامساوی شوارتز مختلط با تعریف کمیت‌های A و B و C و تجزیه به دو حالت B = 0 و B > 0
slogan_en: Proving the complex Schwarz inequality using A, B, C and splitting into B = 0 and B > 0 via nonnegativity of squared moduli
msc_primary: '26D15'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: analyze
bloom_knowledge: procedural
dok: 4
verification_tier: L0_schema
proof_methods:
  - direct
  - algebraic
sources:
  - rudin-pma-3e#Sec1.35:p15-16
authors:
  - human:arsalan-dalvand
created: '2026-12-04T15:10:00Z'
updated: '2026-12-04T15:10:00Z'
rel_proves:
  - theorem-complex-schwarz-inequality
rel_requires:
  - theorem-complex-schwarz-inequality
  - complex-field-and-modulus
tags:
  - schwarz-inequality
  - complex-numbers
  - direct-proof
  - proof-by-cases
  - rudin
  - stage1-english
---

:::abstract[Proof Roadmap and Motivation]
* **Primary strategy:** Direct algebraic expansion paired with a two-case split ($B = 0$ vs. $B > 0$), following Rudin Theorem 1.35 (pp. 15–16).
* **Three-line roadmap:** Define $A = \sum |a_j|^2$, $B = \sum |b_j|^2$, and $C = \sum a_j \overline{b_j}$ $\leftarrow$ dispose of $B = 0$ directly since every $b_j = 0$ $\leftarrow$ when $B > 0$, expand $\sum |B a_j - C b_j|^2 = B(AB - |C|^2) \ge 0$ and divide by $B$.
* **Motivation:** Forming the combination $B a_j - C b_j$ avoids division by $B$ inside the squared modulus and exhibits the exact error term $B(AB - |C|^2)$.
:::

---

## 1. Interactive Formal Proof (Rudin Theorem 1.35, pp. 15–16)

:::::proof[Proof of the Complex Schwarz Inequality]

::::step[Step 1: Define the Auxiliary Sums A, B, and C]{uses="H1" cites="complex-field-and-modulus"}
Let $a_1, \dots, a_n \in \mathbb{C}$ and $b_1, \dots, b_n \in \mathbb{C}$ ($H1$). Throughout the proof, all sums run over $j = 1, \dots, n$. Put
$$
A = \sum_{j=1}^n |a_j|^2, \qquad B = \sum_{j=1}^n |b_j|^2, \qquad C = \sum_{j=1}^n a_j \overline{b_j}.
$$
By [[complex-field-and-modulus]] (Theorem 1.33(a)), $|a_j| \ge 0$ and $|b_j| \ge 0$ for each $j$, so $A \ge 0$ and $B \ge 0$ are nonnegative real numbers. In particular, $\overline{B} = B$.
::::

::::step[Step 2: Handle the Degenerate Case B = 0]{uses="H1" cites="complex-field-and-modulus"}
Suppose first that $B = 0$. Since $|b_j|^2 \ge 0$ for every $j \in \{1, \dots, n\}$ and $\sum_{j=1}^n |b_j|^2 = 0$, we must have $|b_j|^2 = 0$, hence $|b_j| = 0$ for every $j$. By Theorem 1.33(a) of [[complex-field-and-modulus]], this forces $b_1 = \dots = b_n = 0$, so $\overline{b_j} = 0$ for all $j$. Therefore
$$
|C|^2 = \left|\sum_{j=1}^n a_j \overline{b_j}\right|^2 = |0|^2 = 0 \le A \cdot 0 = AB,
$$
establishing the inequality when $B = 0$.
::::

::::step[Step 3: Expand the Nonnegative Sum When B > 0]{uses="H1" cites="complex-field-and-modulus"}
Assume now that $B > 0$. By Definition 1.32 ($|z|^2 = z\overline{z}$) and Theorem 1.31 of [[complex-field-and-modulus]] (linearity and multiplicativity of conjugation, together with $\overline{B} = B$ and $\overline{a_j\overline{b_j}} = \overline{a_j}b_j$), we expand:
$$
\begin{aligned}
\sum_{j=1}^n |B a_j - C b_j|^2 &= \sum_{j=1}^n (B a_j - C b_j)\overline{(B a_j - C b_j)} \\
&= \sum_{j=1}^n (B a_j - C b_j)(B \overline{a_j} - \overline{C}\,\overline{b_j}) \\
&= B^2 \sum_{j=1}^n |a_j|^2 - B \overline{C} \sum_{j=1}^n a_j \overline{b_j} - B C \sum_{j=1}^n \overline{a_j} b_j + |C|^2 \sum_{j=1}^n |b_j|^2 \\
&= B^2 A - B \overline{C} C - B C \overline{C} + |C|^2 B \\
&= B^2 A - 2B|C|^2 + B|C|^2 \\
&= B^2 A - B|C|^2 = B(AB - |C|^2).
\end{aligned}
$$

:::warrant[Why does the third sum collapse to C-conjugate?]
By Theorem 1.31(a)–(b) of [[complex-field-and-modulus]] and $\overline{\overline{b_j}} = b_j$, we have $\sum_{j=1}^n \overline{a_j} b_j = \sum_{j=1}^n \overline{a_j \overline{b_j}} = \overline{\sum_{j=1}^n a_j \overline{b_j}} = \overline{C}$. Moreover, $C\overline{C} = \overline{C}C = |C|^2$.
:::
::::

::::step[Step 4: Deduce AB - |C|^2 >= 0 from Nonnegativity]{uses="H1" cites="ordered-field-and-order-props" proves="G"}
For each $j \in \{1, \dots, n\}$, $|B a_j - C b_j| \ge 0$, so $|B a_j - C b_j|^2 \ge 0$. Hence the sum is nonnegative:
$$
B(AB - |C|^2) = \sum_{j=1}^n |B a_j - C b_j|^2 \ge 0.
$$
Because $B > 0$, multiplying both sides by $1/B > 0$ (Proposition 1.18(b),(e) in [[ordered-field-and-order-props]]) yields
$$
AB - |C|^2 \ge 0,
$$
that is,
$$
\left|\sum_{j=1}^n a_j \overline{b_j}\right|^2 = |C|^2 \le AB = \sum_{j=1}^n |a_j|^2 \sum_{j=1}^n |b_j|^2,
$$
which completes the proof ($G$). $\blacksquare$
::::

::::step[Distractor: Omit the Conjugation Inside the Squared Expression]{distractor reason="For a general complex number z, z^2 is complex-valued and need not be real or nonnegative; one must expand |z|^2 = z * conjugate(z) rather than z^2, and one cannot divide B(AB - |C|^2) >= 0 by B without first treating B = 0 separately."}
Expand $\sum_{j=1}^n (B a_j - C b_j)^2 \ge 0$ without taking complex conjugates, or divide $B(AB - |C|^2) \ge 0$ by $B$ without checking whether $B = 0$.
::::

:::::

---

* **Nature of proof:** Direct algebraic identity combined with an exhaustive two-case split ($B = 0$ vs. $B > 0$).
