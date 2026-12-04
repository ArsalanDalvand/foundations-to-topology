---
uid: MK-BBXS41
kind: proof
subtype: rigorous
slug: proof-irrationality-of-sqrt2
status: canonical
schema_version: 2.0.0
lang: en
title_fa: ۱.۱ — برهان گنگ بودن جذر دو
title_en: 1.1 — Proof of Irrationality of sqrt(2)
aliases:
  - Proof of Rudin Example 1.1
slogan_fa: برهان خلف با فرض کسر ساده‌شده و رسیدن به زوج بودن همزمان صورت و مخرج
slogan_en: 'Parity contradiction for $p^2 = 2$ and explicit rational map $q = p - (p^2-2)/(p+2)$ showing $A$ and $B$ have no extremes.'
msc_primary: '26A03'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: analyze
bloom_knowledge: procedural
dok: 3
verification_tier: L0_schema
proof_methods:
  - contradiction
  - direct
sources:
  - rudin-pma-3e#Sec1.1:p2
  - bergman-rudin-notes#p2
authors:
  - human:arsalan-dalvand
created: '2026-12-03T22:47:29Z'
updated: '2026-12-03T22:47:29Z'
rel_proves:
  - theorem-irrationality-of-sqrt2
rel_requires:
  - theorem-irrationality-of-sqrt2
tags:
  - irrationality
  - proof-by-contradiction
  - rational-numbers
  - rudin
  - stage1-english
---

:::abstract[Proof Roadmap and Motivation]
* **Primary strategy:** Proof by contradiction ([[strategy-reexpressing-negations-and-contradiction]]) via integer parity for $p^2 = 2$, followed by a direct rational construction for the gap sets $A$ and $B$ (Rudin Example 1.1, p. 2).
* **Three-line roadmap:** Write $p = m/n$ with $m, n$ not both even $\leftarrow$ deduce $m^2 = 2n^2$ forces both $m$ and $n$ to be even $\leftarrow$ map each rational $p > 0$ to $q = p - \frac{p^2 - 2}{p + 2}$ to improve any approximation inside $A$ or $B$.
* **Motivation:** The parity contradiction shows $\sqrt{2} \notin \mathbb{Q}$, while the map $p \mapsto q$ nudges $p$ up when $p^2 < 2$ and down when $p^2 > 2$ without crossing $\sqrt{2}$.
:::

---

## 1. Interactive Formal Proof (Rudin Example 1.1)

:::::proof[Rudin Proof of Irrationality and Order Gaps]

::::step[Step 1: Assume a Rational Solution Not Both Even]{uses="H1" cites="strategy-reexpressing-negations-and-contradiction"}
Assume for contradiction that there exists a rational number $p \in \mathbb{Q}$ ($H1$) satisfying
$$
p^2 = 2.
$$
Write $p = m/n$, where $m$ and $n$ are integers that are not both even (by dividing out any common factors of $2$). Substituting $p = m/n$ into $p^2 = 2$ implies
$$
m^2 = 2n^2.
$$
::::

::::step[Step 2: Derive the Parity Contradiction]{uses="H1"}
The identity $m^2 = 2n^2$ shows that $m^2$ is even. Hence $m$ is even (if $m$ were odd, $m^2$ would be odd), and so $m^2$ is divisible by $4$.

It follows that the right side $2n^2$ is divisible by $4$, so that $n^2$ is even, which implies that $n$ is even. Thus both $m$ and $n$ are even, contrary to our choice of $m$ and $n$. Hence $p^2 = 2$ is impossible for rational $p$.

:::warrant[Why does m squared even imply m is even?]
By contrapositive: if $m$ is odd, then $m = 2k + 1$ for some integer $k$, which yields $m^2 = 4k^2 + 4k + 1 = 2(2k^2 + 2k) + 1$, an odd integer.
:::
::::

::::step[Step 3: Associate a New Rational q with Each Positive Rational p]{uses="H1,H2"}
Now consider the sets $A = \{p \in \mathbb{Q} \mid p > 0,\ p^2 < 2\}$ and $B = \{p \in \mathbb{Q} \mid p > 0,\ p^2 > 2\}$ ($H2$). With each rational $p > 0$, associate the rational number
$$
q = p - \frac{p^2 - 2}{p + 2} = \frac{2p + 2}{p + 2}.
$$
Since $p > 0$, we have $p + 2 > 0$ and $2p + 2 > 0$, so $q$ is a positive rational number. Computing $q^2 - 2$ directly gives
$$
\begin{aligned}
q^2 - 2
&= \frac{(2p + 2)^2 - 2(p + 2)^2}{(p + 2)^2} \\
&= \frac{(4p^2 + 8p + 4) - (2p^2 + 8p + 8)}{(p + 2)^2} \\
&= \frac{2(p^2 - 2)}{(p + 2)^2}.
\end{aligned}
$$
::::

::::step[Step 4: Show A Has No Largest and B Has No Smallest Element]{uses="H1,H2" proves="G"}
We evaluate the sign of $p^2 - 2$ in each set:

* If $p \in A$, then $p^2 - 2 < 0$. The formula $q = p - \frac{p^2 - 2}{p + 2}$ shows that $q > p$, and the identity $q^2 - 2 = \frac{2(p^2 - 2)}{(p + 2)^2}$ shows that $q^2 < 2$. Thus $q \in A$ with $p < q$, so $A$ contains no largest element.
* If $p \in B$, then $p^2 - 2 > 0$. The formula $q = \frac{2p + 2}{p + 2} = p - \frac{p^2 - 2}{p + 2}$ shows that $0 < q < p$, and the identity for $q^2 - 2$ shows that $q^2 > 2$. Thus $q \in B$ with $q < p$, so $B$ contains no smallest element.

Both conclusions of ($G$) are established. $\blacksquare$

:::warrant[Why is q guaranteed to be strictly positive when p lies in B?]
From the simplified fraction $q = \frac{2p + 2}{p + 2}$, both numerator and denominator are strictly positive for every $p > 0$, so $q > 0$ holds automatically without checking whether $\frac{p^2 - 2}{p + 2} < p$.
:::
::::

::::step[Distractor: Apply Newton Averaging to Produce an Element of A]{distractor reason="For every positive rational p, the average (p + 2/p)/2 satisfies q^2 - 2 = (p^2 - 2)^2 / (4p^2) >= 0, so it always lands in B and never yields a larger element of A."}
Set $q = \frac{1}{2}\left(p + \frac{2}{p}\right)$ and conclude that $q \in A$ whenever $p \in A$.
::::

:::::

---

## 2. Motivation Behind Rudin's Formula (Bergman Notes)

As George Bergman notes in his instructor commentary on Rudin p. 2, students often view $q = p - \frac{p^2 - 2}{p + 2}$ as a "rabbit out of a hat." The algebraic structure has a simple heuristic origin:

* When $p^2 < 2$ we want to increase $p$, whereas when $p^2 > 2$ we want to decrease $p$; subtracting a positive multiple of $p^2 - 2$ moves $p$ in the right direction in both cases.
* Dividing by a denominator that grows with $p$ prevents overshooting when $p$ is large; choosing $p + 2$ makes the numerator of $q^2 - 2$ collapse cleanly to $2(p^2 - 2)$, preserving the sign of $p^2 - 2$.

---

* **Nature of proof:** Part 1 is a non-constructive parity contradiction; Part 2 is a constructive rational map producing an explicit improved element $q$ for every given $p \in A$ or $p \in B$.
