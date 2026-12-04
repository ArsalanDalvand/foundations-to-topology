---
uid: MK-EMETK7
kind: pitfall
subtype: misconception
slug: pitfall-direct-vs-inverse-image-identities
status: canonical
schema_version: 2.0.0
lang: en
title_fa: دام اتحادهای تصویر مستقیم در برابر تصویر وارون
title_en: Pitfall Direct vs Inverse Image Identities
aliases: []
slogan_fa: چرا تصویر مستقیم اشتراک و متمم را حفظ نمی‌کند ولی تصویر وارون همه را حفظ می‌کند
slogan_en: Why direct images fail to preserve intersections and complements while inverse images preserve all
msc_primary: '03E20'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: evaluate
bloom_knowledge: conceptual
dok: 3
sources:
  - halmos-nst#Sec8
  - halmos-nst#Sec10
authors:
  - human:arsalan-dalvand
created: '2026-12-03T21:28:44Z'
updated: '2026-12-03T21:28:44Z'
rel_requires:
  - direct-and-inverse-images
tags:
  - set-theory
  - pitfall
  - direct-image
  - inverse-image
  - stage1-english
---

:::pitfall[Misconception - Assuming Direct Images Preserve Intersections, Complements, and Round-Trips]{#pitfall}
* **Common Mistake:** Writing $f(A \cap B) = f(A) \cap f(B)$, $f(X \setminus A) = Y \setminus f(A)$, $f^{-1}(f(A)) = A$, or $f(f^{-1}(B)) = B$ for an arbitrary function $f: X \to Y$.
* **Root Cause:** Confusing the forward set map $A \mapsto f(A)$ with the backward map $B \mapsto f^{-1}(B)$ from [[direct-and-inverse-images]]. As Halmos (§10) warns, $f^{-1}$ preserves unions, intersections, and complements unconditionally, whereas the algebraic behavior of $f$ "leaves something to be desired" unless $f$ is one-to-one or onto.
:::

---

## 1. Immediate Counterexample Witness

Take $X = Y = \{0, 1\}$ (Halmos's set $2$ from §8) and let $f: X \to Y$ be the constant function $f(0) = 0$ and $f(1) = 0$, which is neither one-to-one nor onto. Set $A = \{0\}$ and $B = \{1\}$, so $A \cap B = \emptyset$ and $X \setminus A = \{1\}$:

* **Intersection failure:** $f(A \cap B) = f(\emptyset) = \emptyset$, whereas $f(A) \cap f(B) = \{0\} \cap \{0\} = \{0\}$. Hence $f(A \cap B) \subsetneq f(A) \cap f(B)$.
* **Complement failure (both directions):** $f(X \setminus A) = f(\{1\}) = \{0\}$, whereas $Y \setminus f(A) = \{0, 1\} \setminus \{0\} = \{1\}$. Neither set is included in the other.
* **Round-trip failures:** $f^{-1}(f(A)) = f^{-1}(\{0\}) = \{0, 1\} \supsetneq A$, and for $C = \{0, 1\}$, $f(f^{-1}(C)) = f(\{0, 1\}) = \{0\} \subsetneq C$.

Meanwhile, $f^{-1}$ obeys every Boolean law on the exact same function: for $C_1 = \{0\}$ and $C_2 = \{1\}$, $f^{-1}(C_1 \cap C_2) = \emptyset = \{0, 1\} \cap \emptyset = f^{-1}(C_1) \cap f^{-1}(C_2)$ and $f^{-1}(Y \setminus C_1) = \emptyset = X \setminus f^{-1}(C_1)$.

---

## 2. Exact Comparison and Halmos's Conditions

Halmos (§10) proves the exact inclusions for round-trips and states in §10 Exercise that injectivity and surjectivity govern when direct images preserve intersections and complements (see [[injections-surjections-and-bijections]]):

| Operation | Inverse Image $f^{-1}$ (Halmos §10) | Direct Image $f$ (Halmos §§8, 10) | Condition for Direct-Image Equality / Inclusion |
| :--- | :--- | :--- | :--- |
| Unions | $f^{-1}(\bigcup_i B_i) = \bigcup_i f^{-1}(B_i)$ | $f(\bigcup_i A_i) = \bigcup_i f(A_i)$ | Always holds |
| Intersections | $f^{-1}(\bigcap_i B_i) = \bigcap_i f^{-1}(B_i)$ | Fails in general | $f(A \cap B) = f(A) \cap f(B)$ for all $A, B$ iff $f$ is one-to-one |
| Complements | $f^{-1}(Y \setminus B) = X \setminus f^{-1}(B)$ | Fails in general | $f(X \setminus A) \subseteq Y \setminus f(A)$ iff one-to-one; $\supseteq$ iff onto |
| Round-trip | $f(f^{-1}(B)) \subseteq B$ always | $A \subseteq f^{-1}(f(A))$ always | Equality in first when onto; in second when one-to-one |

* **Prevention Checklist:**
  1. Before distributing $f$ across $\cap$ or $\setminus$, verify whether $f$ is known to be one-to-one (and onto for $Y \setminus f(A) \subseteq f(X \setminus A)$).
  2. Whenever a proof allows working with preimages $f^{-1}$ instead of direct images $f$, switch to $f^{-1}$ so unions, intersections, and complements commute automatically.

:::quick-check[True or False: For every function $f: X \to Y$ and all subsets $A, B \subseteq X$, we have $f(A \cap B) = f(A) \cap f(B)$.]{answer="false"}
False. Only $f(A \cap B) \subseteq f(A) \cap f(B)$ holds in general; for example, with $f(x) = x^2$ on $\mathbb{R}$, $A = (-1, 0)$ and $B = (0, 1)$ give $f(A \cap B) = f(\emptyset) = \emptyset$ while $f(A) \cap f(B) = (0, 1)$. Equality holds for all $A, B$ if and only if $f$ is injective.
:::
