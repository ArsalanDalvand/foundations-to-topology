---
uid: MK-ZSJZYQ
kind: concept
subtype: structure
slug: dedekind-cuts-construction-of-r
status: canonical
schema_version: 2.0.0
lang: en
title_fa: ضمیمهٔ ۱ — ساخت اعداد حقیقی با بریدگی‌های ددکیند
title_en: 1.App — Construction of the Real Numbers via Dedekind Cuts
aliases:
  - Dedekind Cuts
  - Rudin Chapter 1 Appendix
  - Construction of R from Q
slogan_fa: ساخت صریح میدان مرتب کامل اعداد حقیقی از روی اعداد گویا در نُه گام به روش ددکیند
slogan_en: Explicit nine-step construction of the complete ordered field R from Q using Dedekind cuts
msc_primary: '26A03'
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
  - rudin-pma-3e#Ch1-Appendix:p17-21
  - bergman-m104-qa#bqa-23,24,25,26:p17-21
  - cummings-real-analysis#AppA.5:p323-324
  - su-real-analysis-lectures#Lec03-04
  - tao-analysis1-2023#Sec5.1-5.3:p82-95
authors:
  - human:arsalan-dalvand
created: '2026-12-04T15:10:00Z'
updated: '2026-12-04T15:10:00Z'
rel_requires:
  - real-field-existence-theorem
  - ordered-set-and-least-upper-bound-property
  - field-axioms-and-arithmetic-props
  - ordered-field-and-order-props
tags:
  - dedekind-cuts
  - real-numbers
  - completeness
  - ordered-field
  - rudin
  - stage1-english
---

:::abstract[Motivation and Core Intuition]
Theorem 1.19 ([[real-field-existence-theorem]]) asserts that there exists a complete ordered field $\mathbb{R}$ containing $\mathbb{Q}$. Rather than assuming $\mathbb{R}$ by fiat, Rudin's Chapter 1 Appendix (pp. 17–21) builds $\mathbb{R}$ explicitly from $\mathbb{Q}$ in nine steps: each real number is a downward-closed subset of $\mathbb{Q}$ without a largest element—a **Dedekind cut**—turning suprema into simple set unions.
:::

---

## 1. Motivation, Cuts, Order, and Completeness (Steps 1–3)

In [[theorem-irrationality-of-sqrt2]], $\mathbb{Q}$ is order-dense (between $p$ and $q$ sits $(p+q)/2$), yet still has gaps. As Bergman (bqa-26) notes, a bounded set $A \subseteq \mathbb{Q}$ can lack a supremum while its upper bounds $B$ lack an infimum; closing $A$ downward creates a single object sitting directly inside that gap.:sidenote[Throughout this construction, p, q, r, s, t denote rational numbers in Q, while alpha, beta, gamma, delta denote cuts in R.]

