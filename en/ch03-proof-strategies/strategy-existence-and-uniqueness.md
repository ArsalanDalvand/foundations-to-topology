---
uid: MK-X6DWYE
kind: technique
subtype: proof_strategy
slug: strategy-existence-and-uniqueness
status: canonical
schema_version: 2.0.0
lang: en
title_fa: استراتژی برهان وجود و یکتایی
title_en: Existence and Uniqueness Proof Strategy
aliases: []
slogan_fa: اثبات وجود شاهد و نشان دادن یکتا بودن آن
slogan_en: Proving existence and uniqueness in two distinct parts
msc_primary: '03B10'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: apply
bloom_knowledge: procedural
dok: 2
sources:
  - velleman-3e#Sec3.6:p153-160
authors:
  - human:arsalan-dalvand
created: '2026-12-03T20:37:01Z'
updated: '2026-12-03T20:37:01Z'
rel_requires:
  - existential-quantifier
  - strategy-proving-existential-goals
  - strategy-proving-universal-goals
tags:
  - proof-strategies
  - existence-and-uniqueness
  - quantifiers
  - stage1-english
---

:::abstract[Core Technique and Trigger Cues]
A goal of the form $\exists! x\, P(x)$ ("there is a unique $x$ such that $P(x)$") asserts both that at least one witness satisfies $P$ and that no two distinct objects do. Velleman §3.6 (pp. 153–160) develops two standard proof templates for $\exists! x\, P(x)$ and one rule for using a given $\exists! x\, P(x)$.
:::

---

## 1. Three Equivalent Formulations of $\exists! x\, P(x)$ (Example 3.6.1, pp. 153–156)

Starting from the definition $\exists x\,(P(x) \land \neg \exists y\,(P(y) \land y \neq x))$, pushing the negation inward via [[quantifier-negation-laws]], [[de-morgans-and-algebraic-logic-laws]], and [[conditional-laws]] yields $\exists x\,(P(x) \land \forall y\,(P(y) \to y = x))$.

**Example 3.6.1 (Velleman, pp. 154–156).** The following three formulas are logically equivalent:

1. $\exists x\,(P(x) \land \forall y\,(P(y) \to y = x))$.
2. $\exists x \forall y\,(P(y) \leftrightarrow y = x)$.
3. $\exists x\, P(x) \land \forall y \forall z\,((P(y) \land P(z)) \to y = z)$.

Velleman proves this equivalence using the **cyclic shortcut** $1 \to 2$, $2 \to 3$, and $3 \to 1$ (three conditional proofs instead of six):

* **$1 \to 2$:** Instantiate $x_0$ with $P(x_0)$ and $\forall y\,(P(y) \to y = x_0)$. For arbitrary $y$, $P(y) \to y = x_0$ is given, and $y = x_0 \to P(y)$ follows from $P(x_0)$.
* **$2 \to 3$:** Instantiate $x_0$ with $\forall y\,(P(y) \leftrightarrow y = x_0)$. Setting $y = x_0$ gives $P(x_0)$, proving $\exists x\, P(x)$. If $P(y)$ and $P(z)$, then $y = x_0$ and $z = x_0$, so $y = z$.
* **$3 \to 1$:** Instantiate $x_0$ with $P(x_0)$ from the first conjunct. For arbitrary $y$ with $P(y)$, the second conjunct applied to $x_0$ and $y$ gives $y = x_0$. $\blacksquare$

---

## 2. Method 1: Separate Existence and Uniqueness (pp. 156–158)

The most common strategy proves Statement 3 of Example 3.6.1 as two independent subgoals via [[strategy-conjunction-and-biconditional-proofs]]:

::::split
:::pane[Existence Subgoal]
* **Goal:** $\exists x\, P(x)$.
* **Method:** Exhibit a specific witness $x$ and prove $P(x)$ using [[strategy-proving-existential-goals]].
:::
:::pane[Uniqueness Subgoal]
* **Goal:** $\forall y \forall z\,((P(y) \land P(z)) \to y = z)$.
* **Method:** Let $y$ and $z$ be arbitrary, assume $P(y)$ and $P(z)$, and prove $y = z$ using [[strategy-proving-universal-goals]].
:::
::::

### Worked Example 3.6.2 (Velleman, pp. 157–158)

**Theorem.** There is a unique set $A$ such that for every set $B$, $A \cup B = B$.

