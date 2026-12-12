---
uid: MK-CT4A20
kind: pitfall
subtype: misconception
slug: pitfall-supremum-vs-maximum
status: canonical
schema_version: 2.0.0
lang: en
title_fa: ۱.۷–۱.۱۱ — دام‌های رایج در تمایز سوپریمم و ماکزیمم
title_en: 1.7–1.11 — Common Pitfalls Distinguishing Supremum from Maximum
aliases:
  - Supremum vs Maximum Pitfalls
  - Empty Set Supremum Trap
slogan_fa: پرهیز از فرض عضویت سوپریمم در مجموعه، خلط کران بالا با سوپریمم و نادیده گرفتن شرط ناتهی بودن
slogan_en: Avoiding confusion between supremum and maximum, arbitrary upper bounds, and nonemptiness hypotheses.
msc_primary: '26A03'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: evaluate
bloom_knowledge: metacognitive
dok: 3
sources:
  - rudin-pma-3e#Sec1.7-1.11:p4-5
  - bergman-rudin-notes#p4
  - bergman-m104-qa#bqa-05,06:p3-4
  - alcock-think-analysis#Sec10.5:p212-213
  - cummings-real-analysis#Sec1.7:p24-27
  - mattuck-analysis#Sec6.5:p86-90
  - tao-analysis1-2023#Sec5.5:p100-101
authors:
  - human:arsalan-dalvand
created: '2026-12-03T22:47:29Z'
updated: '2026-12-03T22:47:29Z'
rel_requires:
  - ordered-set-and-least-upper-bound-property
  - theorem-lub-implies-glb
tags:
  - supremum
  - maximum
  - pitfalls
  - empty-set
  - rudin
  - stage1-english
---

:::abstract[Why This Pitfall Matters]
Students rarely struggle with the definition of supremum because of its logical complexity; as Alcock (§10.5, p. 212) warns, they struggle because they equate "supremum" with "maximum" and forget to invoke the formal definition. Arthur Mattuck (§6.5, p. 86) captures the distinction memorably: for $(0, 1)$, the number $1$ is the supremum, not the maximum—*"like an exiled monarch, it rules from without."*
:::

---

## 1. Motivation and Four Recurring Traps

In calculus, bounded intervals usually come with closed endpoints whose maxima sit right inside the set. In real analysis, open sets, rational cuts, and limits of sequences routinely place their sharp boundary just *outside* the set—or fail to have a sharp boundary inside an incomplete ambient space like $\mathbb{Q}$.:sidenote[Alcock (2014, §10.5, p. 212) contrasts the closed interval from 1 to 5 (max = sup = 5) with the open interval from 1 to 5 (sup = 5, no max).]

