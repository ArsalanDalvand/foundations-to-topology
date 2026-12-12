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
slogan_fa: برهان خلف با فرض کسر ساده‌شده و رسیدن به زوج بودن هم‌زمان صورت و مخرج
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
  - bergman-m104-qa#bqa-01:p2
  - alcock-think-analysis#Sec10.3:p207-209
  - alcock-think-analysis#Sec3.5:p39-44
  - se-training-guide#p1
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
* **Primary strategy:** Proof by contradiction ([[strategy-reexpressing-negations-and-contradiction]]) via integer parity for $p^2 = 2$, followed by a direct rational map for the gap sets $A$ and $B$ (Rudin Example 1.1, p. 2).
* **Three-line roadmap:** Write $p = m/n$ with $m, n$ not both even $\leftarrow$ deduce $m^2 = 2n^2$ forces both $m$ and $n$ to be even $\leftarrow$ nudge any $p > 0$ to $q = p - \frac{p^2 - 2}{p + 2}$ to improve $p$ inside $A$ or $B$.
* **Motivation:** Parity rules out $\sqrt{2} \in \mathbb{Q}$, while the secant-damped map $p \mapsto q$ moves $p$ toward $\sqrt{2}$ without ever crossing it.
:::

---

## 1. Scratchwork and Intuitive Origin

Before stepping into Rudin's tight computation, note why contradiction is the natural tool here and where Rudin's formula $q = p - \frac{p^2 - 2}{p + 2}$ comes from.:sidenote[Alcock (2014, §10.3, p. 208) explains that we assume $p \in \mathbb{Q}$ for contradiction precisely because rationals give us an explicit algebraic handle $m/n$, whereas irrationals do not.]

:::remark[Scratchwork: Where Did This Choice Come From?]{foldable}
Students often call Rudin's $q = p - \frac{p^2 - 2}{p + 2}$ a "rabbit out of a hat." Three independent paths uncover it naturally:

1. **Secant slope on $y = x^2$ to target height $2$:** Draw the secant line through $(p, p^2)$ and the anchor point $(2, 4)$ on the parabola $y = x^2$. Its slope is $\frac{4 - p^2}{2 - p} = p + 2$. Intersecting that secant line with the target horizontal line $y = 2$ solves $2 - p^2 = (p + 2)(q - p)$, which yields
   $$
   q = p - \frac{p^2 - 2}{p + 2}.
   $$
   Because $y = x^2$ is convex, the chord keeps $q$ strictly on the same side of $\sqrt{2}$ as $p$ for $0 < p < 2$ (and in fact for all $p > 0$).
2. **Bergman Exercise 1.1:1 (rationalizing denominators):** Rationalizing gives $\frac{1}{\sqrt{2} + 1} = \sqrt{2} - 1$, so $x = \sqrt{2} + 1$ satisfies $x = \frac{1}{x} + 2$. Substituting $y = p + 1$ and subtracting $1$ gives $f(p) = \frac{1}{p+1} + 1 = \frac{p+2}{p+1}$, which approximates $\sqrt{2}$ from the *opposite* side; taking $\frac{2}{f(p)}$ flips back to the *same* side and gives Rudin's $\frac{2p+2}{p+2}$.
3. **Bergman Q&A damping view (bqa-01):** When $p^2 < 2$, we want to nudge $p$ upward by a small amount proportional to $2 - p^2$. Subtracting $p^2 - 2$ directly overshoots when $p$ is large; dividing by $p + 2$ damps the step so that $q^2 - 2$ retains the exact sign of $p^2 - 2$.
:::

---

## 2. Concrete Numeric Trace (Starting at $p = 1.4$)

Testing concrete numbers turns the algebraic identity $q^2 - 2 = \frac{2(p^2 - 2)}{(p + 2)^2}$ into an immediate check:

| Iteration | Starting $p$ | Sign of $p^2 - 2$ | Rudin Formula $q = \frac{2p + 2}{p + 2}$ | New Value $q^2 - 2$ | Set & Order |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Trace in $A$ (1)** | $p_0 = 1.4 = \frac{7}{5}$ | $1.96 - 2 = -0.04 < 0$ | $q_1 = 1.4 - \frac{-0.04}{3.4} = \frac{24}{17} \approx 1.41176$ | $\frac{576}{289} - 2 = -\frac{2}{289} < 0$ | $q_1 \in A$, $p_0 < q_1$ |
| **Trace in $A$ (2)** | $q_1 = \frac{24}{17}$ | $-\frac{2}{289} < 0$ | $q_2 = \frac{48/17 + 2}{24/17 + 2} = \frac{41}{29} \approx 1.41379$ | $\frac{1681}{841} - 2 = -\frac{1}{841} < 0$ | $q_2 \in A$, $q_1 < q_2$ |
| **Trace in $B$** | $p_0 = 1.5 = \frac{3}{2}$ | $2.25 - 2 = +0.25 > 0$ | $q_1 = 1.5 - \frac{0.25}{3.5} = \frac{10}{7} \approx 1.42857$ | $\frac{100}{49} - 2 = +\frac{2}{49} > 0$ | $q_1 \in B$, $q_1 < p_0$ |

---

## 3. Interactive Formal Proof (Rudin Example 1.1)

:::::proof[Rudin Proof of Irrationality and Order Gaps]

