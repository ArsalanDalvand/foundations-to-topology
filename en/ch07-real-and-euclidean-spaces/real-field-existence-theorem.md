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
The rational numbers $\mathbb{Q}$ form an ordered field ([[ordered-field-and-order-props]]), yet [[theorem-irrationality-of-sqrt2]] shows that $\mathbb{Q}$ has order gaps and fails the least-upper-bound property. Rudin Theorem 1.19 asserts that there exists a larger ordered field $\mathbb{R}$ containing $\mathbb{Q}$ as a subfield in which every nonempty bounded-above subset has a supremum. This completeness axiom is the foundation of real analysis.
:::

---

## 1. Formal Statement (Rudin Theorem 1.19)

Rudin states the existence of the real field as the central structural theorem of the real number system:

:::theorem[Existence of the Real Field]{#statement}
:goal[There exists an ordered field $\mathbb{R}$ which has the least-upper-bound property. Moreover, $\mathbb{R}$ contains $\mathbb{Q}$ as a subfield.]{#G} (Rudin Theorem 1.19, p. 8.)
:::

In Rudin's precise terminology, saying that $\mathbb{R}$ contains $\mathbb{Q}$ as a subfield means three things simultaneously:

1. $\mathbb{Q} \subseteq \mathbb{R}$ as sets.
2. The operations of addition and multiplication in $\mathbb{R}$, when restricted to elements of $\mathbb{Q}$, coincide with the usual operations on rational numbers.
3. The positive rational numbers are positive elements of $\mathbb{R}$ (so the order on $\mathbb{R}$ extends the usual order on $\mathbb{Q}$).

The members of $\mathbb{R}$ are called **real numbers**.

---

## 2. Immediate Structural Consequences

Once the existence of $\mathbb{R}$ is established, all general properties of ordered sets and ordered fields apply automatically:

* **Greatest-lower-bound property:** Because $\mathbb{R}$ has the least-upper-bound property, [[theorem-lub-implies-glb]] guarantees that every nonempty subset of $\mathbb{R}$ that is bounded below has a greatest lower bound (infimum) in $\mathbb{R}$.
* **Full arithmetic and inequality calculus:** Every algebraic law from [[field-axioms-and-arithmetic-props]] and every sign and inequality rule from [[ordered-field-and-order-props]] holds in $\mathbb{R}$.
* **Uniqueness up to isomorphism:** Although Theorem 1.19 states existence, any two ordered fields with the least-upper-bound property are isomorphic as ordered fields. Thus we speak of *the* real field $\mathbb{R}$.

---

## 3. Construction Note (Optional Enrichment)

Rudin does not prove Theorem 1.19 in the main body of the section; instead, he builds $\mathbb{R}$ explicitly from $\mathbb{Q}$ in an appendix.

:::remark[Dedekind-Cut Construction in Rudin Appendix]{foldable}
In Rudin's Appendix (pp. 17–21), $\mathbb{R}$ is constructed as the set of all *Dedekind cuts* of $\mathbb{Q}$: nonempty proper subsets $\alpha \subsetneq \mathbb{Q}$ that are closed downward and have no largest element, ordered by strict set inclusion ($\alpha < \beta \iff \alpha \subsetneq \beta$). As Bergman notes (errata to p. 19), the Archimedean property of $\mathbb{Q}$ used inside that construction is elementary and does not depend circularly on [[archimedean-property-and-density-of-q]].
:::
