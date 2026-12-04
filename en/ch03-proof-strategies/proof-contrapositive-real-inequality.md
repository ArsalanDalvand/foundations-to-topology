---
uid: MK-5NV5R7
kind: proof
subtype: rigorous
slug: proof-contrapositive-real-inequality
status: canonical
schema_version: 2.0.0
lang: en
title_fa: برهان قضیه نابرابری حقیقی با عکس نقیض
title_en: Proof of Contrapositive Real Inequality Theorem
aliases: []
slogan_fa: 'اثبات دقیق نابرابری حقیقی با فرض $c > 0$ و ضرب در نابرابری $a > b$'
slogan_en: 'Rigorous contrapositive proof of the real inequality via multiplying by c > 0'
msc_primary: '03B05'
tracks:
- pure_university
- cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: apply
bloom_knowledge: procedural
dok: 2
verification_tier: L0_schema
proof_methods:
- contrapositive
is_constructive: false
sources:
- velleman-3e#Sec3.1:p97
authors:
- human:arsalan-dalvand
created: '2026-12-03T20:37:01Z'
updated: '2026-12-03T20:37:01Z'
rel_proves:
- theorem-contrapositive-real-inequality
rel_depends_proof:
- contrapositive-law
rel_uses_technique:
- strategy-proof-by-contrapositive
tags:
- proof-strategies
- contrapositive
- real-inequality
- stage1-english
---

:::abstract[Proof Roadmap and Motivation]
* **Primary strategy:** Proof by contrapositive ([[strategy-proof-by-contrapositive]]).
* **Three-line roadmap:** Replace $(ac \le bc) \to (c \le 0)$ with its contrapositive $(c > 0) \to (ac > bc)$ $\leftarrow$ assume $c > 0$ $\leftarrow$ multiply $a > b$ by the positive number $c$ to obtain $ac > bc$.
* **Motivation:** Assuming $ac \le bc$ directly leaves the sign of $c$ unknown, whereas negating $c \le 0$ immediately gives $c > 0$ (Velleman §3.1, Example 3.1.3, p. 97).
:::

---

## 1. Givens–Goal Scratch Work (Velleman p. 97)

::::split{ratio="50:50"}
:::pane
**Before Contrapositive Strategy:**

* **Givens:** $a, b, c \in \mathbb{R}$, $a > b$
* **Goal:** $(ac \le bc) \to (c \le 0)$
:::

:::pane
**After Contrapositive Strategy:**

* **Givens:** $a, b, c \in \mathbb{R}$, $a > b$, $c > 0$
* **Goal:** $ac > bc$
:::
::::

---

## 2. Interactive Formal Proof

:::::proof[Complete Contrapositive Proof]

::::step[Step 1: Reformulate the Conditional Goal as Its Contrapositive]{uses="H1" cites="contrapositive-law,strategy-proof-by-contrapositive"}
We will prove the contrapositive of $(ac \le bc) \to (c \le 0)$. By [[contrapositive-law]] and [[strategy-proof-by-contrapositive]], it suffices to assume $\neg(c \le 0)$ and prove $\neg(ac \le bc)$. Since $a, b, c \in \mathbb{R}$ ($H1$), assume $c > 0$.

:::warrant[Why does negating the nonpositive condition yield strict positivity?]
For any real number $c \in \mathbb{R}$ ($H1$), the linear order on $\mathbb{R}$ ensures that $\neg(c \le 0)$ is equivalent to $c > 0$, and similarly $\neg(ac \le bc)$ is equivalent to $ac > bc$.
:::
::::

::::step[Step 2: Multiply the Given Inequality by the Positive Number]{uses="H1,H2" proves="G"}
Since $a, b, c \in \mathbb{R}$ ($H1$), $a > b$ ($H2$), and $c > 0$, we can multiply both sides of the given inequality $a > b$ by the positive real number $c$ to conclude that

$$
ac > bc.
$$

Having established the contrapositive $(c > 0) \to (ac > bc)$, we conclude that if $ac \le bc$ then $c \le 0$. $\blacksquare$

:::warrant[Why does multiplication preserve the direction of the inequality?]
Multiplying both sides of a strict real inequality $a > b$ by a strictly positive real number $c > 0$ preserves the inequality direction; if $c$ were negative or zero, this step would fail.
:::
::::

::::step[Distractor: Divide Both Sides of the Inequality by c Directly]{distractor reason="Dividing ac <= bc by c directly is invalid without knowing the sign of c, because c could be zero (division undefined) or negative (inequality reverses)."}
Assume $ac \le bc$ and divide both sides by $c$ to obtain $a \le b$, contradicting $a > b$.
::::

:::::

---

* **Nature of proof:** Non-constructive (relies on contrapositive equivalence to establish an implication without constructing an explicit witness).