:::definition[Dedekind Cut (Rudin Appendix, Step 1)]{#def-dedekind-cut}
A :cloze[cut]{hint="nonempty proper downward-closed subset of Q with no largest element"} (or **Dedekind cut**) is a subset $\alpha \subseteq \mathbb{Q}$ satisfying three axioms:
* **(I)** $\alpha$ is nonempty, and $\alpha \neq \mathbb{Q}$.
* **(II)** If $p \in \alpha$, $q \in \mathbb{Q}$, and $q < p$, then $q \in \alpha$.
* **(III)** If $p \in \alpha$, then $p < r$ for some $r \in \alpha$ *(so $\alpha$ has no largest element)*.

Let $\mathbb{R}$ denote the set of all cuts.
:::

**In plain terms:** Identify each real number $x$ with the infinite open left ray $(-\infty, x) \cap \mathbb{Q}$ of all rational numbers strictly below it. By axiom **(II)**, whenever $p \in \alpha$ and $q \notin \alpha$ we must have $p < q$, and if $r \notin \alpha$ with $r < s$ then $s \notin \alpha$.

* **Game Semantics (No Maximum in (III) and Supremum in Step 3):** For axiom (III), if an **Adversary** picks any rational $p \in \alpha$, the **Prover** produces $r \in \alpha$ with $p < r$. For $\gamma = \sup A$ in Step 3, if the Adversary picks $\delta < \gamma$, the Prover finds $s \in \gamma \setminus \delta$, locates $\alpha \in A$ containing $s$, and proves $\delta < \alpha$.

### Step 2: Order on $\mathbb{R}$

Define $\alpha < \beta$ to mean $\alpha$ is a **proper subset** of $\beta$ ($\alpha \subsetneq \beta$). We verify the axioms of an ordered set ([[ordered-set-and-least-upper-bound-property]]):

* **Transitivity:** If $\alpha \subsetneq \beta$ and $\beta \subsetneq \gamma$, then $\alpha \subsetneq \gamma$, so $\alpha < \gamma$.
* **Trichotomy:** The relations $\alpha \subsetneq \beta$, $\alpha = \beta$, and $\beta \subsetneq \alpha$ are mutually exclusive. If $\alpha \not< \beta$ and $\alpha \neq \beta$, pick $p \in \alpha \setminus \beta$. For any $q \in \beta$, property (II) for $\beta$ forces $q < p$, so property (II) for $\alpha$ gives $q \in \alpha$. Thus $\beta \subsetneq \alpha$, i.e., $\beta < \alpha$.

### Step 3: Least-Upper-Bound Property of $\mathbb{R}$

Let $A \subseteq \mathbb{R}$ be nonempty and bounded above by $\beta \in \mathbb{R}$. Define $\gamma$ as the union of all cuts in $A$:
$$
\gamma = \bigcup_{\alpha \in A} \alpha = \{p \in \mathbb{Q} : p \in \alpha \text{ for some } \alpha \in A\}.
$$

* **Why $\gamma \in \mathbb{R}$:** Pick $\alpha_0 \in A$; since $\emptyset \neq \alpha_0 \subseteq \gamma \subseteq \beta \neq \mathbb{Q}$, (I) holds. If $p \in \gamma$, then $p \in \alpha_1$ for some $\alpha_1 \in A$; any $q < p$ lies in $\alpha_1 \subseteq \gamma$ (giving (II)), and some $r > p$ in $\alpha_1$ lies in $\gamma$ (giving (III)).
* **Why $\gamma = \sup A$:** Every $\alpha \in A$ satisfies $\alpha \subseteq \gamma$, so $\gamma$ is an upper bound. If $\delta < \gamma$, pick $s \in \gamma \setminus \delta$; then $s \in \alpha$ for some $\alpha \in A$, so $\delta < \alpha$ and $\delta$ is not an upper bound of $A$.:sidenote[Bergman Q&A (bqa-23): each cut is a set of rationals acting as one real number, so sup A is the single cut formed by their union. For inf A, taking the intersection of cuts in A almost works, except one must discard its largest element if one exists.]

---

## 2. Dedekind Cuts vs. Tao Ch. 5 Cauchy Sequences

Rudin (Dedekind cuts) and Terence Tao (Ch. 5, §§5.1–5.3, pp. 82–95; Cantor's Cauchy sequences) published equivalent constructions in **1872**, trading off where the hard work lives:

| Feature | Rudin: Dedekind Cuts (Ch. 1 App.) | Tao / Cantor: Cauchy Sequences (Tao Ch. 5) |
| :--- | :--- | :--- |
| **What is a real number?** | A downward-closed subset $\alpha \subsetneq \mathbb{Q}$ with no max | An equivalence class $\operatorname{LIM}_{n\to\infty} a_n$ of rational Cauchy sequences |
| **Order & Completeness** | Effortless: $\alpha < \beta \iff \alpha \subsetneq \beta$, and $\sup A = \bigcup_{\alpha \in A} \alpha$ | Needs work: define positivity via sequences bounded away from $0$ |
| **Arithmetic ($+$, $\times$, $-$)** | Casework-heavy: $-\alpha$ and $\alpha\beta$ need care with boundaries | Effortless: termwise $(a_n) + (b_n)$ and $(a_n)(b_n)$ |
| **Generalization** | Requires a total order; stops at $\mathbb{R}$ | Generalizes to *any* metric space ($\mathbb{C}$, $\mathbb{R}^k$, $C([0,1])$) |

---

## 3. Addition and Multiplication of Cuts (Steps 4–7)

### Step 4: Addition and Axioms (A1)–(A5)

For cuts $\alpha, \beta \in \mathbb{R}$, define
$$
\alpha + \beta = \{r + s : r \in \alpha,\, s \in \beta\}, \qquad 0^* = \{q \in \mathbb{Q} : q < 0\}.
$$
Notice $0^* \in \mathbb{R}$ ($-1 \in 0^*$, $0 \notin 0^*$, downward-closed, and $p < p/2 < 0$).

* **(A1) Closure:** Pick $r' \notin \alpha$ and $s' \notin \beta$; every $r \in \alpha, s \in \beta$ satisfies $r + s < r' + s'$, so $r' + s' \notin \alpha + \beta$ (giving (I)). If $q < r + s$, then $q - s < r$ lies in $\alpha$, so $q = (q - s) + s \in \alpha + \beta$ (giving (II)). Picking $t \in \alpha$ with $t > r$ gives $r + s < t + s \in \alpha + \beta$ (giving (III)).
* **(A2)–(A3) Commutativity & Associativity:** Inherited directly from $+$ in $\mathbb{Q}$.
* **(A4) Additive identity ($\alpha + 0^* = \alpha$):** If $r \in \alpha$ and $s < 0$, then $r + s < r$ lies in $\alpha$. Conversely, for $p \in \alpha$, pick $r \in \alpha$ with $r > p$; then $p - r \in 0^*$ and $p = r + (p - r) \in \alpha + 0^*$.
* **(A5) Additive inverse:** Fix $\alpha \in \mathbb{R}$ and define
  $$
  \beta = \{p \in \mathbb{Q} : \exists r \in \mathbb{Q},\, r > 0 \text{ with } -p - r \notin \alpha\}.
  $$
  Why the safety margin $r > 0$? As Bergman (bqa-24) explains, if $\mathbb{Q} \setminus \alpha$ happens to have a least element $q_0$ (as happens for rational cuts), plain negation would keep $-q_0$ as a forbidden maximum. Requiring $-p - r \notin \alpha$ strips $-q_0$ uniformly without splitting into cases, and $t = p + r/2 > p$ satisfies $-t - r/2 = -p - r \notin \alpha$ for (III).:sidenote[To prove alpha + beta = 0*, take v in 0*, set w = -v/2 > 0, and use the elementary Archimedean property of Q to find an integer n with nw in alpha and (n+1)w not in alpha; then p = -(n+2)w lies in beta and v = nw + p.]

### Step 5: Order Compatibility of Addition

By (A1)–(A5), cancellation ([[field-axioms-and-arithmetic-props]]) holds in $\mathbb{R}$. If $\beta < \gamma$, then $\beta \subsetneq \gamma$ implies $\alpha + \beta \subseteq \alpha + \gamma$; equality is ruled out by cancellation, so $\alpha + \beta < \alpha + \gamma$. In particular, $\alpha > 0^* \iff -\alpha < 0^*$.

### Step 6: Multiplication on $\mathbb{R}^+$

Let $\mathbb{R}^+ = \{\alpha \in \mathbb{R} : \alpha > 0^*\}$. For $\alpha, \beta \in \mathbb{R}^+$, define
$$
\begin{aligned}
\alpha\beta &= \{p \in \mathbb{Q} : p < rs \text{ for some } r \in \alpha,\, s \in \beta \text{ with } r > 0,\, s > 0\}, \\
1^* &= \{q \in \mathbb{Q} : q < 1\}.
\end{aligned}
$$
As Bergman (bqa-25) notes, multiplying arbitrary elements of $\alpha$ and $\beta$ fails because large negatives multiply into huge positives, while restricting to nonnegative elements breaks on $0^*$ (which has no positive elements). Defining $p < rs$ for positive $r, s$ automatically sweeps in $0$ and all negative rationals cleanly. Axioms (M1)–(M5) and (D) on $\mathbb{R}^+$ mirror Step 4.:sidenote[For (M5) on alpha in R+, set alpha^{-1} = {p in Q : p <= 0} union {p > 0 : exists r > 0 with (p+r)^{-1} not in alpha}.]

### Step 7: Multiplication on All of $\mathbb{R}$ and Distributivity

Extend multiplication to all $\alpha, \beta \in \mathbb{R}$ by $\alpha 0^* = 0^* \alpha = 0^*$ and sign rules:
$$
\alpha\beta = \begin{cases}
(-\alpha)(-\beta) & \text{if } \alpha < 0^*,\, \beta < 0^*, \\
-[(-\alpha)\beta] & \text{if } \alpha < 0^*,\, \beta > 0^*, \\
-[\alpha(-\beta)] & \text{if } \alpha > 0^*,\, \beta < 0^*.
\end{cases}
$$
Since $1^* > 0^*$, we have $1^* \neq 0^*$. Axioms (M1)–(M5) follow from Step 6 and $-(-\gamma) = \gamma$. Distributivity $\alpha(\beta + \gamma) = \alpha\beta + \alpha\gamma$ follows by checking sign cases (for example, if $\alpha > 0^*$, $\beta < 0^*$, and $\beta + \gamma > 0^*$, write $\gamma = (\beta + \gamma) + (-\beta)$ so all terms lie in $\mathbb{R}^+$).

---

## 4. Embedding the Rational Field (Steps 8–9) and Triad of Examples

### Step 8: Rational Cuts $r^*$

For each $r \in \mathbb{Q}$, define $r^* = \{p \in \mathbb{Q} : p < r\}$. Each $r^* \in \mathbb{R}$, and:
* **(a)** $r^* + s^* = (r + s)^*$;
* **(b)** $r^* s^* = (rs)^*$;
* **(c)** $r^* < s^*$ if and only if $r < s$.

:::proof[Proof of Rational Cut Identities (Step 8)]{foldable}
**(a)** If $p \in r^* + s^*$, then $p = u + v < r + s$, so $p \in (r + s)^*$. Conversely, if $p < r + s$, put $t = (r + s - p)/2 > 0$; then $r - t \in r^*$, $s - t \in s^*$, and $(r - t) + (s - t) = p$.

**(b)** For $r, s > 0$, $p \in r^* s^*$ gives $p < uv < rs$, so $p \in (rs)^*$. Conversely, if $0 < p < rs$, choose $u \in \mathbb{Q}$ between $p/s$ and $r$, then $v \in \mathbb{Q}$ between $p/u$ and $s$; then $u \in r^*$, $v \in s^*$, and $p < uv$, while all $p \le 0$ lie in both sets. Sign cases cover all $r, s \in \mathbb{Q}$.

**(c)** If $r < s$, then $r \in s^* \setminus r^*$ and $r^* \subseteq s^*$, so $r^* < s^*$. Conversely, if $r^* < s^*$, pick $p \in s^* \setminus r^*$; then $r \le p < s$, so $r < s$. $\blacksquare$
:::

### Step 9: Isomorphism with $\mathbb{Q}^*$ and Uniqueness

The map $r \mapsto r^*$ embeds $\mathbb{Q}$ onto $\mathbb{Q}^* = \{r^* : r \in \mathbb{Q}\} \subseteq \mathbb{R}$ as an order-preserving subfield, completing the proof of Theorem 1.19 ([[real-field-existence-theorem]]). Any two complete ordered fields are isomorphic, so $\mathbb{R}$ is unique up to isomorphism.

### Triad of Examples and Hypothesis Stress-Test

| Role | Subset of $\mathbb{Q}$ | Valid Cut? | Meaning / Diagnosis |
| :--- | :--- | :--- | :--- |
| **Standard (Irrational)** | $\alpha = \{q \in \mathbb{Q} : q \le 0 \text{ or } (q > 0,\, q^2 < 2)\}$ | Yes | Represents $\sqrt{2} \in \mathbb{R}$ despite $\sqrt{2} \notin \mathbb{Q}$ |
| **Boundary (Rational)** | $0^* = \{q \in \mathbb{Q} : q < 0\}$ | Yes | Represents $0 \in \mathbb{R}$; $0$ itself is excluded by (III) |
| **Near-Miss (Fails (III))** | $S = \{q \in \mathbb{Q} : q \le 1\}$ | No | Has largest element $1$, duplicating $1^*$ if allowed |

| Dropped Cut Axiom | Counterexample | What Breaks? |
| :--- | :--- | :--- |
| Drop (I) ($\alpha \neq \emptyset, \mathbb{Q}$) | $\alpha = \emptyset$ or $\alpha = \mathbb{Q}$ | Would add $-\infty$ and $+\infty$, breaking field axioms |
| Drop (II) (downward closed) | $\alpha = (0, 1) \cap \mathbb{Q}$ | Subset inclusion $\subsetneq$ fails trichotomy (order breaks) |
| Drop (III) (no largest element) | $S = \{q \in \mathbb{Q} : q \le 1\}$ | Both $1^*$ and $S$ would represent $1$, breaking $r \mapsto r^*$ |

* **Is the converse true?** Every Dedekind cut corresponds to a unique real number $x \in \mathbb{R}$, and conversely every real number $x$ corresponds to a unique cut $\alpha_x = \{q \in \mathbb{Q} : q < x\}$.

:::question[Learner-Generated Example Challenge]
Verify that the set $\alpha = \{q \in \mathbb{Q} : q \le 0 \text{ or } (q > 0 \text{ and } q^2 < 2)\}$ satisfies cut axioms (I), (II), and (III), and explain what real number $\alpha$ represents in $\mathbb{R}$ even though $\sqrt{2} \notin \mathbb{Q}$.
:::

:::tip[30-Second Takeaway]
Dedekind cuts model each real number as its downward-closed open left ray of rationals, making order ($\subsetneq$) and suprema ($\bigcup \alpha$) effortless while pushing technical effort into $-\alpha$ and multiplication. Unlike Tao's Ch. 5 Cauchy sequences (which generalize to all metric spaces), Dedekind cuts exploit the linear order of $\mathbb{Q}$ directly to prove Theorem 1.19.
:::
