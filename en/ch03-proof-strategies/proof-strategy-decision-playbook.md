---
uid: MK-3QQRDZ
kind: technique
subtype: proof_strategy
slug: proof-strategy-decision-playbook
status: canonical
schema_version: 2.0.0
lang: en
title_fa: راهنمای تصمیم‌گیری استراتژی برهان
title_en: Proof Strategy Decision Playbook
aliases: []
slogan_fa: انتخاب روش برهان بر اساس ساختار منطقی هدف و داده‌ها
slogan_en: Selecting proof strategies from logical form of goals and givens
msc_primary: '03B10'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: analyze
bloom_knowledge: metacognitive
dok: 3
sources:
  - velleman-3e#Sec3.7:p162-170
  - velleman-3e#Summary:p453-454
authors:
  - human:arsalan-dalvand
created: '2026-12-03T20:37:01Z'
updated: '2026-12-03T20:37:01Z'
rel_requires:
  - strategy-proof-by-contrapositive
  - strategy-reexpressing-negations-and-contradiction
  - strategy-using-quantified-givens
  - strategy-conjunction-and-biconditional-proofs
  - strategy-disjunction-and-proof-by-cases
  - strategy-existence-and-uniqueness
tags:
  - proof-strategies
  - decision-playbook
  - synthesis
  - stage1-english
---

:::abstract[Core Technique and Trigger Cues]
Proof construction is driven by the outermost logical connective or quantifier of the current **goal**, supplemented by inference rules on the **givens** (Velleman §3.7, pp. 162–170; Summary of Proof Techniques, pp. 453–454). This playbook unifies every core proof strategy into one decision flowchart and lookup reference.
:::

---

## 1. Central Proof Strategy Decision Flowchart

Start by unpacking the outermost definition in the goal only as far as needed to expose its top-level logical form, then follow the matching branch:

```mermaid
flowchart TD
    S["Inspect Outermost Form of Goal"] --> Q1{"Negation not P?"}
    Q1 -->|Yes| A1["Reexpress Positive or Contradiction"]
    Q1 -->|No| Q2{"Conditional or Biconditional?"}
    Q2 -->|Yes| A2["Direct, Contrapositive, or Two-Way"]
    Q2 -->|No| Q3{"Conjunction or Disjunction?"}
    Q3 -->|Yes| A3["Split Subgoals, Cases, or Assume not P"]
    Q3 -->|No| Q4{"Quantifier forall, exists, exists!?"}
    Q4 -->|Yes| A4["Arbitrary x, Witness x, or Exist + Unique"]
    Q4 -->|No| A5["Inspect Givens or Expand Definitions"]
    A5 --> A6["Fallback: Contradiction or Exhaustive Cases"]
```

---

## 2. Complete Goal-Driven Strategy Lookup (Velleman, p. 453)

| Goal Form | Primary Proof Strategy | Alternative Strategy | Strategy Atom |
| :--- | :--- | :--- | :--- |
| $\neg P$ | Reexpress as an equivalent positive statement | Assume $P$ and derive a contradiction | [[strategy-reexpressing-negations-and-contradiction]] |
| $P \to Q$ | Assume $P$ and prove $Q$ (direct) | Assume $\neg Q$ and prove $\neg P$ (contrapositive) | [[givens-goal-proof-framework]], [[strategy-proof-by-contrapositive]] |
| $P \land Q$ | Prove $P$ and $Q$ as two separate subgoals | — | [[strategy-conjunction-and-biconditional-proofs]] |
| $P \lor Q$ | Assume $\neg P$ and prove $Q$ (or $\neg Q \to P$) | Break into exhaustive cases; prove $P$ or $Q$ in each | [[strategy-disjunction-and-proof-by-cases]] |
| $P \leftrightarrow Q$ | Prove $P \to Q$ and $Q \to P$ separately | Chain of equivalences or cyclic $1 \to 2 \to 3 \to 1$ | [[strategy-conjunction-and-biconditional-proofs]] |
| $\forall x\, P(x)$ | Let $x$ be a fresh arbitrary object and prove $P(x)$ | — | [[strategy-proving-universal-goals]] |
| $\exists x\, P(x)$ | Exhibit a witness $x$ and prove $P(x)$ | Derive witness from givens or scratch work | [[strategy-proving-existential-goals]] |
| $\exists! x\, P(x)$ | Prove $\exists x\, P(x)$ and $\forall y \forall z\,((P(y) \land P(z)) \to y = z)$ | Prove $\exists x\,(P(x) \land \forall y\,(P(y) \to y = x))$ | [[strategy-existence-and-uniqueness]] |

