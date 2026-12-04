---
uid: MK-7P4473
kind: technique
subtype: proof_strategy
slug: strategy-using-quantified-givens
status: canonical
schema_version: 2.0.0
lang: en
title_fa: استراتژی استفاده از داده‌های سوری
title_en: Using Quantified Givens Strategy
aliases: []
slogan_fa: نمونه‌سازی از سور عمومی و معرفی متغیر جدید از سور وجودی
slogan_en: Instantiating universal givens and naming existential witnesses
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
- velleman-3e#Sec3.3:p120-127
authors:
- human:arsalan-dalvand
created: '2026-12-03T20:37:01Z'
updated: '2026-12-03T20:37:01Z'
rel_requires:
- universal-quantifier
- existential-quantifier
- strategy-proving-universal-goals
tags:
- proof-strategies
- universal-instantiation
- existential-instantiation
- stage1-english
---

:::abstract[Core Idea and When to Use]
When a quantified statement appears among your **givens**, the roles of $\forall$ and $\exists$ reverse compared to goals (Velleman §3.3, pp. 120–121). A given $\exists x\, P(x)$ lets you immediately name an object $x_0$ satisfying $P(x_0)$ without choosing its value (**existential instantiation**), whereas a given $\forall x\, P(x)$ lets you plug in *any* object $a$ you choose to deduce $P(a)$ (**universal instantiation**).
:::

---

## 1. Existential Instantiation vs. Universal Instantiation

### Existential Instantiation (Given $\exists x\, P(x)$)

If you are given $\exists x\, P(x)$ ([[existential-quantifier]]), introduce a **new, unused** variable name such as $x_0$ to stand for an object making $P(x_0)$ true, and add $P(x_0)$ to your givens (Velleman §3.3, p. 120). You cannot choose what $x_0$ equals or assume anything about $x_0$ beyond $P(x_0)$.

* **Timing rule:** Apply existential instantiation **immediately**—"if you know something exists, give it a name" (Velleman §3.3, p. 121).

### Universal Instantiation (Given $\forall x\, P(x)$)

If you are given $\forall x\, P(x)$ ([[universal-quantifier]]), you may substitute **any** object $a$ already under discussion for $x$ and conclude $P(a)$ (Velleman §3.3, p. 121).

* **Timing rule:** Wait until a useful object $a$ appears in the proof. For a universal conditional $\forall x\,(P(x) \to Q(x))$, wait for an $a$ satisfying $P(a)$ or $\neg Q(a)$, then apply [[rules-modus-ponens-and-modus-tollens]].

### Summary of Quantifier Roles

| Form | Role | Who Chooses the Object? | Fresh Variable Required? | Timing |
| :--- | :--- | :--- | :--- | :--- |
| $\forall x\, P(x)$ | Goal | Opponent (arbitrary $x$) | Yes (fresh $x$) | Immediately |
| $\exists x\, P(x)$ | Goal | You (choose witness) | Yes (if named) | Once witness is found |
| $\exists x\, P(x)$ | Given | Opponent (existential instantiation) | **Yes (strictly fresh $x_0$)** | **Immediately** |
| $\forall x\, P(x)$ | Given | You (universal instantiation) | No (plug in any $a$) | Wait for useful $a$ |

**Variable discipline (Velleman §3.3, pp. 123–124):** Always introduce every variable before using it as a free variable, and stay aware of its mathematical type (number, set, or family of sets).

---

## 2. Worked Examples from Velleman

### Example 3.3.4: Pairing Existential and Universal Instantiation (Velleman §3.3, pp. 121–123)

**Theorem.** Suppose $\mathcal{F}$ and $\mathcal{G}$ are families of sets, and $\mathcal{F} \cap \mathcal{G} \neq \emptyset$. Then $\bigcap \mathcal{F} \subseteq \bigcup \mathcal{G}$.

**Scratch work.** Let $x \in \bigcap \mathcal{F}$ be arbitrary; our goal is $x \in \bigcup \mathcal{G}$, which means $\exists A \in \mathcal{G}\,(x \in A)$ ([[union-and-intersection-of-a-family]]). Unpacking the givens yields $\exists A\,(A \in \mathcal{F} \cap \mathcal{G})$ and $\forall A \in \mathcal{F}\,(x \in A)$. Applying existential instantiation immediately names $A_0 \in \mathcal{F} \cap \mathcal{G}$:

::::split
:::pane[Givens After Existential Instantiation]
* $A_0 \in \mathcal{F}$ and $A_0 \in \mathcal{G}$
* $\forall A \in \mathcal{F}\,(x \in A)$
* *(By universal instantiation with $A = A_0$):* $x \in A_0$
:::

:::pane[Goal]
* $\exists A \in \mathcal{G}\,(x \in A)$
* *(Witness: $A = A_0$)*
:::
::::

**Proof.** Suppose $x \in \bigcap \mathcal{F}$. Since $\mathcal{F} \cap \mathcal{G} \neq \emptyset$, we can let $A_0$ be an element of $\mathcal{F} \cap \mathcal{G}$. Thus $A_0 \in \mathcal{F}$ and $A_0 \in \mathcal{G}$. Since $x \in \bigcap \mathcal{F}$ and $A_0 \in \mathcal{F}$, it follows that $x \in A_0$. Because we also know $A_0 \in \mathcal{G}$, we can conclude that $x \in \bigcup \mathcal{G}$. $\blacksquare$

### Definition 3.3.6 & Theorem 3.3.7: Two Distinct Existential Instantiations (Velleman §3.3, pp. 126–127)

For integers $x$ and $y$, we say **$x$ divides $y$**, written $x \mid y$, if $\exists k \in \mathbb{Z}\,(kx = y)$ (and $x \nmid y$ means $x$ does not divide $y$).

**Theorem 3.3.7.** For all integers $a, b$, and $c$, if $a \mid b$ and $b \mid c$ then $a \mid c$.

**Proof.** Let $a, b$, and $c$ be arbitrary integers and suppose $a \mid b$ and $b \mid c$. Since $a \mid b$, we can choose some integer $m$ such that $ma = b$. Similarly, since $b \mid c$, we can choose an integer $n$ such that $nb = c$. Therefore $c = nb = nma$, so since $nm$ is an integer, $a \mid c$. $\blacksquare$

Notice that $a \mid b$ and $b \mid c$ both unpack with the bound variable $k$, yet existential instantiation introduces **two different fresh variables** $m$ and $n$ so we never falsely assume the two quotients are equal.

---

## 3. Scope Boundaries and Common Pitfalls

:::warning[Never Reuse a Variable Name During Existential Instantiation]
* **Variable collision destroys soundness:** In Theorem 3.3.7, naming both witnesses $k$ would assert $ka = b$ and $kb = c$ with the *same* $k$, which is unjustified (see [[pitfall-variable-reuse-and-proof-scope]]).
* **Do not confuse given $\exists$ with goal $\exists$:** For a given $\exists x\, P(x)$, you cannot choose $x_0$ (e.g., setting $x_0 = 1$); you only receive an unspecified $x_0$ satisfying $P(x_0)$. Choosing a specific witness belongs exclusively to [[strategy-proving-existential-goals]].
:::
