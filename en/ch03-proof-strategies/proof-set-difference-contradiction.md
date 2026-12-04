---
uid: MK-QTS7EG
kind: proof
subtype: rigorous
slug: proof-set-difference-contradiction
status: canonical
schema_version: 2.0.0
lang: en
title_fa: برهان قضیه تفاضل مجموعه‌ها با خلف
title_en: Proof of Set Difference Contradiction Theorem
aliases: []
slogan_fa: اثبات با فرض خلف و رسیدن به تناقض در عضویت مجموعه‌ای
slogan_en: Rigorous contradiction proof for set difference membership
msc_primary: '03E02'
tracks:
- pure_university
- cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: apply
bloom_knowledge: procedural
dok: 2
verification_tier: L0_schema
proof_methods:
- contradiction
is_constructive: false
sources:
- velleman-3e#Sec3.2:p106-107
authors:
- human:arsalan-dalvand
created: '2026-12-03T20:37:01Z'
updated: '2026-12-03T20:37:01Z'
rel_proves:
- theorem-set-difference-contradiction
rel_depends_proof:
- set-intersection-union-and-difference
- subset-and-set-equality
rel_uses_technique:
- strategy-reexpressing-negations-and-contradiction
tags:
- proof-strategies
- contradiction
- set-difference
- stage1-english
---

:::abstract[Proof Map and Key Idea]
* **Primary Strategy:** Conditional setup combined with proof by contradiction ([[strategy-reexpressing-negations-and-contradiction]], Velleman §3.2, Example 3.2.3, pp. 106–107).
* **Three-Line Path:** Assume $x \in A \setminus C$ to get $x \in A$ and $x \notin C$ $\to$ assume $x \notin B$ for contradiction so $x \in A \setminus B$ $\to$ use $A \setminus B \subseteq C$ to deduce $x \in C$, contradicting $x \notin C$.
* **Why This Idea Works:** The atomic goal $x \in B$ has no top-level logical connective, so assuming $x \notin B$ supplies the missing ingredient to form $x \in A \setminus B$ and unlock the subset given.
:::

---

## 1. Givens and Goal Scratch Work

Unpacking the conditional goal $x \in A \setminus C \to x \in B$ adds $x \in A \setminus C$ to the givens. Assuming $x \notin B$ for contradiction, expanding $x \in A \setminus C$ via [[set-intersection-union-and-difference]], and targeting the negated given $x \notin C$ transforms the problem as follows (Velleman §3.2, pp. 106–107):

::::split
:::pane[Givens]
* $A, B$, and $C$ are sets (`#H1`)
* $A \setminus B \subseteq C$ (`#H2`)
* $x \in A$ (from $x \in A \setminus C$)
* $x \notin C$ (from $x \in A \setminus C$)
* $x \notin B$ (assumption for contradiction)
:::

:::pane[Goal]
* **Initial Goal:** $x \in A \setminus C \to x \in B$
* **After Conditional Strategy:** $x \in B$
* **After Contradiction Strategy:** Contradiction
* **Targeted Goal (against $x \notin C$):** $x \in C$
:::
::::

Notice why we target $x \notin C$ instead of $x \notin B$: targeting $x \notin B$ would simply reset the goal to $x \in B$, returning us to the start.

---

## 2. Interactive Formal Proof

:::::proof[Complete Formal Proof]

::::step[Step 1: Assume the antecedent and unpack set difference]{uses="H1" cites="set-intersection-union-and-difference"}
Suppose $x \in A \setminus C$. By the definition of set difference ([[set-intersection-union-and-difference]]), this means that

$$
x \in A \quad \text{and} \quad x \notin C.
$$

:::warrant[Why can we assume the antecedent and split it?]
To prove a conditional goal $P \to Q$, we assume $P$ and deduce $Q$ ([[givens-goal-proof-framework]]). Because $A$ and $C$ are sets (`#H1`), membership in $A \setminus C$ is defined as $x \in A \land x \notin C$.
:::
::::

::::step[Step 2: Assume the negation of the consequent and form membership in the difference]{uses="H1" cites="set-intersection-union-and-difference"}
Suppose, for the sake of contradiction, that $x \notin B$. Since we already know $x \in A$ from Step 1 and now have $x \notin B$, the definition of set difference gives

$$
x \in A \setminus B.
$$

:::warrant[Why does combining two givens yield membership in the difference?]
By [[set-intersection-union-and-difference]], an object $x$ belongs to $A \setminus B$ precisely when $x \in A$ and $x \notin B$. Both conditions are now in our givens list.
:::
::::

::::step[Step 3: Apply the subset inclusion to deduce membership in C]{uses="H2" cites="subset-and-set-equality"}
Since $x \in A \setminus B$ and $A \setminus B \subseteq C$ (`#H2`), it follows by the definition of subset ([[subset-and-set-equality]]) that

$$
x \in C.
$$

:::warrant[How does the subset hypothesis apply to x?]
By [[subset-and-set-equality]], $A \setminus B \subseteq C$ means $\forall y\,(y \in A \setminus B \to y \in C)$. Instantiating with $y = x$ and applying modus ponens to $x \in A \setminus B$ yields $x \in C$.
:::
::::

::::step[Step 4: Reach a contradiction and conclude the conditional]{uses="H1,H2" proves="G"}
The conclusion $x \in C$ contradicts the fact $x \notin C$ established in Step 1. Therefore our contradiction assumption $x \notin B$ must be false, so $x \in B$. Thus, if $x \in A \setminus C$ then $x \in B$. $\blacksquare$

:::warrant[Why does the contradiction refute the inner assumption rather than the earlier givens?]
The assumption $x \notin B$ is nested inside the scope of `#H1`, `#H2`, and $x \in A \setminus C$. Under those standing assumptions, deriving a contradiction proves that $x \notin B$ cannot hold, which establishes $x \in B$ (Velleman §3.2, pp. 104, 107).
:::
::::

::::step[Distractor Step: Conclude membership in B directly from A without using the subset inclusion]{distractor reason="Without hypothesis H2, knowing x is in A and not in C does not force x to be in B (for example, A = singleton 1, B and C empty, and x = 1)."}
Since $x \in A$ and $x \notin C$, it immediately follows that $x \in B$.
::::

:::::

---

* **Nature of Proof:** Non-constructive (`is_constructive: false`); membership $x \in B$ is established indirectly by deriving a contradiction from $x \notin B$.