---

## 3. Complete Given-Driven Strategy Lookup (Velleman, p. 454)

| Given Form | Inference Action on the Givens | Strategy Atom |
| :--- | :--- | :--- |
| $\neg P$ | Reexpress positively, or prove $P$ to obtain a contradiction | [[strategy-reexpressing-negations-and-contradiction]] |
| $P \to Q$ | From $P$ deduce $Q$ (modus ponens); from $\neg Q$ deduce $\neg P$ (modus tollens) | [[rules-modus-ponens-and-modus-tollens]] |
| $P \land Q$ | Split into two separate givens: $P$ and $Q$ | [[strategy-conjunction-and-biconditional-proofs]] |
| $P \lor Q$ | Split into Case 1 ($P$) and Case 2 ($Q$), or apply disjunctive syllogism | [[strategy-disjunction-and-proof-by-cases]] |
| $P \leftrightarrow Q$ | Split into two conditional givens: $P \to Q$ and $Q \to P$ | [[strategy-conjunction-and-biconditional-proofs]] |
| $\forall x\, P(x)$ | Plug in any object $a$ (universal instantiation) to deduce $P(a)$ | [[strategy-using-quantified-givens]] |
| $\exists x\, P(x)$ | Immediately name a fresh witness $x_0$ with $P(x_0)$ (existential instantiation) | [[strategy-using-quantified-givens]] |
| $\exists! x\, P(x)$ | Name $x_0$ with $P(x_0)$, and use $\forall y\,(P(y) \to y = x_0)$ | [[strategy-existence-and-uniqueness]] |

Two **universal fallback techniques** (Velleman, p. 454) apply to *any* goal regardless of logical form: **proof by contradiction** (assume the negation of the goal and derive a contradiction) and **proof by cases** (introduce any exhaustive case split and prove the goal in each case).

---

## 4. Combining Strategies in Multi-Step Proofs (Velleman §3.7, pp. 162–170)

Real mathematical proofs chain several strategies from the tables above while requiring creative choices for existential witnesses, universal instantiations, or case splits:

* **Theorem 3.7.1 (pp. 163–164):** If $n > 1$ is composite ($n = ab$), then $2^n - 1$ is composite. Reexpresses both negations ("not prime") as existential statements, instantiates $a, b$, and exhibits the witnesses $x = 2^b - 1$ and $y = 1 + 2^b + \dots + 2^{(a-1)b}$.
* **Theorem 3.7.2 (pp. 164–165):** There are infinitely many primes. Uses proof by contradiction, existential instantiation of a finite prime list $p_1, \dots, p_n$, constructs $m = p_1 \cdots p_n + 1$, and finishes by cases ($m$ prime vs. $m$ a product of primes).
* **Theorem 3.7.3 (p. 166):** For every positive integer $n$, there is a sequence of $n$ consecutive positive integers containing no primes. Combines $\forall n > 0$ (arbitrary $n$), $\exists x > 0$ (witness $x = (n+1)! + 2$), and $\forall i$ ($0 \le i \le n - 1$) to factor $x + i$ by $i + 2$.
* **Example 3.7.4 (pp. 166–168):** Unique greatest lower bound $m = 2$ for $x^2 + 2x + 3$. Completes the square $(x + 1)^2 + 2 \ge 2$ for existence, instantiates $x = -1$ for Property 2, and cross-instantiates $m_1, m_2$ for uniqueness.
* **Example 3.7.5 (pp. 169–170):** Limit proof $\lim_{x \to 3} (2x^2 - 5x - 3)/(x - 3) = 7$. Unpacks $\forall \varepsilon > 0\,\exists \delta > 0\,\forall x$, factors $(2x+1)(x-3)/(x-3) - 7 = 2(x-3)$ in scratch work, and sets $\delta = \varepsilon / 2$.

---

## 5. Validity Boundaries and Common Traps

:::warning[Where Mechanical Strategy Selection Is Not Enough]
1. **Over-expanding definitions too early:** Unpack only the outermost connective or definition needed for the next move; premature expansion clutters the givens-goal table (Velleman, p. 122).
2. **Creative bottlenecks:** Choosing a witness for $\exists x\, P(x)$, choosing what to plug into $\forall x\, P(x)$, and discovering non-obvious exhaustive cases require scratch-work experimentation alongside logic (Velleman, p. 163).
3. **Scope and variable collisions:** As proofs nest multiple strategies, track variable freshness and subproof scope carefully; see [[pitfall-variable-reuse-and-proof-scope]].
:::
