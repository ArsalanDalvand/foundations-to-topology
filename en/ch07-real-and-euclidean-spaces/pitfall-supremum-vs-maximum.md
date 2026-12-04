---
uid: MK-CT4A20
kind: pitfall
subtype: misconception
slug: pitfall-supremum-vs-maximum
status: canonical
schema_version: 2.0.0
lang: en
title_fa: ۱.۷–۱.۱۱ — خطاهای رایج در تمایز سوپریمم و ماکزیمم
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

:::pitfall[Four Recurring Traps with Supremum and Infimum]{#pitfall}
* **Misconception 1 (Assuming $\sup E \in E$):** Treating $\sup E$ as the *maximum* (largest element) of $E$. In fact, $\sup E$ need not belong to $E$ at all; $\max E$ exists if and only if $\sup E$ exists *and* $\sup E \in E$.
* **Misconception 2 (Forgetting $E \neq \emptyset$):** Applying the least-upper-bound property to a set $E$ without checking that $E$ is nonempty. In $\mathbb{R}$, every real number is vacuously an upper bound of $\emptyset$, so $\emptyset$ has no *least* upper bound in $\mathbb{R}$ ($\sup \emptyset$ is undefined in $\mathbb{R}$).
* **Misconception 3 (Ignoring the ambient ordered set $S$):** Assuming "bounded above" automatically guarantees a supremum. Existence of $\sup E$ depends on $S$: $A = \{p \in \mathbb{Q} \mid p > 0,\ p^2 < 2\}$ is nonempty and bounded above in $\mathbb{Q}$, yet has no supremum in $\mathbb{Q}$ (only in $\mathbb{R}$).
* **Misconception 4 (Checking only upper-bound status):** Proving $x \le \alpha$ for all $x \in E$ proves only condition 1.8(i). Without verifying 1.8(ii) (that no $\gamma < \alpha$ is an upper bound), $\alpha$ could be any loose upper bound rather than $\sup E$.
:::

---

## 1. Immediate Counterexamples (Rudin Examples 1.9)

| Pitfall | Concrete Counterexample | What Actually Happens |
| :--- | :--- | :--- |
| $\sup E \in E$ | $E_1 = \{r \in \mathbb{Q} \mid r < 0\}$ (Rudin 1.9(b)) | $\sup E_1 = 0$, but $0 \notin E_1$; $E_1$ has no maximum |
| $\inf E \in E$ | $E = \{1/n \mid n \in \mathbb{N}\}$ (Rudin 1.9(c)) | $\sup E = 1 \in E$, yet $\inf E = 0 \notin E$ |
| Dropping $E \neq \emptyset$ | $E = \emptyset \subseteq \mathbb{R}$ | Every $\beta \in \mathbb{R}$ is an upper bound; no least one exists in $\mathbb{R}$ |
| Bounded above $\implies \sup$ exists | $A = \{p \in \mathbb{Q} \mid p > 0,\ p^2 < 2\} \subseteq \mathbb{Q}$ | Nonempty and bounded above by $2$, yet $\sup A$ does not exist in $\mathbb{Q}$ |

Notice also how the nonemptiness hypothesis operates in [[theorem-lub-implies-glb]]: if $B = \emptyset$, the set $L$ of lower bounds of $B$ is the entire ordered set $S$, which is not bounded above when $S = \mathbb{R}$.

---

## 2. Exam and Proof Prevention Checklist

1. **Before invoking the LUB property (Def. 1.10):** Explicitly verify *three* facts: (1) $E \subseteq S$ is **nonempty** (exhibit one element $x_0 \in E$), (2) $E$ is **bounded above** (exhibit one upper bound $\beta \in S$), and (3) the ambient set $S$ has the **least-upper-bound property** (e.g., $S = \mathbb{R}$, not $\mathbb{Q}$).
2. **When proving $\alpha = \sup E$ (Def. 1.8):** Always write two separate paragraphs—one for **upper bound** ($x \le \alpha$ for all $x \in E$) and one for **leastness** (if $\gamma < \alpha$, exhibit $x \in E$ with $\gamma < x$, or equivalently show every upper bound $\gamma$ satisfies $\gamma \ge \alpha$, as Bergman highlights on p. 4).
3. **Never write "let $x = \sup E \in E$":** If you need an element *inside* $E$ close to $\sup E$, use condition 1.8(ii): for any $\gamma < \sup E$ (in particular $\sup E - \varepsilon$ in an ordered field), there exists $x \in E$ with $\gamma < x \le \sup E$.

---

## 3. Quick Verification Checks

:::quick-check[If E is a nonempty subset of R bounded above with sup E equal to 5, must 5 belong to E?]{answer="false"}
False. For $E = \{x \in \mathbb{R} \mid x < 5\}$ or $E = \{5 - 1/n \mid n \in \mathbb{N}\}$, we have $\sup E = 5$ even though $5 \notin E$.
:::

:::quick-check[Does the empty set have a supremum in the ordered set of real numbers R?]{answer="false"}
False. Every real number $\beta \in \mathbb{R}$ vacuously satisfies $x \le \beta$ for all $x \in \emptyset$, so the set of upper bounds is all of $\mathbb{R}$, which has no least element. (This is why Rudin Definition 1.10 explicitly requires $E$ to be nonempty.)
:::
