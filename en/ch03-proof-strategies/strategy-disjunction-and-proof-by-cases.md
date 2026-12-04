---
uid: MK-NPME0G
kind: technique
subtype: proof_strategy
slug: strategy-disjunction-and-proof-by-cases
status: canonical
schema_version: 2.0.0
lang: en
title_fa: استراتژی فصل و برهان حالت‌بندی
title_en: Disjunction and Proof by Cases Strategy
aliases: []
slogan_fa: تحلیل حالت‌های داده فصلی و اثبات هدف فصلی
slogan_en: Handling disjunctive givens and goals via proof by cases
msc_primary: '03B05'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: apply
bloom_knowledge: procedural
dok: 2
sources:
  - velleman-3e#Sec3.5:p142-150
authors:
  - human:arsalan-dalvand
created: '2026-12-03T20:37:01Z'
updated: '2026-12-03T20:37:01Z'
rel_requires:
  - basic-logical-connectives
  - givens-goal-proof-framework
tags:
  - proof-strategies
  - disjunction
  - proof-by-cases
  - stage1-english
---

:::abstract[Core Technique and Trigger Cues]
A disjunction $P \lor Q$ states that at least one of $P$ or $Q$ holds without specifying which. In Velleman §3.5 (pp. 142–150), disjunctive givens trigger **proof by cases** or **disjunctive syllogism**, while disjunctive goals trigger either case analysis or assuming $\neg P$ to prove $Q$ via [[conditional-laws]].
:::

---

## 1. Using a Disjunctive Given by Cases (Velleman §3.5, pp. 142–145)

When a given has the form $P \lor Q$, split the proof into two cases: assume $P$ in Case 1 and prove the goal; assume $Q$ in Case 2 and prove the same goal. Because $P \lor Q$ is given, the two cases are **exhaustive** (they cover all possibilities), even if they are not mutually exclusive.

::::split
:::pane[Givens-Goal Transformation]
**Before using strategy:**
* **Givens:** $P \lor Q$, ...
* **Goal:** $G$

**After using strategy:**
* **Case 1:** Givens $P$, ... $\to$ Goal $G$.
* **Case 2:** Givens $Q$, ... $\to$ Goal $G$.
:::
:::pane[Form of Final Proof]
* **Case 1.** $P$ is true. [Proof of $G$ goes here.]
* **Case 2.** $Q$ is true. [Proof of $G$ goes here.]
* Since $P \lor Q$ holds, these cases are exhaustive, so $G$ must be true.
:::
::::

### Worked Example 3.5.1 (Velleman, pp. 143–144)

**Theorem.** Suppose $A$, $B$, and $C$ are sets. If $A \subseteq C$ and $B \subseteq C$, then $A \cup B \subseteq C$.

:::::proof[Proof of Example 3.5.1]
::::step[Unpack the universal conditional goal]
Suppose $A \subseteq C$ and $B \subseteq C$, and let $x$ be an arbitrary element of $A \cup B$. By the definition of union, either $x \in A$ or $x \in B$.
:::warrant
Applies [[strategy-proving-universal-goals]] and [[set-intersection-union-and-difference]] to obtain the disjunctive given $x \in A \lor x \in B$.
:::
::::
::::step[Case 1 and Case 2]
* **Case 1 ($x \in A$):** Since $A \subseteq C$, it follows that $x \in C$.
* **Case 2 ($x \in B$):** Since $B \subseteq C$, it follows that $x \in C$.
:::warrant
Universal instantiation on $A \subseteq C$ and $B \subseteq C$ (see [[subset-and-set-equality]]). Both cases need not be exclusive when $x \in A \cap B$.
:::
::::
::::step[Conclude across exhaustive cases]
Since $x \in A$ or $x \in B$, these cases cover all possibilities, so $x \in C$. Because $x$ was an arbitrary element of $A \cup B$, we conclude $A \cup B \subseteq C$. $\blacksquare$
:::warrant
Exhaustive case closure followed by universal generalization.
:::
::::
:::::

---

## 2. Proving a Disjunctive Goal $P \lor Q$ (Velleman §3.5, pp. 145–149)

Velleman gives two main strategies for a goal of the form $P \lor Q$:

