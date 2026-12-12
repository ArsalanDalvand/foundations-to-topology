---
uid: MK-80J588
kind: assertion
subtype: theorem
slug: theorem-lub-implies-glb
status: canonical
schema_version: 2.0.0
lang: en
title_fa: ۱.۱۱ — قضیهٔ هم‌ارزی خاصیت کوچک‌ترین کران بالا و بزرگ‌ترین کران پایین
title_en: 1.11 — Least-Upper-Bound Property Implies Greatest-Lower-Bound Property
aliases:
  - Rudin Theorem 1.11
  - LUB Implies GLB
slogan_fa: هر مجموعهٔ مرتب با خاصیت کوچک‌ترین کران بالا، خاصیت بزرگ‌ترین کران پایین را نیز دارد
slogan_en: Every ordered set with the least-upper-bound property also has the greatest-lower-bound property.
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
  - rudin-pma-3e#Sec1.11:p5
  - bergman-rudin-notes#p5
  - tao-analysis1-2023#Sec5.5:p103
  - cummings-real-analysis#Sec1.7:p24-27
  - su-real-analysis-lectures#Lec04
authors:
  - human:arsalan-dalvand
created: '2026-12-03T22:47:29Z'
updated: '2026-12-03T22:47:29Z'
rel_requires:
  - ordered-set-and-least-upper-bound-property
tags:
  - least-upper-bound-property
  - greatest-lower-bound-property
  - supremum
  - infimum
  - rudin
  - stage1-english
---

:::abstract[Core Message and Intuition]
We do not need two separate completeness axioms for suprema and infima. Rudin Theorem 1.11 proves that the least-upper-bound property alone guarantees greatest lower bounds: $\inf B$ is obtained directly as $\sup L$, where $L$ is the set of all lower bounds of $B$.
:::

---

## 1. Motivation and Formal Statement (Rudin Theorem 1.11)

Suppose you want to know that a bounded-below set $B$ has a greatest lower bound without adding a new axiom. In $\mathbb{R}$, you could negate the set via $B \mapsto -B$ (turning lower bounds into upper bounds) and write $\inf B = -\sup(-B)$—an order-reversing symmetry that Tao (§5.5, p. 103) uses cleanly in $\mathbb{R}$.:sidenote[In an ordered field like $\mathbb{R}$, reflection $x \mapsto -x$ maps the set $B$ to $-B$ and gives $\inf B = -\sup(-B)$, because $y \le x \iff -x \le -y$.]

Rudin Theorem 1.11 goes further: it works in *any* ordered set $S$, even one with no subtraction or $-x$ operation at all.

