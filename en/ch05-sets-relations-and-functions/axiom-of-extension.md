---
uid: MK-P81YPW
kind: axiom
subtype: foundational
slug: axiom-of-extension
status: canonical
schema_version: 2.0.0
lang: en
title_fa: اصل موضوع گسترش
title_en: Axiom of Extension
aliases: []
slogan_fa: دو مجموعه دقیقاً زمانی برابرند که اعضای یکسانی داشته باشند
slogan_en: Two sets are equal if and only if they have the same elements
msc_primary: '03E30'
tracks:
- pure_university
- cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: understand
bloom_knowledge: conceptual
dok: 2
sources:
- halmos-nst#Sec1
authors:
- human:arsalan-dalvand
created: '2026-12-03T21:28:44Z'
updated: '2026-12-03T21:28:44Z'
rel_requires:
- subset-and-set-equality
tags:
- set-theory
- axiom-of-extension
- halmos
- stage1-english
---

:::abstract[Foundational Role of the Axiom of Extension]
Semi-axiomatic set theory does not define what a set is; instead, it takes belonging ($\in$) as a primitive concept and states the rules governing how sets behave (Halmos §1). The Axiom of Extension links belonging to equality, establishing that a set is completely determined by its elements.
:::

---

## 1. Primitive Concepts and Alphabetic Etiquette

Sets (also called *collections*) have *elements* or *members*. A set may itself be an element of another set: a line is a set of points, and the set of all lines in a plane is a set of sets (Halmos §1). Halmos cautions against casually using the word "class," which carries a special technical meaning in some set theories.

The principal primitive (undefined) concept of set theory is *belonging*. If $x$ belongs to $A$ ($x$ is an element of $A$, or $x$ is contained in $A$), we write $x \in A$. Authors reserve $\in$ exclusively for set membership and use $\varepsilon$ for the Greek letter.

Equality of sets $A$ and $B$ is written $A = B$, and inequality is written $A \neq B$. While there is no formal restriction on letters—expressions like $x \in y$ or $A \in B$ are valid—Halmos follows an informal alphabetic hierarchy:

$$
x \in A, \qquad A \in X, \qquad X \in \mathcal{C}.
$$

Simpler or earlier letters informally denote elements, while larger or more elaborate letters denote sets containing them.

---

## 2. Formal Statement of the Axiom

:::axiom[Axiom of Extension]{#axiom}
Two sets are equal if and only if they have the same elements (Halmos §1):

$$
\forall A\,\forall B\,\big(A = B \iff \forall x\,(x \in A \iff x \in B)\big).
$$
:::

In Halmos's succinct paraphrase, *a set is determined by its extension*. Every uniqueness proof for a constructed set in axiomatic set theory rests on this axiom.

---

## 3. Non-Triviality and Halmos's Ancestor Analogy

The Axiom of Extension is not merely a tautology about equality; it is a substantive claim about belonging (Halmos §1). The "only if" direction—if $A = B$, then $A$ and $B$ have the same elements—is a logical property of equality. The "if" direction is non-trivial.

To illustrate this, Halmos considers human beings instead of sets, writing $x \in A$ when $x$ is an ancestor of $A$. Equal human beings necessarily have the same ancestors ("only if" holds), yet two distinct siblings share the same ancestors ("if" fails).

---

## 4. Inclusion, Proper Subsets, and Double-Inclusion Proofs

If every element of a set $A$ is also an element of a set $B$, we say that $A$ is a **subset** of $B$ (or $B$ **includes** $A$) and write $A \subseteq B$ (see [[subset-and-set-equality]]). Under our course convention, $A \subsetneq B$ denotes a **proper subset** ($A \subseteq B$ and $A \neq B$).

:::note[Halmos Notation Convention]
Halmos writes $A \subset B$ (and $B \supset A$) for arbitrary inclusion (allowing $A = B$) and states "$A \subset B$ and $A \neq B$" for proper inclusion (Halmos §1). Throughout this course we use $\subseteq$ for subset and $\subsetneq$ for proper subset to avoid ambiguity.
:::

Set inclusion satisfies three fundamental order properties (Halmos §1):

* **Reflexivity:** $A \subseteq A$ for every set $A$ (shared by equality).
* **Transitivity:** If $A \subseteq B$ and $B \subseteq C$, then $A \subseteq C$ (shared by equality).
* **Antisymmetry:** If $A \subseteq B$ and $B \subseteq A$, then $A = B$.

Unlike inclusion, equality is *symmetric* ($A = B$ implies $B = A$). Antisymmetry gives an equivalent reformulation of the Axiom of Extension:

$$
A = B \iff (A \subseteq B \land B \subseteq A).
$$

Correspondingly, nearly every proof of set equality $A = B$ splits into two parts: first show $A \subseteq B$, and then show $B \subseteq A$.

---

## 5. Belonging vs. Inclusion

Halmos emphasizes that belonging ($\in$) and inclusion ($\subseteq$) are conceptually very different relations (Halmos §1):

* **Reflexivity:** $A \subseteq A$ always holds, whereas no reasonable set satisfies $A \in A$.
* **Transitivity:** Inclusion is always transitive, whereas belonging is not—for instance, a person belonging to an organization that belongs to a super-organization is not thereby a member of the super-organization (see [[pitfall-element-vs-subset-in-power-sets]]).