1. **Proof by cases for $P \lor Q$ (p. 145):** Break the proof into exhaustive cases and prove either $P$ or $Q$ in each case.
2. **Assume $\neg P$ and prove $Q$ (pp. 147–148):** Split implicitly into the exhaustive cases $P \lor \neg P$. If $P$ holds, $P \lor Q$ is immediate; if $\neg P$ holds, prove $Q$. Equivalently, replace $P \lor Q$ with $\neg P \to Q$ (or $\neg Q \to P$).

### Worked Example 3.5.2 (Disjunctive Given and Goal, pp. 145–146)

**Theorem.** Suppose $A$, $B$, and $C$ are sets. Then $A \setminus (B \setminus C) \subseteq (A \setminus B) \cup C$.

Let $x \in A \setminus (B \setminus C)$. Then $x \in A$ and $x \notin B \setminus C$, which by [[de-morgans-and-algebraic-logic-laws]] reexpresses as $x \notin B \lor x \in C$.

* **Case 1 ($x \notin B$):** Combined with $x \in A$, we get $x \in A \setminus B$, so $x \in (A \setminus B) \cup C$.
* **Case 2 ($x \in C$):** Immediately $x \in (A \setminus B) \cup C$.

Since $x$ was arbitrary, $A \setminus (B \setminus C) \subseteq (A \setminus B) \cup C$. $\blacksquare$

### Worked Example 3.5.3 (Choosing Exhaustive Cases Without a Disjunctive Given, pp. 146–147)

**Theorem.** For every integer $x$, the remainder when $x^2$ is divided by $4$ is either $0$ or $1$.

No disjunctive given appears, so we introduce the exhaustive parity cases $x$ even or $x$ odd ($R \lor \neg R$):

* **Case 1 ($x$ is even):** Write $x = 2k$ for some $k \in \mathbb{Z}$. Then $x^2 = 4k^2$, leaving remainder $0$ upon division by $4$.
* **Case 2 ($x$ is odd):** Write $x = 2k + 1$ for some $k \in \mathbb{Z}$. Then $x^2 = 4k^2 + 4k + 1 = 4(k^2 + k) + 1$, leaving remainder $1$. $\blacksquare$

### Worked Example 3.5.4 (Assuming $\neg P$ to Prove $Q$, pp. 148–149)

**Theorem.** For every real number $x$, if $x^2 \ge x$, then $x \le 0$ or $x \ge 1$.

Let $x \in \mathbb{R}$ and suppose $x^2 \ge x$. If $x \le 0$, then $x \le 0 \lor x \ge 1$ holds immediately. Now suppose $x > 0$ (the negation of $x \le 0$); dividing $x^2 \ge x$ by the positive number $x$ yields $x \ge 1$. Hence $x \le 0$ or $x \ge 1$. $\blacksquare$

---

## 3. Disjunctive Syllogism and Theorem 3.5.5 (Velleman §3.5, pp. 149–150)

The equivalence $P \lor Q \equiv \neg P \to Q$ also yields **disjunctive syllogism**: from a given $P \lor Q$ together with $\neg P$, conclude $Q$; symmetrically, from $P \lor Q$ and $\neg Q$, conclude $P$.

**Theorem 3.5.5 (pp. 149–150).** Suppose $m$ and $n$ are integers. If $mn$ is even, then either $m$ is even or $n$ is even.

*Proof sketch (Velleman).* Suppose $mn = 2k$ ($k \in \mathbb{Z}$). If $m$ is even, the goal holds. Otherwise $m$ is odd, so $m = 2j + 1$ for some $j \in \mathbb{Z}$. Substituting gives $(2j + 1)n = 2k$, hence $n = 2k - 2jn = 2(k - jn)$, so $n$ is even. $\blacksquare$

---

## 4. Validity Boundaries and Common Traps

:::warning[When Proof by Cases Fails]
1. **Non-exhaustive cases:** Every case split must cover all possibilities (e.g., $x > 0$, $x = 0$, $x < 0$ for $x \in \mathbb{R}$—forgetting $x = 0$ invalidates the proof).
2. **Proving a different goal in each case:** When proving a conjunction $P \land Q$, proving $P$ in Case 1 and $Q$ in Case 2 does **not** prove $P \land Q$—it only proves $P \lor Q$.
3. **Splitting across universal quantifiers:** Proving $\forall x\,(x \in A \to (x \in B \lor x \in C))$ does **not** prove $A \subseteq B \lor A \subseteq C$; see [[quantifier-distribution-laws]].
:::
