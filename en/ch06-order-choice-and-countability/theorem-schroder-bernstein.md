---
uid: MK-7C2Y4P
kind: assertion
subtype: theorem
slug: theorem-schroder-bernstein
status: canonical
schema_version: 2.0.0
lang: en
title_fa: قضیهٔ شرودر-برنشتاین
title_en: The Schröder-Bernstein Theorem
aliases: []
slogan_fa: اگر دو مجموعه بر یکدیگر برتری داشته باشند، آنگاه هم‌توانند
slogan_en: Mutual cardinal dominance between two sets implies equipotence
msc_primary: '03E10'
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
  - halmos-nst#Sec22
authors:
  - human:arsalan-dalvand
created: '2026-12-03T21:45:01Z'
updated: '2026-12-03T21:45:01Z'
rel_requires:
  - equipotence-and-dominance
tags:
  - schroder-bernstein
  - equipotence
  - dominance
  - cardinality
  - halmos
  - stage1-english
---

:::abstract[Core Message and Intuition]
Constructing an explicit bijection between two infinite sets is often awkward, whereas writing down one injection in each direction is easy. The Schröder–Bernstein Theorem (Halmos §22) proves that mutual cardinal dominance suffices for equipotence, supplying the antisymmetry property that makes dominance behave like a partial order up to [[equipotence-and-dominance]].
:::

---

## 1. Formal Statement

Recall from [[equipotence-and-dominance]] that $Y$ *dominates* $X$, written $X \precsim Y$, when there exists an injection from $X$ into $Y$, and $X \sim Y$ when there exists a bijection between $X$ and $Y$.

:::theorem[Schröder-Bernstein Theorem]{#statement}
Let $X$ and $Y$ be sets. If :hyp[$X \precsim Y$ (there exists an injection $f : X \to Y$)]{#H1} and :hyp[$Y \precsim X$ (there exists an injection $g : Y \to X$)]{#H2}, then :goal[$X \sim Y$ (there exists a bijection $h : X \to Y$)]{#G} (Halmos §22).
:::

---

## 2. Converse, Antisymmetry, and Comparability

* **Status of the converse:** The converse holds trivially. If $X \sim Y$, then any bijection $h : X \to Y$ is an injection from $X$ into $Y$, and its inverse $h^{-1} : Y \to X$ (see [[inverse-functions-and-invertibility-criterion]]) is an injection from $Y$ into $X$, so $X \precsim Y$ and $Y \precsim X$.
* **Antisymmetry up to equipotence:** Unlike a literal partial order ([[partial-and-total-orders]]), $X \precsim Y$ and $Y \precsim X$ does not imply $X = Y$; equivalent sets need not be identical. Instead, mutual dominance implies $X \sim Y$.
* **No Axiom of Choice required:** The ancestry-chain proof in [[proof-schroder-bernstein]] is completely constructive given $f$ and $g$, requiring neither [[axiom-of-choice]] nor the well-ordering theorem.
* **Comparability of sets (Halmos §22):** Domination is in fact total—for any two sets $X$ and $Y$, either $X \precsim Y$ or $Y \precsim X$. Halmos notes that this comparability theorem follows from well-ordering both $X$ and $Y$ (which does rely on [[axiom-of-choice]]) and applying the comparability theorem for well-ordered sets.

---

## 3. Formal Proof

:::proof[Complete Formal Proof]{foldable}
![[proof-schroder-bernstein]]
:::
