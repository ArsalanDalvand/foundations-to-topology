---
uid: MK-E1XF3Q
kind: assertion
subtype: theorem
slug: theorem-irrationality-of-sqrt2
status: canonical
schema_version: 2.0.0
lang: en
title_fa: ۱.۱–۱.۲ — قضیهٔ گنگ بودن جذر دو و فقدان کران گویا
title_en: 1.1–1.2 — Irrationality of sqrt(2) and Gaps in the Rationals
aliases:
  - Irrationality of the Square Root of Two
  - Rudin Example 1.1
slogan_fa: هیچ عدد گویایی با مربع برابر دو وجود ندارد و مجموعه‌های متناظر در گویاها فاقد ماکزیمم و مینیمم‌اند
slogan_en: 'No rational number satisfies $p^2 = 2$, exposing order gaps in $\mathbb{Q}$.'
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
  - rudin-pma-3e#Sec1.1-1.2:p1-2
  - bergman-m104-qa#bqa-02:p2
  - alcock-think-analysis#Sec10.3:p207-209
  - cummings-real-analysis#Sec1.6:p20-21
  - silvia-companion-1999#Sec1.1:p1-10
authors:
  - human:arsalan-dalvand
created: '2026-12-03T22:47:29Z'
updated: '2026-12-03T22:47:29Z'
rel_requires:
  - strategy-reexpressing-negations-and-contradiction
tags:
  - irrationality
  - rational-numbers
  - order-gaps
  - rudin
  - stage1-english
---

:::abstract[Core Message and Intuition]
Analysis needs a number system in which convergent sequences have limits. Rudin opens with a sharp algebraic and order-theoretic diagnosis of $\mathbb{Q}$: no rational number $p$ satisfies $p^2 = 2$, and positive rationals split around $\sqrt{2}$ into two sets with no largest lower rational and no smallest upper rational.
:::

---

## 1. Motivation and Formal Statement (Rudin Example 1.1)

Draw a unit square and measure its diagonal: geometry demands a length whose square is $2$, yet fractions refuse to supply it. Even worse, increasing rational approximations such as $1, 1.4, 1.41, 1.414, \dots$ approach that diagonal from below without ever landing on a rational target.:sidenote[Rudin Definition 1.4 (p. 3) writes rationals as $m/n$ with $m, n \in \mathbb{Z}$ and $n \neq 0$, without requiring lowest terms in the definition itself.]

