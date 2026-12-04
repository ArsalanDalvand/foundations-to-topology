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
We do not need to postulate both a least-upper-bound axiom and a greatest-lower-bound axiom for an ordered set. Rudin Theorem 1.11 shows that the least-upper-bound property alone automatically guarantees the existence of infima: the greatest lower bound of a set $B$ is simply the supremum of the set $L$ of all lower bounds of $B$.
:::

---

## 1. Formal Statement (Rudin Theorem 1.11)

:::theorem[Least-Upper-Bound Property Implies Greatest-Lower-Bound Property]{#statement}
Suppose :hyp[$S$ is an ordered set with the least-upper-bound property]{#H1}, :hyp[$B \subseteq S$ is nonempty]{#H2}, and :hyp[$B$ is bounded below]{#H3}. Let $L$ be the set of all lower bounds of $B$. Then :goal[$\alpha = \sup L$ exists in $S$, and $\alpha = \inf B$; in particular, $\inf B$ exists in $S$]{#G} (Rudin Theorem 1.11, p. 5).
:::

---

## 2. Duality and Converse

* **Status of the converse:** The converse also holds. Reversing the order relation ($x \prec y \iff y < x$) swaps upper bounds with lower bounds and suprema with infima.
* **Equivalence:** Consequently, an ordered set $S$ has the least-upper-bound property if and only if it has the greatest-lower-bound property. Notice that the proof uses only the order relation on $S$ and never requires negation ($-x$) or field operations.

---

## 3. Formal Proof (Rudin Theorem 1.11)

:::::proof[Verbatim Proof of Rudin Theorem 1.11]{foldable}

::::step[Step 1: Verify L Is Nonempty and Bounded Above]{uses="H2,H3" cites="ordered-set-and-least-upper-bound-property"}
Since $B$ is bounded below ($H3$), the set $L$ of all lower bounds of $B$ is nonempty.

By definition, $L$ consists of exactly those $y \in S$ satisfying $y \le x$ for every $x \in B$. Therefore every $x \in B$ is an upper bound of $L$. Since $B$ is nonempty ($H2$), $L$ is bounded above.

:::warrant[Where is the hypothesis that B is nonempty actually used?]
Every $x \in B$ serves as an upper bound of $L$. If $B$ were empty, no such $x \in B$ would exist to witness that $L$ is bounded above (indeed, $L$ would equal all of $S$).
:::
::::

::::step[Step 2: Apply the Least-Upper-Bound Property to L]{uses="H1"}
Because $L \subseteq S$ is nonempty and bounded above, the least-upper-bound property of $S$ ($H1$) implies that $L$ has a supremum in $S$. Call it $\alpha = \sup L$.
::::

::::step[Step 3: Show Alpha Is a Lower Bound of B]{uses="H1,H2,H3"}
If $\gamma < \alpha$, then by Definition 1.8 ([[ordered-set-and-least-upper-bound-property]]) $\gamma$ is not an upper bound of $L$, hence $\gamma \notin B$ (since every member of $B$ is an upper bound of $L$).

By contrapositive, every $x \in B$ satisfies $\alpha \le x$. Thus $\alpha \in L$, meaning $\alpha$ is a lower bound of $B$.

:::warrant[Why does gamma not in B for all gamma less than alpha imply alpha is at most x for all x in B?]
By trichotomy of the order on $S$, for any $x \in B$ the condition $x < \alpha$ is ruled out, leaving $\alpha \le x$.
:::
::::

::::step[Step 4: Show No Element Greater Than Alpha Is a Lower Bound of B]{uses="H1" proves="G"}
If $\alpha < \beta$, then $\beta \notin L$, because $\alpha = \sup L$ is an upper bound of $L$ (so every element of $L$ is $\le \alpha$).

We have shown that $\alpha \in L$, whereas $\beta \notin L$ whenever $\beta > \alpha$. In other words, $\alpha$ is a lower bound of $B$, and no $\beta > \alpha$ is a lower bound of $B$. By Definition 1.8, $\alpha = \inf B$, establishing ($G$). $\blacksquare$
::::

:::::

:::remark[Bergman Alternative Phrasing for Steps 3 and 4]{foldable}
In his *Errata and Addenda* (p. 5), Bergman suggests an equivalent direct phrasing of the final lines: if $\alpha$ were not a lower bound of $B$, there would exist $x \in B$ with $x < \alpha$, contradicting that $x$ is an upper bound of $L$ and $\alpha = \sup L$. Conversely, any lower bound $y$ of $B$ lies in $L$, so $y \le \sup L = \alpha$, proving $\alpha = \inf B$.
:::