:::::proof[Proof of Example 3.6.2]
::::step[Existence]
Let $A = \emptyset$. Clearly $\forall B\,(\emptyset \cup B = B)$, so $\emptyset$ has the required property.
:::warrant
Exhibits the witness $A = \emptyset$ for $\exists A \forall B\,(A \cup B = B)$.
:::
::::
::::step[Uniqueness]
Suppose $C$ and $D$ are sets such that $\forall B\,(C \cup B = B)$ and $\forall B\,(D \cup B = B)$. Applying the first assumption to $B = D$ gives $C \cup D = D$, and applying the second to $B = C$ gives $D \cup C = C$. Since $C \cup D = D \cup C$, we conclude $C = D$. $\blacksquare$
:::warrant
Applies universal instantiation ([[strategy-using-quantified-givens]]) with cross-substitution ($B = D$ and $B = C$) and commutativity of union ([[set-algebra-laws]]).
:::
::::
:::::

---

## 3. Method 2: Combined Witness and Uniqueness (pp. 158–159)

Alternatively, prove Statement 1 of Example 3.6.1 directly: choose a specific witness $x$, verify $P(x)$, and then prove $\forall y\,(P(y) \to y = x)$. Often the scratch-work algebra that discovers $x$ also proves that any solution $z$ must equal $x$.

### Worked Example 3.6.3 (Velleman, pp. 158–159)

**Theorem.** For every real number $x$, if $x \neq 2$, then there is a unique real number $y$ such that $2y / (y + 1) = x$.

:::::proof[Proof of Example 3.6.3]
::::step[Construct witness and verify existence]
Let $x \in \mathbb{R}$ with $x \neq 2$. Set $y = x / (2 - x)$, which is defined since $x \neq 2$. Then
$$\frac{2y}{y + 1} = \frac{\frac{2x}{2 - x}}{\frac{x}{2 - x} + 1} = \frac{\frac{2x}{2 - x}}{\frac{2}{2 - x}} = x.$$
:::warrant
Scratch work solves $2y / (y + 1) = x$ for $y = x / (2 - x)$; only the forward verification appears in the existence step.
:::
::::
::::step[Verify uniqueness against the chosen witness]
To see that $y$ is unique, suppose $z \in \mathbb{R}$ satisfies $2z / (z + 1) = x$. Then $2z = x(z + 1)$, so $z(2 - x) = x$. Since $x \neq 2$, dividing both sides by $2 - x$ gives $z = x / (2 - x) = y$. $\blacksquare$
:::warrant
Proves $\forall z\,(2z/(z+1) = x \to z = y)$ using the same algebraic steps as the scratch work.
:::
::::
:::::

---

## 4. Using a Given of the Form $\exists! x\, P(x)$ (pp. 159–160)

To use a given $\exists! x\, P(x)$, split it into two givens: $\exists x\, P(x)$ and $\forall y \forall z\,((P(y) \land P(z)) \to y = z)$. Instantiate the first with a fresh name $x_0$ satisfying $P(x_0)$, and use the second whenever two objects $y, z$ both satisfy $P$ to conclude $y = z$.

### Worked Example 3.6.4 (Velleman, p. 160)

**Theorem.** Suppose $A$, $B$, and $C$ are sets, $A \cap B \neq \emptyset$, $A \cap C \neq \emptyset$, and $A$ has exactly one element. Then $B \cap C \neq \emptyset$.

*Proof (Velleman).* Since $A \cap B \neq \emptyset$, choose $b$ with $b \in A$ and $b \in B$. Since $A \cap C \neq \emptyset$, choose $c$ with $c \in A$ and $c \in C$. Because $A$ has exactly one element ($\exists! x\,(x \in A)$), $b \in A$ and $c \in A$ force $b = c$. Thus $b = c \in B \cap C$, so $B \cap C \neq \emptyset$. $\blacksquare$

---

## 5. Validity Boundaries and Common Traps

:::warning[Common Uniqueness Errors]
1. **Proving uniqueness without existence:** Showing $P(y) \land P(z) \to y = z$ only proves there is *at most one* $x$ (vacuously true when none exists). You must still prove $\exists x\, P(x)$.
2. **Omitting the existence check in Method 2:** Solving $P(z)$ algebraically to obtain $z = x$ proves uniqueness ($P(z) \to z = x$), not that $x$ actually satisfies $P(x)$ (extraneous solutions can arise when multiplying by expressions like $z + 1$).
3. **Reusing the same variable name:** When instantiating two existential givens (as with $b$ and $c$ in Example 3.6.4), always choose distinct fresh names; see [[pitfall-variable-reuse-and-proof-scope]].
:::
