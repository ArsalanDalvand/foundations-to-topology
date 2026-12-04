---
uid: MK-F6JKT7
kind: assertion
subtype: theorem
slug: recursion-theorem
status: canonical
schema_version: 2.0.0
lang: en
title_fa: قضیهٔ بازگشت و تعریف استقرایی
title_en: The Recursion Theorem
aliases: []
slogan_fa: وجود و یکتایی تابع تعریف‌شده با مقدار اولیه و قاعدهٔ بازگشتی روی اعداد طبیعی
slogan_en: Existence and uniqueness of a function defined by a base value and recurrence rule on omega
msc_primary: '03E30'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: understand
bloom_knowledge: conceptual
dok: 3
verification_tier: L0_schema
sources:
  - halmos-nst#Sec12
  - halmos-nst#Sec13
authors:
  - human:arsalan-dalvand
created: '2026-12-03T21:45:01Z'
updated: '2026-12-03T21:45:01Z'
rel_requires:
  - principle-of-mathematical-induction
  - recursive-definitions-and-summations
  - functions-domain-range-and-restriction
tags:
  - set-theory
  - recursion-theorem
  - peano-axioms
  - induction
  - halmos
  - stage1-english
---

:::abstract[Core Message and Intuition]
Mathematical induction proves statements about all natural numbers, and it easily shows that *at most one* sequence satisfies a given base value and recurrence rule. However, induction alone does not prove that such a function *exists*. Halmos (§12) resolves this gap with the Recursion Theorem, constructing the sequence explicitly as a set of ordered pairs.
:::

---

## 1. Natural Numbers Convention and the Peano Properties

:::note[Natural Numbers Convention]
Throughout this course, $\mathbb{N} = \{1, 2, 3, \dots\}$ denotes the positive integers. Halmos (§12) works with the set of all natural numbers $\omega = \mathbb{N}_0 = \{0, 1, 2, \dots\}$, where $0 = \emptyset$ and the successor of $n$ is $n^+ = n \cup \{n\}$.
:::

As the minimal successor set, $\omega$ satisfies the five **Peano axioms** (Halmos §12):

1. $0 \in \omega$.
2. If $n \in \omega$, then $n^+ \in \omega$.
3. **Mathematical induction:** If $S \subseteq \omega$, $0 \in S$, and $n^+ \in S$ whenever $n \in S$, then $S = \omega$ (see [[principle-of-mathematical-induction]]).
4. $n^+ \neq 0$ for all $n \in \omega$ (since $n \in n^+$ while $0 = \emptyset$).
5. **Injectivity of successor:** If $n, m \in \omega$ and $n^+ = m^+$, then $n = m$.

Halmos proves property 5 from two inductive lemmas: no natural number is a subset of any of its elements, and every natural number is a *transitive* set ($x \in y \land y \in n \implies x \in n$). Properties 4 and 5 are the exact ingredients needed to justify recursive definitions.

---

## 2. Formal Statement

