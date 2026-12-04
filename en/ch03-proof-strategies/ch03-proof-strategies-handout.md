---
uid: MK-9DBFPK
kind: collection
subtype: chapter_handout
slug: ch03-proof-strategies-handout
status: canonical
schema_version: 2.0.0
lang: en
title_fa: جزوه فصل ۳ استراتژی‌های برهان
title_en: Chapter 3 Handout — Proof Strategies
aliases: []
slogan_fa: جمع‌بندی ساختاریافته استراتژی‌های برهان و کاربرد آن‌ها
slogan_en: Structured handout of Chapter 3 proof strategies
msc_primary: '03B10'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: understand
bloom_knowledge: conceptual
dok: 2
sources:
  - velleman-3e#Ch3:p89-171
  - velleman-3e#Summary:p453-454
authors:
  - human:arsalan-dalvand
created: '2026-12-03T20:37:01Z'
updated: '2026-12-03T20:37:01Z'
rel_requires:
  - ch02-quantificational-logic-handout
tags:
  - chapter-handout
  - proof-strategies
  - velleman-ch3
  - stage1-english
---

:::abstract[Chapter Roadmap and Learning Objectives]
Chapter 3 of Velleman (*How to Prove It*, 3rd ed., pp. 89–171) transforms the logical forms of [[ch01-sentential-logic-handout]] and [[ch02-quantificational-logic-handout]] into systematic proof-writing techniques: direct and contrapositive proofs, contradiction, quantifier instantiation and generalization, conjunctions, biconditionals, proof by cases, and existence-and-uniqueness proofs. Standing conventions are set in [[theory-foundations-to-topology]].
:::

```mermaid
flowchart LR
    S1["3.1-3.2 Conditionals & Negations"] --> S2["3.3 Quantifier Proofs"]
    S2 --> S3["3.4-3.5 Conjunctions & Cases"]
    S3 --> S4["3.6-3.7 Uniqueness & Playbook"]
```

---

## 1. Proof Strategies and Conditionals (Velleman §3.1, pp. 89–100)

We separate scratch-work strategy from final proof justification using the givens-goal table, then master direct and contrapositive proofs of conditional goals $P \to Q$:

* [[givens-goal-proof-framework]] — Hypotheses vs. conclusions, givens-goal scratch work, direct proof of $P \to Q$, and Velleman's justification rule.
* [[strategy-proof-by-contrapositive]] — Proving $P \to Q$ by assuming $\neg Q$ and proving $\neg P$, and recognizing when contrapositive beats direct proof.
* [[theorem-contrapositive-real-inequality]] — Velleman Example 3.1.3 (p. 97): real-number inequality theorem designed for contrapositive proof.
* [[proof-contrapositive-real-inequality]] — Step-by-step rigorous contrapositive proof of [[theorem-contrapositive-real-inequality]].

---

## 2. Negations, Contradiction, and Conditional Givens (Velleman §3.2, pp. 100–113)

Negative goals $\neg P$ are handled first by reexpressing them positively and otherwise by proof by contradiction, while conditional givens $P \to Q$ are exploited via modus ponens and modus tollens:

* [[strategy-reexpressing-negations-and-contradiction]] — Positive reexpression of $\neg P$, proof by contradiction for negative or arbitrary goals, and using negative givens to reach a contradiction.
* [[rules-modus-ponens-and-modus-tollens]] — Applying modus ponens ($P \to Q, P \vdash Q$) and modus tollens ($P \to Q, \neg Q \vdash \neg P$) to conditional givens.
* [[theorem-set-difference-contradiction]] — Velleman Example 3.2.3 (pp. 106–107): set-difference membership theorem proved by contradiction.
* [[proof-set-difference-contradiction]] — Step-by-step rigorous contradiction proof of [[theorem-set-difference-contradiction]].

---

## 3. Proofs Involving Quantifiers and Scope Discipline (Velleman §3.3, pp. 113–130)

