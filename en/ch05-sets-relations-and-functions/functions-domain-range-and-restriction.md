---
uid: MK-H0462R
kind: concept
subtype: structure
slug: functions-domain-range-and-restriction
status: canonical
schema_version: 2.0.0
lang: en
title_fa: توابع، دامنه، هم‌دامنه و تحدید
title_en: Functions, Domain, Range, and Restriction
aliases: []
slogan_fa: تابع به‌عنوان رابطهٔ تک‌مقداری همراه با مفهوم تحدید و توسعه
slogan_en: Functions as single-valued relations with restriction and extension
msc_primary: '03E20'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: understand
bloom_knowledge: conceptual
dok: 2
sources:
  - halmos-nst#Sec8
authors:
  - human:arsalan-dalvand
created: '2026-12-03T21:28:44Z'
updated: '2026-12-03T21:28:44Z'
rel_requires:
  - relations-domain-and-range
tags:
  - set-theory
  - functions
  - restriction
  - extension
  - stage1-english
---

:::abstract[Motivation and Intuition]
Informally, a function assigns a definite output to every input, much like a city directory pairing each inhabitant with an address. Halmos (§8) captures this precisely inside set theory by defining a function as a single-valued relation (see [[relations-domain-and-range]]) whose domain is the entire source set $X$.
:::

---

## 1. Formal Definition

:::definition[Function, Domain, Range, and Function Space]{#definition}
Let $X$ and $Y$ be sets (Halmos §8). A :cloze[function]{hint="relation with dom f = X and unique y in Y for each x in X"} from $X$ to $Y$, written $f: X \to Y$, is a relation $f \subseteq X \times Y$ satisfying:

1. **Full domain:** $\operatorname{dom} f = X$.
2. **Uniqueness of values:** For each $x \in X$, there is a unique $y \in Y$ with $(x, y) \in f$; explicitly, if $(x, y) \in f$ and $(x, z) \in f$, then $y = z$.

We write $f(x) = y$ instead of $(x, y) \in f$, calling $y$ the *value* of $f$ at the *argument* $x$. The set of all functions from $X$ to $Y$ is a subset of $\mathcal{P}(X \times Y)$, denoted $Y^X$.
:::

The domain of $f: X \to Y$ is always $X$, whereas its range $\operatorname{ran} f = \{y \in Y : \exists x \in X\,(f(x) = y)\}$ need only be a subset of $Y$. When $\operatorname{ran} f = Y$, we say $f$ maps $X$ *onto* $Y$. Halmos notes that synonyms such as *map*, *mapping*, *transformation*, *correspondence*, and *operator* are common, and when *function* is used informally for an active rule, the set of pairs is called its *graph*.

---

## 2. Restriction and Extension

Halmos (§8) introduces a standard way to build smaller functions from larger ones. If $f: Y \to Z$ is a function and $A \subseteq Y$, the :cloze[restriction]{hint="function f|_A on A agreeing with f on all x in A"} of $f$ to $A$, written $f|_A$ (Halmos writes $f \mid A$), is the function $g: A \to Z$ defined by

$$
(f|_A)(x) = f(x) \quad \text{for every } x \in A.
$$

Equivalently, $f$ is called an *extension* of $g$ to $Y$. Note that $\operatorname{ran}(f|_A) = f(A)$, the direct image of $A$ under $f$ (see [[direct-and-inverse-images]]).

---

## 3. Canonical Examples from Halmos

* **Inclusion and identity maps:** If $X \subseteq Y$, the *inclusion map* (or *embedding*) $X \to Y$ is defined by $f(x) = x$ for all $x \in X$. When $X = Y$, this is the *identity map* on $X$ (identical to the equality relation in $X$). Every inclusion map is the restriction of the identity map on $Y$ to $X$.
* **Projections:** For sets $X$ and $Y$, the *projection* from $X \times Y$ onto $X$ is $(x, y) \mapsto x$, and the projection onto $Y$ is $(x, y) \mapsto y$.
* **Canonical map:** If $R$ is an equivalence relation in $X$ (see [[equivalence-relations-and-partitions]]), the *canonical map* from $X$ onto $X/R$ is defined by $x \mapsto x/R$.
* **Characteristic function:** Defining $0 = \emptyset$, $1 = \{\emptyset\}$, and $2 = \{0, 1\}$, the *characteristic function* $\chi_A: X \to 2$ of $A \subseteq X$ sends $x \in A$ to $1$ and $x \in X \setminus A$ to $0$. The correspondence $A \mapsto \chi_A$ is a one-to-one correspondence between $\mathcal{P}(X)$ and $2^X$.

:::question[Learner-Generated Example]
Let $Y = \{0, 1\}$ and $A = \{0\}$. Give two distinct extensions $f_1, f_2: Y \to Y$ of the inclusion map $g: A \to Y$ defined by $g(0) = 0$.
:::