::::step[[Contradiction Trap] Assume a Rational Solution Not Both Even]{uses="H1" cites="strategy-reexpressing-negations-and-contradiction"}
Assume for contradiction that there exists a rational number $p \in \mathbb{Q}$ ($H1$) satisfying
$$
p^2 = 2.
$$
Write $p = m/n$, where $m$ and $n$ are integers that are not both even (by dividing out any common factors of $2$). Substituting $p = m/n$ into $p^2 = 2$ gives
$$
m^2 = 2n^2.
$$
::::

::::step[[Close Contradiction] Derive the Parity Contradiction]{uses="H1"}
The identity $m^2 = 2n^2$ shows that $m^2$ is even. Hence $m$ is even (if $m$ were odd, $m^2$ would be odd), so $m^2$ is divisible by $4$.

Therefore $2n^2$ is divisible by $4$, which makes $n^2$ even and forces $n$ to be even. Both $m$ and $n$ are even, contradicting our choice of $m$ and $n$. Hence no rational $p$ satisfies $p^2 = 2$.:sidenote[Alcock (2014, §10.3, p. 207) asks: where would this break if $2$ were replaced by $4$? Since $4$ is not prime, $4 \mid m^2$ does not force $4 \mid m$ (take $m = 2$).]

:::warrant[Why does m squared even imply m is even?]
By contrapositive: if $m$ is odd, then $m = 2k + 1$ for some integer $k$, which yields $m^2 = 4k^2 + 4k + 1 = 2(2k^2 + 2k) + 1$, an odd integer.
:::
::::

::::step[[Key Choice] Associate a New Rational q with Each Positive Rational p]{uses="H1,H2"}
Now consider $A = \{p \in \mathbb{Q} \mid p > 0,\ p^2 < 2\}$ and $B = \{p \in \mathbb{Q} \mid p > 0,\ p^2 > 2\}$ ($H2$). With each rational $p > 0$, associate the rational number
$$
q = p - \frac{p^2 - 2}{p + 2} = \frac{2p + 2}{p + 2}.
$$
Since $p > 0$, both $p + 2 > 0$ and $2p + 2 > 0$, so $q$ is a positive rational. Computing $q^2 - 2$ directly gives
$$
\begin{aligned}
q^2 - 2
&= \frac{(2p + 2)^2 - 2(p + 2)^2}{(p + 2)^2} \\
&= \frac{(4p^2 + 8p + 4) - (2p^2 + 8p + 8)}{(p + 2)^2} \\
&= \frac{2(p^2 - 2)}{(p + 2)^2}.
\end{aligned}
$$
::::

::::step[[Close Proof] Show A Has No Largest and B Has No Smallest Element]{uses="H1,H2" proves="G"}
We evaluate the sign of $p^2 - 2$ in each set::sidenote[Bergman (bqa-01) emphasizes why Rudin writes $q = p - (p^2-2)/(p+2)$ first: when $p^2 - 2 < 0$, the subtracted fraction is negative, so subtracting it strictly increases $p$.]

* If $p \in A$, then $p^2 - 2 < 0$. The first form $q = p - \frac{p^2 - 2}{p + 2}$ shows $q > p$, and $q^2 - 2 = \frac{2(p^2 - 2)}{(p + 2)^2}$ shows $q^2 < 2$. Thus $q \in A$ with $p < q$, so $A$ has no largest element.
* If $p \in B$, then $p^2 - 2 > 0$. The formula shows $0 < q < p$ and $q^2 > 2$. Thus $q \in B$ with $q < p$, so $B$ has no smallest element.

Both conclusions of ($G$) are established. $\blacksquare$

:::warrant[Bergman Q&A: Why is q guaranteed to be strictly positive when p lies in B?]
From the combined fraction $q = \frac{2p + 2}{p + 2}$, both numerator and denominator are strictly positive for every $p > 0$. This gives $q > 0$ automatically without checking whether $\frac{p^2 - 2}{p + 2} < p$.
:::
::::

::::step[Distractor: Apply Newton Averaging to Produce an Element of A]{distractor reason="For every positive rational p, the average (p + 2/p)/2 satisfies q^2 - 2 = (p^2 - 2)^2 / (4p^2) >= 0, so it always lands in B and never yields a larger element of A."}
Set $q = \frac{1}{2}\left(p + \frac{2}{p}\right)$ and conclude that $q \in A$ whenever $p \in A$.
::::

:::::

---

## 4. Self-Explanation Prompt (Alcock §3.5) and Takeaway

Following Hodds, Alcock, and Inglis (2014), pause and explain two links aloud before moving on::sidenote[Self-explanation research (Alcock §3.5; SE guide p. 1) shows roughly a +1 SD proof-comprehension gain when readers actively link each line to prior warrants.]

1. Why could Rudin replace "$\gcd(m, n) = 1$" by the weaker phrase "$m$ and $n$ are not both even"?
2. Why does the single fraction $q = \frac{2p + 2}{p + 2}$ work simultaneously for both $A$ and $B$, whereas Newton's average $\frac{1}{2}(p + 2/p)$ works only for $B$?

:::tip[30-Second Takeaway]
To refute $p^2 = 2$ in $\mathbb{Q}$, reduce $p = m/n$ until $m, n$ are not both even and derive that $2$ divides both. To prove $A$ and $B$ have no extremes, intersect the secant chord of $y = x^2$ between $(p, p^2)$ and $(2, 4)$ with $y = 2$ to obtain $q = p - \frac{p^2 - 2}{p + 2}$, which preserves the sign of $p^2 - 2$ while moving $p$ closer to $\sqrt{2}$.
:::
