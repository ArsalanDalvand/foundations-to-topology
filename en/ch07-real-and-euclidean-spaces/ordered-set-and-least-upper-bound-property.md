---
uid: MK-3C254X
kind: concept
subtype: structure
slug: ordered-set-and-least-upper-bound-property
status: canonical
schema_version: 2.0.0
lang: en
title_fa: ۱.۵–۱.۱۰ — مجموعهٔ مرتب و خاصیت کوچک‌ترین کران بالا
title_en: 1.5–1.10 — Ordered Sets and the Least-Upper-Bound Property
aliases:
  - Ordered Set
  - Supremum and Infimum
  - Least-Upper-Bound Property
slogan_fa: تعریف ترتیب اکید، کران بالا و پایین، سوپریمم، اینفیمم و خاصیت کوچک‌ترین کران بالا
slogan_en: Strict order, upper and lower bounds, supremum, infimum, and the least-upper-bound property.
msc_primary: '26A03'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: understand
bloom_knowledge: conceptual
dok: 2
sources:
  - rudin-pma-3e#Sec1.5-1.10:p3-4
  - bergman-rudin-notes#p3-4
  - silvia-companion-1999#Sec1.2.2:p17-24
authors:
  - human:arsalan-dalvand
created: '2026-12-03T22:47:29Z'
updated: '2026-12-03T22:47:29Z'
rel_requires:
  - partial-and-total-orders
  - bounds-supremum-and-well-ordered-sets
tags:
  - ordered-set
  - supremum
  - infimum
  - least-upper-bound-property
  - rudin
  - stage1-english
---

:::abstract[Motivation and Core Intuition]
To explain why $\mathbb{Q}$ has order gaps ([[theorem-irrationality-of-sqrt2]]) while $\mathbb{R}$ does not, Rudin separates order from arithmetic. Defining strict orders, bounds, supremum, infimum, and the least-upper-bound property captures completeness purely through the relation $<$.
:::

**In plain terms:** A supremum is the tightest ceiling over a set—it may sit inside the set as a maximum, or stand just outside its edge like a boundary fence.

---

## 1. Orders and Ordered Sets (Rudin Definitions 1.5–1.6)

