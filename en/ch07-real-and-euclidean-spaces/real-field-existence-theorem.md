---
uid: MK-9SSPTS
kind: assertion
subtype: theorem
slug: real-field-existence-theorem
status: canonical
schema_version: 2.0.0
lang: en
title_fa: ۱.۱۹ — قضیهٔ وجود میدان مرتب اعداد حقیقی
title_en: 1.19 — Existence of the Ordered Field of Real Numbers
aliases: []
slogan_fa: وجود میدان مرتب R دارای خاصیت کوچک‌ترین کران بالا و شامل میدان گویاها به‌عنوان زیرمیدان
slogan_en: Existence of an ordered field R with the least-upper-bound property containing Q as a subfield
msc_primary: '26A03'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: understand
bloom_knowledge: conceptual
dok: 3
verification_tier: L0_schema
sources:
  - rudin-pma-3e#Sec1.19:p8-9
  - bergman-m104-qa#bqa-11,12,13:p8
  - alcock-think-analysis#Sec10.5:p212-215
  - tao-analysis1-2023#Sec5.1-5.5:p82-104
  - cummings-real-analysis#Sec1.6:p22
  - su-real-analysis-lectures#Lec03-04
authors:
  - human:arsalan-dalvand
created: '2026-12-03T22:47:29Z'
updated: '2026-12-03T22:47:29Z'
rel_requires:
  - ordered-field-and-order-props
  - theorem-lub-implies-glb
tags:
  - real-numbers
  - completeness
  - ordered-field
  - least-upper-bound
  - rudin
  - stage1-english
---

:::abstract[Core Message and Intuition]
The rational numbers $\mathbb{Q}$ satisfy every field and order axiom ([[ordered-field-and-order-props]]), yet [[theorem-irrationality-of-sqrt2]] shows that $\mathbb{Q}$ still has order gaps. Rudin Theorem 1.19 asserts that a larger ordered field $\mathbb{R}$ exists, contains $\mathbb{Q}$ as an order-compatible subfield, and satisfies the least-upper-bound property—closing every gap in the number line.
:::

---

## 1. Motivation and Formal Statement (Rudin Theorem 1.19)

As Alcock (§10.5, pp. 212–215) emphasizes, $\mathbb{Q}$ and $\mathbb{R}$ share all fifteen field and order axioms. Without an extra completeness principle, bounded monotone sequences like $1.7, 1.73, 1.732, \dots$ could live in $\mathbb{Q}$ yet fail to converge, and the Intermediate Value Theorem would break.:sidenote[Alcock (2014, §10.5, pp. 213–214) remarks that completeness formalizes the everyday assumption that the number line has no holes.]

