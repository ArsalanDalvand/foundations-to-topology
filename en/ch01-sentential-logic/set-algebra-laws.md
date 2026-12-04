---
uid: MK-4KC9FE
kind: assertion
subtype: identity
slug: set-algebra-laws
status: canonical
schema_version: 2.0.0
lang: en
title_fa: قوانین جبر مجموعه‌ها
title_en: Laws of Set Algebra
aliases: []
slogan_fa: استخراج اتحادهای مجموعه‌ای از هم‌ارزی‌های منطق گزاره‌ای
slogan_en: Deriving set identities directly from logical equivalences via elementhood analysis
msc_primary: '03E02'
tracks:
- pure_university
- cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: understand
bloom_knowledge: conceptual
dok: 2
verification_tier: L0_schema
sources:
- velleman-3e#Sec1.4:p38-41
authors:
- human:arsalan-dalvand
created: '2026-12-03T20:06:37Z'
updated: '2026-12-03T20:06:37Z'
rel_depends_sig:
- set-intersection-union-and-difference
rel_requires:
- set-intersection-union-and-difference
- de-morgans-and-algebraic-logic-laws
tags: []
---

:::abstract[Core Message and Intuition]
Because two sets are equal whenever they have the exact same elements, every algebraic equivalence of sentential logic in [[de-morgans-and-algebraic-logic-laws]] induces a corresponding identity for sets. Translating membership statements into logical form turns set identities into routine logical equivalence chains.
:::

---

## 1. Formal Statement

:::theorem[Distributive and Difference-Intersection Set Identities]{#statement}
Let :hyp[$A$, $B$, and $C$ be arbitrary sets]{#H1}. Then the following :goal[set algebra identities hold]{#G} (Velleman, §1.4, pp. 39–41):

$$
\begin{aligned}
A \cap (B \cup C) &= (A \cap B) \cup (A \cap C) && \text{(Distributive law 1)} \\
A \cup (B \cap C) &= (A \cup B) \cap (A \cup C) && \text{(Distributive law 2)} \\
A \setminus (B \cap C) &= (A \setminus B) \cup (A \setminus C) && \text{(Difference De Morgan law)}
\end{aligned}
$$
:::

---

## 2. Scope and Verification Methods

* **Universal validity:** These identities hold for **all** sets $A, B, C$ with no disjointness or subset assumptions required.
* **Two complementary checks:** Venn diagrams (see [[venn-diagram-set-operations-lab]]) provide visual confirmation for up to three sets, whereas elementhood logical-form proofs establish the identities rigorously for all sets.

---

## 3. Formal Proof

:::proof[Proof by Logical Equivalence (Velleman, §1.4, pp. 39–41)]{foldable}
For the first distributive law, expand the logical form of membership for an arbitrary object $x$ (Example 1.4.4):

$$
\begin{aligned}
x \in A \cap (B \cup C)
  &\iff x \in A \land x \in (B \cup C) && \text{(def. of } \cap\text{)} \\
  &\iff x \in A \land (x \in B \lor x \in C) && \text{(def. of } \cup\text{)} \\
  &\iff (x \in A \land x \in B) \lor (x \in A \land x \in C) && \text{(distributive law)} \\
  &\iff x \in (A \cap B) \lor x \in (A \cap C) && \text{(def. of } \cap\text{)} \\
  &\iff x \in (A \cap B) \cup (A \cap C) && \text{(def. of } \cup\text{).}
\end{aligned}
$$

Since both sets have the exact same elements, $A \cap (B \cup C) = (A \cap B) \cup (A \cap C)$. The second distributive law follows identically from the dual distributive law of $\lor$ over $\land$.

For the difference identity, apply De Morgan's law and distributivity:

$$
\begin{aligned}
x \in A \setminus (B \cap C)
  &\iff x \in A \land \neg(x \in B \land x \in C) && \text{(def. of } \setminus, \cap\text{)} \\
  &\iff x \in A \land (x \notin B \lor x \notin C) && \text{(De Morgan's law)} \\
  &\iff (x \in A \land x \notin B) \lor (x \in A \land x \notin C) && \text{(distributive law)} \\
  &\iff (x \in A \setminus B) \lor (x \in A \setminus C) && \text{(def. of } \setminus\text{)} \\
  &\iff x \in (A \setminus B) \cup (A \setminus C) && \text{(def. of } \cup\text{).}
\end{aligned}
$$

Hence $A \setminus (B \cap C) = (A \setminus B) \cup (A \setminus C)$. $\blacksquare$
:::