Quantified goals and givens introduce variables with strict freshness and scope rules: arbitrary objects for universal goals, explicit witnesses for existential goals, and instantiation rules for quantified givens:

* [[strategy-proving-universal-goals]] — Proving $\forall x\, P(x)$ and $\forall x \in A\, P(x)$ by introducing a fresh arbitrary variable.
* [[strategy-proving-existential-goals]] — Proving $\exists x\, P(x)$ by finding and verifying a concrete witness (keeping scratch-work algebra out of the final proof).
* [[strategy-using-quantified-givens]] — Universal instantiation (plugging in a chosen object) vs. existential instantiation (immediately naming a fresh constant $x_0$).
* [[pitfall-variable-reuse-and-proof-scope]] — Avoiding variable name collisions in existential instantiation, circular assertions, and misread nested contradiction scope (p. 104, pp. 120–124).

:::quick-check[True or False: When using an existential given $\exists x\, P(x)$ via existential instantiation, you must introduce a fresh variable name that is not already in use in the proof.]{answer="true"}
True. Reusing an already bound variable name falsely forces the witness of $\exists x\, P(x)$ to equal an earlier variable, making invalid proofs appear valid.
:::

---

## 4. Conjunctions, Biconditionals, Disjunctions, and Cases (Velleman §§3.4–3.5, pp. 130–153)

Compound connectives split proofs into coordinated subgoals or exhaustive branches:

* [[strategy-conjunction-and-biconditional-proofs]] — Splitting $P \land Q$ goals and givens, proving $P \leftrightarrow Q$ in both directions, and proving set equality $A = B$ via double inclusion.
* [[strategy-disjunction-and-proof-by-cases]] — Using $P \lor Q$ by exhaustive cases or disjunctive syllogism, proving $P \lor Q$ via cases or assuming $\neg P$ to prove $Q$, and introducing non-given exhaustive splits ($R \lor \neg R$).

---

## 5. Existence, Uniqueness, and Decision Playbook (Velleman §§3.6–3.7, pp. 153–171)

We close Chapter 3 with uniqueness proofs ($\exists!$) and a unified decision playbook covering all Chapter 3 strategies and Velleman's multi-strategy showcase theorems:

* [[strategy-existence-and-uniqueness]] — Equivalent formulations of $\exists! x\, P(x)$ (cyclic proof), separate Existence/Uniqueness vs. combined witness proofs, and using a given $\exists! x\, P(x)$.
* [[proof-strategy-decision-playbook]] — Central Mermaid decision flowchart, complete Givens/Goal lookup tables (Velleman Summary pp. 453–454), and synthesis of §3.7 multi-strategy proofs (Theorems 3.7.1–3.7.3, Examples 3.7.4–3.7.5).

:::remark[Scratch Work vs. Published Proofs]{foldable}
Throughout Chapter 3 (pp. 94–95, 98, 123, 159), Velleman emphasizes that scratch work (givens-goal tables, solving equations backwards for witnesses, and logical symbol expansions) is psychology for discovering a proof, whereas the final proof records only the forward logical justifications in clear prose.
:::

---

## 6. Selected Chapter 3 Exercises Overview (Velleman §§3.1–3.7)

* **§§3.1–3.2 (pp. 98–100, 112–113):** Identifying hypotheses/conclusions, direct and contrapositive proofs on real inequalities and sets, reexpressing negations, proof by contradiction, and diagnosing flawed proofs.
* **§§3.3–3.4 (pp. 128–130, 140–142):** Universal and existential proofs on sets, power sets, divisibility, and indexed families; conjunctions, biconditionals, and set-equality proofs.
* **§§3.5–3.7 (pp. 150–153, 161–162, 170–171):** Proof by cases on sets, parity, absolute value, and symmetric difference; existence and uniqueness proofs on real numbers and set families; multi-strategy synthesis proofs.