:::theorem[Existence of the Real Field]{#statement}
:goal[There exists an ordered field $\mathbb{R}$ which has the least-upper-bound property. Moreover, $\mathbb{R}$ contains $\mathbb{Q}$ as a subfield.]{#G} (Rudin Theorem 1.19, p. 8.)
:::

**In plain terms:** There is a genuine number system $\mathbb{R}$ where all familiar arithmetic and inequality rules work, every rational number keeps its exact arithmetic and order behavior, and no nonempty bounded-above set is ever left without a supremum.

* **Game Semantics (LUB Property of $\mathbb{R}$):** An **Adversary** hands you any nonempty subset $E \subseteq \mathbb{R}$ together with an upper bound $\beta \in \mathbb{R}$. The **Prover** always wins by returning a real number $\alpha = \sup E \in \mathbb{R}$ that no smaller $\gamma < \alpha$ can replace as an upper bound.

In Rudin's precise sense, saying that $\mathbb{R}$ contains $\mathbb{Q}$ as a subfield means three things simultaneously:

1. **(a)** $\mathbb{Q} \subseteq \mathbb{R}$ as sets.
2. **(b)** Addition and multiplication in $\mathbb{R}$, when restricted to elements of $\mathbb{Q}$, agree with the usual operations on $\mathbb{Q}$.
3. **(c)** The positive rational numbers are positive elements of $\mathbb{R}$, so the order on $\mathbb{R}$ extends the usual order on $\mathbb{Q}$.:sidenote[Bergman Q&A (bqa-12): algebraic subfield containment alone does not force the order on $\mathbb{Q}$ to match the order on $\mathbb{R}$, so positivity preservation must be stated explicitly.]

The members of $\mathbb{R}$ are called **real numbers**.

---

## 2. Bergman Q&A Clarifications and Immediate Consequences

Once we have the existence of $\mathbb{R}$, every general theorem for ordered sets and ordered fields applies immediately:

* **Unboundedness of $\mathbb{R}$ vs. the LUB property (Bergman Q&A, bqa-11):** Students often ask: "If $\mathbb{R}$ runs from $-\infty$ to $+\infty$, how can $\mathbb{R}$ have the least-upper-bound property?" The phrase does *not* claim that $\mathbb{R}$ itself has a supremum; by Definition 1.10, it means every *nonempty subset* $E \subseteq \mathbb{R}$ that *is bounded above* has a supremum in $\mathbb{R}$.
* **Greatest-lower-bound property:** Because $\mathbb{R}$ has the least-upper-bound property, [[theorem-lub-implies-glb]] guarantees that every nonempty bounded-below subset of $\mathbb{R}$ has an infimum in $\mathbb{R}$.
* **Full arithmetic and order calculus:** Every algebraic law from [[field-axioms-and-arithmetic-props]] and every inequality rule from [[ordered-field-and-order-props]] holds in $\mathbb{R}$.
* **Uniqueness up to isomorphism (Bergman Q&A, bqa-13):** Literally, any set in bijection with $\mathbb{R}$ can copy its operations, so $\mathbb{R}$ is not unique as a raw set. Up to ordered-field isomorphism, however, every complete ordered field is isomorphic to $\mathbb{R}$.:sidenote[Cummings (2019, §1.6, p. 22) proves Theorem 1.20 as existence and uniqueness up to isomorphism; Rudin places existence in §1.19 and constructs $\mathbb{R}$ in the Appendix.]

---

## 3. Triad of Examples and Hypothesis Stress-Test

| Role | Number System | Field? | Ordered? | LUB Property? | Lesson |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Standard** | $\mathbb{R}$ (real numbers) | Yes | Yes | Yes | Unique complete ordered field up to isomorphism |
| **Boundary** | $\mathbb{Q}$ (rational numbers) | Yes | Yes | No | Shares all 15 field/order axioms yet misses $\sup \{p : p^2 < 2\}$ |
| **Near-Miss** | $\mathbb{C}$ (complex numbers) | Yes | No | N/A | Extends $\mathbb{R}$, yet $i^2 = -1 < 0$ prevents any field order |

### Hypothesis Stress-Test and Converse Check

| Modification | Does It Still Work? | Reason |
| :--- | :--- | :--- |
| Drop "nonempty" in LUB | Fails | $\emptyset \subseteq \mathbb{R}$ is bounded above by every $x \in \mathbb{R}$, so $\sup \emptyset$ fails in $\mathbb{R}$ |
| Drop "bounded above" in LUB | Fails | $\mathbb{N} \subseteq \mathbb{R}$ and $\mathbb{R}$ itself have no finite upper bound in $\mathbb{R}$ |
| Drop positivity preservation | Fails for order embedding | Algebraic subfield $\mathbb{Q} \subseteq \mathbb{R}$ would not guarantee $a <_{\mathbb{Q}} b \iff a <_{\mathbb{R}} b$ |

* **Is the converse true?** Every ordered field with the LUB property automatically contains an order-isomorphic copy of $\mathbb{Q}$ (generated by $1$). Conversely, containing $\mathbb{Q}$ as an ordered subfield does *not* force the LUB property: both $\mathbb{Q}$ and $\mathbb{Q}(\sqrt{2})$ fail completeness.

---

## 4. Construction Note (Optional Enrichment)

Rudin postpones proving Theorem 1.19 to the Chapter 1 Appendix (pp. 17–21), whereas Terence Tao (Ch. 5, pp. 82–104) builds $\mathbb{R}$ from equivalence classes of Cauchy sequences in $\mathbb{Q}$.:sidenote[Both Dedekind cuts and Cauchy sequences produce the exact same structure up to ordered-field isomorphism.]

:::remark[Dedekind-Cut Construction in Rudin Appendix]{foldable}
In Rudin's Appendix (pp. 17–21), $\mathbb{R}$ is constructed as the set of all *Dedekind cuts* of $\mathbb{Q}$: nonempty proper subsets $\alpha \subsetneq \mathbb{Q}$ that are closed downward and have no largest element, ordered by strict set inclusion ($\alpha < \beta \iff \alpha \subsetneq \beta$). As Bergman notes (errata to p. 19), the Archimedean property of $\mathbb{Q}$ used inside that construction is elementary and does not depend circularly on [[archimedean-property-and-density-of-q]].
:::

:::tip[30-Second Takeaway]
Theorem 1.19 declares that there is a complete ordered field $\mathbb{R}$ extending $\mathbb{Q}$ with compatible arithmetic and order. Completeness does not mean $\mathbb{R}$ itself is bounded above; it means every nonempty bounded-above subset of $\mathbb{R}$ has a least upper bound in $\mathbb{R}$—the single axiom separating $\mathbb{R}$ from $\mathbb{Q}$.
:::
