---
uid: MK-3XQFDE
kind: concept
subtype: role_concept
slug: free-and-bound-variables
status: canonical
schema_version: 2.0.0
lang: en
title_fa: متغیرهای آزاد و مقید
title_en: Free and Bound Variables
aliases: []
slogan_fa: متغیرهایی که ارزش درستی گزاره را تعیین می‌کنند در برابر متغیرهای صوری
slogan_en: Variables that determine truth value versus dummy placeholders bound by notation
msc_primary: 03B05
tracks:
- pure_university
- cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: understand
bloom_knowledge: conceptual
dok: 2
sources:
- velleman-3e#Sec1.3:p26-31
authors:
- human:arsalan-dalvand
created: '2026-12-03T20:06:37Z'
updated: '2026-12-03T20:06:37Z'
rel_requires:
- basic-logical-connectives
tags: []
---

:::abstract[Motivation and Intuition]
Statements without variables are simply true or false, whereas mathematical statements about unspecified objects—such as $P(x)$ for "$x$ is a prime number"—have truth values that depend on the values assigned to their variables. When set-builder notation $\{x \mid P(x)\}$ is introduced, a crucial distinction emerges between variables that remain open to substitution and dummy variables absorbed by the notation itself.
:::

---

## 1. Formal Definition

:::definition[Free and Bound Variables]{#definition}
Let a mathematical statement be formed from predicates and connectives (such as $P(x)$ or $D(p, q)$). Every occurrence of a variable plays one of two roles:

1. **Free variable:** A :cloze[free variable]{hint="stands for an object the statement is about"} stands for an object that the statement says something about. Assigning different values to a free variable changes the meaning of the statement and may change its truth value.
2. **Bound (dummy) variable:** A :cloze[bound variable]{hint="can be renamed without changing meaning"} is a placeholder letter used inside a binding construct—such as set-builder notation $\{x \mid \dots\}$—to express an idea. It does not stand for any particular object and can always be renamed to a fresh variable without changing the statement's meaning.

$$
y \in \{x \mid P(x)\} \iff P(y) \iff y \in \{w \mid P(w)\}
$$
:::

Notice that $x$ is free in the standalone statement $x^2 < 9$, but becomes bound inside $y \in \{x \mid x^2 < 9\}$ because the notation $\{x \mid \dots\}$ binds $x$. Moreover, $\{x \mid P(x)\}$ is a **name for a set**, not a statement, whereas $y \in \{x \mid P(x)\}$ is a statement about $y$.

---

## 2. Quick Litmus Test

1. **Substitution test:** Does plugging in a specific value for the letter change what the statement asserts or its truth value? If yes, it is **free**.
2. **Renaming test:** Can you replace the letter with a fresh letter (such as $w$) throughout its construct without altering the statement's meaning? If yes, it is **bound**.
3. **Elimination test:** When you expand $y \in \{x \mid P(x)\}$ into $P(y)$, every variable that disappears was bound; every variable that remains is free.

---

## 3. Examples, Non-Examples, and Learner Challenge

* **Canonical examples (Velleman, Example 1.3.3):**
  * In $a + b \notin \{x \mid x \text{ is an even number}\}$ (which means "$a + b$ is not even"), $a$ and $b$ are free while $x$ is bound.
  * In $y \in \{x \mid x \text{ is divisible by } w\}$ (which means "$y$ is divisible by $w$"), $y$ and $w$ are free while $x$ is bound.
  * In $2 \in \{w \mid 6 \notin \{x \mid x \text{ is divisible by } w\}\}$, expanding both layers yields "$6$ is not divisible by $2$"; both $x$ and $w$ are bound, there are no free variables, and the statement is false.
* **Non-example (object name vs. statement):** $\{x \mid x^2 < 9\}$ has a bound variable $x$ and names a set, not a statement with a truth value.

:::question[Learner-Generated Example]
Write a statement using set-builder notation that contains exactly one free variable $c$ and one bound variable $x$, then simplify it to eliminate $x$.
:::

| Criterion | Free Variable | Bound Variable |
| :--- | :--- | :--- |
| Role in statement | Names an object the statement is about | Placeholder used by notation like $\{x \mid \dots\}$ |
| Effect of renaming | Changes which object is referenced | Leaves meaning completely unchanged |
| Example in $y \in \{x \mid x^2 < 9\}$ | $y$ | $x$ |
