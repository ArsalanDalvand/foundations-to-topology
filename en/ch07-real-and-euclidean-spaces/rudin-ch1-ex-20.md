---
uid: MK-YZMW2W
kind: problem
subtype: university_proof
slug: rudin-ch1-ex-20
status: canonical
schema_version: 2.0.0
lang: en
title_fa: تمرین ۱.۲۰ رودین — حذف شرط (III) از بریدگی ددکیند و شکست اصل (A5)
title_en: Rudin Ex. 20 — Dedekind Cuts Without Property (III) and Failure of (A5)
aliases: []
slogan_fa: بررسی پیامدهای حذف شرط نبود بزرگ‌ترین عضو از بریدگی ددکیند؛ حفظ خاصیت سوپریمم و اصول (A1) تا (A4) با صفر جدید 0^# و شکست وارون جمعی (A5)
slogan_en: Omitting property (III) from Dedekind cuts preserves LUB and (A1)-(A4) with zero 0^# = {r <= 0}, while breaking additive inverses (A5)
msc_primary: '26A03'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: evaluate
bloom_knowledge: conceptual
dok: 4
sources:
  - rudin-pma-3e#Ex1.20:p23
authors:
  - human:arsalan-dalvand
created: '2026-12-04T15:10:00Z'
updated: '2026-12-04T15:10:00Z'
rel_requires:
  - dedekind-cuts-construction-of-r
  - ordered-set-and-least-upper-bound-property
  - field-axioms-and-arithmetic-props
rel_applies_theorem:
  - real-field-existence-theorem
  - dedekind-cuts-construction-of-r
rel_uses_technique:
  - strategy-reexpressing-negations-and-contradiction
tags:
  - dedekind-cuts
  - least-upper-bound
  - field-axioms
  - counterexample
  - rudin-ch1
  - stage1-english
---