:::theorem[The Recursion Theorem (Halmos Section 12)]{#statement}
If :hyp[$a$ is an element of a set $X$]{#H1}, and if :hyp[$f : X \to X$ is a function from $X$ into $X$]{#H2}, then :goal[there exists a unique function $u : \omega \to X$ such that $u(0) = a$ and $u(n^+) = f(u(n))$ for all $n \in \omega$]{#G}:

$$
u(0) = a \qquad \text{and} \qquad \forall n \in \omega,\; u(n^+) = f(u(n)).
$$
:::

Halmos (§12) states existence in the theorem and remarks immediately before it that [[principle-of-mathematical-induction]] easily yields uniqueness (at most one such function exists).

---

## 3. Definition by Induction

An application of the Recursion Theorem is called **definition by induction** (Halmos §12; see [[recursive-definitions-and-summations]]). In Halmos §13, this single theorem rigorously grounds arithmetic on $\omega$:

* **Addition:** For each $m \in \omega$, apply the theorem with $a = m$ and $f(x) = x^+$ to obtain $s_m : \omega \to \omega$ satisfying $s_m(0) = m$ and $s_m(n^+) = (s_m(n))^+$, defining $m + n = s_m(n)$.
* **Multiplication:** Apply the theorem with $a = 0$ and $f(x) = x + m$ to obtain $p_m(n) = m \cdot n$.
* **Exponentiation:** Apply the theorem with $a = 1$ and $f(x) = x \cdot m$ to obtain $e_m(n) = m^n$.

---

## 4. Formal Proof

:::::proof[Proof of the Recursion Theorem (Halmos Section 12)]{foldable}

::::step[Construct the Minimal Closed Relation]{uses="H1,H2" cites="functions-domain-range-and-restriction"}
Recall that a function from $\omega$ to $X$ is a subset of $\omega \times X$. Let $\mathcal{C}$ be the collection of all subsets $A \subseteq \omega \times X$ such that $(0, a) \in A$ and $(n^+, f(x)) \in A$ whenever $(n, x) \in A$.

Since $\omega \times X \in \mathcal{C}$, the collection $\mathcal{C}$ is non-empty. Define $u = \bigcap \mathcal{C}$. Every set in $\mathcal{C}$ contains $(0, a)$ and is closed under $(n, x) \mapsto (n^+, f(x))$, so $u \in \mathcal{C}$ and $u$ is the smallest set in $\mathcal{C}$.
::::

::::step[Set Up Induction for Functionality]{uses="H1,H2" cites="principle-of-mathematical-induction"}
Because $u \in \mathcal{C}$, induction on $\omega$ immediately shows that for every $n \in \omega$ there is *at least one* $x \in X$ with $(n, x) \in u$. It remains to prove that for each $n \in \omega$ there is *at most one* such $x$.

Let $S \subseteq \omega$ be the set of all $n \in \omega$ such that $(n, x) \in u$ for at most one $x \in X$. We prove $S = \omega$ by induction.
::::

::::step[Verify the Base Case Zero in S]{uses="H1"}
Suppose $0 \notin S$. Then $(0, b) \in u$ for some $b \in X$ with $b \neq a$. Consider the strictly smaller set $u \setminus \{(0, b)\}$.

This set still contains $(0, a)$ because $a \neq b$. Moreover, if $(n, x) \in u \setminus \{(0, b)\}$, then $(n^+, f(x)) \in u$ and $(n^+, f(x)) \neq (0, b)$ because $n^+ \neq 0$. Thus $u \setminus \{(0, b)\} \in \mathcal{C}$, contradicting the minimality of $u$. Hence $0 \in S$.

:::warrant[Why Does Removing One Pair Preserve Closure]
Because $n^+ \neq 0$ for every $n \in \omega$ (Peano property 4), no step $(n, x) \mapsto (n^+, f(x))$ can ever produce a pair with first coordinate $0$. Therefore $(0, b)$ is never needed to witness closure.
:::
::::

::::step[Verify the Inductive Step]{uses="H2"}
Suppose $n \in S$. Then there is a unique $x \in X$ with $(n, x) \in u$, and since $u \in \mathcal{C}$, we have $(n^+, f(x)) \in u$. Suppose $n^+ \notin S$; then $(n^+, y) \in u$ for some $y \neq f(x)$.

Consider $u \setminus \{(n^+, y)\}$. It contains $(0, a)$ since $n^+ \neq 0$. If $(m, t) \in u \setminus \{(n^+, y)\}$, then $(m^+, f(t)) \in u$. If $m = n$, uniqueness gives $t = x$, so $f(t) = f(x) \neq y$. If $m \neq n$, then $m^+ \neq n^+$ by injectivity of successor.

In both cases $(m^+, f(t)) \neq (n^+, y)$, so $u \setminus \{(n^+, y)\} \in \mathcal{C}$, contradicting the minimality of $u$. Hence $n^+ \in S$.

:::warrant[Where Does Successor Injectivity Enter]
When $m \neq n$, we must guarantee that $(m^+, f(t))$ cannot equal the removed pair $(n^+, y)$. Peano property 5 ($m^+ = n^+ \implies m = n$) rules out any collision in the first coordinate.
:::
::::

::::step[Conclude Existence and Uniqueness]{uses="H1,H2" proves="G"}
By mathematical induction, $S = \omega$. Hence $u : \omega \to X$ is a function satisfying $u(0) = a$ and $u(n^+) = f(u(n))$ for all $n \in \omega$.

For uniqueness, if $v : \omega \to X$ also satisfies $v(0) = a$ and $v(n^+) = f(v(n))$, let $T = \{n \in \omega : u(n) = v(n)\}$. Then $0 \in T$, and $n \in T \implies u(n^+) = f(u(n)) = f(v(n)) = v(n^+)$, so $T = \omega$ and $u = v$. $\blacksquare$
::::

:::::