:::definition[Order and Ordered Set (Rudin Definitions 1.5 and 1.6)]{#definition}
Let $S$ be a set. An :cloze[order]{hint="strict total order relation"} on $S$ is a relation, denoted by $<$, with two properties:

1. **(i) Trichotomy:** If $x, y \in S$, then one and only one of $x < y$, $x = y$, $y < x$ is true.
2. **(ii) Transitivity:** If $x, y, z \in S$, $x < y$, and $y < z$, then $x < z$.:sidenote[Bergman Q&A (p. 3): transitivity of $=$ is omitted because $=$ means literal logical identity, unlike equivalence relations $\sim$.]

An :cloze[ordered set]{hint="set equipped with an order"} is a set $S$ in which an order is defined.
:::

We write $y > x$ for $x < y$, and $x \le y$ for $x < y$ or $x = y$ (the negation of $x > y$). For example, $\mathbb{Q}$ is an ordered set when $r < s$ means $s - r$ is a positive rational.

:::remark[Bergman Erratum on Rudin Definition 1.5 Printing Nuance]{foldable}
Early printings of Rudin's *Principles of Mathematical Analysis* (3rd ed., p. 3) misprinted Definition 1.5(ii) as "$x < y$ and $y < x$" instead of "$x < y$ and $y < z$." George Bergman (*Errata and Addenda*, pp. 1, 4) notes this typo as the standard marker for identifying early printings; later printings corrected it.
:::

---

## 2. Bounds, Supremum, Infimum, and the LUB Property (Rudin Definitions 1.7–1.10)

:::definition[Bounds, Supremum, Infimum, and LUB Property (Rudin Definitions 1.7, 1.8, and 1.10)]{#def-lub}
Suppose $S$ is an ordered set and $E \subseteq S$.

1. **Bounded above / upper bound (1.7):** If some $\beta \in S$ satisfies $x \le \beta$ for every $x \in E$, then $E$ is **bounded above**, and $\beta$ is an **upper bound** of $E$.:sidenote[Bergman Q&A (p. 3): requiring $\beta \in S$ makes boundedness ambient-dependent; $E = \{1/2, 2/3, 3/4, \dots\}$ is bounded above in $\mathbb{R}$ yet NOT in $S = (0, 1)$.] **Lower bounds** and **bounded below** are defined identically with $\ge$ in place of $\le$.
2. **Supremum / least upper bound (1.8):** Suppose $E$ is bounded above and $\alpha \in S$ satisfies:
   * **(i)** $\alpha$ is an upper bound of $E$;
   * **(ii)** if $\gamma < \alpha$, then $\gamma$ is not an upper bound of $E$.
   Then $\alpha$ is the **least upper bound** or :cloze[supremum]{hint="least upper bound of E"} of $E$, written $\alpha = \sup E$. By (ii), at most one such $\alpha$ exists.
3. **Infimum / greatest lower bound (1.8):** If $E$ is bounded below, $\alpha = \inf E$ means $\alpha$ is a lower bound of $E$ and no $\beta > \alpha$ is a lower bound of $E$.
4. **Least-upper-bound property (1.10):** $S$ has the :cloze[least-upper-bound property]{hint="every nonempty subset bounded above has a supremum in S"} if every nonempty subset $E \subseteq S$ that is bounded above has a supremum $\sup E \in S$.:sidenote[Bergman Q&A (p. 3) & Mattuck (§6.5): $\emptyset$ is bounded above in every nonempty $S$ vacuously, so requiring $E \neq \emptyset$ avoids a meaningless supremum for $\emptyset$.]
:::

As Bergman notes (p. 4), condition 1.8(ii) is logically equivalent to its contrapositive: *if $\gamma \in S$ is an upper bound of $E$, then $\gamma \ge \alpha$*.

:::remark[Game Semantics for Supremum: Adversary vs. Witness]{#game-semantics-sup}
Think of proving $\alpha = \sup E$ (in $\mathbb{R}$) as a two-move game against a skeptical adversary (cf. Cummings §1.7, Thm. 1.24):

* **Move 1 ($\forall$ upper bound):** Your adversary picks *any* $x \in E$. You must defend $x \le \alpha$.
* **Move 2 ($\exists$ point $> \alpha - \varepsilon$):** Your adversary challenges with *any* tolerance $\varepsilon > 0$ (pushing the ceiling down to $\alpha - \varepsilon$). You must produce a witness $x_0 \in E$ with $x_0 > \alpha - \varepsilon$, proving no smaller ceiling can hold.
:::

---

## 3. Quick Litmus Test

1. **Order check:** Does $<$ satisfy both trichotomy (every pair $x, y$ is comparable in exactly one way) and transitivity ($x < y$ and $y < z \implies x < z$)?
2. **Supremum check:** To verify $\alpha = \sup E$, check *both* (i) $x \le \alpha$ for all $x \in E$ and (ii) every $\gamma < \alpha$ fails to bound $E$ above (equivalently, every upper bound $\gamma$ satisfies $\alpha \le \gamma$).
3. **LUB-property check:** Before asserting $\sup E$ exists, verify that $E \neq \emptyset$, $E$ is bounded above, and the ambient set $S$ has the least-upper-bound property (see [[pitfall-supremum-vs-maximum]]).

---

## 4. Rudin Examples 1.9 and Comparison

* **Example 1.9(a) ($\mathbb{Q}$ lacks the LUB property — upper side):** Put $A = \{p \in \mathbb{Q} \mid p > 0,\ p^2 < 2\}$ and $B = \{p \in \mathbb{Q} \mid p > 0,\ p^2 > 2\}$ ([[theorem-irrationality-of-sqrt2]]). The upper bounds of $A$ in $\mathbb{Q}$ are precisely $B$. Since $B$ has no smallest member, $A$ has no supremum in $\mathbb{Q}$.
* **Example 1.9(a) ($\mathbb{Q}$ lacks the GLB property — lower side):** The lower bounds of $B$ in $\mathbb{Q}$ are $A$ together with all rationals $r \le 0$. Since $A$ has no largest member (earlier printings misspell "largest" as "lasgest"), $B$ has no infimum in $\mathbb{Q}$.
* **Example 1.9(b) ($\sup E$ may or may not lie in $E$):** Let $E_1 = \{r \in \mathbb{Q} \mid r < 0\}$ and $E_2 = \{r \in \mathbb{Q} \mid r \le 0\}$. Then $\sup E_1 = \sup E_2 = 0$, with $0 \notin E_1$ and $0 \in E_2$.:sidenote[Mattuck (§6.5, p. 86) captures this exterior control memorably for $\sup(0, 1) = 1$: "like an exiled monarch, it rules from without."]
* **Example 1.9(c) (Supremum inside, infimum outside):** For $E = \{1/n \mid n = 1, 2, 3, \dots\}$, we have $\sup E = 1 \in E$ and $\inf E = 0 \notin E$.

---

## 5. Worked Supremum & Infimum Workshop (Silvia Sec. 1.2.2)

Following Silvia (Examples 1.2.20, 1.2.22, 1.2.27 & Excursions 1.2.21, 1.2.28), find a candidate in scratch work, then verify it via the **2-step checklist**:

1. **Verify the bound:** Show $x \le \alpha$ for all $x \in E$ (or $x \ge \beta$ for an infimum).
2. **Verify extremity via $\varepsilon$:** For every $\varepsilon > 0$, exhibit $x_0 \in E$ with $\alpha - \varepsilon < x_0$ (or $x_0 < \beta + \varepsilon$ for an infimum).

:::question[Worked Workshop: Finding sup and inf for A and B]{foldable}
Apply the 2-step checklist to $A = \{x \in \mathbb{R} \mid x^2 - x < 3\}$ and $B = \{(-1)^n / n \mid n \in \mathbb{N}\}$:

1. **Set $A$ (completing the square, cf. Silvia Example 1.2.22):** Rewrite $x^2 - x < 3$ as $(x - 1/2)^2 < 13/4$. Then every $x \in A$ satisfies $\frac{1 - \sqrt{13}}{2} < x <$ :cloze[$\frac{1 + \sqrt{13}}{2}$]{hint="upper endpoint from (x - 1/2)^2 < 13/4"}. Hence $\alpha = \frac{1 + \sqrt{13}}{2}$ bounds $A$ above (Step 1). Given $\varepsilon > 0$, set $\delta = \min(\varepsilon/2, \sqrt{13}/2) > 0$ and $x_0 = \alpha - \delta$. Then $\frac{1 - \sqrt{13}}{2} < x_0 < \alpha$, so $x_0 \in A$ and :cloze[$\alpha - \varepsilon < x_0$]{hint="since delta <= epsilon/2 < epsilon"} (Step 2). Thus $\sup A = \frac{1 + \sqrt{13}}{2}$ (and $\inf A = \frac{1 - \sqrt{13}}{2}$).
2. **Set $B$ (odd/even parity split, cf. Silvia Example 1.2.27):** For odd $n \ge 1$, $(-1)^n/n = -1/n < 0$; for even $n \ge 2$, $(-1)^n/n = 1/n \le 1/2$. Since $1/2$ bounds every term above and occurs at $n = 2$, we get $\sup B =$ :cloze[$1/2$]{hint="largest even-index term at n = 2"}. Conversely, $-1 \le (-1)^n/n$ for all $n \in \mathbb{N}$, and $-1 \in B$ (at $n = 1$) satisfies $-1 < -1 + \varepsilon$. Hence $\inf B =$ :cloze[$-1$]{hint="smallest odd-index term at n = 1"}.
:::

:::question[Learner-Generated Example Challenge]
Construct a nonempty subset $E$ of the ordered set $S = \mathbb{Q} \setminus \{1\}$ (with the usual order) that is bounded above in $S$ and has a supremum in $\mathbb{R}$, yet has no supremum in $S$.
:::

**30-Second Takeaway:** A supremum need not belong to the set—like an exiled monarch, it rules from without—and proving $\alpha = \sup E$ always reduces to a two-move game: every point lies at or below $\alpha$, yet every step below $\alpha$ leaves a point behind.

| Feature | Rudin Ordered Set (Def. 1.5) | General Poset ([[partial-and-total-orders]]) |
| :--- | :--- | :--- |
| Primitive relation | Strict $<$ (irreflexive, trichotomous) | Weak $\le$ (reflexive, antisymmetric, transitive) |
| Comparability | Always total (every $x, y$ comparable) | May have incomparable pairs |
| Role of LUB property | Defines order completeness (e.g., $\mathbb{R}$) | Specialized via lattices and [[bounds-supremum-and-well-ordered-sets]] |
