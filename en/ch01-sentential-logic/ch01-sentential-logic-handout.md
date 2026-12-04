---
uid: MK-EE69D4
kind: collection
subtype: chapter_handout
slug: ch01-sentential-logic-handout
status: canonical
schema_version: 2.0.0
lang: en
title_fa: درسنامهٔ فصل ۱ منطق گزاره‌ای
title_en: Chapter 1 Handout - Sentential Logic
aliases: []
slogan_fa: 'مسیر خطی و جامع فصل اول وِلمن از استنتاج قیاسی تا رابط‌های شرطی و دوشرطی'
slogan_en: 'Linear guide to Velleman Chapter 1 from deductive validity through conditionals'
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
  - velleman-3e#Ch1:p8-55
authors:
  - human:arsalan-dalvand
created: '2026-12-03T20:06:37Z'
updated: '2026-12-03T20:06:37Z'
rel_requires:
  - theory-foundations-to-topology
tags:
  - chapter-handout
  - sentential-logic
  - velleman-ch1
  - stage1-english
---

:::abstract[Chapter Roadmap and Learning Objectives]
Chapter 1 of Velleman (*How to Prove It*, 3rd ed., pp. 8–55) builds the symbolic grammar of mathematical reasoning: deductive validity, sentential connectives, truth tables, logical equivalences, truth sets, set algebra, and conditional/biconditional logic. Standing conventions for this course are set in [[theory-foundations-to-topology]].
:::

```mermaid
flowchart LR
    S1["1.1 Validity & Connectives"] --> S2["1.2 Truth Tables & Laws"]
    S2 --> S3["1.3 Variables & Truth Sets"]
    S3 --> S4["1.4 Set Operations & Venn Lab"]
    S2 --> S5["1.5 Conditionals & Biconditionals"]
```

---

## 1. Deductive Reasoning and Basic Connectives (Velleman §1.1, pp. 8–14)

We begin by separating the *logical form* of an argument from its subject matter and formalizing the three primitive sentential connectives $\land$, $\lor$, and $\neg$:

* [[deductive-validity-and-logical-form]] — What makes a deductive argument valid by form alone.
* [[basic-logical-connectives]] — Conjunction ($\land$), inclusive disjunction ($\lor$), and negation ($\neg$).

---

## 2. Truth Tables and Algebraic Laws (Velleman §1.2, pp. 15–23)

Truth tables give an algorithmic test for validity, tautologies, contradictions, and logical equivalence, yielding the core algebraic laws of sentential logic:

* [[truth-tables-and-tautologies]] — Truth tables, tautologies, contradictions, and validity testing.
* [[logical-equivalence]] — When two formulas share identical truth values across all rows.
* [[de-morgans-and-algebraic-logic-laws]] — De Morgan's, commutative, associative, distributive, idempotent, double-negation, and absorption laws.
* [[pitfall-exclusive-vs-inclusive-or]] — Why mathematical "or" ($\lor$) is inclusive rather than exclusive.

:::quick-check[True or False: Two sentential formulas are logically equivalent if and only if they have the exact same truth value in every row of their combined truth table.]{answer="true"}
True. By definition, $\varphi \equiv \psi$ holds precisely when $\varphi \leftrightarrow \psi$ is a tautology, i.e., $\varphi$ and $\psi$ agree on every truth assignment.
:::

---

## 3. Variables and Truth Sets (Velleman §1.3, pp. 26–33)

Statements containing variables define sets via their truth sets, connecting sentential logic directly to set membership:

* [[free-and-bound-variables]] — Distinguishing free variables from bound variables in mathematical statements.
* [[truth-sets-and-elementhood-test]] — Set-builder notation, truth sets, and translating $y \in \{x \mid P(x)\}$ into $P(y)$.

---

## 4. Operations on Sets (Velleman §1.4, pp. 35–44)

Applying logical connectives to elementhood tests produces the fundamental set operations and their algebraic identities:

* [[set-intersection-union-and-difference]] — Intersection ($A \cap B$), union ($A \cup B$), and set difference ($A \setminus B$).
* [[symmetric-difference]] — Symmetric difference $A \triangle B = (A \setminus B) \cup (B \setminus A)$.
* [[set-algebra-laws]] — Deriving the distributive and difference De Morgan set identities from logical equivalences (Velleman §1.4, pp. 39–41).
* [[venn-diagram-set-operations-lab]] — Interactive GeoGebra Venn-diagram exploration of set operations and identities.

---

## 5. Conditional and Biconditional Connectives (Velleman §1.5, pp. 45–55)

The final section introduces implication ($\to$) and equivalence ($\leftrightarrow$), establishes the conditional and contrapositive laws, and inoculates against the two most frequent logical pitfalls:

* [[conditional-connective]] — Antecedent, consequent, Figure 1.17 truth table, Modus Ponens (Figure 1.19), six mathematical phrasings, and Example 1.5.3.
* [[biconditional-connective]] — $P \leftrightarrow Q$ (Figure 1.21), "iff," necessary-and-sufficient conditions, and Example 1.5.4.
* [[conditional-laws]] — $P \to Q \equiv \neg P \lor Q \equiv \neg(P \land \neg Q)$.
* [[contrapositive-law]] — $P \to Q \equiv \neg Q \to \neg P$ contrasted with the converse $Q \to P$, plus Example 1.5.2.
* [[pitfall-vacuous-truth]] — Why $F \to F = T$ and $F \to T = T$ via $x > 2 \to x^2 > 4$ at $x = 3, 1, -5$.
* [[pitfall-affirming-the-consequent]] — Converse fallacy (Figure 1.20), Jones murder/jail counterexample, and "only if" reversal.

---

## 6. Selected Chapter 1 Exercises Summary (Velleman §§1.1–1.5)

* **§1.1–§1.2:** Translating compound English sentences into $\land, \lor, \neg$, testing argument validity via truth tables, and simplifying formulas with De Morgan's and distributive laws.
* **§1.3–§1.4 (e.g., §1.4 Ex. 14–17, p. 45):** Identifying free vs. bound variables, writing truth sets, and verifying symmetric-difference identities such as $A \triangle (B \triangle C) = (A \triangle B) \triangle C$ and $(A \triangle B) \cap C = (A \cap C) \triangle (B \cap C)$ via Venn diagrams or elementhood.
* **§1.5 (e.g., §1.5 Ex. 1–3, p. 55):** Translating "sufficient condition," "necessary condition," "only if," and "unless" statements into conditional formulas, and checking equivalence via the conditional and contrapositive laws.