:::theorem[Least-Upper-Bound Property Implies Greatest-Lower-Bound Property]{#statement}
Suppose :hyp[$S$ is an ordered set with the least-upper-bound property]{#H1}, :hyp[$B \subseteq S$ is nonempty]{#H2}, and :hyp[$B$ is bounded below]{#H3}. Let $L$ be the set of all lower bounds of $B$. Then :goal[$\alpha = \sup L$ exists in $S$, and $\alpha = \inf B$; in particular, $\inf B$ exists in $S$]{#G} (Rudin Theorem 1.11, p. 5).
:::

**In plain terms:** Collect all lower bounds of $B$ into a set $L$ sitting to the left of $B$. The rightmost edge of $L$—its least upper bound $\sup L$—is simultaneously the greatest lower bound of $B$.

* **Game Semantics (Negation vs. Order Duality):** To verify $\alpha = \inf B$ against an **Adversary** who proposes any candidate $\beta > \alpha$, the **Prover** replies that $\beta \notin L$ (since $\alpha = \sup L$ bounds $L$ above), so $\beta$ fails to be a lower bound of $B$.

---

## 2. Intuition, Symmetry ($-E$), and Concrete Numeric Trace

Two mental pictures make Theorem 1.11 transparent:

1. **Field symmetry via $-E$ (when $-x$ exists):** In $\mathbb{R}$, reflecting $E$ across $0$ to $-E = \{-x : x \in E\}$ flips every inequality ($y \le x$ becomes $-x \le -y$). Thus upper bounds of $-E$ are precisely negatives of lower bounds of $E$, yielding $\inf E = -\sup(-E)$.
2. **General order trace (no negation needed):** Even without $-x$, the set $L$ of lower bounds of $B$ stops right at $\inf B$. Check this on two concrete sets inside $S = \mathbb{R}$::sidenote[Notice how $L$ is closed downward and includes its own supremum here: for $B = (0, 1)$, $L$ equals the closed ray of nonpositive reals.]

| Concrete Set $B \subseteq \mathbb{R}$ | Set of Lower Bounds $L$ | Witness for $L \neq \emptyset$ | Upper Bound of $L$ | Result $\alpha = \sup L = \inf B$ | Negation Check $-\sup(-B)$ |
| :--- | :--- | :--- | :--- | :--- | :--- |
| $B = (0, 1]$ (half-open) | $L = (-\infty, 0]$ | $-1 \in L$ (or $0 \in L$) | $1 \in B$ (or $1/2 \in B$) | $\sup L = 0 = \inf B \notin B$ | $-\sup [-1, 0) = -0 = 0$ |
| $B = \{1/n : n \in \mathbb{N}\}$ | $L = (-\infty, 0]$ | $-1 \in L$ (or $0 \in L$) | $1/n \in B$ for every $n$ | $\sup L = 0 = \inf B \notin B$ | $-\sup \{-1/n\} = -0 = 0$ |

---

## 3. Formal Proof (Rudin Theorem 1.11)

:::remark[Scratchwork: Why Define L as All Lower Bounds of B?]{foldable}
We only possess the **least-upper-bound** property, which requires a nonempty set bounded *above*. Our target $B$ is bounded *below*. Passing from $B$ to its lower-bound set $L = \{y \in S : \forall x \in B,\, y \le x\}$ flips the roles: $B$ being bounded below makes $L$ nonempty, and $B$ being nonempty supplies upper bounds for $L$. Calling $\sup L = \alpha$ then traps $\alpha$ right on the boundary between $L$ and $B$.
:::

:::::proof[Verbatim Proof of Rudin Theorem 1.11]{foldable}

::::step[[Unpack Def] Verify L Is Nonempty and Bounded Above]{uses="H2,H3" cites="ordered-set-and-least-upper-bound-property"}
Since $B$ is bounded below ($H3$), the set $L$ of all lower bounds of $B$ is nonempty.

By definition, $L$ consists of exactly those $y \in S$ satisfying $y \le x$ for every $x \in B$. Therefore every $x \in B$ is an upper bound of $L$. Since $B$ is nonempty ($H2$), $L$ is bounded above.

:::warrant[Where is the hypothesis that B is nonempty actually used?]
Every $x \in B$ serves as an upper bound of $L$. If $B$ were empty, no $x \in B$ would exist to witness that $L$ is bounded above (indeed, $L$ would equal all of $S$).
:::
::::

::::step[[Key Choice] Apply the Least-Upper-Bound Property to L]{uses="H1"}
Because $L \subseteq S$ is nonempty and bounded above, the least-upper-bound property of $S$ ($H1$) implies that $L$ has a supremum in $S$. Call it $\alpha = \sup L$.
::::

::::step[[Close Lower Bound] Show Alpha Is a Lower Bound of B]{uses="H1,H2,H3"}
If $\gamma < \alpha$, then by Definition 1.8 ([[ordered-set-and-least-upper-bound-property]]) $\gamma$ is not an upper bound of $L$, so $\gamma \notin B$ (since every member of $B$ is an upper bound of $L$).

By contrapositive, every $x \in B$ satisfies $\alpha \le x$. Thus $\alpha \in L$, meaning $\alpha$ is a lower bound of $B$.

:::warrant[Why does gamma not in B for all gamma less than alpha imply alpha is at most x?]
By trichotomy of the order on $S$, for any $x \in B$ the case $x < \alpha$ is ruled out, leaving $\alpha \le x$.
:::
::::

::::step[[Close Proof] Show No Element Greater Than Alpha Is a Lower Bound of B]{uses="H1" proves="G"}
If $\alpha < \beta$, then $\beta \notin L$, because $\alpha = \sup L$ is an upper bound of $L$ (so every element of $L$ satisfies $y \le \alpha$).

Thus $\alpha \in L$, whereas $\beta \notin L$ whenever $\beta > \alpha$. In other words, $\alpha$ is a lower bound of $B$, and no $\beta > \alpha$ is a lower bound of $B$. By Definition 1.8, $\alpha = \inf B$, establishing ($G$). $\blacksquare$
::::

:::::

:::remark[Bergman Alternative Phrasing for Steps 3 and 4]{foldable}
In his *Errata and Addenda* (p. 5), Bergman notes a direct equivalent phrasing: if $\alpha$ were not a lower bound of $B$, there would exist $x \in B$ with $x < \alpha$, contradicting that $x$ is an upper bound of $L$ and $\alpha = \sup L$. Conversely, every lower bound $y$ of $B$ lies in $L$, so $y \le \sup L = \alpha$, proving $\alpha = \inf B$.:sidenote[Bergman Q&A also reminds readers that Theorem 1.11 is not meant to be "obvious from the statement"—that is precisely why the proof constructs $L$ and checks both conditions of inf.]
:::

---

## 4. Triad of Examples, Stress-Test, and Converse

| Role | Set $B$ in Ordered Set $S$ | Behavior of $L$ and $\inf B$ | Lesson |
| :--- | :--- | :--- | :--- |
| **Standard** | $B = (0, 1]$ in $S = \mathbb{R}$ | $L = (-\infty, 0]$, $\sup L = 0 = \inf B$ | Half-open set has $\inf B \notin B$ yet $\sup L \in L$ |
| **Boundary** | $B = \{1/n : n \in \mathbb{N}\}$ in $\mathbb{R}$ | $L = (-\infty, 0]$, $\sup L = 0 = \inf B$ | Infinite sequence with no minimum still has $\inf B = 0$ |
| **Near-Miss** | $B = \emptyset$ in $S = \mathbb{R}$ | $L = \mathbb{R}$ has no upper bound | Violates $H2$ ($B \neq \emptyset$); $\inf \emptyset$ fails in $\mathbb{R}$ |

### Hypothesis Stress-Test and Converse Check

| Dropped Hypothesis | Counterexample | What Breaks? |
| :--- | :--- | :--- |
| Drop $H1$ ($S$ has LUB property) | $S = \mathbb{Q}$, $B = \{p \in \mathbb{Q} : p > 0,\, p^2 > 2\}$ | $L$ has no supremum in $\mathbb{Q}$, so $\inf B$ fails in $\mathbb{Q}$ |
| Drop $H2$ ($B \neq \emptyset$) | $S = \mathbb{R}$, $B = \emptyset$ | $L = \mathbb{R}$ is not bounded above, so $\sup L$ does not exist |
| Drop $H3$ ($B$ bounded below) | $S = \mathbb{R}$, $B = \mathbb{Z}$ | $L = \emptyset$, so $\sup L$ does not exist in $\mathbb{R}$ |

* **Is the converse true?** **Yes.** Reversing the order ($x \prec y \iff y < x$) swaps upper bounds with lower bounds and suprema with infima. Thus an ordered set $S$ has the least-upper-bound property if and only if it has the greatest-lower-bound property.:sidenote[Cummings (2019, §1.7) leaves the symmetric GLB proof as a companion exercise because the logic mirrors the LUB argument step for step.]

:::tip[30-Second Takeaway]
To get $\inf B$ from the least-upper-bound property alone, form the set $L$ of all lower bounds of $B$. Since $B$ is bounded below, $L$ is nonempty; since $B$ is nonempty, every element of $B$ bounds $L$ above. Hence $\alpha = \sup L$ exists and equals $\inf B$, with no subtraction or negation needed.
:::