:::pitfall[Four Recurring Traps with Supremum and Infimum]{#pitfall}
* **Misconception 1 (Assuming $\sup E \in E$):** Treating $\sup E$ as the *maximum* of $E$. In fact, $\max E$ exists if and only if $\sup E$ exists *and* $\sup E \in E$.
* **Misconception 2 (Forgetting $E \neq \emptyset$):** Applying the LUB property without checking that $E$ is nonempty. In $\mathbb{R}$, every real number is vacuously an upper bound of $\emptyset$, so $\emptyset$ has no *least* upper bound in $\mathbb{R}$.
* **Misconception 3 (Ignoring the ambient ordered set $S$):** Assuming "bounded above" guarantees a supremum. In $\mathbb{Q}$, $A = \{p \in \mathbb{Q} \mid p > 0,\ p^2 < 2\}$ is nonempty and bounded above by $2$, yet has no supremum in $\mathbb{Q}$.
* **Misconception 4 (Checking only upper-bound status):** Proving $x \le \alpha$ for all $x \in E$ checks only condition 1.8(i). Without condition 1.8(ii), $\alpha$ could be any loose upper bound rather than $\sup E$.
:::

**In plain terms:** A supremum is the *tightest ceiling* over $E$ inside the ambient space $S$. That ceiling does not have to be part of $E$ itself, $E$ must actually contain at least one element to push against the ceiling, and $S$ must have no holes where the ceiling belongs.:sidenote[Bergman Q&A (bqa-06): Rudin Example 1.9(b) only illustrates sup membership, yet the exact same dichotomy holds for inf—test open vs closed intervals yourself.]

* **Game Semantics (Condition 1.8(ii) via Cummings §1.7, Thm 1.24):** To prove $\alpha = \sup E$ in $\mathbb{R}$, first verify $x \le \alpha$ for all $x \in E$. Then let an **Adversary** lower the ceiling by any $\varepsilon > 0$ to $\alpha - \varepsilon$; the **Prover** wins by exhibiting some $x \in E$ with $\alpha - \varepsilon < x \le \alpha$.

---

## 2. Bergman Q&A on the Empty Set and Mattuck's Warning

Why does Rudin Definition 1.10 insist that $E$ be *nonempty*? Mattuck (§6.5, p. 87) warns against the catchy slogan *"If a set has an upper bound, it has a least upper bound"*: the empty set is its sole counterexample.

:::remark[Bergman Q&A (bqa-05): Why Empty Set Is Vacuously Bounded Above Yet Has No LUB in R]{foldable}
Students often ask whether $\emptyset$ is bounded above under Definition 1.7. As a subset of an ordered set $S$, $\emptyset$ is bounded above **if and only if $S$ itself is nonempty**:

* The upper-bound condition $\forall y \in \emptyset,\; y \le x$ holds **vacuously** for every $x \in S$, because $\emptyset$ has no elements $y$ to violate it. (When $S = \emptyset$, however, no $x \in S$ exists to witness the bound.)
* When $S = \mathbb{R}$, *every* real number $x \in \mathbb{R}$ is an upper bound of $\emptyset$. Therefore the set of upper bounds of $\emptyset$ is all of $\mathbb{R}$, which has no smallest element—so $\sup \emptyset$ does not exist in $\mathbb{R}$.
:::

---

## 3. Triad of Examples and Immediate Counterexamples

| Role / Pitfall | Concrete Set $E$ | What Actually Happens | Lesson |
| :--- | :--- | :--- | :--- |
| **Standard ($\sup \notin E$)** | $E_1 = \{r \in \mathbb{Q} \mid r < 0\}$ (Rudin 1.9(b)) | $\sup E_1 = 0 \notin E_1$; $E_1$ has no maximum | Like an exiled monarch, $\sup$ rules from outside |
| **Boundary ($\max$ vs $\inf$)** | $E = \{1/n \mid n \in \mathbb{N}\}$ (Rudin 1.9(c)) | $\max E = \sup E = 1 \in E$, yet $\inf E = 0 \notin E$ | $\sup$ inside does not force $\inf$ inside |
| **Near-Miss ($\emptyset$ and $\mathbb{Q}$)** | $\emptyset \subseteq \mathbb{R}$ and $A = \{p \in \mathbb{Q} : p > 0,\, p^2 < 2\} \subseteq \mathbb{Q}$ | $\emptyset$ has all of $\mathbb{R}$ as upper bounds; $A$ has no $\sup$ in $\mathbb{Q}$ | Check both $E \neq \emptyset$ and completeness of $S$ |

Notice also how the nonemptiness hypothesis operates in [[theorem-lub-implies-glb]]: if $B = \emptyset$, the set $L$ of lower bounds of $B$ is all of $S$, which is unbounded above when $S = \mathbb{R}$.:sidenote[In the extended real system (Rudin 1.23; Tao §6.2), this convention sets $\sup \emptyset = -\infty$ and $\inf \emptyset = +\infty$, the unique case where sup < inf.]

---

## 4. Hypothesis Stress-Test, Prevention Checklist, and Checks

| Claim or Rule | Hypothesis Dropped | Survives? | Counterexample |
| :--- | :--- | :--- | :--- |
| $\sup E$ exists in $\mathbb{R}$ | $E \neq \emptyset$ | Fails | $E = \emptyset$ has no least upper bound in $\mathbb{R}$ |
| $\sup E$ exists in $S$ | $S$ has LUB property | Fails | $A = \{p \in \mathbb{Q} : p > 0,\, p^2 < 2\}$ in $S = \mathbb{Q}$ |
| $\max E = \sup E$ | $\sup E \in E$ | Fails | $E = (0, 1)$ has $\sup E = 1$ yet no $\max E$ |

* **Is the converse true?** If $\max E$ exists, then $\sup E$ automatically exists and $\sup E = \max E$ (Cummings Prop. 1.22 / Mattuck Prop. 6.5A). Conversely, knowing $\sup E$ exists does *not* imply $\max E$ exists unless you additionally prove $\sup E \in E$.

### Exam and Proof Prevention Checklist

1. **(a) Before invoking the LUB property (Def. 1.10):** Verify three facts: $E \subseteq S$ is **nonempty** (exhibit $x_0 \in E$), $E$ is **bounded above** (exhibit $\beta \in S$), and $S$ has the **LUB property**.
2. **(b) When proving $\alpha = \sup E$ (Def. 1.8):** Write two separate checks—one for **upper bound** ($x \le \alpha$ for all $x \in E$) and one for **leastness** (for every $\varepsilon > 0$, exhibit $x \in E$ with $\alpha - \varepsilon < x$, or show every upper bound $\gamma$ satisfies $\gamma \ge \alpha$).
3. **(c) Never write "let $x = \sup E \in E$":** When you need an element *inside* $E$ near $\sup E$, invoke condition 1.8(ii) to produce $x \in E$ with $\sup E - \varepsilon < x \le \sup E$.

:::quick-check[If E is a nonempty subset of R bounded above with sup E equal to 5, must 5 belong to E?]{answer="false"}
False. For $E = \{x \in \mathbb{R} \mid x < 5\}$ or $E = \{5 - 1/n \mid n \in \mathbb{N}\}$, we have $\sup E = 5$ even though $5 \notin E$.
:::

:::quick-check[Does the empty set have a supremum in the ordered set of real numbers R?]{answer="false"}
False. Every real number $\beta \in \mathbb{R}$ vacuously satisfies $x \le \beta$ for all $x \in \emptyset$, so the set of upper bounds is all of $\mathbb{R}$, which has no least element. (This is why Rudin Definition 1.10 explicitly requires $E$ to be nonempty.)
:::

:::tip[30-Second Takeaway]
A supremum rules from outside when it is not in $E$: $\max E$ exists iff $\sup E$ exists *and* $\sup E \in E$. Always verify three prerequisites before invoking the LUB property—$E$ is nonempty, $E$ is bounded above, and $S$ is complete—and always prove both upper-bound and leastness conditions when establishing $\alpha = \sup E$.
:::