:::question[Exercise 1.20 — Dedekind Cuts Without Property (III)]{#problem}
With reference to the Appendix ([[dedekind-cuts-construction-of-r|Steps 1–4]], pp. 17–19), suppose that property (III) were omitted from the definition of a cut. Keep the same definitions of order and addition.

Show that the resulting ordered set has the least-upper-bound property, that addition satisfies axioms (A1) to (A4) (with a slightly different zero-element!), but that (A5) fails.
:::

:::hint[Hint 1: Framing & Setup]{#tier-1 tier=1 foldable}
Let $\mathbb{R}^\#$ denote the collection of all subsets $\alpha \subseteq \mathbb{Q}$ satisfying only (I) $\alpha \ne \emptyset, \alpha \ne \mathbb{Q}$ and (II) if $p \in \alpha$, $q \in \mathbb{Q}$, and $q < p$, then $q \in \alpha$. Notice that $\mathbb{R}^\#$ now contains sets with a largest element, such as $0^\# = \{r \in \mathbb{Q} : r \le 0\}$.
:::

:::hint[Hint 2: Key Idea & Tools]{#tier-2 tier=2 foldable}
Check Steps 2, 3, and 4 of Rudin's Appendix line by line: trichotomy, taking $\gamma = \bigcup_{\alpha \in A} \alpha$ for $\sup A$, and (A1)–(A3) never used (III)! For (A4), test $0^\# = \{r \in \mathbb{Q} : r \le 0\}$ as the new additive identity. For (A5), test $\alpha = \{r \in \mathbb{Q} : r < 0\}$.
:::

:::hint[Hint 3: Proof Skeleton]{#tier-3 tier=3 foldable}
1. Verify $\mathbb{R}^\#$ is an ordered set under $\alpha < \beta \iff \alpha \subsetneq \beta$, and verify $\gamma = \bigcup_{\alpha \in A} \alpha$ satisfies (I), (II), and $\gamma = \sup A$.
2. Verify (A1)–(A3) for $\alpha + \beta = \{r + s : r \in \alpha, s \in \beta\}$, and prove $\alpha + 0^\# = \alpha$ for all $\alpha \in \mathbb{R}^\#$, where $0^\# = \{r \in \mathbb{Q} : r \le 0\}$.
3. Take $\alpha = \{r \in \mathbb{Q} : r < 0\} \in \mathbb{R}^\#$ and prove by contradiction that no $\beta \in \mathbb{R}^\#$ satisfies $\alpha + \beta = 0^\#$ (any such $\beta$ forces $q \le 0$ for all $q \in \beta$, so $0 \notin \alpha + \beta$).
:::

::::::solution[Complete Rigorous Solution]{#solution foldable}

Let $\mathbb{R}^\#$ be the set of all $\alpha \subseteq \mathbb{Q}$ satisfying:

* **(I)** $\alpha \ne \emptyset$ and $\alpha \ne \mathbb{Q}$;
* **(II)** if $p \in \alpha$, $q \in \mathbb{Q}$, and $q < p$, then $q \in \alpha$.

As in [[dedekind-cuts-construction-of-r|Rudin's Appendix]], define $\alpha < \beta$ to mean $\alpha \subsetneq \beta$ (proper subset), and $\alpha + \beta = \{r + s : r \in \alpha, s \in \beta\}$.

:::tip[Key Insight]
Supremum via unions and axioms (A1)–(A3) never invoke property (III), and $0^\# = \{r \in \mathbb{Q} : r \le 0\}$ acts as the new zero—which cuts without a maximum, such as $\{r < 0\}$, can never reach by addition.
:::

:::::proof[Verification of Order, LUB Property, (A1)–(A4), and Failure of (A5)]{#proof-cuts-no-iii}

::::step[Step 1: Order Axioms and Least-Upper-Bound Property]{#step-1 cites="ordered-set-and-least-upper-bound-property,dedekind-cuts-construction-of-r"}
* **Order:** Transitivity holds because a proper subset of a proper subset is a proper subset. At most one of $\alpha < \beta$, $\alpha = \beta$, $\beta < \alpha$ can hold.
  If $\alpha \not\subsetneq \beta$ and $\alpha \ne \beta$, then $\alpha \not\subseteq \beta$, so some $p \in \alpha$ satisfies $p \notin \beta$. For any $q \in \beta$, we cannot have $p \le q$ (otherwise $p \in \beta$ by (II) for $\beta$), hence $q < p$ and so $q \in \alpha$ by (II) for $\alpha$. Thus $\beta \subseteq \alpha$ and $\beta \ne \alpha$, giving $\beta < \alpha$.
* **Least-upper-bound property:** Let $A \subseteq \mathbb{R}^\#$ be nonempty and bounded above by $\beta \in \mathbb{R}^\#$, and set $\gamma = \bigcup_{\alpha \in A} \alpha$. Picking $\alpha_0 \in A$ gives $\emptyset \ne \alpha_0 \subseteq \gamma \subseteq \beta \subsetneq \mathbb{Q}$, so $\gamma$ satisfies (I). If $p \in \gamma$ and $q < p$, then $p \in \alpha_1$ for some $\alpha_1 \in A$, so $q \in \alpha_1 \subseteq \gamma$ by (II) for $\alpha_1$; hence $\gamma \in \mathbb{R}^\#$.

Now $\alpha \subseteq \gamma$ for all $\alpha \in A$, so $\gamma$ is an upper bound of $A$. If $\delta \in \mathbb{R}^\#$ satisfies $\delta < \gamma$, then there exists $s \in \gamma \setminus \delta$; choosing $\alpha \in A$ with $s \in \alpha$ gives $\alpha \not\subseteq \delta$, hence $\delta < \alpha$, so $\delta$ is not an upper bound of $A$. Therefore $\gamma = \sup A$.
::::

::::step[Step 2: Addition Satisfies (A1)–(A3)]{#step-2 cites="field-axioms-and-arithmetic-props,dedekind-cuts-construction-of-r"}
* **(A1) Closure ($\alpha + \beta \in \mathbb{R}^\#$):** Picking $r_0 \in \alpha, s_0 \in \beta$ gives $r_0 + s_0 \in \alpha + \beta \ne \emptyset$. Pick $r' \in \mathbb{Q} \setminus \alpha$ and $s' \in \mathbb{Q} \setminus \beta$. For every $r \in \alpha$ and $s \in \beta$, property (II) gives $r < r'$ and $s < s'$, so $r + s < r' + s'$; thus $r' + s' \notin \alpha + \beta$, proving (I).
  For (II), if $p = r + s \in \alpha + \beta$ ($r \in \alpha, s \in \beta$) and $q < p$, then $q - s < r$, so $q - s \in \alpha$ by (II) for $\alpha$, giving $q = (q - s) + s \in \alpha + \beta$.
* **(A2) Commutativity:** Because $r + s = s + r$ in $\mathbb{Q}$, $\{r + s : r \in \alpha, s \in \beta\} = \{s + r : s \in \beta, r \in \alpha\}$, so $\alpha + \beta = \beta + \alpha$.
* **(A3) Associativity:** Because $(r + s) + t = r + (s + t)$ in $\mathbb{Q}$, $(\alpha + \beta) + \gamma = \{r + s + t : r \in \alpha, s \in \beta, t \in \gamma\} = \alpha + (\beta + \gamma)$.
::::

::::step[Step 3: Axiom (A4) Holds with New Zero-Element 0^\#]{#step-3 uses="step-2" cites="dedekind-cuts-construction-of-r"}
Define
$$
0^\# = \{r \in \mathbb{Q} : r \le 0\}.
$$
Then $0^\# \in \mathbb{R}^\#$ because $0 \in 0^\#$, $1 \notin 0^\#$, and $q < p \le 0 \implies q \le 0$. Let $\alpha \in \mathbb{R}^\#$ be arbitrary:

* If $r \in \alpha$ and $s \in 0^\#$, then $s \le 0$, so $r + s \le r$. Either $s = 0$ (giving $r + s = r \in \alpha$) or $s < 0$ (giving $r + s < r$, hence $r + s \in \alpha$ by (II)). Thus $\alpha + 0^\# \subseteq \alpha$.
* Conversely, for every $r \in \alpha$, since $0 \in 0^\#$, we have $r = r + 0 \in \alpha + 0^\#$. Thus $\alpha \subseteq \alpha + 0^\#$.

Combining both inclusions gives $\alpha + 0^\# = \alpha$, so (A4) holds with zero-element $0^\#$.
::::

::::step[Step 4: Failure of Axiom (A5)]{#step-4 uses="step-3" cites="strategy-reexpressing-negations-and-contradiction"}
Consider the element
$$
\alpha = \{r \in \mathbb{Q} : r < 0\}.
$$
This belongs to $\mathbb{R}^\#$: $-1 \in \alpha$, $0 \notin \alpha$, and $q < p < 0 \implies q < 0$.

Suppose, for the sake of contradiction, that there exists $\beta \in \mathbb{R}^\#$ such that $\alpha + \beta = 0^\#$.

:::warrant[Bounding Elements of beta from Above]{#warrant-beta-bound}
If any $q \in \beta$ satisfied $q > 0$, then setting $r = -q/2 \in \mathbb{Q}$ gives $r < 0$, so $r \in \alpha$. Then $r + q = q/2 > 0$, meaning $r + q \in \alpha + \beta$ while $r + q \notin 0^\#$, contradicting $\alpha + \beta \subseteq 0^\#$.
:::

Consequently, every $q \in \beta$ must satisfy $q \le 0$. However, every $r \in \alpha$ satisfies $r < 0$. Therefore, for every $r \in \alpha$ and every $q \in \beta$,

$$
r + q < 0 + 0 = 0.
$$

In particular, $0 \notin \alpha + \beta$. Since $0 \in 0^\#$, we have $\alpha + \beta \ne 0^\#$, a contradiction. Thus $\alpha$ has no additive inverse in $\mathbb{R}^\#$, and axiom (A5) fails.
::::

:::::

::::::

:::pitfall[Common Pitfalls & Edge Cases]
1. **Using the old $0^* = \{r \in \mathbb{Q} : r < 0\}$ as the zero-element:** In $\mathbb{R}^\#$, $0^*$ is *no longer* the additive identity! Indeed, $0^\# + 0^* = 0^* \ne 0^\#$ because every sum of $r \le 0$ and $s < 0$ is strictly negative, so $0 \notin 0^\# + 0^*$.
2. **Assuming $\alpha$ is the *only* element without an inverse:** In fact, *every* element of $\mathbb{R}^\#$ without a largest element—including all irrational cuts and all standard rational cuts $r^* = \{q \in \mathbb{Q} : q < r\}$—lacks an additive inverse in $\mathbb{R}^\#$! Only the sets $r^\# = \{q \in \mathbb{Q} : q \le r\}$ ($r \in \mathbb{Q}$) have inverses, namely $(-r)^\#$.
:::

:::remark[Big-Picture Insight & Connections]
Omitting property (III) doubles each rational number into two distinct elements of $\mathbb{R}^\#$: the open cut $r^* = \{q \in \mathbb{Q} : q < r\}$ and the closed cut $r^\# = \{q \in \mathbb{Q} : q \le r\}$, with $r^* < r^\#$ and no element strictly between them.

Under addition, $\mathbb{R}^\#$ becomes a commutative monoid where the "closed rational cuts" $r^\#$ act as units, while any cut $\alpha$ without a maximum satisfies $\alpha + \beta \subseteq 0^\# \implies \sup(\alpha + \beta) = 0$ is never attained inside $\alpha + \beta$. Property (III) in Dedekind's definition collapses each pair $\{r^*, r^\#\}$ to a single cut and restores the additive group structure (A5).
:::