:::theorem[Irrationality of the Square Root of Two and Rational Order Gaps]{#statement}
Let :hyp[$\mathbb{Q}$ be the set of rational numbers with its usual arithmetic and order]{#H1}, and let :hyp[$A = \{p \in \mathbb{Q} \mid p > 0 \text{ and } p^2 < 2\}$ and $B = \{p \in \mathbb{Q} \mid p > 0 \text{ and } p^2 > 2\}$]{#H2}. Then :goal[the equation $p^2 = 2$ has no solution $p \in \mathbb{Q}$, the set $A$ has no largest element, and the set $B$ has no smallest element]{#G} (Rudin Example 1.1, p. 2).
:::

**In plain terms:** No fraction squares to $2$, and there is no "closest" rational approximation to $\sqrt{2}$ from either side. Whenever you think you have found the best rational in $A$ or $B$, a strictly better rational sits closer to the gap.:sidenote[Alcock (2014, §10.3, pp. 207–209) stresses that irrationals are hard to handle directly, which is why proofs about them typically begin by assuming a rational $m/n$ and forcing a contradiction.]

* **Game Semantics (No Extremes in $A$ or $B$):** Think of the second claim as a two-player game. An **Adversary** picks any rational $p \in A$ (say $p = 1.4142$); the **Prover** replies with $q \in A$ satisfying $p < q$. Symmetrically, if the Adversary picks $p \in B$, the Prover returns $q \in B$ with $q < p$.

---

## 2. Order Gaps in the Rationals (Rudin Remark 1.2)

The sets $A$ and $B$ partition all positive rationals into two nonempty halves, with every member of $A$ strictly less than every member of $B$.

* **What "gaps" means precisely:** As Bergman explains, squaring is continuous and does not "jump" past $2$; instead, as $p$ increases in $\mathbb{Q}$, $p^2$ passes from below $2$ to above $2$ because $\mathbb{Q}$ itself has a missing point.:sidenote[Bergman Q&A (bqa-02): the informal picture of a "gap" is made mathematically exact by saying that $\mathbb{Q}$ fails the least-upper-bound property.]
* **Order density does not prevent gaps:** Between any two rationals $r < s$, their midpoint $(r + s)/2$ is rational and satisfies $r < (r + s)/2 < s$. Yet $\mathbb{Q}$ still contains order gaps such as the split $(A, B)$ at $\sqrt{2}$.
* **Structural diagnosis:** In the language of [[ordered-set-and-least-upper-bound-property]], $A$ is nonempty and bounded above in $\mathbb{Q}$ (every member of $B$ is an upper bound), yet $A$ has no least upper bound in $\mathbb{Q}$.
* **Why $\mathbb{R}$ is needed:** Although $\mathbb{Q}$ satisfies all fifteen field and order axioms, only the real number system $\mathbb{R}$ fills these gaps (see [[real-field-existence-theorem]]).:sidenote[Cummings (2019, §1.6, pp. 20–21) and Silvia (§1.1) highlight that completeness—not arithmetic or order—is what separates $\mathbb{R}$ from $\mathbb{Q}$.]

---

## 3. Triad of Examples and Hypothesis Stress-Test

| Role | Set or Equation in $\mathbb{Q}$ | Behavior | Lesson |
| :--- | :--- | :--- | :--- |
| **Standard** | $A = \{p \in \mathbb{Q} : p > 0,\, p^2 < 2\}$ | Bounded above by $B$; no $\max A$ and no $\sup A$ in $\mathbb{Q}$ | $\mathbb{Q}$ lacks completeness |
| **Boundary** | $A_4 = \{p \in \mathbb{Q} : p > 0,\, p^2 < 4\}$ | No $\max A_4$, yet $\sup A_4 = 2 \in \mathbb{Q}$ exists | Rational boundary fills the cut |
| **Near-Miss** | Midpoint $(r+s)/2$ between any $r < s$ | $\mathbb{Q}$ is order-dense everywhere | Density $\neq$ completeness |

### Hypothesis Stress-Test and Converse Check

| Modification | Does the Conclusion Survive? | Reason |
| :--- | :--- | :--- |
| Replace $2$ with $4$ | Fails | $p = 2 \in \mathbb{Q}$ solves $p^2 = 4$, and $2 = \inf B_4 = \sup A_4$ |
| Replace $2$ with $3$ or $12$ | Survives | No rational squares to $3$ or $12$; corresponding cuts lack extrema |
| Work in $\mathbb{R}$ instead of $\mathbb{Q}$ | Fails for supremum | $p^2 = 2$ has solution $\sqrt{2} \in \mathbb{R}$, so $\sup A = \sqrt{2} \in \mathbb{R}$ |

* **Is the converse true?** If $k \in \mathbb{Q}_{>0}$ has no rational square root, then the cut $(A_k, B_k)$ exposes a gap in $\mathbb{Q}$. Conversely, having a rational root for one equation like $p^2 = 4$ does not make an ordered field complete; completeness requires *every* nonempty bounded-above subset to have a supremum.

---

## 4. Formal Proof

:::proof[Complete Formal Proof]{foldable}
![[proof-irrationality-of-sqrt2]]
:::

:::tip[30-Second Takeaway]
No rational number satisfies $p^2 = 2$, and the rational sets $\{p > 0 : p^2 < 2\}$ and $\{p > 0 : p^2 > 2\}$ have no maximum and no minimum. Even though $\mathbb{Q}$ is dense, this split proves that $\mathbb{Q}$ has order gaps and fails the least-upper-bound property, motivating the construction of $\mathbb{R}$.
:::
