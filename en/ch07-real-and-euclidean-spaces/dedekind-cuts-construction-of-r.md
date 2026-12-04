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
Theorem 1.19 ([[real-field-existence-theorem]]) asserts that there exists an ordered field $\mathbb{R}$ with the least-upper-bound property containing $\mathbb{Q}$ as a subfield. Rather than taking $\mathbb{R}$ as an unexplained axiom, Rudin's Chapter 1 Appendix (pp. 17–21) constructs $\mathbb{R}$ directly from $\mathbb{Q}$ in nine steps: each real number is defined as a downward-closed subset of $\mathbb{Q}$ without a largest element—a **Dedekind cut**—so that suprema reduce simply to set unions.
:::

---

## 1. Cuts, Order, and Completeness (Steps 1–3)

Throughout the construction, $p, q, r, s, t, \dots$ denote rational numbers in $\mathbb{Q}$, and $\alpha, \beta, \gamma, \delta, \dots$ denote cuts.

:::definition[Dedekind Cut (Rudin Appendix, Step 1)]{#def-dedekind-cut}
A :cloze[cut]{hint="nonempty proper downward-closed subset of Q with no largest element"} (or **Dedekind cut**) is any set $\alpha \subseteq \mathbb{Q}$ satisfying the following three properties:
* **(I)** $\alpha$ is not empty, and $\alpha \neq \mathbb{Q}$.
* **(II)** If $p \in \alpha$, $q \in \mathbb{Q}$, and $q < p$, then $q \in \alpha$.
* **(III)** If $p \in \alpha$, then $p < r$ for some $r \in \alpha$ *(that is, $\alpha$ has no largest member)*.

Let $\mathbb{R}$ denote the set of all cuts.
:::

Property **(II)** immediately yields two comparison rules for any cut $\alpha$:
1. If $p \in \alpha$ and $q \notin \alpha$, then $p < q$ (since $q \le p$ would force $q \in \alpha$ by (II)).
2. If $r \notin \alpha$ and $r < s$, then $s \notin \alpha$ (since $s \in \alpha$ would force $r \in \alpha$ by (II)).

### Step 2: Order on $\mathbb{R}$

Define $\alpha < \beta$ to mean that $\alpha$ is a **proper subset** of $\beta$ ($\alpha \subsetneq \beta$). We check the two requirements of an ordered set ([[ordered-set-and-least-upper-bound-property]]):
* **Transitivity:** If $\alpha < \beta$ and $\beta < \gamma$, then $\alpha \subsetneq \beta \subsetneq \gamma$, so $\alpha \subsetneq \gamma$, i.e., $\alpha < \gamma$.
* **Trichotomy:** Because $\alpha \subsetneq \beta$, $\alpha = \beta$, and $\beta \subsetneq \alpha$ are mutually exclusive, at most one holds. To show that at least one holds, assume $\alpha \not< \beta$ and $\alpha \neq \beta$. Then $\alpha$ is not a subset of $\beta$, so there exists $p \in \alpha$ with $p \notin \beta$. For every $q \in \beta$, since $p \notin \beta$, property (II) for $\beta$ forces $q < p$; because $p \in \alpha$, property (II) for $\alpha$ gives $q \in \alpha$. Thus $\beta \subseteq \alpha$. Since $\beta \neq \alpha$, we conclude $\beta < \alpha$.

Hence $\mathbb{R}$ is an ordered set.

### Step 3: Least-Upper-Bound Property of $\mathbb{R}$

Let $A$ be a nonempty subset of $\mathbb{R}$, and suppose $\beta \in \mathbb{R}$ is an upper bound of $A$. Define $\gamma$ to be the union of all cuts in $A$:
$$
\gamma = \bigcup_{\alpha \in A} \alpha = \{p \in \mathbb{Q} : p \in \alpha \text{ for some } \alpha \in A\}.
$$
We verify that $\gamma \in \mathbb{R}$ and $\gamma = \sup A$:
1. **Property (I):** Since $A \neq \emptyset$, there exists $\alpha_0 \in A$. Because $\alpha_0$ is nonempty and $\alpha_0 \subseteq \gamma$, $\gamma$ is nonempty. Since $\alpha \subseteq \beta$ for every $\alpha \in A$, we have $\gamma \subseteq \beta$; because $\beta \neq \mathbb{Q}$, it follows that $\gamma \neq \mathbb{Q}$.
2. **Property (II):** If $p \in \gamma$, then $p \in \alpha_1$ for some $\alpha_1 \in A$. For any $q \in \mathbb{Q}$ with $q < p$, we have $q \in \alpha_1 \subseteq \gamma$.
3. **Property (III):** With $p \in \alpha_1$ as above, property (III) for $\alpha_1$ provides $r \in \alpha_1$ with $r > p$; then $r \in \gamma$. Thus $\gamma \in \mathbb{R}$.
4. **Supremum verification:** For every $\alpha \in A$, $\alpha \subseteq \gamma$, so $\alpha \le \gamma$ and $\gamma$ is an upper bound of $A$. If $\delta \in \mathbb{R}$ satisfies $\delta < \gamma$, then $\delta \subsetneq \gamma$, so there exists $s \in \gamma$ with $s \notin \delta$. Since $s \in \gamma$, $s \in \alpha$ for some $\alpha \in A$; hence $\alpha \not\subseteq \delta$, which by trichotomy means $\delta < \alpha$. Therefore $\delta$ is not an upper bound of $A$, proving $\gamma = \sup A$.

---

## 2. Addition and Multiplication of Cuts (Steps 4–7)

### Step 4: Addition and Axioms (A1)–(A5)

For $\alpha, \beta \in \mathbb{R}$, define
$$
\begin{aligned}
\alpha + \beta &= \{r + s : r \in \alpha,\, s \in \beta\}, \\
0^* &= \{q \in \mathbb{Q} : q < 0\}.
\end{aligned}
$$
Note that $0^*$ is a cut: $-1 \in 0^*$ and $0 \notin 0^*$ give (I); $q < p < 0 \implies q < 0$ gives (II); and $p < p/2 < 0$ gives (III). We verify the addition axioms of [[field-axioms-and-arithmetic-props]] with $0^*$ as the additive identity:

* **(A1) Closure ($\alpha + \beta \in \mathbb{R}$):** Since $\alpha$ and $\beta$ are nonempty, $\alpha + \beta$ is nonempty. Choose $r' \notin \alpha$ and $s' \notin \beta$; for all $r \in \alpha$ and $s \in \beta$, we have $r < r'$ and $s < s'$, so $r + s < r' + s'$. Thus $r' + s' \notin \alpha + \beta$, proving (I). Next, if $p = r + s \in \alpha + \beta$ (with $r \in \alpha, s \in \beta$) and $q < p$, then $q - s < r$, so $q - s \in \alpha$ and $q = (q - s) + s \in \alpha + \beta$, proving (II). Choosing $t \in \alpha$ with $t > r$ gives $p < t + s \in \alpha + \beta$, proving (III).
* **(A2) Commutativity:** Since $r + s = s + r$ in $\mathbb{Q}$, $\alpha + \beta = \{r + s : r \in \alpha, s \in \beta\} = \{s + r : s \in \beta, r \in \alpha\} = \beta + \alpha$.
* **(A3) Associativity:** Both $(\alpha + \beta) + \gamma$ and $\alpha + (\beta + \gamma)$ equal $\{r + s + t : r \in \alpha, s \in \beta, t \in \gamma\}$ by associativity in $\mathbb{Q}$.
* **(A4) Additive identity ($\alpha + 0^* = \alpha$):** If $r \in \alpha$ and $s \in 0^*$, then $s < 0$, so $r + s < r$ and hence $r + s \in \alpha$; thus $\alpha + 0^* \subseteq \alpha$. Conversely, given $p \in \alpha$, choose $r \in \alpha$ with $r > p$; then $p - r < 0$, so $p - r \in 0^*$ and $p = r + (p - r) \in \alpha + 0^*$. Hence $\alpha + 0^* = \alpha$.
* **(A5) Additive inverse:** Fix $\alpha \in \mathbb{R}$ and define
  $$
  \begin{aligned}
  \beta = \{p \in \mathbb{Q} :\; &\text{there exists } r \in \mathbb{Q},\, r > 0, \\
  &\text{such that } -p - r \notin \alpha\}.
  \end{aligned}
  $$
  *To see $\beta \in \mathbb{R}$:* Pick $s \notin \alpha$ and set $p = -s - 1$; then $-p - 1 = s \notin \alpha$, so $p \in \beta$ ($\beta \neq \emptyset$). If $q \in \alpha$, then $-(-q) - r = q - r < q$ gives $q - r \in \alpha$ for every $r > 0$, so $-q \notin \beta$ ($\beta \neq \mathbb{Q}$). If $p \in \beta$ with $-p - r \notin \alpha$ ($r > 0$) and $q < p$, then $-q - r > -p - r \notin \alpha$, so $-q - r \notin \alpha$ and $q \in \beta$ (giving (II)). Putting $t = p + r/2 > p$ yields $-t - r/2 = -p - r \notin \alpha$, so $t \in \beta$ (giving (III)).
  
  *To see $\alpha + \beta = 0^*$:* If $r \in \alpha$ and $s \in \beta$, there exists $\delta > 0$ with $-s - \delta \notin \alpha$, so $-s \notin \alpha$ as well; hence $r < -s$, giving $r + s < 0$ and $\alpha + \beta \subseteq 0^*$. Conversely, pick $v \in 0^*$ and put $w = -v/2 > 0$. By the Archimedean property of $\mathbb{Q}$ (elementary for rationals: if $w = a/b$ with $a, b \in \mathbb{N}$ and $p_0 \in \alpha$, $q_0 \notin \alpha$, integer multiples $nw$ eventually exceed $q_0$ and fall below $p_0$), there exists an integer $n \in \mathbb{Z}$ such that $nw \in \alpha$ and $(n + 1)w \notin \alpha$. Setting $p = -(n + 2)w$, we have $-p - w = (n + 1)w \notin \alpha$, so $p \in \beta$, and $v = nw + p \in \alpha + \beta$. Thus $0^* \subseteq \alpha + \beta$, so $\alpha + \beta = 0^*$. We denote this cut $\beta$ by $-\alpha$.

### Step 5: Order Compatibility of Addition

Because Axioms (A1)–(A5) hold, Proposition 1.14 (cancellation) of [[field-axioms-and-arithmetic-props]] holds in $\mathbb{R}$. If $\alpha, \beta, \gamma \in \mathbb{R}$ and $\beta < \gamma$, then $\beta \subsetneq \gamma$ implies $\alpha + \beta \subseteq \alpha + \gamma$. Equality $\alpha + \beta = \alpha + \gamma$ would force $\beta = \gamma$ by cancellation; hence $\alpha + \beta \subsetneq \alpha + \gamma$, i.e., $\alpha + \beta < \alpha + \gamma$. This establishes Axiom (i) of [[ordered-field-and-order-props]]. In particular, $\alpha > 0^*$ if and only if $-\alpha < 0^*$.

### Step 6: Multiplication on $\mathbb{R}^+$

Let $\mathbb{R}^+ = \{\alpha \in \mathbb{R} : \alpha > 0^*\}$. For $\alpha, \beta \in \mathbb{R}^+$, define
$$
\begin{aligned}
\alpha\beta = \{p \in \mathbb{Q} :\; &p < rs \text{ for some } r \in \alpha,\, s \in \beta \\
&\text{with } r > 0,\, s > 0\},
\end{aligned}
$$
and define $1^* = \{q \in \mathbb{Q} : q < 1\}$. Note that $\alpha\beta \in \mathbb{R}^+$ (all negative rationals lie in $\alpha\beta$ since $rs > 0$, while $r's' \notin \alpha\beta$ for any $r' \notin \alpha, s' \notin \beta$ since $r, s > 0$ implies $rs < r's'$), so Axiom (ii) of [[ordered-field-and-order-props]] holds on $\mathbb{R}^+$. Checking (M1)–(M5) and (D) on $\mathbb{R}^+$ with $1^*$ in the role of $1$ mirrors Step 4 (for (M5) on $\alpha \in \mathbb{R}^+$, one sets $\alpha^{-1} = \{p \in \mathbb{Q} : p \le 0\} \cup \{p > 0 : \exists r > 0 \text{ with } (p+r)^{-1} \notin \alpha\}$).

### Step 7: Multiplication on All of $\mathbb{R}$ and Distributivity

We extend multiplication to all $\alpha, \beta \in \mathbb{R}$ by setting $\alpha 0^* = 0^* \alpha = 0^*$ and
$$
\alpha\beta = \begin{cases}
(-\alpha)(-\beta) & \text{if } \alpha < 0^*,\, \beta < 0^*, \\
-[(-\alpha)\beta] & \text{if } \alpha < 0^*,\, \beta > 0^*, \\
-[\alpha(-\beta)] & \text{if } \alpha > 0^*,\, \beta < 0^*,
\end{cases}
$$
where the products on the right are already defined in Step 6. Since $1^* > 0^*$, we have $1^* \neq 0^*$. Axioms (M1)–(M5) follow on all of $\mathbb{R}$ from Step 6 and the identity $-(-\gamma) = \gamma$ (Proposition 1.14(d)). Distributivity $\alpha(\beta + \gamma) = \alpha\beta + \alpha\gamma$ is verified by sign cases: for instance, if $\alpha > 0^*$, $\beta < 0^*$, and $\beta + \gamma > 0^*$, then $\gamma = (\beta + \gamma) + (-\beta)$ has all terms in $\mathbb{R}^+$, so distributivity in $\mathbb{R}^+$ gives $\alpha\gamma = \alpha(\beta + \gamma) + \alpha(-\beta) = \alpha(\beta + \gamma) - \alpha\beta$, whence $\alpha\beta + \alpha\gamma = \alpha(\beta + \gamma)$. The remaining sign combinations are analogous.

This completes the proof that $\mathbb{R}$ is an ordered field with the least-upper-bound property.

---

## 3. Embedding the Rational Field (Steps 8–9)

### Step 8: Rational Cuts $r^*$

For each $r \in \mathbb{Q}$, define the **rational cut**
$$
r^* = \{p \in \mathbb{Q} : p < r\}.
$$
Each $r^*$ satisfies (I)–(III), so $r^* \in \mathbb{R}$. These cuts satisfy three preservation identities:
* **(a)** $r^* + s^* = (r + s)^*$;
* **(b)** $r^* s^* = (rs)^*$;
* **(c)** $r^* < s^*$ if and only if $r < s$.

:::proof[Proof of Rational Cut Identities (Step 8)]{foldable}
**(a)** If $p \in r^* + s^*$, then $p = u + v$ with $u < r$ and $v < s$, so $p < r + s$ and $p \in (r + s)^*$. Conversely, if $p \in (r + s)^*$, then $p < r + s$; putting $t = (r + s - p)/2 > 0$, $r' = r - t < r$, and $s' = s - t < s$, we have $r' \in r^*$, $s' \in s^*$, and $r' + s' = r + s - 2t = p \in r^* + s^*$.

**(b)** For $r, s > 0$, if $p \in r^* s^*$ then $p < uv < rs$ for some $0 < u < r$ and $0 < v < s$, so $p \in (rs)^*$; conversely, if $0 < p < rs$, choosing $u \in \mathbb{Q}$ with $\sqrt{p/s}$ replaced rationally—specifically $u$ between $p/s$ and $r$, and $v$ between $p/u$ and $s$—gives $u \in r^*, v \in s^*$ with $p < uv$, while $p \le 0$ lies in both $r^* s^*$ and $(rs)^*$. Sign cases extend this to all $r, s \in \mathbb{Q}$.

**(c)** If $r < s$, then $r \in s^*$ while $r \notin r^*$, so $r^* \subsetneq s^*$ (and $r^* \subseteq s^*$ since $p < r \implies p < s$), giving $r^* < s^*$. Conversely, if $r^* < s^*$, there exists $p \in s^*$ with $p \notin r^*$, so $r \le p < s$, whence $r < s$. $\blacksquare$
:::

### Step 9: Isomorphism with $\mathbb{Q}^*$ and Uniqueness

Step 8 shows that the map $r \mapsto r^*$ preserves sums, products, and order; therefore, the ordered field $\mathbb{Q}$ is isomorphic to the subfield $\mathbb{Q}^* = \{r^* : r \in \mathbb{Q}\} \subseteq \mathbb{R}$. Identifying each rational $r$ with its rational cut $r^*$ realizes $\mathbb{Q}$ as a subfield of $\mathbb{R}$, completing the proof of Theorem 1.19 ([[real-field-existence-theorem]]).

:::remark[Historical Note: Dedekind vs. Cantor (1872)]
Richard Dedekind (cuts in $\mathbb{Q}$) and Georg Cantor (equivalence classes of Cauchy sequences of rational numbers, treated via Chapter 3 metric completion) both published their constructions of $\mathbb{R}$ in **1872**. Moreover, any two ordered fields possessing the least-upper-bound property are isomorphic as ordered fields, so $\mathbb{R}$ is uniquely characterized up to isomorphism by Theorem 1.19.
:::

---

## 4. Summary Table and Conceptual Check

| Step | Construction Element | Key Mathematical Mechanism |
| :--- | :--- | :--- |
| Step 1 | Cut $\alpha \subseteq \mathbb{Q}$ | Nonempty proper downward-closed set without maximum |
| Step 2 | Order $\alpha < \beta$ | Proper subset $\alpha \subsetneq \beta$ |
| Step 3 | Supremum $\sup A$ | Set union $\gamma = \bigcup_{\alpha \in A} \alpha$ |
| Steps 4–5 | Addition $\alpha + \beta$, identity $0^*$ | Pairwise sums; $(-\alpha)$ uses Archimedean property of $\mathbb{Q}$ |
| Steps 6–7 | Multiplication $\alpha\beta$, identity $1^*$ | Positive products $p < rs$ on $\mathbb{R}^+$, extended by signs |
| Steps 8–9 | Rational embedding $r \mapsto r^*$ | Order-preserving field isomorphism $\mathbb{Q} \cong \mathbb{Q}^* \subseteq \mathbb{R}$ |

:::question[Learner-Generated Example Challenge]
Verify that the set $\alpha = \{q \in \mathbb{Q} : q \le 0 \text{ or } (q > 0 \text{ and } q^2 < 2)\}$ satisfies cut axioms (I), (II), and (III), and explain what real number $\alpha$ represents in $\mathbb{R}$ even though $\sqrt{2} \notin \mathbb{Q}$.
:::
